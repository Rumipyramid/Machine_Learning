#!/usr/bin/env python3
"""Black Horse: busca señales recientes sobre los temas más consultados en Mu.

Corre cada 2 días como rutina programada (instrucciones en research/black_horse/PROMPT_RUTINA.md).
Una señal es un hecho publicado en los últimos 60 días, con fuente, fecha, solidez, tema y nodo de Mu.
Vive en research/black_horse/senales.json (IDs B-n) y se ve en SENALES.md. No escribe en el registro de
fuentes (research/fuentes/codice.md), ni en los nodos, ni en los archivos de El Lobo: Mu la lee como
"señal reciente" en el corpus, y una señal nunca cuenta como respaldo en el Criterio.

Solo stdlib.

  temas [--db DIR] [--n 5]   ordena los temas de Mu por consultas (las de los últimos 60 días pesan doble)
                             y guarda temas.json. Sin --db usa la foto research/garaje/backlog_temas.md.
  turno [--k 3]              los temas que tocan hoy: de los 5 principales, los buscados hace más tiempo
  senal --json <archivo|->   guarda una señal (objeto) y le da el siguiente B-n
  buscado TEMA_ID            marca el tema como buscado hoy, haya encontrado o no
  resumen [--desde FECHA]    señales guardadas desde una fecha (por defecto, hoy) y si vale avisar
  guardia                    corre la búsqueda del examen sin dejar rastro; si Mu encuentra peor que en la
                             última corrida registrada, saca de Mu las señales de hoy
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
NODES = RAIZ / "research" / "_nodes"
BACKLOG = RAIZ / "research" / "garaje" / "backlog_temas.md"
SOCIAL = RAIZ / "research" / "fuentes" / "registro_social.md"
EXAMEN = RAIZ / "research" / "grafo" / "examen"

VENTANA = 60          # días: una señal más vieja no entra, y sale de Mu al cumplirlos
MAX_DIA = 5           # señales guardadas por día, como máximo
PRINCIPALES = 5       # temas que vigila
SOLIDEZ = {
    "oficial": "🏛️ oficial (regulador, gobierno, reporte o comunicado de la propia empresa)",
    "metodo": "📊 con método (estudio, encuesta o informe con datos y método declarados)",
    "prensa": "📰 prensa (medio periodístico o especializado que informa el hecho)",
    "social": "💬 social (redes, foros o comentarios; nunca es respaldo)",
}
CAMPOS = ("tema_id", "nodo", "que", "quien", "fecha_publicacion", "enlace", "solidez", "que_cambia")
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


def nodo_probable(tema_id, textos):
    """El nodo que más usa las palabras raras del nombre del tema (raíz de 5 letras, peso tf-idf)."""
    raices = {w[:5] for w in palabras(tema_id)}
    n = len(textos)
    tf = {r: {s: len(re.findall(r"\b" + r, t.lower())) for s, t in textos.items()} for r in raices}
    mejor, pmejor = "", 0.0
    for stem in textos:
        p = 0.0
        for r in raices:
            df = sum(1 for v in tf[r].values() if v)
            if tf[r][stem] and df <= n / 2:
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
                                 "nodos": Counter()})
        f["consultas"] += 1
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


def cmd_temas(a):
    filas, origen = desde_db(a.db) if a.db else desde_backlog()
    if not filas:
        sys.exit("no hay temas: exporta la base del artefacto (colecciones consultas y temas) o regenera el backlog")
    textos = nodos()
    for f in filas:
        f["puntaje"] = f["consultas"] + (f["recientes"] or 0)
        nod = [n for n, _ in f["nodos"].most_common() if n in textos]
        f["nodo"] = nod[0] if nod else nodo_probable(f["tema_id"], textos)
        f["nodo_por"] = "consultas" if nod else "palabras del tema"
        del f["nodos"]
    # Solo conteos y nombres de tema: las preguntas no se copian al repo (puede ser público).
    filas.sort(key=lambda f: (-f["puntaje"], -f["consultas"], f["tema_id"]))
    top = filas[:a.n]
    guardar_json(TEMAS, {"fecha": hoy().isoformat(), "origen": origen, "temas": top})
    print(f"ok: {len(top)} temas principales ({origen})")
    for i, f in enumerate(top, 1):
        rec = "sin fechas en la foto" if f["recientes"] is None else f"{f['recientes']} en {VENTANA} días"
        print(f"  {i}. {f['tema']} · {f['consultas']} consultas ({rec}) · nodo {f['nodo']}"
              f" (por {f['nodo_por']})")


def cmd_turno(a):
    t = leer_json(TEMAS, {})
    if not t.get("temas"):
        sys.exit("primero corre: black_horse.py temas")
    est = leer_json(ESTADO, {}).get("buscado", {})
    orden = sorted(t["temas"], key=lambda f: (est.get(f["tema_id"], ""), -f["puntaje"]))[:a.k]
    vigentes = [s for s in senales() if s["fecha_publicacion"] >= (hoy() - dt.timedelta(days=VENTANA)).isoformat()]
    print(f"Temas de hoy (de los {len(t['temas'])} principales, según {t['origen']}):")
    for f in orden:
        ya = [s for s in vigentes if s["tema_id"] == f["tema_id"]]
        print(f"\n- {f['tema']} ({f['tema_id']}) · nodo {f['nodo']} · última búsqueda {est.get(f['tema_id'], 'nunca')}")
        for s in ya:
            print(f"    ya guardada: {s['id']} {s['fecha_publicacion']} · {s['que'][:110]} · {s['enlace']}")
    print(f"\nBusca lo publicado desde {(hoy() - dt.timedelta(days=VENTANA)).isoformat()}. Un día sin señales es válido.")


# ---------- señales ----------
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
        err.append("una señal social necesita su S-n en el registro social (registro_social.py agregar)")
    if s.get("registro") and not re.match(r"^(S|F)-\d+$", s["registro"]):
        err.append("registro debe ser S-n o F-n")
    otras = [x for x in todas if x.get("id") != s.get("id")]
    if any(x["enlace"] == s["enlace"] for x in otras):
        err.append("ese enlace ya está guardado como señal")
    return err


def cmd_senal(a):
    raw = sys.stdin.read() if a.json == "-" else Path(a.json).read_text(encoding="utf-8")
    s = json.loads(raw)
    todas = senales()
    s = {k: (v.strip() if isinstance(v, str) else v) for k, v in s.items()}
    s["encontrada"] = hoy().isoformat()
    if TEMAS.exists() and s.get("tema_id") not in {f["tema_id"] for f in leer_json(TEMAS, {}).get("temas", [])}:
        sys.exit("ese tema no está entre los temas principales de temas.json")
    if sum(1 for x in todas if x["encontrada"] == s["encontrada"]) >= MAX_DIA:
        sys.exit(f"ya hay {MAX_DIA} señales hoy: guarda solo las que más cambian algo")
    err = validar(s, todas)
    if err:
        sys.exit("no se guardó: " + "; ".join(err))
    n = max([int(x["id"][2:]) for x in todas] + [0]) + 1
    s = {"id": f"B-{n}", **{k: s[k] for k in CAMPOS}, "registro": s.get("registro", ""),
         "al_codice": bool(s.get("al_codice")) and s["solidez"] in ("oficial", "metodo"),
         "encontrada": s["encontrada"], "en_mu": True}
    todas.append(s)
    guardar_json(SENALES, todas)
    escribir_md()
    print(f"ok: {s['id']} · {s['tema_id']} · {SOLIDEZ[s['solidez']].split(' (')[0]}")


def cmd_buscado(a):
    est = leer_json(ESTADO, {})
    est.setdefault("buscado", {})[a.tema_id] = hoy().isoformat()
    est["ultima_corrida"] = hoy().isoformat()
    guardar_json(ESTADO, est)
    print(f"ok: {a.tema_id} buscado el {hoy().isoformat()}")


def cmd_resumen(a):
    desde = a.desde or hoy().isoformat()
    nuevas = [s for s in senales() if s["encontrada"] >= desde]
    fuertes = [s for s in nuevas if s["solidez"] in ("oficial", "metodo", "prensa")]
    print(f"{len(nuevas)} señales desde {desde} ({len(fuertes)} con fuente oficial, con método o de prensa)")
    for s in nuevas:
        print(f"- {s['id']} [{s['solidez']}] {s['tema_id']} · {s['fecha_publicacion']} · {s['quien']}: {s['que']}"
              f" → {s['que_cambia']}" + ("" if s["en_mu"] else " (fuera de Mu por la guardia)"))
    print("avisar: " + ("sí" if fuertes else "no (nada que cambie una decisión)"))


def para_mu(hasta=None):
    """Señales que Mu lee: de los últimos 60 días y no retiradas por la guardia."""
    lim = ((hasta or hoy()) - dt.timedelta(days=VENTANA)).isoformat()
    return [s for s in senales() if s.get("en_mu", True) and s["fecha_publicacion"] >= lim]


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
        if s["encontrada"] == hoy().isoformat() and s.get("en_mu", True):
            s["en_mu"], n = False, n + 1
    guardar_json(SENALES, todas)
    escribir_md()
    subprocess.run([sys.executable, str(RAIZ / "research/grafo/preguntar/build_corpus.py")], capture_output=True)
    print(f"FALLA: {razon}. Saqué de Mu las {n} señales de hoy; quedan guardadas en senales.json.")
    sys.exit(1)


def cmd_check(a):
    todas = senales()
    err, ids = [], set()
    for s in todas:
        if not re.match(r"^B-\d+$", s.get("id", "")) or s["id"] in ids:
            err.append(f"id repetido o mal formado: {s.get('id')}")
        ids.add(s.get("id"))
        err += [f"{s.get('id')}: {e}" for e in validar(s, todas, nuevo=False)]
    if err:
        sys.exit("señales de Black Horse con problemas:\n- " + "\n- ".join(err))
    print(f"ok: {len(todas)} señales de Black Horse, {len(para_mu())} visibles en Mu")


# ---------- vista legible ----------
def celda(x):
    return str(x).replace("|", "/").replace("\n", " ")


def escribir_md():
    todas = sorted(senales(), key=lambda s: (s["encontrada"], s["id"]), reverse=True)
    est = leer_json(ESTADO, {})
    filas = "\n".join(
        f"| {s['id']} | {s['fecha_publicacion']} | {s['encontrada']} | {celda(s['tema_id'])} | {s['nodo']} | "
        f"{celda(s['que'])} | {celda(s['quien'])} | {SOLIDEZ[s['solidez']].split(' (')[0]} | {s.get('registro') or '—'} | "
        f"{celda(s['que_cambia'])} | [enlace]({s['enlace']}) | {'sí' if s.get('en_mu', True) else 'no'} |"
        for s in todas)
    SENALES_MD.write_text(f"""# 🐎 Black Horse: señales recientes sobre lo más consultado en Mu

> Generado por `python research/black_horse/black_horse.py md`; no editarlo a mano (la fuente es `senales.json`).
> Una señal es un hecho publicado en los últimos {VENTANA} días sobre uno de los temas más consultados en Mu. Mu la lee
> como "señal reciente" mientras tenga menos de {VENTANA} días y **nunca cuenta como respaldo** en el Criterio. Las de
> solidez oficial o con método marcadas para el registro de fuentes esperan que `cronista` las registre.

**Solidez:** {" · ".join(v.split(" (")[0] + " " + k for k, v in SOLIDEZ.items())}

| ID | Publicada | Encontrada | Tema | Nodo | Qué pasó | Quién lo dice | Solidez | Registro | Qué cambia | Fuente | En Mu |
|---|---|---|---|---|---|---|---|---|---|---|---|
{filas}

*Última corrida: {est.get('ultima_corrida', 'ninguna')} · {len(todas)} señales guardadas · {len(para_mu())} visibles en Mu.*
""", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("temas"); p.add_argument("--db"); p.add_argument("--n", type=int, default=PRINCIPALES)
    p.set_defaults(f=cmd_temas)
    p = sp.add_parser("turno"); p.add_argument("--k", type=int, default=3); p.set_defaults(f=cmd_turno)
    p = sp.add_parser("senal"); p.add_argument("--json", required=True); p.set_defaults(f=cmd_senal)
    p = sp.add_parser("buscado"); p.add_argument("tema_id"); p.set_defaults(f=cmd_buscado)
    p = sp.add_parser("resumen"); p.add_argument("--desde"); p.set_defaults(f=cmd_resumen)
    sp.add_parser("guardia").set_defaults(f=cmd_guardia)
    sp.add_parser("check").set_defaults(f=cmd_check)
    sp.add_parser("md").set_defaults(f=lambda a: (escribir_md(), print("ok: SENALES.md")))
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
