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


def cmd_sorteo(seed=None):
    rnd = random.Random(seed)
    led, ya = ledger(), leidas()
    pend = {n: v for n, v in led.items() if n not in ya}
    elegidas = []

    def mejor(cands):
        cands = [n for n in cands if n in pend and n not in elegidas]
        if not cands:
            return None
        top = min(ORDEN.find(pend[n]["rigor"]) if pend[n]["rigor"] in ORDEN else 9 for n in cands)
        return rnd.choice([n for n in cands if (ORDEN.find(pend[n]["rigor"]) if pend[n]["rigor"] in ORDEN else 9) == top])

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
    # 2) backlog de Mu
    for peso, tema, claves in backlog_claves():
        cands = [n for n, v in pend.items() if sum(k[:6] in v["texto"].lower() for k in claves) >= min(2, len(claves))]
        n = mejor(cands)
        if n:
            elegidas.append(n)
            print(f"2. F-{n} ({pend[n]['rigor']}) — tema del backlog de Mu sin cobertura completa: {tema}")
            break
    else:
        print("2. (ningún tema del backlog con fuentes sin leer)")
    # 3) azar por rigor
    for r in ORDEN:
        nivel_r = [n for n, v in pend.items() if v["rigor"] == r and n not in elegidas]
        if nivel_r:
            n = rnd.choice(nivel_r)
            elegidas.append(n)
            print(f"3. F-{n} ({r}) — azar dentro del nivel de rigor vigente ({len(nivel_r)} pendientes en {r})")
            break
    # completar si faltó alguna
    while len(elegidas) < 3:
        n = mejor(list(pend))
        if not n:
            break
        elegidas.append(n)
        print(f"+. F-{n} ({pend[n]['rigor']}) — relleno por rigor")
    print("Antes de buscar en la web, revisar si hay texto completo en research/fuentes/textos/ (F-n.pdf / F-n.txt).")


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
    print(f"Pendientes para cronista abiertos: {abiertas}")
    cs = casos()
    print(f"Casos de intuición: {len(cs)} ({sum(c['lectura'] == 'completa' for c in cs)} de lectura completa)")


def cmd_cerrar():
    led = ledger()
    FOTO.write_text(json.dumps({"fecha": dt.date.today().isoformat(), "tope": max(led), "ids": sorted(led)}) + "\n",
                    encoding="utf-8")
    print(f"ok: foto del ledger guardada ({len(led)} fuentes, tope F-{max(led)})")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("estado", "reto", "sorteo", "madres", "cerrar"):
        sys.exit(__doc__)
    c = sys.argv[1]
    if c == "sorteo":
        seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else None
        cmd_sorteo(seed)
    else:
        {"estado": cmd_estado, "reto": cmd_reto, "madres": cmd_madres, "cerrar": cmd_cerrar}[c]()


if __name__ == "__main__":
    main()
