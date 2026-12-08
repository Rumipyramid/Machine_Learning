// Motor automático de Mu: se conecta solo al mejor modelo disponible y pide una clave únicamente si es imprescindible.
// Lo usan build_web.py (versión completa) y build_bolsillo.py (un solo archivo). Configuración previa: window.__MU_CFG = { tools: bool }.
//
// Orden de la cascada (de más fuerte a respaldo):
//   1. Sesión nativa de claude.ai (si la página corre dentro de claude.ai)          → la decide el shim de cada build.
//   2. Clave guardada en este navegador (Gemini AIza… / Claude sk-ant-…)           → escalera de modelos con bajada automática.
//   3. Puter.js: Claude Opus 5.5 → Gemini 4 Carbon → GPT-6.2 Sol, sin clave        → un clic para iniciar sesión gratis en Puter.
//   4. Pollinations: modelo ligero gratuito, sin clave ni registro                 → contexto recortado a 15.000 caracteres.
//   5. Solo si todo falla: pide la clave una vez, la guarda y repite la pregunta sola.
(() => {
  const CFG = window.__MU_CFG || {};
  const K = "mu-bolsillo-clave", M = "mu-bolsillo-modelo", T = "mu-motor-escalon-", SIN_PUTER = "mu-motor-sin-puter";
  const leer = k => { try { return localStorage.getItem(k) || ""; } catch { return ""; } };
  const escribir = (k, v) => { try { v ? localStorage.setItem(k, v) : localStorage.removeItem(k); } catch {} };
  const fallo = (code, message, text) => Object.assign(new Error(message), { code, message, text });
  // Antes se guardaba un modelo fijo por defecto (Hydrogen). Al estrenar el motor, todos pasan a "automático" una vez.
  if (!leer("mu-motor-v")) { escribir(M, ""); escribir("mu-motor-v", "1"); }

  const NOMBRE = {
    "gemini-4-carbon": "Gemini 4 Carbon", "gemini-4-neon": "Gemini 4 Neon", "gemini-4-hydrogen": "Gemini 4 Hydrogen",
    "gemini-3.8-flash": "Gemini 3.8 Flash", "claude-opus-5-5": "Claude Opus 5.5", "claude-sonnet-5-5": "Claude Sonnet 5.5",
    "gpt-6.2-sol": "GPT-6.2 Sol", "openai": "GPT-6 Luna (ligero)"
  };
  // Del más capaz al más accesible. Si la clave no alcanza un modelo (capa gratuita), baja solo al siguiente.
  const ESCALERA = {
    gemini: ["gemini-4-carbon", "gemini-4-neon", "gemini-4-hydrogen", "gemini-3.8-flash"],
    claude: ["claude-opus-5-5", "claude-sonnet-5-5"]
  };
  const ESCALERA_PUTER = ["claude-opus-5-5", "gemini-4-carbon", "gpt-6.2-sol"];
  const proveedor = k => k.startsWith("AIza") ? "gemini" : k.startsWith("sk-ant-") ? "claude" : "";
  const DIA = 864e5;

  // ---------- Avisos de estado (la barra superior escucha) ----------
  const estado = { texto: "", modelo: "", via: "" };
  const anunciar = (modelo, via) => {
    estado.modelo = modelo; estado.via = via;
    estado.texto = `${NOMBRE[modelo] || modelo} · ${via}`;
    dispatchEvent(new CustomEvent("mu-motor", { detail: { ...estado } }));
  };

  // ---------- 1. Gemini con razonamiento + herramientas ----------
  async function unaRondaGemini(contents, generationConfig, toolsDecl, modelo, clave, opts, acumulado) {
    const body = { contents, generationConfig };
    if (toolsDecl && toolsDecl.length) body.tools = [{ functionDeclarations: toolsDecl }];
    let res;
    try {
      res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(modelo)}:streamGenerateContent?alt=sse`, {
        method: "POST", signal: opts.signal,
        headers: { "content-type": "application/json", "x-goog-api-key": clave },
        body: JSON.stringify(body)
      });
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida", acumulado);
      throw fallo("no_backend", "Sin conexión con la API de Gemini");
    }
    if (!res.ok) {
      const det = await res.text().catch(() => "");
      if (res.status === 400 && /API_KEY_INVALID|key not valid/i.test(det)) throw fallo("bad_key", "La clave de Gemini no es válida");
      if ([401, 403, 404].includes(res.status)) throw fallo("model_unavailable", `Tu clave no alcanza ${modelo}`);
      if (res.status === 429) throw fallo("rate_limited", "Se alcanzó el límite de consultas de Gemini", acumulado);
      if (res.status >= 500) throw fallo("model_unavailable", `Gemini respondió ${res.status}`);
      throw fallo("api_error", `Gemini respondió ${res.status}: ${det.slice(0, 200)}`, acumulado);
    }
    const rd = res.body.getReader(), dec = new TextDecoder();
    let buf = "", text = acumulado, stop = "", rawParts = [];
    try {
      for (;;) {
        const { value, done } = await rd.read(); if (done) break;
        buf += dec.decode(value, { stream: true });
        let i;
        while ((i = buf.indexOf("\n")) >= 0) {
          const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
          if (!line.startsWith("data:")) continue;
          let ev; try { ev = JSON.parse(line.slice(5)); } catch { continue; }
          if (ev.error) throw fallo("api_error", ev.error.message || "Error de Gemini", text);
          const cand = (ev.candidates || [])[0];
          const parts = (cand && cand.content && cand.content.parts) || [];
          for (const p of parts) {
            rawParts.push(p);
            if (!p.thought && typeof p.text === "string" && p.text) {
              text += p.text;
              if (opts.onText) opts.onText({ text, delta: p.text });
            }
          }
          if (cand && cand.finishReason) {
            if (cand.finishReason === "MAX_TOKENS") stop = "max_tokens";
            else if (["SAFETY", "RECITATION", "PROHIBITED_CONTENT", "BLOCKLIST"].includes(cand.finishReason)) stop = "refusal";
            else stop = "end_turn";
          }
        }
      }
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida", text);
      throw e.code ? e : fallo("api_error", "Se cortó la conexión con Gemini", text);
    }
    return { text, stop, rawParts };
  }

  async function llamarGemini(messages, modelo, clave, opts = {}) {
    const contents = [];
    for (const m of messages) {
      const role = m.role === "assistant" ? "model" : "user";
      const prev = contents[contents.length - 1];
      if (prev && prev.role === role) prev.parts.push({ text: m.content });
      else contents.push({ role, parts: [{ text: m.content }] });
    }
    const thinkingLevel = opts.modelTier === "complex" ? "high" : opts.modelTier === "quick" ? "low" : "medium";
    const generationConfig = { maxOutputTokens: 16384, thinkingConfig: { thinkingLevel } };
    if (opts.jsonMode) generationConfig.responseMimeType = "application/json";
    const toolsList = (CFG.tools && !opts.jsonMode && Array.isArray(opts.tools)) ? opts.tools : [];
    const toolsDecl = toolsList.map(t => ({ name: t.name, description: t.description, parameters: t.inputSchema }));
    let text = "", stop = "";
    for (let ronda = 0; ronda < 4; ronda++) {
      const r = await unaRondaGemini(contents, generationConfig, toolsDecl, modelo, clave, opts, text);
      text = r.text; stop = r.stop;
      const calls = r.rawParts.filter(p => p && p.functionCall);
      if (!calls.length || !toolsList.length) break;
      contents.push({ role: "model", parts: r.rawParts }); // conserva thoughtSignature
      const respuestas = [];
      for (const p of calls) {
        const fc = p.functionCall, tool = toolsList.find(t => t.name === fc.name);
        let out;
        try { out = tool ? await tool.execute(fc.args || {}) : { error: "herramienta desconocida" }; }
        catch (err) { out = { error: String((err && err.message) || err) }; }
        respuestas.push({ functionResponse: { name: fc.name, response: { result: out } } });
      }
      contents.push({ role: "user", parts: respuestas });
    }
    if (stop === "refusal" && !text) throw fallo("refused", "El modelo bloqueó la respuesta");
    return { text, truncated: stop === "max_tokens" };
  }

  // ---------- 2. Claude con razonamiento adaptativo + herramientas ----------
  async function unaRondaClaude(messages, toolsDecl, effort, modelo, clave, opts, acumulado) {
    const body = { model: modelo, max_tokens: 16000, stream: true, thinking: { type: "adaptive" },
                   output_config: { effort }, fallbacks: "default", messages };
    if (toolsDecl && toolsDecl.length) body.tools = toolsDecl;
    let res;
    try {
      res = await fetch("https://api.anthropic.com/v1/messages", {
        method: "POST", signal: opts.signal,
        headers: { "content-type": "application/json", "x-api-key": clave, "anthropic-version": "2023-06-01",
                   "anthropic-beta": "server-side-fallback-2026-07-01", "anthropic-dangerous-direct-browser-access": "true" },
        body: JSON.stringify(body)
      });
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida", acumulado);
      throw fallo("no_backend", "Sin conexión con la API de Anthropic");
    }
    if (!res.ok) {
      const det = await res.text().catch(() => "");
      if (res.status === 401) throw fallo("bad_key", "La clave de Anthropic no es válida");
      if ([403, 404, 529].includes(res.status) || res.status >= 500) throw fallo("model_unavailable", `Tu clave no alcanza ${modelo}`);
      if (res.status === 429) throw fallo("rate_limited", "Demasiadas consultas seguidas", acumulado);
      throw fallo("api_error", `La API respondió ${res.status}: ${det.slice(0, 200)}`, acumulado);
    }
    const rd = res.body.getReader(), dec = new TextDecoder();
    let buf = "", text = acumulado, stop = "";
    const blocks = new Map();
    try {
      for (;;) {
        const { value, done } = await rd.read(); if (done) break;
        buf += dec.decode(value, { stream: true });
        let i;
        while ((i = buf.indexOf("\n")) >= 0) {
          const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
          if (!line.startsWith("data:")) continue;
          let ev; try { ev = JSON.parse(line.slice(5)); } catch { continue; }
          if (ev.type === "content_block_start" && ev.content_block) {
            blocks.set(ev.index, { ...ev.content_block, _json: "" });
          } else if (ev.type === "content_block_delta" && ev.delta) {
            const b = blocks.get(ev.index);
            if (ev.delta.type === "text_delta") {
              text += ev.delta.text;
              if (b) b.text = (b.text || "") + ev.delta.text;
              if (opts.onText) opts.onText({ text, delta: ev.delta.text });
            } else if (ev.delta.type === "thinking_delta" && b) b.thinking = (b.thinking || "") + ev.delta.thinking;
            else if (ev.delta.type === "signature_delta" && b) b.signature = (b.signature || "") + ev.delta.signature;
            else if (ev.delta.type === "input_json_delta" && b) b._json += ev.delta.partial_json || "";
          } else if (ev.type === "message_delta" && ev.delta && ev.delta.stop_reason) {
            stop = ev.delta.stop_reason;
          } else if (ev.type === "error") {
            throw fallo("api_error", (ev.error && ev.error.message) || "Error de la API", text);
          }
        }
      }
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida", text);
      throw e.code ? e : fallo("api_error", "Se cortó la conexión", text);
    }
    const contentBlocks = [...blocks.entries()].sort((a, b) => a[0] - b[0]).map(([, b]) => {
      if (b.type === "tool_use") {
        let inp = {}; try { inp = b._json ? JSON.parse(b._json) : (b.input || {}); } catch {}
        return { type: "tool_use", id: b.id, name: b.name, input: inp };
      }
      if (b.type === "thinking") return { type: "thinking", thinking: b.thinking || "", signature: b.signature || "" };
      return { type: "text", text: b.text || "" };
    });
    return { text, stop, contentBlocks };
  }

  async function llamarClaude(messages, modelo, clave, opts = {}) {
    const effort = opts.modelTier === "complex" ? "high" : opts.modelTier === "quick" ? "low" : "medium";
    const toolsList = (CFG.tools && !opts.jsonMode && Array.isArray(opts.tools)) ? opts.tools : [];
    const toolsDecl = toolsList.map(t => ({ name: t.name, description: t.description, input_schema: t.inputSchema }));
    const hist = messages.map(m => ({ role: m.role, content: m.content }));
    let text = "", stop = "";
    for (let ronda = 0; ronda < 4; ronda++) {
      const r = await unaRondaClaude(hist, toolsDecl, effort, modelo, clave, opts, text);
      text = r.text; stop = r.stop;
      const uses = r.contentBlocks.filter(b => b.type === "tool_use");
      if (stop !== "tool_use" || !uses.length || !toolsList.length) break;
      hist.push({ role: "assistant", content: r.contentBlocks });
      const results = [];
      for (const u of uses) {
        const tool = toolsList.find(t => t.name === u.name);
        let out, isErr = false;
        try { out = tool ? await tool.execute(u.input || {}) : "herramienta desconocida"; }
        catch (err) { out = String((err && err.message) || err); isErr = true; }
        results.push({ type: "tool_result", tool_use_id: u.id, content: typeof out === "string" ? out : JSON.stringify(out), is_error: isErr });
      }
      hist.push({ role: "user", content: results });
    }
    if (stop === "refusal" && !text) throw fallo("refused", "El modelo no quiso responder");
    return { text, truncated: stop === "max_tokens" };
  }

  // Escalera con la clave guardada: prueba el modelo más capaz y baja solo si la clave no lo alcanza.
  // Recuerda el escalón que funcionó (24 h) para no repetir intentos fallidos en cada pregunta.
  async function conClave(messages, opts) {
    const clave = leer(K), prov = proveedor(clave);
    if (!prov) throw fallo("no_backend", "No hay clave guardada");
    const elegido = leer(M);
    let lista = elegido && elegido !== "auto" && ESCALERA[prov].includes(elegido) ? [elegido] : ESCALERA[prov].slice();
    if (lista.length > 1) {
      const [mod, t] = leer(T + prov).split("|");
      if (mod && lista.includes(mod) && Date.now() - Number(t || 0) < DIA) lista = lista.slice(lista.indexOf(mod));
    }
    let ultimo = null;
    for (let i = 0; i < lista.length; i++) {
      const mod = lista[i], quedan = i < lista.length - 1;
      try {
        const r = prov === "gemini" ? await llamarGemini(messages, mod, clave, opts) : await llamarClaude(messages, mod, clave, opts);
        if (lista.length > 1) escribir(T + prov, `${mod}|${Date.now()}`);
        anunciar(mod, "tu clave");
        return r;
      } catch (e) {
        const bajar = e.code === "model_unavailable" || (e.code === "rate_limited" && !e.text);
        if (bajar && quedan) { ultimo = e; continue; }
        throw e;
      }
    }
    throw ultimo || fallo("bad_key", "La clave no alcanza ningún modelo");
  }

  // ---------- 3. Puter.js: modelos de frontera sin clave (el usuario inicia sesión gratis una vez) ----------
  let puterP = null;
  const cargarPuter = () => puterP || (puterP = new Promise((ok, ko) => {
    if (window.puter && window.puter.ai) return ok(window.puter);
    const s = document.createElement("script");
    s.src = "https://js.puter.com/v2/"; s.async = true;
    s.onload = () => window.puter && window.puter.ai ? ok(window.puter) : ko(fallo("no_backend", "Puter no cargó"));
    s.onerror = () => { puterP = null; ko(fallo("no_backend", "Puter no cargó")); };
    document.head.append(s);
  }));

  async function conPuter(messages, opts) {
    if (leer(SIN_PUTER)) throw fallo("no_backend", "Puter desactivado por el usuario");
    const puter = await cargarPuter();
    let dentro = false;
    try { dentro = !!(puter.auth && puter.auth.isSignedIn()); } catch {}
    if (!dentro) {
      // El inicio de sesión abre una ventana: necesita un clic real del usuario, por eso se ofrece con un botón.
      const quiere = await preguntar({
        titulo: "CONECTAR MODELO SIN CLAVE",
        texto: "Mu puede razonar con Claude Opus 5.5 o Gemini 4 Carbon sin clave de API, a través de Puter (cuenta gratuita, un clic). Se hace una sola vez.",
        si: "Conectar con Puter", no: "Ahora no",
        alSi: () => puter.auth.signIn()
      });
      if (!quiere) { escribir(SIN_PUTER, "1"); throw fallo("no_backend", "El usuario no quiso Puter"); }
    }
    let ultimo = null;
    const msgs = messages.map(m => ({ role: m.role, content: m.content }));
    for (const mod of ESCALERA_PUTER) {
      let text = "";
      try {
        const resp = await puter.ai.chat(msgs, { model: mod, stream: true });
        for await (const part of resp) {
          if (opts.signal && opts.signal.aborted) throw fallo("cancelled", "Detenida", text);
          const d = (part && typeof part.text === "string") ? part.text : "";
          if (d) { text += d; if (opts.onText) opts.onText({ text, delta: d }); }
        }
        if (!text.trim()) throw fallo("model_unavailable", "Respuesta vacía");
        anunciar(mod, "Puter, sin clave");
        return { text, truncated: false };
      } catch (e) {
        if (e && (e.code === "cancelled" || text)) throw e.code ? e : fallo("api_error", "Se cortó la conexión con Puter", text);
        ultimo = e; continue;
      }
    }
    throw fallo("no_backend", (ultimo && (ultimo.message || (ultimo.error && ultimo.error.message))) || "Puter no respondió");
  }

  // ---------- 4. Pollinations: respaldo gratuito sin registro (modelo ligero, contexto recortado) ----------
  const TOPE_LIBRE = 15000;
  function recortar(messages) {
    const total = messages.reduce((n, m) => n + m.content.length, 0);
    if (total <= TOPE_LIBRE) return messages;
    const reglas = messages[0].content.slice(0, 3000);
    const ultimo = messages[messages.length - 1].content;
    const resto = TOPE_LIBRE - reglas.length - 200;
    // El expediente va al inicio del último mensaje y la PREGUNTA al final: se conservan ambos extremos.
    const cuerpo = ultimo.length <= resto ? ultimo
      : ultimo.slice(0, Math.floor(resto * 0.7)) + "\n[…expediente recortado…]\n" + ultimo.slice(-Math.floor(resto * 0.3));
    return messages.length > 1 ? [{ role: "user", content: reglas }, { role: "user", content: cuerpo }] : [{ role: "user", content: cuerpo }];
  }

  async function conLibre(messages, opts) {
    let res;
    try {
      res = await fetch("https://text.pollinations.ai/openai", {
        method: "POST", signal: opts.signal, headers: { "content-type": "application/json" },
        body: JSON.stringify({ model: "openai", messages: recortar(messages) })
      });
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida");
      throw fallo("no_backend", "Sin conexión con el respaldo gratuito");
    }
    if (!res.ok) throw fallo("no_backend", `El respaldo gratuito respondió ${res.status}`);
    let j; try { j = await res.json(); } catch { throw fallo("no_backend", "Respuesta ilegible del respaldo"); }
    const text = (((j.choices || [])[0] || {}).message || {}).content || "";
    if (!text.trim()) throw fallo("no_backend", "Respuesta vacía del respaldo");
    if (opts.onText) opts.onText({ text, delta: text });
    anunciar("openai", "gratis sin clave, contexto recortado");
    return { text, truncated: false };
  }

  // ---------- 5. Último recurso: pedir la clave una vez ----------
  async function pedirClave() {
    let clave = "";
    const ok = await preguntar({
      titulo: "FALTA UN MODELO",
      texto: "Ningún modelo automático respondió. Pega una clave gratuita de Google Gemini (AIza…) o de Claude (sk-ant-…). Se guarda solo en este navegador y Mu repite tu pregunta sola.",
      campo: true, si: "Usar esta clave", no: "Ver solo la evidencia",
      enlace: ["Obtener clave gratuita de Gemini ↗", "https://aistudio.google.com/apikey"],
      alSi: v => { clave = v; }
    });
    if (!ok || !proveedor(clave)) throw fallo("sampling_disabled", "Sin modelo disponible");
    escribir(K, clave);
    dispatchEvent(new CustomEvent("mu-motor", { detail: { ...estado } }));
  }

  // ---------- Router ----------
  async function llamar(input, opts = {}) {
    if (!navigator.onLine) throw fallo("sampling_disabled", "Sin conexión");
    const messages = (typeof input === "string" ? [{ role: "user", content: input }] : input)
      .map(t => ({ role: t.role === "assistant" ? "assistant" : "user", content: String(t.content) }));
    const pasos = [];
    if (proveedor(leer(K))) pasos.push(conClave);
    pasos.push(conPuter, conLibre);
    let ultimo = null;
    for (const paso of pasos) {
      try { return await paso(messages, opts); }
      catch (e) {
        // No se cambia de modelo a mitad de una respuesta, ni si el usuario la detuvo o el modelo se negó.
        if (!e || e.code === "cancelled" || e.code === "refused" || e.text) throw e;
        ultimo = e;
      }
    }
    await pedirClave();
    try { return await conClave(messages, opts); }
    catch (e) { if (e && (e.code === "bad_key" || e.code === "model_unavailable")) throw fallo("sampling_disabled", e.message); throw e || ultimo; }
  }

  const sample = (input, opts) => llamar(input, opts);
  sample.json = async (input, opts) => {
    const { text } = await llamar(input, { ...(opts || {}), jsonMode: true });
    const t = text.replace(/```(?:json)?/g, ""), a = t.indexOf("{"), b = t.lastIndexOf("}");
    try { return JSON.parse(t.slice(a, b + 1)); } catch { throw fallo("invalid_json", "La respuesta no era JSON", text); }
  };
  sample.limits = async () => ({ tools: !!CFG.tools, images: false });

  // ---------- Interfaz mínima: una línea de estado + aviso emergente solo cuando hace falta ----------
  let resolverAviso = null;
  function preguntar({ titulo, texto, si, no, campo, enlace, alSi }) {
    return new Promise(ok => {
      const box = document.getElementById("mu-pide");
      if (!box) return ok(false);
      if (resolverAviso) resolverAviso(false);
      box.innerHTML = `<b>${titulo}</b><p>${texto}</p>`
        + (campo ? `<input id="mu-pide-k" type="password" autocomplete="off" placeholder="AIza… o sk-ant-…">` : "")
        + (enlace ? `<p><a href="${enlace[1]}" target="_blank" rel="noopener">${enlace[0]}</a></p>` : "")
        + `<button type="button" id="mu-pide-si">${si}</button><button type="button" id="mu-pide-no" class="sec">${no}</button><span id="mu-pide-e"></span>`;
      box.hidden = false;
      const cerrar = v => { box.hidden = true; box.innerHTML = ""; resolverAviso = null; ok(v); };
      resolverAviso = cerrar;
      document.getElementById("mu-pide-no").onclick = () => cerrar(false);
      document.getElementById("mu-pide-si").onclick = async () => {
        try {
          if (campo) {
            const v = document.getElementById("mu-pide-k").value.trim();
            if (!proveedor(v)) { document.getElementById("mu-pide-e").textContent = " La clave debe empezar por AIza… o sk-ant-…"; return; }
            alSi(v);
          } else await alSi();
          cerrar(true);
        } catch { cerrar(false); }
      };
      const k = document.getElementById("mu-pide-k"); if (k) k.focus();
    });
  }

  function montarInterfaz() {
    const css = document.createElement("style");
    css.textContent = `
#mu-motor{display:flex;justify-content:space-between;align-items:center;gap:10px;border:2px solid var(--fg,#000);padding:6px 10px;margin:8px auto 0;max-width:860px;font-family:var(--mono,monospace);font-size:12px}
#mu-motor b{font-family:var(--display,Impact,sans-serif);letter-spacing:.05em;font-weight:400;font-size:14px}
#mu-local{border:2px solid var(--fg,#000);border-top:0;padding:0 10px;margin:0 auto 8px;max-width:860px;font-family:var(--mono,monospace);font-size:12px}
#mu-local:not([open]){display:none}
#mu-local summary{cursor:pointer;font-family:var(--display,Impact,sans-serif);letter-spacing:.05em;font-size:14px;padding:6px 0}
#mu-local a,#mu-pide a{color:inherit;font-weight:700}
#mu-local label{display:block;margin:8px 0}
#mu-local input,#mu-local select,#mu-pide input{display:block;width:100%;max-width:520px;margin:3px 0 6px;font:inherit;padding:5px 6px;border:2px solid var(--fg,#000);background:var(--bg,#fff);color:var(--fg,#000);border-radius:0}
#mu-motor button,#mu-local button,#mu-pide button{font:inherit;font-weight:700;padding:4px 10px;border:2px solid var(--fg,#000);background:var(--fg,#000);color:var(--bg,#fff);border-radius:0;cursor:pointer;margin:4px 6px 4px 0}
#mu-motor button.sec,#mu-local button.sec,#mu-pide button.sec{background:transparent;color:var(--fg,#000)}
#mu-pide{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:50;width:min(560px,calc(100% - 24px));background:var(--bg,#fff);color:var(--fg,#000);border:3px solid var(--acc,#ff3b00);padding:10px 12px;font-family:var(--mono,monospace);font-size:13px}
#mu-pide b{font-family:var(--display,Impact,sans-serif);letter-spacing:.05em;font-weight:400;font-size:16px;color:var(--acc,#ff3b00)}
#mu-pide-e{color:var(--acc,#ff3b00);font-weight:700}`;
    document.head.append(css);
    const bar = document.createElement("div"); bar.id = "mu-motor";
    bar.innerHTML = `<span><b>MOTOR AUTOMÁTICO</b> · <span id="mu-motor-e"></span></span><button type="button" id="mu-motor-aj" class="sec">AJUSTES</button>`;
    const p = document.createElement("details"); p.id = "mu-local"; // cerrado siempre al abrir la página
    p.innerHTML = `<summary>AJUSTES DEL MOTOR (OPCIONAL)</summary>
      <p>No necesitas configurar nada: Mu elige solo el mejor modelo disponible. Aquí puedes fijar un modelo o usar tu propia clave.
      · <a href="${CFG.base ?? "../"}mu.html">Panel Mu ↗</a> · <a href="${CFG.base ?? "../"}index.html">Todos los instrumentos ↗</a></p>
      <label>Clave propia (opcional: Gemini <code>AIza…</code> o Claude <code>sk-ant-…</code>) <input id="mu-k" type="password" autocomplete="off" placeholder="vacío = automático sin clave"></label>
      <label>Modelo <select id="mu-m">
        <option value="auto">Automático: el mejor disponible (recomendado)</option>
        <optgroup label="Google · Gemini (requiere clave AIza…)">
          <option value="gemini-4-carbon">Gemini 4 Carbon (máximo razonamiento)</option>
          <option value="gemini-4-neon">Gemini 4 Neon (razonamiento profundo)</option>
          <option value="gemini-4-hydrogen">Gemini 4 Hydrogen (capa gratuita)</option>
          <option value="gemini-3.8-flash">Gemini 3.8 Flash (capa gratuita)</option>
        </optgroup>
        <optgroup label="Anthropic · Claude (requiere clave sk-ant-…)">
          <option value="claude-opus-5-5">Claude Opus 5.5</option>
          <option value="claude-sonnet-5-5">Claude Sonnet 5.5</option>
        </optgroup>
      </select></label>
      <div id="mu-acciones"><button type="button" id="mu-g">Guardar</button><button type="button" id="mu-b" class="sec">Borrar clave</button><button type="button" id="mu-pu" class="sec">Reactivar Puter</button></div>`;
    const pide = document.createElement("div"); pide.id = "mu-pide"; pide.hidden = true;
    document.body.prepend(bar, p);
    document.body.append(pide);
    const $ = id => document.getElementById(id);
    const pintar = () => {
      const k = leer(K), prov = proveedor(k), sel = leer(M) || "auto";
      $("mu-m").value = sel;
      let t;
      if (!navigator.onLine) t = "sin conexión: Mu muestra la evidencia ordenada";
      else if (estado.texto) t = "responde " + estado.texto;
      else if (prov) t = `tu clave de ${prov === "gemini" ? "Gemini" : "Claude"} · ${sel === "auto" ? "se usa el modelo más capaz que alcance" : NOMBRE[sel]}`;
      else if (!leer(SIN_PUTER)) t = "sin clave · al preguntar se conecta a Claude Opus 5.5 vía Puter (gratis)";
      else t = "sin clave · respaldo gratuito ligero (puedes reactivar Puter en AJUSTES)";
      $("mu-motor-e").textContent = t;
    };
    $("mu-motor-aj").onclick = () => { p.open = !p.open; };
    $("mu-g").onclick = () => {
      const nueva = $("mu-k").value.trim();
      if (nueva && !proveedor(nueva)) { $("mu-motor-e").textContent = "la clave debe empezar por AIza… o sk-ant-…"; return; }
      if (nueva) escribir(K, nueva);
      escribir(M, $("mu-m").value === "auto" ? "" : $("mu-m").value);
      $("mu-k").value = ""; estado.texto = ""; pintar(); p.open = false;
    };
    $("mu-b").onclick = () => { escribir(K, ""); escribir(T + "gemini", ""); escribir(T + "claude", ""); estado.texto = ""; pintar(); };
    $("mu-pu").onclick = () => { escribir(SIN_PUTER, ""); estado.texto = ""; pintar(); };
    addEventListener("mu-motor", pintar); addEventListener("online", pintar); addEventListener("offline", pintar);
    pintar();
  }
  addEventListener("DOMContentLoaded", montarInterfaz);

  window.__muMotor = { sample, leer, escribir, K, M };
})();
