// Corre la búsqueda real de "Pregúntale a Mu" (la función retrieve() de index.html) sin navegador, en Node.
// Sirve donde Playwright no tiene Chromium (el entorno en la nube no puede descargarlo) y en CI.
// Solo mide la recuperación: no arma el prompt que Mu enviaría a Claude (eso sigue necesitando recuperar.cjs).
// Uso: node recuperar_sin_navegador.cjs <preguntas.json> <salida.json>
const fs = require('fs'), path = require('path'), vm = require('vm');
const DIR = path.join(__dirname, '..', 'preguntar');
const [, , inPath, outPath] = process.argv;
const qs = JSON.parse(fs.readFileSync(inPath, 'utf8')).preguntas;

const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
const ini = html.lastIndexOf('<script>'), fin = html.lastIndexOf('</script>');
let js = html.slice(ini + 8, fin).replace(
  '  function retrieve(q) {',
  '  window.__retrieve = q => retrieve(ampliarDiseno(ampliarIA(q)));\n  function retrieve(q) {');
if (!js.includes('window.__retrieve')) { console.error('no se encontró retrieve() en index.html'); process.exit(2); }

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
    try { ctx.__retrieve('prueba'); return ok(ctx); } catch { }
    if (Date.now() - t0 > 120000) return mal(new Error('el corpus no cargó: ¿corriste build_corpus.py?'));
    setTimeout(esperar, 200);
  })();
});

listo.then(ctx => {
  const out = qs.map(q => {
    const r = ctx.__retrieve(q.pregunta);
    return { id: q.id, nodos: [...new Set(r.nodes.map(c => c.node))], secciones: r.nodes.map(c => c.node + ' § ' + c.seccion),
             fuentes: r.fuentes.map(f => f.id), prompt: '', plan_prompt: '' };
  });
  fs.writeFileSync(outPath, JSON.stringify({ errores_pagina: [], resultados: out, motor: 'node' }, null, 1));
  process.exit(0);
}).catch(e => { console.error(e); process.exit(1); });
