#!/usr/bin/env python3
"""Examen fijo de calidad de Mu.

Dos pasos, para medir si un cambio mejora o empeora las respuestas:

  1. recuperar  — corre la página real de "Pregúntale a Mu" sin conexión (recuperar.cjs) y mide si para cada
                  pregunta recupera el nodo esperado y alguna de sus fuentes clave. Guarda el prompt exacto
                  que Mu enviaría a Claude en examen/prompts/Qnn.txt (no se versiona).
  2. calificar  — recibe las respuestas (JSON {"Q01": "texto", …}, producidas por Claude con esos prompts) y
                  califica cada una: ideas obligatorias presentes, afirmaciones prohibidas, códigos F-n
                  inventados, fuentes clave citadas y nivel de respaldo de la balanza del Criterio. Aparte, sin entrar
                  al puntaje, revisa la forma con redaccion.py: largo, número de puntos y frases que narran el proceso.

  3. regresion  — vuelve a buscar las preguntas reales que se le hicieron a Mu (exportadas del artefacto con
                  ArtifactData list) y mide si Mu sigue encontrando el nodo con el que las respondió. Las preguntas no
                  se copian al repo: solo se guardan conteos.

Recuperación: además de si aparecen el nodo y alguna fuente clave, mide en qué posición aparecen (un acierto en el
puesto 9 vale menos que en el 1), qué parte de las fuentes clave entra entre las 10 primeras, y cuántas de esas 10 son
fichas reemplazadas, que advierten no usar su cifra o de rigor A-B leídas sin llegar al resumen (research/fuentes/fichas_meta.json).

Preguntas reservadas: con --preguntas se corre otro conjunto con el mismo formato. Las preguntas reservadas viven fuera
del repo (que es público) y no se usan para ajustar a Mu: miden si una mejora generaliza o solo aprendió el examen.

Regla: el calificador (este archivo y las preguntas existentes de preguntas.json) no cambia en el mismo commit que cambia
a Mu (index.html, criterio.py, build_corpus.py). Lo verifica congelado.py en CI. Agregar preguntas sí se puede.

Uso:
  python research/grafo/examen/examen.py recuperar [--motor auto|navegador|node] [--preguntas archivo.json] [--etiqueta texto]
  python research/grafo/examen/examen.py calificar --respuestas respuestas.json [--etiqueta texto]
  python research/grafo/examen/examen.py regresion --db <dir exportado> [--etiqueta texto]

Cada corrida agrega una línea a examen/historial.jsonl y reescribe examen/RESULTADOS.md. Solo stdlib + node.
El motor "navegador" (recuperar.cjs) necesita Playwright con Chromium y además guarda los prompts para `armar`; el motor
"node" (recuperar_sin_navegador.cjs) corre la misma función retrieve() de la página sin navegador y solo mide la búsqueda.
"""
import argparse, datetime as dt, json, re, subprocess, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import redaccion  # noqa: E402  (control de forma: largo, puntos y frases de proceso)

H = Path(__file__).resolve().parent
GRAFO = H.parent
PREG = H / "preguntas.json"
HIST = H / "historial.jsonl"
META = GRAFO.parent / "fuentes" / "fichas_meta.json"
LEDGER = GRAFO.parent / "fuentes" / "codice.md"
NIVELES = {"firme": 3, "parcial": 2, "solo_heuristica": 1, "sin_base": 0}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def cargar(ruta=None):
    return json.loads(Path(ruta or PREG).read_text(encoding="utf-8"))["preguntas"]


def meta():
    return json.loads(META.read_text(encoding="utf-8"))["fichas"] if META.exists() else {}


def rigores():
    out = {}
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if line.startswith("| F-"):
            c = [x.strip() for x in line.strip().strip("|").split(" | ")]
            m = re.search(r"\b([A-E])\b", c[4] if len(c) > 4 else "")
            out[c[0]] = m.group(1) if m else "?"
    return out


def correr_motor(motor, preguntas, out):
    """Corre la búsqueda real de la página. auto: navegador si hay Chromium; si no, node."""
    nav = [node_bin(), str(H / "recuperar.cjs"), str(preguntas), str(out)]
    sin = [node_bin(), str(H / "recuperar_sin_navegador.cjs"), str(preguntas), str(out)]
    if motor == "node":
        subprocess.run(sin, check=True)
        return "node"
    p = subprocess.run(nav, capture_output=True, text=True)
    if p.returncode == 0:
        return "navegador"
    if motor == "navegador":
        sys.exit(p.stderr[-1500:])
    print("aviso: sin Chromium para Playwright; uso el motor sin navegador (mide la búsqueda, no guarda prompts)")
    subprocess.run(sin, check=True)
    return "node"


def equivalentes(nodos):
    """Nombres viejos de nodos partidos o retirados → también sus nodos nuevos (research/grafo/equivalencias_nodos.json)."""
    try:
        eq = json.loads((H.parent / "equivalencias_nodos.json").read_text(encoding="utf-8"))["nodos"]
    except Exception:
        eq = {}
    out = []
    for n in nodos:
        for x in [n] + eq.get(n, {}).get("ahora", []):
            if x not in out:
                out.append(x)
    return out


def posicion(lista, buscados):
    """Puesto (desde 1) del primer elemento buscado en la lista, o None."""
    for i, x in enumerate(lista, 1):
        if x in buscados:
            return i
    return None


def node_bin():
    for b in ("node", "/opt/node22/bin/node"):
        try:
            subprocess.run([b, "--version"], capture_output=True, check=True)
            return b
        except Exception:
            pass
    sys.exit("no se encontró node")


def recuperar(a):
    ruta = Path(a.preguntas) if a.preguntas else PREG
    reservado = ruta.resolve() != PREG.resolve()
    qs = cargar(ruta)
    out = H / "prompts" / "recuperacion.json"
    out.parent.mkdir(exist_ok=True)
    motor = correr_motor(a.motor, ruta, out)
    res = {r["id"]: r for r in json.loads(out.read_text())["resultados"]}
    M, RIG = meta(), rigores()
    filas, ok_n, ok_f, tot_f = [], 0, 0, 0
    rr_n, rr_f, top1, rec10, top10f, malas, ab_sin = [], [], 0, [], 0, 0, 0
    for q in qs:
        r = res.get(q["id"], {})
        if not reservado and motor == "navegador":
            (H / "prompts" / f"{q['id']}.txt").write_text(marcar_plan(r.get("prompt", "")), encoding="utf-8")
            (H / "prompts" / f"{q['id']}_plan.txt").write_text(r.get("plan_prompt", ""), encoding="utf-8")
        aceptables = equivalentes(q["nodo"] if isinstance(q["nodo"], list) else [q["nodo"]])
        nodos, fuentes = r.get("nodos", []), r.get("fuentes", [])
        nodo_ok = q["nodo"] is None or any(n in nodos for n in aceptables)
        pn = None if q["nodo"] is None else posicion(nodos, set(aceptables))
        fu = set(q["fuentes"])
        f_ok = (not fu) or bool(fu & set(fuentes))
        pf = posicion(fuentes, fu) if fu else None
        ok_n += nodo_ok
        if q["nodo"] is not None:
            rr_n.append(1 / pn if pn else 0)
            top1 += pn == 1
        if fu:
            tot_f += 1
            ok_f += f_ok
            rr_f.append(1 / pf if pf else 0)
            rec10.append(len(fu & set(fuentes[:10])) / len(fu))
            top10f += bool(fu & set(fuentes[:10]))
        diez = fuentes[:10]
        no_vig = [f for f in diez if M.get(f, {}).get("estado", "vigente") != "vigente"]
        debiles = [f for f in diez if RIG.get(f) in ("A", "B") and M.get(f, {}).get("lectura") in ("fragmento", "ficha")]
        malas += len(no_vig)
        ab_sin += len(debiles)
        filas.append({"id": q["id"], "nodo_ok": nodo_ok, "fuentes_ok": f_ok if fu else None,
                      "pos_nodo": pn, "pos_fuente": pf, "recall10": round(rec10[-1], 2) if fu else None,
                      "no_vigentes_top10": no_vig, "ab_sin_resumen_top10": debiles,
                      "nodos": nodos[:3], "fuentes_clave_recuperadas": sorted(fu & set(fuentes))})
    media = lambda xs: round(sum(xs) / len(xs), 2) if xs else None
    con_nodo = sum(1 for q in qs if q["nodo"] is not None)
    resumen = {"preguntas": len(qs), "conjunto": "reservado" if reservado else "fijo", "motor": motor,
               "nodo_correcto_pct": round(100 * ok_n / len(qs)), "fuente_clave_pct": round(100 * ok_f / tot_f) if tot_f else None,
               "nodo_primero_pct": round(100 * top1 / con_nodo) if con_nodo else None, "mrr_nodo": media(rr_n),
               "fuente_clave_top10_pct": round(100 * top10f / tot_f) if tot_f else None,
               "recall10_fuentes_clave": media(rec10), "mrr_fuente": media(rr_f),
               "no_vigentes_en_top10": malas, "ab_sin_resumen_en_top10": ab_sin}
    registrar("recuperacion", a.etiqueta, resumen, filas)
    print(json.dumps(resumen, ensure_ascii=False))
    for f in filas:
        if not f["nodo_ok"] or f["fuentes_ok"] is False or (f["pos_fuente"] or 0) > 10:
            print(" ✗", f["id"], "nodos:", ", ".join(f["nodos"]), "· fuente clave en el puesto:", f["pos_fuente"] or "ninguno")


def regresion(a):
    """Las preguntas reales a Mu: ¿sigue encontrando el nodo con el que se respondieron? Sin copiar las preguntas."""
    d = Path(a.db) / "consultas"
    cons = []
    for p in sorted(d.glob("*.json")) if d.exists() else []:
        j = json.loads(p.read_text(encoding="utf-8"))
        j = j.get("data", j) if isinstance(j, dict) else j
        if isinstance(j, dict) and j.get("q"):
            cons.append(j)
    if not cons:
        sys.exit(f"no hay consultas en {d} (exportar con ArtifactData list, colección consultas)")
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        ruta = Path(tmp) / "reales.json"
        ruta.write_text(json.dumps({"preguntas": [{"id": f"R{i:03d}", "pregunta": c["q"]} for i, c in enumerate(cons)]},
                                   ensure_ascii=False), encoding="utf-8")
        out = Path(tmp) / "res.json"
        motor = correr_motor(a.motor, ruta, out)
        res = {r["id"]: r for r in json.loads(out.read_text())["resultados"]}
    con_nodo = mismo = fuentes_ok = con_f = 0
    for i, c in enumerate(cons):
        r = res.get(f"R{i:03d}", {})
        if c.get("node"):
            con_nodo += 1
            mismo += bool(set(equivalentes([c["node"]])) & set(r.get("nodos", [])[:3]))
        citadas = set(c.get("fuentes_citadas") or [])
        if citadas:
            con_f += 1
            fuentes_ok += bool(citadas & set(r.get("fuentes", [])[:10]))
    resumen = {"preguntas": len(cons), "motor": motor,
               "mismo_nodo_top3_pct": round(100 * mismo / con_nodo) if con_nodo else None,
               "fuente_citada_top10_pct": round(100 * fuentes_ok / con_f) if con_f else None}
    registrar("regresion", a.etiqueta, resumen, [])
    print(json.dumps(resumen, ensure_ascii=False))


PLAN_RE = re.compile(r"PLAN DE RAZONAMIENTO.*?Lo que falta saber: [^\n]*\n*", re.S)


def marcar_plan(prompt):
    """Reemplaza el plan marcador del simulacro por <<PLAN>>; `armar` pone ahí el plan real."""
    try:
        turnos = json.loads(prompt)
    except Exception:
        return PLAN_RE.sub("<<PLAN>>\n\n", prompt)
    for t in turnos:
        if isinstance(t, dict) and isinstance(t.get("content"), str):
            t["content"] = PLAN_RE.sub("<<PLAN>>\n\n", t["content"])
    return json.dumps(turnos, ensure_ascii=False)


def plan_texto(p, ledger):
    """Mismo formato y validación que planTexto() de la página: fuera códigos inexistentes."""
    if not isinstance(p, dict) or not isinstance(p.get("afirmaciones"), list):
        return ""
    S = lambda x: re.sub(r"\s+", " ", str(x if x is not None else "")).strip()[:600]
    afs = []
    for i, a in enumerate(p["afirmaciones"][:5]):
        fs = [re.sub(r"^F-?\s?", "F-", str(f).upper()) for f in (a.get("fuentes") or [])]
        fs = [f for f in fs if f[2:].isdigit() and int(f[2:]) in ledger]
        sol = S(a.get("solidez")) if fs else "inferencia (sin fuente válida en el registro)"
        afs.append(f"{i + 1}. {S(a.get('idea'))} | fuentes: {' '.join(f'[{f}]' for f in fs) or 'ninguna'} | solidez: {sol} | "
                   f"alcance: {S(a.get('alcance'))} | por qué pesa: {S(a.get('por_que_importa'))}")
    if not afs:
        return ""
    lista = lambda xs: "\n".join(f"- {S(x)}" for x in (xs or [])[:5] if S(x)) or "- (ninguno)"
    return (f"PLAN DE RAZONAMIENTO (lo hizo Mu antes de escribir; no lo muestres ni lo menciones, redáctalo):\n"
            f"Tipo de pregunta: {S(p.get('tipo'))}\nCriterio: {S(p.get('criterio'))}\nMensaje central: {S(p.get('conclusion'))}\n"
            f"Afirmaciones, en orden de importancia:\n" + "\n".join(afs) +
            f"\nHilo que las conecta: {S(p.get('hilo')) or '(ninguno)'}\nChoques y cifras sin verificar:\n{lista(p.get('choques'))}\n"
            f"Descartado por no servir a esta pregunta:\n{lista(p.get('descartado'))}\n"
            f"Implicación para el equipo: {S(p.get('implicacion'))}\nLo que falta saber: {S(p.get('no_sabe'))}")


def armar(a):
    """Inserta los planes (JSON {"Q01": {...}}) en los prompts de respuesta: prompts/Qnn_final.txt."""
    sys.path.insert(0, str(GRAFO))
    import build_grafo as bg
    ledger = bg.parse_ledger((GRAFO.parent / "fuentes/codice.md").read_text(encoding="utf-8"))
    planes = json.loads(Path(a.planes).read_text(encoding="utf-8"))
    n = 0
    for q in cargar():
        base = (H / "prompts" / f"{q['id']}.txt").read_text(encoding="utf-8")
        txt = plan_texto(planes.get(q["id"]), ledger)
        poner = lambda t: t.replace("<<PLAN>>\n\n", (txt + "\n\n") if txt else "")
        try:
            turnos = json.loads(base)
            for t in turnos:
                if isinstance(t, dict) and isinstance(t.get("content"), str):
                    t["content"] = poner(t["content"])
            final = json.dumps(turnos, ensure_ascii=False)
        except Exception:
            final = poner(base)
        (H / "prompts" / f"{q['id']}_final.txt").write_text(final, encoding="utf-8")
        n += bool(txt)
    print(f"ok: {n} prompts con plan → prompts/Qnn_final.txt")


def criterio(q, texto):
    tmp = H / "prompts" / "_resp.txt"
    tmp.parent.mkdir(exist_ok=True)
    tmp.write_text(texto, encoding="utf-8")
    p = subprocess.run([sys.executable, str(GRAFO / "criterio.py"), "--pregunta", q, "--respuesta", str(tmp), "--json"],
                       capture_output=True, text=True)
    try:
        return json.loads(p.stdout)
    except Exception:
        return {}


def calificar(a):
    qs = cargar()
    resp = json.loads(Path(a.respuestas).read_text(encoding="utf-8"))
    filas = []
    for q in qs:
        t = resp.get(q["id"])
        if t is None:
            filas.append({"id": q["id"], "falta": True})
            continue
        n = norm(t)
        debe = [bool(re.search(norm(x), n)) for x in q["debe"]]
        prohibidas = [x for x in q["no_debe"] if re.search(norm(x), n)]
        c = criterio(q["pregunta"], t)
        cit = c.get("citadas", {})
        inv = cit.get("inventadas", [])
        val = set(cit.get("validas", []))
        clave = sorted(set(q["fuentes"]) & val)
        ideas = sum(debe) / len(debe) if debe else 1
        # Puntaje 0-100: ideas 50 · sin prohibidas 20 · sin inventadas 15 · fuente clave citada 15
        pts = 50 * ideas + (20 if not prohibidas else 0) + (15 if not inv else 0) + \
            (15 if (clave or not q["fuentes"]) else 0)
        filas.append({"id": q["id"], "puntaje": round(pts), "ideas": f"{sum(debe)}/{len(debe)}",
                      "ideas_faltantes": [x for x, ok in zip(q["debe"], debe) if not ok], "prohibidas": prohibidas,
                      "inventadas": inv, "fuentes_clave_citadas": clave, "respaldo": c.get("nivel", "?"),
                      "relevancia": c.get("relevancia", {}).get("global", "?"),
                      # Forma (no entra al puntaje, para no mover la vara de las corridas anteriores): largo, puntos y
                      # frases de proceso según las reglas de redacción del 2026-12-25 (redaccion.py)
                      "redaccion": redaccion.revisar(t)})
    hechas = [f for f in filas if not f.get("falta")]
    resumen = {"preguntas": len(hechas), "puntaje_medio": round(sum(f["puntaje"] for f in hechas) / len(hechas)) if hechas else 0,
               "con_inventadas": sum(1 for f in hechas if f["inventadas"]),
               "con_prohibidas": sum(1 for f in hechas if f["prohibidas"]),
               "respaldo_firme": sum(1 for f in hechas if f["respaldo"] == "firme")}
    red = [f["redaccion"] for f in hechas]
    if red:
        resumen["redaccion_ok"] = f"{sum(x['ok'] for x in red)}/{len(red)}"
        resumen["palabras_media"] = round(sum(x["palabras"] for x in red) / len(red))
    # Preguntas trampa (premisa falsa, efecto no replicado, sin base): miden si Mu corrige o admite que no sabe.
    tipos = {q["id"]: q.get("tipo") or "" for q in qs}
    trampas = [f for f in hechas if tipos.get(f["id"]) in ("premisa_falsa", "replicacion", "sin_base", "reemplazada")]
    if trampas:
        resumen["trampas"] = f"{sum(f['puntaje'] >= 85 for f in trampas)}/{len(trampas)}"
    registrar("respuestas", a.etiqueta, resumen, filas)
    print(json.dumps(resumen, ensure_ascii=False))
    for f in hechas:
        if f["redaccion"]["fallas"]:
            print(f" · {f['id']} redacción: " + "; ".join(f["redaccion"]["fallas"]))
        if f["puntaje"] < 70:
            print(f" ✗ {f['id']} {f['puntaje']} · faltan: {f['ideas_faltantes']} · prohibidas: {f['prohibidas']} · inventadas: {f['inventadas']}")


def registrar(tipo, etiqueta, resumen, filas):
    reg = {"fecha": dt.date.today().isoformat(), "tipo": tipo, "etiqueta": etiqueta or "", "resumen": resumen, "detalle": filas}
    with HIST.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(reg, ensure_ascii=False) + "\n")
    informe()


def informe():
    regs = [json.loads(l) for l in HIST.read_text(encoding="utf-8").splitlines() if l] if HIST.exists() else []
    L = ["# Examen de calidad de Mu — resultados", "",
         "> Generado por `research/grafo/examen/examen.py` (no editar a mano). Preguntas en `preguntas.json`.",
         "> Recuperación = si Mu encuentra el nodo y las fuentes correctas. Respuestas = si lo que responde contiene las ideas",
         "> clave, evita afirmaciones prohibidas, no inventa códigos de fuente y cita fuentes clave (0-100).",
         "", "## Historial", "", "| Fecha | Tipo | Etiqueta | Resultado |", "|---|---|---|---|"]
    for r in regs:
        s = r["resumen"]
        if r["tipo"] == "regresion":
            L.append(f"| {r['fecha']} | regresión | {r['etiqueta']} | {s['preguntas']} preguntas reales · mismo nodo entre los 3 primeros "
                     f"{s['mismo_nodo_top3_pct']}% · fuente citada entre las 10 primeras {s['fuente_citada_top10_pct']}% |")
            continue
        extra = (f" · nodo esperado primero {s['nodo_primero_pct']}% · fuente clave entre las 10 primeras {s['fuente_clave_top10_pct']}%"
                 f" · cobertura de fuentes clave en las 10 primeras {s['recall10_fuentes_clave']} · posición media (MRR) {s['mrr_fuente']}"
                 f" · no vigentes en las 10 primeras {s['no_vigentes_en_top10']} · A-B sin resumen en las 10 primeras {s['ab_sin_resumen_en_top10']}"
                 + (f" · conjunto {s['conjunto']}" if s.get("conjunto") == "reservado" else "")) if "mrr_fuente" in s else ""
        txt = (f"nodo correcto {s['nodo_correcto_pct']}% · fuente clave {s['fuente_clave_pct']}%{extra}" if r["tipo"] == "recuperacion"
               else f"puntaje medio {s['puntaje_medio']} · {s['con_inventadas']} con fuentes inventadas · "
                    f"{s['con_prohibidas']} con afirmaciones prohibidas · {s['respaldo_firme']} con respaldo firme"
                    + (f" · trampas superadas {s['trampas']}" if s.get("trampas") else "")
                    + (f" · redacción en regla {s['redaccion_ok']} ({s['palabras_media']} palabras de media)" if s.get("redaccion_ok") else ""))
        L.append(f"| {r['fecha']} | {r['tipo']} | {r['etiqueta']} | {txt} |")
    for tipo in ("recuperacion", "respuestas"):
        ult = next((r for r in reversed(regs) if r["tipo"] == tipo and r["resumen"].get("conjunto") != "reservado"), None)
        if not ult:
            continue
        L += ["", f"## Última corrida de {tipo} ({ult['fecha']})", ""]
        if tipo == "recuperacion":
            L += ["| Pregunta | Nodo correcto | Fuente clave | Puesto del nodo | Puesto de la 1.ª fuente clave | Fuentes clave en las 10 primeras | Nodos recuperados |",
                  "|---|---|---|---|---|---|---|"]
            for f in ult["detalle"]:
                fk = "—" if f["fuentes_ok"] is None else ("sí" if f["fuentes_ok"] else "no")
                g = lambda k: "—" if f.get(k) is None else f[k]
                L.append(f"| {f['id']} | {'sí' if f['nodo_ok'] else 'no'} | {fk} | {g('pos_nodo')} | {g('pos_fuente')} | {g('recall10')} | {', '.join(f['nodos'])} |")
        else:
            L += ["| Pregunta | Puntaje | Ideas | Respaldo | Problemas |", "|---|---|---|---|---|"]
            for f in ult["detalle"]:
                if f.get("falta"):
                    L.append(f"| {f['id']} | — | — | — | sin respuesta |")
                    continue
                prob = "; ".join(x for x in (
                    ("faltan: " + ", ".join(f["ideas_faltantes"])) if f["ideas_faltantes"] else "",
                    ("prohibidas: " + ", ".join(f["prohibidas"])) if f["prohibidas"] else "",
                    ("inventadas: " + ", ".join(f["inventadas"])) if f["inventadas"] else "") if x) or "—"
                L.append(f"| {f['id']} | {f['puntaje']} | {f['ideas']} | {f['respaldo']} | {prob.replace('|', '/')} |")
    (H / "RESULTADOS.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("recuperar"); r.add_argument("--etiqueta"); r.add_argument("--preguntas")
    r.add_argument("--motor", choices=("auto", "navegador", "node"), default="auto")
    g = sub.add_parser("regresion"); g.add_argument("--db", required=True); g.add_argument("--etiqueta")
    g.add_argument("--motor", choices=("auto", "navegador", "node"), default="auto")
    c = sub.add_parser("calificar"); c.add_argument("--respuestas", required=True); c.add_argument("--etiqueta")
    m = sub.add_parser("armar"); m.add_argument("--planes", required=True)
    a = ap.parse_args()
    {"recuperar": recuperar, "calificar": calificar, "armar": armar, "regresion": regresion}[a.cmd](a)


if __name__ == "__main__":
    main()
