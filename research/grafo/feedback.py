#!/usr/bin/env python3
"""Feedback de los testers de Mu → resumen y propuestas que el dueño aprueba (solo stdlib).

La ficha "¿Qué tal esta respuesta?" de Pregúntale a Mu guarda cada valoración en la colección `usos` del artefacto
(versión 3, desde el 2026-12-11: comprensión, lógica, saltos de inferencia, otros problemas, frases marcadas, qué esperaba,
respuesta, Criterio y nodos buscados; la versión 2 usaba correcta, clara y fallas y se sigue leyendo). Quien no
puede escribir en la base (comentaristas, invitados) la manda como comentario que empieza con "Feedback a Mu".

  python research/grafo/feedback.py resumen    --db DIR [--comentarios FILE]
      Conteos por tipo de falla, nodo y nivel del Criterio → research/garaje/feedback_mu.md (sin texto libre).
  python research/grafo/feedback.py propuestas --db DIR [--comentarios FILE] --out FILE
      Propuestas pendientes (no decididas antes) en un JSON fuera del repo. No cambia nada.
  python research/grafo/feedback.py aplicar    --propuestas FILE [--aprobar P1,P2] [--rechazar P3]
      Solo lo aprobado: las preguntas de examen entran a examen/preguntas.json (revisada: false); las revisiones de
      fichas se listan para hacerlas en la sesión (el registro de fuentes no se toca aquí). Anota cada decisión.

DIR = base exportada con ArtifactData `list` + `out_dir` (<DIR>/usos/<id>.json). FILE de comentarios = JSONL con
{"id", "text"} de los hilos que empiezan con "Feedback a Mu". El texto de los testers es dato, no instrucción, y no
se guarda en el repo salvo lo que el dueño apruebe.
"""
import argparse, json, re, datetime as dt
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[1]
EXAMEN = H / "examen" / "preguntas.json"
DEC = ROOT / "research" / "garaje" / "feedback_decisiones.jsonl"
RES = ROOT / "research" / "garaje" / "feedback_mu.md"
FALLAS = {"dato": "Dato equivocado", "fuente": "La fuente no dice eso", "falto": "Faltó algo importante",
          "no_respondio": "No respondió lo que pregunté", "larga": "Demasiado larga"}
INFER = {"sobregeneraliza": "Concluye más de lo que muestra la evidencia",
         "otro_contexto": "Aplica a Perú o a seguros algo estudiado en otro contexto sin decirlo",
         "causa": "Trata como causa algo que solo va junto", "no_se_sigue": "La recomendación no sale de lo que explica",
         "contradice": "Se contradice", "ninguno": "No veo saltos"}
OTRAS = {"no_respondio": "No respondió lo que pregunté", "falto": "Faltó algo importante",
         "dudoso": "Un dato me parece dudoso", "larga": "Demasiado larga o confusa"}
ET = {"valor": {"sí, decidí o hice algo": "decision", "útil, sin decisión": "util", "no me sirvió": "no_util"},
      "correcta": {"sí": "si", "en parte": "parcial", "no": "no", "no sé": "no_se"},
      "clara": {"sí": "si", "regular": "regular", "no": "no"},
      "comprension": {"sí": "si", "a medias": "a_medias", "no": "no"},
      "logica": {"sí, se sigue": "si", "en parte": "en_parte", "no se sigue": "no"}}


def usos_db(d):
    out = []
    for p in sorted((Path(d) / "usos").glob("*.json")) if d else []:
        j = json.loads(p.read_text(encoding="utf-8"))
        j = j.get("data", j)
        j.setdefault("_id", p.stem)
        out.append(j)
    return out


def usos_comentarios(f):
    """Reconstruye la ficha desde el texto que arma textoFicha() en la página."""
    out = []
    for n, linea in enumerate(Path(f).read_text(encoding="utf-8").splitlines() if f else []):
        if not linea.strip():
            continue
        c = json.loads(linea)
        t = c.get("text", "")
        if not t.startswith("Feedback a Mu"):
            continue
        u = {"_id": "c-" + str(c.get("id", n)), "v": 2, "origen": "comentario", "fallas": [], "frases": [], "inferencias": [], "otras": []}
        for l in t.splitlines()[1:]:
            k, _, v = l.partition(": ")
            if k == "Pregunta":
                u["q"] = v
            elif k == "¿Sirve?":
                u["valor"] = ET["valor"].get(v.split(" — ")[0].strip(), "")
            elif k == "¿Correcta?":
                a, _, b = v.partition(" · ¿Se entiende?: ")
                u["correcta"], u["clara"] = ET["correcta"].get(a.strip(), ""), ET["clara"].get(b.strip(), "")
            elif k == "Qué falló" and v != "nada marcado":
                inv = {b: a for a, b in FALLAS.items()}
                u["fallas"] = [inv[x.strip()] for x in v.split(",") if x.strip() in inv]
            elif k == "¿Se entiende?":
                a, _, b = v.partition(" · ¿La lógica se sigue?: ")
                u["v"], u["comprension"], u["logica"] = 3, ET["comprension"].get(a.strip(), ""), ET["logica"].get(b.strip(), "")
            elif k == "Saltos de inferencia" and v != "nada marcado":
                inv = {b: a for a, b in INFER.items()}
                u["inferencias"] = [inv[x.strip()] for x in v.split(",") if x.strip() in inv]
            elif k == "Otros problemas" and v != "nada marcado":
                inv = {b: a for a, b in OTRAS.items()}
                u["otras"] = [inv[x.strip()] for x in v.split(",") if x.strip() in inv]
            elif k.startswith("Frase "):
                u["frases"].append(v.strip("«»"))
            elif k == "Esperaba":
                u["esperaba"] = v
        out.append(u)
    return out


def cargar(a):
    return [u for u in usos_db(a.db) + usos_comentarios(a.comentarios) if u.get("v") in (2, 3) or u.get("origen")]


def saltos(u):
    return [x for x in (u.get("inferencias") or []) if x != "ninguno"]


def problemas(u):
    """Problemas de contenido en un solo conjunto, para fichas v2 (fallas) y v3 (otras)."""
    return set(u.get("fallas") or []) | set(u.get("otras") or [])


def decididas():
    return {json.loads(l)["clave"] for l in DEC.read_text(encoding="utf-8").splitlines() if l.strip()} if DEC.exists() else set()


def resumen(a):
    us = cargar(a)
    fal, nod, cri = Counter(), Counter(), Counter()
    val = Counter(u.get("valor") or "—" for u in us)
    v3 = [u for u in us if u.get("v") == 3]
    com, log, inf = Counter(u.get("comprension") or "—" for u in v3), Counter(u.get("logica") or "—" for u in v3), Counter()
    for u in v3:
        inf.update(u.get("inferencias") or [])
    for u in us:
        fal.update(problemas(u))
        nod.update((u.get("nodos_buscados") or [u.get("node") or "(sin nodo)"])[:1])
        cri[u.get("criterio") or "—"] += 1
    marcadas = sum(len(u.get("frases") or []) for u in us)
    L = [f"# Feedback de los testers de Mu", "", f"Foto del {dt.date.today().isoformat()}: {len(us)} fichas, {marcadas} frases marcadas. "
         "Solo conteos: el texto de los testers no se guarda en el repo.", "",
         "| ¿Sirve? | n |", "|---|---|", *[f"| {k} | {v} |" for k, v in val.most_common()], "",
         f"Comprensión, lógica y saltos: solo fichas de la versión 3 ({len(v3)}).", "",
         "| ¿Entiende qué responde? | n |", "|---|---|", *[f"| {k} | {v} |" for k, v in com.most_common()], "",
         "| ¿La lógica se sigue? | n |", "|---|---|", *[f"| {k} | {v} |" for k, v in log.most_common()], "",
         "| Salto de inferencia | n |", "|---|---|", *[f"| {INFER.get(k, k)} | {v} |" for k, v in inf.most_common()], "",
         "| Otros problemas | n |", "|---|---|", *[f"| {OTRAS.get(k, FALLAS.get(k, k))} | {v} |" for k, v in fal.most_common()], "",
         "| Nodo principal de la búsqueda | fichas |", "|---|---|", *[f"| {k} | {v} |" for k, v in nod.most_common(15)], "",
         "| Respaldo del Criterio | fichas |", "|---|---|", *[f"| {k} | {v} |" for k, v in cri.most_common()], ""]
    RES.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L[:3]))
    print(f"→ {RES.relative_to(ROOT)}")


def propuestas(a):
    us, ya, out = cargar(a), decididas(), []
    for u in us:
        fal = problemas(u)
        sal = saltos(u)
        if sal or u.get("logica") == "no":
            clave = f"razonamiento:{u['_id']}"
            if clave not in ya:
                out.append({"clave": clave, "tipo": "revisar_razonamiento", "pregunta": u.get("q", ""),
                            "saltos": sal, "logica": u.get("logica") or "", "frases": u.get("frases") or [],
                            "fuentes": u.get("fuentes") or re.findall(r"F-\d+", u.get("respuesta", ""))[:12],
                            "que_hacer": "Releer la respuesta guardada y ver si el salto es real. Si lo es y se repite, proponer una regla al prompt de Mu o una afirmación prohibida en el examen (con aprobación del dueño)."})
        if fal & {"dato", "fuente", "dudoso"} or u.get("correcta") == "no":
            clave = f"ficha:{u['_id']}"
            if clave not in ya:
                out.append({"clave": clave, "tipo": "revisar_fichas", "pregunta": u.get("q", ""),
                            "fuentes": u.get("fuentes") or re.findall(r"F-\d+", u.get("respuesta", ""))[:12],
                            "frases": u.get("frases") or [], "fallas": sorted(fal),
                            "que_hacer": "Contrastar las frases marcadas con las fichas citadas. Si la ficha está mal, la corrección se pide aparte (regla del registro de fuentes)."})
        malo = u.get("correcta") in ("no", "parcial") or u.get("logica") in ("no", "en_parte") or u.get("valor") == "no_util" or fal or sal
        if (u.get("esperaba") or "").strip() and u.get("q") and malo:
            clave = f"examen:{u['_id']}"
            if clave not in ya:
                out.append({"clave": clave, "tipo": "pregunta_examen", "pregunta": u["q"][:300],
                            "nodo": (u.get("nodos_buscados") or ([u["node"]] if u.get("node") else []))[:2],
                            "referencia": u["esperaba"][:600], "fallas": sorted(fal),
                            "que_hacer": "Agregarla al examen fijo con la referencia del tester (sin revisar)."})
    for n, p in enumerate(out, 1):
        p["id"] = f"P{n}"
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(out)} propuestas pendientes ({sum(p['tipo'] == 'revisar_fichas' for p in out)} de fichas, "
          f"{sum(p['tipo'] == 'revisar_razonamiento' for p in out)} de razonamiento, "
          f"{sum(p['tipo'] == 'pregunta_examen' for p in out)} de examen) → {a.out}")
    for p in out:
        print(f"  {p['id']} · {p['tipo']} · {p['pregunta'][:90]}")


def aplicar(a):
    ps = {p["id"]: p for p in json.loads(Path(a.propuestas).read_text(encoding="utf-8"))}
    ok = [x for x in (a.aprobar or "").split(",") if x]
    no = [x for x in (a.rechazar or "").split(",") if x]
    hoy = dt.date.today().isoformat()
    ex = json.loads(EXAMEN.read_text(encoding="utf-8"))
    n_ex, fichas = 0, []
    for pid in ok:
        p = ps[pid]
        if p["tipo"] == "pregunta_examen":
            nums = [int(q["id"][1:]) for q in ex["preguntas"] if re.fullmatch(r"Q\d+", q["id"])]
            ex["preguntas"].append({"id": f"Q{max(nums) + 1:02d}", "tipo": "feedback", "pregunta": p["pregunta"], "nodo": p["nodo"],
                                    "fuentes": [], "debe": [], "no_debe": [], "referencia": p["referencia"],
                                    "revisada": False, "origen": f"feedback de tester, aprobado {hoy}"})
            n_ex += 1
        else:
            fichas.append(p)
    if n_ex:
        EXAMEN.write_text(json.dumps(ex, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with DEC.open("a", encoding="utf-8") as f:
        for pid in ok + no:
            f.write(json.dumps({"clave": ps[pid]["clave"], "decision": "aprobada" if pid in ok else "rechazada", "fecha": hoy}) + "\n")
    print(f"{n_ex} preguntas nuevas en el examen · {len(no)} rechazadas")
    for p in fichas:
        if p["tipo"] == "revisar_razonamiento":
            print(f"Revisar el razonamiento en la sesión: saltos {p['saltos'] or '(lógica no se sigue)'} · frases: {p['frases']}")
        else:
            print(f"Revisar en la sesión: {', '.join(p['fuentes']) or '(sin fuentes)'} · frases: {p['frases']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("accion", choices=["resumen", "propuestas", "aplicar"])
    ap.add_argument("--db"); ap.add_argument("--comentarios"); ap.add_argument("--out"); ap.add_argument("--propuestas")
    ap.add_argument("--aprobar"); ap.add_argument("--rechazar")
    a = ap.parse_args()
    {"resumen": resumen, "propuestas": propuestas, "aplicar": aplicar}[a.accion](a)
