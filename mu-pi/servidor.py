#!/usr/bin/env python3
"""Mu en un Raspberry Pi o servidor local: sirve "Pregúntale a Mu" y conecta modelos de razonamiento y redacción.

Cuatro modos, elegidos solos en cada pregunta:
  1. Con internet y clave de Google Gemini (GEMINI_API_KEY) → Gemini razona (thinkingLevel) y redacta.
  2. Con internet y clave de Anthropic (ANTHROPIC_API_KEY)  → Claude razona y redacta.
  3. Sin clave en la nube, con modelo local (Ollama)        → el modelo local redacta (más lento y menos fino).
  4. Sin ninguno                                            → Mu muestra la evidencia ordenada, sin redactar.
La búsqueda, el Criterio por reglas, el registro de temas y el "¿Te sirvió?" funcionan siempre.

Variables de entorno (todas opcionales):
  GEMINI_API_KEY      clave de la API de Google AI Studio (AIza...)
  MU_GEMINI_MODELO    modelo de Gemini (por defecto gemini-4-hydrogen)
  MU_GEMINI_URL       solo para pruebas: otra URL base de Gemini
  ANTHROPIC_API_KEY   clave de la API de Anthropic (sk-ant-...)
  MU_MODELO           modelo de Claude (por defecto claude-opus-5-5)
  MU_ANTHROPIC_URL    solo para pruebas: otra URL base de Anthropic
  MU_PROVEEDOR        forzar proveedor si hay ambas claves: "gemini" o "claude"
  MU_OLLAMA           URL de Ollama (por defecto http://127.0.0.1:11434)
  MU_MODELO_LOCAL     modelo local de Ollama (por defecto llama3.2:3b)
  MU_PUERTO           puerto (por defecto 8080)
  MU_DATOS            carpeta de datos locales (por defecto ~/.local/share/mu-pi)
"""
import http.client, json, os, socket, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, urlparse

RAIZ = Path(__file__).resolve().parent.parent
PREG = RAIZ / "research/grafo/preguntar"
CLAVE_GEMINI = os.environ.get("GEMINI_API_KEY", "").strip()
MODELO_GEMINI = os.environ.get("MU_GEMINI_MODELO", "gemini-4-hydrogen")
API_GEMINI = urlparse(os.environ.get("MU_GEMINI_URL", "https://generativelanguage.googleapis.com"))
CLAVE = os.environ.get("ANTHROPIC_API_KEY", "").strip()
MODELO = os.environ.get("MU_MODELO", "claude-opus-5-5")
API = urlparse(os.environ.get("MU_ANTHROPIC_URL", "https://api.anthropic.com"))
PREF = os.environ.get("MU_PROVEEDOR", "").strip().lower()
OLLAMA = os.environ.get("MU_OLLAMA", "http://127.0.0.1:11434").rstrip("/")
MODELO_LOCAL = os.environ.get("MU_MODELO_LOCAL", "llama3.2:3b")
PUERTO = int(os.environ.get("MU_PUERTO", "8080"))
DATOS = Path(os.environ.get("MU_DATOS", Path.home() / ".local/share/mu-pi"))
COLECCIONES = {"consultas", "temas", "usos"}
_lock = threading.Lock()
_cache = {}


# ---------- ¿qué modelo hay? ----------
def _alcanzable(host, port, t=2.0):
    try:
        socket.create_connection((host, port), timeout=t).close()
        return True
    except OSError:
        return False


def estado():
    ahora = time.time()
    if _cache.get("t", 0) > ahora - 30:
        return _cache["e"]
    net_gem = bool(CLAVE_GEMINI) and _alcanzable(API_GEMINI.hostname, API_GEMINI.port or (443 if API_GEMINI.scheme == "https" else 80))
    net_ant = bool(CLAVE) and _alcanzable(API.hostname, API.port or (443 if API.scheme == "https" else 80))
    o = urlparse(OLLAMA)
    local = _alcanzable(o.hostname, o.port or 11434, 0.5)
    if PREF == "claude" and net_ant:
        modo, mod = "claude", MODELO
    elif net_gem:
        modo, mod = "gemini", MODELO_GEMINI
    elif net_ant:
        modo, mod = "claude", MODELO
    elif local:
        modo, mod = "local", MODELO_LOCAL
    else:
        modo, mod = "ninguno", ""
    e = {
        "internet": net_gem or net_ant,
        "clave": bool(CLAVE_GEMINI or CLAVE),
        "local": local,
        "modo": modo,
        "modelo": mod,
    }
    _cache.update(t=ahora, e=e)
    return e


# ---------- base de datos local: un JSON por documento (mismo formato que lee impacto.py --db) ----------
def _col(c):
    if c not in COLECCIONES:
        raise ValueError("colección desconocida")
    d = DATOS / c
    d.mkdir(parents=True, exist_ok=True)
    return d


def db(op, c, doc_id=None, data=None):
    d = _col(c)
    with _lock:
        if op == "list":
            return [{"id": p.stem, "data": json.loads(p.read_text(encoding="utf-8"))} for p in sorted(d.glob("*.json"))]
        if op == "add":
            doc_id = uuid.uuid4().hex[:20]
        p = d / f"{''.join(ch for ch in str(doc_id) if ch.isalnum() or ch in '_-')[:80]}.json"
        if op == "get":
            return {"exists": p.exists(), "data": json.loads(p.read_text(encoding="utf-8")) if p.exists() else None}
        if op in ("add", "set"):
            p.write_text(json.dumps(data or {}, ensure_ascii=False), encoding="utf-8")
            return {"id": p.stem}
        if op == "update":
            prev = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
            prev.update(data or {})
            p.write_text(json.dumps(prev, ensure_ascii=False), encoding="utf-8")
            return {"id": p.stem}
    raise ValueError("operación desconocida")


# ---------- la página ----------
SHIM = (Path(__file__).parent / "shim.js").read_text(encoding="utf-8")


def pagina():
    src = (PREG / "index.html").read_text(encoding="utf-8")
    for a, b in [("sampleChecked = true;", "sampleChecked = !!sample;"),
                 ('"Para que Mu redacte una respuesta, abre esta página en claude.ai con tu sesión iniciada."',
                  '"Sin clave configurada y sin modelo local: Mu muestra la evidencia sin redactar."'),
                 ('sampling_disabled: "Claude no está disponible para esta cuenta. Mu solo puede mostrarte los fragmentos que encontró."',
                  'sampling_disabled: "No se pudo usar el modelo (sin internet, clave no válida o modelo local apagado). Mu muestra la evidencia sin redactar."')]:
        if a not in src:
            print(f"aviso: index.html cambió, no se encontró: {a[:50]}", flush=True)
        src = src.replace(a, b)
    return ('<!doctype html><html lang="es"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<script>{SHIM}</script></head><body>{src}</body></html>')


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"  # cada respuesta cierra la conexión: permite pasar el stream tal cual

    def log_message(self, fmt, *a):
        pass

    def _enviar(self, code, cuerpo, tipo="application/json; charset=utf-8", solo_cabecera=False):
        b = cuerpo if isinstance(cuerpo, bytes) else (cuerpo if isinstance(cuerpo, str) else json.dumps(cuerpo, ensure_ascii=False)).encode("utf-8")
        self.send_response(code)
        self.send_header("content-type", tipo)
        self.send_header("content-length", str(len(b)))
        self.end_headers()
        if not solo_cabecera:
            self.wfile.write(b)

    def _servir_get(self, solo_cabecera=False):
        ruta = urlparse(self.path).path
        if ruta in ("/", "/index.html"):
            return self._enviar(200, pagina(), "text/html; charset=utf-8", solo_cabecera)
        if ruta == "/mu-corpus.json":
            return self._enviar(200, (PREG / "mu-corpus.json").read_bytes(), solo_cabecera=solo_cabecera)
        if ruta == "/panel":
            return self._enviar(200, (RAIZ / "research/grafo/mu.html").read_bytes(), "text/html; charset=utf-8", solo_cabecera)
        if ruta == "/api/estado":
            return self._enviar(200, estado(), solo_cabecera=solo_cabecera)
        self._enviar(404, {"error": "no existe"}, solo_cabecera=solo_cabecera)

    def do_HEAD(self):
        self._servir_get(solo_cabecera=True)

    def do_GET(self):
        self._servir_get(solo_cabecera=False)

    def do_POST(self):
        ruta = urlparse(self.path).path
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("content-length", 0) or 0)) or b"{}")
        except ValueError:
            return self._enviar(400, {"code": "invalid_argument"})
        if ruta == "/api/db":
            try:
                return self._enviar(200, db(body.get("op"), body.get("col"), body.get("id"), body.get("data")))
            except ValueError as e:
                return self._enviar(400, {"code": "invalid_argument", "message": str(e)})
        if ruta == "/api/llm":
            e = estado()
            if e["modo"] == "gemini":
                return self._gemini(body)
            if e["modo"] == "claude":
                return self._claude(body)
            if e["modo"] == "local":
                return self._local(body)
            return self._enviar(503, {"code": "sampling_disabled", "message": "Sin clave de API y sin modelo local"})
        self._enviar(404, {"error": "no existe"})

    def _cabecera_stream(self):
        self.send_response(200)
        self.send_header("content-type", "text/event-stream; charset=utf-8")
        self.end_headers()

    def _gemini(self, body):
        tier = body.get("tier")
        level = "high" if tier == "complex" else "low" if tier == "quick" else "medium"
        contents = []
        for m in body.get("messages", []):
            role = "model" if m.get("role") == "assistant" else "user"
            txt = str(m.get("content", ""))
            if contents and contents[-1]["role"] == role:
                contents[-1]["parts"].append({"text": txt})
            else:
                contents.append({"role": role, "parts": [{"text": txt}]})
        gen_cfg = {"maxOutputTokens": 16384, "thinkingConfig": {"thinkingLevel": level}}
        if body.get("jsonMode"):
            gen_cfg["responseMimeType"] = "application/json"
        req = {"contents": contents, "generationConfig": gen_cfg}
        Con = http.client.HTTPSConnection if API_GEMINI.scheme == "https" else http.client.HTTPConnection
        try:
            c = Con(API_GEMINI.hostname, API_GEMINI.port, timeout=600)
            c.request(
                "POST",
                f"/v1beta/models/{quote(MODELO_GEMINI, safe='')}:streamGenerateContent?alt=sse",
                json.dumps(req),
                {"content-type": "application/json", "x-goog-api-key": CLAVE_GEMINI},
            )
            r = c.getresponse()
        except OSError:
            _cache.clear()
            return self._enviar(503, {"code": "sampling_disabled", "message": "Se perdió la conexión con Gemini"})
        if r.status != 200:
            det = r.read()[:300].decode("utf-8", "replace")
            code = "sampling_disabled" if r.status in (400, 401, 403) and "KEY" in det.upper() else "rate_limited" if r.status == 429 else "api_error"
            return self._enviar(502, {"code": code, "message": f"Gemini respondió {r.status}: {det}"})
        self._cabecera_stream()
        try:
            for raw in r:
                linea = raw.decode("utf-8", "replace").strip()
                if not linea.startswith("data:"):
                    continue
                try:
                    ev = json.loads(linea[5:])
                except ValueError:
                    continue
                cand = (ev.get("candidates") or [None])[0] or {}
                for part in (cand.get("content") or {}).get("parts") or []:
                    if not part.get("thought") and part.get("text"):
                        d = {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": part["text"]}}
                        self.wfile.write(f"data: {json.dumps(d, ensure_ascii=False)}\n\n".encode("utf-8"))
                        self.wfile.flush()
                fin = cand.get("finishReason")
                if fin:
                    stop = "max_tokens" if fin == "MAX_TOKENS" else "refusal" if fin in ("SAFETY", "RECITATION", "PROHIBITED_CONTENT", "BLOCKLIST") else "end_turn"
                    self.wfile.write(f'data: {{"type":"message_delta","delta":{{"stop_reason":"{stop}"}}}}\n\n'.encode("utf-8"))
                    self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _claude(self, body):
        tier = body.get("tier")
        effort = "high" if tier == "complex" else "low" if tier == "quick" else "medium"
        req = {"model": MODELO, "max_tokens": 16000, "stream": True, "thinking": {"type": "adaptive"},
               "output_config": {"effort": effort}, "fallbacks": "default", "messages": body.get("messages", [])}
        Con = http.client.HTTPSConnection if API.scheme == "https" else http.client.HTTPConnection
        try:
            c = Con(API.hostname, API.port, timeout=600)
            c.request("POST", "/v1/messages", json.dumps(req), {
                "content-type": "application/json", "x-api-key": CLAVE, "anthropic-version": "2023-06-01",
                "anthropic-beta": "server-side-fallback-2026-07-01"})
            r = c.getresponse()
        except OSError:
            _cache.clear()
            return self._enviar(503, {"code": "sampling_disabled", "message": "Se perdió la conexión con la API"})
        if r.status != 200:
            det = r.read()[:300].decode("utf-8", "replace")
            code = "sampling_disabled" if r.status in (401, 403) else "rate_limited" if r.status == 429 else "api_error"
            return self._enviar(502, {"code": code, "message": f"La API respondió {r.status}: {det}"})
        self._cabecera_stream()
        try:
            while True:
                chunk = r.read1(8192) if hasattr(r, "read1") else r.read(8192)
                if not chunk:
                    break
                self.wfile.write(chunk)
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _local(self, body):
        o = urlparse(OLLAMA)
        msgs = [{"role": m.get("role", "user"), "content": str(m.get("content", ""))} for m in body.get("messages", [])]
        try:
            c = http.client.HTTPConnection(o.hostname, o.port or 11434, timeout=1800)
            c.request("POST", "/api/chat", json.dumps({"model": MODELO_LOCAL, "messages": msgs, "stream": True}),
                      {"content-type": "application/json"})
            r = c.getresponse()
        except OSError:
            _cache.clear()
            return self._enviar(503, {"code": "sampling_disabled", "message": "El modelo local no responde"})
        if r.status != 200:
            return self._enviar(502, {"code": "api_error", "message": f"El modelo local respondió {r.status}"})
        self._cabecera_stream()
        try:
            for linea in r:  # Ollama manda una línea JSON por trozo; se traduce al formato de eventos de Anthropic
                try:
                    ev = json.loads(linea)
                except ValueError:
                    continue
                t = (ev.get("message") or {}).get("content", "")
                if t:
                    d = {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": t}}
                    self.wfile.write(f"data: {json.dumps(d, ensure_ascii=False)}\n\n".encode("utf-8"))
                    self.wfile.flush()
                if ev.get("done"):
                    self.wfile.write(b'data: {"type":"message_delta","delta":{"stop_reason":"end_turn"}}\n\n')
                    break
        except (BrokenPipeError, ConnectionResetError):
            pass


def main():
    if not (PREG / "mu-corpus.json").exists():
        raise SystemExit("Falta el cerebro: corre primero python3 research/grafo/preguntar/build_corpus.py")
    DATOS.mkdir(parents=True, exist_ok=True)
    e = estado()
    print(f"Mu en http://0.0.0.0:{PUERTO} · modo ahora: {e['modo']} ({e['modelo'] or 'sin modelo'}) · datos en {DATOS}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PUERTO), H).serve_forever()


if __name__ == "__main__":
    main()
