// Prueba de paridad del Criterio: corre la balanza() real de "Pregúntale a Mu" (index.html) en Node, sin navegador,
// para que prueba_criterio.py la compare con criterio.py. Uso: node prueba_criterio.cjs <casos.json> <salida.json>
// casos.json = [{"id", "pregunta", "respuesta"}, ...]
const fs = require('fs'), path = require('path'), vm = require('vm');
const DIR = __dirname;
const [, , inPath, outPath] = process.argv;
const casos = JSON.parse(fs.readFileSync(inPath, 'utf8'));

const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
const ini = html.lastIndexOf('<script>'), fin = html.lastIndexOf('</script>');
let js = html.slice(ini + 8, fin).replace(
  '  function balanza(q, respuesta) {',
  '  window.__balanza = (q, r) => balanza(q, r);\n  window.__listo = () => FUENTES.size > 0;\n  function balanza(q, respuesta) {');
if (!js.includes('window.__balanza')) { console.error('no se encontró balanza() en index.html'); process.exit(2); }

// Un DOM de mentira: cualquier propiedad devuelve otro objeto de mentira que también se puede llamar.
function falso() {
  const f = function () { return falso(); };
  return new Proxy(f, {
    get(t, k) {
      if (k === Symbol.toPrimitive) return () => '';
      if (k === Symbol.iterator) return function* () {};
      if (k === 'then') return undefined;
      if (k === 'length') return 0;
      if (!(k in t)) t[k] = falso();
      return t[k];
    },
    set(t, k, v) { t[k] = v; return true; },
    apply() { return falso(); },
  });
}
const listo = new Promise((ok, mal) => {
  const ctx = {
    console, setTimeout, clearTimeout, URL, TextEncoder, TextDecoder, crypto: globalThis.crypto,
    document: falso(), localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
    navigator: falso(), location: { search: '', hash: '', href: 'http://localhost/' }, history: falso(),
    matchMedia: () => ({ matches: false, addEventListener() {} }), getComputedStyle: () => falso(),
    requestAnimationFrame: f => setTimeout(f, 0), addEventListener() {}, MutationObserver: function () { return falso(); },
    fetch: async n => {
      const p = path.join(DIR, String(n));
      if (!fs.existsSync(p)) return { ok: false, status: 404 };
      const t = fs.readFileSync(p, 'utf8');
      return { ok: true, status: 200, json: async () => JSON.parse(t), text: async () => t };
    },
  };
  ctx.window = ctx; ctx.globalThis = ctx; ctx.self = ctx;
  ctx.window.claude = undefined;
  vm.createContext(ctx);
  try { vm.runInContext(js, ctx, { filename: 'index.html' }); } catch (e) { return mal(e); }
  const t0 = Date.now();
  (function esperar() {
    // la página indexa el corpus al cargarlo; retrieve() falla antes de eso
    try { if (ctx.__listo()) return ok(ctx); } catch { }
    if (Date.now() - t0 > 120000) return mal(new Error('el corpus no cargó: ¿corriste build_corpus.py?'));
    setTimeout(esperar, 200);
  })();
});

listo.then(ctx => {
  const out = casos.map(c => {
    const b = ctx.__balanza(c.pregunta, c.respuesta);
    return { id: c.id, nivel: b.nivel, ab: b.ab, no_vigentes: b.no_vigentes, poco_leidas: b.poco_leidas, preprints: b.preprints,
             vencidas: b.vencidas, repetidas: b.repetidas, validas: b.validas, directas: b.directas, camino: b.camino };
  });
  fs.writeFileSync(outPath, JSON.stringify(out, null, 1));
  process.exit(0);
}).catch(e => { console.error(e); process.exit(1); });
