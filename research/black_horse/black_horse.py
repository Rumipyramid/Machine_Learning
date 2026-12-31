#!/usr/bin/env python3
"""Black Horse: busca señales recientes sobre los temas más consultados en Mu.

Corre cada 2 días como rutina programada (instrucciones en research/black_horse/PROMPT_RUTINA.md).
Una señal es un hecho publicado en los últimos 60 días, con fuente, fecha, solidez, tema y nodo de Mu.
Vive en research/black_horse/senales.json (IDs B-n) y se ve en SENALES.md.

Banco de señales (regla de Alejandro, 2026-12-12: "Las señales no deben desaparecer, deben ir a un banco de
señales"): ninguna señal se borra. Cada una tiene un estado, y solo las vigentes cuentan para las respuestas de Mu:
  vigente      publicada hace menos de 60 días y sin otro estado
  vencida      cumplió 60 días (se calcula con la fecha; no se guarda)
  reemplazada  otra señal más nueva la dejó vieja (`reemplazada_por`)
  retirada     la guardia la sacó porque Mu buscaba peor con ella
  descartada   una persona la descartó a mano, con motivo
Los tres últimos se guardan en `estado`, `estado_fecha`, `estado_motivo` (y `reemplazada_por`). `banco()` da todas
con su estado calculado; `para_mu()` da solo las vigentes. `restaurar` deshace reemplazada, retirada o descartada.

Mientras está vigente, Mu la lee como "señal reciente" en el corpus y nunca cuenta como respaldo en el Criterio.

Al códice solo lo riguroso (regla de Alejandro, 2026-12-25: "Tú debes revisar cada semana la bóveda de señales y
enviar solo los documentos rigurosos al códice"). Riguroso = oficial o con método, o rigor A, B o C fijado al verificar.
La prensa va al archivo social (research/fuentes/archivo_social.md, N-n) y lo social ya tiene su S-n allí:
  semanal        la revisión de cada semana: propone (o con --aplicar ejecuta) a dónde va cada señal aún sin destino.
                 Rigurosa → ficha F-n en el registro de fuentes (codice.md y fichas_meta.json); prensa → N-n en el
                 archivo social. Se puede excluir una señal, mandarla al archivo social o fijarle el rigor.
  integrar       al salir del panel (regla del mismo día: "Al salir del panel de señales intégralas al códice y a mu"):
                 una señal vencida con ficha F-n gana su línea en la sección "🐎 Señales integradas" de su nodo; la que
                 nadie ruteó todavía se rutea con la misma regla. No se integran las retiradas ni las descartadas.
Una reemplazada entra al registro marcada para no usarse como dato (su cifra quedó vieja) y sin línea en el nodo;
cuando la que la reemplazó se integre, su ficha pasa a "reemplazada por" la nueva. El rigor sale de la solidez
(oficial B, con método C) salvo que la señal traiga `rigor` fijado al verificarla. La integración nunca reescribe el
texto del nodo: si la señal contradice o actualiza una frase que sigue igual, la línea lo dice para que Alejandro
decida si se corrige. No escribe en los archivos de El Lobo.

Solo stdlib.

  temas [--db DIR] [--n 0]   ordena todos los temas del backlog de Mu por consultas (las de los últimos 60 días
                             pesan doble) y guarda temas.json. Sin --db usa la foto research/garaje/backlog_temas.md.
                             Ningún tema sale: el que ya estaba y no aparece se conserva con sus conteos de antes
  core [--json]              qué temas del backlog son del core de Mu (diseño, conducta, seguros), cuáles quedan
                             fuera y cuáles de fuera ya son candidatos al core (ver CORE abajo)
  core --decidir TEMA_ID --como core|lateral|descartado --motivo "…"
                             guarda la decisión de Alejandro sobre un candidato (solo con su sí)
  turno [--k 4] [--simular D] los temas que tocan hoy, de todo el backlog: rotación ponderada (ver ROTACIÓN abajo).
                             --simular D muestra cada cuántos días se buscaría cada tema en D días de corridas

ROTACIÓN (pedido de Alejandro, 2026-12-26: "que black horse busque señales a partir del backlog de temas que se le
pregunta a mu dándole prioridad a los más consultados"): cada tema tiene un intervalo ideal entre búsquedas que crece
cuanto menos se consulta: 2 × (puntaje del más consultado / su puntaje)^0,75 días, entre 2 y 30 (puntaje = consultas +
consultas de los últimos 60 días). Cada corrida toma los k temas más atrasados frente a su intervalo; un tema nunca
buscado va primero. Así los más consultados se buscan casi en cada corrida y los poco consultados igual entran cada
tanto. Solo entran a la rotación los temas con 3 consultas o más (2026-12-26); los demás siguen en temas.json y entran
solos al llegar a 3. La sesión que guarda cada entrega regenera temas.json desde la base de Pregúntale a Mu.

CORE (pedido de Alejandro, 2026-12-26: "si algún tema que está por fuera de esos parámetros es muy recurrente en las
consultas, en el backlog de temas, debemos evaluar sumarlo también al core de temáticas de Mu"): core.json dice qué es
diseño, conducta y seguros (por nodo y por palabras). Un tema de fuera es candidato al core si tiene 3 consultas o más
y, además, está entre los 5 temas con más puntaje del backlog o tiene 3 consultas o más en los últimos 60 días. Con 2
consultas queda en observación. `temas` avisa cuando aparece un candidato nuevo; Alejandro decide (core, lateral o
descartado) y la decisión queda en core.json. La rotación de Black Horse no cambia por esto.
  entrega --json <archivo|-> guarda una entrega entera de la rutina: {"buscados": [...], "senales": [...]}.
                             Valida todo antes, guarda lo que pasa, marca los temas buscados y dice qué rechazó
  senal --json <archivo|->   guarda una señal (objeto) y le da el siguiente B-n
  buscado TEMA_ID            marca el tema como buscado hoy, haya encontrado o no
  resumen [--desde FECHA]    señales guardadas desde una fecha (por defecto, hoy) y si vale avisar
  guardia                    corre la búsqueda del examen sin dejar rastro; si Mu encuentra peor que en la
                             última corrida registrada, pasa al banco como retiradas las señales de hoy
  banco [--tema T] [--json]  todas las señales con su estado (vigentes y las que ya no cuentan para Mu)
  descartar B-n --motivo …   la deja en el banco como descartada; ya no cuenta para Mu
  restaurar B-n              vuelve a contarla para Mu si aún no vence (deshace reemplazada, retirada o descartada)
  semanal [--dias 7] [--json] [--aplicar] [--decision ARCHIVO]
                             revisión semanal: a dónde va cada señal sin destino (códice si es rigurosa, archivo social
                             si es prensa). Sin --aplicar solo propone. ARCHIVO: {"excluir": [...], "a_social": [...],
                             "rigor": {"B-n": "A"}} con lo que decidió quien revisó
  integrar [--prueba]        al salir del panel: línea en el nodo para las señales con ficha F-n que vencieron, y
                             ruteo de las que nadie ruteó. `entrega` lo corre solo. --prueba: solo dice qué haría
  check                      valida senales.json (lo corre la CI)
  md                         regenera SENALES.md
"""
import argparse
import datetime as dt
import json
import math
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
BH = RAIZ / "research" / "black_horse"
SENALES = BH / "senales.json"
SENALES_MD = BH / "SENALES.md"
TEMAS = BH / "temas.json"
ESTADO = BH / "estado.json"
CORE = BH / "core.json"
NODES = RAIZ / "research" / "_nodes"
BACKLOG = RAIZ / "research" / "garaje" / "backlog_temas.md"
SOCIAL = RAIZ / "research" / "fuentes" / "archivo_social.md"
EXAMEN = RAIZ / "research" / "grafo" / "examen"
CODICE = RAIZ / "research" / "fuentes" / "codice.md"
META = RAIZ / "research" / "fuentes" / "fichas_meta.json"
ALMA = RAIZ / "research" / "alma.md"
SECCION = "## 🐎 Señales integradas"
INTEGRAN = ("vencida", "reemplazada")              # salidas del panel que se integran
RIGOR = {"oficial": ("B", "🔵 B", "fuente oficial"),
         "metodo": ("C", "🟡 C", "estudio o informe con método declarado, sin revisión por pares verificada")}
RIGUROSO = ("A", "B", "C")                          # lo único que entra al códice (regla del 2026-12-25)
RIGOR_ETIQ = {"A": "🟢 A", "B": "🔵 B", "C": "🟡 C", "D": "🟠 D", "E": "🔴 E"}

VENTANA = 60          # días: una señal más vieja no entra, y sale de Mu al cumplirlos
MAX_DIA = 5           # señales guardadas por día, como máximo
PRINCIPALES = 5       # temas que se muestran como principales (todos los del backlog entran a la rotación)
CADA = 2              # días entre corridas de la rutina
POR_CORRIDA = 4       # temas que busca cada corrida (eran 3 de 5)
MIN_CONSULTAS = 3     # un tema entra a la rotación con 3 consultas o más (regla de Alejandro, 2026-12-26)
INTERVALO_MAX = 30    # ningún tema espera más que esto, en teoría
EXPONENTE = 0.75     # cuánto más esperan los temas poco consultados (con 4 temas por corrida: los más consultados cada ~4 días, los menos cada ~30)
TEMAS_VIEJOS = 7      # días: si temas.json es más viejo, turno avisa
SOLIDEZ = {
    "oficial": "🏛️ oficial (regulador, gobierno, reporte o comunicado de la propia empresa)",
    "metodo": "📊 con método (estudio, encuesta o informe con datos y método declarados)",
    "prensa": "📰 prensa (medio periodístico o especializado que informa el hecho)",
    "social": "💬 social (redes, foros o comentarios; nunca es respaldo)",
}
CAMPOS = ("tema_id", "nodo", "que", "quien", "fecha_publicacion", "enlace", "solidez", "que_cambia")
# Desde el 2026-12-12 toda señal nueva trae además (las tres primeras quedan exentas):
#   cita: texto literal copiado de la página (fragmentos separados por " … "). Toda cifra de `que` debe estar en la
#         cita o en el enlace: así no entra una cifra que la fuente no dice (pasó con Adobe en la primera prueba).
#   efecto: contradice | actualiza | amplia. Con contradice o actualiza, `nodo_dice` es la frase literal del nodo que
#         la señal cambia, para que se vea qué decía Mu y que el vínculo con el nodo no sea inventado.
#   reemplaza (opcional): el B-n que esta señal deja viejo (p. ej. el comunicado anterior del ENFEN): sale de Mu.
#   preprint (opcional): true si el estudio no tiene revisión por pares.
EFECTOS = {
    "contradice": "contradice lo que Mu dice",
    "actualiza": "actualiza una cifra o fecha que Mu tiene",
    "amplia": "agrega algo que Mu no tenía",
}
ESTADOS = {"vigente": "cuenta para las respuestas de Mu",
           "vencida": "cumplió 60 días desde su publicación",
           "reemplazada": "una señal más nueva la dejó vieja",
           "retirada": "la guardia la sacó porque Mu buscaba peor con ella",
           "descartada": "se descartó a mano"}
GUARDADOS = ("reemplazada", "retirada", "descartada")   # estados que se guardan; los otros se calculan
CORRIDA_PERDIDA = 3   # días sin corrida guardada antes de avisar
NUMEROS = {w: str(i) for i, ws in enumerate([
    "cero zero", "uno una one", "dos two", "tres three", "cuatro four", "cinco five", "seis six", "siete seven",
    "ocho eight", "nueve nine", "diez ten", "once eleven", "doce twelve", "trece thirteen", "catorce fourteen",
    "quince fifteen", "dieciseis sixteen", "diecisiete seventeen", "dieciocho eighteen", "diecinueve nineteen",
    "veinte twenty"]) for w in ws.split()}
NUMEROS.update({w: str(n) for n, ws in ((30, "treinta thirty"), (40, "cuarenta forty"), (50, "cincuenta fifty"),
                                        (60, "sesenta sixty"), (70, "setenta seventy"), (80, "ochenta eighty"),
                                        (90, "noventa ninety"), (100, "cien hundred")) for w in ws.split()})
VACIAS = set("de la el los las un una y o en a por para con sin que se su sus del al es son lo como más mas "
             "sobre entre seguros seguro peru actual general mercado".split())


def hoy():
    return dt.date.today()


def leer_json(p, defecto):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else defecto


def guardar_json(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(x, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def senales():
    return leer_json(SENALES, [])


def nodos():
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted(NODES.glob("*.md"))}


def palabras(t):
    return {w for w in re.findall(r"[a-záéíóúñü]{4,}", t.lower().replace("_", " ")) if w not in VACIAS}


def nodo_probable(tema_id, textos, etiqueta=""):
    """El nodo que más usa las palabras raras del nombre del tema (raíz de 5 letras, peso tf-idf).
    Usa el id y el nombre legible del tema. Si ninguna palabra es rara, prueba con todas: nunca queda sin nodo."""
    raices = {w[:5] for w in palabras(tema_id) | palabras(etiqueta)}
    n = len(textos)
    tf = {r: {s: len(re.findall(r"\b" + r, t.lower())) for s, t in textos.items()} for r in raices}
    for tope in (n / 2, n):
        mejor = _mejor_nodo(textos, raices, tf, tope)
        if mejor:
            return mejor
    return ""


def _mejor_nodo(textos, raices, tf, tope):
    n = len(textos)
    mejor, pmejor = "", 0.0
    for stem in textos:
        p = 0.0
        for r in raices:
            df = sum(1 for v in tf[r].values() if v)
            if tf[r][stem] and df <= tope:
                p += math.log(1 + tf[r][stem]) * math.log(n / df) + (2 if r in stem else 0)
        if p > pmejor:
            mejor, pmejor = stem, p
    return mejor


# ---------- temas ----------
def desde_db(d):
    filas = {}
    for p in sorted((Path(d) / "consultas").glob("*.json")):
        j = json.loads(p.read_text(encoding="utf-8"))
        j = j.get("data", j) if isinstance(j, dict) else {}
        k = j.get("tema_id") or ""
        if not k:
            continue
        f = filas.setdefault(k, {"tema_id": k, "tema": j.get("tema") or k, "consultas": 0, "recientes": 0,
                                 "nodos": Counter(), "cobertura": {"si": 0, "parcial": 0, "no": 0}})
        f["consultas"] += 1
        if j.get("cubierto") in f["cobertura"]:
            f["cobertura"][j["cubierto"]] += 1
        if str(j.get("at", ""))[:10] >= (hoy() - dt.timedelta(days=VENTANA)).isoformat():
            f["recientes"] += 1
        if j.get("node"):
            f["nodos"][j["node"]] += 1
    return list(filas.values()), "base del artefacto Pregúntale a Mu"


def desde_backlog():
    t = BACKLOG.read_text(encoding="utf-8") if BACKLOG.exists() else ""
    filas = []
    for m in re.finditer(r"(?m)^\| ([a-z0-9_]+) \| (\d+) \|", t):
        filas.append({"tema_id": m.group(1), "tema": m.group(1).replace("_", " "), "consultas": int(m.group(2)),
                      "recientes": None, "nodos": Counter()})
    f = re.search(r"Última revisión: (\d{4}-\d\d-\d\d)", t)
    return filas, f"foto del backlog de temas ({f.group(1) if f else 'sin fecha'})"


# Nodo fijado por Alejandro para un tema, por encima de lo que digan las consultas o las palabras del tema.
# 2026-12-13 («Sí, cámbialo»): las novedades de RIMAC van al nodo público de seguros en Perú, no al nodo interno
# marcado como privado al que llegaban por palabras.
# Nodos partidos o retirados (2026-12-31): las consultas guardadas con un nombre viejo se traducen al leerlas.
try:
    EQUIVALENCIAS = json.loads((RAIZ / "research" / "grafo" / "equivalencias_nodos.json").read_text(encoding="utf-8"))["nodos"]
except Exception:
    EQUIVALENCIAS = {}

NODO_FIJO = {"novedades_recientes_rimac_2026": "seguros-comportamiento-mundo-peru"}


def cmd_temas(a):
    filas, origen = desde_db(a.db) if a.db else desde_backlog()
    if not filas:
        sys.exit("no hay temas: exporta la base del artefacto (colecciones consultas y temas) o regenera el backlog")
    textos = nodos()
    for f in filas:
        f["puntaje"] = f["consultas"] + (f["recientes"] or 0)
        nod = [n for n, _ in f["nodos"].most_common() if n in textos]
        f["nodo"] = nod[0] if nod else nodo_probable(f["tema_id"], textos, f.get("tema", ""))
        f["nodo_por"] = "consultas" if nod else "palabras del tema"
        ahora = [n for n in EQUIVALENCIAS.get(f["nodo"], {}).get("ahora", []) if n in textos]
        if ahora:  # el nodo de las consultas se partió: se elige entre sus herederos por las palabras del tema
            f["nodo"] = nodo_probable(f["tema_id"], {n: textos[n] for n in ahora}, f.get("tema", "")) or ahora[0]
            f["nodo_por"] = "consultas (nodo partido)"
        if NODO_FIJO.get(f["tema_id"]) in textos:
            f["nodo"], f["nodo_por"] = NODO_FIJO[f["tema_id"]], "fijado por Alejandro"
        del f["nodos"]
    # Solo conteos y nombres de tema: las preguntas no se copian al repo (puede ser público).
    anteriores = leer_json(TEMAS, {}).get("temas", [])
    vistos = {f["tema_id"] for f in filas}
    for f in anteriores:  # ningún tema sale de la lista: si ya no aparece, queda con sus conteos de antes
        if f["tema_id"] not in vistos:
            filas.append(dict(f, conservado=True))
    filas.sort(key=lambda f: (-f["puntaje"], -f["consultas"], f["tema_id"]))
    top = filas[:a.n] if a.n else filas
    poner_intervalos(top)
    previos_cand = {f["tema_id"] for f in anteriores if f.get("core_estado") == "candidato"}
    marcar_core(top, leer_json(CORE, {}))
    previas = {f["tema_id"]: f.get("etiqueta") for f in anteriores}
    for f in top:  # el nombre legible que puso una persona se conserva
        if previas.get(f["tema_id"]):
            f["etiqueta"] = previas[f["tema_id"]]
    guardar_json(TEMAS, {"fecha": hoy().isoformat(), "origen": origen, "temas": top})
    print(f"ok: {len(top)} temas en el backlog, {sum(1 for f in top if f['intervalo'])} en la rotación de Black Horse "
          f"({MIN_CONSULTAS} consultas o más) ({origen})")
    for i, f in enumerate(top, 1):
        rec = "sin fechas en la foto" if f["recientes"] is None else f"{f['recientes']} en {VENTANA} días"
        cada = f"cada {f['intervalo']} días" if f["intervalo"] else f"fuera de la rotación (menos de {MIN_CONSULTAS} consultas)"
        print(f"  {i}. {f['tema']} · {f['consultas']} consultas ({rec}) · {cada} · nodo {f['nodo']}"
              f" (por {f['nodo_por']})" + (" · conservado de la lista anterior" if f.get("conservado") else ""))
    nuevos = [f for f in top if f["core_estado"] == "candidato" and f["tema_id"] not in previos_cand]
    for f in [f for f in top if f["core_estado"] == "candidato"]:
        print(("CANDIDATO NUEVO AL CORE" if f in nuevos else "candidato al core") + f": {f['tema']} · " + f["core_evidencia"])
    if nuevos:
        print("avisar: sí (hay un candidato nuevo al core de Mu; decide Alejandro: core, lateral o descartado)")
    refrescar_impacto(a.db)


def refrescar_impacto(db):
    """Pone al día el panel de salud con las valoraciones y decisiones de Pregúntale a Mu (pedido de Alejandro,
    2026-12-27: "Sí, actualízalo"): si la exportación trae `usos` y `consultas`, corre impacto.py --db y deja
    research/grafo/impacto.json al día. Sin `usos`, no toca la foto anterior y lo dice."""
    if not db:
        return
    d = Path(db)
    if not ((d / "usos").is_dir() and (d / "consultas").is_dir()):
        print("impacto: la exportación no trae `usos`; el panel de salud sigue con su foto anterior "
              "(exporta también la colección usos para ponerlo al día)")
        return
    r = subprocess.run([sys.executable, str(RAIZ / "research" / "grafo" / "impacto.py"), "--db", str(d)],
                       capture_output=True, text=True)
    print((r.stdout or r.stderr).strip() or "impacto: sin salida")


def en_rotacion(f):
    """Black Horse busca un tema solo si tiene 3 consultas o más (pedido de Alejandro, 2026-12-26: "Pongamos un umbral
    de mínimo 3 consultas sobre el tema para que black horse busque"). Los demás siguen en el backlog y entran solos."""
    return (f.get("consultas") or 0) >= MIN_CONSULTAS


def poner_intervalos(temas):
    """Intervalo ideal entre búsquedas, solo para los temas en la rotación: CADA × (puntaje máximo / puntaje)^EXPONENTE,
    entre CADA y INTERVALO_MAX días. Los que no están en la rotación quedan sin intervalo."""
    rot = [f for f in temas if en_rotacion(f)]
    pmax = max([f.get("puntaje") or 0 for f in rot] + [1])
    for f in temas:
        if not en_rotacion(f):
            f["intervalo"] = None
            continue
        p = max(f.get("puntaje") or 0, 1)
        f["intervalo"] = max(CADA, min(INTERVALO_MAX, round(CADA * (pmax / p) ** EXPONENTE)))
    return temas


def elegir(temas, buscado, dia, k):
    """Los k temas de la rotación más atrasados frente a su intervalo. Nunca buscado va primero; empate, más consultado."""
    temas = [f for f in temas if f.get("intervalo")]
    def atraso(f):
        u = buscado.get(f["tema_id"])
        if not u:
            return float("inf")
        return (dia - dt.date.fromisoformat(u)).days / f["intervalo"]
    return sorted(temas, key=lambda f: (-atraso(f), -(f.get("puntaje") or 0), f["tema_id"]))[:k]


def simular(temas, buscado, dias, k, desde=None):
    """Cada cuántos días se buscaría cada tema si la rutina corre cada CADA días con k temas."""
    dia, b, veces = desde or hoy(), dict(buscado), Counter()
    calentar = 60   # los primeros días van a los nunca buscados: no se cuentan, para medir el ritmo estable
    for i in range(0, calentar + dias, CADA):
        d = dia + dt.timedelta(days=i)
        for f in elegir(temas, b, d, k):
            b[f["tema_id"]] = d.isoformat()
            if i >= calentar:
                veces[f["tema_id"]] += 1
    return {f["tema_id"]: (round(dias / veces[f["tema_id"]], 1) if veces[f["tema_id"]] else None)
            for f in temas if f.get("intervalo")}


# ---------- core de Mu ----------
def dominio_de(f, core):
    """(dominio, por qué) de un tema: decisión de Alejandro, nodo del dominio o palabra del nombre; si no, fuera."""
    dec = core.get("decisiones", {}).get(f["tema_id"], {})
    if dec.get("decision") == "core":
        return "core por decisión", "decisión de Alejandro"
    texto = (f["tema_id"].replace("_", " ") + " " + (f.get("tema") or "") + " " + (f.get("etiqueta") or "")).lower()
    pal = set(re.findall(r"[a-záéíóúñü]+", texto))
    for nombre, d in core.get("dominios", {}).items():
        nodo = f.get("nodo") or ""
        if f.get("nodo_por") != "palabras del tema" and (nodo in d.get("nodos", [])
                                                          or any(nodo.startswith(x) for x in d.get("prefijos", []))):
            return nombre, f"su nodo ({nodo})"
    for nombre, d in core.get("dominios", {}).items():
        hit = sorted(pal & set(d.get("palabras", [])))
        if hit:
            return nombre, f"su nombre ({hit[0]})"
    return "fuera", ""


def fuentes_en_nodo(nodo):
    p = NODES / f"{nodo}.md"
    return len(set(re.findall(r"F-\d+", p.read_text(encoding="utf-8")))) if nodo and p.exists() else 0


def marcar_core(temas, core):
    """Pone en cada tema: core (dominio), core_por, core_estado (core, candidato, observacion, fuera, lateral,
    descartado) y, si es candidato u observado, core_evidencia. No decide nada: solo propone."""
    u = core.get("umbral", {})
    minc, top, minr, obs = u.get("min_consultas", 3), u.get("top", 5), u.get("min_recientes", 3), u.get("observacion_consultas", 2)
    orden = sorted(temas, key=lambda f: -(f.get("puntaje") or 0))
    corte = (orden[top - 1].get("puntaje") or 0) if len(orden) >= top else 0
    for f in temas:
        dom, por = dominio_de(f, core)
        f["core"], f["core_por"] = dom, por
        dec = core.get("decisiones", {}).get(f["tema_id"], {}).get("decision")
        c, r = f.get("consultas") or 0, f.get("recientes") or 0
        if dom != "fuera":
            f["core_estado"] = "core"
        elif dec in ("lateral", "descartado"):
            f["core_estado"] = dec
        elif c >= minc and ((f.get("puntaje") or 0) >= corte or r >= minr):
            f["core_estado"] = "candidato"
        elif c >= obs:
            f["core_estado"] = "observacion"
        else:
            f["core_estado"] = "fuera"
        if f["core_estado"] in ("candidato", "observacion"):
            f["core_evidencia"] = evidencia_core(f)
        else:
            f.pop("core_evidencia", None)
    return temas


def evidencia_core(f):
    cob = f.get("cobertura") or {}
    propio = f.get("nodo_por") != "palabras del tema" and f.get("nodo")
    nf = fuentes_en_nodo(f.get("nodo")) if propio else 0
    partes = [f"{f.get('consultas', 0)} consultas ({f.get('recientes') or 0} en los últimos {VENTANA} días)"]
    if cob:
        partes.append(f"respuestas con fuentes: {cob.get('si', 0)} completas, {cob.get('parcial', 0)} parciales, "
                      f"{cob.get('no', 0)} sin fuentes")
    if propio:
        partes.append(f"Mu tiene el nodo {f['nodo']} con {nf} fuentes")
        falta = "ampliar ese nodo en lo que más se pregunta" if cob.get("no", 0) + cob.get("parcial", 0) else \
            "decidir si ese nodo pasa a ser parte del core"
    else:
        partes.append("Mu no tiene un nodo propio del tema")
        falta = "una investigación con /trinidad que cree su nodo"
    return "; ".join(partes) + f". Para cubrirlo: {falta}."


def cmd_core(a):
    core = leer_json(CORE, {})
    if a.decidir:
        if a.como not in ("core", "lateral", "descartado") or not (a.motivo or "").strip():
            sys.exit("usa --como core|lateral|descartado y --motivo con lo que dijo Alejandro")
        core.setdefault("decisiones", {})[a.decidir] = {"decision": a.como, "fecha": hoy().isoformat(),
                                                         "motivo": a.motivo.strip()}
        guardar_json(CORE, core)
        t = leer_json(TEMAS, {})
        if t.get("temas"):
            marcar_core(t["temas"], core)
            guardar_json(TEMAS, t)
        print(f"ok: {a.decidir} → {a.como}")
        return
    temas = marcar_core([dict(f) for f in leer_json(TEMAS, {}).get("temas", [])], core)
    if a.json:
        print(json.dumps([{k: f.get(k) for k in ("tema_id", "tema", "consultas", "recientes", "nodo", "core",
                                                   "core_por", "core_estado", "core_evidencia")} for f in temas],
                         ensure_ascii=False, indent=1))
        return
    for est, titulo in (("candidato", "Candidatos al core"), ("observacion", "En observación (de fuera, 2 consultas o más)"),
                        ("fuera", "Fuera del core, poco consultados"), ("lateral", "Temas laterales (decisión)"),
                        ("descartado", "Descartados (decisión)"), ("core", "Del core")):
        fs = [f for f in temas if f["core_estado"] == est]
        if fs:
            print(f"{titulo} ({len(fs)}):")
        for f in fs:
            extra = f" · {f['core_evidencia']}" if f.get("core_evidencia") else (f" · {f['core']} por {f['core_por']}" if est == "core" else "")
            print(f"  - {f.get('etiqueta') or f['tema']} ({f['tema_id']}) · {f.get('consultas', 0)} consultas{extra}")


def cmd_turno(a):
    t = leer_json(TEMAS, {})
    if not t.get("temas"):
        sys.exit("primero corre: black_horse.py temas")
    todo_est = leer_json(ESTADO, {})
    est = todo_est.get("buscado", {})
    ult = todo_est.get("ultima_corrida")
    if ult and (hoy() - dt.date.fromisoformat(ult)).days > CORRIDA_PERDIDA:
        print(f"AVISO: la última corrida guardada es del {ult}. Alguna entrega no llegó al repositorio; "
              "dilo en el informe para que se revise.\n")
    foto = re.search(r"\((\d{4}-\d\d-\d\d)\)", t.get("origen", ""))
    if foto and (hoy() - dt.date.fromisoformat(foto.group(1))).days > 14:
        print(f"AVISO: los temas salen de una foto del {foto.group(1)}; puede que ya no sean los más consultados.\n")
    if t.get("fecha") and (hoy() - dt.date.fromisoformat(t["fecha"])).days > TEMAS_VIEJOS:
        print(f"AVISO: la lista de temas es del {t['fecha']}; nadie la regeneró desde la base de Pregúntale a Mu "
              "en más de una semana.\n")
    todos = poner_intervalos([dict(f) for f in t["temas"]])
    temas = [f for f in todos if f["intervalo"]]
    if a.simular:
        frec = simular(temas, est, a.simular, a.k)
        print(f"En {a.simular} días, con {a.k} temas cada {CADA} días, cada tema se buscaría cada:")
        for f in temas:
            v = frec[f["tema_id"]]
            print(f"  {f['tema_id']} · puntaje {f.get('puntaje')} · ideal {f['intervalo']} · real "
                  + (f"{v} días" if v else "nunca"))
        return
    orden = elegir(temas, est, hoy(), a.k)
    vigentes = [s for s in senales() if s["fecha_publicacion"] >= (hoy() - dt.timedelta(days=VENTANA)).isoformat()]
    print(f"Temas de hoy (de {len(temas)} en la rotación, con {MIN_CONSULTAS} consultas o más; {len(todos) - len(temas)} "
          f"temas del backlog esperan llegar a {MIN_CONSULTAS}; según {t['origen']} del {t.get('fecha', '?')}):")
    for f in orden:
        ya = [s for s in vigentes if s["tema_id"] == f["tema_id"]]
        print(f"\n- {f['tema']} ({f['tema_id']}) · nodo {f['nodo']} · {f.get('consultas', 0)} consultas · toca cada "
              f"{f['intervalo']} días · última búsqueda {est.get(f['tema_id'], 'nunca')}")
        if f.get("nodo_por") == "palabras del tema":
            print("    ese nodo salió solo por las palabras del tema (Mu respondió sin nodo): confírmalo leyéndolo, o pon "
                  "en la señal el nodo que de verdad trate el tema")
        for s in ya:
            print(f"    ya guardada: {s['id']} {s['fecha_publicacion']} · {s['que'][:110]} · {s['enlace']}")
    print(f"\nBusca lo publicado desde {(hoy() - dt.timedelta(days=VENTANA)).isoformat()}. Un día sin señales es válido.")


# ---------- señales ----------
def cifra(n):
    """Una cifra sin separadores ni ceros de relleno: 26.640 y 26.64 dan 2664; 0,36 y 0.36 dan 36."""
    d = re.sub(r"\D", "", n).strip("0")
    return d or "0"


def cifras(t):
    t = t.lower()
    out = {cifra(m) for m in re.findall(r"\d+(?:[.,]\d+)*", t)}
    out |= {NUMEROS[w] for w in re.findall(r"[a-záéíóúñü]+", t.replace("é", "e")) if w in NUMEROS}
    out |= {NUMEROS[w] for w in re.findall(r"(?<![a-z])([a-z]+)-(?:week|month|year|day)", t) if w in NUMEROS}
    return out


def plano(t):
    t = re.sub(r"[*`_>#]", "", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def validar_nueva(s, todas, nuevo=True):
    """Reglas que solo se exigen a las señales nuevas (desde el 2026-12-12)."""
    err = []
    cita = str(s.get("cita", "")).strip()
    if len(cita) < 30:
        err.append("falta la cita: copia el texto literal de la página que dice el hecho (mínimo 30 caracteres)")
    elif len(cita) > 900:
        err.append("la cita es demasiado larga (máximo 900 caracteres): copia solo las frases del hecho")
    else:
        faltan = sorted(c for c in {cifra(m) for m in re.findall(r"\d+(?:[.,]\d+)*", s["que"])}
                        if c not in cifras(cita) | cifras(s["enlace"]))
        if faltan:
            err.append("estas cifras de `que` no están en la cita ni en el enlace: " + ", ".join(faltan)
                       + " (cópialas tal cual las da la fuente o quítalas)")
    ef = s.get("efecto", "")
    if ef not in EFECTOS:
        err.append("efecto debe ser contradice, actualiza o amplia")
    elif ef in ("contradice", "actualiza"):
        nd = plano(str(s.get("nodo_dice", "")))
        texto = plano((NODES / f"{s['nodo']}.md").read_text(encoding="utf-8")) if (NODES / f"{s['nodo']}.md").exists() else ""
        if len(nd) < 30:
            err.append("con efecto contradice o actualiza, nodo_dice debe copiar la frase del nodo que cambia (30+ caracteres)")
        elif nuevo and nd not in texto:  # una señal ya guardada guarda lo que Mu decía: el nodo puede haber cambiado por ella
            err.append("nodo_dice no está tal cual en el nodo: copia la frase literal (sin cambiar palabras)")
    r = s.get("reemplaza", "")
    if r:
        vieja = next((x for x in todas if x.get("id") == r), None)
        if not vieja:
            err.append(f"reemplaza {r}, que no existe")
        elif vieja["tema_id"] != s["tema_id"]:
            err.append(f"reemplaza {r}, que es de otro tema")
    return err


def parecidas(s, todas):
    """Avisos (no rechazos): misma fuente y mismo tema dentro de la ventana, o el mismo hecho con otro enlace."""
    dom = re.sub(r"^https://(www\.)?", "", s["enlace"]).split("/")[0]
    lim = (hoy() - dt.timedelta(days=VENTANA)).isoformat()
    avisos = []
    anios = {str(y) for y in range(1990, 2100)}
    mias = cifras(s["que"]) - {"0", "1", "2", "3"} - anios
    for x in todas:
        if (x.get("id") in (s.get("id"), s.get("reemplaza")) or x["fecha_publicacion"] < lim
                or x["tema_id"] != s["tema_id"]):
            continue
        if re.sub(r"^https://(www\.)?", "", x["enlace"]).split("/")[0] == dom:
            avisos.append(f"{x['id']} es de la misma fuente ({dom}) y tema: si la deja vieja, usa reemplaza")
        elif len(mias & cifras(x["que"])) >= 2:
            avisos.append(f"{x['id']} comparte cifras ({', '.join(sorted(mias & cifras(x['que'])))}): ¿es el mismo hecho?")
    return avisos


def ids_sociales():
    t = SOCIAL.read_text(encoding="utf-8") if SOCIAL.exists() else ""
    return set(re.findall(r"(?m)^\| (S-\d+) ", t))


def validar(s, todas, nuevo=True):
    err = [f"falta {c}" for c in CAMPOS if not str(s.get(c, "")).strip()]
    if err:
        return err
    try:
        f = dt.date.fromisoformat(s["fecha_publicacion"])
    except ValueError:
        return ["fecha_publicacion no es AAAA-MM-DD"]
    base = dt.date.fromisoformat(s.get("encontrada", hoy().isoformat()))
    if f > base:
        err.append("la fecha de publicación es posterior a la de hallazgo")
    if nuevo and (base - f).days > VENTANA:
        err.append(f"tiene más de {VENTANA} días: no es una señal reciente")
    if s["solidez"] not in SOLIDEZ:
        err.append("solidez debe ser oficial, metodo, prensa o social")
    if not re.match(r"^https://[^\s/]+\.[^\s/]+", s["enlace"]):
        err.append("enlace debe empezar con https:// y un dominio")
    if not (NODES / f"{s['nodo']}.md").exists():
        err.append(f"el nodo {s['nodo']} no existe en research/_nodes")
    if len(s["que"]) > 320 or len(s["que_cambia"]) > 260:
        err.append("que (≤320) o que_cambia (≤260) es demasiado largo")
    if s["solidez"] == "social" and s.get("registro") not in ids_sociales():
        err.append("una señal social necesita su S-n en el archivo social (archivo_social.py agregar)")
    if s.get("registro") and not re.match(r"^(S|F|N)-\d+$", s["registro"]):
        err.append("registro debe ser F-n (códice), N-n o S-n (archivo social)")
    otras = [x for x in todas if x.get("id") != s.get("id")]
    if any(x["enlace"] == s["enlace"] for x in otras):
        err.append("ese enlace ya está guardado como señal")
    if nuevo or s.get("cita"):  # las señales con cita (formato del 2026-12-12) se revisan siempre
        err += validar_nueva(s, todas, nuevo)
    return err


def guardar(s, todas, verificada=False):
    """Valida y agrega una señal a `todas` (no escribe el archivo). Devuelve (señal guardada o None, errores, avisos)."""
    s = {k: (v.strip() if isinstance(v, str) else v) for k, v in s.items()}
    s["encontrada"] = hoy().isoformat()
    if TEMAS.exists() and s.get("tema_id") not in {f["tema_id"] for f in leer_json(TEMAS, {}).get("temas", [])}:
        return None, ["ese tema no está en el backlog de temas.json"], []
    if sum(1 for x in todas if x["encontrada"] == s["encontrada"]) >= MAX_DIA:
        return None, [f"ya hay {MAX_DIA} señales hoy: guarda solo las que más cambian algo"], []
    err = validar(s, todas)
    if err:
        return None, err, []
    avisos = parecidas(s, todas)
    n = max([int(x["id"][2:]) for x in todas] + [0]) + 1
    s = {"id": f"B-{n}", **{k: s[k] for k in CAMPOS}, "efecto": s["efecto"], "nodo_dice": s.get("nodo_dice", ""),
         "cita": s["cita"], "preprint": bool(s.get("preprint")), "reemplaza": s.get("reemplaza", ""),
         "registro": s.get("registro", ""), "titulo": s.get("titulo", ""),
         "rigor": s.get("rigor", "") if s.get("rigor", "") in RIGOR_ETIQ else "",
         "al_codice": bool(s.get("al_codice")) and s["solidez"] in ("oficial", "metodo"),
         "encontrada": s["encontrada"], "verificada": hoy().isoformat() if verificada else ""}
    if s["reemplaza"]:
        for x in todas:
            if x["id"] == s["reemplaza"]:
                poner_estado(x, "reemplazada", f"la dejó vieja {s['id']}", reemplazada_por=s["id"])
    todas.append(s)
    return s, [], avisos


def cmd_senal(a):
    raw = sys.stdin.read() if a.json == "-" else Path(a.json).read_text(encoding="utf-8")
    todas = senales()
    entrada = json.loads(raw)
    s, err, avisos = guardar(entrada, todas, verificada=a.verificada)
    if err:
        sys.exit("no se guardó: " + "; ".join(err))
    guardar_json(SENALES, todas)
    escribir_md()
    print(f"ok: {s['id']} · {s['tema_id']} · {SOLIDEZ[s['solidez']].split(' (')[0]}")
    for x in avisos:
        print("  aviso:", x)
    for x in actualizar_patrones([(s, entrada)])[0]:
        print(x)


def cmd_entrega(a):
    """Una entrega entera de la rutina, de una vez: valida todo, guarda lo que pasa y marca los temas buscados."""
    raw = sys.stdin.read() if a.json == "-" else Path(a.json).read_text(encoding="utf-8")
    e = json.loads(raw)
    if isinstance(e, list):
        e = {"senales": e}
    todas = senales()
    ok, malas, crudas = [], [], {}
    for i, s in enumerate(e.get("senales", []), 1):
        g, err, avisos = guardar(s, todas, verificada=a.verificada)
        if err:
            malas.append((i, s.get("enlace", "?"), err))
        else:
            ok.append((g, avisos))
            crudas[g["id"]] = s
    if ok:
        guardar_json(SENALES, todas)
    est = leer_json(ESTADO, {})
    for t in e.get("buscados", []):
        est.setdefault("buscado", {})[t] = hoy().isoformat()
    if e.get("buscados") or ok:
        est["ultima_corrida"] = hoy().isoformat()
        guardar_json(ESTADO, est)
    escribir_md()
    print(f"entrega: {len(ok)} guardadas, {len(malas)} rechazadas, {len(e.get('buscados', []))} temas marcados")
    for g, avisos in ok:
        print(f"  ok {g['id']} · {g['tema_id']} · {g['efecto']}" + (f" · deja vieja a {g['reemplaza']}" if g["reemplaza"] else ""))
        for x in avisos:
            print("     aviso:", x)
    for i, enl, err in malas:
        print(f"  rechazada #{i} ({enl}): " + "; ".join(err))
    lineas, aviso_p = actualizar_patrones([(g, crudas[g["id"]]) for g, _ in ok]) if ok else ([], False)
    for x in lineas:
        print(x)
    for x in integrar():
        print(x)
    print("avisar: " + ("sí" if any(fuerte(g) for g, _ in ok) or aviso_p else "no"))
    if malas:
        sys.exit(1)


def actualizar_patrones(nuevas=()):
    """Tras guardar o cambiar señales: les asigna eje y origen (patrones.py) y recalcula los patrones.
    `nuevas` son pares (señal guardada, lo que llegó en la entrega): si la entrega trae `ejes` u `origen`, se usan;
    si no, el eje se asigna por palabras clave y queda marcado «por reglas». Devuelve (líneas, avisar)."""
    try:
        import patrones as P
        d = P.leer_ejes()
        sin = []
        for g, raw in nuevas:
            if raw.get("origen"):
                d.setdefault("origenes", {})[g["id"]] = str(raw["origen"]).strip()
            pedidos = [e for e in raw.get("ejes", []) if any(x["id"] == e for x in d["ejes"])]
            for e in pedidos:
                next(x for x in d["ejes"] if x["id"] == e).setdefault("senales", {})[g["id"]] = {"sentido": "refuerza", "por": "sesión"}
            if not pedidos:
                sin.append(g["id"])
        P.auto(sin, d)
        P.guardar_ejes(d)
        return P.recalcular_y_contar()
    except Exception as e:  # los patrones nunca impiden guardar señales
        return [f"patrones: no se pudieron recalcular ({e})"], False


def fuerte(s):
    """Señal que merece aviso a Alejandro (decisión suya, 2026-12-12): fuente oficial o con método que contradice o
    actualiza lo que Mu dice. Lo que solo amplía, o viene de prensa o redes, se guarda sin avisar."""
    return s.get("solidez") in ("oficial", "metodo") and s.get("efecto") in ("contradice", "actualiza")


def cmd_buscado(a):
    est = leer_json(ESTADO, {})
    est.setdefault("buscado", {})[a.tema_id] = hoy().isoformat()
    est["ultima_corrida"] = hoy().isoformat()
    guardar_json(ESTADO, est)
    print(f"ok: {a.tema_id} buscado el {hoy().isoformat()}")


def cmd_resumen(a):
    desde = a.desde or hoy().isoformat()
    nuevas = [s for s in senales() if s["encontrada"] >= desde]
    fuertes = [s for s in nuevas if fuerte(s)]
    print(f"{len(nuevas)} señales desde {desde} ({len(fuertes)} oficiales o con método que contradicen o actualizan a Mu)")
    for s in nuevas:
        print(f"- {s['id']} [{s['solidez']}] {s['tema_id']} · {s['fecha_publicacion']} · {s['quien']}: {s['que']}"
              f" → {s['que_cambia']}" + ("" if estado(s) == "vigente" else f" ({estado(s)}, en el banco)"))
    print("avisar: " + ("sí" if fuertes else "no (nada oficial o con método que contradiga o actualice a Mu)"))


def poner_estado(s, est, motivo, reemplazada_por=None):
    """Pasa una señal al banco: nunca se borra, solo deja de contar para Mu."""
    s.update({"estado": est, "estado_fecha": hoy().isoformat(), "estado_motivo": motivo})
    if reemplazada_por:
        s["reemplazada_por"] = reemplazada_por


def estado(s, hasta=None):
    if s.get("estado") in GUARDADOS:
        return s["estado"]
    lim = ((hasta or hoy()) - dt.timedelta(days=VENTANA)).isoformat()
    return "vencida" if s["fecha_publicacion"] < lim else "vigente"


def vence(s):
    return (dt.date.fromisoformat(s["fecha_publicacion"]) + dt.timedelta(days=VENTANA)).isoformat()


def banco(hasta=None):
    """Todas las señales, cada una con `estado` calculado, `cuenta_para_mu` y `desde` (fecha del estado).
    Formato para el panel: los campos de senales.json más estos tres; ordenadas de la más nueva a la más vieja."""
    out = []
    for s in senales():
        e = estado(s, hasta)
        desde = s.get("estado_fecha") if e in GUARDADOS else (vence(s) if e == "vencida" else s["encontrada"])
        out.append({**s, "estado": e, "cuenta_para_mu": e == "vigente", "desde": desde,
                    "estado_motivo": s.get("estado_motivo", "") if e in GUARDADOS else ""})
    return sorted(out, key=lambda s: (s["fecha_publicacion"], s["id"]), reverse=True)


def para_mu(hasta=None):
    """Señales que cuentan para las respuestas de Mu: las vigentes del banco."""
    return [s for s in banco(hasta) if s["cuenta_para_mu"]]


def cmd_banco(a):
    b = [s for s in banco() if not a.tema or s["tema_id"] == a.tema]
    if a.json:
        print(json.dumps(b, ensure_ascii=False, indent=1))
        return
    c = Counter(s["estado"] for s in b)
    print(f"{len(b)} señales en el banco: " + ", ".join(f"{c[k]} {k}" for k in ESTADOS if c[k]))
    for s in b:
        mot = f" · {s['estado_motivo']}" if s["estado_motivo"] else ""
        print(f"- {s['id']} [{s['estado']} desde {s['desde']}{mot}] {s['tema_id']} · {s['fecha_publicacion']} · {s['que'][:100]}")


def una(todas, sid):
    x = next((s for s in todas if s["id"] == sid), None)
    if not x:
        sys.exit(f"no hay ninguna señal {sid}")
    return x


def cmd_descartar(a):
    todas = senales()
    x = una(todas, a.id)
    if len(a.motivo.strip()) < 10:
        sys.exit("di por qué se descarta (10 caracteres o más)")
    poner_estado(x, "descartada", a.motivo.strip())
    guardar_json(SENALES, todas)
    escribir_md()
    print(f"ok: {a.id} queda en el banco como descartada; ya no cuenta para Mu")
    for x in actualizar_patrones()[0]:
        print(x)


def cmd_restaurar(a):
    todas = senales()
    x = una(todas, a.id)
    for k in ("estado", "estado_fecha", "estado_motivo", "reemplazada_por"):
        x.pop(k, None)
    guardar_json(SENALES, todas)
    escribir_md()
    print(f"ok: {a.id} vuelve a estar {estado(x)}")
    for x in actualizar_patrones()[0]:
        print(x)


def cmd_guardia(a):
    hist = EXAMEN / "historial.jsonl"
    previas = [json.loads(l) for l in hist.read_text(encoding="utf-8").splitlines() if l.strip()] if hist.exists() else []
    base = next((h for h in reversed(previas) if h.get("tipo") == "recuperacion"
                 and h.get("resumen", {}).get("conjunto") == "fijo" and h.get("resumen", {}).get("motor") == "node"), None)
    copias = {p: p.read_text(encoding="utf-8") for p in (hist, EXAMEN / "RESULTADOS.md") if p.exists()}
    try:
        subprocess.run([sys.executable, str(RAIZ / "research/grafo/preguntar/build_corpus.py")], check=True,
                       capture_output=True)
        r = subprocess.run([sys.executable, str(EXAMEN / "examen.py"), "recuperar", "--motor", "node",
                            "--etiqueta", "guardia-black-horse"], capture_output=True, text=True)
    except (OSError, subprocess.CalledProcessError) as e:
        sacar_de_mu(f"no se pudo correr el examen ({e})")
        return
    finally:
        for p, t in copias.items():  # la guardia no deja rastro en el historial del examen
            p.write_text(t, encoding="utf-8")
    linea = next((l for l in r.stdout.splitlines() if l.startswith("{")), None)
    if r.returncode or not linea:
        sacar_de_mu("el examen no corrió (¿falta node?)")
        return
    ahora = json.loads(linea)
    if not base:
        print("sin corrida previa con el motor node para comparar:", linea)
        return
    antes = base["resumen"]
    claves = ("nodo_correcto_pct", "fuente_clave_pct", "fuente_clave_top10_pct", "mrr_nodo", "mrr_fuente")
    peor = [f"{k} {antes.get(k)} → {ahora.get(k)}" for k in claves
            if antes.get(k) is not None and ahora.get(k) is not None and ahora[k] < antes[k]]
    print("examen de búsqueda: " + " · ".join(f"{k} {ahora.get(k)}" for k in claves))
    if peor:
        sacar_de_mu("Mu encuentra peor que en la última corrida (" + "; ".join(peor) + ")")
        return
    print("ok: Mu encuentra igual o mejor con las señales de hoy")


def sacar_de_mu(razon):
    todas = senales()
    n = 0
    for s in todas:
        if s["encontrada"] == hoy().isoformat() and estado(s) == "vigente":
            poner_estado(s, "retirada", razon)
            n += 1
    guardar_json(SENALES, todas)
    escribir_md()
    for x in actualizar_patrones()[0]:  # un patrón no sigue contando una señal retirada
        print(x)
    subprocess.run([sys.executable, str(RAIZ / "research/grafo/preguntar/build_corpus.py")], capture_output=True)
    print(f"FALLA: {razon}. Pasé al banco como retiradas las {n} señales de hoy: siguen guardadas, ya no cuentan para Mu.")
    sys.exit(1)


# ---------- a dónde va cada señal: códice (lo riguroso) o archivo social (prensa y redes) ----------
def riguroso(s):
    """Regla del 2026-12-25: al códice solo entra lo oficial, con método o revisado por pares (rigor A, B o C)."""
    if s.get("rigor") in RIGOR_ETIQ:
        return s["rigor"] in RIGUROSO
    return s["solidez"] in ("oficial", "metodo")


def destino(s):
    """codice | archivo (prensa que va como N-n) | social (ya tiene su S-n) | hecho (ya tiene ficha o entrada)."""
    reg = str(s.get("registro", ""))
    if reg[:2] in ("F-", "N-") or (reg.startswith("S-") and s["solidez"] != "social"):
        return "hecho"
    if s["solidez"] == "social":
        return "social"
    return "codice" if riguroso(s) else "archivo"


def por_integrar(hasta=None):
    """Señales que salieron del panel (vencidas o reemplazadas) y aún no se integraron."""
    return [s for s in banco(hasta) if s["estado"] in INTEGRAN and not s.get("integrada")]


def _fichas_codice():
    return CODICE.read_text(encoding="utf-8") if CODICE.exists() else ""


def _max_ficha(txt):
    return max([int(m) for m in re.findall(r"(?m)^\| F-(\d+) \|", txt)] + [0])


def _rigor_ficha(fid):
    m = re.search(rf"(?m)^\| {re.escape(fid)} \|(?:[^|]*\|){{3}} ([🟢🔵🟡🟠🔴] [A-E])", _fichas_codice())
    return m.group(1) if m else "rigor en su ficha"


def _rigor(s):
    if s.get("rigor") in RIGOR_ETIQ:
        return s["rigor"], RIGOR_ETIQ[s["rigor"]], "fijado al verificar la señal"
    return RIGOR[s["solidez"]]


def _fila(fid, s, estado_salida, desde):
    """Fila del códice. estado_salida: vencida | reemplazada (salió del panel) o vigente (revisión semanal)."""
    letra, etiq, razon = _rigor(s)
    pre = "; preprint, sin revisión por pares" if s.get("preprint") else ""
    ver = (f"se confirmó la cita en la página el {s['verificada']}" if s.get("verificada")
           else "la cita no se confirmó en la página")
    titulo = s.get("titulo") or f"(título no registrado) {s['que'][:90]}"
    if estado_salida == "vigente":
        uso = (f"señal {s['id']} de Black Horse sobre el nodo `{s['nodo']}`, enviada al registro en la revisión semanal "
               f"del {hoy().isoformat()} (publicada {s['fecha_publicacion']}; gana su línea en el nodo al salir del panel)")
    elif estado_salida == "reemplazada":
        uso = (f"señal {s['id']} de Black Horse, sin línea en el nodo `{s['nodo']}` porque su dato quedó viejo "
               f"(publicada {s['fecha_publicacion']}, quedó reemplazada por {s.get('reemplazada_por') or 'otra señal'} "
               f"el {desde}; integrada {hoy().isoformat()})")
    else:
        uso = (f"`research/_nodes/{s['nodo']}.md` § 🐎 Señales integradas · señal {s['id']} de Black Horse "
               f"(publicada {s['fecha_publicacion']}, venció en el panel el {desde}; integrada {hoy().isoformat()})")
    tema = (nombre_tema(s["tema_id"]) if any(f["tema_id"] == s["tema_id"] for f in leer_json(TEMAS, {}).get("temas", []))
            else s["nodo"].replace("-", " "))
    resumen = (f"[🐎 Señal · {tema}] {s['que']} La fuente dice: «{s['cita'][:400]}»"
               if s.get("cita") else f"[🐎 Señal · {tema}] {s['que']}")
    regla = "fijado al verificar la señal" if s.get("rigor") in RIGOR_ETIQ else "regla de Black Horse por solidez"
    rig = f"{etiq} — {razon} ({regla}{pre}); {ver}, no se leyó el documento completo"
    if razon == "fijado al verificar la señal":
        rig = f"{etiq} — rigor fijado al verificar la señal{pre}; {ver}, no se leyó el documento completo"
    c = [fid, s["quien"], s["fecha_publicacion"][:4], titulo, rig, resumen, uso, s["enlace"], hoy().isoformat()]
    return "| " + " | ".join(celda(x) for x in c) + " |", f"{etiq}"


def _linea_nodo(fid, etiq, s, txt_nodo):
    sol = SOLIDEZ[s["solidez"]].split(" (")[0].split(" ", 1)[1]
    pre = ", preprint" if s.get("preprint") else ""
    linea = (f"- **{s['fecha_publicacion']} · {fid} ({etiq}) · señal {s['id']}, {sol}{pre}:** {s['que']} "
             f"Qué cambia para Mu: {s['que_cambia']}")
    nd = s.get("nodo_dice", "")
    if s.get("efecto") in ("contradice", "actualiza") and nd and plano(nd) in plano(txt_nodo):
        verbo = "contradice" if s["efecto"] == "contradice" else "actualiza"
        linea += f" Esta señal {verbo} una frase del nodo que sigue sin corregir: «{nd}»."
    return linea


def _agregar_al_nodo(nodo, fid, linea):
    p = NODES / f"{nodo}.md"
    txt = p.read_text(encoding="utf-8")
    if re.search(rf"\[{re.escape(fid)}\]|\b{re.escape(fid)}\b", txt):
        return False                                   # el nodo ya la cita: no se repite
    if SECCION not in txt:
        bloque = (f"{SECCION}\n\n> Señales recientes que Black Horse encontró y que ya salieron del panel de señales: "
                  f"quedan aquí como conocimiento, con su ficha en el registro de fuentes. Cada línea dice el rigor; no "
                  f"reemplaza el análisis del nodo. Banco completo: `research/black_horse/SENALES.md`.\n\n")
        i = txt.find("\n## Conexiones")
        txt = (txt.rstrip() + "\n\n" + bloque + linea + "\n") if i < 0 else (txt[:i + 1] + bloque + linea + "\n\n" + txt[i + 1:])
    else:
        a = txt.index(SECCION)
        b = txt.find("\n## ", a + len(SECCION))
        b = len(txt) if b < 0 else b
        txt = txt[:a] + txt[a:b].rstrip("\n") + "\n" + linea + "\n" + ("\n" if b < len(txt) else "") + txt[b:].lstrip("\n")
    txt = re.sub(r"(Última actualización:\s*)\d{4}-\d\d-\d\d", rf"\g<1>{hoy().isoformat()}", txt, count=1)
    p.write_text(txt, encoding="utf-8")
    if ALMA.exists():
        al = ALMA.read_text(encoding="utf-8")
        al2 = re.sub(rf"(^\| `_nodes/{re.escape(nodo)}\.md` \|[^|]*\| )\d{{4}}-\d\d-\d\d", rf"\g<1>{hoy().isoformat()}",
                     al, count=1, flags=re.M)
        if al2 != al:
            ALMA.write_text(al2, encoding="utf-8")
    return True


def _meta(fid, s, estado_salida, por_ficha):
    """Metadatos de calidad de la ficha nueva (fichas_meta.json), con las reglas de fichas_meta.py y lo que se sabe."""
    sys.path.insert(0, str(RAIZ / "research" / "grafo"))
    import fichas_meta as FM
    r = FM.ledger()[fid]
    e = FM.por_regla(fid, r, {})
    if re.search(r"\.gob\.pe/|\.pe/", s["enlace"]):
        e["contexto"] = "peru"
    cuando = "enviada al registro en la revisión semanal" if estado_salida == "vigente" else "integrada"
    e.update({"lectura": "fragmento", "preprint": bool(s.get("preprint")),
              "nota": f"Señal {s['id']} de Black Horse {cuando} el {hoy().isoformat()}: se leyó la página para confirmar "
                      f"la cita, no el documento completo."})
    rev = ["lectura", "preprint", "nota"]
    if estado_salida == "reemplazada":
        nueva = por_ficha.get(s.get("reemplazada_por"))
        e.update({"estado": "reemplazada" if nueva else "no_usar_como_dato", "reemplazada_por": nueva})
        e["nota"] += (f" La dejó vieja la señal {s.get('reemplazada_por')}"
                      + (f" ({nueva})." if nueva else "; cuando esa se integre, esta ficha pasa a reemplazada por ella."))
        rev += ["estado", "reemplazada_por"]
    e["revisado"] = sorted(rev)
    return e


def _a_archivo(s, prueba=False):
    """La señal de prensa como entrada N-n del archivo social. Devuelve el N-n (o el que ya tenía su enlace)."""
    sys.path.insert(0, str(RAIZ / "research" / "grafo"))
    import archivo_social as AS
    previo = next((f["id"] for f in AS.filas("prensa") if f["enlace"] == s["enlace"]), None)
    if previo or prueba:
        return previo or "N-?"
    medio = re.sub(r"^https?://(www\.)?", "", s["enlace"]).split("/")[0]
    tema = (nombre_tema(s["tema_id"]) if any(f["tema_id"] == s["tema_id"] for f in leer_json(TEMAS, {}).get("temas", []))
            else s["nodo"].replace("-", " "))
    res = AS.agregar({"tipo": "prensa", "tema": tema, "medio": medio, "quien": s["quien"], "titular": s.get("titulo", ""),
                      "publicado": s["fecha_publicacion"], "capturado": s.get("encontrada") or hoy().isoformat(),
                      "que": s["que"], "cita": s.get("cita", ""), "enlace": s["enlace"],
                      "origen": f"Black Horse {s['id']}", "nodo": s["nodo"]}, salir=False)
    return res[0][0] or next(f["id"] for f in AS.filas("prensa") if f["enlace"] == s["enlace"])


def _escribir_fichas(filas, metas, por_ficha, todas, lineas):
    """Agrega filas al códice y sus metadatos a fichas_meta.json; apunta las fichas «no usar» a la que las reemplazó."""
    if filas:
        CODICE.write_text(_fichas_codice().rstrip("\n") + "\n" + "\n".join(filas) + "\n", encoding="utf-8")
    if not (metas or por_ficha):
        return
    M = json.loads(META.read_text(encoding="utf-8"))
    F = M["fichas"]
    for fid, (s, est) in metas.items():
        F[fid] = _meta(fid, s, est, por_ficha)
    for s in todas:
        vieja, nueva = s.get("registro"), por_ficha.get(s.get("reemplazada_por"))
        e = F.get(vieja or "")
        if e and s.get("integrada") and nueva and e.get("estado") == "no_usar_como_dato" and nueva in _fichas_codice():
            e.update({"estado": "reemplazada", "reemplazada_por": nueva})
            e["revisado"] = sorted(set(e.get("revisado", [])) | {"estado", "reemplazada_por"})
            lineas.append(f"  {vieja} pasa a reemplazada por {nueva}")
    M["fichas"] = dict(sorted(F.items(), key=lambda kv: int(kv[0][2:])))
    META.write_text(json.dumps(M, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def integrar(prueba=False, hasta=None):
    """Al salir del panel. Devuelve líneas para el informe."""
    pend = por_integrar(hasta)
    if not pend:
        return []
    todas = senales()
    porid = {s["id"]: s for s in todas}
    txt = _fichas_codice()
    n = _max_ficha(txt)
    por_ficha = {s["id"]: s["registro"] for s in todas if str(s.get("registro", "")).startswith("F-")}
    lineas, filas, metas = [], [], {}
    for b in sorted(pend, key=lambda x: int(x["id"][2:])):
        s, est, desde = porid[b["id"]], b["estado"], b["desde"]
        info = {"fecha": hoy().isoformat(), "salida": est, "ficha": None, "nodo": False}
        dst = destino(s)
        reg = str(s.get("registro", ""))
        if dst == "social":
            info["nota"] = "lo social no va al registro de fuentes; queda en el archivo social como " + (reg or "S-n")
            lineas.append(f"  {s['id']}: social, queda en el archivo social (no va al registro de fuentes)")
        elif reg.startswith("N-") or dst == "archivo":
            pid = reg if reg.startswith("N-") else _a_archivo(s, prueba)
            info["archivo"] = pid
            info["nota"] = f"prensa: queda en el archivo social como {pid}; no va al registro de fuentes ni al nodo"
            if not prueba:
                s["registro"] = pid
            lineas.append(f"  {s['id']}: prensa, al archivo social como {pid} (no va al registro de fuentes)")
        elif reg.startswith("F-"):
            info["ficha"] = reg
            if not prueba and est == "vencida":
                t_n = (NODES / f"{s['nodo']}.md").read_text(encoding="utf-8")
                info["nodo"] = reg in t_n or _agregar_al_nodo(s["nodo"], reg, _linea_nodo(reg, _rigor_ficha(reg), s, t_n))
            lineas.append(f"  {s['id']}: ya estaba en el registro como {reg}"
                          + (", con su línea en el nodo" if est == "vencida" else ""))
        else:
            n += 1
            fid = f"F-{n}"
            fila, etiq = _fila(fid, s, est, desde)
            filas.append(fila)
            info["ficha"] = fid
            por_ficha[s["id"]] = fid
            if not prueba:
                s["registro"] = fid
            if est == "vencida":
                if not prueba:
                    t_n = (NODES / f"{s['nodo']}.md").read_text(encoding="utf-8")
                    info["nodo"] = _agregar_al_nodo(s["nodo"], fid, _linea_nodo(fid, etiq, s, t_n))
                lineas.append(f"  {s['id']} → {fid} ({etiq}) y una línea en el nodo {s['nodo']}")
            else:
                lineas.append(f"  {s['id']} → {fid} ({etiq}), marcada para no usarse como dato: la dejó vieja "
                              f"{s.get('reemplazada_por')}; sin línea en el nodo")
            metas[fid] = (s, est)
        if not prueba:
            s["integrada"] = info
    if prueba:
        return ["(prueba) " + x.strip() for x in lineas]
    _escribir_fichas(filas, metas, por_ficha, todas, lineas)
    guardar_json(SENALES, todas)
    escribir_md()
    return [f"salieron del panel e integradas: {len(pend)}"] + lineas


def cmd_integrar(a):
    out = integrar(prueba=a.prueba)
    print("\n".join(out) if out else "nada por integrar: ninguna señal salió del panel sin integrarse")


# ---------- revisión semanal de la bóveda de señales ----------
def semanal(dias=7, aplicar=False, decision=None, hasta=None):
    """Propone (o con aplicar=True ejecuta) a dónde va cada señal del banco que todavía no tiene destino.
    `decision`: {"excluir": [B-n], "a_social": [B-n], "rigor": {B-n: A-E}} con lo que decidió quien revisó.
    Devuelve un dict con la propuesta y, si aplicó, lo que hizo."""
    hasta = hasta or hoy()
    decision = decision or {}
    excluir, a_social = set(decision.get("excluir", [])), set(decision.get("a_social", []))
    rig = {k: v for k, v in decision.get("rigor", {}).items() if v in RIGOR_ETIQ}
    desde = (hasta - dt.timedelta(days=dias)).isoformat()
    todas = senales()
    porid = {s["id"]: s for s in todas}
    est = {b["id"]: b for b in banco(hasta)}
    filas_p, hechas, nuevas_semana = [], [], 0
    for s in sorted(todas, key=lambda x: int(x["id"][2:])):
        b = est[s["id"]]
        if b["estado"] in ("retirada", "descartada"):
            continue
        semana = s.get("encontrada", "") >= desde
        nuevas_semana += semana
        if s["id"] in rig:
            s = {**s, "rigor": rig[s["id"]]}
        d = destino(s)
        if d == "hecho" and not semana:
            continue
        if s["id"] in a_social and d == "codice":
            d = "archivo"
        filas_p.append({"id": s["id"], "estado": b["estado"], "solidez": s["solidez"], "rigor": s.get("rigor", ""),
                        "preprint": bool(s.get("preprint")), "destino": d, "registro": s.get("registro", ""),
                        "de_la_semana": semana, "excluida": s["id"] in excluir, "quien": s["quien"],
                        "fecha_publicacion": s["fecha_publicacion"], "enlace": s["enlace"], "que": s["que"]})
    out = {"fecha": hasta.isoformat(), "dias": dias, "senales_de_la_semana": nuevas_semana, "propuesta": filas_p,
           "codice_no_riguroso": [], "hecho": []}
    try:
        sys.path.insert(0, str(RAIZ / "research" / "grafo"))
        import archivo_social as AS
        out["codice_no_riguroso"] = AS.codice_no_riguroso()
    except Exception:
        pass
    if not aplicar:
        return out
    txt = _fichas_codice()
    n = _max_ficha(txt)
    por_ficha = {s["id"]: s["registro"] for s in todas if str(s.get("registro", "")).startswith("F-")}
    filas, metas, lineas = [], {}, []
    for f in filas_p:
        if f["excluida"] or f["destino"] not in ("codice", "archivo"):
            continue
        s = porid[f["id"]]
        if f["id"] in rig:
            s["rigor"] = rig[f["id"]]
        ruteo = {"fecha": hasta.isoformat(), "por": "revisión semanal", "destino": f["destino"]}
        if f["destino"] == "codice":
            n += 1
            fid = f"F-{n}"
            estado_salida = f["estado"] if f["estado"] in INTEGRAN else "vigente"
            fila, etiq = _fila(fid, s, estado_salida, est[s["id"]]["desde"])
            filas.append(fila)
            metas[fid] = (s, estado_salida)
            s["registro"] = por_ficha[s["id"]] = ruteo["ficha"] = fid
            hechas.append(f"  {s['id']} → {fid} ({etiq}) en el registro de fuentes")
        else:
            pid = _a_archivo(s)
            s["registro"] = ruteo["archivo"] = pid
            hechas.append(f"  {s['id']} → {pid} en el archivo social (prensa)")
        s["ruteo"] = ruteo
    _escribir_fichas(filas, metas, por_ficha, todas, lineas)
    guardar_json(SENALES, todas)
    escribir_md()
    out["hecho"] = hechas + lineas + integrar(hasta=hasta)   # las que ya salieron del panel ganan su línea en el nodo
    return out


def cmd_semanal(a):
    dec = json.loads(Path(a.decision).read_text(encoding="utf-8")) if a.decision else None
    r = semanal(a.dias, a.aplicar, dec)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return
    nombre = {"codice": "al códice (rigurosa)", "archivo": "al archivo social (prensa)",
              "social": "ya está en el archivo social (redes)", "hecho": "ya tiene destino"}
    print(f"revisión semanal al {r['fecha']}: {r['senales_de_la_semana']} señales nuevas en {r['dias']} días")
    for f in r["propuesta"]:
        marca = " [excluida esta vez]" if f["excluida"] else ""
        extra = (f" rigor {f['rigor']}" if f["rigor"] else "") + (" preprint" if f["preprint"] else "")
        print(f"  {f['id']} · {f['solidez']}{extra} · {f['estado']} · {nombre[f['destino']]}{marca}"
              f"{' · ' + f['registro'] if f['registro'] else ''} · {f['quien'][:60]}")
    if not r["propuesta"]:
        print("  nada pendiente: todas las señales ya tienen destino")
    if r["codice_no_riguroso"]:
        print("aviso: fichas del códice que no son rigurosas y entraron después de la regla (decide si se mueven): "
              + ", ".join(f"{m['id']} ({m['rigor']})" for m in r["codice_no_riguroso"]))
    for x in r["hecho"]:
        print(x)
    if not a.aplicar and any(f["destino"] in ("codice", "archivo") and not f["excluida"] for f in r["propuesta"]):
        print("para ejecutarla: black_horse.py semanal --aplicar [--decision <archivo>]")


def cmd_check(a):
    todas = senales()
    err, ids = [], set()
    for s in todas:
        if not re.match(r"^B-\d+$", s.get("id", "")) or s["id"] in ids:
            err.append(f"id repetido o mal formado: {s.get('id')}")
        ids.add(s.get("id"))
        err += [f"{s.get('id')}: {e}" for e in validar(s, todas, nuevo=False)]
        if "en_mu" in s:
            err.append(f"{s['id']}: campo viejo en_mu; usa estado")
        if s.get("estado") and s["estado"] not in GUARDADOS:
            err.append(f"{s['id']}: estado {s['estado']!r} no se guarda (vigente y vencida se calculan)")
        if s.get("estado") and not s.get("estado_fecha"):
            err.append(f"{s['id']}: estado sin estado_fecha")
        if s.get("estado") == "reemplazada" and s.get("reemplazada_por") not in {x["id"] for x in todas}:
            err.append(f"{s['id']}: reemplazada por {s.get('reemplazada_por')!r}, que no existe")
        if s.get("integrada", {}).get("ficha") and s.get("registro") != s["integrada"]["ficha"]:
            err.append(f"{s['id']}: integrada como {s['integrada']['ficha']} pero registro dice {s.get('registro')!r}")
        if s.get("integrada", {}).get("ficha") and f"| {s['integrada']['ficha']} |" not in _fichas_codice():
            err.append(f"{s['id']}: su ficha {s['integrada']['ficha']} no está en el registro de fuentes")
    core = leer_json(CORE, {})
    for k, d in core.get("decisiones", {}).items():
        if d.get("decision") not in ("core", "lateral", "descartado") or not d.get("fecha") or not d.get("motivo"):
            err.append(f"core.json: decisión de {k} incompleta (decision core|lateral|descartado, fecha y motivo)")
    for nombre, d in core.get("dominios", {}).items():
        for n in d.get("nodos", []):
            if not (NODES / f"{n}.md").exists():
                err.append(f"core.json: el nodo {n} del dominio {nombre} no existe")
    if err:
        sys.exit("señales de Black Horse con problemas:\n- " + "\n- ".join(err))
    pend = por_integrar()
    if pend:
        print(f"aviso: {len(pend)} señales salieron del panel sin integrarse ({', '.join(s['id'] for s in pend)}): "
              "black_horse.py integrar")
    c = Counter(s["estado"] for s in banco())
    print(f"ok: {len(todas)} señales en el banco de Black Horse, {c['vigente']} vigentes en Mu"
          + "".join(f", {c[k]} {k}s" for k in ESTADOS if k != "vigente" and c[k]))


# ---------- vista legible ----------
def celda(x):
    return str(x).replace("|", "/").replace("\n", " ")


def nombre_tema(tema_id):
    for f in leer_json(TEMAS, {}).get("temas", []):
        if f["tema_id"] == tema_id:
            return f.get("etiqueta") or f["tema"]
    return tema_id.replace("_", " ")




def escribir_md():
    todas = banco()
    est = leer_json(ESTADO, {})
    temas = [f["tema_id"] for f in leer_json(TEMAS, {}).get("temas", [])]
    temas += [k for k in dict.fromkeys(s["tema_id"] for s in todas) if k not in temas]
    bloques, sin = [], []
    for k in temas:
        mias = [s for s in todas if s["tema_id"] == k]
        cab = f"## {nombre_tema(k)}\n\n"
        busc = est.get("buscado", {}).get(k)
        cab += f"*Última búsqueda: {busc or 'nunca'} · {len(mias)} {'señal guardada' if len(mias) == 1 else 'señales guardadas'}.*\n"
        if not mias:  # los temas sin señales van juntos al final: con todo el backlog en la rotación son muchos
            sin.append(f"- {nombre_tema(k)} · " + (f"buscado el {busc}, sin novedades que valgan la pena" if busc
                                                  else "aún no buscado"))
            continue
        items, viejas = [], []
        for s in mias:
            if s["estado"] == "vigente":
                d = (dt.date.fromisoformat(vence(s)) - hoy()).days
                vida = f"vigente: cuenta para Mu {d} {'día' if d == 1 else 'días'} más"
            else:
                vida = f"{s['estado']} desde el {s['desde']}: {s['estado_motivo'] or ESTADOS[s['estado']]}; ya no cuenta para Mu"
            sol = SOLIDEZ[s["solidez"]].split(" (")[0] + (" · preprint, sin revisión por pares" if s.get("preprint") else "")
            ef = EFECTOS.get(s.get("efecto", ""), "efecto sin marcar")
            lineas = [f"### {s['id']} · {s.get('efecto') or 'sin efecto marcado'} · {s['quien'].split(',')[0]}, {s['fecha_publicacion']}",
                      "",
                      f"- **Qué pasó:** {s['que']}",
                      f"- **Quién y cuándo:** {s['quien']}, {s['fecha_publicacion']} · [fuente]({s['enlace']})",
                      f"- **Solidez:** {sol}",
                      f"- **Efecto en Mu:** {ef}. {s['que_cambia']}"]
            if s.get("nodo_dice"):
                lineas.append(f"- **Mu decía** (nodo {s['nodo']}): «{s['nodo_dice']}»")
            else:
                lineas.append(f"- **Nodo:** {s['nodo']}")
            if s.get("cita"):
                lineas.append(f"- **La fuente dice:** «{s['cita']}»")
            ver = f"verificada en la página el {s['verificada']}" if s.get("verificada") else "sin verificar en la página"
            reg = f" · registro {s['registro']}" if s.get("registro") else (" · propuesta al registro de fuentes" if s.get("al_codice") else "")
            ig = s.get("integrada")
            if ig:
                reg = (f" · integrada el {ig['fecha']} al registro de fuentes como {ig['ficha']}"
                       + (" y al nodo" if ig.get("nodo") else "") if ig.get("ficha") else f" · {ig.get('nota', '')}")
            lineas.append(f"- **Estado:** encontrada el {s['encontrada']} · {ver} · {vida}{reg}")
            if s["estado"] != "vigente":
                lineas[0] = "#" + lineas[0]
            (items if s["estado"] == "vigente" else viejas).append("\n".join(lineas))
        cuerpo = "\n\n".join(items) if items else "Sin señales vigentes."
        if viejas:
            cuerpo += f"\n\n**En el banco, ya no cuentan para Mu ({len(viejas)}):**\n\n" + "\n\n".join(viejas)
        bloques.append(cab + "\n" + cuerpo + "\n")
    if sin:
        bloques.append("## Temas en la rotación sin señales todavía\n\n" + "\n".join(sin) + "\n")
    SENALES_MD.write_text(f"""# 🐎 Black Horse: señales recientes sobre lo más consultado en Mu

> Generado por `python research/black_horse/black_horse.py md`; no editarlo a mano (la fuente es `senales.json`).
> Una señal es un hecho publicado en los últimos {VENTANA} días sobre uno de los temas más consultados en Mu. Mu la lee
> como "señal reciente" mientras está vigente y **nunca cuenta como respaldo** en el Criterio. **Ninguna señal se
> borra:** al vencer, ser reemplazada, retirada por la guardia o descartada, queda en este banco con su estado y deja
> de contar para Mu. Cada semana, lo riguroso (oficial o con método) pasa al registro de fuentes como ficha F-n y la
> prensa al archivo social como N-n (`black_horse.py semanal`). Al vencer, la que tiene ficha gana su línea en la
> sección "🐎 Señales integradas" de su nodo (`black_horse.py integrar`); las retiradas y descartadas no se integran.

**Solidez:** {" · ".join(v.split(" (")[0] for v in SOLIDEZ.values())}. **Efecto:** contradice, actualiza o amplía lo que Mu dice.

*Última corrida guardada: {est.get('ultima_corrida', 'ninguna')} · {len(todas)} señales en el banco · {sum(s['cuenta_para_mu'] for s in todas)} vigentes en Mu.*

{chr(10).join(bloques)}""", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("temas"); p.add_argument("--db"); p.add_argument("--n", type=int, default=0)
    p.set_defaults(f=cmd_temas)
    p = sp.add_parser("core"); p.add_argument("--json", action="store_true"); p.add_argument("--decidir")
    p.add_argument("--como"); p.add_argument("--motivo"); p.set_defaults(f=cmd_core)
    p = sp.add_parser("turno"); p.add_argument("--k", type=int, default=POR_CORRIDA); p.add_argument("--simular", type=int)
    p.set_defaults(f=cmd_turno)
    p = sp.add_parser("senal"); p.add_argument("--json", required=True)
    p.add_argument("--verificada", action="store_true", help="la sesión de guardado abrió la página y confirmó la cita")
    p.set_defaults(f=cmd_senal)
    p = sp.add_parser("entrega"); p.add_argument("--json", required=True)
    p.add_argument("--verificada", action="store_true", help="la sesión de guardado abrió cada página y confirmó las citas")
    p.set_defaults(f=cmd_entrega)
    p = sp.add_parser("buscado"); p.add_argument("tema_id"); p.set_defaults(f=cmd_buscado)
    p = sp.add_parser("resumen"); p.add_argument("--desde"); p.set_defaults(f=cmd_resumen)
    sp.add_parser("guardia").set_defaults(f=cmd_guardia)
    sp.add_parser("check").set_defaults(f=cmd_check)
    p = sp.add_parser("banco"); p.add_argument("--tema"); p.add_argument("--json", action="store_true")
    p.set_defaults(f=cmd_banco)
    p = sp.add_parser("descartar"); p.add_argument("id"); p.add_argument("--motivo", required=True)
    p.set_defaults(f=cmd_descartar)
    p = sp.add_parser("restaurar"); p.add_argument("id"); p.set_defaults(f=cmd_restaurar)
    p = sp.add_parser("integrar"); p.add_argument("--prueba", action="store_true"); p.set_defaults(f=cmd_integrar)
    p = sp.add_parser("semanal"); p.add_argument("--dias", type=int, default=7); p.add_argument("--json", action="store_true")
    p.add_argument("--aplicar", action="store_true"); p.add_argument("--decision"); p.set_defaults(f=cmd_semanal)
    sp.add_parser("md").set_defaults(f=lambda a: (escribir_md(), print("ok: SENALES.md")))
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
