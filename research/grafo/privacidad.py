#!/usr/bin/env python3
"""Etiquetas de privacidad de RIMAC (solo stdlib).

Lee research/fuentes/privacidad.json, que lista los documentos con riesgo de privacidad de RIMAC.

  python research/grafo/privacidad.py etiquetar   pone la etiqueta 🔒 al inicio de cada documento .md y .html listado
  python research/grafo/privacidad.py check       falla si un documento listado no existe o no tiene su etiqueta
  python research/grafo/privacidad.py lista       muestra la lista por nivel de riesgo

También lo importan build_corpus.py y build_pages.py para saber qué esconder (ver restringido()).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "research" / "fuentes" / "privacidad.json"
SELLO = "🔒 Privacidad RIMAC"


def registro():
    return json.loads(REG.read_text(encoding="utf-8"))


def patron():
    return re.compile("|".join(f"(?:{m})" for m in registro()["marcadores"]))


def nodos_completos():
    """Nombres de nodo (sin .md) que se esconden enteros."""
    return {Path(d["ruta"]).stem for d in registro()["documentos"]
            if d["alcance"] == "completo" and d["ruta"].startswith("research/_nodes/")}


def rutas_completas():
    return {d["ruta"] for d in registro()["documentos"] if d["alcance"] == "completo"}


def restringido(texto, nodo=None, _p=[]):
    """True si un fragmento de texto (o su nodo) es conocimiento restringido."""
    if not _p:
        _p.append(patron())
    if nodo and nodo in nodos_completos():
        return True
    return bool(_p[0].search(texto or ""))


def etiqueta(d):
    if d["riesgo"] == "alto":
        return (f"> {SELLO} · riesgo alto.** Información interna de RIMAC. En Pregúntale a Mu solo se ve con el "
                f"código del ojo. Motivo: {d['motivo']} Registro: `research/fuentes/privacidad_rimac.md`.")
    return (f"> {SELLO} · riesgo medio.** Las secciones que tocan información interna de RIMAC solo se ven en "
            f"Pregúntale a Mu con el código del ojo. Motivo: {d['motivo']} Registro: `research/fuentes/privacidad_rimac.md`.")


def _md(d):
    return "> **" + etiqueta(d)[2:]


def etiquetar():
    n = 0
    for d in registro()["documentos"]:
        p = ROOT / d["ruta"]
        if not p.exists() or p.suffix not in (".md", ".html"):
            continue
        txt = p.read_text(encoding="utf-8")
        if SELLO in txt[:3000]:
            continue
        if p.suffix == ".html":
            marca = f"<!-- {SELLO} · riesgo {d['riesgo']}. {d['motivo']} Registro: research/fuentes/privacidad_rimac.md -->\n"
            txt = (txt.replace("\n", "\n" + marca, 1) if txt.lower().startswith("<!doctype") else marca + txt)
        else:
            lineas = txt.split("\n")
            i = 1 if lineas and lineas[0].startswith("# ") else 0
            lineas[i:i] = ([""] if i else []) + [_md(d), ""]
            txt = "\n".join(lineas)
        p.write_text(txt, encoding="utf-8")
        n += 1
        print(f"etiquetado: {d['ruta']}")
    print(f"{n} documentos etiquetados")


def check():
    malos = []
    for d in registro()["documentos"]:
        p = ROOT / d["ruta"]
        if not p.exists():
            malos.append(f"no existe: {d['ruta']}")
        elif p.suffix in (".md", ".html") and SELLO not in p.read_text(encoding="utf-8")[:3000]:
            malos.append(f"sin etiqueta: {d['ruta']}")
    for m in malos:
        print(m)
    if malos:
        sys.exit(1)
    print(f"ok: {len(registro()['documentos'])} documentos con riesgo de privacidad, todos etiquetados")


def lista():
    for nivel in ("alto", "medio"):
        print(f"\nRiesgo {nivel}:")
        for d in registro()["documentos"]:
            if d["riesgo"] == nivel:
                print(f"  {d['ruta']} ({d['alcance']})")


if __name__ == "__main__":
    {"etiquetar": etiquetar, "check": check, "lista": lista}.get((sys.argv[1:] or ["lista"])[0], lista)()
