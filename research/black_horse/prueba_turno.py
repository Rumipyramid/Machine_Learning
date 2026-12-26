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


T = [{"tema_id": "a", "puntaje": 24}, {"tema_id": "b", "puntaje": 12}, {"tema_id": "c", "puntaje": 3},
     {"tema_id": "d", "puntaje": 1}, {"tema_id": "e", "puntaje": 1}, {"tema_id": "f", "puntaje": 1}]
bh.poner_intervalos(T)
iv = {f["tema_id"]: f["intervalo"] for f in T}
caso("el más consultado toca en cada corrida", iv["a"] == bh.CADA)
caso("el intervalo crece cuanto menos se consulta", iv["a"] <= iv["b"] <= iv["c"] <= iv["d"])
caso("ningún intervalo pasa del máximo", max(iv.values()) <= bh.INTERVALO_MAX)
D = dt.date(2026, 12, 26)
bus = {"a": "2026-12-24", "b": "2026-12-24", "c": "2026-12-24", "d": "2026-12-01", "e": "2026-12-20"}
el = [f["tema_id"] for f in bh.elegir(T, bus, D, 2)]
caso("un tema nunca buscado va primero", el[0] == "f")
caso("después, el más atrasado frente a su intervalo", el[1] == "d")
fr = bh.simular(T, {}, 120, 2, desde=D)
caso("en la simulación todos entran", all(fr.values()))
caso("el más consultado se busca más seguido que el menos", fr["a"] < fr["d"])
caso("el menos consultado entra al menos cada 30 días", max(fr.values()) <= bh.INTERVALO_MAX)

print(f"\n{total[0] - len(fallas)} de {total[0]} bien")
sys.exit(1 if fallas else 0)
