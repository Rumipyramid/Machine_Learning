#!/usr/bin/env python3
"""Archivo social de Mu: prensa y redes (research/fuentes/archivo_social.md). Se consulta con /social.

Regla de Alejandro (2026-12-25): al códice solo entra lo riguroso (rigor A, B o C: oficial, con método o revisado por
pares). La prensa, los blogs, las redes, los foros y las reseñas van a este archivo, también lo que traigan Trinidad,
Black Horse o El Lobo. Dos tablas:
  N-n  prensa y noticias: un medio informa un hecho
  S-n  redes y foros: cuánto circula una idea y si la gente la confirma (antes «registro social», 2026-12-09)
Nada de este archivo es respaldo: el Criterio no lo cuenta y en los patrones pesa como prensa o social, nunca como
oficial o con método.

  agregar --json <archivo|->     agrega una o varias entradas (objeto o lista). El tipo sale de `tipo` (prensa|social)
                                 o de los campos: con `instalacion` es social; con `medio` es prensa
  listar [--tipo prensa|social] [--tema "…"] [--dias N]
  recientes [--dias 60] [--json] lo capturado en los últimos N días (lo usan los patrones entre señales)
  check                          revisa el archivo y avisa de fichas no rigurosas que entraron al códice después del corte
  html --out <archivo>           vista para el portal de Mu (GitHub Pages: social.html)

Campos de prensa: tema, medio, publicado (AAAA-MM-DD), que (qué dice), enlace, origen; opcionales quien, titular, cita
(texto literal de la página), nodo, capturado (por defecto hoy).
Campos de redes: tema, plataformas, dice, instalacion (🔥|🌡️|💬|🧊 o instalado|circulando|rumor|sin_traccion),
validacion (confirma|desmiente|mixta|sin datos), tono, enlaces (lista o texto), origen, nodo, capturado.
Solo stdlib.
"""
import argparse
import datetime as dt
import json
import re
import sys
from html import escape as E
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ARCHIVO = RAIZ / "research" / "fuentes" / "archivo_social.md"
CODICE = RAIZ / "research" / "fuentes" / "codice.md"
NODES = RAIZ / "research" / "_nodes"
NIVEL = {"🔥": "🔥 Instalado", "instalado": "🔥 Instalado", "🌡️": "🌡️ Circulando", "circulando": "🌡️ Circulando",
         "💬": "💬 Rumor aislado", "rumor": "💬 Rumor aislado", "🧊": "🧊 Sin tracción", "sin_traccion": "🧊 Sin tracción"}
VALID = ("confirma", "desmiente", "mixta", "sin datos")
COLS = {"S": ["id", "tema", "capturado", "plataformas", "dice", "instalacion", "validacion", "tono", "enlaces", "origen", "nodo"],
        "N": ["id", "tema", "publicado", "capturado", "medio", "quien", "titular", "que", "cita", "enlace", "origen", "nodo"]}
SECCION = {"S": "## Redes y foros", "N": "## Prensa y noticias"}
TIPO = {"S": "social", "N": "prensa"}
# Desde esta ficha, el códice solo recibe lo riguroso (regla del 2026-12-25). Las anteriores se quedan donde están.
CORTE_CODICE = 1532
RIGUROSO = ("A", "B", "C")
FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def hoy():
    return dt.date.today()


def celda(x):
    if isinstance(x, list):
        x = " · ".join(x)
    return str(x or "").replace("|", "/").replace("\n", " ").strip()


def filas(tipo=None):
    """Entradas del archivo como dicts, con `tipo` (prensa|social)."""
    out = []
    for ln in ARCHIVO.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| ([SN])-\d+ ", ln)
        if not m:
            continue
        k = m.group(1)
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        f = dict(zip(COLS[k], c))
        f["tipo"] = TIPO[k]
        if tipo in (None, f["tipo"]):
            out.append(f)
    return out


def enlaces_de(f):
    return re.findall(r"https?://[^\s·]+", f.get("enlaces") or f.get("enlace") or "")


def fecha_de(f):
    """Fecha del hecho: la de publicación en prensa; en redes, la de captura."""
    return f.get("publicado") or f.get("capturado", "")


def _tipo_de(d):
    t = str(d.get("tipo", "")).strip().lower()
    if t in ("prensa", "social"):
        return t
    if d.get("instalacion"):
        return "social"
    if d.get("medio"):
        return "prensa"
    sys.exit(f"no sé si es prensa o redes: {d.get('tema') or d} (pon tipo: prensa|social)")


def _validar(d, tipo):
    if tipo == "social":
        niv = NIVEL.get(str(d.get("instalacion", "")).strip().lower()) or NIVEL.get(str(d.get("instalacion", "")).strip())
        if not niv:
            return None, f"instalacion inválida: {d.get('instalacion')!r} (usa 🔥, 🌡️, 💬, 🧊 o su nombre)"
        val = str(d.get("validacion", "")).strip().lower()
        if val not in VALID:
            return None, f"validacion inválida: {val!r} (usa {', '.join(VALID)})"
        for k in ("tema", "dice", "plataformas", "enlaces", "origen"):
            if not d.get(k):
                return None, f"falta el campo {k} en: {d.get('tema') or d}"
        return {"tema": d["tema"], "capturado": d.get("capturado") or hoy().isoformat(), "plataformas": d["plataformas"],
                "dice": d["dice"], "instalacion": niv, "validacion": val, "tono": d.get("tono", ""),
                "enlaces": d["enlaces"], "origen": d["origen"], "nodo": d.get("nodo", "")}, None
    for k in ("tema", "medio", "publicado", "que", "enlace", "origen"):
        if not d.get(k):
            return None, f"falta el campo {k} en: {d.get('tema') or d}"
    if not FECHA.match(str(d["publicado"])):
        return None, f"publicado debe ser AAAA-MM-DD: {d['publicado']!r}"
    if not str(d["enlace"]).startswith("https://"):
        return None, f"el enlace debe empezar con https://: {d['enlace']!r}"
    return {"tema": d["tema"], "publicado": d["publicado"], "capturado": d.get("capturado") or hoy().isoformat(),
            "medio": d["medio"], "quien": d.get("quien", ""), "titular": d.get("titular", ""), "que": d["que"],
            "cita": d.get("cita", ""), "enlace": d["enlace"], "origen": d["origen"], "nodo": d.get("nodo", "")}, None


def _nodo_ok(nodo):
    return not nodo or (NODES / (nodo.split("/")[-1].removesuffix(".md") + ".md")).exists()


def agregar(datos, salir=True):
    """Agrega entradas. Devuelve [(id o None, tema)] en el orden recibido; None = omitida por enlace repetido.
    Con salir=False lanza ValueError en vez de terminar el proceso (lo usa black_horse.py)."""
    if isinstance(datos, dict):
        datos = [datos]
    hechas = filas()
    previos = {e for f in hechas for e in enlaces_de(f)}
    nums = {k: max([int(f["id"][2:]) for f in hechas if f["id"][0] == k] or [0]) for k in "SN"}
    txt = ARCHIVO.read_text(encoding="utf-8")
    res = []
    for d in datos:
        tipo = _tipo_de(d)
        fila, err = _validar(d, tipo)
        if err:
            if salir:
                sys.exit(err)
            raise ValueError(err)
        if not _nodo_ok(fila.get("nodo", "")):
            err = f"el nodo {fila['nodo']} no existe"
            if salir:
                sys.exit(err)
            raise ValueError(err)
        k = "S" if tipo == "social" else "N"
        links = re.findall(r"https?://[^\s·]+", celda(fila.get("enlaces") or fila.get("enlace")))
        if links and set(links) <= previos:
            print(f"omitida (ya está en el archivo por su enlace): {fila['tema']}")
            res.append((None, fila["tema"]))
            continue
        nums[k] += 1
        fila["id"] = f"{k}-{nums[k]}"
        linea = "| " + " | ".join(celda(fila[c]) for c in COLS[k]) + " |"
        txt = _insertar(txt, SECCION[k], linea)
        previos |= set(links)
        res.append((fila["id"], fila["tema"]))
    ARCHIVO.write_text(txt, encoding="utf-8")
    return res


def _insertar(txt, seccion, linea):
    a = txt.index(seccion)
    b = txt.find("\n## ", a + len(seccion))
    b = len(txt) if b < 0 else b
    return txt[:a] + txt[a:b].rstrip("\n") + "\n" + linea + "\n" + ("\n" if b < len(txt) else "") + txt[b:].lstrip("\n")


def recientes(dias=60, hasta=None):
    """Entradas capturadas en los últimos `dias` días (incluido el día de corte)."""
    hasta = hasta or hoy()
    lim = (hasta - dt.timedelta(days=dias)).isoformat()
    return [f for f in filas() if lim <= f.get("capturado", "") <= hasta.isoformat()]


def codice_no_riguroso():
    """Fichas del códice posteriores al corte con rigor D, E o sin rigor: deberían haber venido aquí."""
    out = []
    for ln in CODICE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| F-(\d+) \|", ln)
        if not m or int(m.group(1)) <= CORTE_CODICE:
            continue
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        r = re.search(r"[🟢🔵🟡🟠🔴] ?([A-E])", c[4] if len(c) > 4 else "")
        if not r or r.group(1) not in RIGUROSO:
            out.append({"id": f"F-{m.group(1)}", "rigor": r.group(1) if r else "?", "titulo": c[3] if len(c) > 3 else ""})
    return out


def check():
    errores, vistos = [], set()
    for f in filas():
        if f["id"] in vistos:
            errores.append(f"{f['id']} repetido")
        vistos.add(f["id"])
        if not FECHA.match(f.get("capturado", "")):
            errores.append(f"{f['id']}: fecha de captura inválida")
        if f["tipo"] == "social":
            if f["instalacion"] not in set(NIVEL.values()):
                errores.append(f"{f['id']}: instalación inválida")
            if f["validacion"] not in VALID:
                errores.append(f"{f['id']}: validación inválida")
            req = ("tema", "dice", "enlaces", "origen")
        else:
            if not FECHA.match(f.get("publicado", "")):
                errores.append(f"{f['id']}: fecha de publicación inválida")
            if not f.get("enlace", "").startswith("https://"):
                errores.append(f"{f['id']}: enlace inválido")
            req = ("tema", "medio", "que", "enlace", "origen")
        for k in req:
            if not f.get(k):
                errores.append(f"{f['id']}: falta {k}")
        if not _nodo_ok(f.get("nodo", "")):
            errores.append(f"{f['id']}: el nodo {f['nodo']} no existe")
    n = {t: sum(1 for f in filas() if f["tipo"] == t) for t in ("prensa", "social")}
    if errores:
        print("\n".join(errores))
        return 1
    print(f"sin problemas ({n['prensa']} de prensa, {n['social']} de redes y foros)")
    malas = codice_no_riguroso()
    if malas:
        print(f"aviso: {len(malas)} ficha(s) del códice posteriores a F-{CORTE_CODICE} no son rigurosas y deberían estar en "
              "el archivo social: " + ", ".join(f"{m['id']} ({m['rigor']})" for m in malas))
    return 0


# ---------- vista para el portal (social.html) ----------
CSS = """:root{--bg:#fafaf7;--fg:#141414;--g2:#5c5c57;--g3:#d4d4ce;--hair:#d6d6cf;--acc:#ff3b00;
--sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Inter,"Helvetica Neue",Arial,sans-serif;
--code:ui-monospace,"SF Mono",Menlo,Consolas,monospace;--logo:Impact,'Arial Black',sans-serif}
@media(prefers-color-scheme:dark){:root{--bg:#101010;--fg:#efeee9;--g2:#a3a29c;--g3:#3a3a37;--hair:#30302d}}
*{box-sizing:border-box;border-radius:0}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 var(--sans)}
header{border-bottom:3px solid var(--fg);padding:18px 20px 14px;display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 24px}
h1{font:900 clamp(48px,11vw,96px)/.85 var(--logo);margin:0;letter-spacing:-.04em}
header p{margin:0;font:12px var(--code);text-transform:uppercase;color:var(--g2)}
main{max-width:980px;margin:0 auto;padding:0 20px 40px}
h2{font:700 19px/1.2 var(--sans);margin:28px 0 8px;padding-bottom:6px;border-bottom:3px solid var(--fg)}
.intro{color:var(--g2);margin:16px 0}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
.c{border:1px solid var(--hair);margin:-1px 0 0 -1px;padding:12px 14px}.big{font:700 40px/1 var(--sans);letter-spacing:-.03em}
.lab{font:700 12px var(--code);text-transform:uppercase;margin-top:4px}
.f{border:1px solid var(--hair);padding:10px 12px;margin:-1px 0 0}.f .m{font:12px var(--code);color:var(--g2)}
.f b{font-weight:650}.f a{color:inherit}.f q{display:block;color:var(--g2);font-size:13px;margin-top:4px}
.tag{font:11px var(--code);border:1px solid var(--fg);padding:0 5px;margin-right:6px;text-transform:uppercase}
input{width:100%;font:15px var(--sans);padding:8px 10px;border:1px solid var(--fg);background:var(--bg);color:var(--fg);margin:8px 0}
footer{font:11px var(--code);color:var(--g2);border-top:1px solid var(--hair);padding:10px 20px}"""


def html(dias=60):
    fs = sorted(filas(), key=lambda f: (fecha_de(f), f["id"]), reverse=True)
    rec = recientes(dias)
    temas = {}
    for f in fs:
        temas[f["tema"]] = temas.get(f["tema"], 0) + 1

    def tarjeta(f):
        if f["tipo"] == "prensa":
            tit = f["titular"] or f["que"][:120]
            cuerpo = (f"<b>{E(tit)}</b><div>{E(f['que'])}</div>" + (f"<q>{E(f['cita'][:400])}</q>" if f["cita"] else ""))
            meta = f"{E(f['medio'])}{' · ' + E(f['quien']) if f['quien'] else ''} · publicado {E(f['publicado'])}"
            links = f'<a href="{E(f["enlace"])}" rel="noopener">{E(f["enlace"].split("/")[2])}</a>'
        else:
            cuerpo = f"<b>{E(f['tema'])}</b><div>{E(f['dice'])}</div>"
            meta = f"{E(f['plataformas'])} · {E(f['instalacion'])} · {E(f['validacion'])} · capturado {E(f['capturado'])}"
            links = " · ".join(f'<a href="{E(u)}" rel="noopener">{E(u.split("/")[2])}</a>' for u in enlaces_de(f))
        etiqueta = "prensa" if f["tipo"] == "prensa" else "redes"
        busca = E(" ".join(str(v) for v in f.values()).lower())
        return (f'<article class="f" data-b="{busca}"><div class="m"><span class="tag">{E(f["id"])} · {etiqueta}</span>'
                f'{E(f["tema"]) if f["tipo"] == "prensa" else ""}</div>{cuerpo}<div class="m">{meta} · {links}</div></article>')

    np = sum(1 for f in fs if f["tipo"] == "prensa")
    ns = len(fs) - np
    cards = "".join(tarjeta(f) for f in fs) or "<p>Todavía no hay nada.</p>"
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Archivo social · Mu</title>
<style>{CSS}</style></head><body>
<header><h1>MU</h1><p>Archivo social · prensa y redes · al {hoy().isoformat()}</p></header>
<main>
<p class="intro">Lo que se dice de los temas de Mu en la prensa, las redes, los foros y las reseñas. Al códice solo entran
fuentes rigurosas (oficiales, con método o revisadas por pares); lo demás viene aquí. <b>Nada de esto respalda una
respuesta de Mu:</b> sirve para saber qué circula y qué cree o teme la gente.</p>
<div class="g"><div class="c"><div class="big">{len(fs)}</div><div class="lab">en el archivo</div></div>
<div class="c"><div class="big">{np}</div><div class="lab">prensa y noticias</div></div>
<div class="c"><div class="big">{ns}</div><div class="lab">redes y foros</div></div>
<div class="c"><div class="big">{len(rec)}</div><div class="lab">últimos {dias} días</div></div></div>
<h2>Todo, lo más reciente primero</h2>
<input type="search" id="q" placeholder="Filtrar por tema, medio o palabra" aria-label="Filtrar el archivo social">
<div id="l">{cards}</div>
</main>
<footer>Generado por research/grafo/archivo_social.py desde research/fuentes/archivo_social.md · {len(temas)} temas</footer>
<script>document.getElementById("q").addEventListener("input",e=>{{const q=e.target.value.toLowerCase().trim();
for(const a of document.querySelectorAll("#l .f"))a.hidden=!!q&&!a.dataset.b.includes(q);}});</script>
</body></html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("agregar"); a.add_argument("--json", required=True)
    l = sp.add_parser("listar"); l.add_argument("--tipo", choices=("prensa", "social")); l.add_argument("--tema")
    l.add_argument("--dias", type=int)
    r = sp.add_parser("recientes"); r.add_argument("--dias", type=int, default=60); r.add_argument("--json", action="store_true")
    sp.add_parser("check")
    h = sp.add_parser("html"); h.add_argument("--out", required=True)
    x = ap.parse_args()
    if x.cmd == "agregar":
        raw = sys.stdin.read() if x.json == "-" else Path(x.json).read_text(encoding="utf-8")
        res = agregar(json.loads(raw))
        ids = [i for i, _ in res if i]
        print(f"ok: {len(ids)} entrada(s) agregada(s): {', '.join(ids) or 'ninguna'}")
    elif x.cmd in ("listar", "recientes"):
        fs = recientes(x.dias) if x.dias else filas()
        if x.cmd == "listar":
            fs = [f for f in fs if (not x.tipo or f["tipo"] == x.tipo) and (not x.tema or x.tema.lower() in f["tema"].lower())]
        if getattr(x, "json", False):
            print(json.dumps(fs, ensure_ascii=False, indent=1))
            return
        for f in fs:
            txt = f.get("que") or f.get("dice") or ""
            extra = f["medio"] if f["tipo"] == "prensa" else f"{f['instalacion']} · {f['validacion']}"
            print(f"{f['id']} · {fecha_de(f)} · {f['tema']} · {extra} · {txt[:120]}")
    elif x.cmd == "html":
        Path(x.out).parent.mkdir(parents=True, exist_ok=True)
        Path(x.out).write_text(html(), encoding="utf-8")
        print(f"ok: {x.out}")
    else:
        sys.exit(check())


if __name__ == "__main__":
    main()
