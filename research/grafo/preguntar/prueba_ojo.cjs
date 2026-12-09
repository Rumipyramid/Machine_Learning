// Prueba de punta a punta del ojo de "Pregúntale a Mu" en la página real, sin conexión.
// Comprueba que: (1) lo público responde siempre; (2) lo interno de RIMAC no aparece sin la clave;
// (3) una clave equivocada no abre nada; (4) la clave correcta abre los nodos internos, sus relaciones y la bóveda.
// Uso: MU_CODIGO_OJO=<clave> node research/grafo/preguntar/prueba_ojo.cjs   (la clave nunca se escribe en el repo)
const fs = require('fs'), path = require('path'), http = require('http');
let pw;
try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const CLAVE = process.env.MU_CODIGO_OJO;
if (!CLAVE) { console.error('falta MU_CODIGO_OJO'); process.exit(2); }
const DIR = __dirname;
const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8').replace(
  '  function retrieve(q) {', '  window.__retrieve = q => retrieve(q);\n  window.__corpus = () => CORPUS;\n  function retrieve(q) {');
const MOCK = `window.claude = { use: async n => n === 'db' ? { collection: () => ({ orderBy() { return this }, limit() { return this },
  where() { return this }, onSnapshot(cb) { setTimeout(() => cb({ docs: [], size: 0 }), 0); return () => {} },
  async get() { return { docs: [], size: 0 } }, async add() { return { id: 'x' } },
  doc() { return { async get() { return { exists: false, data: () => null } }, async set() {}, async update() {} } } }) }
  : n === 'user' ? { id: async () => 'u', can: async () => true } : null };`;
const INTERNOS = ['boveda-rimac', 'proyecto-back-to-basics-ffvv-vida', 'matriz-productos-vida-rimac'];
const PREG = {
  publica: '¿Qué evidencia hay de que la gamificación aumente la retención?',
  rimac: 'Prioridades del Q1 2027: renovación de salud colectiva, implants y captura de valor',
  btb: '¿Qué encontró la encuesta a los asesores de Back to Basics sobre AIDA?',
};
let fallas = 0;
const ok = (c, m) => { console.log((c ? 'OK   ' : 'FALLA') + ' ' + m); if (!c) fallas++; };

(async () => {
  const srv = http.createServer((q, r) => {
    const name = q.url === '/' ? 'index.html' : decodeURIComponent(q.url.slice(1));
    if (name === 'index.html') { r.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); return r.end(html); }
    const p = path.join(DIR, name);
    if (!p.startsWith(DIR) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'content-type': 'application/json; charset=utf-8' }); r.end(fs.readFileSync(p));
  }).listen(0);
  const b = await pw.chromium.launch();
  const pg = await b.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.addInitScript({ content: MOCK });
  await pg.goto(`http://localhost:${srv.address().port}/`);
  await pg.waitForFunction(() => window.__corpus && window.__corpus() && !document.querySelector('#go').disabled, { timeout: 90000 });
  const nodos = q => pg.evaluate(t => [...new Set(window.__retrieve(t).nodes.map(c => c.node))], q);
  const conteo = () => pg.evaluate(() => { const d = window.__corpus();
    return { nodos: new Set(d.nodes.map(c => c.node)).size, frag: d.nodes.length, rels: (d.relaciones || []).length, fuentes: d.fuentes.length }; });
  const abrir = async c => { await pg.click('#ojo'); await pg.fill('#ojo-codigo', c); await pg.click('#ojo-form button[type=submit]');
    await pg.waitForFunction(() => /Listo|incorrecto|no trae/.test(document.querySelector('#ojo-msg').textContent), { timeout: 60000 });
    return pg.textContent('#ojo-msg'); };

  const antes = await conteo();
  const pub0 = await nodos(PREG.publica);
  ok(pub0.length > 0, `sin clave, la pregunta pública encuentra nodos (${pub0.slice(0, 3).join(', ')})`);
  for (const k of ['rimac', 'btb']) {
    const n = await nodos(PREG[k]);
    ok(!n.some(x => INTERNOS.includes(x)), `sin clave, «${k}» no trae nodos internos`);
  }
  ok(/incorrecto/.test(await abrir('clave-equivocada')), 'una clave equivocada no abre');
  const n1 = await conteo();
  ok(n1.frag === antes.frag, 'tras la clave equivocada, el corpus sigue igual');
  await pg.goto(pg.url());
  await pg.waitForFunction(() => window.__corpus && window.__corpus() && !document.querySelector('#go').disabled, { timeout: 90000 });
  ok(/Listo/.test(await abrir(CLAVE)), 'la clave correcta abre el ojo');
  const despues = await conteo();
  ok(despues.nodos > antes.nodos && despues.rels > antes.rels,
    `abre nodos y grafo: nodos ${antes.nodos}→${despues.nodos}, fragmentos ${antes.frag}→${despues.frag}, relaciones ${antes.rels}→${despues.rels}, fuentes ${antes.fuentes}→${despues.fuentes}`);
  const r = await nodos(PREG.rimac);
  ok(r.includes('boveda-rimac'), `con clave, «rimac» trae la bóveda (${r.slice(0, 4).join(', ')})`);
  const bt = await nodos(PREG.btb);
  ok(bt.includes('proyecto-back-to-basics-ffvv-vida'), `con clave, «btb» trae Back to Basics (${bt.slice(0, 4).join(', ')})`);
  const dup = await pg.evaluate(() => { const d = window.__corpus(), ids = [];
    for (const l of [d.mago.entidades, d.mago.cadenas, d.mago.puentes, d.tensiones]) for (const x of l || []) if (x && x._id) ids.push(x._id);
    return ids.length - new Set(ids).size; });
  ok(dup === 0, 'la versión completa reemplaza a la recortada, sin duplicados');
  const pub1 = await nodos(PREG.publica);
  ok(pub1.length > 0, 'con clave, lo público sigue respondiendo');
  ok(errs.length === 0, 'sin errores de JavaScript' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await b.close(); srv.close();
  console.log(fallas ? `${fallas} falla(s)` : 'todo bien');
  process.exit(fallas ? 1 : 0);
})();
