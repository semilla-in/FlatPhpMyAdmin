// Mantiene el estilo registrado solo en los sitios que la persona autorizó.
const CSS = ['icons.css', 'style.css'];
const JS = ['content.js'];

const sitios = origenes => (origenes ?? []).filter(o => /^(\*|https?):|^<all_urls>$/.test(o));

async function registrar() {
  const matches = sitios((await chrome.permissions.getAll()).origins);
  const [previo] = await chrome.scripting.getRegisteredContentScripts({ ids: ['flatpma'] });
  if (previo) await chrome.scripting.unregisterContentScripts({ ids: ['flatpma'] });
  if (matches.length) {
    await chrome.scripting.registerContentScripts([{ id: 'flatpma', matches, css: CSS, js: JS, runAt: 'document_start' }]);
  }
}

// Los avisos pueden llegar juntos: se atienden en fila para no registrar dos veces.
let fila = Promise.resolve();
const actualizar = () => (fila = fila.then(registrar).catch(e => console.error('FlatPhpMyAdmin:', e)));

// Aplica el estilo a las pestañas que ya estaban abiertas al dar el permiso.
async function aplicarEnAbiertas(url) {
  for (const { id } of await chrome.tabs.query({ url })) {
    const target = { tabId: id };
    try {
      await chrome.scripting.insertCSS({ target, files: CSS });
      await chrome.scripting.executeScript({ target, files: JS });
      await chrome.tabs.sendMessage(id, 'activar');
    } catch { /* pestaña descartada o página de error: se verá al recargarla */ }
  }
}

chrome.runtime.onInstalled.addListener(actualizar);
chrome.runtime.onStartup.addListener(actualizar);
chrome.permissions.onRemoved.addListener(actualizar);
chrome.permissions.onAdded.addListener(async ({ origins }) => {
  await actualizar();
  const nuevos = sitios(origins);
  if (nuevos.length) await aplicarEnAbiertas(nuevos);
});
