"""Genera mu-corpus.json para la página "Pregúntale a Mu" (research/grafo/preguntar/index.html).

Solo stdlib. Parte los nodes de research/_nodes/ por secciones (## / ###) en fragmentos de hasta ~1.800
caracteres (descartando cabeceras puramente administrativas), extrae la tesis ejecutiva de los 31 nodos,
indexa las hipótesis y reglas operativas de todos los nodos, anota cada fila del ledger (codice.md) con rigor,
año, lectura en el grafo y nodos que la citan (para saltos de 2 niveles entre dominios), y suma la mesa completa
del Mago (mago.py) más las Tesis vigentes y la Intuición acumulada de El Lobo (opinion_experto.md).

Uso: python3 research/grafo/preguntar/build_corpus.py
"""
import base64
import datetime as dt
import os
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REL = ROOT / "research" / "grafo" / "relaciones"
RUBRICA = ROOT / "research" / "grafo" / "chacal_rubrica.json"
LOBO = ROOT / "research" / "lobo" / "opinion_experto.md"
sys.path.insert(0, str(ROOT / "research" / "grafo"))
import mago  # noqa: E402  (misma carpeta que chacal.py y mu.py)
import privacidad  # noqa: E402  (documentos con riesgo de privacidad de RIMAC)

# Mismo criterio que research/grafo/chacal.py: estos estados de resolución NO cuentan como resueltos
ABIERTAS = {"en_disputa", "sin_verificar", "mecanismo_en_disputa"}
NODES = ROOT / "research" / "_nodes"
LEDGER = ROOT / "research" / "fuentes" / "codice.md"
META = ROOT / "research" / "fuentes" / "fichas_meta.json"  # calidad por ficha (fichas_meta.py)
OUT = Path(__file__).resolve().parent / "mu-corpus.json"
MAX = 1800
# Secciones que son índice, traslado administrativo o registro, no conocimiento sustantivo
OMITIR = re.compile(
    r"^(Conexiones\b|🔁 Cómo se usa|.*Bitácora|10-17\.\s*Secciones movidas|Cómo se sigue alimentando|Dónde vive cada pieza)",
    re.I,
)
FREF = re.compile(r"\bF-(\d{1,4})\b(?![\s–-]*a[\s–-]*F-\d)")


def node_title(text, stem):
    m = re.search(r"^# (.+)$", text, re.M)
    return m.group(1).strip() if m else stem


def _es_solo_metadato(body):
    """Detecta bloques iniciales que solo traen citas '>' de fecha/versión/origen sin hallazgos."""
    lineas = [
        l.strip()
        for l in body.splitlines()
        if l.strip() and not l.strip().startswith(("#", ">", "---", "*Origen:"))
    ]
    return len(" ".join(lineas)) < 45


def tesis_nodo(stem, text):
    """Extrae un resumen ejecutivo de 1 a 2 frases por cada uno de los 31 nodos para dar contexto a sus fragmentos."""
    secs = re.split(r"(?m)^#{2,3}\s+", text)
    patrones = (
        r"resumen ejecutivo|tl;dr|s[ií]ntesis|veredicto|qu[eé] cambia|respaldado vs|"
        r"patrones transversales|por qu[eé] .* no basta|el mecanismo se transfiere|"
        r"alcance|qu[eé] es\b|playbook vs"
    )
    for pref in (True, False):
        for s in secs[1:]:
            lines = s.splitlines()
            head = lines[0].strip() if lines else ""
            if pref and not re.search(patrones, head, re.I):
                continue
            if OMITIR.match(head):
                continue
            limpias = [
                l.strip()
                for l in lines[1:]
                if l.strip()
                and not l.strip().startswith(("|", ">", "---", "*Origen:", "Esta tabla es"))
            ]
            cuerpo = re.sub(r"\s+", " ", re.sub(r"[*`]", "", " ".join(limpias))).strip()
            if len(cuerpo) >= 60:
                return cuerpo[:340]
    limpias = [
        l.strip()
        for l in secs[0].splitlines()
        if l.strip() and not l.strip().startswith(("#", ">", "---", "|", "*Origen:"))
    ]
    cuerpo = re.sub(r"\s+", " ", re.sub(r"[*`]", "", " ".join(limpias))).strip()
    return cuerpo[:340] if cuerpo else node_title(text, stem)


def senales_black_horse(titulos):
    """Señales recientes de Black Horse (research/black_horse/senales.json) como fragmentos del nodo que tocan.

    Solo las de los últimos 60 días que la guardia no sacó. Son señales, no fuentes del registro: no llevan
    código F-n y el Criterio nunca las cuenta como respaldo."""
    try:
        sys.path.insert(0, str(ROOT / "research" / "black_horse"))
        import black_horse as _bh
        lista = _bh.para_mu()
        solidez = _bh.SOLIDEZ
    except Exception:
        return []
    out = []
    for s in lista:
        if s["nodo"] not in titulos:
            continue
        sol = solidez.get(s["solidez"], s["solidez"]).split(" (")[0]
        if s.get("preprint"):
            sol += ", preprint sin revisión por pares"
        efecto = _bh.EFECTOS.get(s.get("efecto", ""), "")
        antes = f" Mu decía: «{s['nodo_dice']}»." if s.get("nodo_dice") and s.get("efecto") in ("contradice", "actualiza") else ""
        texto = (f"{s['que']} Lo dice {s['quien']}, publicado el {s['fecha_publicacion']}. Solidez: {sol}; es una "
                 f"señal reciente, no una fuente verificada del registro."
                 f"{' Efecto: ' + efecto + '.' if efecto else ''}{antes} Qué cambia: {s['que_cambia']} "
                 f"Enlace: {s['enlace']}")
        out.append({"k": "node", "node": s["nodo"], "titulo": titulos[s["nodo"]],
                    "seccion": f"🐎 Señal reciente {s['id']} ({s['fecha_publicacion']})", "texto": texto[:MAX]})
    return out


def senales_panel(titulos):
    """Datos del panel «Señales» de la página: las señales vigentes de Black Horse con todos sus campos, las que ya no
    cuentan para Mu (con su estado, desde cuándo y por qué) y los temas que vigila, para navegar el banco por tema. Viaja aparte de los fragmentos para que la página nunca las mezcle con las
    fuentes que respaldan una respuesta. La página recalcula los días que le quedan a cada una con la fecha de hoy."""
    try:
        sys.path.insert(0, str(ROOT / "research" / "black_horse"))
        import black_horse as _bh
        todas, solidez, ventana = _bh.banco(), _bh.SOLIDEZ, _bh.VENTANA
        lista = [s for s in todas if s["cuenta_para_mu"]]
        temas = _bh.leer_json(_bh.TEMAS, {}).get("temas", [])
        buscado = _bh.leer_json(_bh.ESTADO, {}).get("buscado", {})
    except Exception:
        return None
    corto = lambda n: (titulos.get(n) or n).split(":")[0].strip()
    vistos, out_t = set(), []
    for t in temas + [{"tema_id": s["tema_id"], "nodo": s["nodo"]} for s in lista]:
        if t["tema_id"] in vistos:
            continue
        vistos.add(t["tema_id"])
        # Nombre del tema en palabras: el que puso una persona, si no el nombre del tema, y si no el del nodo.
        nombre = t.get("etiqueta") or t.get("tema") or corto(t.get("nodo"))
        out_t.append({"tema_id": t["tema_id"], "etiqueta": nombre, "nodo": t.get("nodo"),
                      "consultas": t.get("consultas"), "buscado": buscado.get(t["tema_id"])})
    etq = Counter(t["etiqueta"] for t in out_t)
    for t in out_t:  # dos temas con el mismo nombre: se distinguen por el nodo
        if etq[t["etiqueta"]] > 1 and corto(t.get("nodo")) != t["etiqueta"]:
            t["etiqueta"] += f" · {corto(t.get('nodo'))}"
    campos = ("id", "tema_id", "nodo", "que", "quien", "fecha_publicacion", "enlace", "solidez", "que_cambia", "encontrada")
    out_s = [{**{k: s.get(k) for k in campos}, "nodo_titulo": titulos.get(s["nodo"], s["nodo"]),
              "solidez_txt": solidez.get(s["solidez"], s["solidez"])} for s in lista]
    out_s.sort(key=lambda s: (s["fecha_publicacion"], s["id"]), reverse=True)
    # Banco: ninguna señal desaparece (regla del usuario, 2026-12-12). Las que ya no cuentan como vigentes viajan
    # aparte, con su estado, la fecha del cambio y qué las reemplazó, para consultarlas por tema. Nunca llegan a las
    # respuestas de Mu: los fragmentos salen solo de las vigentes.
    out_b = [{**{k: s.get(k) for k in campos}, "nodo_titulo": titulos.get(s["nodo"], s["nodo"]),
              "solidez_txt": solidez.get(s["solidez"], s["solidez"]), "estado": s["estado"], "estado_fecha": s.get("desde", ""),
              "reemplazada_por": s.get("reemplazada_por", ""), "motivo": s.get("estado_motivo", ""),
              # al salir del panel se integra al registro de fuentes y a su nodo (regla del usuario, 2026-12-25)
              "integrada": ({"ficha": s["integrada"].get("ficha"), "nodo": bool(s["integrada"].get("nodo"))}
                            if (s.get("integrada") or {}).get("ficha") else None)}
             for s in todas if not s["cuenta_para_mu"] and s.get("tema_id")]
    out_b.sort(key=lambda s: (s["estado_fecha"] or s["fecha_publicacion"], s["id"]), reverse=True)
    # En el panel solo salen los temas en los que Black Horse ya encontró una o más señales (pedido del usuario,
    # 2026-12-26); los demás siguen en su rotación y solo se cuentan como vigilados.
    con_senal = {s["tema_id"] for s in todas if s.get("tema_id")}
    vigilados = sum(1 for t in temas if _bh.en_rotacion(t))  # Black Horse busca solo los de 3 consultas o más
    out_t = [t for t in out_t if t["tema_id"] in con_senal]
    return {"ventana": ventana, "temas": out_t, "vigilados": vigilados, "lista": out_s, "banco": out_b,
            "patrones": patrones_panel(titulos)}


def patrones_al_dia():
    """Los patrones calculados en el momento con el banco y los ejes de hoy (research/black_horse/patrones.py), para que
    el paso del tiempo (histórico a los 90 días, ventana de 180) cuente aunque no haya entrado una señal. Conserva los
    códigos P-n y las revisiones de patrones.json; no escribe nada. Si falla, usa patrones.json tal cual."""
    try:
        sys.path.insert(0, str(ROOT / "research" / "black_horse"))
        import patrones as _pt
        return _pt.calcular(previo=_pt.bh.leer_json(_pt.PATRONES, {}))
    except Exception:
        try:
            return json.loads((ROOT / "research" / "black_horse" / "patrones.json").read_text(encoding="utf-8"))
        except Exception:
            return None


def patrones_panel(titulos):
    """Datos de la sección «Patrones» (bajo Señales): lo que calculó research/black_horse/patrones.py y quedó en
    patrones.json. Un patrón no es respaldo y viaja aparte de los fragmentos. Las semillas (una sola señal) solo se
    cuentan."""
    doc = patrones_al_dia()
    if not doc:
        return None
    campos = ("eje", "id", "nodo", "nombre", "afirma", "frase_nodo", "tipo", "estado", "desde", "faltan", "n",
              "n_fuentes", "solidas", "dias", "preprints", "primera", "ultima", "fuentes", "senales", "por_reglas", "revisado")
    lista = [{**{k: p.get(k) for k in campos}, "nodo_titulo": titulos.get(p["nodo"], p["nodo"])}
             for p in doc.get("patrones", []) if p["estado"] != "semilla"]
    for p in lista:
        p["senales"] = [{k: v for k, v in s.items() if k != "que"} for s in p["senales"]]
    return {"fecha": doc.get("fecha"), "reglas": doc.get("reglas"), "lista": lista,
            "semillas": sum(1 for p in doc.get("patrones", []) if p["estado"] == "semilla"),
            "alertas": [{**a, "nodo_titulo": titulos.get(a["nodo"], a["nodo"])} for a in doc.get("alertas", [])]}


def patrones_black_horse(titulos):
    """Patrones formados y revisados por Alejandro como fragmentos del nodo que tocan, para que Mu pueda decir «varias
    señales recientes sugieren…». Nunca llevan código F-n: el Criterio no los cuenta como respaldo. Llevan las palabras
    clave de su eje (`patron_palabras`): Alejandro pidió el 2026-12-25 que un patrón aparezca "solo si la pregunta está
    relacionada", así que la página lo descarta si la pregunta no nombra ninguna."""
    doc = patrones_al_dia()
    if not doc:
        return []
    try:  # palabras clave del eje: la página solo muestra el patrón si la pregunta nombra alguna (regla del 2026-12-25)
        ejes = {e["id"]: e for e in json.loads((ROOT / "research" / "black_horse" / "ejes.json").read_text(encoding="utf-8"))["ejes"]}
    except (OSError, ValueError, KeyError):
        ejes = {}
    out = []
    for p in doc.get("patrones", []):
        if p["estado"] != "formado" or not p.get("revisado") or p["nodo"] not in titulos:
            continue
        fuentes = "; ".join(f"{f['origen']} ({', '.join(f['ids'])})" for f in p["fuentes"])
        texto = (f"Patrón entre señales recientes, inferido y no verificado como fuente: {p['nombre']}. Lo forman "
                 f"{p['n']} señales de {p['n_fuentes']} fuentes, entre {p['primera']} y {p['ultima']}: {fuentes}. "
                 f"{p['afirma']} No es una fuente del registro ni respaldo.")
        out.append({"k": "node", "node": p["nodo"], "titulo": titulos[p["nodo"]],
                    "seccion": f"🧩 Patrón {p['id']} ({p['ultima']})", "texto": texto[:MAX],
                    "patron_palabras": ejes.get(p["eje"], {}).get("palabras", [])})
    return out


# Dónde cortar un texto largo sin partir una frase: los nodos vienen con líneas partidas a ~120 caracteres, así que un
# salto de línea cualquiera suele caer a mitad de frase. Se prefiere, en este orden y sin bajar del 40% de MAX:
# un párrafo en blanco, el inicio de un ítem de lista, fila de tabla o subtítulo, el fin de una frase, cualquier salto
# de línea y, en último caso, un espacio.
FIN_FRASE = re.compile(r"[.!?…:;)\]»”\"](\*\*|\*|_)?(?=\s+[\-*•|#>¿¡(\[\"“«0-9A-ZÁÉÍÓÚÑ])")
ITEM = re.compile(r"\n(?=[ \t]*(?:[-*•]\s|[|#>]|\d+[.)]\s))")


def punto_de_corte(body):
    c = _corte(body)
    # Un subtítulo va con el texto que sigue, no al final del fragmento anterior
    ini = body.rfind("\n", 0, c - 1) + 1 if c > 1 else 0
    while ini > MAX * 0.4 and body[ini:c].lstrip().startswith("#"):
        c = ini
        ini = body.rfind("\n", 0, c - 1) + 1
    return c


def _corte(body):
    lim = int(MAX * 0.4)
    c = body.rfind("\n\n", 0, MAX)
    if c > lim:
        return c
    items = [m.start() for m in ITEM.finditer(body, 0, MAX)]
    if items and items[-1] > lim:
        return items[-1]
    frases = [m.end() for m in FIN_FRASE.finditer(body, 0, MAX)]
    if frases and frases[-1] > lim:
        return frases[-1]
    for sep in ("\n", " "):
        c = body.rfind(sep, 0, MAX)
        if c > MAX // 2:
            return c
    return MAX


def split_node(stem, text):
    title = node_title(text, stem)
    parts, head, buf = [], title, []
    for line in text.splitlines():
        m = re.match(r"^(#{2,3}) (.+)$", line)
        if m:
            if buf:
                parts.append((head, "\n".join(buf).strip()))
            head, buf = m.group(2).strip(), []
        else:
            buf.append(line)
    if buf:
        parts.append((head, "\n".join(buf).strip()))
    chunks = []
    for idx, (head, body) in enumerate(parts):
        if not body or OMITIR.match(head):
            continue
        if idx == 0 and head == title and _es_solo_metadato(body):
            continue
        while body:
            if len(body) <= MAX:
                piece, body = body, ""
            else:
                cut = punto_de_corte(body)
                piece, body = body[:cut].rstrip(), body[cut:].lstrip()
            chunks.append({"k": "node", "node": stem, "titulo": title, "seccion": head, "texto": piece})
    return chunks


def ledger_rows():
    rows = []
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| F-"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split(" | ")]
        if len(c) < 9:
            continue
        rows.append({
            "k": "fuente",
            "id": c[0],
            "autor": c[1],
            "anio": c[2],
            "titulo": c[3],
            "rigor": c[4],
            "resumen": c[5],
            "uso": c[6],
            "url": c[7],
            "registrado": c[8],
        })
    return rows


def year(s):
    ys = [int(y) for y in re.findall(r"(?<!\d)(19\d\d|20\d\d)(?!\d)", s or "")]
    return max(ys) if ys else None


def rigor(s):
    m = re.search(r"\b([A-E])\b", s or "")
    return m.group(1) if m else "?"


def nodos_por_fuente():
    """Mapa F-n -> lista ordenada de nodos que la citan explícitamente en research/_nodes/."""
    mapa = defaultdict(set)
    for p in sorted(NODES.glob("*.md")):
        txt = p.read_text(encoding="utf-8")
        for num in FREF.findall(txt):
            mapa[f"F-{int(num)}"].add(p.stem)
    return {k: sorted(v) for k, v in mapa.items()}


def meta_fichas():
    """Calidad por ficha (cómo se leyó, si sigue vigente, si es preprint). Sin el archivo, ninguna ficha trae metadatos."""
    try:
        return json.loads(META.read_text(encoding="utf-8"))["fichas"]
    except (OSError, ValueError, KeyError):
        return {}


def grafo(fuentes):
    """Anota cada ficha con lo que el grafo sabe de ella y devuelve contradicciones y discrepancias."""
    tri = [json.loads(l) for l in (REL / "triples.jsonl").read_text(encoding="utf-8").splitlines() if l]
    ent = json.loads((REL / "entidades.json").read_text(encoding="utf-8"))
    est = json.loads((REL / "estado.json").read_text(encoding="utf-8"))
    sem = {f for b in est["barridos"] for f in b["f_ids"]}
    lec = {}
    for t in tri:
        lec.setdefault(t["f"], set()).add(t["lectura"])
    res = {r["triple"]: r for r in est.get("resoluciones", [])}
    nombre = lambda i: ent.get(i, {}).get("nombre", i)
    tens = []
    for t in tri:
        if t["p"] not in ("contradice", "refuta"):
            continue
        r = res.get(t["id"], {})
        e = r.get("estado", "sin_resolver")
        tens.append({
            "id": t["id"],
            "f": t["f"],
            "s": nombre(t["s"]),
            "p": t["p"],
            "o": nombre(t["o"]),
            "apoyo": t["apoyo"],
            "estado": e,
            "nota": r.get("nota", ""),
            "abierta": e == "sin_resolver" or e in ABIERTAS,
        })
    por_fuente = nodos_por_fuente()
    meta = meta_fichas()
    for f in fuentes:
        f["rig"] = rigor(f["rigor"])
        f["y"] = year(f["anio"])
        f["sem"] = f["id"] in sem
        f["deep"] = bool(lec.get(f["id"], {"ficha"}) - {"ficha"})
        f["nodos"] = por_fuente.get(f["id"], [])
        m = meta.get(f["id"], {})
        f["lec"] = m.get("lectura", "sin_dato")  # completa · resumen · fragmento · ficha · sin_dato
        f["est"] = m.get("estado", "vigente")  # vigente · reemplazada · no_usar_como_dato
        f["rpor"] = m.get("reemplazada_por") or ""
        f["pre"] = bool(m.get("preprint"))
        f["dup"] = m.get("duplicado_de") or ""  # mismo estudio registrado antes con este F-n: cuenta una sola vez
        f["rev"] = m.get("revisar_antes") or ""  # dato de coyuntura: revisar si sigue vigente después de esta fecha
    disc = [{"f": d["f"], "detalle": d["detalle"]} for d in est["discrepancias"] if d.get("estado") != "cerrada"]
    return tens, disc


def hipotesis():
    """Filas de los tableros de hipótesis en todos los nodos de research/_nodes/."""
    out = []
    for p in sorted(NODES.glob("*.md")):
        stem = p.stem
        text = p.read_text(encoding="utf-8")
        for l in text.splitlines():
            m = re.match(r"\|\s*\*\*([A-Z]{1,3}\d+)\*\*\s*\|(.*?)\|(.*?)\|(.*?)\|", l)
            if not m:
                continue
            st = m.group(3)
            pos = {k: st[:140].find(k) for k in ("refutada", "respaldada", "parcial", "abierta") if k in st[:140]}
            out.append({
                "id": m.group(1),
                "node": stem,
                "texto": re.sub(r"\*\*", "", m.group(2)).strip(),
                "estado": min(pos, key=pos.get) if pos else "otra",
                "detalle": re.sub(r"\*\*", "", st).strip()[:900],
                "prueba": re.sub(r"\*\*", "", m.group(4)).strip()[:300],
            })
    return out


def reglas_operativas():
    """Reglas explícitas de decisión destiladas en los nodos (ej. C1..C22, CH1..CH3, RF1..RF6)."""
    out = []
    for p in sorted(NODES.glob("*.md")):
        txt = p.read_text(encoding="utf-8")
        bloques = re.split(r"(?m)^-\s+\*\*([A-Z]{1,3}\d+)\s+[—–-]\s+", txt)
        for i in range(1, len(bloques), 2):
            codigo = bloques[i].strip()
            resto = bloques[i + 1].split("\n\n")[0].strip()
            partes = resto.split("**", 1)
            titulo = re.sub(r"[*`]", "", partes[0]).strip()
            detalle = re.sub(r"\s+", " ", re.sub(r"[*`]", "", partes[1] if len(partes) > 1 else "")).strip()[:550]
            fuentes = [f"F-{int(n)}" for n in dict.fromkeys(FREF.findall(resto))][:8]
            out.append({
                "id": codigo,
                "node": p.stem,
                "titulo": titulo,
                "texto": detalle,
                "fuentes": fuentes,
            })
    return out


def mago_mesa():
    """Mesa completa del Mago + Tesis vigentes e Intuición acumulada de El Lobo."""
    m = mago.mesa("", None)
    intu, tesis_lobo, modo, cur = [], [], None, None
    for line in LOBO.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            if "Tesis vigentes" in line:
                modo, cur = "tesis", None
            elif "Intuición acumulada" in line:
                modo, cur = "intu", None
            else:
                modo, cur = None, None
            continue
        if not modo:
            continue
        h = re.match(r"^### (\d+)\. (.+)$", line)
        if h:
            cur = {"n": int(h.group(1)), "titulo": re.sub(r"[*`]", "", h.group(2)).strip(), "texto": ""}
            (tesis_lobo if modo == "tesis" else intu).append(cur)
        elif cur is not None:
            tope = 900
            if len(cur["texto"]) < tope:
                cur["texto"] = (cur["texto"] + " " + re.sub(r"[*`]", "", line.strip())).strip()[:tope]
    # Desde 2026-12-05 la sección guarda 24 heurísticas madre; sus casos viven en research/lobo/intuiciones_casos.md.
    # Texto de cada lección = enunciado + cómo se usa (sin las viñetas de casos y fuentes) + títulos de sus casos,
    # para que la búsqueda por palabras encuentre la madre desde el ejemplo concreto.
    try:
        sys.path.insert(0, str(LOBO.parent))
        import lobo as _lobo
        casos = _lobo.casos()
    except Exception:
        casos = []
    for i in intu:
        i["titulo"] = re.sub(r"[*`]", "", i["titulo"])
        i["texto"] = re.sub(r"\s-\s(Casos|Fuentes más sólidas|Solidez|Último caso)\b.*$", "", i["texto"])
        i["texto"] = re.sub(r"^Lectura profunda de (F-\d+)\s*\([^)]*\)\.?\s*", r"Base: \1. ", i["texto"])
        propios = [c for c in casos if c["madre"] == i["n"]]
        if propios:
            fu = sorted({f for c in propios for f in c["fuentes"]})
            i["texto"] += " Casos: " + "; ".join(re.sub(r"[*`]", "", c["titulo"]) for c in propios)
            i["texto"] += " Fuentes de los casos: " + ", ".join("F-%d" % f for f in fu[:12]) + "."
            i["provisional"] = not sum(c["lectura"] == "completa" for c in propios) >= 2
            i["casos"] = [{"t": re.sub(r"[*`]", "", c["titulo"]), "f": ["F-%d" % f for f in c["fuentes"][:2]],
                           "l": c["lectura"]} for c in propios]
    return {
        "puentes": m["puentes"],
        "entidades": m["entidades"][:200],
        "tensiones": m["tensiones"],
        "cadenas": m["cadenas"][:200],
        "intuiciones": intu,
        "tesis_lobo": tesis_lobo,
    }


def relaciones():
    """Relaciones del grafo semántico en forma compacta: [sujeto, relación, objeto, fuente, fuerza, apoyo]."""
    ents = json.loads((REL / "entidades.json").read_text(encoding="utf-8"))
    nom = lambda i: (ents.get(i) or {}).get("nombre", i.replace("_", " "))
    out = []
    for line in (REL / "triples.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        t = json.loads(line)
        out.append([nom(t["s"]), t["p"], nom(t["o"]), t["f"], t.get("fuerza", ""), (t.get("apoyo") or "")[:180]])
    return out


def estado():
    try:
        out = subprocess.run(
            [sys.executable, str(ROOT / "research" / "grafo" / "mu.py")],
            capture_output=True,
            text=True,
            cwd=ROOT,
            timeout=120,
        ).stdout
    except Exception:
        return {}
    lines = [l for l in out.splitlines() if l and not l.startswith("panel:")]
    return {"lineas": lines}


def separar_restringido(data):
    """Saca del corpus público lo que toca información interna de RIMAC (research/fuentes/privacidad.json).

    Lo separado viaja cifrado (AES-GCM, clave por PBKDF2-SHA256) solo si la variable de entorno MU_CODIGO_OJO trae el
    código del ojo; sin ella se descarta y el corpus sale sin ese conocimiento. El código nunca se escribe en el repo.
    """
    pat, completos = privacidad.patron(), privacidad.nodos_completos()

    def toca(x):
        s = json.dumps(x, ensure_ascii=False)
        return bool(pat.search(s)) or any(n in s for n in completos)

    priv = {"tesis_nodos": {}, "listas": {}, "fuentes": [], "parches": {}}
    for k in list(data["tesis_nodos"]):
        if k in completos or toca(data["tesis_nodos"][k]):
            priv["tesis_nodos"][k] = data["tesis_nodos"].pop(k)

    def guardar(ruta, x):
        priv["listas"].setdefault(ruta, []).append(x)

    # Fragmentos de nodos: un nodo interno se esconde entero; en un nodo público solo se esconden los párrafos que
    # tocan información interna, y el resto del fragmento sigue disponible para todos.
    publicos = []
    for c in data["nodes"]:
        if c["node"] in completos:
            guardar("nodes", c)
            continue
        if not toca(c):
            publicos.append(c)
            continue
        parrafos = re.split(r"\n\s*\n", c["texto"])
        dentro = [x for x in parrafos if toca(x) or toca(c["seccion"])]
        fuera = [x for x in parrafos if x not in dentro]
        if fuera and len("".join(fuera)) > 80:
            publicos.append(dict(c, texto="\n\n".join(fuera)))
        if dentro:
            guardar("nodes", dict(c, texto="\n\n".join(dentro)))
    data["nodes"] = publicos

    # Listas del grafo. Un elemento que solo es interno porque nombra un nodo interno en su lista de nodos se queda
    # público sin ese nodo; al abrir el ojo, la versión completa lo reemplaza (mismo _id).
    rutas = [("tensiones",), ("hipotesis",), ("reglas",), ("relaciones",), ("mago", "entidades"),
             ("mago", "cadenas"), ("mago", "tensiones"), ("mago", "puentes"), ("mago", "intuiciones"),
             ("mago", "tesis_lobo")]
    for r in rutas:
        cont = data if len(r) == 1 else data[r[0]]
        ruta, quedan = ".".join(r), []
        for i, x in enumerate(cont.get(r[-1]) or []):
            internos = isinstance(x, dict) and (x.get("node") in completos or x.get("a") in completos
                                                or x.get("b") in completos)
            if not internos and not toca(x):
                quedan.append(x)
                continue
            lista = x.get("nodes") if isinstance(x, dict) else None
            if not internos and isinstance(lista, list) and not toca({k: v for k, v in x.items() if k != "nodes"}):
                resto = [n for n in lista if n not in completos]
                if len(resto) >= 2:
                    _id = f"{ruta}#{i}"
                    quedan.append(dict(x, nodes=resto, _id=_id))
                    guardar(ruta, dict(x, _id=_id))
                    continue
            guardar(ruta, x)
        cont[r[-1]] = quedan

    # Fuentes: una fuente es pública aunque su ficha cuente cómo se usó en un proyecto interno. Solo se esconde
    # entera si su título o su autor son internos; si no, se esconden las frases internas del resumen y del uso.
    def limpiar(t):
        frases = re.split(r"(?<=[.;])\s+", t or "")
        return " ".join(f for f in frases if not toca(f))

    publicas = []
    for f in data["fuentes"]:
        if toca(f"{f.get('titulo', '')} {f.get('autor', '')}"):
            priv["fuentes"].append(f)
            continue
        parche = {}
        for campo in ("resumen", "uso", "rigor"):
            if toca(f.get(campo) or ""):
                parche[campo] = f[campo]
                f[campo] = limpiar(f[campo])
        if any(n in completos for n in f.get("nodos", [])):
            parche["nodos"] = f["nodos"]
            f["nodos"] = [n for n in f["nodos"] if n not in completos]
        if parche:
            priv["parches"][f["id"]] = parche
        publicas.append(f)
    data["fuentes"] = publicas
    codigo = os.environ.get("MU_CODIGO_OJO", "")
    n = len(priv["tesis_nodos"]) + sum(map(len, priv["listas"].values())) + len(priv["fuentes"]) + len(priv["parches"])
    if not codigo:
        print(f"privacidad: {n} piezas restringidas fuera del corpus (sin MU_CODIGO_OJO no viajan)")
        return None
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    sal, iv, it = os.urandom(16), os.urandom(12), 250000
    clave = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sal, iterations=it).derive(codigo.encode())
    ct = AESGCM(clave).encrypt(iv, json.dumps(priv, ensure_ascii=False).encode(), None)
    b = lambda x: base64.b64encode(x).decode()
    print(f"privacidad: {n} piezas restringidas cifradas para el ojo")
    return {"v": 1, "kdf": "PBKDF2-SHA256", "iter": it, "sal": b(sal), "iv": b(iv), "ct": b(ct)}


def main():
    chunks, tesis, titulos = [], {}, {}
    for p in sorted(NODES.glob("*.md")):
        raw = p.read_text(encoding="utf-8")
        raw = re.sub(r"^> \*\*🔒 Privacidad RIMAC.*\n(?:>.*\n)*\n?", "", raw, flags=re.M)  # etiqueta, no conocimiento
        tesis[p.stem] = tesis_nodo(p.stem, raw)
        titulos[p.stem] = node_title(raw, p.stem)
        chunks += split_node(p.stem, raw)
    chunks += senales_black_horse(titulos)
    chunks += patrones_black_horse(titulos)
    fuentes = ledger_rows()
    tens, disc = grafo(fuentes)
    rub = json.loads(RUBRICA.read_text(encoding="utf-8"))["dimensiones"]
    data = {
        "generado": dt.date.today().isoformat(),
        "estado": estado(),
        "tesis_nodos": tesis,
        "nodes": chunks,
        "fuentes": fuentes,
        "tensiones": tens,
        "discrepancias": disc,
        "hipotesis": hipotesis(),
        "reglas": reglas_operativas(),
        "mago": mago_mesa(),
        "relaciones": relaciones(),
        "rubrica": {k: {"def": v["def"], "verde": v["verde"], "amarillo": v["amarillo"]} for k, v in rub.items()},
        "senales": senales_panel(titulos),
    }
    data["restringido"] = separar_restringido(data)
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    cand = sum(len(v) for k, v in data["mago"].items() if k not in ("intuiciones", "tesis_lobo"))
    print(
        f"ok: {len(data['nodes'])} fragmentos de {len(data['tesis_nodos'])} nodes (con tesis), {len(data['fuentes'])} fuentes, "
        f"{len(tens)} contradicciones ({sum(t['abierta'] for t in tens)} abiertas), "
        f"{len(data['hipotesis'])} hipótesis, {len(data['reglas'])} reglas operativas, "
        f"mesa del Mago {cand} candidatos + {len(data['mago']['tesis_lobo'])} tesis del Lobo + "
        f"{len(data['mago']['intuiciones'])} intuiciones, {len(data['relaciones'])} relaciones, "
        f"{OUT.stat().st_size // 1024} KB → {OUT.relative_to(ROOT)}"
    )


if __name__ == "__main__":
    main()
