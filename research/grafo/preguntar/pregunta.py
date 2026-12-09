#!/usr/bin/env python3
"""Pregúntale a Mu desde Claude Code: la misma búsqueda y los mismos prompts que la página.

Corre la página real ("Pregúntale a Mu", index.html) sin conexión, con Playwright, para una sola pregunta y deja
en una carpeta lo que Mu enviaría a Claude. La sesión de Claude Code hace de modelo: lee el prompt del plan,
escribe el plan en JSON, lo inserta con `armar` y redacta la respuesta con el prompt final. Lo usa el skill
/pregunta (.claude/skills/pregunta/SKILL.md).

Uso:
  python research/grafo/preguntar/pregunta.py recuperar "¿pregunta?" [--dir CARPETA]
      → CARPETA/plan_prompt.txt (paso 1), CARPETA/respuesta_prompt.txt (paso 2, con <<PLAN>>),
        CARPETA/contexto.json (nodos, secciones y fuentes recuperadas)
  python research/grafo/preguntar/pregunta.py armar --plan plan.json [--dir CARPETA]
      → CARPETA/respuesta_final.txt (el prompt del paso 2 con el plan validado adentro)

Solo stdlib (más node y Playwright para la página). Si no hay Playwright, sale con código 3 y el skill usa el
camino de respaldo (búsqueda en los nodos con grep).
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
GRAFO = AQUI.parent
EXAMEN = GRAFO / "examen"
sys.path.insert(0, str(EXAMEN))
import examen  # noqa: E402  (reusa node_bin, marcar_plan y plan_texto: mismo formato que la página)

DEF_DIR = Path(tempfile.gettempdir()) / "mu-pregunta"


def recuperar(a):
    d = Path(a.dir); d.mkdir(parents=True, exist_ok=True)
    if not (AQUI / "mu-corpus.json").exists():
        subprocess.run([sys.executable, str(AQUI / "build_corpus.py")], check=True, capture_output=True)
    entrada = d / "_pregunta.json"
    entrada.write_text(json.dumps({"preguntas": [{"id": "P", "pregunta": a.pregunta}]}, ensure_ascii=False), encoding="utf-8")
    salida = d / "_recuperacion.json"
    p = subprocess.run([examen.node_bin(), str(EXAMEN / "recuperar.cjs"), str(entrada), str(salida)],
                       capture_output=True, text=True)
    if p.returncode != 0 or not salida.exists():
        sys.stderr.write("no se pudo correr la página (¿falta Playwright?):\n" + (p.stderr or "")[-800:])
        sys.exit(3)
    res = json.loads(salida.read_text(encoding="utf-8"))
    r = (res.get("resultados") or [{}])[0]
    (d / "plan_prompt.txt").write_text(r.get("plan_prompt", ""), encoding="utf-8")
    (d / "respuesta_prompt.txt").write_text(examen.marcar_plan(r.get("prompt", "")), encoding="utf-8")
    ctx = {"pregunta": a.pregunta, "nodos": r.get("nodos", []), "secciones": r.get("secciones", []),
           "fuentes": r.get("fuentes", []), "errores_pagina": res.get("errores_pagina", [])}
    (d / "contexto.json").write_text(json.dumps(ctx, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"dir": str(d), "nodos": ctx["nodos"][:5], "fuentes": len(ctx["fuentes"]),
                      "plan_prompt": bool(r.get("plan_prompt"))}, ensure_ascii=False))


def armar(a):
    d = Path(a.dir)
    sys.path.insert(0, str(GRAFO))
    import build_grafo as bg
    ledger = bg.parse_ledger((GRAFO.parent / "fuentes/codice.md").read_text(encoding="utf-8"))
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    txt = examen.plan_texto(plan, ledger)
    base = (d / "respuesta_prompt.txt").read_text(encoding="utf-8")
    poner = lambda t: t.replace("<<PLAN>>\n\n", (txt + "\n\n") if txt else "")
    try:
        turnos = json.loads(base)
        for t in turnos:
            if isinstance(t, dict) and isinstance(t.get("content"), str):
                t["content"] = poner(t["content"])
        final = json.dumps(turnos, ensure_ascii=False, indent=1)
    except Exception:
        final = poner(base)
    (d / "respuesta_final.txt").write_text(final, encoding="utf-8")
    print("ok: plan insertado" if txt else "aviso: el plan no tenía afirmaciones válidas; se redacta en un paso",
          "→", d / "respuesta_final.txt")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("recuperar"); r.add_argument("pregunta"); r.add_argument("--dir", default=str(DEF_DIR))
    m = sub.add_parser("armar"); m.add_argument("--plan", required=True); m.add_argument("--dir", default=str(DEF_DIR))
    a = ap.parse_args()
    {"recuperar": recuperar, "armar": armar}[a.cmd](a)


if __name__ == "__main__":
    main()
