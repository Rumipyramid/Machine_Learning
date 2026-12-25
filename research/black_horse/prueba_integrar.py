#!/usr/bin/env python3
"""Pruebas de `integrar` (al salir del panel, al registro de fuentes y a Mu) sobre una copia temporal del repositorio.
No toca senales.json, el registro de fuentes ni los nodos reales.

python3 research/black_horse/prueba_integrar.py
"""
import datetime as dt
import importlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
fallas, total = [], [0]


def caso(nombre, cond):
    total[0] += 1
    print(("ok   " if cond else "FALLA ") + nombre)
    if not cond:
        fallas.append(nombre)


tmp = Path(tempfile.mkdtemp())
try:
    archivos = subprocess.run(["git", "ls-files", "research/black_horse", "research/fuentes", "research/_nodes",
                               "research/grafo/fichas_meta.py", "research/alma.md"],
                              cwd=RAIZ, capture_output=True, text=True, check=True).stdout.split()
    for a in archivos:
        (tmp / a).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ / a, tmp / a)
    for a in ("black_horse.py", "patrones.py", "senales.json"):  # la versión de trabajo, aunque no esté guardada
        shutil.copy2(RAIZ / "research/black_horse" / a, tmp / "research/black_horse" / a)
    sys.path.insert(0, str(tmp / "research/black_horse"))
    import black_horse as B
    importlib.reload(B)
    todas = B.senales()
    base = max(int(s["id"][2:]) for s in todas)
    nodo = "conducta-humano-ia"
    frase = next(l for l in (B.NODES / f"{nodo}.md").read_text(encoding="utf-8").splitlines() if len(l) > 80)[2:62]
    def nueva(i, **k):
        return {"id": f"B-{base + i}", "tema_id": "prueba", "nodo": nodo, "que": f"Hecho de prueba número {i} con texto",
                "quien": f"Autor {i}", "fecha_publicacion": "2026-10-01", "enlace": f"https://prueba{i}.org/x",
                "solidez": "metodo", "que_cambia": "Cambia algo para la prueba.", "efecto": "amplia", "nodo_dice": "",
                "cita": "Texto literal de la página de prueba que dice el hecho.", "preprint": False, "reemplaza": "",
                "registro": "", "titulo": f"Título {i}", "rigor": "", "al_codice": False, "encontrada": "2026-10-02",
                "verificada": "2026-10-02", **k}
    todas += [nueva(1), nueva(2, estado="retirada", estado_fecha="2026-10-03", estado_motivo="guardia"),
              nueva(3, estado="descartada", estado_fecha="2026-10-03", estado_motivo="mal leída"),
              nueva(4, solidez="social", registro="S-1"),
              nueva(5, solidez="prensa", efecto="contradice", nodo_dice=frase),
              nueva(6, solidez="oficial", estado="reemplazada", estado_fecha="2026-10-05", estado_motivo="vieja",
                    reemplazada_por=f"B-{base + 7}"),
              nueva(7, solidez="oficial", fecha_publicacion="2026-12-20", reemplaza=f"B-{base + 6}"),
              nueva(8, rigor="A", fecha_publicacion="2026-10-02")]
    B.guardar_json(B.SENALES, todas)
    B.hoy = lambda: dt.date(2026, 12, 25)
    antes = B._max_ficha(B._fichas_codice())
    out = B.integrar()
    S = {s["id"]: s for s in B.senales()}
    M = json.loads(B.META.read_text(encoding="utf-8"))["fichas"]
    cod, txt = B._fichas_codice(), (B.NODES / f"{nodo}.md").read_text(encoding="utf-8")
    f1 = S[f"B-{base + 1}"]["integrada"]["ficha"]
    caso("una vencida entra al registro con su título", f1 and f"| {f1} | Autor 1 | 2026 | Título 1 |" in cod)
    caso("y tiene línea en su nodo", f"{f1} (🟡 C) · señal B-{base + 1}" in txt and B.SECCION in txt)
    caso("su ficha queda con lectura fragmento", M[f1]["lectura"] == "fragmento" and "lectura" in M[f1]["revisado"])
    caso("retirada y descartada no se integran", not S[f"B-{base + 2}"].get("integrada") and not S[f"B-{base + 3}"].get("integrada"))
    caso("lo social no va al registro de fuentes", S[f"B-{base + 4}"]["integrada"]["ficha"] is None)
    f5 = S[f"B-{base + 5}"]["integrada"]["ficha"]
    caso("prensa entra como D", f"| {f5} |" in cod and "🟠 D —" in cod.split(f"| {f5} |")[1].split("\n")[0])
    caso("la frase sin corregir queda señalada, sin reescribir el nodo", "sigue sin corregir" in txt and frase in txt)
    f6 = S[f"B-{base + 6}"]["integrada"]["ficha"]
    caso("una reemplazada entra marcada para no usarse, sin línea en el nodo",
         M[f6]["estado"] == "no_usar_como_dato" and f"{f6} (" not in txt)
    caso("la que la reemplazó sigue vigente y no se integra", not S[f"B-{base + 7}"].get("integrada"))
    f8 = S[f"B-{base + 8}"]["integrada"]["ficha"]
    caso("el rigor fijado al verificar manda", "🟢 A —" in cod.split(f"| {f8} |")[1].split("\n")[0])
    nuevas = sorted(int(s["integrada"]["ficha"][2:]) for s in S.values() if (s.get("integrada") or {}).get("ficha")
                    and int(s["integrada"]["ficha"][2:]) > antes)
    caso("las fichas son correlativas", nuevas == list(range(antes + 1, antes + 1 + len(nuevas))))
    caso("ninguna se borra del banco", len(B.senales()) == len(todas))
    caso("una segunda corrida no repite nada", B.integrar() == [] and B._fichas_codice() == cod)
    B.hoy = lambda: dt.date(2027, 2, 20)  # vence la que reemplazó: la vieja pasa a reemplazada por su ficha
    B.integrar()
    M = json.loads(B.META.read_text(encoding="utf-8"))["fichas"]
    f7 = B.senales()[-2]["integrada"]["ficha"]
    caso("al integrarse la nueva, la vieja pasa a reemplazada por ella", M[f6]["estado"] == "reemplazada" and M[f6]["reemplazada_por"] == f7)
    r = subprocess.run([sys.executable, str(tmp / "research/grafo/fichas_meta.py"), "check"], capture_output=True, text=True)
    caso("fichas_meta check pasa", r.returncode == 0)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{total[0] - len(fallas)}/{total[0]} casos ok")
sys.exit(1 if fallas else 0)
