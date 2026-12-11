#!/usr/bin/env python3
"""Herramienta de la rutina diaria de El Lobo (solo stdlib).

Comandos:
  estado   ¿cambió el ledger desde la última entrada de la Bitácora?, predicciones vencidas,
           pendientes para `cronista` abiertos, solidez de las lecturas. Correr primero, cada día.
  reto     qué tesis toca retar hoy (nunca retada y de mayor confianza primero; si no, la de reto más viejo).
  sorteo   las 3 lecturas del día: (1) fuente que sostiene una tesis de confianza media o baja,
           (2) fuente sobre un tema del backlog de Mu con cobertura parcial o nula, (3) una al azar
           por orden de rigor (A→E). Todas sin leer por El Lobo. `--seed N` para repetir.
  cerrar   al final de la corrida: guarda la foto del ledger (cuántas fuentes y tope) en ultimo_ledger.json,
           para que `estado` sepa mañana si entró algo nuevo.
  madres   regenera la sección "🧠 Intuición acumulada" de opinion_experto.md a partir de
           madres.json + intuiciones_casos.md (cada caso declara su "Heurística madre").

Lo que El Lobo deja en Mu (desde 2026-12-11). Cada comando anota lo que hizo en aportes_mu.md:
  pendientes            los avisos para `cronista` que toca cerrar hoy (los 2 más viejos) y qué se puede hacer con cada uno.
  leida F-n NIVEL       NIVEL = completa | resumen. Registra en fichas_meta.json cómo se leyó la ficha (solo sube de nivel).
  aporte F-n NODO "…"   agrega el hallazgo, en una frase, a la sección "🐺 Aportes de El Lobo" del nodo, con el rigor y el
                        nivel de lectura. Solo con lectura completa o resumen oficial: una lectura débil no entra a Mu.
  destino F-n           a qué nodo va un aporte: los que ya citan la ficha o, si ninguno, los más cercanos por tema.
  cita F-n "qué y contra qué"
                        anota una corrección de autor, año, revista, volumen o DOI hecha en el registro tras verificarla
                        contra el resumen oficial (la excepción permanente de CLAUDE.md). Nada más se corrige sin permiso.
  vigencia F-n ESTADO [F-m] "por qué"
                        ESTADO = reemplazada (por F-m) | no_usar. Cuando un reto muestra que un dato caducó o que una
                        cifra no tiene origen. Solo puede bajar el respaldo; queda "por confirmar" para el dueño.
  guardia               corre el examen de búsqueda sin navegador y falla si Mu encuentra peor que en la última corrida
                        registrada. Si falla, se deshacen los aportes del día. No deja rastro en el historial del examen.

Uso: python research/lobo/lobo.py <comando>
"""
import datetime as dt
import json
import random
import re
import sys
from pathlib import Path

LOBO = Path(__file__).resolve().parent
ROOT = LOBO.parent.parent
OPINION = LOBO / "opinion_experto.md"
CASOS = LOBO / "intuiciones_casos.md"
MADRES = LOBO / "madres.json"
LEIDAS = LOBO / "fuentes_leidas_lobo.md"
RETOS = LOBO / "retos.md"
PRED = LOBO / "predicciones.md"
PEND = LOBO / "pendientes_cronista.md"
LEDGER = ROOT / "research" / "fuentes" / "codice.md"
FOTO = LOBO / "ultimo_ledger.json"
BACKLOG = ROOT / "research" / "garaje" / "backlog_temas.md"
META = ROOT / "research" / "fuentes" / "fichas_meta.json"
NODES = ROOT / "research" / "_nodes"
ALMA = ROOT / "research" / "alma.md"
APORTES = LOBO / "aportes_mu.md"
EXAMEN = ROOT / "research" / "grafo" / "examen"
SECCION = "## 🐺 Aportes de El Lobo"
NIVEL_LECTURA = {"sin_dato": 0, "ficha": 0, "fragmento": 1, "resumen": 2, "completa": 3}
CITA = r"autor|autoría|año\b|revista|volumen|doi"  # se corrigen sin preguntar si se verifican contra el resumen oficial
EVIDENCIA = r"réplica|replica|meta-?análisis|metaanálisis|sin el |falta (el|la) "  # otra fuente: se registra como ficha nueva

RIGOR = {"🟢": "A", "🔵": "B", "🟡": "C", "🟠": "D", "🔴": "E"}
ORDEN = "ABCDE"


def leer(p):
    return p.read_text(encoding="utf-8") if p.exists() else ""


# ---------- ledger ----------
def ledger():
    """{n: {"rigor": "A".."E", "texto": fila}} de research/fuentes/codice.md."""
    out = {}
    for l in leer(LEDGER).splitlines():
        m = re.match(r"^\| F-(\d+) \|", l)
        if not m:
            continue
        cols = l.split("|")
        rig = next((RIGOR[e] for e in RIGOR if e in (cols[5] if len(cols) > 5 else "")), "?")
        out[int(m.group(1))] = {"rigor": rig, "texto": l}
    return out


def leidas():
    return {int(n) for n in re.findall(r"(?m)^\| F-(\d+) \|", leer(LEIDAS))}


# ---------- tesis ----------
NIVEL_CONF = [("baja", 1), ("media-baja", 2), ("media", 3), ("media-alta", 4), ("alta", 5)]


def nivel(conf):
    c = conf.lower()
    first = re.split(r"[;(—,.]", c)[0]
    for k, v in sorted(NIVEL_CONF, key=lambda x: -len(x[0])):
        if k in first:
            return v
    return 3


def tesis():
    txt = leer(OPINION)
    sec = txt.split("## 🎯 Tesis vigentes")[1].split("\n## ")[0] if "## 🎯" in txt else ""
    out = []
    for blk in re.split(r"(?m)^### ", sec)[1:]:
        m = re.match(r"(\d+)\. (.+)", blk)
        if not m:
            continue
        conf = re.findall(r"\*\*Confianza:\*\*\s*(.+)", blk)
        act = re.findall(r"\*\*Actualizado:\*\*\s*(\d{4}-\d\d-\d\d)", blk)
        ev = re.findall(r"\*\*Evidencia:\*\*([\s\S]*?)(?:\n- \*\*|\Z)", blk)
        out.append({"n": int(m.group(1)), "titulo": m.group(2).strip(),
                    "confianza": conf[-1].strip() if conf else "", "nivel": nivel(conf[-1]) if conf else 3,
                    "actualizado": max(act) if act else "",
                    "fuentes": sorted({int(x) for x in re.findall(r"F-(\d+)", " ".join(ev) or blk)})})
    return out


# ---------- casos ----------
def casos():
    txt = leer(CASOS)
    out = []
    for blk in re.split(r"(?m)^### ", txt)[1:]:
        m = re.match(r"(\d+)\. (.+)", blk)
        if not m:
            continue
        madre = re.search(r"\*\*Heurística madre:\*\*\s*(\d+)", blk)
        lect = re.search(r"\*\*Lectura:\*\*\s*(\w+)", blk)
        fuente = re.search(r"\*\*Fuentes?:\*\*(.*)", blk)
        fecha = re.search(r"\*\*Leído a fondo:\*\*\s*(\d{4}-\d\d-\d\d)", blk)
        out.append({"n": int(m.group(1)), "titulo": m.group(2).strip(),
                    "madre": int(madre.group(1)) if madre else None,
                    "lectura": (lect.group(1).lower() if lect else "sin dato").replace("debil", "débil"),
                    "fuentes": [int(x) for x in re.findall(r"F-(\d+)", fuente.group(1))] if fuente else [],
                    "fecha": fecha.group(1) if fecha else ""})
    return out


def madres_con_casos():
    ms = json.loads(leer(MADRES))["madres"]
    cs = casos()
    for m in ms:
        m["casos"] = [c for c in cs if c["madre"] == m["n"]]
    return ms, cs


def cmd_madres():
    led = ledger()
    ms, cs = madres_con_casos()
    sin = [c["n"] for c in cs if c["madre"] is None]
    if sin:
        sys.exit(f"casos sin heurística madre: {sin}")
    debiles = sum(c["lectura"] == "débil" for c in cs)
    completas = sum(c["lectura"] == "completa" for c in cs)
    L = ["## 🧠 Intuición acumulada", "",
         f"> {len(ms)} heurísticas madre destiladas de {len(cs)} casos de lectura (detalle de cada caso en",
         "> `research/lobo/intuiciones_casos.md`). Una tesis es una apuesta de negocio con evidencia y confianza;",
         "> una heurística madre es una regla de juicio que sirve para cualquier evaluación. **Solidez:** un caso",
         "> leído solo por búsqueda o resumen es *provisional*; una madre pasa a *firme* cuando al menos dos de",
         f"> sus casos vienen de lectura completa. Hoy: {completas} casos de lectura completa, {debiles} débiles,",
         f"> {len(cs) - completas - debiles} sin dato. Sección generada con `python research/lobo/lobo.py madres`",
         "> a partir de `research/lobo/madres.json`: no editar a mano.", ""]
    for m in ms:
        cc = m["casos"]
        fu = []
        for c in cc:
            for f in c["fuentes"]:
                if f not in [x for x, _ in fu]:
                    fu.append((f, led.get(f, {}).get("rigor", "?")))
        fu.sort(key=lambda x: (ORDEN.find(x[1]) if x[1] in ORDEN else 9, x[0]))
        comp = sum(c["lectura"] == "completa" for c in cc)
        sol = "firme" if comp >= 2 else "provisional"
        ult = max(cc, key=lambda c: (c["fecha"], c["n"])) if cc else None
        L += [f"### {m['n']}. {m['titulo']}", m["enunciado"], f"**Cómo se usa:** {m['uso']}",
              f"- **Casos ({len(cc)}):** " + ", ".join(str(c["n"]) for c in cc),
              "- **Fuentes más sólidas:** " + ", ".join(f"F-{f} ({r})" for f, r in fu[:6]),
              f"- **Solidez:** {sol} — {comp} de {len(cc)} casos con lectura completa",
              (f"- **Último caso:** {ult['n']} ({ult['fecha']})" if ult else "- **Último caso:** —"), ""]
    txt = leer(OPINION)
    a = txt.index("## 🧠 Intuición acumulada")
    b = txt.index("\n## ", a + 5) + 1
    OPINION.write_text(txt[:a] + "\n".join(L) + "\n" + txt[b:], encoding="utf-8")
    print(f"ok: {len(ms)} madres, {len(cs)} casos ({completas} completas, {debiles} débiles)")


# ---------- reto ----------
def retos():
    out = {}
    for l in leer(RETOS).splitlines():
        m = re.match(r"^\| (\d+) \|", l)
        if m:
            c = [x.strip() for x in l.strip("|").split("|")]
            out[int(m.group(1))] = {"ultimo": c[2] if len(c) > 2 and re.match(r"\d{4}", c[2]) else "", "fila": l}
    return out


def cmd_reto():
    ts, rs = tesis(), retos()
    nunca = [t for t in ts if not rs.get(t["n"], {}).get("ultimo")]
    if nunca:
        t = sorted(nunca, key=lambda t: (-t["nivel"], t["actualizado"], t["n"]))[0]
        motivo = "nunca retada; mayor confianza y actualización más vieja entre las no retadas"
    else:
        t = sorted(ts, key=lambda t: (rs[t["n"]]["ultimo"], -t["nivel"]))[0]
        motivo = f"reto más viejo ({rs[t['n']]['ultimo']})"
    print(f"Reto de hoy: tesis {t['n']} — {t['titulo']}")
    print(f"  confianza: {t['confianza'][:160]}")
    print(f"  actualizada: {t['actualizado']} · fuentes: {', '.join('F-%d' % f for f in t['fuentes'][:12])}")
    print(f"  motivo: {motivo}")
    print("  tarea: buscar a propósito evidencia EN CONTRA (ledger primero, luego web). Si cae, bajar confianza.")


# ---------- sorteo ----------
def backlog_claves():
    out = []
    for l in leer(BACKLOG).splitlines():
        m = re.match(r"^\| ([a-z0-9_]+) \| (\d+) \| (\d+) \| (\d+) \|", l)
        if m and int(m.group(3)) + int(m.group(4)) > 0:
            peso = 2 * int(m.group(3)) + int(m.group(4))
            claves = [w for w in m.group(1).split("_") if len(w) > 3]
            out.append((peso, m.group(1), claves))
    return sorted(out, reverse=True)


def meta_fichas():
    try:
        return json.loads(leer(META))["fichas"]
    except (ValueError, KeyError):
        return {}


def citas_en_nodos():
    """{n: [nodos que citan F-n]}."""
    out = {}
    for p in sorted(NODES.glob("*.md")):
        for n in set(int(x) for x in re.findall(r"\bF-(\d{1,4})\b", leer(p))):
            out.setdefault(n, []).append(p.stem)
    return out


def cmd_sorteo(seed=None):
    """Las 3 lecturas del día apuntan a lo que más le sirve a Mu."""
    rnd = random.Random(seed)
    led, ya, M = ledger(), leidas(), meta_fichas()
    pend = {n: v for n, v in led.items() if n not in ya and M.get(f"F-{n}", {}).get("estado", "vigente") == "vigente"}
    elegidas = []
    rk = lambda n: ORDEN.find(pend[n]["rigor"]) if pend[n]["rigor"] in ORDEN else 9
    local = lambda n: M.get(f"F-{n}", {}).get("contexto") == "peru" or "seguros" in M.get(f"F-{n}", {}).get("temas", [])

    def mejor(cands):
        cands = [n for n in cands if n in pend and n not in elegidas]
        if not cands:
            return None
        top = min(rk(n) for n in cands)
        return rnd.choice([n for n in cands if rk(n) == top])

    # 1) tesis de confianza media o baja
    ts = sorted([t for t in tesis() if t["nivel"] <= 4], key=lambda t: (t["nivel"], t["n"]))
    for t in ts:
        n = mejor(t["fuentes"])
        if n:
            elegidas.append(n)
            print(f"1. F-{n} ({pend[n]['rigor']}) — sostiene la tesis {t['n']} (confianza {t['confianza'][:40]}…)")
            break
    else:
        print("1. (ninguna tesis de confianza media o baja tiene fuentes sin leer)")
    # 2) hueco de Mu: fuente A-B que Mu ya usa en sus nodos pero de la que solo tiene la ficha o un fragmento.
    #    Leer su resumen oficial sube la lectura en fichas_meta y le permite al Criterio darla por firme.
    cit = citas_en_nodos()
    flojas = [n for n in pend if pend[n]["rigor"] in "AB" and n in cit
              and NIVEL_LECTURA.get(M.get(f"F-{n}", {}).get("lectura", "sin_dato"), 0) < 2]
    if flojas:
        peso = lambda n: (len(cit[n]) + (2 if local(n) else 0), -rk(n))
        top = max(peso(n) for n in flojas)
        n = rnd.choice([x for x in flojas if peso(x) == top])
        elegidas.append(n)
        print(f"2. F-{n} ({pend[n]['rigor']}) — hueco de Mu: la citan {len(cit[n])} nodo(s) ({', '.join(cit[n][:3])}) "
              f"y hoy solo se tiene {M.get(f'F-{n}', {}).get('lectura', 'sin_dato')}"
              + (" · Perú o seguros" if local(n) else "") + f" ({len(flojas)} así)")
    else:
        for peso_, tema, claves in backlog_claves():
            cands = [n for n, v in pend.items() if sum(k[:6] in v["texto"].lower() for k in claves) >= min(2, len(claves))]
            n = mejor(cands)
            if n:
                elegidas.append(n)
                print(f"2. F-{n} ({pend[n]['rigor']}) — tema del backlog de Mu sin cobertura completa: {tema}")
                break
        else:
            print("2. (sin huecos de Mu con fuentes sin leer)")
    # 3) Perú o seguros: donde trabaja el equipo y donde Mu tiene menos evidencia leída a fondo
    n = mejor([x for x in pend if local(x)])
    if n:
        elegidas.append(n)
        print(f"3. F-{n} ({pend[n]['rigor']}) — Perú o seguros ({sum(local(x) for x in pend)} sin leer)")
    # completar si faltó alguna: azar dentro del nivel de rigor vigente
    for r in ORDEN:
        if len(elegidas) >= 3:
            break
        nivel_r = [n for n, v in pend.items() if v["rigor"] == r and n not in elegidas]
        while nivel_r and len(elegidas) < 3:
            n = rnd.choice(nivel_r)
            nivel_r.remove(n)
            elegidas.append(n)
            print(f"+. F-{n} ({r}) — azar dentro del nivel de rigor vigente")
    print("Antes de buscar en la web, revisar si hay texto completo en research/fuentes/textos/ (F-n.pdf / F-n.txt).")
    print("Al terminar cada lectura: `lobo.py leida F-n resumen|completa` si se leyó el resumen oficial o el texto completo,")
    print("y `lobo.py aporte F-n <nodo> \"hallazgo\"` si agrega algo que el nodo no dice (`lobo.py destino F-n` sugiere el nodo).")


# ---------- aportes a Mu ----------
def hoy():
    return dt.date.today().isoformat()


def anotar(tipo, fid, que, estado="aplicado"):
    if not APORTES.exists():
        APORTES.write_text(
            "# 🐺 Lo que El Lobo le deja a Mu\n\n"
            "> Un registro por cambio que la rutina diaria de El Lobo hace en Mu (lo escribe `research/lobo/lobo.py`).\n"
            "> Tipos: **cita** (autor, año, revista, volumen o DOI corregidos en el registro tras verificarlos contra el\n"
            "> resumen oficial), **lectura** (cómo se leyó la ficha, en `research/fuentes/fichas_meta.json`), **nodo** (un\n"
            "> hallazgo agregado a la sección \"🐺 Aportes de El Lobo\" de un nodo) y **vigencia** (una ficha marcada como\n"
            "> reemplazada o como cifra que no debe usarse). Las de vigencia quedan *por confirmar* hasta que el dueño las\n"
            "> revise; para deshacer una, basta revertir el commit del día.\n\n"
            "| Fecha | Tipo | Fuente | Qué cambió | Estado |\n|---|---|---|---|---|\n", encoding="utf-8")
    with APORTES.open("a", encoding="utf-8") as f:
        f.write(f"| {hoy()} | {tipo} | {fid} | {que.replace('|', '/')} | {estado} |\n")


def fid_ok(x):
    m = re.fullmatch(r"F-(\d{1,4})", x or "")
    if not m or int(m.group(1)) not in ledger():
        sys.exit(f"{x}: no existe en el registro de fuentes")
    return x


def guardar_meta(M):
    META.write_text(json.dumps(M, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def cmd_leida(args):
    if len(args) < 2 or args[1] not in ("completa", "resumen"):
        sys.exit("uso: lobo.py leida F-n completa|resumen")
    fid, nivel_ = fid_ok(args[0]), args[1]
    M = json.loads(leer(META))
    e = M["fichas"].get(fid)
    if e is None:
        sys.exit(f"{fid} no está en fichas_meta.json: correr research/grafo/fichas_meta.py prellenar")
    antes = e.get("lectura", "sin_dato")
    if NIVEL_LECTURA[nivel_] <= NIVEL_LECTURA.get(antes, 0):
        print(f"sin cambio: {fid} ya figura como '{antes}'")
        return
    e["lectura"] = nivel_
    e["revisado"] = sorted(set(e.get("revisado", [])) | {"lectura", "nota"})
    e["nota"] = (e.get("nota", "") + f" Lectura '{nivel_}' registrada por El Lobo el {hoy()}.").strip()
    guardar_meta(M)
    anotar("lectura", fid, f"{antes} → {nivel_}")
    print(f"ok: {fid} {antes} → {nivel_}")


def destinos(fid):
    n = int(fid[2:])
    cit = citas_en_nodos().get(n, [])
    if cit:
        return cit, "ya la citan"
    import math
    cols = ledger()[n]["texto"].split("|")
    fila = " ".join(cols[3:7]).lower()  # autor, año, título, rigor, resumen
    claves = {w[:6] for w in re.findall(r"[a-záéíóúñ]{6,}", fila)}
    textos = {p.stem: leer(p).lower() for p in NODES.glob("*.md")}
    df = {k: sum(k in t for t in textos.values()) for k in claves}
    N = len(textos)
    raras = {k: math.log(N / df[k]) for k in claves if 0 < df[k] <= N / 2}  # las palabras que están en todos no orientan
    punt = sorted(((round(sum(v for k, v in raras.items() if k in t), 1), s_) for s_, t in textos.items()), reverse=True)
    return [s_ for v, s_ in punt[:3] if v > 0], "cercanos por tema (ninguno la cita aún)"


def cmd_destino(args):
    fid = fid_ok(args[0] if args else "")
    ns, por = destinos(fid)
    print(f"{fid} → {', '.join(ns) or '(ningún nodo cercano: no agregar, anotar en la Bitácora)'} [{por}]")


def cmd_aporte(args):
    if len(args) < 3:
        sys.exit('uso: lobo.py aporte F-n <nodo> "hallazgo en una frase"')
    fid, nodo, texto = fid_ok(args[0]), args[1].removesuffix(".md"), " ".join(args[2:]).strip()
    p = NODES / f"{nodo}.md"
    if not p.exists():
        sys.exit(f"{nodo}: no existe ese nodo en research/_nodes/")
    m = meta_fichas().get(fid, {})
    lec = m.get("lectura", "sin_dato")
    if NIVEL_LECTURA.get(lec, 0) < 2:
        sys.exit(f"{fid} figura como '{lec}': una lectura débil no entra a Mu. Si leíste el resumen oficial o el texto "
                 f"completo, primero `lobo.py leida {fid} resumen|completa`.")
    if m.get("estado", "vigente") != "vigente":
        sys.exit(f"{fid} está marcada como '{m.get('estado')}': no sostiene un aporte")
    if len(texto) < 30 or len(texto) > 400:
        sys.exit("el hallazgo va en una frase autoexplicativa de 30 a 400 caracteres")
    txt = leer(p)
    if SECCION in txt and re.search(rf"^- .*\b{fid}\b", txt.split(SECCION, 1)[1].split("\n## ", 1)[0], re.M):
        sys.exit(f"{nodo} ya tiene un aporte de El Lobo sobre {fid}")
    hoy_ = [l for l in leer(APORTES).splitlines() if l.startswith(f"| {hoy()} | nodo |")]
    if len(hoy_) >= 3:
        sys.exit("ya hay 3 aportes a nodos hoy: el resto va a la Bitácora")
    rig = ledger()[int(fid[2:])]["rigor"]
    leyenda = {"completa": "texto completo", "resumen": "resumen oficial"}[lec]
    linea = f"- **{hoy()} · {fid} ({rig}) · leído en {leyenda}:** {texto}"
    if SECCION not in txt:
        bloque = (f"{SECCION}\n\n> Hallazgos que la rutina diaria de El Lobo agregó al leer una fuente. Cada línea dice el "
                  f"rigor y cómo se leyó; no reemplaza el análisis del nodo. Registro: `research/lobo/aportes_mu.md`.\n\n")
        i = txt.find("\n## Conexiones")
        txt = (txt.rstrip() + "\n\n" + bloque + linea + "\n") if i < 0 else (txt[:i + 1] + bloque + linea + "\n\n" + txt[i + 1:])
    else:
        a = txt.index(SECCION)
        b = txt.find("\n## ", a + len(SECCION))
        b = len(txt) if b < 0 else b
        cuerpo = txt[a:b].rstrip("\n")
        txt = txt[:a] + cuerpo + "\n" + linea + "\n" + ("\n" if b < len(txt) else "") + txt[b:].lstrip("\n")
    txt = re.sub(r"(Última actualización:\s*)\d{4}-\d\d-\d\d", rf"\g<1>{hoy()}", txt, count=1)
    p.write_text(txt, encoding="utf-8")
    al = leer(ALMA)
    if al:
        al2 = re.sub(rf"(^\| `_nodes/{re.escape(nodo)}\.md` \|[^|]*\| )\d{{4}}-\d\d-\d\d", rf"\g<1>{hoy()}", al, count=1, flags=re.M)
        if al2 != al:
            ALMA.write_text(al2, encoding="utf-8")
    anotar("nodo", fid, f"{nodo}: {texto[:120]}")
    print(f"ok: aporte de {fid} en {nodo}")


def cmd_vigencia(args):
    if len(args) < 3 or args[1] not in ("reemplazada", "no_usar"):
        sys.exit('uso: lobo.py vigencia F-n reemplazada F-m "por qué"  |  lobo.py vigencia F-n no_usar "por qué"')
    fid = fid_ok(args[0])
    por = fid_ok(args[2]) if args[1] == "reemplazada" else None
    razon = " ".join(args[3:] if por else args[2:]).strip()
    if len(razon) < 20:
        sys.exit("di por qué en una frase (qué reto, qué fuente lo muestra)")
    if por == fid:
        sys.exit("una ficha no se reemplaza a sí misma")
    M = json.loads(leer(META))
    e = M["fichas"][fid]
    e["estado"] = "reemplazada" if por else "no_usar_como_dato"
    e["reemplazada_por"] = por
    e["revisado"] = sorted(set(e.get("revisado", [])) | {"estado", "reemplazada_por", "nota"})
    e["nota"] = f"El Lobo, {hoy()}: {razon} (por confirmar)"
    guardar_meta(M)
    anotar("vigencia", fid, (f"reemplazada por {por}: " if por else "cifra que no debe usarse: ") + razon, "por confirmar")
    print(f"ok: {fid} → {e['estado']}{' por ' + por if por else ''} (por confirmar)")


def cmd_cita(args):
    if len(args) < 2:
        sys.exit('uso: lobo.py cita F-n "qué dato se corrigió en el registro y contra qué resumen oficial se verificó"')
    fid, que = fid_ok(args[0]), " ".join(args[1:]).strip()
    if not re.search(CITA, que, re.I):
        sys.exit("solo autor, año, revista, volumen o DOI se corrigen sin autorización; lo demás va como propuesta")
    if not re.search(r"resumen oficial|abstract|doi\.org|pubmed|crossref|editorial|revista", que, re.I):
        sys.exit("di contra qué se verificó (resumen oficial, página de la revista, Crossref…)")
    anotar("cita", fid, que)
    print(f"ok: corrección de cita de {fid} anotada")


def cmd_pendientes():
    filas = [l for l in leer(PEND).splitlines() if re.match(r"^\| \d{4}-\d\d-\d\d \| F-\d+ \|.*\| abierto \|", l)]
    print(f"{len(filas)} avisos abiertos. Hoy toca cerrar estos (los más viejos):")
    for l in filas[:2]:
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        que = c[2]
        tipos = []
        if re.search(CITA, que, re.I):
            tipos.append("dato de cita (autor, año, revista, volumen, DOI): corregir en el registro solo si se verifica "
                         "contra el resumen oficial, y decir en la ficha contra qué se verificó")
        if re.search(EVIDENCIA, que, re.I):
            tipos.append("evidencia nueva: registrar la otra fuente como ficha nueva (formato de cronista) y, si cambia "
                         "algo, aporte al nodo")
        if not tipos or re.search(r"cifra|resultado|título|titulo|url|rigor|confirmar", que, re.I):
            tipos.append("requiere autorización (cifra, hallazgo, título, rigor o URL): verificar y dejar la propuesta "
                         "en la nota de cierre")
        tipo = "\n    → ".join(tipos)
        print(f"- {c[0]} · {c[1]} · {que[:160]}\n    → {tipo}")
    print("Cerrar cada fila cambiando 'abierto' por aplicado / descartado / requiere autorización, con una nota de cierre.")


def cmd_guardia():
    import subprocess, tempfile
    hist = EXAMEN / "historial.jsonl"
    previas = [json.loads(l) for l in leer(hist).splitlines() if l.strip()]
    base = next((h for h in reversed(previas) if h.get("tipo") == "recuperacion"
                 and h.get("resumen", {}).get("conjunto") == "fijo" and h.get("resumen", {}).get("motor") == "node"), None)
    copias = {p: leer(p) for p in (hist, EXAMEN / "RESULTADOS.md")}
    try:
        subprocess.run([sys.executable, str(ROOT / "research/grafo/preguntar/build_corpus.py")], check=True,
                       capture_output=True)
        r = subprocess.run([sys.executable, str(EXAMEN / "examen.py"), "recuperar", "--motor", "node",
                            "--etiqueta", "guardia-lobo"], capture_output=True, text=True)
    except (OSError, subprocess.CalledProcessError) as e:
        sys.exit(f"no se pudo correr el examen ({e}): hoy no se agregan aportes a nodos")
    finally:
        for p, t in copias.items():  # la guardia no deja rastro en el historial del examen
            p.write_text(t, encoding="utf-8")
    linea = next((l for l in r.stdout.splitlines() if l.startswith("{")), None)
    if r.returncode or not linea:
        sys.exit(f"el examen no corrió (¿falta node?): hoy no se agregan aportes a nodos\n{r.stderr[-400:]}")
    ahora = json.loads(linea)
    if not base:
        print("sin corrida previa con el motor node para comparar:", linea)
        return
    antes = base["resumen"]
    claves = ("nodo_correcto_pct", "fuente_clave_pct", "fuente_clave_top10_pct", "mrr_nodo", "mrr_fuente")
    peor = [f"{k} {antes.get(k)} → {ahora.get(k)}" for k in claves
            if antes.get(k) is not None and ahora.get(k) is not None and ahora[k] < antes[k]]
    print("examen de búsqueda: " + " · ".join(f"{k} {ahora.get(k)}" for k in claves)
          + f" · A-B sin resumen entre las 10 primeras {antes.get('ab_sin_resumen_en_top10')} → {ahora.get('ab_sin_resumen_en_top10')}")
    if peor:
        sys.exit("FALLA: Mu encuentra peor que en la última corrida (" + "; ".join(peor)
                 + "). Deshacer los aportes a nodos de hoy y anotarlo en la Bitácora.")
    print("ok: Mu encuentra igual o mejor que en la última corrida registrada")


# ---------- estado ----------
def ultima_bitacora():
    fechas = re.findall(r"(?m)^- \*\*(\d{4}-\d\d-\d\d)\*\*", leer(OPINION).split("## 📔 Bitácora")[-1])
    return max(fechas) if fechas else ""


def predicciones():
    out = []
    for l in leer(PRED).splitlines():
        if re.match(r"^\| P\d+ \|", l):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            out.append({"id": c[0], "fecha": c[1], "pred": c[2], "prob": c[3], "vence": c[4], "estado": c[7] if len(c) > 7 else ""})
    return out


def cmd_estado():
    hoy = dt.date.today().isoformat()
    led = ledger()
    ub = ultima_bitacora()
    foto = json.loads(leer(FOTO)) if FOTO.exists() else {}
    nuevas = sorted(set(led) - set(foto.get("ids", [])))
    cambio = bool(nuevas) if foto else True
    print(f"Ledger: {len(led)} fuentes, tope F-{max(led)}; foto anterior: {foto.get('fecha', 'n/d')} "
          f"({len(foto.get('ids', []))} fuentes)")
    print(f"Última entrada de la Bitácora: {ub or 'n/d'} → "
          + (f"EL LEDGER CAMBIÓ ({len(nuevas)} fuentes nuevas: {', '.join('F-%d' % n for n in nuevas[:15])}"
             f"{'…' if len(nuevas) > 15 else ''}): revisar tesis contra lo nuevo." if cambio else
             "sin cambios en el ledger: no revisar tesis; solo reto, lecturas y predicciones."))
    ps = predicciones()
    venc = [p for p in ps if p["estado"].lower().startswith("abierta") and p["vence"] <= hoy]
    print(f"Predicciones: {len(ps)} ({sum(p['estado'].lower().startswith('abierta') for p in ps)} abiertas); "
          f"vencidas por resolver hoy: {', '.join(p['id'] for p in venc) or 'ninguna'}")
    res = [p for p in ps if p["estado"].lower().startswith(("acertó", "falló"))]
    if res:
        brier = sum((float(p["prob"].rstrip("%")) / 100 - (1 if p["estado"].lower().startswith("acertó") else 0)) ** 2
                    for p in res) / len(res)
        print(f"  calibración (Brier, 0 = perfecto, 0,25 = azar): {brier:.3f} sobre {len(res)} resueltas")
    abiertas = len(re.findall(r"(?m)^\| \d{4}-\d\d-\d\d \| F-\d+ \|.*\| abierto \|", leer(PEND)))
    cerradas = len(re.findall(r"(?m)^\| \d{4}-\d\d-\d\d \| F-\d+ \|.*\| (aplicado|descartado|requiere autorización) \|", leer(PEND)))
    print(f"Pendientes para cronista: {abiertas} abiertos, {cerradas} cerrados (`lobo.py pendientes` dice cuáles tocan hoy)")
    ap = [l.split("|")[2].strip() for l in leer(APORTES).splitlines() if re.match(r"^\| \d{4}-", l)]
    print("Aportes a Mu: " + (", ".join(f"{t} {ap.count(t)}" for t in ("cita", "lectura", "nodo", "vigencia")) if ap else "ninguno aún")
          + f" · vigencias por confirmar: {sum(l.startswith('| 20') and l.rstrip().endswith('| por confirmar |') for l in leer(APORTES).splitlines())}")
    cs = casos()
    print(f"Casos de intuición: {len(cs)} ({sum(c['lectura'] == 'completa' for c in cs)} de lectura completa)")


def cmd_cerrar():
    led = ledger()
    FOTO.write_text(json.dumps({"fecha": dt.date.today().isoformat(), "tope": max(led), "ids": sorted(led)}) + "\n",
                    encoding="utf-8")
    print(f"ok: foto del ledger guardada ({len(led)} fuentes, tope F-{max(led)})")


def main():
    cmds = ("estado", "reto", "sorteo", "madres", "cerrar", "pendientes", "leida", "aporte", "destino", "vigencia", "guardia", "cita")
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    c = sys.argv[1]
    if c in ("leida", "aporte", "destino", "vigencia", "cita"):
        {"leida": cmd_leida, "aporte": cmd_aporte, "destino": cmd_destino, "vigencia": cmd_vigencia,
         "cita": cmd_cita}[c](sys.argv[2:])
    elif c in ("pendientes", "guardia"):
        {"pendientes": cmd_pendientes, "guardia": cmd_guardia}[c]()
    elif c == "sorteo":
        seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else None
        cmd_sorteo(seed)
    else:
        {"estado": cmd_estado, "reto": cmd_reto, "madres": cmd_madres, "cerrar": cmd_cerrar}[c]()


if __name__ == "__main__":
    main()
