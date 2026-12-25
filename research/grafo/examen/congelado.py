#!/usr/bin/env python3
"""Regla del examen: el calificador no cambia en el mismo commit que cambia a Mu (solo stdlib + git).

Si un mismo commit toca el calificador y lo que el calificador mide, una mejora del puntaje puede venir de haber movido
la vara y no de Mu. Este script revisa cada commit de un rango y falla si:
  1. el commit cambia a la vez un archivo del calificador y un archivo de Mu, o
  2. el commit edita una pregunta que ya existía en preguntas.json (agregar preguntas sí se puede). Se permite cambiar
     solo `referencia` y `revisada`, que es lo que deja la revisión del dueño.

Uso:  python research/grafo/examen/congelado.py <commit_base> [<commit_final>]     (por defecto, hasta HEAD)
"""
import json, subprocess, sys

CALIFICADOR = ("research/grafo/examen/examen.py", "research/grafo/examen/recuperar.cjs",
               "research/grafo/examen/recuperar_sin_navegador.cjs", "research/grafo/examen/preguntas.json",
               "research/grafo/examen/redaccion.py")
MU = ("research/grafo/preguntar/index.html", "research/grafo/criterio.py", "research/grafo/preguntar/build_corpus.py",
      "research/grafo/papisa.py", "research/grafo/escalar.py")
PREG = "research/grafo/examen/preguntas.json"
LIBRES = {"referencia", "revisada"}


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def preguntas(commit):
    try:
        return {q["id"]: q for q in json.loads(git("show", f"{commit}:{PREG}"))["preguntas"]}
    except Exception:
        return {}


def main():
    base = sys.argv[1]
    fin = sys.argv[2] if len(sys.argv) > 2 else "HEAD"
    fallas = []
    for c in git("rev-list", "--reverse", f"{base}..{fin}").split():
        cambios = set(git("diff-tree", "--no-commit-id", "--name-only", "-r", c).split())
        cal, mu = cambios & set(CALIFICADOR), cambios & set(MU)
        corto = git("log", "-1", "--format=%h %s", c).strip()
        if cal and mu:
            fallas.append(f"{corto}: cambia el calificador ({', '.join(sorted(cal))}) y a Mu ({', '.join(sorted(mu))}) a la vez")
        if PREG in cambios:
            antes, ahora = preguntas(f"{c}^"), preguntas(c)
            for qid, q in antes.items():
                if qid not in ahora:
                    fallas.append(f"{corto}: borra la pregunta {qid}")
                    continue
                dif = {k for k in set(q) | set(ahora[qid]) if q.get(k) != ahora[qid].get(k)} - LIBRES
                if dif:
                    fallas.append(f"{corto}: edita {qid} ({', '.join(sorted(dif))}); agrega una pregunta nueva en su lugar")
    for f in fallas:
        print("✗", f)
    if fallas:
        sys.exit(1)
    print("ok: el calificador no cambió junto con Mu y no se editaron preguntas existentes")


if __name__ == "__main__":
    main()
