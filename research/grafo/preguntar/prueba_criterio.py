#!/usr/bin/env python3
"""Prueba del Criterio de Mu: que la balanza de la página (index.html) y la de criterio.py lleguen a lo mismo,
que una respuesta que cita una fuente reemplazada o una cifra que no debe usarse nunca salga firme, y que el mismo
estudio registrado dos veces cuente una sola vez.

Casos: la respuesta de referencia de cada pregunta del examen, citando sus fuentes clave, y la misma respuesta
con una fuente marcada como no vigente agregada. Además, por cada estudio registrado dos veces, una respuesta que
cita las dos fichas: deben contar como una. Necesita Node y el corpus (build_corpus.py).
Uso: python research/grafo/preguntar/prueba_criterio.py   (sale con 1 si algo no coincide)
"""
import json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import criterio  # noqa: E402

LISTAS = ("ab", "no_vigentes", "poco_leidas", "preprints", "vencidas", "repetidas", "validas")


def casos():
    qs = json.loads((HERE.parent / "examen" / "preguntas.json").read_text(encoding="utf-8"))["preguntas"]
    meta = json.loads((HERE.parents[1] / "fuentes" / "fichas_meta.json").read_text(encoding="utf-8"))["fichas"]
    malas = sorted(k for k, v in meta.items() if v.get("estado") != "vigente")
    out = []
    for i, q in enumerate(qs):
        base = f"{q['referencia']} Fuentes: {', '.join(q['fuentes'])}."
        out.append({"id": q["id"], "pregunta": q["pregunta"], "respuesta": base, "con_mala": False})
        mala = malas[i % len(malas)]
        out.append({"id": f"{q['id']}+{mala}", "pregunta": q["pregunta"],
                    "respuesta": f"{q['referencia']} Fuentes: {', '.join(q['fuentes'] + [mala])}.", "con_mala": True})
    for dup, canon in sorted((k, v["duplicado_de"]) for k, v in meta.items() if v.get("duplicado_de")):
        q = qs[int(dup[2:]) % len(qs)]
        out.append({"id": f"dup:{canon}+{dup}", "pregunta": q["pregunta"], "dup": dup,
                    "respuesta": f"{q['referencia']} Fuentes: {canon}, {dup}.", "con_mala": False})
    return out


def main():
    cs = casos()
    with tempfile.TemporaryDirectory() as d:
        ent, sal = Path(d) / "casos.json", Path(d) / "js.json"
        ent.write_text(json.dumps(cs, ensure_ascii=False), encoding="utf-8")
        subprocess.run(["node", str(HERE / "prueba_criterio.cjs"), str(ent), str(sal)], check=True)
        js = {r["id"]: r for r in json.loads(sal.read_text(encoding="utf-8"))}
    fallas, distintos, firmes = [], [], 0
    for c in cs:
        py = criterio.balanza(c["pregunta"], c["respuesta"])
        firmes += py["nivel"] == "firme"
        pc, j = py["citadas"], js[c["id"]]
        for k in LISTAS:
            if sorted(pc[k]) != sorted(j[k]):
                fallas.append(f"{c['id']}: {k} difiere (Python {pc[k]} · página {j[k]})")
        firme_py, firme_js = py["nivel"] == "firme", j["nivel"] == "firme"
        if firme_py != firme_js:
            fallas.append(f"{c['id']}: firme en una balanza y no en la otra (Python {py['nivel']} · página {j['nivel']})")
        elif py["nivel"] != j["nivel"]:
            distintos.append(c["id"])  # sin base vs. heurística vs. parcial: cada balanza busca lo que el cerebro tiene a su modo
        if c.get("dup") and (c["dup"] in pc["validas"] or c["dup"] not in pc["repetidas"]):
            fallas.append(f"{c['id']}: el mismo estudio cuenta dos veces")
        if c["con_mala"] and (firme_py or firme_js):
            fallas.append(f"{c['id']}: cita una fuente no vigente y aun así sale firme")
    print(f"{len(cs)} casos · {firmes} firmes en Python"
          f" · niveles distintos fuera de 'firme': {len(distintos)}")
    for f in fallas:
        print("FALLA", f)
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
