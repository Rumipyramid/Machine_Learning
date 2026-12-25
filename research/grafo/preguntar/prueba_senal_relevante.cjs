// Prueba: bajo una respuesta de Mu solo aparece una señal si trata lo que se preguntó (regla de Alejandro, 2026-12-25:
// "en esta sección solo debe aparecer una señal si es relevante para la pregunta"). Corre la página real sin navegador
// (la misma búsqueda que ve el usuario) y la regla senalesRelevantes() con preguntas afines y preguntas sin relación.
// Uso: node research/grafo/preguntar/prueba_senal_relevante.cjs   (antes: python3 research/grafo/preguntar/build_corpus.py)
const fs = require('fs'), path = require('path'), vm = require('vm');
const DIR = __dirname;
const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
const ini = html.lastIndexOf('<script>'), fin = html.lastIndexOf('</script>');
const js = html.slice(ini + 8, fin).replace('  function retrieve(q) {',
  '  window.__mu = q => { const r = retrieve(ampliarDiseno(ampliarIA(q))); return { r, sen: senalesRelevantes(q, r).map(s => s.id) }; };\n  function retrieve(q) {');
function falso() {
  const f = function () { return falso(); };
  return new Proxy(f, { get(t, k) { if (k === Symbol.toPrimitive) return () => ''; if (k === Symbol.iterator) return function* () {};
    if (k === 'then') return undefined; if (k === 'length') return 0; if (!(k in t)) t[k] = falso(); return t[k]; },
    set(t, k, v) { t[k] = v; return true; }, apply() { return falso(); } });
}
const ctx = { console, setTimeout, clearTimeout, URL, TextEncoder, TextDecoder, crypto: globalThis.crypto, document: falso(),
  localStorage: { getItem: () => null, setItem() {}, removeItem() {} }, navigator: falso(), location: { search: '', hash: '', href: 'http://localhost/' },
  history: falso(), matchMedia: () => ({ matches: false, addEventListener() {} }), getComputedStyle: () => falso(),
  requestAnimationFrame: f => setTimeout(f, 0), addEventListener() {}, MutationObserver: function () { return falso(); },
  fetch: async n => { const p = path.join(DIR, String(n)); if (!fs.existsSync(p)) return { ok: false, status: 404 };
    const t = fs.readFileSync(p, 'utf8'); return { ok: true, status: 200, json: async () => JSON.parse(t), text: async () => t }; } };
ctx.window = ctx; ctx.globalThis = ctx; ctx.self = ctx;
vm.createContext(ctx); vm.runInContext(js, ctx, { filename: 'index.html' });

// Casos con las señales vigentes del 2026-12-25. Si una vence, su caso se omite (no se puede probar con lo que no está).
const AFINES = [
  ['¿Los chatbots ceden cuando el paciente insiste aunque el consejo médico sea claro?', 'B-14'],
  ['¿Hay leyes que prohíban chatbots que adulan a menores?', ['B-9', 'B-12']],
  ['¿Qué tan probable es que El Niño costero siga extraordinario este verano según el ENFEN?', 'B-6'],
  ['¿Cuánto persuade un chatbot a los votantes en una campaña política?', 'B-2'],
  ['¿Las personas pagan por usar IA?', 'B-5'],
  ['¿Vale la pena tener un líder de diseño en la gerencia?', ['B-8', 'B-13', 'B-10']],
];
const AJENAS = [
  '¿Cuál es la confianza de los peruanos en las aseguradoras?',
  '¿Cómo retener cuentas corporativas de salud en la renovación?',
  '¿Qué funciona para que la gente lea su póliza de salud?',
  '¿Cómo medir la calidad de un agente conversacional de IA?',
  '¿Qué fenómenos psicológicos clásicos se replicaron?',
  '¿Qué dice Mu sobre la descarga cognitiva cuando se usa IA?',
  '¿Cómo aplicar economía conductual en seguros?',
];
let fallas = 0, total = 0;
const caso = (n, ok) => { total++; console.log((ok ? 'ok   ' : 'FALLA ') + n); if (!ok) fallas++; };
const t0 = Date.now();
(function esperar() {
  try { ctx.__mu('prueba'); } catch { if (Date.now() - t0 > 120000) { console.error('el corpus no cargó'); process.exit(2); } return setTimeout(esperar, 200); }
  const ver = process.argv.slice(2);
  if (ver.length) {   // diagnóstico: node prueba_senal_relevante.cjs "pregunta 1" "pregunta 2" (regla vieja frente a la nueva)
    const lista = JSON.parse(fs.readFileSync(path.join(DIR, 'mu-corpus.json'), 'utf8')).senales.lista;
    for (const q of ver) { const { r, sen } = ctx.__mu(q); const nodos = new Set(r.nodes.map(c => c.node));
      console.log(`${q}\n  antes: ${lista.filter(s => nodos.has(s.nodo)).map(s => s.id)[0] || 'nada'} · ahora: ${sen.join(', ') || 'nada'}`); }
    process.exit(0);
  }
  const vig = new Set(JSON.parse(fs.readFileSync(path.join(DIR, 'mu-corpus.json'), 'utf8')).senales.lista.map(s => s.id));
  for (const [q, esp] of AFINES) {
    const ids = [].concat(esp).filter(i => vig.has(i));
    if (!ids.length) { console.log(`(se omite: ${esp} ya no está vigente) ${q}`); continue; }
    const { sen } = ctx.__mu(q);
    caso(`afín → ${ids.join(' o ')} primero: «${q}» (salió: ${sen.join(', ') || 'nada'})`, ids.includes(sen[0]));
  }
  for (const q of AJENAS) {
    const { sen } = ctx.__mu(q);
    caso(`sin relación → ninguna señal: «${q}» (salió: ${sen.join(', ') || 'nada'})`, sen.length === 0);
  }
  console.log(`\n${total - fallas}/${total} casos ok`);
  process.exit(fallas ? 1 : 0);
})();
