#!/usr/bin/env python3
"""Pone al día las señales y los patrones en el corpus que está en vivo en Pregúntale a Mu, sin tocar lo demás.

El corpus en vivo lleva el conocimiento interno cifrado con el código del ojo, que no está en el repo; regenerarlo
entero sin `MU_CODIGO_OJO` lo borraría. Este script toma el corpus bajado del artefacto y le cambia solo:
  · `senales` (vigentes, banco, temas y patrones), y
  · los fragmentos «🐎 Señal reciente», «🐎 Señales integradas» y «🧩 Patrón» de los nodos, y
  · las fichas del registro de fuentes que vienen de una señal (su `registro`): al salir del panel, la señal entra al
    registro como F-n (regla del usuario, 2026-12-25),
con los del corpus recién generado (`build_corpus.py`). Lo usa la sesión que guarda señales de Black Horse después
de cada guardado: bajar mu-corpus.json del artefacto, correr esto y volver a subir solo mu-corpus.json.

Uso: python3 research/grafo/preguntar/parchar_senales.py <corpus_en_vivo.json> <salida.json> [--nuevo mu-corpus.json]
"""
import argparse
import json
from pathlib import Path

H = Path(__file__).resolve().parent
MARCAS = ("🐎", "🧩")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("vivo")
    ap.add_argument("salida")
    ap.add_argument("--nuevo", default=str(H / "mu-corpus.json"))
    a = ap.parse_args()
    v = json.loads(Path(a.vivo).read_text(encoding="utf-8"))
    n = json.loads(Path(a.nuevo).read_text(encoding="utf-8"))
    antes = len(v["nodes"])
    v["nodes"] = [c for c in v["nodes"] if not str(c.get("seccion", "")).startswith(MARCAS)] + \
                 [c for c in n["nodes"] if str(c.get("seccion", "")).startswith(MARCAS)]
    v["senales"] = n["senales"]
    import sys
    sys.path.insert(0, str(H.parents[1] / "black_horse"))
    import black_horse as _bh
    de_senal = {s["registro"] for s in _bh.senales() if str(s.get("registro", "")).startswith("F-")}
    nuevas = {f["id"]: f for f in n["fuentes"] if f["id"] in de_senal}
    previas = {f["id"] for f in v["fuentes"]}
    v["fuentes"] = [nuevas.get(f["id"], f) for f in v["fuentes"]] + [f for i, f in nuevas.items() if i not in previas]
    Path(a.salida).write_text(json.dumps(v, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    p = (n["senales"] or {}).get("patrones") or {}
    print(f"ok: {len(n['senales']['lista'])} señales vigentes, {len(n['senales']['banco'])} en el banco, "
          f"{sum(1 for x in p.get('lista', []) if x['estado'] == 'formado')} patrones formados; fragmentos {antes} → "
          f"{len(v['nodes'])}; fichas que vienen de señales {len(nuevas)} ({len(set(nuevas) - previas)} nuevas); conocimiento interno {'conservado' if v.get('restringido') else 'no venía en el corpus en vivo'}")


if __name__ == "__main__":
    main()
