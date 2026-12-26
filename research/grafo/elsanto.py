#!/usr/bin/env python3
"""El Santo — guardián de la salud de Mu (solo stdlib + git; node opcional).

Revisa la arquitectura y la sistemática de Mu de punta a punta, junta en un solo reporte los chequeos que ya existen
y agrega los que faltaban. Solo lee y reporta: no corrige nada. Lo que corre y escribe archivos (el corpus, el examen)
se deshace al terminar, así que el repositorio queda igual que antes.

  python research/grafo/elsanto.py [--db DIR] [--corpus-vivo FILE] [--pagina-viva FILE] [--rutinas FILE]
                                   [--sin-examen] [--sin-pruebas] [--json OUT] [--md OUT]

  --db            base de "Pregúntale a Mu" exportada (<DIR>/consultas, usos, temas, investigar; un JSON por documento).
                  Sin ella, la calidad de respuesta se lee de la última foto (impacto.json) y queda marcada como vieja.
  --corpus-vivo   mu-corpus.json tal como está publicado en el artefacto (para comparar con el del repositorio).
  --pagina-viva   index.html tal como está publicado en el artefacto.
  --rutinas       JSON con las rutinas programadas (lista de {id, name, enabled, cron_expression, last_run, prompt}),
                  como las da list_triggers. Sin él, las rutinas se juzgan solo por lo que dejaron en el repositorio.
  --sin-examen    no corre el examen de búsqueda.     --sin-pruebas  no corre las pruebas de la página (node).

El área de razonamiento va primero y pesa más (pedido de Alejandro, 2026-12-25: "El santo también debe revisar el
sistema de razonamiento de Mu y poner especial énfasis en eso"): revisa las reglas con que Mu arma la respuesta, los
cambios recientes a ellas y, con --db, cada respuesta guardada (respaldo del Criterio, fuentes inventadas o lejanas,
afirmaciones con cifra sin fuente, coherencia con lo que se buscó, forma de la redacción) comparada en el tiempo.

Salida: Markdown por la salida estándar (o en --md) y, con --json, el detalle para la sesión que arma el informe.
Nada de lo que sale lleva preguntas de las personas ni datos internos: solo conteos, nombres de archivo y códigos.
"""
import argparse, datetime as dt, hashlib, json, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[1]
RES = ROOT / "research"
sys.path.insert(0, str(H))
HOY = dt.date.today()
PY = sys.executable

SEV_ORDEN = {"alta": 0, "media": 1, "baja": 2}
ICONO = {"verde": "🟢", "amarillo": "🟡", "rojo": "🔴", "gris": "⚪"}
AREAS = [
    ("razonamiento", "Sistema de razonamiento de Mu (énfasis)"),
    ("integridad", "Integridad de archivos y chequeos"),
    ("registro", "Registro de fuentes (códice) y su deuda"),
    ("coherencia", "Coherencia entre repositorio, Pregúntale a Mu y el portal"),
    ("rutinas", "Rutinas (El Lobo, Black Horse, revisiones)"),
    ("busqueda", "Calidad de búsqueda (examen)"),
    ("respuesta", "Calidad de respuesta (¿Te sirvió? y feedback)"),
    ("senales", "Señales, patrones y archivo social"),
    ("errores", "Riesgo de errores humanos o de la IA"),
    ("chacal", "Medición del Chacal (evidencia por pregunta)"),
]


# ---------------------------------------------------------------- utilidades
def leer(p):
    p = Path(p)
    return p.read_text(encoding="utf-8") if p.exists() else ""


def correr(cmd, timeout=300):
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, "tardó demasiado"
    except OSError as e:
        return 127, str(e)


def git(*a):
    return correr(["git", *a], timeout=60)[1].strip()


def foto_repo():
    """Hash de cada archivo versionado, para deshacer cualquier cambio que dejen los scripts que se corren."""
    out = {}
    for f in git("ls-files").splitlines():
        p = ROOT / f
        if p.is_file():
            out[f] = p.read_bytes()
    return out


def restaurar(foto):
    cambiados = []
    for f, b in foto.items():
        p = ROOT / f
        if not p.exists() or p.read_bytes() != b:
            p.write_bytes(b)
            cambiados.append(f)
    return cambiados


def dias(fecha):
    try:
        return (HOY - dt.date.fromisoformat(str(fecha)[:10])).days
    except ValueError:
        return None


class Reporte:
    def __init__(self):
        self.ev = defaultdict(list)       # área → líneas de evidencia
        self.amenazas = []
        self.sin_datos = set()
        self.datos = {}

    def evidencia(self, area, texto):
        self.ev[area].append(texto)

    def amenaza(self, area, sev, titulo, evidencia, donde, sugerencia=""):
        self.amenazas.append({"area": area, "severidad": sev, "titulo": titulo, "evidencia": evidencia,
                              "donde": donde, "sugerencia": sugerencia})

    def semaforo(self, area):
        sevs = [a["severidad"] for a in self.amenazas if a["area"] == area]
        if "alta" in sevs:
            return "rojo"
        if "media" in sevs:
            return "amarillo"
        if area in self.sin_datos and not self.ev[area]:
            return "gris"
        return "verde"


R = Reporte()


# ---------------------------------------------------------------- 0. razonamiento (énfasis)
MU_ARCHIVOS = ("research/grafo/preguntar/index.html", "research/grafo/preguntar/build_corpus.py", "research/grafo/criterio.py",
               "research/grafo/papisa.py", "research/grafo/escalar.py")
REGLAS_CLAVE = {"plan en dos pasos": "PLANIFICAR", "cierre con lo que no sabe": "Lo que Mu no sabe",
                "validación de códigos del plan": "planTexto", "Criterio de respaldo": "CRITERIO"}
HEDGE = re.compile(r"(?i)\b(inferencia|no hay evidencia|no se sabe|falta|sin datos|probablemente|podría|sugiere|según)\b")


def _commits(rutas, dias_atras):
    out = git("log", f"--since={dias_atras} days ago", "--format=%h|%cI|%s", "--", *rutas)
    return [l.split("|", 2) for l in out.splitlines() if l.count("|") >= 2]


def razonamiento(db):
    pagina = leer(ROOT / MU_ARCHIVOS[0])
    faltan = [k for k, v in REGLAS_CLAVE.items() if v not in pagina]
    if faltan:
        R.amenaza("razonamiento", "alta", "Faltan piezas del método de razonamiento en la página", ", ".join(faltan),
                  MU_ARCHIVOS[0], "Ver qué commit las quitó: sin ellas Mu responde sin plan o sin Criterio.")
    else:
        R.evidencia("razonamiento", "El método completo sigue en la página: plan en dos pasos, validación de los códigos del "
                                    "plan, Criterio de respaldo y cierre con «Lo que Mu no sabe».")
    cambios = _commits(MU_ARCHIVOS, 7)
    R.datos["razonamiento_cambios_7d"] = cambios
    R.evidencia("razonamiento", f"{len(cambios)} cambios a las reglas, la búsqueda o el corpus de Mu en 7 días"
                + (": " + "; ".join(f"{c[1][:10]} {c[2][:70]}" for c in cambios[:6]) if cambios else "."))
    hist = [json.loads(l) for l in leer(RES / "grafo/examen/historial.jsonl").splitlines() if l.strip()]
    base = next((h for h in reversed(hist) if "linea-base" in (h.get("etiqueta") or "")), None)
    ult = cambios[0][1][:10] if cambios else None
    if base and ult and ult > base["fecha"] or (base and ult == base["fecha"] and len([c for c in cambios if c[1][:10] == ult]) > 1):
        R.amenaza("razonamiento", "media", "Mu cambió después de la última línea base aprobada del examen",
                  f"línea base {base['fecha']}; último cambio {ult} ({len(cambios)} en 7 días)", "research/grafo/examen/historial.jsonl",
                  "Registrar una línea base nueva con su visto bueno, para que el próximo cambio se compare contra lo vigente.")
    if len(cambios) >= 4:
        R.amenaza("razonamiento", "media", f"{len(cambios)} cambios al razonamiento en una semana",
                  "muchos cambios seguidos hacen difícil saber cuál movió la calidad", "research/grafo/preguntar/",
                  "Valorar respuestas entre un cambio y otro, o agrupar los cambios con un examen antes y después de cada tanda.")
    if not db:
        R.sin_datos.add("razonamiento")
        return
    import criterio as cr
    sys.path.insert(0, str(H / "examen"))
    import redaccion as rd
    d = Path(db)
    docs = {}
    for col in ("consultas", "usos"):
        for pth in sorted((d / col).glob("*.json")):
            j = json.loads(pth.read_text(encoding="utf-8"))
            k = j.get("consulta_id") or pth.stem
            if j.get("respuesta") and j.get("q"):
                docs.setdefault(k, {}).update({"q": j["q"], "respuesta": j["respuesta"], "at": j.get("at", ""),
                                               "node": j.get("node")})
            if col == "usos":
                docs.setdefault(k, {}).update({"valor": j.get("valor"), "logica": j.get("logica"),
                                               "comprension": j.get("comprension"), "buscados": j.get("nodos_buscados") or []})
    resp = [v for v in docs.values() if v.get("respuesta")]
    if not resp:
        R.evidencia("razonamiento", "La base no tiene respuestas guardadas para revisar.")
        return
    nodos_txt = {p.stem: leer(p) for p in (RES / "_nodes").glob("*.md")}
    filas = []
    for v in sorted(resp, key=lambda x: x["at"]):
        try:
            b = cr.balanza(v["q"], v["respuesta"])
        except Exception as e:  # noqa: BLE001
            R.amenaza("razonamiento", "media", "El Criterio no pudo pesar una respuesta guardada", str(e)[:160], "research/grafo/criterio.py")
            continue
        red = rd.revisar(v["respuesta"])
        cit = b["citadas"]
        val = cit["validas"]
        lej = b["relevancia"]["lejanas"]
        donde = set(v.get("buscados") or [])  # solo se juzga cuando la ficha de valoración guardó los nodos buscados
        fuera = [c for c in val if donde and not any(re.search(rf"\b{c}\b", nodos_txt.get(n, "")) for n in donde)]
        filas.append({"at": v["at"][:16], "nivel": b["nivel"], "citadas": len(val), "inventadas": len(cit["inventadas"]),
                      "no_vigentes": len(cit["no_vigentes"]), "lejanas": len(lej), "sin_fuente": len(b["sin_fuente"]) if isinstance(b["sin_fuente"], list) else b["sin_fuente"],
                      "fuera_de_lo_buscado": len(fuera), "palabras": red["palabras"], "puntos": red["puntos"],
                      "proceso": len(red["proceso"]), "redaccion_ok": red["ok"], "matices": len(HEDGE.findall(v["respuesta"])),
                      "valor": v.get("valor"), "logica": v.get("logica"), "comprension": v.get("comprension")})
    R.datos["razonamiento_respuestas"] = filas
    pag = _commits([MU_ARCHIVOS[0]], 30)
    corte = pag[0][1].replace("+00:00", "")[:16] if pag else None   # último cambio a las reglas de la página (UTC)
    grupos = {f"antes del último cambio a las reglas ({pag[0][1][:16].replace('T', ' ')} UTC: {pag[0][2][:60]})" if pag else "todas":
              [f for f in filas if corte and f["at"] < corte],
              "después de ese cambio": [f for f in filas if not corte or f["at"] >= corte]}
    media = lambda xs, k: round(sum(x[k] for x in xs) / len(xs), 1) if xs else None
    for g, xs in grupos.items():
        if xs:
            R.evidencia("razonamiento", f"Respuestas guardadas {g}: {len(xs)} — " + ", ".join([
                f"{sum(1 for x in xs if x['nivel'] == 'firme')} firmes", f"fuentes citadas {media(xs, 'citadas')} en promedio",
                f"frases con cifra o absoluto sin fuente {media(xs, 'sin_fuente')}", f"fuentes lejanas {media(xs, 'lejanas')}",
                f"marcas de inferencia o duda {media(xs, 'matices')}", f"palabras {media(xs, 'palabras')}",
                f"redacción en regla {sum(x['redaccion_ok'] for x in xs)}/{len(xs)}"]) + ".")
        else:
            R.evidencia("razonamiento", f"Sin respuestas guardadas {g}: todavía no se puede medir el efecto del último cambio.")
    tot = len(filas)
    inv = sum(f["inventadas"] for f in filas)
    if inv:
        R.amenaza("razonamiento", "alta", f"{inv} códigos de fuente inventados en respuestas guardadas",
                  f"en {sum(1 for f in filas if f['inventadas'])} de {tot} respuestas", "Pregúntale a Mu · respuestas",
                  "Revisar planTexto(): debería descartarlos antes de redactar.")
    nv = sum(f["no_vigentes"] for f in filas)
    if nv:
        R.amenaza("razonamiento", "media", f"{nv} citas a fichas no vigentes en respuestas guardadas",
                  f"en {sum(1 for f in filas if f['no_vigentes'])} de {tot} respuestas", "Pregúntale a Mu · respuestas",
                  "El Criterio ya no las cuenta, pero la respuesta las presenta como respaldo.")
    sf = media(filas, "sin_fuente")
    if sf and sf >= 2:
        R.amenaza("razonamiento", "media", f"Las respuestas afirman cifras o absolutos sin fuente ({sf} por respuesta en promedio)",
                  f"{sum(f['sin_fuente'] for f in filas)} frases en {tot} respuestas (regla del Criterio: cifra o absoluto sin F-n)",
                  "research/grafo/preguntar/index.html (reglas de redacción)",
                  "Una frase con cifra sin código es dato sin respaldo a ojos del lector; parte puede ser cifra repetida de una frase citada.")
    lj = sum(f["lejanas"] for f in filas); ct = sum(f["citadas"] for f in filas)
    if ct and lj / ct > 0.25:
        R.amenaza("razonamiento", "media", f"{round(100 * lj / ct)}% de las fuentes citadas no estudian lo que se preguntó",
                  f"{lj} de {ct} citas con relevancia lejana", "búsqueda de Pregúntale a Mu",
                  "Una fuente lejana no sostiene la conclusión: la respuesta se ve respaldada sin estarlo.")
    fu = sum(f["fuera_de_lo_buscado"] for f in filas)
    if ct and fu / ct > 0.2:
        R.amenaza("razonamiento", "media", "Respuestas que citan fuentes que no están en los nodos buscados",
                  f"{fu} de {ct} citas", "Pregúntale a Mu · respuestas",
                  "Puede ser una fuente traída por el grafo o un código mal copiado: revisar las respuestas con más casos.")
    malas = [f for f in filas if not f["redaccion_ok"]]
    if tot and len(malas) / tot > 0.3:
        R.amenaza("razonamiento", "media", f"{len(malas)} de {tot} respuestas guardadas fallan el control de redacción",
                  "fallas: largo, puntos o frases de proceso", "research/grafo/examen/redaccion.py",
                  "Vigilar tras el ajuste de redacción en curso: si siguen fallando, el prompt no se está aplicando.")
    flojas = [f for f in filas if f.get("logica") in ("en_parte", "no") or f.get("comprension") in ("a_medias", "no")]
    if flojas:
        R.amenaza("razonamiento", "media", f"{len(flojas)} respuesta(s) valoradas con razonamiento o comprensión a medias",
                  ", ".join(f"{f['at'][:10]} (lógica {f.get('logica')}, se entiende {f.get('comprension')})" for f in flojas),
                  "base de Pregúntale a Mu · usos", "Leerlas con el Chacal: qué salto o qué falta de claridad vio el lector.")


# ---------------------------------------------------------------- 1. integridad
def integridad(sin_pruebas):
    import build_grafo as bg
    nodes, outs, ledger = bg.load_now()
    M = bg.compute(nodes, outs, ledger)
    checks = bg.audit(nodes, outs, ledger, M, bg.alma_dates())
    R.datos["grafo"] = {"nodos": len(nodes), "fuentes": len(ledger), "entregables": len(outs)}
    malos = 0
    for lbl, items in checks:
        limpio = re.sub(r"\*\*|`", "", lbl).split(" (solo se juzga")[0]
        if not items:
            continue
        if "más nuevos que su fecha" in lbl:
            R.amenaza("integridad", "baja", "Nodos con fecha vieja en alma.md", f"{len(items)}: " + ", ".join(items[:5]),
                      "research/alma.md", "Actualizar la fecha de esos nodos en la tabla de alma.md.")
        else:
            malos += 1
            R.amenaza("integridad", "alta", limpio, f"{len(items)}: " + "; ".join(items[:6]), "research/_nodes/",
                      "Corregir antes de cualquier otro cambio: rompe el chequeo de integridad de GitHub.")
    R.evidencia("integridad", f"Auditoría del grafo: {len(checks) - malos} de {len(checks)} reglas en orden "
                              f"({len(nodes)} nodos, {len(ledger)} fichas, {len(outs)} entregables).")
    pruebas = [
        ("Grafo semántico", [PY, "research/grafo/relaciones/relaciones.py", "check"], "sin problemas"),
        ("Banco de señales", [PY, "research/black_horse/black_horse.py", "check"], None),
        ("Patrones", [PY, "research/black_horse/patrones.py", "check"], None),
        ("Pruebas de patrones", [PY, "research/black_horse/prueba_patrones.py"], None),
        ("Pruebas de integración de señales", [PY, "research/black_horse/prueba_integrar.py"], None),
        ("Archivo social", [PY, "research/grafo/archivo_social.py", "check"], None),
        ("Metadatos de fichas", [PY, "research/grafo/fichas_meta.py", "check"], None),
        ("Privacidad RIMAC", [PY, "research/grafo/privacidad.py", "check"], None),
        ("Estructura de equipo/ (cifrado)", [PY, "equipo/equipo.py", "check"], None),
        ("Calibración de lapuerta", [PY, "research/personas/generador/validate.py", "--check"], None),
    ]
    if not sin_pruebas:
        pruebas += [
            ("Corpus de Pregúntale a Mu", [PY, "research/grafo/preguntar/build_corpus.py"], None),
            ("Paridad del Criterio (página y criterio.py)", [PY, "research/grafo/preguntar/prueba_criterio.py"], None),
            ("Patrón solo si la pregunta es de su tema", ["node", "research/grafo/preguntar/prueba_patron_afin.cjs"], None),
            ("Motor de modelos", ["node", "research/grafo/preguntar/prueba_motor.cjs", "research/grafo/preguntar/motor.js"], None),
        ]
    ok = 0
    for nombre, cmd, esperado in pruebas:
        if not (ROOT / cmd[1]).exists():
            R.amenaza("integridad", "media", f"Falta el script de «{nombre}»", cmd[1], cmd[1], "Ver si se movió o se borró.")
            continue
        rc, out = correr(cmd, timeout=600)
        ultima = next((l for l in reversed(out.strip().splitlines()) if l.strip()), "")
        if rc != 0 or (esperado and esperado not in out):
            R.amenaza("integridad", "alta", f"Falla: {nombre}", ultima[:240], " ".join(cmd[1:]),
                      "Corregir antes de unir nada a main: el mismo chequeo corre en GitHub.")
        else:
            ok += 1
            if re.search(r"(?m)^\s*(AVISO|WARN|⚠)", out):
                R.amenaza("integridad", "baja", f"{nombre}: deja un aviso", ultima[:240], " ".join(cmd[1:]))
    paridad = all(leer(ROOT / "research/personas/generador" / f) == leer(ROOT / ".claude/skills/lapuerta/scripts" / f)
                  for f in ("generate_synthetic_users.py", "synthetic_user_schema.json"))
    if not paridad:
        R.amenaza("integridad", "alta", "La copia de lapuerta en la skill difiere del generador", "generador ≠ skill",
                  ".claude/skills/lapuerta/scripts/")
    R.evidencia("integridad", f"Chequeos y pruebas: {ok} de {len(pruebas)} pasan" + ("; paridad de lapuerta ok." if paridad else "."))


# ---------------------------------------------------------------- 2. registro de fuentes
def filas_codice():
    filas = {}
    for l in leer(RES / "fuentes/codice.md").splitlines():
        m = re.match(r"\| F-(\d+) \|", l)
        if m:
            c = [x.strip() for x in l.split("|")]
            filas[int(m.group(1))] = c
    return filas


def norm_url(u):
    u = re.search(r"https?://\S+", u or "")
    if not u:
        return ""
    u = u.group(0).lower().rstrip(").,;").split("#")[0].rstrip("/")
    return re.sub(r"^https?://(www\.)?", "", u)


def registro():
    filas = filas_codice()
    meta = json.loads(leer(RES / "fuentes/fichas_meta.json") or "{}").get("fichas", {})
    sin_anio = [n for n, c in filas.items() if len(c) > 3 and not re.search(r"(19|20)\d\d", c[3])]
    sin_url = [n for n, c in filas.items() if len(c) > 8 and "http" not in c[8]]
    sin_rigor = [n for n, c in filas.items() if len(c) > 5 and not re.search(r"[🟢🔵🟡🟠🔴]|\b[A-E]\b", c[5][:12])]
    sin_meta = [n for n in filas if f"F-{n}" not in meta]
    por_url = defaultdict(list)
    for n, c in filas.items():
        if len(c) > 8 and norm_url(c[8]):
            por_url[norm_url(c[8])].append(n)
    marcadas = {n for n in filas if (meta.get(f"F-{n}") or {}).get("duplicado_de")}
    dup = {u: ns for u, ns in por_url.items() if len(ns) > 1 and len(set(ns) - marcadas) > 1}
    tope = max(filas) if filas else 0
    huecos = sorted(set(range(1, tope + 1)) - set(filas))
    nodos = {p.stem: leer(p) for p in (RES / "_nodes").glob("*.md")}
    citas = Counter()
    for t in nodos.values():
        citas.update(int(n) for n in re.findall(r"\bF-(\d+)\b", t))
    no_citadas = [n for n in filas if not citas[n]]
    no_vig_citadas = sorted({n for n in citas if (meta.get(f"F-{n}") or {}).get("estado", "vigente") != "vigente"})
    lect = Counter((meta.get(f"F-{n}") or {}).get("lectura", "sin_dato") for n in filas)
    R.datos["registro"] = {"fichas": len(filas), "tope": tope, "sin_anio": len(sin_anio), "sin_enlace": len(sin_url),
                           "sin_rigor": len(sin_rigor), "sin_metadatos": len(sin_meta), "urls_repetidas": len(dup),
                           "huecos": len(huecos), "no_citadas": len(no_citadas), "lectura": dict(lect)}
    R.evidencia("registro", f"{len(filas)} fichas (tope F-{tope}); lectura: " + ", ".join(f"{k} {v}" for k, v in lect.most_common())
                + f"; {len(no_citadas)} fichas que ningún nodo cita.")
    pct_completa = round(100 * lect.get("completa", 0) / len(filas)) if filas else 0
    if pct_completa < 5:
        R.amenaza("registro", "media", "Casi nada se leyó completo",
                  f"Solo {lect.get('completa', 0)} de {len(filas)} fichas ({pct_completa}%) tienen lectura completa; "
                  f"{lect.get('ficha', 0) + lect.get('fragmento', 0) + lect.get('sin_dato', 0)} se apoyan en ficha, fragmento o nada.",
                  "research/fuentes/fichas_meta.json",
                  "Priorizar lectura completa de las fichas A-B que más se citan (lista en lectura_pendiente.md).")
    deuda = [(sin_anio, "sin año"), (sin_url, "sin enlace"), (sin_rigor, "sin nivel de rigor"), (sin_meta, "sin metadatos de calidad")]
    for lista, que in deuda:
        if lista:
            sev = "media" if que == "sin metadatos de calidad" or len(lista) > 50 else "baja"
            R.amenaza("registro", sev, f"{len(lista)} fichas {que}", ", ".join(f"F-{n}" for n in lista[:12])
                      + (" …" if len(lista) > 12 else ""), "research/fuentes/codice.md",
                      "Completar con la excepción permanente (autor, año, revista, DOI verificados) o pedir autorización.")
    if dup:
        ej = "; ".join(f"{'/'.join('F-%d' % n for n in ns)}" for ns in list(dup.values())[:6])
        R.amenaza("registro", "media", f"{len(dup)} enlaces registrados en más de una ficha sin marcar como duplicado", ej,
                  "research/fuentes/codice.md · fichas_meta.json (duplicado_de)",
                  "Marcar duplicado_de o fusionar; dos fichas de la misma fuente pueden inflar el respaldo del Criterio.")
    if no_vig_citadas:
        R.amenaza("registro", "baja", f"{len(no_vig_citadas)} fichas no vigentes todavía citadas en nodos",
                  ", ".join(f"F-{n}" for n in no_vig_citadas[:12]), "research/_nodes/",
                  "Revisar que el texto del nodo diga que la cifra fue reemplazada (el Criterio ya no la cuenta).")
    if huecos:
        R.evidencia("registro", f"{len(huecos)} números F-n sin ficha (huecos de numeración, sin citas rotas).")


# ---------------------------------------------------------------- 3. coherencia
def coherencia(corpus_vivo, pagina_viva):
    local = RES / "grafo/preguntar/mu-corpus.json"
    if corpus_vivo:
        try:
            a, b = json.loads(leer(corpus_vivo)), json.loads(leer(local))
        except (json.JSONDecodeError, OSError) as e:
            R.amenaza("coherencia", "media", "No se pudo leer un corpus", str(e)[:200], str(corpus_vivo))
            a = b = None
        if a is not None:
            difs = []
            for k in sorted(set(a) | set(b)):
                if k in ("restringido", "generado"):
                    continue
                if a.get(k) != b.get(k):
                    la = len(a[k]) if hasattr(a.get(k), "__len__") else a.get(k)
                    lb = len(b[k]) if hasattr(b.get(k), "__len__") else b.get(k)
                    difs.append(f"{k} (publicado {la} · repo {lb})" if la != lb else f"{k} (mismo tamaño, contenido distinto)")
            serias = [d for d in difs if not d.startswith(("estado", "mago"))]
            if serias:
                R.amenaza("coherencia", "alta", "Pregúntale a Mu responde con un cerebro distinto al del repositorio",
                          "; ".join(serias[:6]), "artefacto Pregúntale a Mu · mu-corpus.json",
                          "Regenerar el corpus y republicarlo (con parchar_senales.py si el conocimiento cifrado debe quedar).")
            elif difs:
                R.amenaza("coherencia", "baja", "El corpus publicado tiene el resumen de estado o la mesa del Mago algo atrasados",
                          "; ".join(difs), "artefacto Pregúntale a Mu · mu-corpus.json",
                          "Se corrige solo en la próxima republicación del corpus.")
            if not a.get("restringido"):
                R.amenaza("coherencia", "media", "El corpus publicado no lleva el conocimiento cifrado (ojo)",
                          "campo restringido vacío", "mu-corpus.json", "Regenerar con MU_CODIGO_OJO al republicar.")
            R.evidencia("coherencia", f"Corpus publicado vs. repo: {len(b.get('nodes', []))} fragmentos y "
                                      f"{len(b.get('fuentes', []))} fuentes en el repo; diferencias: {', '.join(difs) or 'ninguna'}.")
    else:
        R.sin_datos.add("coherencia")
    if pagina_viva:
        viva, repo = leer(pagina_viva), leer(RES / "grafo/preguntar/index.html").replace("\r", "")
        if repo.strip() and repo.strip()[:4000] in viva and repo.strip()[-4000:] in viva:
            R.evidencia("coherencia", "La página publicada de Pregúntale a Mu es la misma del repositorio.")
        else:
            R.amenaza("coherencia", "alta", "La página publicada de Pregúntale a Mu no es la del repositorio",
                      f"{len(viva)} vs {len(repo)} caracteres", "research/grafo/preguntar/index.html",
                      "Ver cuál es la buena (puede haber un cambio sin commitear o una página vieja publicada) y unificar.")
    # GitHub: últimas corridas en main
    rc, out = correr(["gh", "api", "repos/rumipyramid/machine_learning/actions/runs?branch=main&per_page=30",
                      "--jq", ".workflow_runs[] | [.name,.conclusion,.status,.created_at,.head_sha,.id] | @tsv"], timeout=60)
    if rc == 0 and out.strip():
        ultimas = {}
        for l in out.strip().splitlines():
            c = l.split("\t")
            if len(c) >= 6 and c[0] not in ultimas:
                ultimas[c[0]] = c
        head = git("rev-parse", "origin/main")
        for nombre, c in ultimas.items():
            if c[1] not in ("success", "skipped", "") and c[2] == "completed":
                R.amenaza("coherencia", "alta", f"Falló «{nombre}» en main", f"{c[3]} · {c[4][:7]} · {c[1]}",
                          ".github/workflows/", "Abrir la corrida en GitHub Actions y corregir.")
        R.evidencia("coherencia", "Últimas corridas en main: " + "; ".join(f"{n} {c[1] or c[2]} ({c[4][:7]})" for n, c in ultimas.items())
                    + (f"; main está en {head[:7]}." if head else "."))
        fly = ultimas.get("Desplegar Mu en la web (Fly.io)")
        if fly:
            rc2, jobs = correr(["gh", "api", f"repos/rumipyramid/machine_learning/actions/runs/{fly[5]}/jobs",
                                "--jq", ".jobs[].steps[] | [.name,.conclusion] | @tsv"], timeout=60)
            if rc2 == 0 and re.search(r"(?m)^.*flyctl.*\tskipped$|^.*[Dd]esplegar.*\tskipped$", jobs):
                R.amenaza("coherencia", "media", "Mu web (Fly.io) no se despliega aunque la corrida salga en verde",
                          "el paso de despliegue se salta en cada push (falta el secreto FLY_API_TOKEN)",
                          ".github/workflows/deploy-mu-web.yml",
                          "Configurar el secreto o apagar el flujo para que el verde no engañe.")
    else:
        R.evidencia("coherencia", "No se pudo consultar GitHub Actions desde esta sesión.")
    # rutas que CLAUDE.md promete
    versionados = git("ls-files").splitlines()
    carpetas = {str(Path(f).parent) + "/" for f in versionados}
    faltan = []
    for tok in set(re.findall(r"`([^`\s]+)`", leer(ROOT / "CLAUDE.md"))):
        if "/" not in tok or tok.startswith(("http", "~", "$", "/", "-")) or re.search(r"[<>*{}…|]|AAAA|YYYY|THREAD", tok):
            continue
        if not re.search(r"\.[a-z]{2,5}$|/$", tok):
            continue
        cand = [ROOT / tok, RES / tok, RES / "grafo" / tok, ROOT / ".claude/skills" / tok]
        if not any(c.exists() for c in cand) and not any(f.endswith("/" + tok) for f in versionados) \
                and not any(c.endswith("/" + tok) or c == tok for c in carpetas):
            faltan.append(tok)
    if faltan:
        R.amenaza("coherencia", "media" if len(faltan) > 5 else "baja", f"CLAUDE.md nombra {len(faltan)} rutas que no existen",
                  ", ".join(sorted(faltan)[:10]), "CLAUDE.md",
                  "Algunas se crean al usarse (p. ej. la primera decisión de feedback); las demás conviene corregirlas en el mapa, "
                  "porque una sesión nueva confía en esas rutas.")
    else:
        R.evidencia("coherencia", "Todas las rutas que nombra CLAUDE.md existen.")


# ---------------------------------------------------------------- 4. rutinas
def rutinas(archivo):
    import importlib.util
    ub = re.findall(r"(?m)^- \*\*(\d{4}-\d\d-\d\d)\*\*", leer(RES / "lobo/opinion_experto.md").split("## 📔 Bitácora")[-1])
    lobo_ult = max(ub) if ub else None
    bh = json.loads(leer(RES / "black_horse/estado.json") or "{}")
    rev = json.loads(leer(RES / "grafo/revision_estado.json") or "{}")
    imp = json.loads(leer(RES / "grafo/impacto.json") or "{}")
    bit = [json.loads(l) for l in leer(RES / "garaje/bitacora.jsonl").splitlines() if l.strip()]
    chacal_ult = bit[-1]["fecha"] if bit else None
    vistos = [("El Lobo (bitácora)", lobo_ult, 2), ("Black Horse (última corrida guardada)", bh.get("ultima_corrida"), 3),
              ("Revisión semanal de temas e impacto (foto de la base)", (imp.get("base") or {}).get("foto"), 8),
              ("Chacal (última auditoría guardada)", chacal_ult, 30)]
    for nombre, fecha, maximo in vistos:
        d = dias(fecha) if fecha else None
        R.evidencia("rutinas", f"{nombre}: {fecha or 'sin rastro'}" + (f" (hace {d} días)" if d is not None else ""))
        if d is None or d > maximo:
            sev = "media" if nombre.startswith(("El Lobo", "Black Horse", "Revisión")) else "baja"
            R.amenaza("rutinas", sev, f"{nombre.split(' (')[0]} no deja rastro reciente",
                      f"último rastro: {fecha or 'ninguno'}; se espera cada {maximo} días o menos", "research/",
                      "Revisar que la rutina siga corriendo y guardando.")
    if rev.get("ultimo_resumen"):
        R.evidencia("rutinas", f"Último resumen mensual de uso: {rev['ultimo_resumen']}.")
    bus = bh.get("buscado") or {}
    # Desde el 2026-12-26 Black Horse rota por todo el backlog: cada tema tiene su intervalo (los poco consultados
    # esperan hasta 30 días). Solo es amenaza el tema que se pasó de 2,5 veces su intervalo (mínimo 10 días).
    temas_bh = {f["tema_id"]: f for f in json.loads(leer(RES / "black_horse/temas.json") or "{}").get("temas", [])}
    limite = lambda t: max(10, round(2.5 * (temas_bh.get(t, {}).get("intervalo") or 4)))
    viejos = [t for t, f in bus.items() if (temas_bh.get(t) or {}).get("intervalo") and (dias(f) or 0) > limite(t)]
    if viejos:
        R.amenaza("rutinas", "baja", f"{len(viejos)} temas de Black Horse llevan más de lo previsto sin búsqueda",
                  ", ".join(f"{t} ({bus[t]}, toca cada {temas_bh[t].get('intervalo')} días)" for t in viejos),
                  "research/black_horse/estado.json", "Revisar que el turno los esté eligiendo.")
    if not archivo:
        R.sin_datos.add("rutinas")
        return
    try:
        lista = json.loads(leer(archivo))
        lista = lista.get("data", lista) if isinstance(lista, dict) else lista
    except json.JSONDecodeError:
        R.amenaza("rutinas", "baja", "No se pudo leer la lista de rutinas", str(archivo), str(archivo))
        return
    for t in lista:
        nombre = t.get("name", t.get("id"))
        prompt = t.get("prompt") or ((t.get("derived_state") or {}).get("prompt")) or ""
        if not re.search(r"(?i)Machine_Learning|\bMu\b|lobo|black horse", nombre + prompt):
            continue
        if not t.get("enabled"):
            R.evidencia("rutinas", f"«{nombre}» está apagada.")
            continue
        last = t.get("last_run") or {}
        if last.get("status") and "SUCCEEDED" not in last["status"]:
            R.amenaza("rutinas", "alta", f"La rutina «{nombre}» falló en su última corrida", last.get("status"),
                      t.get("id", ""), "Ver la sesión de esa corrida y corregir.")
        rotas = sorted({p for p in re.findall(r"`?((?:research|\.claude|equipo|mu-pi|mu-web)/[\w./-]+\.\w{2,5})`?", prompt)
                        if not (ROOT / p).exists() and "<" not in p})
        if rotas:
            R.amenaza("rutinas", "media", f"La rutina «{nombre}» apunta a archivos que no existen",
                      ", ".join(rotas[:5]), t.get("id", ""),
                      "Actualizar el prompt de la rutina (el repositorio tiene la versión vigente).")
        R.evidencia("rutinas", f"«{nombre}»: última corrida {str(last.get('fired_at', 'sin dato'))[:10]}"
                    + (f", {last['status'].split('_')[-1].lower()}" if last.get("status") else "") + ".")


# ---------------------------------------------------------------- 5. examen de búsqueda
def busqueda(sin_examen):
    hist = RES / "grafo/examen/historial.jsonl"
    filas = [json.loads(l) for l in leer(hist).splitlines() if l.strip()]
    fijas = [h for h in filas if h.get("tipo") == "recuperacion" and h.get("resumen", {}).get("conjunto") == "fijo"
             and h.get("resumen", {}).get("motor") == "node"]
    base = next((h for h in reversed(fijas) if "linea-base" in (h.get("etiqueta") or "")), None)
    preg = json.loads(leer(RES / "grafo/examen/preguntas.json") or "{}").get("preguntas", [])
    sin_rev = [q["id"] for q in preg if not q.get("revisada")]
    R.datos["examen"] = {"preguntas": len(preg), "referencias_sin_revisar": len(sin_rev)}
    if sin_rev:
        R.amenaza("busqueda", "baja", f"{len(sin_rev)} de {len(preg)} respuestas de referencia del examen sin revisar",
                  ", ".join(sin_rev[:10]) + (" …" if len(sin_rev) > 10 else ""), "research/grafo/examen/preguntas.json",
                  "Marcarlas en la página de decisiones: sin referencias revisadas, el examen de respuestas no califica bien.")
    if sin_examen:
        R.sin_datos.add("busqueda")
        return
    rc, out = correr([PY, "research/grafo/examen/examen.py", "recuperar", "--motor", "node", "--etiqueta", "santo"], timeout=900)
    linea = next((l for l in out.splitlines() if l.startswith("{")), None)
    if rc or not linea:
        R.amenaza("busqueda", "alta", "El examen de búsqueda no corre", out.strip()[-240:], "research/grafo/examen/examen.py",
                  "Sin examen nadie nota si un cambio empeora la búsqueda.")
        return
    ahora = json.loads(linea)
    R.datos["examen"]["ahora"] = ahora
    claves = ("nodo_correcto_pct", "fuente_clave_pct", "nodo_primero_pct", "fuente_clave_top10_pct", "mrr_nodo", "mrr_fuente")
    texto = " · ".join(f"{k} {ahora.get(k)}" for k in claves)
    fallan = [l.strip() for l in out.splitlines() if l.strip().startswith("✗")]
    R.evidencia("busqueda", f"Examen hoy (36 preguntas fijas, sin navegador): {texto}; {len(fallan)} preguntas con la fuente "
                            f"clave fuera de las 10 primeras.")
    if base:
        b = base["resumen"]
        peor = [f"{k} {b.get(k)} → {ahora.get(k)}" for k in claves if b.get(k) is not None and ahora.get(k) is not None and ahora[k] < b[k]]
        mal = [f"{k} {b.get(k)} → {ahora.get(k)}" for k in ("no_vigentes_en_top10",) if (ahora.get(k) or 0) > (b.get(k) or 0)]
        R.evidencia("busqueda", f"Línea base aprobada: {base['etiqueta'].split(' ')[0]} ({base['fecha']}).")
        if peor:
            sev = "alta" if any(k.startswith(("nodo_correcto", "fuente_clave_pct")) for k in peor) else "media"
            R.amenaza("busqueda", sev, "Mu encuentra peor que en la línea base aprobada", "; ".join(peor),
                      "research/grafo/examen/", "Ver qué commit desde la línea base lo causó antes de seguir agregando.")
        if mal:
            R.amenaza("busqueda", "baja", "Más fuentes no vigentes entre las 10 primeras que en la línea base", "; ".join(mal),
                      "research/grafo/examen/", "Revisar qué ficha marcada como reemplazada sigue subiendo en la búsqueda.")
    else:
        R.amenaza("busqueda", "media", "No hay línea base aprobada para comparar", "historial sin etiqueta linea-base",
                  "research/grafo/examen/historial.jsonl")
    if ahora.get("fuente_clave_top10_pct") is not None and ahora["fuente_clave_top10_pct"] < 80:
        R.amenaza("busqueda", "media", "La fuente clave queda fuera de las 10 primeras en 1 de cada 4 preguntas o más",
                  f"fuente clave entre las 10 primeras: {ahora['fuente_clave_top10_pct']}%; " + ", ".join(f.split(' nodos')[0].replace('✗ ', '') for f in fallan),
                  "research/grafo/preguntar/index.html (búsqueda)",
                  "El modelo solo ve las primeras fuentes: si la clave queda abajo, la respuesta se arma con fuentes de segunda.")


# ---------------------------------------------------------------- 6. calidad de respuesta
def respuesta(db):
    if not db:
        imp = json.loads(leer(RES / "grafo/impacto.json") or "{}")
        m = imp.get("metricas", {})
        R.sin_datos.add("respuesta")
        R.evidencia("respuesta", f"Sin base fresca: última foto {(imp.get('base') or {}).get('foto')} — {m.get('valoradas')} "
                                 f"valoradas, {m.get('util_pct')}% útiles.")
        return
    d = Path(db)
    cargar = lambda c: [json.loads(p.read_text(encoding="utf-8")) for p in sorted((d / c).glob("*.json"))] if (d / c).exists() else []
    cons, usos, inv = cargar("consultas"), cargar("usos"), cargar("investigar")
    recientes = [c for c in cons if (dias(c.get("at", "")) or 999) <= 30]
    niveles = Counter((c.get("criterio") or {}).get("nivel") if isinstance(c.get("criterio"), dict) else c.get("criterio") or "sin dato"
                      for c in recientes)
    cubierto = Counter(c.get("cubierto") for c in recientes)
    valor = Counter(u.get("valor") for u in usos)
    v3 = [u for u in usos if str(u.get("v")) == "3"]
    log, com = Counter(u.get("logica") for u in v3), Counter(u.get("comprension") for u in v3)
    no_util_rec = [u for u in usos if u.get("valor") == "no_util" and (dias(u.get("at", "")) or 999) <= 14]
    sin_revisar = [u for u in usos if u.get("revision") == "pendiente"]
    con_resp = sum(1 for c in cons if c.get("respuesta"))
    R.datos["respuesta"] = {"consultas": len(cons), "consultas_30d": len(recientes), "valoradas": len(usos),
                            "valor": dict(valor), "criterio_30d": dict(niveles), "cubierto_30d": dict(cubierto)}
    R.evidencia("respuesta", f"{len(cons)} consultas ({len(recientes)} en 30 días), {len(usos)} valoradas: "
                + ", ".join(f"{k} {v}" for k, v in valor.items()) + ". Respaldo del Criterio en 30 días: "
                + ", ".join(f"{k} {v}" for k, v in niveles.most_common()) + ". Cobertura: "
                + ", ".join(f"{k} {v}" for k, v in cubierto.most_common()) + ".")
    if v3:
        R.evidencia("respuesta", "Ficha v3 — ¿se entiende?: " + ", ".join(f"{k} {v}" for k, v in com.items())
                    + " · ¿razonamiento con sentido?: " + ", ".join(f"{k} {v}" for k, v in log.items()) + ".")
    if no_util_rec:
        R.amenaza("respuesta", "media", f"{len(no_util_rec)} respuesta(s) marcadas «no me sirvió» en las últimas 2 semanas",
                  "nodo: " + ", ".join(sorted({u.get('node', '?') for u in no_util_rec})) + "; comprensión: "
                  + ", ".join(str(u.get("comprension")) for u in no_util_rec), "base de Pregúntale a Mu · usos",
                  "Pasar por la revisión de feedback (feedback.py propuestas) y agregar la pregunta al examen si él lo aprueba.")
    if len(usos) < 10:
        R.amenaza("respuesta", "media", "Muy pocas valoraciones para medir la calidad de respuesta",
                  f"{len(usos)} valoradas de {len(cons)} consultas ({round(100 * len(usos) / max(1, len(cons)))}%)",
                  "base de Pregúntale a Mu · usos",
                  "Con menos de 10 valoraciones no se puede distinguir una baja real de una impresión: pedir la ficha en cada respuesta.")
    firme = niveles.get("firme", 0)
    total_n = sum(v for k, v in niveles.items() if k != "sin dato")
    if total_n and firme / total_n < 0.15:
        R.amenaza("respuesta", "media", "Mu casi nunca llega a respaldo firme",
                  f"{firme} de {total_n} respuestas con Criterio en 30 días salieron firmes", "criterio.py · fichas_meta.json",
                  "La causa principal es la lectura: una ficha A-B leída solo por ficha no sostiene «firme». Leer las más citadas.")
    if sin_revisar:
        R.evidencia("respuesta", f"{len(sin_revisar)} valoraciones esperan la revisión semanal de feedback.")
    autorizados = [i for i in inv if i.get("estado") == "autorizado"]
    if autorizados:
        R.amenaza("respuesta", "media", f"{len(autorizados)} pedido(s) a Trinidad autorizados sin investigar",
                  "autorizados el " + ", ".join(str(i.get("autorizado_at", i.get("at", "")))[:10] for i in autorizados),
                  "base de Pregúntale a Mu · investigar", "Correr /trinidad cola: él ya dio el sí.")
    if con_resp < len(cons) and con_resp < 20:
        R.evidencia("respuesta", f"Solo {con_resp} consultas guardan la respuesta dada (se guarda desde el 2026-12-11).")


# ---------------------------------------------------------------- 7. señales, patrones y archivo social
def senales():
    try:
        import importlib
        sys.path.insert(0, str(RES / "black_horse"))
        bh = importlib.import_module("black_horse")
        banco = bh.banco() if hasattr(bh, "banco") else []
    except Exception as e:  # noqa: BLE001 — se reporta como evidencia
        banco = []
        R.amenaza("senales", "media", "No se pudo leer el banco de señales", str(e)[:200], "research/black_horse/")
    lista = banco if isinstance(banco, list) else banco.get("senales", []) if isinstance(banco, dict) else []
    est = Counter(s.get("estado", "?") for s in lista)
    pat = json.loads(leer(RES / "black_horse/patrones.json") or "{}")
    pats = pat.get("patrones", []) if isinstance(pat, dict) else []
    formados = [p for p in pats if p.get("estado") == "formado"]
    sin_rev = [p for p in formados if not p.get("revisado")]
    soc = leer(RES / "fuentes/archivo_social.md")
    n_prensa, n_redes = len(re.findall(r"(?m)^\| N-\d+ \|", soc)), len(re.findall(r"(?m)^\| S-\d+ \|", soc))
    R.evidencia("senales", f"Banco de señales: {len(lista)} (" + ", ".join(f"{k} {v}" for k, v in est.items())
                + f"); patrones: {len(formados)} formados, {len(pats) - len(formados)} en formación o históricos; "
                  f"archivo social: {n_prensa} de prensa, {n_redes} de redes.")
    if sin_rev:
        R.amenaza("senales", "baja", f"{len(sin_rev)} patrón(es) formados sin revisar",
                  ", ".join(f"{p.get('id')} {p.get('titulo', '')[:60]}" for p in sin_rev), "research/black_horse/patrones.json",
                  "Revisarlo con él: sin revisión no entra a las respuestas.")
    salidas = [s for s in lista if s.get("estado") in ("vencida", "reemplazada") and not s.get("integrada")]
    if salidas:
        R.amenaza("senales", "media", f"{len(salidas)} señal(es) fuera de vigencia sin integrar",
                  ", ".join(s.get("id", "?") for s in salidas), "research/black_horse/senales.json",
                  "Correr black_horse.py integrar.")
    por_nodo = defaultdict(Counter)
    for s in lista:
        if s.get("estado") == "vigente":
            por_nodo[s.get("nodo")][re.sub(r"^https?://(www\.)?", "", s.get("enlace", "")).split("/")[0]] += 1
    for nodo, c in por_nodo.items():
        tot = sum(c.values())
        dom, n = c.most_common(1)[0] if c else ("", 0)
        if tot >= 3 and n / tot >= 0.5:
            R.amenaza("senales", "baja", f"Eco: la mitad o más de las señales vigentes de «{nodo}» vienen de {dom}",
                      f"{n} de {tot}", "research/black_horse/senales.json", "Buscar una segunda fuente independiente.")


# ---------------------------------------------------------------- 8. errores humanos o de la IA
CIFRA = re.compile(r"(?<![\w-])(\d[\d.,]*\s?%|US\$\s?\d|S/\.?\s?\d|\$\s?\d|€\s?\d|\d[\d.,]*\s?(?:millones|mil millones|billones))")
CODIGO = re.compile(r"\b[FSNBEP]-\d+\b|F-\d+\s?a\s?F-\d+|\[\^|\bfuente\b", re.I)


def cifras_sin_cita():
    por_nodo, ejemplos = Counter(), []
    for p in sorted((RES / "_nodes").glob("*.md")):
        seccion = ""
        for l in leer(p).splitlines():
            if l.startswith("#"):
                seccion = l
                continue
            if re.search(r"(?i)conexiones|bitácora|bitacora|aportes de el lobo|señales integradas", seccion):
                continue
            if re.match(r"^\s*\|?\s*[-:| ]+\|?\s*$", l) or l.startswith(">"):
                continue
            if CIFRA.search(l) and not CODIGO.search(l):
                por_nodo[p.stem] += 1
                if len(ejemplos) < 4:
                    ejemplos.append(f"{p.stem}: «{re.sub(r'\\s+', ' ', l.strip())[:110]}»")
    return por_nodo, ejemplos


def errores():
    por_nodo, ej = cifras_sin_cita()
    total = sum(por_nodo.values())
    R.datos["cifras_sin_cita"] = dict(por_nodo.most_common(10))
    if total:
        R.amenaza("errores", "media" if total > 40 else "baja", f"{total} líneas de nodos con cifras y sin código de fuente en la misma línea",
                  "más: " + ", ".join(f"{n} {c}" for n, c in por_nodo.most_common(5)) + ". Ej.: " + " · ".join(ej[:2]),
                  "research/_nodes/",
                  "Muchas son contexto de un párrafo citado arriba; revisar las de las secciones de síntesis, que Mu usa para fijar criterio.")
    base7 = git("rev-list", "-1", "--before=7 days ago", "HEAD")
    if base7:
        rc, out = correr([PY, "research/grafo/examen/congelado.py", base7], timeout=120)
        if rc != 0:
            R.amenaza("errores", "alta", "Un commit de la última semana cambió el calificador del examen junto con Mu",
                      out.strip().splitlines()[-1][:240] if out.strip() else "", "research/grafo/examen/",
                      "Una mejora del puntaje así puede ser la vara moviéndose: revisar ese commit.")
        else:
            R.evidencia("errores", "Ningún commit de la última semana cambió el calificador del examen junto con Mu.")
    skills = sorted(p.name for p in (ROOT / ".claude/skills").iterdir() if p.is_dir())
    sin_md = [s for s in skills if not (ROOT / ".claude/skills" / s / "SKILL.md").exists()]
    claude = leer(ROOT / "CLAUDE.md")
    sin_mapa = [s for s in skills if f"{s}/" not in claude and f"/{s}" not in claude and f"`{s}`" not in claude]
    if sin_md:
        R.amenaza("errores", "media", "Skills sin SKILL.md (Claude Code no las reconoce)", ", ".join(sin_md), ".claude/skills/")
    if sin_mapa:
        R.amenaza("errores", "baja", f"{len(sin_mapa)} skills que CLAUDE.md no menciona", ", ".join(sin_mapa), "CLAUDE.md",
                  "Agregarlas al mapa para que una sesión nueva sepa que existen.")
    outs = sorted(p.name for p in (RES / "_outputs").glob("*") if p.is_file())
    alma = leer(RES / "alma.md")
    huerf = [o for o in outs if o not in alma]
    if huerf:
        R.amenaza("errores", "baja", f"{len(huerf)} entregables que alma.md no lista", ", ".join(huerf[:6]), "research/_outputs/",
                  "Agregarlos al índice o confirmar que son viejos.")
    pend = leer(RES / "lobo/pendientes_cronista.md")
    abiertos = len(re.findall(r"\|\s*abierto\s*\|", pend))
    vig = len(re.findall(r"por confirmar", leer(RES / "lobo/aportes_mu.md")))
    R.evidencia("errores", f"Avisos de El Lobo para cronista abiertos: {abiertos}; marcas de vigencia por confirmar: {vig}.")
    if abiertos > 80:
        R.amenaza("errores", "baja", f"{abiertos} avisos de cita de El Lobo sin cerrar", "research/lobo/pendientes_cronista.md",
                  "research/lobo/pendientes_cronista.md", "Se cierran 2 por día; a ese ritmo tardan semanas. Ver si conviene una tanda.")
    sucio = R.datos.get("sin_commitear", [])
    if sucio:
        R.evidencia("errores", f"Cambios sin commitear en la copia revisada (antes de revisar): {len(sucio)} archivos.")


# ---------------------------------------------------------------- 9. Chacal
def chacal():
    rc, out = correr([PY, "research/grafo/chacal.py"], timeout=300)
    if rc != 0:
        R.amenaza("chacal", "alta", "El Chacal no corre", out.strip()[-240:], "research/grafo/chacal.py")
        return
    sems = re.findall(r"\[(q\d)\] (.+)\n\s+semáforos: (.+)", out)
    verdes = 0
    for q, texto, s in sems:
        verdes += s.count("🟢")
        R.evidencia("chacal", f"{q}: {s.strip()} — {texto.strip()[:80]}")
    total = sum(s.count("🟢") + s.count("🟡") + s.count("🔴") for _, _, s in sems)
    rub = json.loads(leer(H / "chacal_rubrica.json") or "{}")
    mirados = {n for q in rub.get("preguntas", []) for n in q.get("nodes", [])}
    todos = {p.stem for p in (RES / "_nodes").glob("*.md")}
    fuera = sorted(todos - mirados)
    R.datos["chacal_fuera"] = fuera
    if fuera:
        R.amenaza("chacal", "media" if len(fuera) > len(todos) / 3 else "baja",
                  f"El Chacal no mira {len(fuera)} de {len(todos)} nodos", ", ".join(fuera[:12]) + (" …" if len(fuera) > 12 else ""),
                  "research/grafo/chacal_rubrica.json",
                  "Sumar a sus preguntas los nodos nuevos (diseño por dominios, salud colectiva, carga administrativa…).")
    R.datos["chacal"] = {"verdes": verdes, "total": total}
    if total and verdes == total:
        R.amenaza("chacal", "media", "Los semáforos del Chacal están saturados: todo en verde",
                  f"{verdes} de {total} en verde mientras la valoración de respuestas pide revisar la calidad",
                  "research/grafo/chacal_rubrica.json",
                  "Subir los umbrales (por ejemplo, exigir lectura completa o resumen, no solo relaciones leídas) para que vuelva a distinguir.")


# ---------------------------------------------------------------- informe
def estado_general():
    s = [R.semaforo(a) for a, _ in AREAS]
    return "rojo" if "rojo" in s else "amarillo" if "amarillo" in s else "verde"


def markdown():
    L = [f"# El Santo · salud de Mu · {HOY}", ""]
    eg = estado_general()
    n = Counter(a["severidad"] for a in R.amenazas)
    L += [f"**Estado general: {ICONO[eg]} {eg}** · amenazas: {n.get('alta', 0)} altas, {n.get('media', 0)} medias, "
          f"{n.get('baja', 0)} bajas · revisado en {git('rev-parse', '--short', 'HEAD')} ({git('rev-parse', '--abbrev-ref', 'HEAD')})", ""]
    L += ["## Semáforo por área", "", "| Área | Estado | Evidencia |", "|---|---|---|"]
    for a, nombre in AREAS:
        ev = " · ".join(R.ev[a]) or ("sin datos en esta corrida" if a in R.sin_datos else "—")
        L.append(f"| {nombre} | {ICONO[R.semaforo(a)]} | {ev.replace('|', '/')} |")
    L += ["", "## Amenazas detectadas", ""]
    if not R.amenazas:
        L.append("Ninguna.")
    for i, a in enumerate(sorted(R.amenazas, key=lambda x: (SEV_ORDEN[x["severidad"]], x["area"])), 1):
        L.append(f"{i}. **[{a['severidad']}] {a['titulo']}** — {a['evidencia']} · *dónde:* `{a['donde']}`"
                 + (f" · *sugerencia:* {a['sugerencia']}" if a["sugerencia"] else ""))
    L += ["", "*El Santo solo lee: nada de esto se corrigió. Las sugerencias esperan el sí de Alejandro.*"]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--db"); ap.add_argument("--corpus-vivo"); ap.add_argument("--pagina-viva"); ap.add_argument("--rutinas")
    ap.add_argument("--sin-examen", action="store_true"); ap.add_argument("--sin-pruebas", action="store_true")
    ap.add_argument("--json"); ap.add_argument("--md")
    a = ap.parse_args()
    R.datos["sin_commitear"] = [l[3:] for l in git("status", "--porcelain").splitlines() if l.strip()]
    foto = foto_repo()
    try:
        for paso, f in (("razonamiento", lambda: razonamiento(a.db)), ("integridad", lambda: integridad(a.sin_pruebas)), ("registro", registro),
                        ("coherencia", lambda: coherencia(a.corpus_vivo, a.pagina_viva)), ("rutinas", lambda: rutinas(a.rutinas)),
                        ("busqueda", lambda: busqueda(a.sin_examen)), ("respuesta", lambda: respuesta(a.db)),
                        ("senales", senales), ("errores", errores), ("chacal", chacal)):
            try:
                f()
            except Exception as e:  # noqa: BLE001 — una revisión que se cae es una amenaza, no un silencio
                R.amenaza(paso, "media", f"La revisión de «{paso}» se cayó", f"{type(e).__name__}: {e}"[:240], "research/grafo/elsanto.py")
    finally:
        deshechos = restaurar(foto)
    out = markdown()
    if deshechos:
        out += f"\n*Archivos que los chequeos tocaron y El Santo dejó como estaban: {', '.join(deshechos)}.*\n"
    if a.md:
        Path(a.md).write_text(out, encoding="utf-8")
    else:
        print(out)
    if a.json:
        Path(a.json).write_text(json.dumps({"fecha": str(HOY), "estado": estado_general(),
                                            "areas": {k: {"nombre": n, "estado": R.semaforo(k), "evidencia": R.ev[k]} for k, n in AREAS},
                                            "amenazas": sorted(R.amenazas, key=lambda x: SEV_ORDEN[x["severidad"]]),
                                            "datos": R.datos}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
