// Reconoce phpMyAdmin y le pone a <html> los atributos que activan style.css:
//   data-flatpma="light|dark"   estilo encendido y tema
//   data-flatpma-server="red…"  color del servidor
if (!globalThis.flatpmaCargado) {
  globalThis.flatpmaCargado = true;

  const raiz = document.documentElement;
  const sistemaOscuro = matchMedia('(prefers-color-scheme: dark)');
  let esPma = false;
  let retirado = false;
  let ajustes = null;

  // Una misma instalación puede administrar varios servidores: phpMyAdmin los numera.
  const numeroServidor = () => {
    for (const s of document.scripts) {
      const n = s.textContent.match(/CommonParams\.setAll\([^]*?\bserver:\s*"?(\d+)/);
      if (n) return n[1];
    }
    return document.querySelector('select[name="server"], input[name="server"]')?.value || '1';
  };
  let clave = '';
  const calcularClave = () => `${location.origin}${location.pathname.replace(/[^/]*$/, '')}#${numeroServidor()}`;

  const pintar = () => {
    if (!esPma || !ajustes) return;
    const { enabled = true, theme = 'auto', servers = {} } = ajustes;
    const { name = '', color = '' } = servers[clave] ?? {};
    const activo = enabled && !retirado;
    const poner = (atributo, valor) => valor ? raiz.setAttribute(atributo, valor) : raiz.removeAttribute(atributo);
    poner('data-flatpma', activo && (theme === 'auto' ? (sistemaOscuro.matches ? 'dark' : 'light') : theme));
    poner('data-flatpma-server', activo && color);
    if (activo && color && name) raiz.style.setProperty('--server-name', JSON.stringify(name));
    else raiz.style.removeProperty('--server-name');
  };

  const leer = async () => { ajustes = await chrome.storage.local.get(['enabled', 'theme', 'servers']); pintar(); };
  const buscar = () => {
    if (!esPma && document.querySelector('#pma_navigation, input[name="pma_username"]')) {
      esPma = true;
      clave = calcularClave();
      pintar();
    }
    return esPma;
  };

  leer();
  chrome.storage.onChanged.addListener(leer);
  sistemaOscuro.addEventListener('change', pintar);
  chrome.runtime.onMessage.addListener((mensaje, _, responder) => {
    if (mensaje === 'retirar') { retirado = true; pintar(); }
    if (mensaje === 'activar') { retirado = false; pintar(); }
    responder({ esPma, clave, retirado });
  });

  // Actúa en cuanto aparece el panel, sin esperar al final de la carga, para que la
  // página no se vea clara primero. Si al terminar no apareció, deja de observar.
  if (!buscar() && document.readyState === 'loading') {
    const observador = new MutationObserver(() => { if (buscar()) observador.disconnect(); });
    observador.observe(document, { childList: true, subtree: true });
    document.addEventListener('DOMContentLoaded', () => { buscar(); observador.disconnect(); }, { once: true });
  }
}
