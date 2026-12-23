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

Acceso desde internet (mu-web/): si MU_CLAVE_ACCESO tiene valor, toda la página pide esa clave compartida una vez
por navegador (cookie firmada de 30 días) y se activan límites de uso. Sin ella, funciona abierto como en la casa.
  MU_CLAVE_ACCESO     clave compartida para entrar (cambiarla cierra todas las sesiones)
  MU_LIMITE_HORA      llamadas al modelo por hora y por navegador (por defecto 60; una pregunta usa 3-4)
  MU_LIMITE_DIA       llamadas al modelo por día entre todos (por defecto 400)
  MU_CLAVE_SENUELO    clave señuelo: abre un falso Mu idéntico por fuera, con un cerebro mínimo, sin modelo y sin
                      guardar nada; cada visita queda en senuelo.log (ver senuelo.py). Nunca escribirla en el repo.
"""
import hashlib, hmac, html, http.client, json, os, secrets, socket, sys, threading, time, uuid
from collections import defaultdict, deque
from urllib.parse import parse_qs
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
CLAVE_ACCESO = os.environ.get("MU_CLAVE_ACCESO", "").strip()
LIMITE_HORA = int(os.environ.get("MU_LIMITE_HORA", "60"))
LIMITE_DIA = int(os.environ.get("MU_LIMITE_DIA", "400"))
CLAVE_SENUELO = os.environ.get("MU_CLAVE_SENUELO", "").strip() if CLAVE_ACCESO else ""
if CLAVE_SENUELO == CLAVE_ACCESO:
    CLAVE_SENUELO = ""  # una clave señuelo igual a la real no tendría sentido
sys.path.insert(0, str(Path(__file__).resolve().parent))
import senuelo  # noqa: E402
_lock = threading.Lock()
_cache = {}


# ---------- acceso con clave compartida (solo si MU_CLAVE_ACCESO está definida) ----------
_secreto = None
_intentos = defaultdict(deque)   # ip → horas de intentos fallidos
_usos_nav = defaultdict(deque)   # navegador → horas de llamadas al modelo
_usos_dia = {"dia": "", "n": 0}
_rl = threading.Lock()


def secreto():
    """Llave para firmar cookies: se guarda en la carpeta de datos para que un reinicio no cierre las sesiones."""
    global _secreto
    if _secreto is None:
        p = DATOS / ".secreto"
        if not p.exists():
            DATOS.mkdir(parents=True, exist_ok=True)
            p.write_text(secrets.token_hex(32))
            p.chmod(0o600)
        _secreto = p.read_text().strip().encode()
    return _secreto


def _firma(texto, falso=False):
    # La firma incluye la clave: si se cambia MU_CLAVE_ACCESO, todas las cookies anteriores dejan de valer.
    # La del señuelo se firma con su propia clave, así que por fuera las dos cookies tienen la misma forma.
    clave = ("senuelo|" + CLAVE_SENUELO) if falso else CLAVE_ACCESO
    return hmac.new(secreto(), (texto + "|" + clave).encode(), hashlib.sha256).hexdigest()


def nueva_cookie(falso=False):
    nav, vence = secrets.token_hex(8), int(time.time()) + 30 * 86400
    return f"{nav}.{vence}.{_firma(f'{nav}.{vence}', falso)}"


def cookie_valida(valor):
    """Devuelve el id del navegador si la cookie es válida y no venció ('s:' delante si es del señuelo); si no, None."""
    try:
        nav, vence, firma = valor.split(".")
        if int(vence) < time.time():
            return None
        if hmac.compare_digest(firma, _firma(f"{nav}.{vence}")):
            return nav
        if CLAVE_SENUELO and hmac.compare_digest(firma, _firma(f"{nav}.{vence}", True)):
            return "s:" + nav
        return None
    except (ValueError, AttributeError):
        return None


def anotar_senuelo(handler, evento):
    """Deja una línea por visita al señuelo: hora, IP, navegador y qué pidió. Es la alarma."""
    linea = {"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "evento": evento, "ip": handler._ip(),
             "ruta": urlparse(handler.path).path, "agente": (handler.headers.get("user-agent") or "")[:200]}
    with _rl:
        DATOS.mkdir(parents=True, exist_ok=True)
        with open(DATOS / "senuelo.log", "a", encoding="utf-8") as f:
            f.write(json.dumps(linea, ensure_ascii=False) + "\n")
    print(f"ALERTA señuelo: {evento} desde {linea['ip']}", flush=True)


def _ventana(q, segundos, ahora):
    while q and q[0] < ahora - segundos:
        q.popleft()


def bloqueado_ingreso(ip):
    with _rl:
        q = _intentos[ip]
        _ventana(q, 900, time.time())
        return len(q) >= 10


def fallo_ingreso(ip):
    with _rl:
        _intentos[ip].append(time.time())


def cupo_modelo(nav):
    """True si este navegador y el día todavía tienen cupo; si lo tienen, lo descuenta."""
    if not CLAVE_ACCESO:
        return True
    ahora, hoy = time.time(), time.strftime("%Y-%m-%d")
    with _rl:
        if _usos_dia["dia"] != hoy:
            _usos_dia.update(dia=hoy, n=0)
        q = _usos_nav[nav]
        _ventana(q, 3600, ahora)
        if len(q) >= LIMITE_HORA or _usos_dia["n"] >= LIMITE_DIA:
            return False
        q.append(ahora)
        _usos_dia["n"] += 1
        return True


def pregunta_de(consulta):
    """La pregunta que trae la dirección (?q=…), la del atajo de Siri, recortada como en la página."""
    return ((parse_qs(consulta or "").get("q") or [""])[0]).strip()[:1200]


def con_pregunta(q):
    """A dónde volver tras entrar: la página, con la pregunta si venía una."""
    return "/?q=" + quote(q, safe="") if q else "/"


def pagina_ingreso(error="", q=""):
    msg = f'<p class="err">{html.escape(error)}</p>' if error else ""
    oculta = f'<input type="hidden" name="q" value="{html.escape(q)}">' if q else ""
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Entrar a Mu</title>
<meta name="robots" content="noindex">
<style>
:root{{--bg:#fff;--fg:#000;--acc:#ff3b00}}
@media(prefers-color-scheme:dark){{:root{{--bg:#000;--fg:#fff;--acc:#ff5a26}}}}
*{{box-sizing:border-box;border-radius:0}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.4 ui-monospace,Menlo,Consolas,monospace;min-height:100vh;display:grid;place-items:center;padding:16px}}
main{{width:min(420px,100%);border:8px solid var(--fg);padding:20px}}
h1{{font:900 64px/.9 Impact,'Arial Black',sans-serif;margin:0 0 12px;letter-spacing:-.03em}}
label{{display:block;font-weight:700;margin:16px 0 6px}}
input{{width:100%;font:16px ui-monospace,monospace;padding:10px;border:2px solid var(--fg);background:var(--bg);color:var(--fg)}}
button{{margin-top:12px;width:100%;min-height:48px;font:700 16px ui-monospace,monospace;background:var(--fg);color:var(--bg);border:0;cursor:pointer}}
button:focus-visible,input:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
.err{{border-left:8px solid var(--acc);padding:6px 10px;margin:12px 0 0}}
</style></head><body><main>
<h1>MU</h1><p>El segundo cerebro del equipo. Escribe la clave que te compartieron.</p>{msg}
<form method="post" action="/entrar">{oculta}<label for="clave">Clave</label>
<input id="clave" name="clave" type="password" autocomplete="current-password" required autofocus>
<button type="submit">Entrar</button></form></main></body></html>"""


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
        "web": bool(CLAVE_ACCESO),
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

    def end_headers(self):
        self.send_header("x-frame-options", "DENY")
        self.send_header("x-content-type-options", "nosniff")
        self.send_header("referrer-policy", "no-referrer")
        if CLAVE_ACCESO:
            self.send_header("cache-control", "no-store")
        super().end_headers()

    def _ip(self):
        # Detrás de Fly.io (u otro proxy) la IP real viene en una cabecera; en la casa, de la conexión.
        return (self.headers.get("fly-client-ip") or (self.headers.get("x-forwarded-for") or "").split(",")[0].strip()
                or self.client_address[0])

    def _nav(self):
        """Id del navegador si entró con la clave; '-' si el servidor no pide clave; None si falta entrar."""
        if not CLAVE_ACCESO:
            return "-"
        for parte in (self.headers.get("cookie") or "").split(";"):
            k, _, v = parte.strip().partition("=")
            if k == "mu_acceso":
                return cookie_valida(v)
        return None

    def _redirigir(self, a, cookie=None):
        self.send_response(303)
        self.send_header("location", a)
        if cookie is not None:
            self.send_header("set-cookie", cookie)
        self.send_header("content-length", "0")
        self.end_headers()

    def _sin_acceso(self, ruta):
        if ruta.startswith("/api/") or ruta == "/mu-corpus.json":
            return self._enviar(401, {"code": "not_granted", "message": "Falta entrar con la clave"})
        q = pregunta_de(urlparse(self.path).query) if ruta in ("/", "/index.html") else ""
        return self._redirigir("/entrar" + ("?q=" + quote(q, safe="") if q else ""))

    def _entrar(self):
        ip = self._ip()
        if bloqueado_ingreso(ip):
            return self._enviar(429, pagina_ingreso("Demasiados intentos. Espera 15 minutos."), "text/html; charset=utf-8")
        n = min(int(self.headers.get("content-length", 0) or 0), 4096)
        form = self.rfile.read(n).decode("utf-8", "replace")
        clave = (parse_qs(form).get("clave") or [""])[0]
        q = pregunta_de(form)
        segura = "; Secure" if self.headers.get("x-forwarded-proto") == "https" else ""
        if CLAVE_SENUELO and hmac.compare_digest(clave.encode(), CLAVE_SENUELO.encode()):
            anotar_senuelo(self, "ingreso")
            return self._redirigir("/", f"mu_acceso={nueva_cookie(True)}; Path=/; Max-Age={30 * 86400}; HttpOnly; SameSite=Lax{segura}")
        if not hmac.compare_digest(clave.encode(), CLAVE_ACCESO.encode()):
            fallo_ingreso(ip)
            time.sleep(1)
            return self._enviar(401, pagina_ingreso("Esa clave no es.", q), "text/html; charset=utf-8")
        return self._redirigir(con_pregunta(q), f"mu_acceso={nueva_cookie()}; Path=/; Max-Age={30 * 86400}; HttpOnly; SameSite=Lax{segura}")

    def _servir_get(self, solo_cabecera=False):
        ruta = urlparse(self.path).path
        if ruta == "/salud":
            return self._enviar(200, {"ok": True}, solo_cabecera=solo_cabecera)
        if CLAVE_ACCESO:
            if ruta == "/entrar":
                return self._enviar(200, pagina_ingreso(q=pregunta_de(urlparse(self.path).query)), "text/html; charset=utf-8", solo_cabecera)
            if ruta == "/salir":
                return self._redirigir("/entrar", "mu_acceso=; Path=/; Max-Age=0; HttpOnly; SameSite=Lax")
            nav = self._nav()
            if not nav:
                return self._sin_acceso(ruta)
            if nav.startswith("s:"):
                return self._get_senuelo(ruta, solo_cabecera)
        if ruta in ("/", "/index.html"):
            return self._enviar(200, pagina(), "text/html; charset=utf-8", solo_cabecera)
        if ruta == "/mu-corpus.json":
            return self._enviar(200, (PREG / "mu-corpus.json").read_bytes(), solo_cabecera=solo_cabecera)
        if ruta == "/panel":
            return self._enviar(200, (RAIZ / "research/grafo/mu.html").read_bytes(), "text/html; charset=utf-8", solo_cabecera)
        if ruta == "/api/estado":
            return self._enviar(200, estado(), solo_cabecera=solo_cabecera)
        self._enviar(404, {"error": "no existe"}, solo_cabecera=solo_cabecera)

    def _get_senuelo(self, ruta, solo_cabecera):
        anotar_senuelo(self, "visita")
        if ruta in ("/", "/index.html"):
            return self._enviar(200, pagina(), "text/html; charset=utf-8", solo_cabecera)
        if ruta == "/mu-corpus.json":
            return self._enviar(200, senuelo.bytes_corpus(PREG / "mu-corpus.json"), solo_cabecera=solo_cabecera)
        if ruta == "/panel":
            return self._enviar(200, senuelo.PANEL, "text/html; charset=utf-8", solo_cabecera)
        if ruta == "/api/estado":
            return self._enviar(200, {**estado(), "clave": False, "local": False, "modo": "ninguno", "modelo": ""},
                                solo_cabecera=solo_cabecera)
        self._enviar(404, {"error": "no existe"}, solo_cabecera=solo_cabecera)

    def do_HEAD(self):
        self._servir_get(solo_cabecera=True)

    def do_GET(self):
        self._servir_get(solo_cabecera=False)

    def do_POST(self):
        ruta = urlparse(self.path).path
        if CLAVE_ACCESO and ruta == "/entrar":
            return self._entrar()
        nav = self._nav()
        if not nav:
            return self._sin_acceso(ruta)
        if nav.startswith("s:"):
            return self._post_senuelo(ruta)
        n = int(self.headers.get("content-length", 0) or 0)
        if n > 5_000_000:
            return self._enviar(413, {"code": "invalid_argument", "message": "Pedido demasiado grande"})
        try:
            body = json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return self._enviar(400, {"code": "invalid_argument"})
        if ruta == "/api/db":
            try:
                return self._enviar(200, db(body.get("op"), body.get("col"), body.get("id"), body.get("data")))
            except ValueError as e:
                return self._enviar(400, {"code": "invalid_argument", "message": str(e)})
        if ruta == "/api/llm":
            if not cupo_modelo(nav):
                return self._enviar(429, {"code": "rate_limited", "message": "Se alcanzó el límite de preguntas por ahora. Intenta en una hora."})
            e = estado()
            if e["modo"] == "gemini":
                return self._gemini(body)
            if e["modo"] == "claude":
                return self._claude(body)
            if e["modo"] == "local":
                return self._local(body)
            return self._enviar(503, {"code": "sampling_disabled", "message": "Sin clave de API y sin modelo local"})
        self._enviar(404, {"error": "no existe"})

    def _post_senuelo(self, ruta):
        """El señuelo acepta todo y no guarda nada: la base parece vacía y no hay modelo."""
        n = min(int(self.headers.get("content-length", 0) or 0), 5_000_000)
        try:
            body = json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            body = {}
        anotar_senuelo(self, "pedido " + str(body.get("op") or ruta))
        if ruta == "/api/db":
            op = body.get("op")
            if op == "list":
                return self._enviar(200, [])
            if op == "get":
                return self._enviar(200, {"exists": False, "data": None})
            return self._enviar(200, {"id": body.get("id") or uuid.uuid4().hex[:20]})
        if ruta == "/api/llm":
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
    senu = " · señuelo activo" if CLAVE_SENUELO else ""
    acceso = f"con clave{senu} (límites: {LIMITE_HORA}/hora por navegador, {LIMITE_DIA}/día)" if CLAVE_ACCESO else "abierto (sin clave)"
    print(f"Mu en http://0.0.0.0:{PUERTO} · modo ahora: {e['modo']} ({e['modelo'] or 'sin modelo'}) · acceso {acceso} · datos en {DATOS}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PUERTO), H).serve_forever()


if __name__ == "__main__":
    main()
