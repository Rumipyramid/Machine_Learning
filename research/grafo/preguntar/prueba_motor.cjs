// Prueba del motor automático en Node (sin navegador): escalera de modelos, Puter, respaldo libre y clave como último recurso.
const fs = require("fs"), vm = require("vm");
const SRC = fs.readFileSync(process.argv[2], "utf8");

function entorno({ fetchPlan, puter, store = {} }) {
  const els = {};
  const el = id => els[id] || (els[id] = { id, innerHTML: "", hidden: true, value: "", textContent: "", focus() {}, onclick: null });
  const llamadas = [];
  const enc = new TextEncoder();
  const sse = lines => ({ getReader() { let i = 0; return { read: async () => i < lines.length ? { value: enc.encode(lines[i++] + "\n"), done: false } : { done: true } }; } });
  const ctx = {
    console, TextDecoder, TextEncoder, URL, Blob: class {}, setTimeout,
    navigator: { onLine: true },
    localStorage: { getItem: k => store[k] ?? null, setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; } },
    CustomEvent: class { constructor(t, o) { this.type = t; this.detail = o && o.detail; } },
    eventos: [],
    document: { getElementById: el, createElement: () => ({}), head: { append() {} }, body: { prepend() {}, append() {} } },
    fetch: async (url, o) => {
      const body = o && o.body ? JSON.parse(o.body) : {};
      llamadas.push({ url, model: body.model });
      const r = fetchPlan(url, body);
      return { ok: r.status === 200, status: r.status, text: async () => r.err || "", json: async () => r.json, body: r.lines ? sse(r.lines) : null };
    },
    puter
  };
  ctx.window = ctx; ctx.addEventListener = (t, f) => { if (t === "mu-motor") ctx._oyente = f; }; ctx.dispatchEvent = e => ctx.eventos.push(e.detail);
  vm.createContext(ctx); vm.runInContext(SRC, ctx);
  return { ctx, els, llamadas, store, motor: ctx.__muMotor };
}
const gem = t => `data: ${JSON.stringify({ candidates: [{ content: { parts: [{ text: t }] }, finishReason: "STOP" }] })}`;
const ok = (c, m) => { if (!c) { console.error("FALLA:", m); process.exitCode = 1; } else console.log("ok:", m); };

(async () => {
  // 1. Clave gratuita de Gemini: Carbon 403, Neon 429 → baja sola a Hydrogen y recuerda el escalón.
  {
    const E = entorno({ store: { "mu-bolsillo-clave": "AIzaPRUEBA" }, fetchPlan: url =>
      /carbon/.test(url) ? { status: 403 } : /neon/.test(url) ? { status: 429 } : { status: 200, lines: [gem("Respuesta conectada F-1068")] } });
    const r = await E.motor.sample([{ role: "user", content: "hola" }], {});
    ok(r.text.includes("F-1068"), "clave Gemini responde tras bajar de escalón");
    ok(E.llamadas.map(c => c.url.match(/models\/([^:]+)/)[1]).join(">") === "gemini-4-carbon>gemini-4-neon>gemini-4-hydrogen", "orden Carbon > Neon > Hydrogen");
    ok((E.store["mu-motor-escalon-gemini"] || "").startsWith("gemini-4-hydrogen|"), "recuerda Hydrogen 24 h");
    ok(E.ctx.eventos.at(-1).texto === "Gemini 4 Hydrogen · tu clave", "anuncia el modelo que respondió");
    E.llamadas.length = 0;
    await E.motor.sample("otra", {});
    ok(E.llamadas.length === 1 && /hydrogen/.test(E.llamadas[0].url), "segunda pregunta va directo al escalón recordado");
  }
  // 2. Sin clave, con sesión de Puter: Claude Opus 5.5 sin pedir nada.
  {
    const usados = [];
    const puter = { ai: { chat: async (m, o) => { usados.push(o.model); return (async function* () { yield { text: "Síntesis " }; yield { text: "con Opus" }; })(); } }, auth: { isSignedIn: () => true } };
    const E = entorno({ puter, fetchPlan: () => ({ status: 500 }) });
    const r = await E.motor.sample("pregunta", {});
    ok(r.text === "Síntesis con Opus" && usados[0] === "claude-opus-5-5", "sin clave: responde Claude Opus 5.5 vía Puter");
    ok(E.els["mu-pide"] === undefined || E.els["mu-pide"].hidden, "no se mostró ningún aviso");
  }
  // 3. Puter falla en Opus → baja a Gemini 4 Carbon dentro de Puter.
  {
    const usados = [];
    const puter = { ai: { chat: async (m, o) => { usados.push(o.model); if (o.model === "claude-opus-5-5") throw { error: { message: "sin crédito" } }; return (async function* () { yield { text: "Carbon" }; })(); } }, auth: { isSignedIn: () => true } };
    const E = entorno({ puter, fetchPlan: () => ({ status: 500 }) });
    const r = await E.motor.sample("pregunta", {});
    ok(r.text === "Carbon" && usados.join(">") === "claude-opus-5-5>gemini-4-carbon", "Puter baja de Opus a Carbon");
  }
  // 4. Puter rechazado antes → respaldo gratuito, con contexto recortado a 15.000 caracteres.
  {
    let enviado = 0;
    const E = entorno({ store: { "mu-motor-sin-puter": "1" }, fetchPlan: (url, body) => {
      enviado = body.messages.reduce((n, m) => n + m.content.length, 0);
      return /pollinations/.test(url) ? { status: 200, json: { choices: [{ message: { content: "Respuesta libre" } }] } } : { status: 500 };
    } });
    const largo = "x".repeat(40000) + " PREGUNTA: ¿qué funciona?";
    const r = await E.motor.sample([{ role: "user", content: "REGLAS" }, { role: "user", content: largo }], {});
    ok(r.text === "Respuesta libre", "sin clave ni Puter: responde el respaldo gratuito");
    ok(enviado <= 15000, `respaldo recibe ${enviado} caracteres (≤ 15.000)`);
  }
  // 5. Todo falla → recién ahí pide la clave, la guarda y repite la pregunta sola.
  {
    const E = entorno({ store: { "mu-motor-sin-puter": "1" }, fetchPlan: url =>
      /pollinations/.test(url) ? { status: 503 } : /carbon/.test(url) ? { status: 200, lines: [gem("Ya con clave")] } : { status: 500 } });
    const p = E.motor.sample("pregunta", {});
    await new Promise(r => setTimeout(r, 30));
    ok(E.els["mu-pide"] && !E.els["mu-pide"].hidden, "el aviso de clave aparece solo cuando todo falló");
    E.els["mu-pide-k"].value = "AIzaNUEVA";
    await E.els["mu-pide-si"].onclick();
    const r = await p;
    ok(r.text === "Ya con clave" && E.store["mu-bolsillo-clave"] === "AIzaNUEVA", "guarda la clave y repite la pregunta sin reescribirla");
  }
  // 6. Si el usuario rechaza la clave → sampling_disabled (Mu muestra la evidencia).
  {
    const E = entorno({ store: { "mu-motor-sin-puter": "1" }, fetchPlan: () => ({ status: 503 }) });
    const p = E.motor.sample("pregunta", {}).catch(e => e);
    await new Promise(r => setTimeout(r, 30));
    E.els["mu-pide-no"].onclick();
    const e = await p;
    ok(e.code === "sampling_disabled", "rechazar la clave deja la evidencia sin redactar");
  }
})();
