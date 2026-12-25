#!/usr/bin/env python3
"""Control automático de la redacción de Mu (regla del usuario, 2026-12-25: "Yo necesito ya lo razonado y que seas más
claro con lo que dices").

Revisa cada respuesta contra las reglas de forma de "Pregúntale a Mu" (reglas 4 y 5 en research/grafo/preguntar/index.html):
  - largo: de 300 a 600 palabras, nunca más de 650 (2026-12-25, tarde: más extensión a cambio de claridad);
  - puntos numerados: 2 o 3 (un cuarto se tolera como aviso; más de 4 falla);
  - frases de proceso: Mu entrega lo razonado, no cuenta cómo ordena, pesa o descarta ("ordeno los puntos por…",
    "es deducción mía", "mantengo una firmeza media", "no la uso");
  - frases cortas: media de 22 palabras o menos y ninguna de más de 40 (aviso);
  - cierre: termina con "Lo que Mu no sabe".
No juzga si la respuesta es correcta: eso lo hace el examen (examen.py calificar). Solo stdlib.

Uso:
  python research/grafo/examen/redaccion.py --respuestas respuestas.json      # {"Q01": "texto", …}
  python research/grafo/examen/redaccion.py --db <dir exportado>               # colección usos o consultas de la página
  python research/grafo/examen/redaccion.py --texto archivo.txt
Sale con código 1 si alguna respuesta falla (útil en una revisión o en CI con respuestas guardadas).
"""
import argparse, json, re, sys, unicodedata
from pathlib import Path

MAX_PALABRAS = 650
META_PALABRAS = 600
PROCESO = [  # frases que narran el método en vez de entregar la conclusión
    r"\bordeno\b", r"\bordene\b", r"\bordenare\b", r"\bdeduzco\b", r"deduccion mia", r"inferencia mia",
    r"mantengo una firmeza", r"\bno la uso\b", r"\bno lo uso\b", r"\bdescarto\b", r"esta lectura es una inferencia",
    r"esto es deduccion", r"transferir esto .{0,40} es deduccion", r"\bpeso de (la )?evidencia\b.{0,20}\bordeno",
]


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def revisar(texto):
    t = str(texto or "")
    n = norm(t)
    palabras = len(t.split())
    puntos = len(re.findall(r"^\s*\d+\.\s", t, re.M))
    proceso = sorted({m.group(0) for p in PROCESO for m in re.finditer(p, n)})
    cierre = "lo que mu no sabe" in n
    # Frases: se cortan en punto, signo o salto de línea; se ignoran códigos de fuente y viñetas
    frases = [f for f in re.split(r"(?<=[.!?])\s+|\n+", re.sub(r"\[F-\d+[^\]]*\]", "", t)) if len(f.split()) >= 3]
    largos = [len(f.split()) for f in frases]
    media = round(sum(largos) / len(largos), 1) if largos else 0
    fallas, avisos = [], []
    if palabras > MAX_PALABRAS:
        fallas.append(f"{palabras} palabras (máximo {MAX_PALABRAS})")
    if META_PALABRAS < palabras <= MAX_PALABRAS:
        avisos.append(f"{palabras} palabras (meta: hasta {META_PALABRAS})")
    if media > 22:
        avisos.append(f"frases largas: {media} palabras de media (meta: 22 o menos)")
    if largos and max(largos) > 40:
        avisos.append(f"una frase de {max(largos)} palabras")
    if puntos > 4:
        fallas.append(f"{puntos} puntos (2 o 3)")
    elif puntos == 4:
        avisos.append("4 puntos (2 o 3; un cuarto solo si es indispensable)")
    elif puntos == 1:
        avisos.append("1 punto (2 o 3)")
    if proceso:
        fallas.append("narra el proceso: " + ", ".join(f"«{p}»" for p in proceso))
    if not cierre:
        avisos.append("sin «Lo que Mu no sabe»")
    return {"palabras": palabras, "frase_media": media, "puntos": puntos, "proceso": proceso, "cierre": cierre,
            "ok": not fallas, "fallas": fallas, "avisos": avisos}


def resumir(filas):
    hechas = [f for f in filas.values()]
    if not hechas:
        return {"respuestas": 0}
    return {"respuestas": len(hechas), "redaccion_ok": f"{sum(f['ok'] for f in hechas)}/{len(hechas)}",
            "palabras_media": round(sum(f["palabras"] for f in hechas) / len(hechas)),
            "frase_media": round(sum(f["frase_media"] for f in hechas) / len(hechas), 1),
            "con_proceso": sum(1 for f in hechas if f["proceso"]),
            "largas": sum(1 for f in hechas if f["palabras"] > MAX_PALABRAS),
            "mas_de_3_puntos": sum(1 for f in hechas if f["puntos"] > 3)}


def desde_db(d):
    """Respuestas guardadas por la página: colección usos (con `respuesta`) o consultas. Devuelve {id: texto}."""
    out = {}
    for col in ("usos", "consultas"):
        for p in sorted((Path(d) / col).glob("*.json")):
            try:
                j = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                continue
            j = j.get("data", j) if isinstance(j, dict) else j
            if isinstance(j, dict) and j.get("respuesta"):
                out.setdefault(j.get("consulta_id") or p.stem, j["respuesta"])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--respuestas"); g.add_argument("--db"); g.add_argument("--texto")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.respuestas:
        resp = json.loads(Path(a.respuestas).read_text(encoding="utf-8"))
    elif a.db:
        resp = desde_db(a.db)
    else:
        resp = {Path(a.texto).stem: Path(a.texto).read_text(encoding="utf-8")}
    filas = {k: revisar(v) for k, v in resp.items()}
    res = resumir(filas)
    if a.json:
        print(json.dumps({"resumen": res, "detalle": filas}, ensure_ascii=False, indent=1))
    else:
        print(json.dumps(res, ensure_ascii=False))
        for k, f in filas.items():
            if f["fallas"] or f["avisos"]:
                print(f" {'✗' if f['fallas'] else '·'} {k}: " + "; ".join(f["fallas"] + f["avisos"]))
    sys.exit(0 if all(f["ok"] for f in filas.values()) else 1)


if __name__ == "__main__":
    main()
