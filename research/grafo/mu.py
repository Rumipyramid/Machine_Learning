#!/usr/bin/env python3
"""/Mu — panel brutalista del segundo cerebro (solo stdlib). Escribe research/grafo/mu.html e imprime un resumen.

Cada número sale de contar archivos (ver METRICAS.md). Sin índices compuestos inventados: titulares = cifras crudas.
Uso: python research/grafo/mu.py [--sin-git]
"""
import json, re, sys, subprocess, datetime as dt
from collections import Counter, defaultdict
from html import escape as E
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import build_grafo as bg
from fuente_titulos import FONT_FACE

REL = H / "relaciones"
SIN_GIT = "--sin-git" in sys.argv


def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True, cwd=H)
    return r.stdout.strip() if r.returncode == 0 else "n/d"


def pct(a, b):
    return round(100 * a / b) if b else 0


# ---------- datos ----------
nodes, outs, ledger = bg.load_now()
M = bg.compute(nodes, outs, ledger)
alma = bg.alma_dates()
lobo = bg.lobo_state()
tl = bg.ledger_timeline(ledger)
des = M["des"] or {"hyp": {}, "rules": 0, "rules_cited": 0, "scale": {}, "iterations": 0, "lines": 0}
audit = bg.audit(nodes, outs, ledger, M, alma)


def NOM(n):
    """Nombre legible del nodo: su título hasta los dos puntos, sin emoji (el archivo kebab-case queda para el detalle)."""
    for l in nodes.get(n, "").splitlines():
        if l.startswith("# "):
            t = re.sub(r"^[^\wÁÉÍÓÚÑáéíóúñ¿¡]+", "", l[2:]).split(": ")[0].split(" — ")[0].strip()
            return t if len(t) <= 60 else t[:59] + "…"
    return n

tri = [json.loads(l) for l in (REL / "triples.jsonl").read_text().splitlines() if l] if (REL / "triples.jsonl").exists() else []
ent = json.loads((REL / "entidades.json").read_text()) if (REL / "entidades.json").exists() else {}
est = json.loads((REL / "estado.json").read_text()) if (REL / "estado.json").exists() else {"barridos": [], "discrepancias": []}
sem_f = {f for b in est["barridos"] for f in b["f_ids"]}
src_by_ent = defaultdict(set)
for t in tri:
    src_by_ent[t["s"]].add(t["f"]); src_by_ent[t["o"]].add(t["f"])
conv = sum(1 for s in src_by_ent.values() if len(s) >= 2)
lec = Counter(t["lectura"] for t in tri)
tens = sum(1 for t in tri if t["p"] in ("contradice", "refuta"))
_res = {r["triple"]: r["estado"] for r in est.get("resoluciones", [])}
tens_open = sum(1 for t in tri if t["p"] in ("contradice", "refuta") and t["id"] not in _res)
tens_real = sum(1 for t in tri if t["p"] in ("contradice", "refuta") and _res.get(t["id"]) == "alcance_distinto")
rig = Counter(r["rigor"] for r in ledger.values())
hy = des["hyp"]; htot = sum(hy.values()); hres = htot - hy.get("abierta", 0) - hy.get("cerrada sin veredicto", 0)  # sin veredicto no cuenta como confrontada (2026-12-11)
cit_all = M["allc"] & set(ledger)
dcit = M["dcit"] & set(ledger)
orphans = sorted(M["in_range"] - M["dcit"])
fails = [(lbl, it) for lbl, it in audit if it]
n_checks = len(audit) + 2  # + discrepancias abiertas + entidades sin relaciones
sem_orph = len(set(ent) - {x for t in tri for x in (t["s"], t["o"])})
open_disc = sum(1 for d in est["discrepancias"] if d.get("estado") != "cerrada")
checks_ok = len(audit) - len(fails) + (1 if open_disc == 0 else 0) + (1 if sem_orph == 0 else 0)
commit = sh("git", "rev-parse", "--short", "HEAD") if not SIN_GIT else "n/d"
branch = sh("git", "branch", "--show-current") if not SIN_GIT else "n/d"
today = dt.date.today().isoformat()


# ---------- nivel de inteligencia ----------
NIV = json.loads((H / "niveles.json").read_text())["niveles"]
VAL = {"fuentes": len(ledger), "nodes": len(nodes), "citadas_pct": pct(len(cit_all), len(ledger)),
       "fallas_integridad": len(fails), "reciprocidad_pct": pct(len(M["recip"]), len(M["links"])),
       "cobertura_sem_pct": pct(len(sem_f), len(ledger)), "entidades": len(ent), "convergencias": conv,
       "reglas_trazables_pct": pct(des["rules_cited"], des["rules"]), "falsabilidad_pct": pct(hres, htot),
       "base_diseno_ab_pct": pct(M["ab"](dcit), len(dcit)), "autocorreccion_pct": pct(hy.get("refutada", 0), hres),
       "tensiones_resueltas_pct": pct(sum(1 for t in tri if t["p"] in ("contradice", "refuta") and t["id"] in {r["triple"] for r in est.get("resoluciones", [])}), tens),
       "discrepancias_abiertas": open_disc,
       "leidas_pct": pct(lec["abstract"] + lec["completa"], len(tri))}
# N7: instrumento de impacto (impacto.py → impacto.json; base del artefacto + decisiones manuales)
IMP = json.loads((H / "impacto.json").read_text()) if (H / "impacto.json").exists() else {"metricas": {}, "base": {}}
for k in ("consultas_reales", "personas", "valoradas", "util_pct", "decisiones"):
    VAL[k] = IMP["metricas"].get(k, 0)


def crit_ok(c):
    v = VAL[c["id"]]
    return v >= c["min"] if "min" in c else v <= c["max"]


def crit_prog(c):  # 0..1
    v = VAL[c["id"]]
    if "min" in c: return min(1, v / c["min"]) if c["min"] else 1
    return 1 if v <= c["max"] else 0


for lv in NIV:
    lv["ok"] = all(crit_ok(c) for c in lv["criterios"])
    lv["prog"] = sum(crit_prog(c) for c in lv["criterios"]) / len(lv["criterios"])
nivel = 0
for lv in NIV:
    if lv["ok"]: nivel += 1
    else: break
sig = NIV[nivel] if nivel < len(NIV) else None
nombre_nivel = NIV[nivel - 1]["nombre"] if nivel else "ARCHIVO"

# ---------- SVG ----------
def bars(items, w=460, rowh=20, label_w=150, maxv=None, accent=None):
    """items: [(label, value, shade 0-1 | None, texto_derecha)]"""
    maxv = maxv or max([v for _, v, *_ in items] + [1])
    h = rowh * len(items) + 4
    o = [f'<svg viewBox="0 0 {w} {h}" role="img">']
    for i, it in enumerate(items):
        lab, v = it[0], it[1]
        txt = it[3] if len(it) > 3 else str(v)
        y = i * rowh + 2
        bw = (w - label_w - 60) * v / maxv
        cls = "acc" if accent and lab in accent else "fg"
        o.append(f'<text x="0" y="{y+14}" class="t">{E(lab[:22])}</text>'
                 f'<rect x="{label_w}" y="{y+2}" width="{max(bw,1):.1f}" height="{rowh-6}" class="{cls}"/>'
                 f'<text x="{label_w+bw+5:.1f}" y="{y+14}" class="t b">{E(txt)}</text>')
    o.append("</svg>")
    return "".join(o)


def stack(parts, w=460, h=26):
    tot = sum(v for _, v, _ in parts) or 1
    x, o = 0, [f'<svg viewBox="0 0 {w} {h+16}" role="img">']
    for lab, v, cls in parts:
        bw = w * v / tot
        if v:
            o.append(f'<rect x="{x:.1f}" y="0" width="{bw:.1f}" height="{h}" class="{cls}"/>')
            if bw > 22:
                o.append(f'<text x="{x+4:.1f}" y="{h-8}" class="t b inv">{v}</text>')
        x += bw
    leg, lx = [], 0
    for lab, v, cls in parts:
        leg.append(f'<text x="{lx}" y="{h+13}" class="t s">{E(lab)} {v}</text>'); lx += 18 + 6.2 * (len(lab) + len(str(v)) + 1)
    return "".join(o) + "".join(leg) + "</svg>"


def cols(series, w=900, h=130):
    mx = max([v for _, v in series] + [1]); n = len(series); bw = (w - 10) / n
    o = [f'<svg viewBox="0 0 {w} {h+30}" role="img">']
    for i, (lab, v) in enumerate(series):
        bh = (h - 16) * v / mx
        o.append(f'<rect x="{5+i*bw+2:.1f}" y="{h-bh:.1f}" width="{bw-4:.1f}" height="{bh:.1f}" class="fg"/>'
                 f'<text x="{5+i*bw+bw/2:.1f}" y="{h-bh-3:.1f}" class="t s" text-anchor="middle">{v}</text>'
                 f'<text x="{5+i*bw+bw/2:.1f}" y="{h+12}" class="t s" text-anchor="middle">{lab[5:]}</text>')
    o.append("</svg>")
    return "".join(o)


def cell(big, label, sub="", warn=False):
    return f'<div class="c{" w" if warn else ""}"><div class="big">{big}</div><div class="lab">{E(label)}</div><div class="sub">{E(sub)}</div></div>'


def escalera(w=720, h=230):
    bw = w / len(NIV)
    o = [f'<svg viewBox="0 0 {w} {h+52}" role="img">']
    for i, lv in enumerate(NIV):
        bh = 50 + (h - 50) * (i + 1) / len(NIV)
        x, y = i * bw + 4, h - bh
        o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw-8:.1f}" height="{bh:.1f}" fill="none" stroke="var(--fg)" stroke-width="3"/>')
        if i < nivel:
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw-8:.1f}" height="{bh:.1f}" class="fg"/>')
        elif i == nivel:
            fh = bh * lv["prog"]
            o.append(f'<rect x="{x:.1f}" y="{h-fh:.1f}" width="{bw-8:.1f}" height="{fh:.1f}" class="acc"/>')
        pc = f'{round(lv["prog"]*100)}%'
        col = "inv" if i < nivel else ""
        o.append(f'<text x="{x+8:.1f}" y="{y+24:.1f}" class="t b {col}" font-size="20">N{lv["n"]}</text>')
        if i >= nivel:
            o.append(f'<text x="{x+bw/2-4:.1f}" y="{y+bh-8:.1f}" class="t b" font-size="15" text-anchor="middle" fill="var(--fg)" style="paint-order:stroke;stroke:var(--bg);stroke-width:4px">{pc}</text>')
        nm = {"AUTOCORRECCIÓN": "AUTOCORREC."}.get(lv["nombre"], lv["nombre"])
        o.append(f'<text x="{x+bw/2-4:.1f}" y="{h+20}" class="t b" font-size="12" text-anchor="middle">{E(nm)}</text>')
        o.append(f'<text x="{x+bw/2-4:.1f}" y="{h+38}" class="t" font-size="12" text-anchor="middle">{"✓ " if i < nivel else ""}{pc}</text>')
    o.append("</svg>")
    return "".join(o)


def fmtv(c):
    v = VAL[c["id"]]
    return f"{v} / {'≥' + str(c['min']) if 'min' in c else '≤' + str(c['max'])}"


crit_rows = ""
for lv in NIV:
    state = "LOGRADO" if (lv["ok"] and lv["n"] <= nivel) else ("SIGUIENTE" if lv["n"] == nivel + 1 else "BLOQUEADO")
    for j, c in enumerate(lv["criterios"]):
        ok = crit_ok(c)
        lab = f"N{lv['n']} {lv['nombre']}" if j == 0 else ""
        crit_rows += (f'<tr class="{"" if ok else "ko"}{" n0" if j == 0 else ""}"><td data-l="nivel">{lab}</td>'
                      f'<td data-l="estado">{state if j == 0 else ""}</td><td data-l="criterio">{E(c["label"])}</td><td class="r" data-l="valor / umbral">{E(fmtv(c))}</td><td data-l="cumple">{"✓" if ok else "✗"}</td>'
                      f'<td class="pb"><svg viewBox="0 0 100 10"><rect width="{100*crit_prog(c):.0f}" height="10" class="fg"/></svg></td></tr>')
falta = ""
if sig:
    falta = "<ul>" + "".join(f'<li class="ko"><b>✗</b> {E(c["label"])}: {E(fmtv(c))}</li>' for c in sig["criterios"] if not crit_ok(c)) + "</ul>"

# ---------- secciones ----------
sal = [cell(f"{checks_ok}/{n_checks}", "CHEQUEOS OK", "integridad, ver lista", checks_ok < n_checks),
       cell(len(M["nonrecip"]), "ENLACES NO RECÍPROCOS", f"de {len(M['links'])}", bool(M["nonrecip"])),
       cell(f"{pct(len(M['recip']),len(M['links']))}%", "RECIPROCIDAD", "enlaces de ida y vuelta", len(M["recip"]) < len(M["links"])),
       cell(open_disc, "DISCREPANCIAS ABIERTAS", "ledger vs fuente", open_disc > 0),
       cell(len(orphans), "HUÉRFANOS DE CITA", f"de {len(M['in_range'])} en rangos de diseño", len(orphans) > 0),
       cell(len(ledger) - len(cit_all), "FUENTES SIN NODE", f"{pct(len(ledger)-len(cit_all),len(ledger))}% del ledger", False)]
checklist = "".join(f'<li class="{"ko" if it else "ok"}"><b>{"✗" if it else "✓"}</b> {E(re.sub(r"[*`]", "", l))}'
                    f'{": " + str(len(it)) if it else ""}</li>' for l, it in audit)
checklist += f'<li class="{"ko" if open_disc else "ok"}"><b>{"✗" if open_disc else "✓"}</b> Discrepancias ledger↔fuente abiertas{": " + str(open_disc) if open_disc else ""}</li>'
checklist += f'<li class="{"ko" if sem_orph else "ok"}"><b>{"✗" if sem_orph else "✓"}</b> Entidades semánticas sin relaciones{": " + str(sem_orph) if sem_orph else ""}</li>'

mad = [cell(f"{pct(hres,htot)}%", "FALSABILIDAD EJERCIDA", f"{hres}/{htot} hipótesis movidas", False),
       cell(f"{pct(hy.get('refutada',0),hres)}%", "AUTOCORRECCIÓN", f"{hy.get('refutada',0)} refutadas de {hres} resueltas", hy.get("refutada", 0) == 0),
       cell(f"{pct(des['rules_cited'],des['rules'])}%", "REGLAS TRAZABLES", f"{des['rules_cited']}/{des['rules']} con F-n", des["rules_cited"] < des["rules"] / 2),
       cell(f"{pct(rig['A']+rig['B'],len(ledger))}%", "BASE SÓLIDA A+B", f"{rig['A']+rig['B']} de {len(ledger)} fuentes", False),
       cell(f"{pct(lec['abstract']+lec['completa'],len(tri))}%", "RELACIONES LEÍDAS", f"{lec['abstract']+lec['completa']}/{len(tri)} más allá de la ficha", lec["ficha"] > len(tri) / 2),
       cell(f"{pct(lobo['fuentes_leidas'],len(ledger))}%", "LECTURA PROFUNDA (LOBO)", f"{lobo['fuentes_leidas']} fuentes · {lobo['intuiciones']} casos · {lobo['madres']} madres · {lobo['completas']} completas", False)]
sc = des["scale"]
mad_charts = ("<h3>ESCALA DE MADUREZ DE EVIDENCIA (§5 del node de diseño)</h3>" +
              stack([("documentado", sc.get("🟢", 0), "g1"), ("plausible", sc.get("🟡", 0), "g2"), ("hype/contradicho", sc.get("🔴", 0), "acc"), ("conflicto", sc.get("⚔️", 0), "g3")]) +
              "<h3>HIPÓTESIS (§6)</h3>" +
              stack([("abierta", hy.get("abierta", 0), "g3"), ("parcial", hy.get("parcial", 0), "g2"), ("respaldada", hy.get("respaldada", 0), "g1"), ("refutada", hy.get("refutada", 0), "acc")]) +
              "<h3>NIVEL DE LECTURA DE LAS RELACIONES</h3>" +
              stack([("ficha", lec["ficha"], "g3"), ("abstract", lec["abstract"], "g2"), ("completa", lec["completa"], "g1")]))

ri = [cell(len(ledger), "FUENTES EN EL LEDGER", f"{len(cit_all)} citadas por algún node", False),
      cell(len(nodes), "NODES", f"{sum(t.count(chr(10))+1 for t in nodes.values()):,} líneas · {len(outs)} outputs", False),
      cell(len(M["links"]), "ENLACES NODE→NODE", f"{len(M['comps'])} componente(s)", False),
      cell(len(dcit), "FUENTES EN EL NODE DE DISEÑO", f"{pct(M['ab'](dcit),len(dcit))}% A/B", False),
      cell(f"{len(sem_f)}", "FUENTES CON RELACIONES", f"{pct(len(sem_f),len(ledger))}% del ledger (grafo semántico)", len(sem_f) < len(ledger) / 10),
      cell(len(ent), "ENTIDADES", f"{len(tri)} relaciones", False),
      cell(conv, "CONVERGENCIAS", "entidades sostenidas por ≥2 fuentes", False),
      cell(tens, "TENSIONES DECLARADAS", f"{tens_open} sin resolver · {tens_real} de alcance distinto · {tens-tens_open-tens_real} reconciliadas/inferencia", tens_open > 0)]
rig_chart = "<h3>FUENTES POR RIGOR</h3>" + bars([(f"{k} {n}", rig[k], None, f"{rig[k]} ({pct(rig[k],len(ledger))}%)") for k, n in zip("ABCDE", ["verde", "azul", "amarillo", "naranja", "rojo"])], accent={"E rojo"}) if False else \
    "<h3>FUENTES POR RIGOR (A = máximo)</h3>" + bars([(f"{k}", rig[k], None, f"{rig[k]}  {pct(rig[k],len(ledger))}%") for k in "ABCDE"], label_w=30)
rel_cnt = Counter(t["p"] for t in tri)
rel_chart = "<h3>RELACIONES POR TIPO</h3>" + (bars([(p, n, None, str(n)) for p, n in rel_cnt.most_common()], label_w=100) if rel_cnt else "<p>—</p>")

ev_ledger = "<h3>LEDGER: FUENTES NUEVAS POR FECHA DE REGISTRO</h3>" + cols([(r["fecha"], r["nuevas"]) for r in tl])
bar_sem = ""
if est["barridos"]:
    _nf = len(sem_f); _nt = sum(b["triples"] for b in est["barridos"])
    bar_sem = (f'<details class="dd"><summary>BARRIDOS SEMÁNTICOS <span>{len(est["barridos"])} lotes · {_nf} fuentes · {_nt} relaciones</span></summary>'
        '<div class="ddb"><table><tr><th>fecha</th><th>fuentes</th><th>relaciones</th><th>códigos</th></tr>' + "".join(
        f'<tr><td>{b["fecha"]}</td><td class="r">{len(b["f_ids"])}</td><td class="r">{b["triples"]}</td><td>{E(", ".join(b["f_ids"]))}</td></tr>' for b in reversed(est["barridos"])) + "</table></div></details>")
notes = "<p class='n'>Serie git: clon superficial; antes de la primera fecha visible solo vale la columna <code>fecha</code> del ledger (fecha de registro, no de lectura).</p>"

top = sorted(nodes, key=lambda n: -len(M["cites"][n] & set(ledger)))
# radiografía: subtemas reales de cada node = entidades del grafo semántico sostenidas por las fuentes que el node cita
_tri_f = defaultdict(list)
for t in tri:
    _tri_f[int(t["f"][2:])].append(t)  # el ledger usa ids enteros; el grafo, "F-n"
_maxc = max(1, len(M["cites"][top[0]] & set(ledger))) if top else 1
_citados_tot = len(cit_all) or 1


def radiografia(n):
    fs = M["cites"][n] & set(ledger)
    en_grafo = fs & {int(f[2:]) for f in sem_f}
    sop = defaultdict(set)
    for f in en_grafo:
        for t in _tri_f[f]:
            sop[t["s"]].add(f); sop[t["o"]].add(f)
    # subtema = concepto, constructo o intervención; cifras, resultados y afirmaciones puntuales no son temas
    _tem = {k: v for k, v in sop.items() if ent.get(k, {}).get("tipo") in ("concepto", "constructo", "intervencion")}
    sub = sorted((_tem or sop).items(), key=lambda kv: (-len(kv[1]), kv[0]))[:10]
    lines = nodes[n].count(chr(10)) + 1
    ab = pct(M["ab"](fs), len(fs))
    ent_in, sal = sum(1 for a, b in M["links"] if b == n), sum(1 for a, b in M["links"] if a == n)
    head = (f'<summary>{"■ " if n == bg.DESIGN else ""}{E(NOM(n))} <span>{len(fs)} fuentes ({pct(len(fs), _citados_tot)}% de lo citado) · {lines} líneas · '
            f'A/B {ab}% · enlaces {ent_in}/{sal}</span><svg class="rb" viewBox="0 0 100 6" preserveAspectRatio="none"><rect width="{100*len(fs)/_maxc:.0f}" height="6" class="fg"/></svg></summary>')
    if not fs:
        body = "<p class='n'>No cita fuentes del registro: su contenido viene de documentos internos o del modelo, no de evidencia F-n.</p>"
    elif not sub:
        body = f"<p class='n'>Ninguna de sus {len(fs)} fuentes pasó todavía por el grafo semántico: no se pueden mostrar sus subtemas.</p>"
    else:
        chips = "".join(f'<li><b>{len(v)}</b> {E(ent.get(k, {}).get("nombre", k))}</li>' for k, v in sub)
        body = (f'<ul class="sub">{chips}</ul><p class="n">Subtemas = conceptos, constructos e intervenciones del grafo semántico que más fuentes de este node sostienen (número = fuentes). '
                f'Visible: {len(en_grafo)} de {len(fs)} fuentes del node ya leídas al grafo ({pct(len(en_grafo), len(fs))}%); el resto no aparece aquí.</p>')
    return f'<details class="dd rx">{head}<div class="ddb">{body}</div></details>'


node_rows = "".join(radiografia(n) for n in top)
_conc = pct(len(M["cites"][top[0]] & set(ledger)), _citados_tot) if top else 0

# ---------- 06 temas: qué sabe cada node (subgrafo semántico) ----------
import math
ENT_N = lambda e: ent.get(e, {}).get("nombre", e)


def node_fs(n):  # F-n citadas por el node + por los outputs que derivan de él
    fs = {f"F-{i}" for i in M["cites"][n] & set(ledger)}
    for o, src in M["derive"]:
        if src == n and isinstance(outs.get(o), str):
            fs |= set(re.findall(r"F-\d+", outs[o]))
    return fs


def mapa(ts, w=900, h=420, k=13):
    """Mapa radial sin JS: centro = entidad de mayor grado; aristas entre las k entidades más conectadas."""
    deg = Counter()
    for t in ts:
        deg[t["s"]] += 1; deg[t["o"]] += 1
    top = [e for e, _ in deg.most_common(k)]
    if len(top) < 3:
        return "<p class='n'>Subgrafo demasiado pequeño para dibujar.</p>"
    cx, cy = w / 2, h / 2
    rx, ry = w / 2 - 225, h / 2 - 40  # deja ~210 px por lado para las etiquetas
    pos = {top[0]: (cx, cy)}
    for i, e in enumerate(top[1:]):
        a = 2 * math.pi * i / (len(top) - 1) - math.pi / 2
        pos[e] = (cx + rx * math.cos(a), cy + ry * math.sin(a))
    srcs = defaultdict(set)
    for t in ts:
        srcs[t["s"]].add(t["f"]); srcs[t["o"]].add(t["f"])
    pairs = defaultdict(lambda: [0, False])
    for t in ts:
        if t["s"] in pos and t["o"] in pos and t["s"] != t["o"]:
            p = pairs[tuple(sorted((t["s"], t["o"])))]
            p[0] += 1; p[1] = p[1] or t["p"] in ("contradice", "refuta")
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="mapa del subgrafo">']
    for (a, b), (n, tension) in pairs.items():
        (x1, y1), (x2, y2) = pos[a], pos[b]
        dash = ";stroke-dasharray:6 4" if tension else ""
        col = "--acc" if tension else "--fg"
        o.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
                 f'style="stroke:var({col});stroke-width:{min(5, 1 + n)}{dash}"/>')
    for e, (x, y) in pos.items():
        rad = 5 + 2.2 * min(8, len(srcs[e]))
        o.append(f'<rect x="{x-rad:.0f}" y="{y-rad:.0f}" width="{2*rad:.0f}" height="{2*rad:.0f}" class="{"acc" if e == top[0] else "fg"}"/>')
        anchor = "middle" if abs(x - cx) < 20 else ("start" if x > cx else "end")
        dx = 0 if anchor == "middle" else (rad + 4 if anchor == "start" else -rad - 4)
        dy = rad + 12 if anchor == "middle" and y >= cy else (-rad - 4 if anchor == "middle" else 4)
        lab = ENT_N(e)
        lab = lab if len(lab) <= 30 else lab[:29] + "…"
        o.append(f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{anchor}" class="t{" b" if e == top[0] else ""}">{E(lab)}</text>')
    o.append("</svg>")
    return "".join(o)


tema_rows, tema_cards = "", ""
_last = max((d for d, _ in alma.values() if d), default="")
recent = {n for n, (d, _) in alma.items() if d and d == _last}
temas = []
for n in nodes:
    fs = node_fs(n)
    ts = [t for t in tri if t["f"] in fs]
    es = {x for t in ts for x in (t["s"], t["o"])}
    sb = defaultdict(set)
    for t in ts:
        sb[t["s"]].add(t["f"]); sb[t["o"]].add(t["f"])
    temas.append((n, fs, ts, es, sb))
temas.sort(key=lambda x: (x[0] not in recent, -len(x[2])))
for n, fs, ts, es, sb in temas:
    cov = len(fs & sem_f)
    tn = [t for t in ts if t["p"] in ("contradice", "refuta")]
    tema_rows += (f'<tr><td data-l="nodo">{"● " if n in recent else ""}{E(NOM(n))}</td><td class="r" data-l="fuentes">{len(fs)}</td><td class="r" data-l="con relaciones">{cov} ({pct(cov, len(fs))}%)</td>'
                  f'<td class="r" data-l="relaciones">{len(ts)}</td><td class="r" data-l="entidades">{len(es)}</td><td class="r" data-l="convergencias">{sum(1 for s in sb.values() if len(s) >= 2)}</td>'
                  f'<td class="r" data-l="tensiones">{len(tn)}</td><td class="pb"><svg viewBox="0 0 100 10"><rect width="{pct(cov, len(fs))}" height="10" class="fg"/></svg></td></tr>')
    if len(ts) >= 10:
        convs = sorted(((e, s) for e, s in sb.items() if len(s) >= 2), key=lambda x: -len(x[1]))[:6]
        conv_html = "".join(f"<li><b>{len(s)}</b> {E(ENT_N(e))} <span class='sub'>({E(', '.join(sorted(s, key=lambda f: int(f[2:]))[:6]))}{'…' if len(s) > 6 else ''})</span></li>" for e, s in convs) or "<li>—</li>"
        tens_html = "".join(f"<li class='ko'>{E(ENT_N(t['s']))} ⟷ {E(ENT_N(t['o']))} <span class='sub'>({t['f']})</span></li>" for t in tn[:4]) or "<li class='ok'>sin tensiones declaradas</li>"
        lec_n = Counter(t["lectura"] for t in ts)
        tema_cards += (f'<div class="tema"><h3>{"● ÚLTIMO INGRESO · " if n in recent else ""}{E(NOM(n))} — {len(ts)} relaciones · {len(es)} entidades · '
                       f'lectura: {lec_n["ficha"]} ficha / {lec_n["abstract"] + lec_n["completa"]} abstract+</h3>{mapa(ts)}'
                       f'<div class="body" style="padding:0"><div><h3>CONVERGENCIAS (≥2 FUENTES)</h3><ul>{conv_html}</ul></div>'
                       f'<div><h3>TENSIONES</h3><ul>{tens_html}</ul></div></div></div>')
temas_html = (f'<div class="body" style="grid-template-columns:1fr"><table class="st"><tr><th>nodo (● = actualizado en la última fecha)</th><th>F-n</th><th>con relaciones</th>'
              f'<th>relaciones</th><th>entidades</th><th>converg.</th><th>tensiones</th><th></th></tr>{tema_rows}</table>'
              f'<p class="n">Subgrafo de un node = relaciones del grafo semántico cuya fuente cita el node o un output derivado de él. '
              f'Mapa: centro naranja = entidad más conectada; tamaño = n.º de fuentes; línea gruesa = varias relaciones; naranja punteada = tensión. '
              f'Se dibujan solo nodes con ≥10 relaciones. Una relación es lo que una fuente dice, no un hecho.</p></div>'
              f'<div class="body" style="grid-template-columns:1fr">{tema_cards}</div>')

# pendientes (accionables, derivados de lo medido)
todo = []
for a, b in M["nonrecip"][:6]:
    todo.append(f"Enlace no recíproco: {a} → {b} (falta la vuelta en {b})")
for o in [o for o in outs if o not in {a for a, _ in M["derive"]}]:
    todo.append(f"Output sin node-fuente: {o}")
for d in est["discrepancias"][:6]:
    todo.append(f"{d['f']}: {d['detalle'][:130]}…")
if lec["ficha"]:
    todo.append(f"{lec['ficha']} relaciones solo a nivel ficha → <code>relaciones.py next --mejorar</code>")
nxt = len(ledger) - len(sem_f)
todo.append(f"{nxt} fuentes sin procesar en el grafo semántico → <code>relaciones.py next -n 8</code>")
todo_html = "".join(f"<li>{t if '<code>' in t else E(t)}</li>" for t in todo)

# ---------- HOY: la primera pantalla (nivel, qué falta, alertas) ----------
PREGUNTALE = "https://claude.ai/artifact/3564MJATLFeuP7soFwpPSm"
_foto = IMP["base"].get("foto")
if sig:
    _pend = [c for c in sig["criterios"] if not crit_ok(c)]
    _fl = "".join(f'<li class="ko"><span>{E(c["label"])}</span><b>{E(str(VAL[c["id"]]))}<i> / {"≥" if "min" in c else "≤"}{E(str(c.get("min", c.get("max"))))}</i></b>'
                  f'<svg viewBox="0 0 100 6" preserveAspectRatio="none"><rect width="100" height="6" class="g3"/><rect width="{100*crit_prog(c):.0f}" height="6" class="fg"/></svg></li>' for c in _pend)
    _acc = ""
    if sig["n"] == len(NIV):  # el último nivel se gana usando a Mu de verdad
        _acc = (f'<p class="hn">Se gana usando a Mu de verdad: preguntar, marcar «¿Te sirvió?» bajo cada respuesta y anotar si decidiste algo con ella.</p>'
                f'<a class="btn" href="{PREGUNTALE}">ABRIR PREGÚNTALE A MU ↗</a>')
    _falta_hoy = (f'<h3>PARA SUBIR A N{sig["n"]} — {E(sig["nombre"])}</h3><ul class="falta">{_fl}</ul>{_acc}'
                  + (f'<p class="n" style="padding:4px 0">Datos de uso al {E(_foto)}.</p>' if _foto and sig["n"] == len(NIV) else ""))
else:
    _falta_hoy = "<h3>NIVEL MÁXIMO</h3><p class='hn'>Mu cumple todos los criterios.</p>"
_al = [re.sub(r"[*`]", "", l).split(" (solo se juzga")[0] + f": {len(it)}" for l, it in fails]
if open_disc:
    _al.append(f"Discrepancias abiertas entre el ledger y la fuente: {open_disc}")
_al_html = ("".join(f'<li class="ko"><b>✗</b> {E(a)}</li>' for a in _al[:4])
            + (f'<li>y {len(_al) - 4} más en el detalle técnico</li>' if len(_al) > 4 else "")) or '<li class="ok"><b>✓</b> Sin alertas</li>'
hoy_html = (f'<section class="hoy"><h2>HOY</h2><div class="body"><div class="nv"><div class="big2">N{nivel}<span>/{len(NIV)}</span></div>'
            f'<div class="lab2">{nombre_nivel}</div><div class="sub">{E(NIV[nivel-1]["def"] if nivel else "Sin criterios cumplidos")}</div></div>'
            f'<div>{_falta_hoy}</div><div><h3>ALERTAS ({checks_ok} de {n_checks} chequeos en orden)</h3><ul>{_al_html}</ul></div></div>'
            f'<div class="g g3c">{cell(len(ledger), "FUENTES")}{cell(len(nodes), "NODES")}{cell(len(tri), "RELACIONES")}</div></section>')


def llano(html):
    """Palabras del sistema a palabras de persona, solo en el texto visible (no toca la fuente incrustada)."""
    for a, b in [("FUENTES EN EL LEDGER", "FUENTES REGISTRADAS"), ("Fuentes en el ledger", "Fuentes registradas"),
                 ("LEDGER: FUENTES NUEVAS", "REGISTRO: FUENTES NUEVAS"), ("ledger vs fuente", "registro vs fuente"),
                 ("ledger↔fuente", "registro↔fuente"), ("ENLACES NODE→NODE", "ENLACES ENTRE NODOS"),
                 (" (viola regla 5)", ""), (" (viola regla 4)", "")]:
        html = html.replace(a, b)
    for a, b in [("Wikilinks", "Enlaces"), ("wikilinks", "enlaces"), ("ledger", "registro de fuentes"), ("NODES", "NODOS"),
                 ("Nodes", "Nodos"), ("nodes", "nodos"), ("NODE", "NODO"), ("node", "nodo"), ("Outputs", "Entregables"),
                 ("outputs", "entregables"), ("Output", "Entregable"), ("output", "entregable")]:
        html = re.sub(rf"\b{a}\b", b, html)
    return html


CSS = FONT_FACE + """
:root{--bg:#fff;--fg:#000;--acc:#ff3b00;--g1:#000;--g2:#666;--g3:#bbb;--display:Impact,'MuTitulos','Arial Black',sans-serif}
@media(prefers-color-scheme:dark){:root{--bg:#000;--fg:#fff;--acc:#ff5a26;--g1:#fff;--g2:#999;--g3:#444}}
*{box-sizing:border-box;border-radius:0}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.35 ui-monospace,Menlo,Consolas,monospace}
header{border-bottom:1px solid var(--fg);padding:12px 16px;display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 24px}
h1{font:700 clamp(56px,14vw,128px)/.85 Impact,'MuTitulos','Arial Black',sans-serif;margin:0;letter-spacing:-.04em}
header p{margin:0;font-size:12px;text-transform:uppercase}
section{border-bottom:1px solid var(--fg);padding:0}
h2{margin:0;padding:6px 16px;background:var(--fg);color:var(--bg);font:700 20px Impact,'MuTitulos','Arial Black',sans-serif;letter-spacing:.04em}
h3{margin:14px 0 4px;font-size:12px;text-transform:uppercase;border-bottom:1px solid var(--hair)}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.c{border:1px solid var(--hair);margin:-1px 0 0 -1px;padding:10px 12px}
.c.w{background:var(--acc);color:#000}.c.w .lab,.c.w .sub{color:#000}
.big{font:700 44px/1 Impact,'MuTitulos','Arial Black',sans-serif}
.lab{font-weight:700;font-size:12px;text-transform:uppercase;margin-top:4px}.sub{font-size:11px;color:var(--g2)}
.body{padding:8px 16px 16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:0 28px}
svg{width:100%;height:auto;display:block}
.fg,.g1{fill:var(--g1)}.g2{fill:var(--g2)}.g3{fill:var(--g3)}.acc{fill:var(--acc)}
.t{font:11px ui-monospace,monospace;fill:var(--fg)}.t.b{font-weight:700}.t.s{font-size:10px}.inv{fill:var(--bg)}
table{width:100%;border-collapse:collapse;font-size:12px}td,th{border:1px solid var(--hair);padding:3px 6px;text-align:left}td.r{text-align:right}
th{background:var(--fg);color:var(--bg);text-transform:uppercase;font-size:11px}
ul{margin:6px 0;padding:0;list-style:none}li{border-left:3px solid var(--g3);padding:2px 8px;margin:3px 0;font-size:12px}
li.ko{border-color:var(--acc)}li.ok{border-color:var(--fg)}li b{display:inline-block;width:1.2em}
p.n,footer{font-size:11px;color:var(--g2);padding:8px 16px}footer{border-top:1px solid var(--hair)}
tr.ko td{background:transparent}tr.ko td:nth-child(5){color:var(--acc);font-weight:900}
.nv{border:1px solid var(--fg);padding:10px 14px}.big2{font:700 110px/0.9 Impact,'MuTitulos','Arial Black',sans-serif}.big2 span{font-size:36px;color:var(--g2)}
.lab2{font:700 26px Impact,'MuTitulos','Arial Black',sans-serif;letter-spacing:.04em;background:var(--acc);color:#000;display:inline-block;padding:0 8px;margin-top:6px}
.hero{grid-template-columns:300px minmax(0,1fr)!important;align-items:start}@media(max-width:720px){.hero{grid-template-columns:minmax(0,1fr)!important}.big2{font-size:84px}}
code{background:var(--g3);padding:0 3px}
.tema{border:1px solid var(--fg);margin:8px 0;padding:0 10px 10px}.tema svg{max-width:900px;margin:0 auto}
details.dd{margin:14px 0 4px;border:1px solid var(--hair)}
details.dd summary{cursor:pointer;list-style:none;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;padding:6px 10px;font-weight:700;font-size:12px;text-transform:uppercase}
details.dd summary::-webkit-details-marker{display:none}
details.dd summary:before{content:"▸";font-size:14px;width:1em}
details.dd[open] summary:before{content:"▾"}
details.dd summary span{font-weight:400;color:var(--g2);text-transform:none}
details.dd summary:hover,details.dd summary:focus-visible{background:var(--fg);color:var(--bg);outline:none}
details.dd summary:hover span,details.dd summary:focus-visible span{color:var(--bg)}
details.dd[open] summary{border-bottom:1px solid var(--fg)}
details.dd .ddb{padding:8px;overflow-x:auto}
details.dd td:first-child{white-space:nowrap}
details.rx{margin:0 0 -1px}
details.rx summary{display:grid;grid-template-columns:1.2em minmax(0,1fr);gap:2px 4px;overflow-wrap:anywhere}
details.rx summary span{grid-column:2;font-size:11px}
details.rx summary .rb{grid-column:2;width:100%;height:6px;display:block}
details.rx summary:hover .rb rect,details.rx summary:focus-visible .rb rect{fill:var(--bg)}
ul.sub{list-style:none;margin:0 0 6px;padding:0;display:flex;flex-wrap:wrap;gap:6px}
ul.sub li{border:1px solid var(--hair);padding:2px 8px;font-size:12px;max-width:100%;overflow-wrap:anywhere}
ul.sub li b{font-family:var(--display);font-size:15px;margin-right:4px}
.hoy .body{grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px 28px;padding-top:12px}
.hoy h3{margin-top:0}.hn{font-size:13px;margin:8px 0}
ul.falta li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 10px;align-items:baseline;font-size:13px}
ul.falta li b{width:auto;font:700 24px/1 var(--display);white-space:nowrap}ul.falta li b i{font:12px ui-monospace,monospace;color:var(--g2)}
ul.falta li svg{grid-column:1/-1;height:6px}
.btn{display:inline-flex;align-items:center;min-height:44px;background:var(--fg);color:var(--bg);text-decoration:none;font:700 17px/1 var(--display);letter-spacing:.04em;padding:10px 14px;margin:2px 0}
.btn:hover,.btn:focus-visible{background:var(--acc);color:#000;outline:none}
.g3c{grid-template-columns:repeat(3,minmax(0,1fr))}.g3c .big{font-size:clamp(28px,9vw,44px)}
.tec{padding:10px 16px 6px;font-size:12px;font-weight:700;text-transform:uppercase;color:var(--g2)}
details.sec{border-bottom:1px solid var(--fg)}
details.sec>summary{list-style:none;cursor:pointer}details.sec>summary::-webkit-details-marker{display:none}
details.sec>summary h2{display:flex;gap:10px;align-items:baseline;min-height:44px;align-items:center}
details.sec>summary h2:before{content:"▸"}details.sec[open]>summary h2:before{content:"▾"}
details.sec>summary:hover h2,details.sec>summary:focus-visible h2{background:var(--acc);color:#000}details.sec>summary:focus-visible{outline:none}
@media(max-width:600px){
header{padding:10px 12px}h2{font-size:18px;padding:6px 12px}.body{padding:8px 12px 14px}
table.st,table.st tbody,table.st tr,table.st td{display:block;width:100%}
table.st tr:first-child{display:none}
table.st tr{border:1px solid var(--hair);margin:0 0 -1px;padding:4px 0}table.st tr.n0{border-top-width:3px}
table.st td{border:0;padding:2px 8px;display:flex;justify-content:space-between;gap:12px;text-align:right;overflow-wrap:anywhere}
table.st td:before{content:attr(data-l);font-weight:700;text-transform:uppercase;font-size:11px;text-align:left;flex:none}
table.st td:empty{display:none}table.st td.pb{display:block}table.st td.pb:before{content:none}
}

/* ===== Estilo desde 2026-12-24 (aprobado por el usuario): brutalismo con un poco de modernismo ===== */
:root{--bg:#fafaf7;--fg:#141414;--g1:#141414;--g2:#5c5c57;--g3:#d4d4ce;--hair:#d6d6cf;
  --sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;
  --display:-apple-system,BlinkMacSystemFont,"SF Pro Display","Segoe UI",Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;
  --code:ui-monospace,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;--logo:Impact,'MuTitulos','Arial Black',sans-serif}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#101010;--fg:#efeee9;--g1:#efeee9;--g2:#a3a29c;--g3:#3a3a37;--hair:#30302d}}
body{font:15px/1.5 var(--sans);-webkit-font-smoothing:antialiased}
header{padding:18px 20px 14px}
h1{font:900 clamp(56px,13vw,116px)/.85 var(--logo)}
header p,.lab,.sub,.tec,h3,th,table.st td:before,details.dd summary,ul.falta li b i,p.n,footer,code{font-family:var(--code)}
h2{background:transparent;color:var(--fg);font:700 19px/1.2 var(--display);letter-spacing:-.01em;padding:16px 20px 8px}
h3{border-bottom-color:var(--hair);letter-spacing:.04em}
.body{padding:10px 20px 20px}
.c{padding:12px 14px}
.big{font:700 40px/1 var(--display);letter-spacing:-.03em}
.big2{font:800 104px/.9 var(--display);letter-spacing:-.05em}
.lab2{font:700 22px/1.3 var(--display);letter-spacing:.01em;padding:0 8px}
ul.falta li b,ul.sub li b{font-family:var(--display);font-weight:700}
th{background:transparent;color:var(--fg);border-bottom:1px solid var(--fg);font-weight:600;letter-spacing:.04em}
li{border-left-width:3px}
.btn{font:600 15px/1 var(--sans);letter-spacing:.02em;padding:12px 16px}
/* naranja solo para alertas: los botones y secciones ya no se pintan de naranja al pasar */
.btn:hover,.btn:focus-visible{background:var(--bg);color:var(--fg);box-shadow:inset 0 0 0 1px var(--fg)}
details.sec>summary:hover h2,details.sec>summary:focus-visible h2{background:var(--fg);color:var(--bg)}
@media(max-width:600px){header{padding:14px 14px 12px}h2{font-size:17px;padding:14px 14px 8px}.body{padding:8px 14px 16px}.big2{font-size:80px}}
"""
BODY = f"""<header><h1>MU</h1><p>segundo cerebro · {today}<br>rama {E(branch)} @ {E(commit)}<br>{len(ledger)} fuentes / {len(nodes)} nodes / {len(tri)} relaciones</p></header>
{hoy_html}
<p class="tec">Detalle técnico · toca una sección para abrirla</p>
<section><h2>00 INTELIGENCIA — ¿qué nivel tiene?</h2><div class="body hero"><div class="nv"><div class="big2">N{nivel}<span>/{len(NIV)}</span></div><div class="lab2">{nombre_nivel}</div><div class="sub">{E(NIV[nivel-1]["def"] if nivel else "Sin criterios cumplidos")}</div></div><div>{escalera()}<div style="margin-top:10px"><h3>PARA SUBIR A N{nivel+1 if sig else nivel}{(" — " + sig["nombre"]) if sig else ""}</h3>{falta}<p class="n">Escalera: se sube solo con TODOS los criterios del nivel. Umbrales propuestos (juicio del autor), editables en niveles.json. N7 se mide con impacto.json (preguntas reales, valoraciones ¿te sirvió? y decisiones autodeclaradas en Pregúntale a Mu); foto de la base: {E(IMP['base'].get('foto', 'nunca'))}.</p></div></div></div><div class="body" style="grid-template-columns:1fr;overflow-x:auto"><table class="st"><tr><th>nivel</th><th>estado</th><th>criterio</th><th>valor / umbral</th><th></th><th></th></tr>{crit_rows}</table></div></section>
<section><h2>01 SALUD — ¿está sano?</h2><div class="g">{''.join(sal)}</div><div class="body"><div><h3>CHEQUEOS</h3><ul>{checklist}</ul></div><div><h3>PENDIENTES ACCIONABLES</h3><ul>{todo_html}</ul></div></div></section>
<section><h2>02 MADUREZ — ¿qué tan probado está?</h2><div class="g">{''.join(mad)}</div><div class="body"><div>{mad_charts}</div></div></section>
<section><h2>03 RIQUEZA — ¿cuánto hay?</h2><div class="g">{''.join(ri)}</div><div class="body"><div>{rig_chart}</div><div>{rel_chart}</div></div></section>
<section><h2>04 EVOLUCIÓN — ¿cómo creció?</h2><div class="body" style="grid-template-columns:1fr">{ev_ledger}{bar_sem}{notes}</div></section>
<section><h2>05 RADIOGRAFÍA — ¿de qué está hecho cada tema?</h2><div class="body" style="grid-template-columns:1fr"><div><p class="n">Los {len(nodes)} nodes, ordenados por cuántas fuentes citan. Cada uno es un tema amplio; ábrelo para ver sus subtemas reales. El más grande concentra el {_conc}% de lo citado{" — señal para evaluar si conviene partirlo" if _conc >= 30 else ""}.</p>{node_rows}</div></div></section>
<section><h2>06 TEMAS — ¿qué sabe de cada tema? (grafo semántico)</h2>{temas_html}</section>
<footer>Todo número sale de contar archivos (METRICAS.md). Citar ≠ validar. Impacto externo: autodeclarado en Pregúntale a Mu (impacto.json). Regenerar: python research/grafo/mu.py</footer>"""
BODY = re.sub(r"<section><h2>(.*?)</h2>(.*?)</section>", r'<details class="sec"><summary><h2>\1</h2></summary>\2</details>', BODY, flags=re.S)
HTML = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MU — panel del segundo cerebro</title><style>{CSS}</style></head><body>
{llano(BODY)}
</body></html>"""
(H / "mu.html").write_text(HTML)

print(f"INTELIGENCIA N{nivel}/{len(NIV)} {nombre_nivel}" + (f" → siguiente {sig['nombre']} ({round(sig['prog']*100)}%)" if sig else ""))
print(f"MU {today} | SALUD {checks_ok}/{n_checks} chequeos · {len(M['nonrecip'])} enlaces no recíprocos · {open_disc} discrepancias · {len(orphans)} huérfanos")
print(f"MADUREZ falsabilidad {pct(hres,htot)}% · autocorrección {pct(hy.get('refutada',0),hres)}% · reglas trazables {pct(des['rules_cited'],des['rules'])}% · A+B {pct(rig['A']+rig['B'],len(ledger))}% · relaciones leídas más allá de ficha {pct(lec['abstract']+lec['completa'],len(tri))}%")
print(f"RIQUEZA {len(ledger)} fuentes · {len(nodes)} nodes · {len(ent)} entidades · {len(tri)} relaciones · {conv} convergencias · {tens} tensiones · semántica {len(sem_f)}/{len(ledger)} ({pct(len(sem_f),len(ledger))}%)")
print("ALERTAS " + (" | ".join(re.sub(r'[*`]', '', l)[:60] + f" ({len(it)})" for l, it in fails) or "ninguna") + (f" | discrepancias ({open_disc})" if open_disc else ""))
print(f"panel: {H/'mu.html'}")
