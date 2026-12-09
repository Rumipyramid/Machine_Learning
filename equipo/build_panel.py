#!/usr/bin/env python3
"""Arma equipo/panel.html: el Beholder v2, panel de seguimiento del equipo, con los datos cifrados adentro.

Lee las entradas de equipo.boveda.json (sprint, ausencias, iniciativas Q1), las convierte en datos estructurados,
los cifra (PBKDF2-SHA256 250k + AES-GCM) y los incrusta en panel_plantilla.html. El HTML resultante solo muestra
algo tras escribir la contraseña: en el repositorio queda texto cifrado.

  EQUIPO_CLAVE=<contraseña> python equipo/build_panel.py
"""
import base64
import json
import os
import re
import sys
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI))
import equipo  # noqa: E402

ITER = 250_000


def filas(texto, hoja):
    """Filas de la tabla literal de una hoja («### Hoja «X»»), sin el encabezado."""
    m = re.search(r"### Hoja «" + re.escape(hoja) + r"».*?\n(.*?)(?=\n### |\Z)", texto, re.S)
    out = []
    for l in (m.group(1) if m else "").splitlines():
        if l.startswith("| "):
            out.append([c.strip() for c in l.strip().strip("|").split(" | ")])
    return out


def tabla_md(texto):
    out = []
    for l in texto.splitlines():
        if l.startswith("| ") and not l.startswith("|---"):
            out.append([c.strip() for c in l.strip().strip("|").split(" | ")])
    return out[1:]


def datos():
    E = {e["id"]: e for e in equipo.entradas()}
    sprint, aus = E["E-1"]["contenido"], E["E-2"]["contenido"]

    historias = {}
    for r in filas(sprint, "Historias y tareas"):
        if r[0] == "Persona" or len(r) < 13:
            continue
        persona, clave, titulo, epica, ans, sp, talla, est, tipo, tclave, tarea, test, url = r[:13]
        h = historias.setdefault(clave, {"clave": clave, "persona": persona, "titulo": titulo, "epica": epica,
                                         "ans": ans, "sp": 0, "talla": "", "estado": est, "url": url, "tareas": []})
        if tipo == "Historia":
            h.update(sp=float(sp or 0), talla=talla, estado=est)
        else:
            h["tareas"].append({"clave": tclave, "titulo": tarea, "estado": test, "url": url})

    cab = filas(sprint, "Resumen")[0][0]
    m = re.search(r"(SP\S+) · (.*?) · Fuente: (.*?), extraído el (.*)", cab)
    ausencias = []
    for r in filas(aus, "Ausencias detalle diario"):
        if r[0] == "Persona":
            continue
        ausencias.append({"persona": r[0], "fecha": r[1], "tipo": r[2], "dias": float(r[3])})

    q1 = E["E-3"]["contenido"]
    iniciativas = []
    for r in tabla_md(E["E-5"]["contenido"]):
        if len(r) < 4:
            continue
        nombre = r[0]
        prio = nombre.split(" ")[0]
        iniciativas.append({"id": f"I-{len(iniciativas) + 1}", "prioridad": prio, "nombre": nombre[len(prio):].strip(),
                            "captura": r[1], "kpi": r[2], "evidencia": r[3] if len(r) > 3 else "",
                            "estado": "pendiente_comite"})
    prior = re.search(r"\*\*Priorización acordada.*?\n(.*)", q1, re.S)

    return {
        "sprint": {"id": m.group(1) if m else "", "rango": m.group(2) if m else "", "inicio": "2026-12-01",
                   "fin": "2026-12-14", "fuente": m.group(3) if m else "Jira", "corte": "2026-12-09",
                   "feriados": ["2026-12-08", "2026-12-09", "2026-12-25", "2027-01-01"]},
        "lider": "Alejandro",
        "personas": sorted({h["persona"] for h in historias.values()}),
        "historias": list(historias.values()),
        "ausencias": ausencias,
        "iniciativas": iniciativas,
        "priorizacion": prior.group(1).strip() if prior else "",
        "precisiones": E["E-4"]["contenido"],
        "lecturas": E["E-5"]["contenido"].split("Lecturas clave:")[-1].strip(),
        # Economía de fichas del Beholder: entrada con tema «Fichas» y contenido JSON {persona: {clave: n}}.
        "fichas": next((json.loads(e["contenido"]) for e in reversed(list(E.values())) if e.get("tema") == "Fichas"), {}),
        # Todo lo demás (archivo del Beholder v1, bitácoras) se muestra tal cual en la pestaña Archivo.
        "archivo": [{"id": e["id"], "fecha": e["fecha"], "tema": e["tema"], "titulo": e["titulo"], "contenido": e["contenido"]}
                    for e in E.values() if e["id"] not in ("E-1", "E-2", "E-3", "E-4", "E-5") and e.get("tema") != "Fichas"],
    }


def cifrar(obj, clave):
    sal, iv = os.urandom(16), os.urandom(12)
    k = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sal, iterations=ITER).derive(clave.encode())
    ct = AESGCM(k).encrypt(iv, json.dumps(obj, ensure_ascii=False).encode(), None)
    b = lambda x: base64.b64encode(x).decode()
    return {"iter": ITER, "sal": b(sal), "iv": b(iv), "ct": b(ct)}


def main():
    clave = os.environ.get("EQUIPO_CLAVE")
    if not clave:
        sys.exit("falta EQUIPO_CLAVE")
    d = datos()
    caja = cifrar(d, clave)
    html = (AQUI / "panel_plantilla.html").read_text(encoding="utf-8")
    html = html.replace("/*__DATOS__*/null", json.dumps(caja))
    (AQUI / "panel.html").write_text(html, encoding="utf-8")
    print(f"ok: panel.html ({len(d['historias'])} historias, {len(d['ausencias'])} días de ausencia, "
          f"{len(d['iniciativas'])} iniciativas Q1)")


if __name__ == "__main__":
    main()
