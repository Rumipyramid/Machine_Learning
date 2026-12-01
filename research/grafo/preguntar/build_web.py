#!/usr/bin/env python3
"""Construye la versión web COMPLETA de "Pregúntale a Mu" en un directorio destino (p. ej. dist/pages/preguntar/).

A diferencia de Mu de bolsillo (mu-bolsillo.html, un único HTML recortado para uso sin red):
  1. Sirve `index.html` separado de `mu-corpus.json` (carga limpia por red y caché independiente).
  2. Activa las herramientas agénticas de Mu (`tools: true`: `buscar_en_mu` y `leer_fuente`) tanto en Google Gemini
     (`functionDeclarations` conservando `thoughtSignature`) como en Anthropic Claude (`tool_use`).
  3. Activa la base de datos persistente en navegador (`consultas`, `temas`, `usos`), habilitando en vivo:
     - BACKLOG DE TEMAS y la alerta automática de PROTOCOLO (>3 consultas sin cobertura)
     - IMPACTO MEDIDO (nivel N7) y los botones "¿Te sirvió?" + registro de decisiones debajo de cada respuesta
     - Exportación en un clic del archivo JSON de impacto.
  4. Conecta el panel superior de modelos (Google Gemini 4 / 3.8 y Anthropic Claude) + enlace directo al Panel Mu completo.

Uso: python3 research/grafo/preguntar/build_web.py --out dist/pages/preguntar
"""
import argparse
import shutil
from pathlib import Path

H = Path(__file__).resolve().parent

SHIM_COMPLETO = r"""
<script>
// Versión web completa de Mu: modelos de razonamiento (Gemini / Claude) + herramientas agénticas + DB de backlog e impacto N7.
(() => {
  const K = "mu-bolsillo-clave", M = "mu-bolsillo-modelo", UID_K = "mu-web-uid";
  const leer = k => { try { return localStorage.getItem(k) || ""; } catch { return ""; } };
  const escribir = (k, v) => { try { v ? localStorage.setItem(k, v) : localStorage.removeItem(k); } catch {} };
  const modeloEfectivo = (clave, guardado) => {
    if (clave.startsWith("AIza") && (!guardado || guardado.startsWith("claude-"))) return "gemini-4-hydrogen";
    if (clave.startsWith("sk-ant-") && (!guardado || guardado.startsWith("gemini-"))) return "claude-opus-5-5";
    return guardado || (clave.startsWith("sk-ant-") ? "claude-opus-5-5" : "gemini-4-hydrogen");
  };
  const fallo = (code, message, text) => Object.assign(new Error(message), { code, message, text });

  // ---------- 1. Gemini con razonamiento + llamadas a herramientas (buscar_en_mu, leer_fuente) ----------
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
      throw fallo("sampling_disabled", "Sin conexión con la API de Gemini");
    }
    if (!res.ok) {
      const det = await res.text().catch(() => "");
      if (res.status === 400 && /API_KEY_INVALID|key not valid/i.test(det)) throw fallo("sampling_disabled", "La clave de Gemini no es válida");
      if (res.status === 401 || res.status === 403) throw fallo("sampling_disabled", "La clave de Gemini no tiene permiso para este modelo");
      if (res.status === 429) throw fallo("rate_limited", "Se alcanzó el límite de consultas de Gemini; espera unos segundos", acumulado);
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
    const toolsList = (!opts.jsonMode && Array.isArray(opts.tools)) ? opts.tools : [];
    const toolsDecl = toolsList.map(t => ({ name: t.name, description: t.description, parameters: t.inputSchema }));

    let text = "", stop = "";
    for (let ronda = 0; ronda < 4; ronda++) {
      const r = await unaRondaGemini(contents, generationConfig, toolsDecl, modelo, clave, opts, text);
      text = r.text; stop = r.stop;
      const calls = r.rawParts.filter(p => p && p.functionCall);
      if (!calls.length || !toolsList.length) break;
      contents.push({ role: "model", parts: r.rawParts });
      const respuestas = [];
      for (const p of calls) {
        const fc = p.functionCall;
        const tool = toolsList.find(t => t.name === fc.name);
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

  // ---------- 2. Claude con razonamiento adaptativo + llamadas a herramientas ----------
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
      throw fallo("sampling_disabled", "Sin conexión con la API de Anthropic");
    }
    if (!res.ok) {
      const det = await res.text().catch(() => "");
      if (res.status === 401 || res.status === 403) throw fallo("sampling_disabled", "La clave de Anthropic no es válida");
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
            } else if (ev.delta.type === "thinking_delta" && b) {
              b.thinking = (b.thinking || "") + ev.delta.thinking;
            } else if (ev.delta.type === "signature_delta" && b) {
              b.signature = (b.signature || "") + ev.delta.signature;
            } else if (ev.delta.type === "input_json_delta" && b) {
              b._json += ev.delta.partial_json || "";
            }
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
    const toolsList = (!opts.jsonMode && Array.isArray(opts.tools)) ? opts.tools : [];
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

  async function llamar(input, opts = {}) {
    const clave = leer(K);
    if (!clave) throw fallo("sampling_disabled", "Falta la clave de la API");
    const modelo = modeloEfectivo(clave, leer(M));
    const messages = (typeof input === "string" ? [{ role: "user", content: input }] : input)
      .map(t => ({ role: t.role === "assistant" ? "assistant" : "user", content: String(t.content) }));
    return modelo.startsWith("gemini-")
      ? llamarGemini(messages, modelo, clave, opts)
      : llamarClaude(messages, modelo, clave, opts);
  }

  const sample = (input, opts) => llamar(input, opts);
  sample.json = async (input, opts) => {
    const { text } = await llamar(input, { ...(opts || {}), jsonMode: true });
    const t = text.replace(/```(?:json)?/g, ""), a = t.indexOf("{"), b = t.lastIndexOf("}");
    try { return JSON.parse(t.slice(a, b + 1)); } catch { throw fallo("invalid_json", "La respuesta no era JSON", text); }
  };
  sample.limits = async () => ({ tools: true, images: false });

  // ---------- 3. Base de datos completa en navegador (Backlog de Temas + Protocolo + Impacto N7) ----------
  const oyentes = new Set();
  const avisar = () => setTimeout(() => oyentes.forEach(f => f()), 20);
  const colKey = c => `mu-web-col-${c}`;
  const leerCol = c => { try { return JSON.parse(localStorage.getItem(colKey(c)) || "{}"); } catch { return {}; } };
  const guardarCol = (c, obj) => { try { localStorage.setItem(colKey(c), JSON.stringify(obj)); } catch {} avisar(); };
  const nuevoId = () => "w_" + Date.now().toString(36) + "_" + Math.random().toString(36).slice(2, 9);

  function coleccion(col, filtros = [], orden = null, tope = 0) {
    const leerDocs = async () => {
      const raw = leerCol(col);
      let docs = Object.entries(raw).map(([id, data]) => ({ id, data }))
        .filter(d => filtros.every(([f, , v]) => d.data && d.data[f] === v));
      if (orden) {
        docs.sort((a, b) => String((a.data || {})[orden[0]] || "").localeCompare(String((b.data || {})[orden[0]] || "")) * (orden[1] === "desc" ? -1 : 1));
      }
      if (tope) docs = docs.slice(0, tope);
      const ds = docs.map(d => ({ id: d.id, data: () => d.data }));
      return { docs: ds, size: ds.length };
    };
    return {
      where: (f, o, v) => coleccion(col, [...filtros, [f, o, v]], orden, tope),
      orderBy: (f, dir) => coleccion(col, filtros, [f, dir || "asc"], tope),
      limit: n => coleccion(col, filtros, orden, n),
      get: leerDocs,
      onSnapshot(cb, err) {
        let vivo = true;
        const tic = () => vivo && leerDocs().then(cb).catch(e => err && err(e));
        oyentes.add(tic); tic();
        return () => { vivo = false; oyentes.delete(tic); };
      },
      add: async data => {
        const id = nuevoId(), raw = leerCol(col);
        raw[id] = data || {};
        guardarCol(col, raw);
        return { id };
      },
      doc: id => ({
        get: async () => {
          const raw = leerCol(col), ex = Object.prototype.hasOwnProperty.call(raw, id);
          return { exists: ex, data: () => (ex ? raw[id] : null) };
        },
        set: async data => { const raw = leerCol(col); raw[id] = data || {}; guardarCol(col, raw); },
        update: async data => { const raw = leerCol(col); raw[id] = { ...(raw[id] || {}), ...(data || {}) }; guardarCol(col, raw); }
      })
    };
  }
  const DB = { collection: n => coleccion(n) };
  let uid = leer(UID_K);
  if (!uid) { uid = "u_web_" + Math.random().toString(36).slice(2, 12); escribir(UID_K, uid); }
  const USER = { id: async () => uid, can: async () => true, isOwner: () => true, canEdit: () => true };
  const listo = () => navigator.onLine && !!leer(K);

  window.claude = {
    use: async n => n === "db" ? DB : n === "user" ? USER : n === "sample" ? (listo() ? sample : null) : null
  };

  // ---------- 4. Barra superior de la versión completa ----------
  addEventListener("DOMContentLoaded", () => {
    const p = document.createElement("details"); p.id = "mu-local";
    if (!leer(K)) p.open = true;
    p.innerHTML = `<summary>MU COMPLETO · MODELO, HERRAMIENTAS AGÉNTICAS Y REGISTRO N7</summary>
      <p>Versión completa conectada a <code>mu-corpus.json</code> con herramientas activas (<code>buscar_en_mu</code>, <code>leer_fuente</code>), Backlog de Temas, Protocolo e Impacto Medido.
      Conecta Google Gemini (<a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">obtener clave gratuita AIza… en Google AI Studio ↗</a>) o Claude (<code>sk-ant-…</code>).
      · <a href="../mu.html">Abrir Panel Mu (10 secciones) ↗</a> · <a href="../index.html">Todos los instrumentos ↗</a></p>
      <label>Clave de la API (Gemini <code>AIza…</code> o Claude <code>sk-ant-…</code>) <input id="mu-k" type="password" autocomplete="off" placeholder="AIza… o sk-ant-…"></label>
      <label>Modelo <select id="mu-m">
        <optgroup label="Google DeepMind · Gemini (razonamiento + herramientas + redacción)">
          <option value="gemini-4-hydrogen">Gemini 4 Hydrogen — razonamiento rápido (capa gratuita)</option>
          <option value="gemini-3.8-flash">Gemini 3.8 Flash — razonamiento ágil (capa gratuita)</option>
          <option value="gemini-4-neon">Gemini 4 Neon — razonamiento profundo</option>
          <option value="gemini-4-carbon">Gemini 4 Carbon — máximo razonamiento</option>
        </optgroup>
        <optgroup label="Anthropic · Claude">
          <option value="claude-opus-5-5">Claude Opus 5.5 (el más capaz)</option>
          <option value="claude-sonnet-5-5">Claude Sonnet 5.5 (más barato)</option>
        </optgroup>
      </select></label>
      <button type="button" id="mu-g">Guardar y activar</button>
      <button type="button" id="mu-b" class="sec">Borrar clave</button>
      <button type="button" id="mu-exp" class="sec">Exportar datos N7 (.json)</button>
      <p id="mu-e"></p>`;
    document.body.prepend(p);
    const $ = id => document.getElementById(id);
    const estado = () => {
      const k = leer(K), mod = modeloEfectivo(k, leer(M));
      if (mod && $("mu-m").value !== mod) $("mu-m").value = mod;
      $("mu-e").textContent = (navigator.onLine ? "En línea" : "Sin conexión")
        + " · herramientas agénticas activas · registro local N7 activo · "
        + (navigator.onLine && k ? "Mu razona y redacta con " + (($("mu-m").selectedOptions[0] || {}).text || mod) : "pega tu clave arriba para activar el razonamiento");
    };
    $("mu-m").value = modeloEfectivo(leer(K), leer(M));
    $("mu-k").addEventListener("input", () => {
      const v = $("mu-k").value.trim();
      if (v.startsWith("AIza") && $("mu-m").value.startsWith("claude-")) $("mu-m").value = "gemini-4-hydrogen";
      else if (v.startsWith("sk-ant-") && $("mu-m").value.startsWith("gemini-")) $("mu-m").value = "claude-opus-5-5";
    });
    $("mu-g").onclick = () => {
      const nueva = $("mu-k").value.trim();
      const clave = nueva || leer(K);
      if (nueva) escribir(K, nueva);
      const elegido = modeloEfectivo(clave, $("mu-m").value);
      $("mu-m").value = elegido;
      escribir(M, elegido);
      $("mu-k").value = "";
      estado();
      if (clave) p.open = false;
    };
    $("mu-b").onclick = () => { escribir(K, ""); estado(); p.open = true; };
    $("mu-exp").onclick = () => {
      const dump = { consultas: leerCol("consultas"), temas: leerCol("temas"), usos: leerCol("usos"), exportado: new Date().toISOString() };
      const blob = new Blob([JSON.stringify(dump, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = `mu-impacto-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
    };
    addEventListener("online", estado); addEventListener("offline", estado); estado();
  });
})();
</script>
<style>
#mu-local{border:2px solid var(--fg,#000);padding:8px 12px;margin:8px auto;max-width:860px;font-family:var(--mono,monospace);font-size:13px}
#mu-local summary{cursor:pointer;font-family:var(--display,Impact,sans-serif);letter-spacing:.05em;font-size:16px}
#mu-local a{color:inherit;font-weight:700}
#mu-local label{display:block;margin:8px 0}#mu-local input,#mu-local select{display:block;width:100%;max-width:520px;margin-top:3px;font:inherit;padding:5px 6px;border:2px solid var(--fg,#000);background:var(--bg,#fff);color:var(--fg,#000);border-radius:0}
#mu-local button{font:inherit;font-weight:700;padding:5px 12px;border:2px solid var(--fg,#000);background:var(--fg,#000);color:var(--bg,#fff);border-radius:0;cursor:pointer;margin:4px 6px 0 0}
#mu-local button.sec{background:transparent;color:var(--fg,#000)}
#mu-e{color:var(--acc,#ff3b00);font-weight:700;margin:8px 0 2px}
</style>
"""

CAMBIOS = [
    ("sampleChecked = true;", "sampleChecked = !!sample;"),
    ('"Para que Mu redacte una respuesta, abre esta página en claude.ai con tu sesión iniciada."',
     '"Falta conectar la clave en la barra superior (MU COMPLETO): pega tu clave gratuita de Google Gemini (AIza…) o de Claude (sk-ant-…) para razonar y redactar."'),
    ('sampling_disabled: "Claude no está disponible para esta cuenta. Mu solo puede mostrarte los fragmentos que encontró."',
     'sampling_disabled: "No se pudo conectar con el modelo (revisa la clave en la barra superior). Mu muestra la evidencia encontrada."'),
    ('Cada pregunta usa tu cuenta de Claude: la primera vez te pedirá permiso.',
     'Versión completa activa: Mu razona en dos pasos, usa herramientas sobre el índice completo y registra Backlog e Impacto N7.'),
]


def build_web(out_dir: Path):
    corpus_src = H / "mu-corpus.json"
    if not corpus_src.exists():
        raise SystemExit("Falta mu-corpus.json: ejecuta primero python3 research/grafo/preguntar/build_corpus.py")
    out_dir.mkdir(parents=True, exist_ok=True)
    page = (H / "index.html").read_text(encoding="utf-8")
    for a, b in CAMBIOS:
        if a not in page:
            raise SystemExit(f"no se encontró en index.html: {a[:60]}")
        page = page.replace(a, b)
    html = (
        '<!doctype html><html lang="es"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"{SHIM_COMPLETO}</head><body>{page}</body></html>"
    )
    (out_dir / "index.html").write_text(html, encoding="utf-8")
    shutil.copy2(corpus_src, out_dir / "mu-corpus.json")
    print(f"ok: versión completa en {out_dir} · index.html ({len(html) // 1024} KB) + mu-corpus.json ({corpus_src.stat().st_size // 1024} KB)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(H.parent.parent.parent / "dist" / "pages" / "preguntar"))
    args = ap.parse_args()
    build_web(Path(args.out).resolve())


if __name__ == "__main__":
    main()
