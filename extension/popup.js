const $ = id => document.getElementById(id);
const SELECTOR_PMA = '#pma_navigation, input[name="pma_username"]';

let pestana = null;
let permiso = '';   // patrón del sitio; los permisos no distinguen puertos
let clave = '';     // servidor de phpMyAdmin que se está viendo

const mostrar = visible => { for (const id of ['ajeno', 'sin-permiso', 'servidor']) $(id).hidden = id !== visible; };
const marcar = (grupo, valor) => { document.querySelector(`[name="${grupo}"][value="${valor}"]`).checked = true; };
const valorDe = grupo => document.querySelector(`[name="${grupo}"]:checked`).value;
const preguntar = () => chrome.tabs.sendMessage(pestana.id, 'estado').catch(() => null);

async function pintarGenerales() {
  const { enabled = true, theme = 'auto' } = await chrome.storage.local.get(['enabled', 'theme']);
  $('encendido').checked = enabled;
  marcar('tema', theme);
  document.documentElement.dataset.tema = theme;
}

async function pintarServidor() {
  const { servers = {} } = await chrome.storage.local.get('servers');
  const { name = '', color = '' } = servers[clave] ?? {};
  $('nombre').value = name;
  marcar('color', color);
  $('pista').hidden = !name || !!color;
  mostrar('servidor');
}

async function guardarServidor() {
  const { servers = {} } = await chrome.storage.local.get('servers');
  const name = $('nombre').value.trim();
  const color = valorDe('color');
  if (name || color) servers[clave] = { name, color };
  else delete servers[clave];
  $('pista').hidden = !name || !!color;
  await chrome.storage.local.set({ servers });
}

async function pintarSitio() {
  const url = pestana?.url && URL.canParse(pestana.url) ? new URL(pestana.url) : null;
  if (!url || !/^https?:$/.test(url.protocol)) return mostrar('ajeno');
  permiso = `${url.protocol}//${url.hostname}/*`;
  for (const e of document.querySelectorAll('.sitio')) e.textContent = url.hostname;

  if (await chrome.permissions.contains({ origins: [permiso] })) {
    const estado = await preguntar();
    if (!estado?.esPma) return mostrar('ajeno');
    clave = estado.clave;
    return pintarServidor();
  }
  // Sin permiso todavía: al abrir este panel, activeTab deja mirar solo esta pestaña.
  const [r] = await chrome.scripting.executeScript({
    target: { tabId: pestana.id }, args: [SELECTOR_PMA], func: s => !!document.querySelector(s),
  }).catch(() => []);
  mostrar(r?.result ? 'sin-permiso' : 'ajeno');
}

$('encendido').addEventListener('change', e => chrome.storage.local.set({ enabled: e.target.checked }));
$('temas').addEventListener('change', async () => { await chrome.storage.local.set({ theme: valorDe('tema') }); pintarGenerales(); });
$('nombre').addEventListener('input', guardarServidor);
$('colores').addEventListener('change', guardarServidor);

// El navegador puede cerrar este panel al preguntar: el resto lo hace background.js.
$('permitir').addEventListener('click', async () => {
  if (!await chrome.permissions.request({ origins: [permiso] })) return;
  for (let i = 0; i < 20 && !(await preguntar())?.esPma; i++) await new Promise(r => setTimeout(r, 100));
  pintarSitio();
});

$('retirar').addEventListener('click', async () => {
  for (const { id } of await chrome.tabs.query({ url: permiso })) await chrome.tabs.sendMessage(id, 'retirar').catch(() => {});
  await chrome.permissions.remove({ origins: [permiso] });
  mostrar('sin-permiso');
});

(async () => {
  await pintarGenerales();
  [pestana] = await chrome.tabs.query({ active: true, currentWindow: true });
  await pintarSitio();
})();
