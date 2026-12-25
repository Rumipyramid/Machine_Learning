// Prueba: un patrón revisado solo entra a las respuestas de Mu si la pregunta está relacionada (regla de Alejandro,
// 2026-12-25: "Si ya es un patrón que aparezca pero solo si la pregunta está relacionada").
// 1) Casos fijos sobre patronAfin() tal como está en index.html. 2) De punta a punta con el corpus real: si hay un
// patrón revisado, una pregunta con sus palabras clave lo trae y preguntas de otros temas no.
// Uso: node research/grafo/preguntar/prueba_patron_afin.cjs   (antes: python3 research/grafo/preguntar/build_corpus.py)
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process');
const DIR = __dirname;
const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
let fallas = 0, total = 0;
const caso = (n, ok) => { total++; console.log((ok ? 'ok   ' : 'FALLA ') + n); if (!ok) fallas++; };

const norm = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
const m = html.match(/const patronAfin = [\s\S]*?\}\);\n/);
caso('index.html define patronAfin', !!m);
const patronAfin = new Function('norm', m[0] + 'return patronAfin;')(norm);
const p = { patron_palabras: ['ley', 'proyecto de ley', 'regul', 'adul', 'menores'] };
caso('pregunta con una palabra clave del eje: entra', patronAfin(p, '¿Hay leyes que regulen a los chatbots?'));
caso('con tildes y mayúsculas: entra', patronAfin(p, 'ADULACIÓN de la IA'));
caso('frase de varias palabras: entra', patronAfin(p, 'un proyecto de ley en Corea'));
caso('pregunta de otro tema: no entra', !patronAfin(p, '¿Qué tan probable es un Niño extraordinario?'));
caso('la palabra clave debe empezar una palabra («ley» no vale dentro de «Bradley»)', !patronAfin(p, 'Bradley y el diseño'));
caso('un fragmento que no es patrón pasa siempre', patronAfin({ texto: 'x' }, 'cualquier cosa'));
caso('las tres búsquedas usan el filtro', (html.match(/patronAfin\(/g) || []).length >= 3);

const corpus = JSON.parse(fs.readFileSync(path.join(DIR, 'mu-corpus.json'), 'utf8'));
const pats = corpus.nodes.filter(c => /^🧩 Patrón/.test(c.seccion || ''));
caso('cada patrón revisado del corpus lleva sus palabras clave', pats.every(c => Array.isArray(c.patron_palabras) && c.patron_palabras.length));
if (pats.length) {
  const pt = pats[0];
  const qs = { preguntas: [
    { id: 'afin', pregunta: `${pt.patron_palabras.slice(0, 3).join(' ')} ${pt.texto.split(':')[0].replace(/^.*?inferido y no verificado como fuente: /, '')}` },
    { id: 'u1', pregunta: '¿Qué tan probable es un Niño extraordinario este verano?' },
    { id: 'u2', pregunta: '¿Cómo retener cuentas corporativas de salud en la renovación?' },
    { id: 'u3', pregunta: '¿Cuál es la confianza de los peruanos en las aseguradoras?' }] };
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'afin-'));
  fs.writeFileSync(path.join(tmp, 'q.json'), JSON.stringify(qs));
  execFileSync('node', [path.join(DIR, '..', 'examen', 'recuperar_sin_navegador.cjs'), path.join(tmp, 'q.json'), path.join(tmp, 'o.json')]);
  const out = Object.fromEntries(JSON.parse(fs.readFileSync(path.join(tmp, 'o.json'), 'utf8')).resultados
    .map(r => [r.id, r.secciones.some(s => s.includes(pt.seccion))]));
  caso(`de punta a punta: una pregunta sobre su tema trae «${pt.seccion}»`, out.afin);
  caso('de punta a punta: preguntas de otros temas no lo traen', !out.u1 && !out.u2 && !out.u3);
} else console.log('(sin patrones revisados en el corpus: se omite la prueba de punta a punta)');
console.log(`\n${total - fallas}/${total} casos ok`);
process.exit(fallas ? 1 : 0);
