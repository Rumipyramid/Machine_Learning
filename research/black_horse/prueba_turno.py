"""Pruebas de la rotación de temas de Black Horse (2026-12-26). Solo stdlib: python research/black_horse/prueba_turno.py"""
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import black_horse as bh  # noqa: E402

fallas, total = [], [0]


def caso(nombre, cond):
    total[0] += 1
    print(("ok   " if cond else "FALLA ") + nombre)
    if not cond:
        fallas.append(nombre)


T = [{"tema_id": "a", "puntaje": 24, "consultas": 20}, {"tema_id": "b", "puntaje": 12, "consultas": 9},
     {"tema_id": "c", "puntaje": 6, "consultas": 3}, {"tema_id": "d", "puntaje": 3, "consultas": 3},
     {"tema_id": "e", "puntaje": 3, "consultas": 3}, {"tema_id": "f", "puntaje": 3, "consultas": 3},
     {"tema_id": "g", "puntaje": 4, "consultas": 2}]
bh.poner_intervalos(T)
iv = {f["tema_id"]: f["intervalo"] for f in T}
caso("el más consultado toca en cada corrida", iv["a"] == bh.CADA)
caso("el intervalo crece cuanto menos se consulta", iv["a"] <= iv["b"] <= iv["c"] <= iv["d"])
caso("ningún intervalo pasa del máximo", max(v for v in iv.values() if v) <= bh.INTERVALO_MAX)
caso("un tema con menos de 3 consultas no entra a la rotación", iv["g"] is None)
D = dt.date(2026, 12, 26)
bus = {"a": "2026-12-24", "b": "2026-12-24", "c": "2026-12-24", "d": "2026-12-01", "e": "2026-12-20"}
el = [f["tema_id"] for f in bh.elegir(T, bus, D, 2)]
caso("un tema nunca buscado va primero", el[0] == "f")
caso("después, el más atrasado frente a su intervalo", el[1] == "d")
fr = bh.simular(T, {}, 120, 2, desde=D)
caso("en la simulación entran todos los de la rotación", all(fr.values()) and "g" not in fr)
caso("el más consultado se busca más seguido que el menos", fr["a"] < fr["d"])
caso("el menos consultado entra al menos cada 30 días", max(fr.values()) <= bh.INTERVALO_MAX)
caso("el turno nunca elige un tema fuera de la rotación", "g" not in [f["tema_id"] for f in bh.elegir(T, {}, D, 7)])

# Core de Mu: qué tema de fuera se vuelve candidato.
CORE = {"dominios": {"seguros": {"nodos": ["n-seg"], "prefijos": [], "palabras": ["seguros"]}},
        "umbral": {"min_consultas": 3, "top": 2, "min_recientes": 3, "observacion_consultas": 2}, "decisiones": {}}
TC = [{"tema_id": "s", "tema": "x", "nodo": "n-seg", "nodo_por": "consultas", "consultas": 10, "recientes": 1, "puntaje": 11},
      {"tema_id": "seguros_raros", "tema": "y", "nodo": "otro", "nodo_por": "palabras del tema", "consultas": 1, "recientes": 0, "puntaje": 1},
      {"tema_id": "f1", "tema": "Farándula", "nodo": "otro", "nodo_por": "consultas", "consultas": 4, "recientes": 4, "puntaje": 8},
      {"tema_id": "f2", "tema": "Astros", "nodo": "otro", "nodo_por": "consultas", "consultas": 3, "recientes": 0, "puntaje": 3},
      {"tema_id": "f3", "tema": "Cocina", "nodo": "otro", "nodo_por": "consultas", "consultas": 2, "recientes": 0, "puntaje": 2},
      {"tema_id": "f4", "tema": "Viajes", "nodo": "otro", "nodo_por": "palabras del tema", "consultas": 1, "recientes": 0, "puntaje": 1}]
est = {f["tema_id"]: f["core_estado"] for f in bh.marcar_core([dict(f) for f in TC], CORE)}
caso("un tema con nodo del dominio es del core", est["s"] == "core")
caso("un tema con una palabra del dominio en el nombre es del core", est["seguros_raros"] == "core")
caso("de fuera, recurrente y entre los primeros: candidato", est["f1"] == "candidato")
caso("de fuera con 3 consultas pero sin recientes ni puesto alto: en observación", est["f2"] == "observacion")
caso("de fuera con 2 consultas: en observación", est["f3"] == "observacion")
caso("de fuera con 1 consulta: fuera", est["f4"] == "fuera")
CORE["decisiones"]["f1"] = {"decision": "lateral", "fecha": "2026-12-26", "motivo": "prueba"}
caso("la decisión de Alejandro manda sobre el umbral", bh.marcar_core([dict(TC[2])], CORE)[0]["core_estado"] == "lateral")
CORE["decisiones"]["f1"] = {"decision": "core", "fecha": "2026-12-26", "motivo": "prueba"}
caso("un tema sumado por decisión pasa al core", bh.marcar_core([dict(TC[2])], CORE)[0]["core_estado"] == "core")

print(f"\n{total[0] - len(fallas)} de {total[0]} bien")
sys.exit(1 if fallas else 0)
