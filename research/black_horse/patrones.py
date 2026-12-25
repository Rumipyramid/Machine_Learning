#!/usr/bin/env python3
"""Patrones entre las señales del banco de Black Horse (pedido del usuario, 2026-12-24).

Un patrón es una señal nueva que solo existe si varias señales independientes la sostienen. Vive detrás de cualquier
interfaz: este módulo lee el banco entero (research/black_horse/senales.json, vigentes y fuera de vigencia), lo agrupa
por eje (research/black_horse/ejes.json) y escribe patrones.json y PATRONES.md. La página de Mu, el panel o una sesión
de Claude Code solo leen patrones.json.

Un eje es una afirmación concreta («El ENFEN alarga la fase extraordinaria de El Niño»). Dos señales solo se comparan
si comparten eje: así no se arman historias juntando temas distintos.

Reglas fijas (diseño del 12-dic-2026, con las recomendaciones por defecto):
  · 3 señales como mínimo en el mismo eje, dentro de una ventana de 180 días (cuentan las vencidas, reemplazadas y
    retiradas: siguen siendo hechos publicados; las descartadas a mano no cuentan).
  · 2 fuentes independientes. Excepción: tendencia de una sola fuente, si las 3 señales son de un emisor oficial.
  · 1 señal oficial o con método como mínimo: la prensa sola no forma patrón.
  · 14 días entre la primera y la última señal: un solo ciclo de noticias no es un patrón.
  · Dos señales son de la misma fuente si tienen el mismo origen, el mismo dominio (salvo repositorios como arXiv) o
    comparten un apellido u organización en «quien». La regla es conservadora: ante la duda, no son independientes.
  · Un patrón formado guarda su código P-n para siempre. Si deja de cumplir los mínimos, queda «caído»; si pasan 90 días
    sin una señal nueva, queda «histórico». Nunca se borra.
  · Un patrón no es respaldo: no lleva código F-n y el Criterio no lo cuenta. Solo entra a las respuestas de Mu cuando
    Alejandro lo revisó (`revisar`); hasta entonces se ve solo en la sección Patrones.

Además del banco, lee lo más reciente del códice y del archivo social (pedido de Alejandro, 2026-12-25: "Cada dos días
el mecanismo que crea los patrones en mu deberá revisar tanto el archivo social como el códice. En ambos casos solo
revisa lo más reciente y úsalo para la creación de patrones"). Reciente = entró en los últimos 60 días (RECIENTE) y,
en el códice, publicado este año o el anterior (un estudio viejo registrado ayer no es un hecho nuevo). Esas entradas
no se guardan en ejes.json: se asignan en cada cálculo a los ejes de su mismo nodo con 3 palabras clave o más
(MIN_PALABRAS_EXT) y quedan marcadas «por reglas». Cómo pesan en la regla:
  · ficha del códice con rigor A, B o C → con método (cuenta como sólida); D, E o sin rigor → prensa
  · prensa del archivo social (P-n) → prensa; redes y foros (S-n) → social. Nunca cuentan como oficiales ni con método.
  · su fecha es la de entrada a Mu (el códice solo guarda el año de publicación; la prensa usa la de publicación)
  · una ficha o entrada que ya es el registro de una señal del banco no se cuenta dos veces; tampoco una ficha marcada
    como no vigente en fichas_meta.json
`patrones.py quitar F-n <eje>` la saca de un eje para siempre (lista `excluidas` del eje); `asignar` la fija.

Uso:
  patrones.py calcular [--hoy AAAA-MM-DD]     recalcula y escribe patrones.json y PATRONES.md
  patrones.py listar                           resumen legible
  patrones.py check                            valida ejes y patrones (corre en CI)
  patrones.py auto B-14 [B-15 …]              asigna eje por palabras clave a señales sin eje
  patrones.py asignar B-n <eje> [--sentido refuerza|matiza|contradice]
  patrones.py quitar B-n <eje>
  patrones.py origen B-n "<origen>"
  patrones.py eje --id … --nodo … --nombre … --afirma "Si …" --palabras "a,b,c" [--frase-nodo …]
  patrones.py revisar P-n                      solo cuando Alejandro lo pide: el patrón pasa a las respuestas de Mu
  patrones.py nombre <eje> --nombre "…" [--afirma "Si …"] --motivo "…"   renombra según sus señales de hoy
  patrones.py nombre <eje> --mantener --motivo "…"                       el nombre sigue sirviendo con sus señales de hoy

Nombres que siguen a sus señales (regla de Alejandro, 2026-12-25: "conforme se van formando los patrones revisa sus
nombres y ajústalos de acuerdo a su nueva estructura con nuevas señales"): cada eje guarda con qué señales se revisó su
nombre (`nombre_revisado_con`). Si un patrón suma o pierde señales, sale «nombre por revisar» en `calcular`, en `listar`
y en el aviso de `entrega`; la sesión que guarda lee lo que dicen sus señales actuales y corre `nombre` (renombrar o
mantener). El nombre anterior queda en `nombres_anteriores` con la fecha y el motivo; nunca se borra.
"""
import argparse
import datetime as dt
import json
import re
import sys
import unicodedata
from pathlib import Path

BH = Path(__file__).resolve().parent
sys.path.insert(0, str(BH))
import black_horse as bh  # noqa: E402

EJES = BH / "ejes.json"
PATRONES = BH / "patrones.json"
PATRONES_MD = BH / "PATRONES.md"

MIN_SENALES = 3
MIN_FUENTES = 2
MIN_SOLIDAS = 1
MIN_DIAS = 14
VENTANA = 180
HISTORICO = 90
MIN_PALABRAS = 2      # palabras clave distintas para asignar un eje por reglas
MIN_PALABRAS_EXT = 3  # para fichas del códice y entradas del archivo social (son muchas más: se pide más coincidencia)
RECIENTE = 60         # días: lo que entró al códice o al archivo social en este lapso cuenta para los patrones
DE = {"banco": "banco de señales", "codice": "códice", "prensa": "archivo social (prensa)",
      "social": "archivo social (redes)"}
SOLIDAS = ("oficial", "metodo")
SENTIDOS = ("refuerza", "matiza", "contradice")
TIPOS = {
    "convergencia": "Fuentes independientes llegan a lo mismo por caminos distintos",
    "tendencia": "Una sola fuente oficial repite la misma dirección en mediciones sucesivas",
    "contradiccion": "Varias señales contradicen lo que Mu dice: propone revisar el nodo",
    "divergencia": "Las señales sobre lo mismo van en direcciones opuestas: el tema está en disputa",
}
ESTADOS = {
    "formado": "cumple los mínimos",
    "en_formacion": "tiene 2 señales o más, pero le falta algo para formarse",
    "semilla": "una sola señal en el eje",
    "caido": "estuvo formado y dejó de cumplir los mínimos",
    "historico": "estuvo formado y pasaron 90 días sin una señal nueva",
}
REPOSITORIOS = {"arxiv.org", "ssrn.com", "papers.ssrn.com", "doi.org", "osf.io", "researchgate.net", "medrxiv.org",
                "biorxiv.org", "sec.gov", "nber.org", "zenodo.org", "scholar.google.com"}
# Palabras con mayúscula que no identifican a un emisor (instituciones genéricas, lugares, meses).
NO_ORIGEN = set("""harvard business school review universidad university college institute instituto national
nacional comisión comision oficial working knowledge preprint estudio informe documento ministerio gobierno asamblea
congreso senado press prensa journal revista unidos estados nueva york california corea américa america latina perú peru
lima enero febrero marzo abril mayo junio julio agosto septiembre setiembre octubre noviembre diciembre según sobre
nota análisis analisis resultados""".split())


def hoy():
    return bh.hoy()


def leer_ejes():
    return bh.leer_json(EJES, {"origenes": {}, "ejes": []})


def guardar_ejes(d):
    bh.guardar_json(EJES, d)


def sin_tilde(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")


def dominio(url):
    d = re.sub(r"^https?://(www\.)?", "", url or "").split("/")[0].lower()
    return d


def origen_de(s, origenes):
    if origenes.get(s["id"]):
        return origenes[s["id"]]
    d = dominio(s.get("enlace", ""))
    if d in REPOSITORIOS or not d:
        return re.split(r"[,(]", s.get("quien", ""))[0].strip() or d
    return d


def marcas(texto):
    """Apellidos u organizaciones nombradas en «quien» o en el origen: palabras con mayúscula inicial de 4+ letras."""
    out = set()
    for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{3,}(?:-[a-záéíóúñü]+)?\b", texto or ""):
        k = sin_tilde(w)
        if k not in NO_ORIGEN:
            out.add(k)
    return out


def fuentes(grupo, origenes):
    """Agrupa señales en fuentes independientes (unión de conjuntos). Devuelve [{"origen", "ids"}]."""
    ids = [s["id"] for s in grupo]
    padre = {i: i for i in ids}

    def raiz(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i

    info = {}
    for s in grupo:
        o = origen_de(s, origenes)
        d = dominio(s.get("enlace", ""))
        info[s["id"]] = (sin_tilde(o), d if d not in REPOSITORIOS else "", marcas(s.get("quien", "")) | marcas(o))
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            oa, da, ma = info[a]
            ob, db, mb = info[b]
            if oa == ob or (da and da == db) or (ma & mb):
                padre[raiz(a)] = raiz(b)
    grupos = {}
    for i in ids:
        grupos.setdefault(raiz(i), []).append(i)
    por_id = {s["id"]: s for s in grupo}
    out = []
    for g in grupos.values():
        g.sort(key=lambda x: (por_id[x]["fecha_publicacion"], x))
        out.append({"origen": origen_de(por_id[g[0]], origenes), "ids": g})
    return sorted(out, key=lambda f: f["ids"][0])


def _celdas(ln):
    return [x.strip() for x in ln.strip().strip("|").split("|")]


def externas(hasta=None, banco_ids=None):
    """Lo más reciente del códice y del archivo social, con la forma de una señal del banco (para agrupar por eje).
    Cada una lleva `de` (codice|prensa|social), `nodos` (los que toca) y su texto en `que`."""
    hasta = hasta or hoy()
    lim = (hasta - dt.timedelta(days=RECIENTE)).isoformat()
    stems = {p.stem for p in bh.NODES.glob("*.md")}
    todas_bh = bh.senales()
    ya = {str(s.get("registro", "")) for s in todas_bh} | set(banco_ids or ())
    out = []
    meta = bh.leer_json(bh.META, {}).get("fichas", {})
    for ln in (bh.CODICE.read_text(encoding="utf-8").splitlines() if bh.CODICE.exists() else []):
        if not re.match(r"^\| F-\d+ \|", ln):
            continue
        c = _celdas(ln)
        if len(c) < 9 or not (lim <= c[8] <= hasta.isoformat()) or c[0] in ya:
            continue
        m = meta.get(c[0], {})
        if m.get("estado", "vigente") != "vigente" or m.get("duplicado_de"):
            continue
        anio = re.search(r"\d{4}", c[2])
        if not anio or int(anio.group()) < hasta.year - 1:
            continue
        r = re.search(r"[🟢🔵🟡🟠🔴] ?([A-E])", c[4])
        url = re.search(r"https?://[^\s)·]+", c[7])
        nodos = sorted({x for x in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)+", c[6]) if x in stems})
        out.append({"id": c[0], "de": "codice", "nodos": nodos, "nodo": nodos[0] if nodos else "",
                    "solidez": "metodo" if r and r.group(1) in ("A", "B", "C") else "prensa",
                    "rigor": r.group(1) if r else "", "fecha_publicacion": c[8], "quien": c[1],
                    "enlace": url.group() if url else "", "que": f"{c[3]} {c[5]}", "estado": "vigente",
                    "efecto": "", "preprint": bool(m.get("preprint"))})
    try:
        sys.path.insert(0, str(bh.RAIZ / "research" / "grafo"))
        import archivo_social as AS
        for f in AS.recientes(RECIENTE, hasta):
            if f["id"] in ya:
                continue
            nodo = f.get("nodo", "").split("/")[-1].removesuffix(".md")
            prensa = f["tipo"] == "prensa"
            out.append({"id": f["id"], "de": "prensa" if prensa else "social", "nodos": [nodo] if nodo in stems else [],
                        "nodo": nodo, "solidez": "prensa" if prensa else "social",
                        "fecha_publicacion": f["publicado"] if prensa else f["capturado"],
                        "quien": (f"{f['medio']}, {f['quien']}" if f.get("quien") else f["medio"]) if prensa else f["plataformas"],
                        "enlace": (AS.enlaces_de(f) or [""])[0],
                        "que": " ".join([f.get("titular", ""), f.get("que", ""), f.get("cita", "")]) if prensa
                        else f"{f['tema']} {f['dice']}", "estado": "vigente", "efecto": "", "preprint": False})
    except Exception as e:  # el archivo social nunca impide calcular los patrones
        print(f"patrones: no se pudo leer el archivo social ({e})", file=sys.stderr)
    return out


def miembros_de(e, ext):
    """Señales del eje: las que guarda ejes.json y las externas recientes de su nodo con suficientes palabras clave."""
    m = dict(e.get("senales", {}))
    fuera = set(e.get("excluidas", []))
    for s in ext:
        if s["id"] in m or s["id"] in fuera or e["nodo"] not in s["nodos"]:
            continue
        if len(puntaje(s, e)) >= MIN_PALABRAS_EXT:
            m[s["id"]] = {"sentido": "refuerza", "por": "reglas"}
    return m


def calcular(hasta=None, previo=None, ejes=None, todas=None, ext=None):
    """Recalcula los patrones. Pura: no escribe nada. Devuelve el documento de patrones.json."""
    hasta = hasta or hoy()
    ejes = ejes if ejes is not None else leer_ejes()
    previo = previo if previo is not None else bh.leer_json(PATRONES, {})
    todas = todas if todas is not None else bh.banco(hasta)
    ext = ext if ext is not None else externas(hasta, {s["id"] for s in todas})
    for s in todas:
        s.setdefault("de", "banco")
    origenes = ejes.get("origenes", {})
    por_id = {s["id"]: s for s in todas + ext}
    lim = (hasta - dt.timedelta(days=VENTANA)).isoformat()
    prev = {p["eje"]: p for p in previo.get("patrones", [])}
    usados = [int(p["id"][2:]) for p in previo.get("patrones", []) if p.get("id")]
    siguiente = max(usados + [0]) + 1
    out = []
    for e in ejes.get("ejes", []):
        miembros = miembros_de(e, ext)
        g = [por_id[i] for i in miembros if i in por_id and por_id[i]["estado"] != "descartada"
             and por_id[i]["fecha_publicacion"] >= lim]
        g.sort(key=lambda s: (s["fecha_publicacion"], s["id"]))
        if not g:
            continue
        fs = fuentes(g, origenes)
        sentido = {s["id"]: miembros[s["id"]].get("sentido", "refuerza") for s in g}
        # Lo del archivo social nunca cuenta como sólido, venga como venga.
        solidas = sum(1 for s in g if s["solidez"] in SOLIDAS and s.get("de", "banco") in ("banco", "codice"))
        fechas = [dt.date.fromisoformat(s["fecha_publicacion"]) for s in g]
        dias = (max(fechas) - min(fechas)).days
        una_oficial = len(fs) == 1 and all(s["solidez"] == "oficial" for s in g)
        contra = [s for s in g if sentido[s["id"]] == "contradice"]
        favor = [s for s in g if sentido[s["id"]] != "contradice"]
        if contra and favor and {f["origen"] for f in fuentes(contra, origenes)} != {f["origen"] for f in fuentes(favor, origenes)}:
            tipo = "divergencia"
        elif sum(1 for s in g if s.get("efecto") == "contradice") * 2 > len(g):
            tipo = "contradiccion"
        elif len(fs) == 1 and all(s["solidez"] == "oficial" for s in g):
            tipo = "tendencia"
        else:
            tipo = "convergencia"
        faltan = []
        if len(g) < MIN_SENALES:
            k = MIN_SENALES - len(g)
            faltan.append(f"{k} señal{'' if k == 1 else 'es'} más sobre lo mismo")
        if len(fs) < MIN_FUENTES and not una_oficial:
            k = MIN_FUENTES - len(fs)
            faltan.append(f"{k} fuente independiente más" if k == 1 else f"{k} fuentes independientes más")
        if solidas < MIN_SOLIDAS:
            faltan.append("una señal oficial o con método (la prensa sola no forma patrón)")
        if dias < MIN_DIAS:
            faltan.append(f"que las señales se separen al menos {MIN_DIAS} días (hoy {dias})")
        p0 = prev.get(e["id"], {})
        pid = p0.get("id", "")
        ultima = max(fechas)
        if not faltan:
            if not pid:
                pid = f"P-{siguiente}"
                siguiente += 1
            est = "historico" if (hasta - ultima).days > HISTORICO else "formado"
        elif pid:
            est = "caido"
        else:
            est = "en_formacion" if len(g) >= 2 else "semilla"
        desde = p0.get("desde", "") if p0.get("estado") == est else hasta.isoformat()
        historia = list(p0.get("historia", []))
        if not historia or historia[-1].get("estado") != est or historia[-1].get("tipo") != tipo:
            historia.append({"fecha": hasta.isoformat(), "estado": est, "tipo": tipo})
        out.append({
            "eje": e["id"], "id": pid, "nodo": e["nodo"], "nombre": e["nombre"], "afirma": e["afirma"],
            "frase_nodo": e.get("frase_nodo", ""), "tipo": tipo, "estado": est, "desde": desde,
            "faltan": faltan,
            "n": len(g), "n_fuentes": len(fs), "solidas": solidas, "dias": dias,
            "preprints": sum(1 for s in g if s.get("preprint")),
            "primera": min(fechas).isoformat(), "ultima": ultima.isoformat(),
            "fuentes": fs,
            "senales": [{"id": s["id"], "fecha": s["fecha_publicacion"], "origen": origen_de(s, origenes),
                         "solidez": s["solidez"], "estado": s["estado"], "efecto": s.get("efecto", ""),
                         "sentido": sentido[s["id"]], "preprint": bool(s.get("preprint")), "de": s.get("de", "banco"),
                         "por": miembros[s["id"]].get("por", "sesión"), "que": s["que"]} for s in g],
            "por_reglas": [s["id"] for s in g if miembros[s["id"]].get("por") == "reglas"],
            "revisado": bool(p0.get("revisado")) and bool(pid), "revisado_fecha": p0.get("revisado_fecha", ""),
            "historia": historia,
            "nombre_por_revisar": nombre_por_revisar(e, g),
            "nombres_anteriores": list(e.get("nombres_anteriores", [])),
        })
    orden = {"formado": 0, "en_formacion": 1, "caido": 2, "historico": 3, "semilla": 4}
    out.sort(key=lambda p: (orden[p["estado"]], -p["n"], p["nombre"]))
    return {"fecha": hasta.isoformat(),
            "reglas": {"min_senales": MIN_SENALES, "min_fuentes": MIN_FUENTES, "min_solidas": MIN_SOLIDAS,
                       "min_dias": MIN_DIAS, "ventana": VENTANA, "historico": HISTORICO},
            "patrones": out, "alertas": alertas(todas, ejes, lim), "sin_eje": sin_eje(todas, ejes, lim)}


def alertas(todas, ejes, lim):
    """Eco: dentro de un nodo, un mismo origen concentra la mitad o más de 3+ señales recientes."""
    origenes = ejes.get("origenes", {})
    out = []
    por_nodo = {}
    for s in todas:
        if s["estado"] != "descartada" and s["fecha_publicacion"] >= lim:
            por_nodo.setdefault(s["nodo"], []).append(s)
    for nodo, g in sorted(por_nodo.items()):
        if len(g) < 3:
            continue
        for f in fuentes(g, origenes):
            if len(f["ids"]) >= 2 and len(f["ids"]) * 2 >= len(g):
                out.append({"tipo": "eco", "nodo": nodo, "origen": f["origen"], "ids": f["ids"], "de": len(g),
                            "texto": f"{len(f['ids'])} de las {len(g)} señales recientes de este tema vienen de un mismo "
                                     f"origen ({f['origen']}): si coinciden, no cuentan como fuentes independientes."})
    return out


def sin_eje(todas, ejes, lim):
    con = {i for e in ejes.get("ejes", []) for i in e.get("senales", {})}
    return [s["id"] for s in sorted(todas, key=lambda s: s["id"])
            if s["id"] not in con and s["estado"] != "descartada" and s["fecha_publicacion"] >= lim]


def cambios(antes, despues):
    """Qué cambió entre dos cálculos: patrones que se formaron, cayeron, cambiaron de tipo o se hicieron históricos."""
    a = {p["eje"]: p for p in antes.get("patrones", [])}
    out = []
    for p in despues["patrones"]:
        q = a.get(p["eje"], {})
        if p["estado"] == "formado" and q.get("estado") != "formado":
            out.append(("nuevo" if not q.get("id") else "vuelve", p))
        elif p["estado"] in ("caido", "historico") and q.get("estado") != p["estado"]:
            out.append((p["estado"], p))
        elif p["estado"] == "formado" and q.get("tipo") and q["tipo"] != p["tipo"]:
            out.append(("cambia", p))
    return out


def avisa(cambio, p):
    """Regla de avisos (decisión 7 del diseño, recomendación por defecto): al formarse, al cambiar de dirección o al
    caer, nunca por refuerzo. Al formarse, solo si alguna señal es oficial o con método y contradice o actualiza a Mu,
    o si es una contradicción acumulada."""
    if cambio in ("caido", "cambia"):
        return True
    if cambio in ("nuevo", "vuelve"):
        return p["tipo"] == "contradiccion" or any(
            s["solidez"] in SOLIDAS and s["efecto"] in ("contradice", "actualiza") for s in p["senales"])
    return False


def escribir(doc):
    bh.guardar_json(PATRONES, doc)
    escribir_md(doc)


def fecha_larga(iso):
    m = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
         "noviembre", "diciembre"]
    d = dt.date.fromisoformat(iso)
    return f"{d.day} de {m[d.month - 1]} de {d.year}"


def muestran(p):
    """Lo que muestran las señales, sin inferir: cuántas, de cuántas fuentes, entre qué fechas y qué tan sólidas."""
    sol = f"{p['solidas']} oficial{'es' if p['solidas'] != 1 else ''} o con método" if p["solidas"] else "ninguna oficial ni con método"
    pre = f"; {p['preprints']} sin revisión por pares" if p["preprints"] else ""
    rango = f"el {fecha_larga(p['primera'])}" if p["dias"] == 0 else f"entre el {fecha_larga(p['primera'])} y el {fecha_larga(p['ultima'])}"
    return (f"{p['n']} señal{'' if p['n'] == 1 else 'es'} de {p['n_fuentes']} fuente{'' if p['n_fuentes'] == 1 else 's'} "
            f"independiente{'' if p['n_fuentes'] == 1 else 's'}, {rango} ({sol}{pre}): "
            + ", ".join(s["id"] for s in p["senales"]) + ".")


def escribir_md(doc):
    r = doc["reglas"]
    L = ["# Patrones del banco de señales", "",
         f"*Generado por `research/black_horse/patrones.py calcular` el {doc['fecha']}. No editar a mano.*", "",
         f"Un patrón se forma cuando **{r['min_senales']} señales o más** sobre la misma afirmación (eje), de **{r['min_fuentes']} "
         f"fuentes independientes** (o una sola fuente oficial que se repite), con **al menos {r['min_solidas']} oficial o con "
         f"método**, se separan **{r['min_dias']} días o más**, dentro de **{r['ventana']} días**. Un patrón no es respaldo: "
         "el Criterio no lo cuenta y solo entra a las respuestas de Mu cuando Alejandro lo revisa.", ""]
    grupos = [("Formados", "formado"), ("En formación", "en_formacion"), ("Caídos", "caido"), ("Históricos", "historico")]
    for titulo, est in grupos:
        ps = [p for p in doc["patrones"] if p["estado"] == est]
        L += [f"## {titulo} ({len(ps)})", ""]
        if not ps:
            L += ["Ninguno.", ""]
        for p in ps:
            L += [f"### {p['id'] + ' · ' if p['id'] else ''}{p['nombre']}", "",
                  f"- **Tipo:** {TIPOS[p['tipo']]}",
                  f"- **Muestran:** {muestran(p)}",
                  f"- **Si se forma o se sostiene:** {p['afirma']}" if est != "formado" else f"- **Inferimos:** {p['afirma']}"]
            if p["faltan"]:
                L.append("- **Le falta:** " + "; ".join(p["faltan"]) + ".")
            if p.get("nombre_por_revisar"):
                L.append("- **Nombre por revisar:** sus señales cambiaron desde que se le puso el nombre.")
            for n in p.get("nombres_anteriores", []):
                L.append(f"- **Antes se llamaba:** «{n['nombre']}» (hasta el {n['hasta']}). {n.get('motivo', '')}".rstrip())
            if p["frase_nodo"]:
                L.append(f"- **Mu dice hoy:** «{p['frase_nodo']}»")
            L.append("- **Fuentes:** " + "; ".join(f"{f['origen']} ({', '.join(f['ids'])})" for f in p["fuentes"]))
            if p["por_reglas"]:
                L.append("- **Agrupadas por reglas de palabras, sin revisar:** " + ", ".join(p["por_reglas"]))
            if est == "formado":
                L.append("- **Revisado por Alejandro:** " + (f"sí, {p['revisado_fecha']}" if p["revisado"] else "todavía no (no entra a las respuestas de Mu)"))
            L.append("")
    sem = [p for p in doc["patrones"] if p["estado"] == "semilla"]
    L += [f"## Semillas ({len(sem)})", "", "Ejes con una sola señal: todavía no comparan nada.", ""]
    L += [f"- {p['nombre']} ({p['senales'][0]['id']})" for p in sem] + [""]
    L += ["## Alertas", ""]
    L += [f"- **Eco en {a['nodo']}:** {a['texto']} ({', '.join(a['ids'])})" for a in doc["alertas"]] or ["Ninguna."]
    L += ["", "## Señales sin eje", ""]
    L += [", ".join(doc["sin_eje"]) + ": asígnales un eje con `patrones.py asignar` o crea uno con `patrones.py eje`."] if doc["sin_eje"] else ["Ninguna."]
    PATRONES_MD.write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------- asignación ----------
def puntaje(s, eje):
    texto = " " + sin_tilde(" ".join(str(s.get(k, "")) for k in ("que", "que_cambia", "nodo_dice"))) + " "
    hits = set()
    for w in eje.get("palabras", []):
        k = sin_tilde(w)
        if (" " in k and k in texto) or re.search(r"\b" + re.escape(k), texto):
            hits.add(w)
    return hits


def auto(ids, d=None):
    """Asigna por palabras clave los ejes del mismo nodo a señales sin eje. Devuelve {id: [ejes]}."""
    d = d or leer_ejes()
    todas = {s["id"]: s for s in bh.senales()}
    out = {}
    for i in ids:
        s = todas.get(i)
        if not s or any(i in e.get("senales", {}) for e in d["ejes"]):
            continue
        out[i] = []
        for e in d["ejes"]:
            if e["nodo"] == s["nodo"] and len(puntaje(s, e)) >= MIN_PALABRAS:
                e.setdefault("senales", {})[i] = {"sentido": "refuerza", "por": "reglas"}
                out[i].append(e["id"])
    return out


def recalcular_y_contar(previo=None):
    """Para black_horse.py (entrega): recalcula, escribe y devuelve las líneas a imprimir y si hay que avisar."""
    previo = previo if previo is not None else bh.leer_json(PATRONES, {})
    doc = calcular(previo=previo)
    escribir(doc)
    lineas, aviso = [], False
    for c, p in cambios(previo, doc):
        verbo = {"nuevo": "se formó", "vuelve": "volvió a formarse", "caido": "cayó", "historico": "pasó a histórico",
                 "cambia": f"cambió a {p['tipo']}"}[c]
        lineas.append(f"  patrón {p['id']} {verbo}: {p['nombre']}")
        aviso = aviso or avisa(c, p)
    for p in doc["patrones"]:
        if p["nombre_por_revisar"] and p["estado"] != "semilla":
            lineas.append(f"  nombre por revisar ({p['eje']}): «{p['nombre']}» · señales de hoy: "
                          f"{', '.join(s['id'] for s in p['senales'])} · corre patrones.py nombre")
    f = sum(1 for p in doc["patrones"] if p["estado"] == "formado")
    e = sum(1 for p in doc["patrones"] if p["estado"] == "en_formacion")
    lineas.insert(0, f"patrones: {f} formados, {e} en formación" + (f", señales sin eje: {', '.join(doc['sin_eje'])}" if doc["sin_eje"] else ""))
    return lineas, aviso


# ---------- comandos ----------
def cmd_calcular(a):
    hasta = dt.date.fromisoformat(a.hoy) if a.hoy else None
    previo = bh.leer_json(PATRONES, {})
    doc = calcular(hasta, previo)
    escribir(doc)
    for c, p in cambios(previo, doc):
        print(f"{c}: {p['id']} {p['nombre']}" + (" (avisar)" if avisa(c, p) else ""))
    cmd_listar(a, doc)


def cmd_listar(a, doc=None):
    doc = doc or bh.leer_json(PATRONES, {"patrones": [], "alertas": [], "sin_eje": []})
    for est in ("formado", "en_formacion", "caido", "historico", "semilla"):
        ps = [p for p in doc["patrones"] if p["estado"] == est]
        if ps:
            print(f"{est} ({len(ps)}):")
        for p in ps:
            extra = (" · falta: " + "; ".join(p["faltan"])) if p["faltan"] else ""
            extra += " · NOMBRE POR REVISAR" if p.get("nombre_por_revisar") else ""
            print(f"  {p['id'] or '—'} {p['nombre']} [{p['tipo']}] {', '.join(s['id'] for s in p['senales'])}"
                  f" · {p['n_fuentes']} fuente(s) · {p['solidas']} sólida(s) · {p['dias']} días{extra}")
    for x in doc.get("alertas", []):
        print(f"alerta eco ({x['nodo']}): {x['texto']}")
    if doc.get("sin_eje"):
        print("sin eje: " + ", ".join(doc["sin_eje"]))


def cmd_check(a):
    d = leer_ejes()
    err, vistos = [], set()
    ids_s = ids_conocidos()
    for e in d.get("ejes", []):
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", e.get("id", "")) or e["id"] in vistos:
            err.append(f"eje con id repetido o mal formado: {e.get('id')}")
        vistos.add(e.get("id"))
        for c in ("nodo", "nombre", "afirma"):
            if not str(e.get(c, "")).strip():
                err.append(f"{e.get('id')}: falta {c}")
        if not (bh.NODES / f"{e.get('nodo')}.md").exists():
            err.append(f"{e.get('id')}: el nodo {e.get('nodo')} no existe")
        # Lo que un patrón infiere va en condicional: no afirma más de lo que sus señales sostienen.
        if not str(e.get("afirma", "")).startswith("Si "):
            err.append(f"{e.get('id')}: afirma debe empezar con «Si …» (lo inferido va en condicional)")
        if e.get("frase_nodo") and bh.plano(e["frase_nodo"]) not in bh.plano((bh.NODES / f"{e['nodo']}.md").read_text(encoding="utf-8")):
            err.append(f"{e['id']}: frase_nodo no está tal cual en el nodo")
        for i in e.get("excluidas", []):
            if i not in ids_s:
                err.append(f"{e['id']}: excluye {i}, que no existe")
        for i, m in e.get("senales", {}).items():
            if i not in ids_s:
                err.append(f"{e['id']}: la señal {i} no existe")
            if m.get("sentido", "refuerza") not in SENTIDOS:
                err.append(f"{e['id']}/{i}: sentido debe ser refuerza, matiza o contradice")
            if m.get("por") not in ("sesión", "reglas"):
                err.append(f"{e['id']}/{i}: por debe ser sesión o reglas")
    for i in d.get("origenes", {}):
        if i not in ids_s:
            err.append(f"origen de una señal que no existe: {i}")
    doc = bh.leer_json(PATRONES, None)
    if doc is None:
        err.append("falta patrones.json: corre patrones.py calcular")
    else:
        for p in doc["patrones"]:
            if p["estado"] == "formado" and (p["n"] < MIN_SENALES or not p["id"]):
                err.append(f"{p['eje']}: formado sin los mínimos")
        if [p["id"] for p in doc["patrones"] if p["id"]] != [p["id"] for p in calcular(dt.date.fromisoformat(doc["fecha"]), doc)["patrones"] if p["id"]]:
            err.append("patrones.json no coincide con ejes.json y senales.json: corre patrones.py calcular")
    if err:
        sys.exit("patrones con problemas:\n- " + "\n- ".join(err))
    f = sum(1 for p in doc["patrones"] if p["estado"] == "formado")
    print(f"ok: {len(d['ejes'])} ejes, {f} patrones formados, "
          f"{sum(1 for p in doc['patrones'] if p['estado'] == 'en_formacion')} en formación")


def cmd_auto(a):
    d = leer_ejes()
    r = auto(a.ids, d)
    guardar_ejes(d)
    for i, es in r.items():
        print(f"{i}: " + (", ".join(es) if es else "sin eje (créale uno con patrones.py eje)"))


def ids_conocidos():
    """Señales del banco, fichas del códice y entradas del archivo social: lo que un eje puede nombrar."""
    ids = {s["id"] for s in bh.senales()}
    for p in (bh.CODICE, bh.SOCIAL):
        if p.exists():
            ids |= set(re.findall(r"(?m)^\| ([FNS]-\d+) \|", p.read_text(encoding="utf-8")))
    return ids


def un_eje(d, eid):
    e = next((e for e in d["ejes"] if e["id"] == eid), None)
    if not e:
        sys.exit(f"no existe el eje {eid}")
    return e


def cmd_asignar(a):
    d = leer_ejes()
    if a.id not in ids_conocidos():
        sys.exit(f"no existe la señal, ficha o entrada {a.id}")
    e = un_eje(d, a.eje)
    e.setdefault("senales", {})[a.id] = {"sentido": a.sentido, "por": "sesión"}
    if a.id in e.get("excluidas", []):
        e["excluidas"].remove(a.id)
    guardar_ejes(d)
    print(f"ok: {a.id} en {a.eje} ({a.sentido}). Corre patrones.py calcular.")


def cmd_quitar(a):
    d = leer_ejes()
    e = un_eje(d, a.eje)
    e.get("senales", {}).pop(a.id, None)
    if not a.id.startswith("B-") and a.id not in e.setdefault("excluidas", []):
        e["excluidas"].append(a.id)   # una ficha o entrada externa se asigna sola por palabras: se excluye para siempre
    guardar_ejes(d)
    print(f"ok: {a.id} fuera de {a.eje}. Corre patrones.py calcular.")


def cmd_origen(a):
    d = leer_ejes()
    d.setdefault("origenes", {})[a.id] = a.origen
    guardar_ejes(d)
    print(f"ok: origen de {a.id} = {a.origen}")


def cmd_eje(a):
    d = leer_ejes()
    if any(e["id"] == a.id for e in d["ejes"]):
        sys.exit(f"ya existe el eje {a.id}")
    d["ejes"].append({"id": a.id, "nodo": a.nodo, "nombre": a.nombre, "afirma": a.afirma,
                      "frase_nodo": a.frase_nodo or "", "palabras": [w.strip() for w in a.palabras.split(",") if w.strip()],
                      "creado": hoy().isoformat(), "senales": {}})
    guardar_ejes(d)
    print(f"ok: eje {a.id}. Asígnale señales con patrones.py asignar y valida con patrones.py check.")


def nombre_por_revisar(e, g):
    """True si el patrón tiene hoy otras señales que las que había cuando se revisó su nombre."""
    return sorted(s["id"] for s in g) != sorted(e.get("nombre_revisado_con") or [])


def cmd_nombre(a):
    d = leer_ejes()
    e = un_eje(d, a.eje)
    doc = calcular()
    p = next((x for x in doc["patrones"] if x["eje"] == a.eje), None)
    actuales = sorted(s["id"] for s in p["senales"]) if p else []
    if not a.motivo.strip():
        sys.exit("falta --motivo: di qué dicen sus señales de hoy")
    if a.mantener:
        if a.nombre or a.afirma:
            sys.exit("usa --mantener o --nombre, no ambos")
    else:
        if not (a.nombre or "").strip():
            sys.exit("falta --nombre (o usa --mantener)")
        if a.afirma and not a.afirma.startswith("Si "):
            sys.exit("--afirma va en condicional: empieza con «Si »")
        e.setdefault("nombres_anteriores", []).append(
            {"nombre": e["nombre"], "afirma": e["afirma"], "hasta": hoy().isoformat(), "con": e.get("nombre_revisado_con", []),
             "motivo": a.motivo.strip()})
        e["nombre"] = a.nombre.strip()
        if a.afirma:
            e["afirma"] = a.afirma.strip()
    e["nombre_revisado_con"], e["nombre_revisado_fecha"] = actuales, hoy().isoformat()
    if a.mantener:
        e["nombre_mantenido_motivo"] = a.motivo.strip()
    guardar_ejes(d)
    escribir(calcular())
    print(f"ok: {a.eje} {'mantiene' if a.mantener else 'se llama ahora'} «{e['nombre']}» (señales: {', '.join(actuales) or 'ninguna'})")


def cmd_revisar(a):
    doc = bh.leer_json(PATRONES, {"patrones": []})
    p = next((p for p in doc["patrones"] if p["id"] == a.id), None)
    if not p or p["estado"] != "formado":
        sys.exit(f"{a.id} no es un patrón formado")
    p["revisado"], p["revisado_fecha"] = True, hoy().isoformat()
    escribir(doc)
    print(f"ok: {a.id} revisado; entra a las respuestas de Mu al regenerar el corpus.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("calcular"); p.add_argument("--hoy"); p.set_defaults(f=cmd_calcular)
    sp.add_parser("listar").set_defaults(f=lambda a: cmd_listar(a))
    sp.add_parser("check").set_defaults(f=cmd_check)
    p = sp.add_parser("auto"); p.add_argument("ids", nargs="+"); p.set_defaults(f=cmd_auto)
    p = sp.add_parser("asignar"); p.add_argument("id"); p.add_argument("eje")
    p.add_argument("--sentido", default="refuerza", choices=SENTIDOS); p.set_defaults(f=cmd_asignar)
    p = sp.add_parser("quitar"); p.add_argument("id"); p.add_argument("eje"); p.set_defaults(f=cmd_quitar)
    p = sp.add_parser("origen"); p.add_argument("id"); p.add_argument("origen"); p.set_defaults(f=cmd_origen)
    p = sp.add_parser("eje")
    for k in ("--id", "--nodo", "--nombre", "--afirma", "--palabras"):
        p.add_argument(k, required=True)
    p.add_argument("--frase-nodo", dest="frase_nodo"); p.set_defaults(f=cmd_eje)
    p = sp.add_parser("revisar"); p.add_argument("id"); p.set_defaults(f=cmd_revisar)
    p = sp.add_parser("nombre"); p.add_argument("eje"); p.add_argument("--nombre"); p.add_argument("--afirma")
    p.add_argument("--mantener", action="store_true"); p.add_argument("--motivo", required=True); p.set_defaults(f=cmd_nombre)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
