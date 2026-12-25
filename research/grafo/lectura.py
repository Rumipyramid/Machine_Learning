#!/usr/bin/env python3
"""Cola de lectura de Pregúntale a Mu (pedido del usuario, 2026-12-25): leer completas las fuentes que Mu solo leyó en
parte, para sumar su conocimiento con más detalle al cerebro. Solo stdlib.

Bajo cada respuesta, la página lista las fuentes citadas que Mu no leyó enteras (resumen, fragmento o solo su ficha)
con un botón amarillo LEER. El botón deja un pedido en la colección `lectura` del artefacto (un documento por fuente,
id = F-n, estado "pendiente"). La revisión semanal del feedback los lista; la sesión fija del hilo Black Horse los
procesa con este script:

  python research/grafo/lectura.py cola --db DIR
      Pedidos pendientes, con la ficha, cómo se leyó hasta hoy, su enlace y si ya hay texto en research/fuentes/textos/.
  python research/grafo/lectura.py leida F-n completa|resumen [--nota "…"]
      Sube la lectura en research/fuentes/fichas_meta.json (solo hacia arriba) y lo anota en el registro.
  python research/grafo/lectura.py no_se_pudo F-n --motivo "…"
      Anota que no se pudo abrir el texto (la red no deja, pide pago…) para decirlo en la página.

Después de leer: lo que aporte va al nodo que la cita, con la fuente [F-n] (regla del hub de conocimiento), y el pedido
se marca en la base del artefacto con estado "leida" o "no_se_pudo" (campo `motivo`). Al repo solo van conteos y códigos
F-n: nunca la pregunta ni quién pidió. DIR = base exportada (DIR/lectura/<F-n>.json).
"""
import argparse, datetime as dt, json, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[1]
META = ROOT / "research" / "fuentes" / "fichas_meta.json"
LEDGER = ROOT / "research" / "fuentes" / "codice.md"
TEXTOS = ROOT / "research" / "fuentes" / "textos"
REG = ROOT / "research" / "garaje" / "lectura_pedidos.md"
NIVEL = {"sin_dato": 0, "ficha": 0, "fragmento": 1, "resumen": 2, "completa": 3}


def ficha(fid):
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if line.startswith(f"| {fid} |"):
            c = [x.strip() for x in line.strip().strip("|").split(" | ")]
            url = (re.findall(r"https?://[^\s|)]+", line) or [""])[0]
            return {"autor": c[1] if len(c) > 1 else "", "anio": c[2] if len(c) > 2 else "",
                    "titulo": c[3] if len(c) > 3 else "", "rigor": c[4][:40] if len(c) > 4 else "", "url": url}
    return None


def anotar(fid, que):
    if not REG.exists():
        REG.write_text("# Pedidos de lectura de Pregúntale a Mu\n\n> Lo escribe `research/grafo/lectura.py`. Solo códigos y "
                       "resultado; nunca la pregunta ni quién pidió.\n\n| Fecha | Fuente | Resultado |\n|---|---|---|\n",
                       encoding="utf-8")
    with REG.open("a", encoding="utf-8") as f:
        f.write(f"| {dt.date.today().isoformat()} | {fid} | {que} |\n")


def cola(a):
    M = json.loads(META.read_text(encoding="utf-8"))["fichas"]
    d = Path(a.db) / "lectura"
    grupos = {"autorizado": [], "pendiente": []}
    for p in sorted(d.glob("*.json")) if d.exists() else []:
        j = json.loads(p.read_text(encoding="utf-8"))
        j = j.get("data", j) if isinstance(j, dict) else j
        if isinstance(j, dict) and j.get("estado", "pendiente") in grupos:
            grupos[j.get("estado", "pendiente")].append(j.get("fuente") or p.stem)
    if not any(grupos.values()):
        print("sin pedidos de lectura pendientes ni aprobados")
        return
    textos = {x.name.lower() for x in TEXTOS.glob("*")} if TEXTOS.exists() else set()
    # "autorizado": Alejandro ya los marcó en la página (Ejecutar marcados): se leen sin volver a preguntar.
    # "pendiente": nadie los ha aprobado todavía; solo se cuentan.
    for est, titulo in (("autorizado", "aprobados para leer (marcados en la página)"), ("pendiente", "pendientes de aprobación")):
        if grupos[est]:
            print(f"{len(grupos[est])} pedidos de lectura {titulo}")
        for fid in grupos[est]:
            _linea(fid, M, textos)


def _linea(fid, M, textos):
    f = ficha(fid) or {}
    lec = M.get(fid, {}).get("lectura", "sin_dato")
    txt = [t for t in textos if t.startswith(fid.lower() + "_") or t.startswith(fid.lower() + ".")]
    estado = "ya figura como completa: solo marcar el pedido" if lec == "completa" else f"leída hasta hoy: {lec}"
    print(f"- {fid} · {f.get('autor', '?')[:50]} ({f.get('anio', '?')}) · {f.get('titulo', '')[:80]}\n"
          f"  {estado} · texto en el repo: {', '.join(txt) or 'no'} · enlace: {f.get('url') or '(sin enlace)'}")


def leida(a):
    raw = json.loads(META.read_text(encoding="utf-8"))
    e = raw["fichas"].get(a.fid)
    if e is None:
        sys.exit(f"{a.fid} no está en fichas_meta.json: correr research/grafo/fichas_meta.py prellenar")
    antes = e.get("lectura", "sin_dato")
    if NIVEL[a.nivel] <= NIVEL.get(antes, 0):
        print(f"sin cambio: {a.fid} ya figura como '{antes}'")
        anotar(a.fid, f"pedido atendido; ya figuraba como {antes}")
        return
    e["lectura"] = a.nivel
    e["revisado"] = sorted(set(e.get("revisado", [])) | {"lectura", "nota"})
    e["nota"] = (e.get("nota", "") + f" Lectura '{a.nivel}' por pedido de lectura de Pregúntale a Mu el "
                 f"{dt.date.today().isoformat()}." + (f" {a.nota}" if a.nota else "")).strip()
    META.write_text(json.dumps(raw, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    anotar(a.fid, f"{antes} → {a.nivel}")
    print(f"ok: {a.fid} {antes} → {a.nivel}")


def no_se_pudo(a):
    anotar(a.fid, f"no se pudo leer: {a.motivo[:120]}")
    print(f"anotado: {a.fid} no se pudo leer ({a.motivo[:120]})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("cola"); c.add_argument("--db", required=True)
    l = sub.add_parser("leida"); l.add_argument("fid"); l.add_argument("nivel", choices=["completa", "resumen"]); l.add_argument("--nota", default="")
    n = sub.add_parser("no_se_pudo"); n.add_argument("fid"); n.add_argument("--motivo", required=True)
    a = ap.parse_args()
    if getattr(a, "fid", None) and not re.fullmatch(r"F-\d+", a.fid):
        sys.exit("la fuente va como F-n")
    {"cola": cola, "leida": leida, "no_se_pudo": no_se_pudo}[a.cmd](a)


if __name__ == "__main__":
    main()
