#!/usr/bin/env python3
"""Registro social de Mu (research/fuentes/registro_social.md): señales de la pista social de Trinidad.

  agregar --json <archivo|->   agrega una o varias señales (objeto o lista) y les da el siguiente S-n
  listar [--tema "…"]          muestra las señales, opcionalmente filtradas por tema
  check                        revisa que cada fila esté completa, con IDs únicos y una escala válida

Campos de cada señal: tema, plataformas, dice (qué se dice), instalacion (🔥|🌡️|💬|🧊 o instalado|circulando|rumor|
sin_traccion), validacion (confirma|desmiente|mixta|sin datos), tono, enlaces (lista o texto), origen (p. ej.
"pregunta a Mu: …" o "/trinidad 2026-12-09"), nodo (archivo del nodo, opcional), capturado (AAAA-MM-DD, por defecto hoy).
Las señales sociales no son evidencia: nunca se citan como respaldo en el Criterio. Solo stdlib.
"""
import argparse, datetime, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
REG = RAIZ / "research" / "fuentes" / "registro_social.md"
NIVEL = {"🔥": "🔥 Instalado", "instalado": "🔥 Instalado", "🌡️": "🌡️ Circulando", "circulando": "🌡️ Circulando",
         "💬": "💬 Rumor aislado", "rumor": "💬 Rumor aislado", "🧊": "🧊 Sin tracción", "sin_traccion": "🧊 Sin tracción"}
VALID = ("confirma", "desmiente", "mixta", "sin datos")
COLS = ["id", "tema", "capturado", "plataformas", "dice", "instalacion", "validacion", "tono", "enlaces", "origen", "nodo"]


def celda(x):
    if isinstance(x, list): x = " · ".join(x)
    return str(x or "").replace("|", "/").replace("\n", " ").strip()


def filas():
    out = []
    for ln in REG.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| S-\d+ ", ln):
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            out.append(dict(zip(COLS, c)))
    return out


def agregar(datos):
    if isinstance(datos, dict): datos = [datos]
    hechas = filas()
    n = max([int(f["id"][2:]) for f in hechas] or [0])
    enlaces_previos = {e for f in hechas for e in re.findall(r"https?://\S+", f["enlaces"])}
    nuevas, ids = [], []
    for d in datos:
        niv = NIVEL.get(str(d.get("instalacion", "")).strip().lower()) or NIVEL.get(str(d.get("instalacion", "")).strip())
        if not niv: sys.exit(f"instalacion inválida: {d.get('instalacion')!r} (usa 🔥, 🌡️, 💬, 🧊 o su nombre)")
        val = str(d.get("validacion", "")).strip().lower()
        if val not in VALID: sys.exit(f"validacion inválida: {val!r} (usa {', '.join(VALID)})")
        for k in ("tema", "dice", "plataformas", "enlaces", "origen"):
            if not d.get(k): sys.exit(f"falta el campo {k} en: {d.get('tema') or d}")
        links = re.findall(r"https?://\S+", celda(d["enlaces"]))
        if links and set(links) <= enlaces_previos:
            print(f"omitida (ya registrada por sus enlaces): {d['tema']}"); continue
        n += 1
        fila = {"id": f"S-{n}", "tema": d["tema"], "capturado": d.get("capturado") or datetime.date.today().isoformat(),
                "plataformas": d["plataformas"], "dice": d["dice"], "instalacion": niv, "validacion": val,
                "tono": d.get("tono", ""), "enlaces": d["enlaces"], "origen": d["origen"], "nodo": d.get("nodo", "")}
        nuevas.append("| " + " | ".join(celda(fila[c]) for c in COLS) + " |")
        ids.append(fila["id"])
        enlaces_previos |= set(links)
    if nuevas:
        txt = REG.read_text(encoding="utf-8").rstrip("\n") + "\n" + "\n".join(nuevas) + "\n"
        REG.write_text(txt, encoding="utf-8")
    print(f"ok: {len(ids)} señal(es) agregada(s): {', '.join(ids) or 'ninguna'}")


def check():
    errores, vistos = [], set()
    for f in filas():
        if f["id"] in vistos: errores.append(f"{f['id']} repetido")
        vistos.add(f["id"])
        if f["instalacion"] not in set(NIVEL.values()): errores.append(f"{f['id']}: instalación inválida")
        if f["validacion"] not in VALID: errores.append(f"{f['id']}: validación inválida")
        if not re.match(r"\d{4}-\d{2}-\d{2}$", f.get("capturado", "")): errores.append(f"{f['id']}: fecha inválida")
        for k in ("tema", "dice", "enlaces", "origen"):
            if not f.get(k): errores.append(f"{f['id']}: falta {k}")
        if f.get("nodo") and not (RAIZ / "research" / "_nodes" / f["nodo"].split("/")[-1]).exists():
            errores.append(f"{f['id']}: el nodo {f['nodo']} no existe")
    print("\n".join(errores) if errores else f"sin problemas ({len(vistos)} señales)")
    return 1 if errores else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("agregar"); a.add_argument("--json", required=True)
    l = sp.add_parser("listar"); l.add_argument("--tema")
    sp.add_parser("check")
    x = ap.parse_args()
    if x.cmd == "agregar":
        raw = sys.stdin.read() if x.json == "-" else Path(x.json).read_text(encoding="utf-8")
        agregar(json.loads(raw))
    elif x.cmd == "listar":
        for f in filas():
            if not x.tema or x.tema.lower() in f["tema"].lower():
                print(f"{f['id']} · {f['tema']} · {f['instalacion']} · {f['validacion']} · {f['dice'][:120]}")
    else:
        sys.exit(check())


if __name__ == "__main__":
    main()
