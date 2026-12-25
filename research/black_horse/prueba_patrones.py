#!/usr/bin/env python3
"""Pruebas del motor de patrones con casos armados a mano (no tocan senales.json ni patrones.json).

python3 research/black_horse/prueba_patrones.py
"""
import copy
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import patrones as P  # noqa: E402

D = dt.date.fromisoformat


def s(i, fecha, solidez="metodo", quien="Autor Uno", enlace=None, efecto="amplia", estado="vigente", preprint=False):
    return {"id": i, "nodo": "n", "fecha_publicacion": fecha, "solidez": solidez, "quien": quien,
            "enlace": enlace or f"https://ejemplo{i[2:]}.org/x", "efecto": efecto, "estado": estado,
            "preprint": preprint, "que": f"hecho {i}"}


def ejes(miembros, origenes=None):
    return {"origenes": origenes or {}, "ejes": [{"id": "e", "nodo": "n", "nombre": "Eje", "afirma": "Si …",
                                                  "senales": {m: {"sentido": v, "por": "sesión"} for m, v in miembros.items()}}]}


fallas = []
total = [0]


def caso(nombre, cond):
    total[0] += 1
    print(("ok   " if cond else "FALLA ") + nombre)
    if not cond:
        fallas.append(nombre)


# 1. Tres comunicados de una sola fuente oficial, separados 28 días: tendencia formada.
t = [s("B-1", "2026-11-30", "oficial", "Comisión ENFEN", "https://enfen.gob.pe/a", "actualiza"),
     s("B-6", "2026-12-14", "oficial", "Comisión ENFEN", "https://enfen.gob.pe/b", "actualiza", estado="reemplazada"),
     s("B-14", "2026-12-28", "oficial", "Comisión ENFEN", "https://enfen.gob.pe/c", "actualiza")]
doc = P.calcular(D("2026-12-29"), {}, ejes({"B-1": "refuerza", "B-6": "refuerza", "B-14": "refuerza"}), t)
p = doc["patrones"][0]
caso("tendencia de una sola fuente oficial se forma", p["estado"] == "formado" and p["tipo"] == "tendencia" and p["id"] == "P-1")
caso("una señal reemplazada sigue contando", p["n"] == 3)
cs = P.cambios({}, doc)
caso("al formarse con señal oficial que actualiza, avisa", cs and P.avisa(*cs[0]))

# 2. Si se descarta una, cae y conserva su código.
t2 = copy.deepcopy(t); t2[2]["estado"] = "descartada"
doc2 = P.calcular(D("2026-12-30"), doc, ejes({"B-1": "refuerza", "B-6": "refuerza", "B-14": "refuerza"}), t2)
p2 = doc2["patrones"][0]
caso("al descartar una señal el patrón cae con su código", p2["estado"] == "caido" and p2["id"] == "P-1")
caso("al caer, avisa", any(P.avisa(c, q) for c, q in P.cambios(doc, doc2)))

# 3. Tres señales del mismo autor en medios distintos: una sola fuente, no forma patrón.
t3 = [s("B-8", "2026-12-02", "prensa", "Benedict Sheppard en HBR", "https://hbr.org/x"),
      s("B-10", "2026-12-08", "metodo", "Benedict Sheppard, informe propio", "https://bvd.org/"),
      s("B-13", "2026-12-17", "prensa", "Nicholas Gordon en Fortune, citando a Ben Sheppard", "https://fortune.com/x")]
doc3 = P.calcular(D("2026-12-24"), {}, ejes({"B-8": "refuerza", "B-10": "refuerza", "B-13": "refuerza"}), t3)
caso("mismo apellido en «quien» = misma fuente", doc3["patrones"][0]["n_fuentes"] == 1 and doc3["patrones"][0]["estado"] == "en_formacion")

# 4. Dos preprints de arXiv de grupos distintos no se juntan por el dominio.
t4 = [s("B-7", "2026-11-13", quien="Maier y otros (Warwick)", enlace="https://arxiv.org/a"),
      s("B-11", "2026-11-13", quien="Naveed y Fain (Duke)", enlace="https://arxiv.org/b")]
doc4 = P.calcular(D("2026-12-24"), {}, ejes({"B-7": "refuerza", "B-11": "refuerza"}), t4)
caso("arXiv no une a grupos distintos", doc4["patrones"][0]["n_fuentes"] == 2)

# 5. Tres señales de prensa de fuentes distintas: falta una oficial o con método.
t5 = [s(f"B-{i}", f, "prensa", f"Medio {c}") for i, f, c in ((1, "2026-10-01", "Alfa"), (2, "2026-10-20", "Beta"), (3, "2026-11-05", "Gama"))]
doc5 = P.calcular(D("2026-12-24"), {}, ejes({"B-1": "refuerza", "B-2": "refuerza", "B-3": "refuerza"}), t5)
caso("la prensa sola no forma patrón", doc5["patrones"][0]["estado"] == "en_formacion"
     and any("oficial o con método" in f for f in doc5["patrones"][0]["faltan"]))

# 6. Separación de 14 días: tres estudios en una semana no forman patrón.
t6 = [s(f"B-{i}", f, quien=f"Grupo {c}") for i, f, c in ((1, "2026-11-10", "Alfa"), (2, "2026-11-13", "Beta"), (3, "2026-11-17", "Gama"))]
doc6 = P.calcular(D("2026-12-24"), {}, ejes({"B-1": "refuerza", "B-2": "refuerza", "B-3": "refuerza"}), t6)
caso("menos de 14 días no forma patrón", doc6["patrones"][0]["estado"] == "en_formacion")

# 7. Convergencia: tres fuentes, una con método, 30 días.
t7 = [s("B-1", "2026-11-01", "metodo", "Grupo Alfa"), s("B-2", "2026-11-15", "prensa", "Medio Beta"),
      s("B-3", "2026-12-01", "prensa", "Medio Gama")]
doc7 = P.calcular(D("2026-12-24"), {}, ejes({"B-1": "refuerza", "B-2": "refuerza", "B-3": "refuerza"}), t7)
caso("convergencia se forma", doc7["patrones"][0]["estado"] == "formado" and doc7["patrones"][0]["tipo"] == "convergencia")
caso("convergencia que solo amplía no avisa", not any(P.avisa(c, q) for c, q in P.cambios({}, doc7)))
caso("un patrón nuevo no entra a Mu sin revisión", doc7["patrones"][0]["revisado"] is False)

# 8. Divergencia: dos fuentes en un sentido y una en contra.
doc8 = P.calcular(D("2026-12-24"), {}, ejes({"B-1": "refuerza", "B-2": "refuerza", "B-3": "contradice"}), t7)
caso("divergencia cuando una fuente va en contra", doc8["patrones"][0]["tipo"] == "divergencia")

# 9. Ventana de 180 días: una señal de hace 200 días no cuenta.
t9 = t7 + [s("B-4", "2026-06-01", "oficial", "Agencia Delta")]
doc9 = P.calcular(D("2026-12-24"), {}, ejes({"B-1": "refuerza", "B-2": "refuerza", "B-3": "refuerza", "B-4": "refuerza"}), t9)
caso("fuera de 180 días no cuenta", doc9["patrones"][0]["n"] == 3)

# 10. Histórico: 90 días sin señal nueva.
doc10 = P.calcular(D("2027-03-15"), doc7, ejes({"B-1": "refuerza", "B-2": "refuerza", "B-3": "refuerza"}), t7)
caso("90 días sin señal nueva lo vuelve histórico", doc10["patrones"][0]["estado"] == "historico" and doc10["patrones"][0]["id"] == "P-1")

# 11. Alerta de eco.
t11 = t3 + [s("B-3", "2026-12-09", "oficial", "Adobe", "https://sec.gov/a")]
al = P.alertas(t11, {"origenes": {}}, "2026-06-01")
caso("alerta de eco cuando un origen concentra la mitad", al and al[0]["ids"] == ["B-8", "B-10", "B-13"])

print(f"\n{total[0] - len(fallas)} de {total[0]} bien")
sys.exit(1 if fallas else 0)
