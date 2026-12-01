#!/usr/bin/env python3
"""Mu de bolsillo: un solo archivo HTML que funciona sin internet y, cuando hay conexión, razona y redacta con Gemini o Claude.

Toma la página de "Pregúntale a Mu" (index.html) sin duplicarla y le hace tres cambios:
  1. Mete el cerebro (mu-corpus.json) dentro del archivo, así no descarga nada.
  2. Reemplaza la conexión de claude.ai por llamadas directas a Google Gemini (AI Studio) o Anthropic (Claude)
     con la clave del usuario, guardada solo en su navegador. Sin conexión o sin clave, muestra la evidencia ordenada.
  3. Agrega un panel "Modelo" con detección automática de proveedor (AIza… → Gemini · sk-ant-… → Claude)
     y niveles de razonamiento conectados a los dos pasos de Mu (planificación en alto, redacción y Criterio en medio).

Uso: python3 research/grafo/preguntar/build_bolsillo.py   (después de build_corpus.py)
Salida: research/grafo/preguntar/mu-bolsillo.html (no se versiona: pesa lo mismo que el corpus).
"""
from pathlib import Path

H = Path(__file__).resolve().parent
OUT = H / "mu-bolsillo.html"

SHIM = r"""
<script>
// Puente local: conecta window.claude con Google Gemini (razonamiento + redacción) o Anthropic Claude desde el navegador.
(() => {
  const K = "mu-bolsillo-clave", M = "mu-bolsillo-modelo";
  const leer = k => { try { return localStorage.getItem(k) || ""; } catch { return ""; } };
  const modeloEfectivo = (clave, guardado) => {
    if (clave.startsWith("AIza") && (!guardado || guardado.startsWith("claude-"))) return "gemini-4-hydrogen";
    if (clave.startsWith("sk-ant-") && (!guardado || guardado.startsWith("gemini-"))) return "claude-opus-5-5";
    return guardado || (clave.startsWith("sk-ant-") ? "claude-opus-5-5" : "gemini-4-hydrogen");
  };
  window.__muLocal = { K, M, leer, modeloEfectivo };
  const fallo = (code, message, text) => Object.assign(new Error(message), { code, message, text });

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
    let res;
    try {
      res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(modelo)}:streamGenerateContent?alt=sse`, {
        method: "POST", signal: opts.signal,
        headers: { "content-type": "application/json", "x-goog-api-key": clave },
        body: JSON.stringify({ contents, generationConfig })
      });
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida");
      throw fallo("sampling_disabled", "Sin conexión con la API de Gemini");
    }
    if (!res.ok) {
      const det = await res.text().catch(() => "");
      if (res.status === 400 && /API_KEY_INVALID|key not valid/i.test(det)) throw fallo("sampling_disabled", "La clave de Gemini no es válida");
      if (res.status === 401 || res.status === 403) throw fallo("sampling_disabled", "La clave de Gemini no tiene permiso para este modelo");
      if (res.status === 429) throw fallo("rate_limited", "Se alcanzó el límite de consultas de Gemini; espera unos segundos");
      throw fallo("api_error", `Gemini respondió ${res.status}: ${det.slice(0, 200)}`);
    }
    const rd = res.body.getReader(), dec = new TextDecoder();
    let buf = "", text = "", stop = "";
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
    if (stop === "refusal" && !text) throw fallo("refused", "El modelo bloqueó la respuesta");
    return { text, truncated: stop === "max_tokens" };
  }

  async function llamarClaude(messages, modelo, clave, opts = {}) {
    const effort = opts.modelTier === "complex" ? "high" : opts.modelTier === "quick" ? "low" : "medium";
    let res;
    try {
      res = await fetch("https://api.anthropic.com/v1/messages", {
        method: "POST", signal: opts.signal,
        headers: { "content-type": "application/json", "x-api-key": clave, "anthropic-version": "2023-06-01",
                   "anthropic-beta": "server-side-fallback-2026-07-01", "anthropic-dangerous-direct-browser-access": "true" },
        body: JSON.stringify({ model: modelo, max_tokens: 16000, stream: true, thinking: { type: "adaptive" },
                               output_config: { effort }, fallbacks: "default", messages })
      });
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida");
      throw fallo("sampling_disabled", "Sin conexión con la API de Anthropic");
    }
    if (!res.ok) {
      const det = await res.text().catch(() => "");
      if (res.status === 401 || res.status === 403) throw fallo("sampling_disabled", "La clave de Anthropic no es válida");
      if (res.status === 429) throw fallo("rate_limited", "Demasiadas consultas seguidas");
      throw fallo("api_error", `La API respondió ${res.status}: ${det.slice(0, 200)}`);
    }
    const rd = res.body.getReader(), dec = new TextDecoder();
    let buf = "", text = "", stop = "";
    try {
      for (;;) {
        const { value, done } = await rd.read(); if (done) break;
        buf += dec.decode(value, { stream: true });
        let i;
        while ((i = buf.indexOf("\n")) >= 0) {
          const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
          if (!line.startsWith("data:")) continue;
          let ev; try { ev = JSON.parse(line.slice(5)); } catch { continue; }
          if (ev.type === "content_block_delta" && ev.delta && ev.delta.type === "text_delta") {
            text += ev.delta.text; if (opts.onText) opts.onText({ text, delta: ev.delta.text });
          } else if (ev.type === "message_delta" && ev.delta && ev.delta.stop_reason) stop = ev.delta.stop_reason;
          else if (ev.type === "error") throw fallo("api_error", (ev.error && ev.error.message) || "Error de la API", text);
        }
      }
    } catch (e) {
      if (e && e.name === "AbortError") throw fallo("cancelled", "Detenida", text);
      throw e.code ? e : fallo("api_error", "Se cortó la conexión", text);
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
  sample.limits = async () => ({ tools: false, images: false });
  const listo = () => navigator.onLine && !!leer(K);
  window.claude = { use: async n => n === "sample" && listo() ? sample : null };

  // El cerebro viaja dentro del archivo.
  const f0 = window.fetch.bind(window);
  window.fetch = (u, o) => String(u) === "mu-corpus.json"
    ? Promise.resolve(new Response(document.getElementById("mu-corpus-inline").textContent, { headers: { "content-type": "application/json" } }))
    : f0(u, o);

  // Panel "Modelo": clave (solo en este navegador) y selector Gemini / Claude.
  addEventListener("DOMContentLoaded", () => {
    const p = document.createElement("details"); p.id = "mu-local";
    if (!leer(K)) p.open = true;
    p.innerHTML = `<summary>MODELO DE RAZONAMIENTO Y REDACCIÓN</summary>
      <p>Conecta Google Gemini (<a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">obtener clave gratuita AIza… en Google AI Studio ↗</a>) o Anthropic Claude (<code>sk-ant-…</code>).
      Mu usa razonamiento profundo en el paso 1 (planificar sobre la evidencia) y redacción trazable + Criterio en el paso 2. La clave se guarda solo en este navegador.</p>
      <label>Clave de la API (Gemini <code>AIza…</code> o Claude <code>sk-ant-…</code>) <input id="mu-k" type="password" autocomplete="off" placeholder="AIza… o sk-ant-…"></label>
      <label>Modelo <select id="mu-m">
        <optgroup label="Google DeepMind · Gemini (razonamiento + redacción)">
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
      <button type="button" id="mu-g">Guardar y activar</button> <button type="button" id="mu-b">Borrar clave</button>
      <p id="mu-e"></p>`;
    document.body.prepend(p);
    const $ = id => document.getElementById(id), escribir = (k, v) => { try { v ? localStorage.setItem(k, v) : localStorage.removeItem(k); } catch {} };
    const estado = () => {
      const k = leer(K), mod = modeloEfectivo(k, leer(M));
      if (mod && $("mu-m").value !== mod) $("mu-m").value = mod;
      $("mu-e").textContent = (navigator.onLine ? "En línea" : "Sin conexión") + " · " + (k ? "clave guardada" : "sin clave configurada") + " · " + (navigator.onLine && k ? "Mu razona y redacta con " + (($("mu-m").selectedOptions[0] || {}).text || mod) : "Mu muestra la evidencia sin redactar");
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
    addEventListener("online", estado); addEventListener("offline", estado); estado();
  });
})();
</script>
<style>
#mu-local{border:2px solid var(--fg,#000);padding:8px 12px;margin:8px auto;max-width:860px;font-family:var(--mono,monospace);font-size:13px}
#mu-local summary{cursor:pointer;font-family:var(--display,Impact,sans-serif);letter-spacing:.05em;font-size:16px}
#mu-local a{color:inherit;font-weight:700}
#mu-local label{display:block;margin:8px 0}#mu-local input,#mu-local select{display:block;width:100%;max-width:520px;margin-top:3px;font:inherit;padding:5px 6px;border:2px solid var(--fg,#000);background:var(--bg,#fff);color:var(--fg,#000);border-radius:0}
#mu-local button{font:inherit;font-weight:700;padding:5px 12px;border:2px solid var(--fg,#000);background:var(--fg,#000);color:var(--bg,#fff);border-radius:0;cursor:pointer;margin-right:6px}
#mu-local button#mu-b{background:transparent;color:var(--fg,#000)}
#mu-e{color:var(--acc,#ff3b00);font-weight:700;margin:8px 0 2px}
</style>
"""

CAMBIOS = [
    # Si no había modelo, volver a mirar en la próxima pregunta (por si volvió la conexión o se guardó la clave).
    ("sampleChecked = true;", "sampleChecked = !!sample;"),
    ('"Para que Mu redacte una respuesta, abre esta página en claude.ai con tu sesión iniciada."',
     '"Sin conexión o sin clave de la API: Mu muestra la evidencia sin redactar. Arriba en MODELO puedes pegar una clave gratuita de Google Gemini (AIza…) o de Claude (sk-ant-…)."'),
    ('sampling_disabled: "Claude no está disponible para esta cuenta. Mu solo puede mostrarte los fragmentos que encontró."',
     'sampling_disabled: "No se pudo usar el modelo (sin conexión o clave no válida en MODELO). Mu muestra la evidencia sin redactar."'),
    ('Cada pregunta usa tu cuenta de Claude: la primera vez te pedirá permiso.',
     'Con una clave guardada arriba en MODELO (Google Gemini o Claude), Mu razona en dos pasos sobre sus extractos.'),
]


def main():
    page = (H / "index.html").read_text(encoding="utf-8")
    for a, b in CAMBIOS:
        if a not in page:
            raise SystemExit(f"no se encontró en index.html: {a[:60]}")
        page = page.replace(a, b)
    corpus = (H / "mu-corpus.json").read_text(encoding="utf-8").replace("</", "<\\/")
    html = ('<!doctype html><html lang="es"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<script type="application/json" id="mu-corpus-inline">{corpus}</script>{SHIM}</head><body>'
            f'{page}</body></html>')
    OUT.write_text(html, encoding="utf-8")
    print(f"ok: {OUT.relative_to(H.parent.parent.parent)} · {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
