#!/usr/bin/env python3
"""Construye el sitio estático de GitHub Pages del ecosistema Mu (solo stdlib).

Ensambla en `dist/pages/` (ignorado por git vía `dist/`):
  - `index.html`        Portal brutalista de Mu (identidad estricta de `.claude/skills/mu/IDENTIDAD.md`)
  - `mu.html`           Panel de salud, madurez, riqueza, evolución y temas
  - `grafo.html`        Visor interactivo del grafo de conocimiento (temas, entregables y fuentes)
  - `relaciones.html`   Visor del grafo semántico de entidades y tensiones
  - `mu_guia.html`      Arquitectura e identidad visual del sistema
  - `social.html`       Archivo social: prensa y redes (/social)
  - `bolsillo.html`     Mu de bolsillo (si `preguntar/build_bolsillo.py` o `mu-bolsillo.html` existe en la rama)
  - `lapuerta/`         Simulador interactivo por reglas de consumidores sintéticos de seguros (Perú)
  - `buenas-mierdas/`   Archivo 3D (si se pasa `--buenas-mierdas <dist_dir>`). No es parte de Mu: se publica en su
                        propia ruta del sitio y el portal de Mu no lo lista.
  - `outputs/`          Todos los entregables `.html` vigentes en `research/_outputs/`

Uso:
  python3 research/grafo/build_pages.py [--refresh] [--out dist/pages] [--buenas-mierdas buenas-mierdas/dist]
"""
import argparse
import datetime as dt
import json
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from html import escape as E
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE.parent
ROOT = RES.parent
sys.path.insert(0, str(HERE))
import build_grafo as bg  # noqa: E402


def run_step(cmd, cwd=ROOT):
    print(f"[build_pages] ejecutando: {' '.join(str(x) for x in cmd)}")
    subprocess.run([str(x) for x in cmd], cwd=str(cwd), check=True)


def git_info(*args):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else "n/d"


def pct(a, b):
    return round(100 * a / b) if b else 0


def compute_summary():
    nodes, outs, ledger = bg.load_now()
    M = bg.compute(nodes, outs, ledger)
    alma = bg.alma_dates()
    audit = bg.audit(nodes, outs, ledger, M, alma)
    des = M["des"] or {"hyp": {}, "rules": 0, "rules_cited": 0}

    rel_dir = HERE / "relaciones"
    tri = (
        [json.loads(l) for l in (rel_dir / "triples.jsonl").read_text().splitlines() if l]
        if (rel_dir / "triples.jsonl").exists()
        else []
    )
    ent = json.loads((rel_dir / "entidades.json").read_text()) if (rel_dir / "entidades.json").exists() else {}
    est = (
        json.loads((rel_dir / "estado.json").read_text())
        if (rel_dir / "estado.json").exists()
        else {"barridos": [], "discrepancias": [], "resoluciones": []}
    )
    sem_f = {f for b in est.get("barridos", []) for f in b.get("f_ids", [])}
    src_by_ent = defaultdict(set)
    for t in tri:
        src_by_ent[t["s"]].add(t["f"])
        src_by_ent[t["o"]].add(t["f"])
    conv = sum(1 for s in src_by_ent.values() if len(s) >= 2)
    lec = Counter(t.get("lectura", "") for t in tri)
    tens = sum(1 for t in tri if t.get("p") in ("contradice", "refuta"))
    res_ids = {r["triple"] for r in est.get("resoluciones", [])}
    tens_res = sum(1 for t in tri if t.get("p") in ("contradice", "refuta") and t.get("id") in res_ids)

    hy = des.get("hyp", {})
    htot = sum(hy.values())
    hres = htot - hy.get("abierta", 0)
    cit_all = M["allc"] & set(ledger)
    dcit = M["dcit"] & set(ledger)
    fails = [(lbl, it) for lbl, it in audit if it]
    sem_orph = len(set(ent) - {x for t in tri for x in (t["s"], t["o"])})
    open_disc = sum(1 for d in est.get("discrepancias", []) if d.get("estado") != "cerrada")
    n_checks = len(audit) + 2
    checks_ok = len(audit) - len(fails) + (1 if open_disc == 0 else 0) + (1 if sem_orph == 0 else 0)

    niveles = json.loads((HERE / "niveles.json").read_text())["niveles"]
    imp = (
        json.loads((HERE / "impacto.json").read_text())
        if (HERE / "impacto.json").exists()
        else {"metricas": {}}
    )
    val = {
        "fuentes": len(ledger),
        "nodes": len(nodes),
        "citadas_pct": pct(len(cit_all), len(ledger)),
        "fallas_integridad": len(fails),
        "reciprocidad_pct": pct(len(M["recip"]), len(M["links"])),
        "cobertura_sem_pct": pct(len(sem_f), len(ledger)),
        "entidades": len(ent),
        "convergencias": conv,
        "reglas_trazables_pct": pct(des.get("rules_cited", 0), des.get("rules", 0)),
        "falsabilidad_pct": pct(hres, htot),
        "base_diseno_ab_pct": pct(M["ab"](dcit), len(dcit)),
        "autocorreccion_pct": pct(hy.get("refutada", 0), hres),
        "tensiones_resueltas_pct": pct(tens_res, tens),
        "discrepancias_abiertas": open_disc,
        "leidas_pct": pct(lec["abstract"] + lec["completa"], len(tri)),
    }
    for k in ("consultas_reales", "personas", "valoradas", "util_pct", "decisiones"):
        val[k] = imp.get("metricas", {}).get(k, 0)

    def crit_ok(c):
        v = val.get(c["id"], 0)
        return v >= c["min"] if "min" in c else v <= c["max"]

    cur_lvl = 0
    cur_name = "SIN NIVEL"
    cur_def = "Aún no cumple el primer escalón completo."
    next_lvl = None
    for nv in niveles:
        if all(crit_ok(c) for c in nv["criterios"]):
            cur_lvl = nv["n"]
            cur_name = nv["nombre"]
            cur_def = nv["def"]
        else:
            next_lvl = nv
            break

    return {
        "fuentes": len(ledger),
        "fuentes_ab": sum(1 for r in ledger.values() if r.get("rigor") in ("A", "B")),
        "nodes": len(nodes),
        "links": len(M["links"]),
        "recip_pct": val["reciprocidad_pct"],
        "sem_pct": val["cobertura_sem_pct"],
        "entidades": len(ent),
        "relaciones": len(tri),
        "checks_ok": checks_ok,
        "n_checks": n_checks,
        "fails": fails,
        "open_disc": open_disc,
        "lvl": cur_lvl,
        "lvl_max": len(niveles),
        "lvl_name": cur_name,
        "lvl_def": cur_def,
        "next_lvl": next_lvl,
        "val": val,
    }


def render_index(summary, tools, html_outputs, commit, branch, today):
    base_css_path = ROOT / ".claude" / "skills" / "mu" / "mu-base.css"
    base_css = base_css_path.read_text() if base_css_path.exists() else ""
    from fuente_titulos import FONT_FACE
    base_css = FONT_FACE + base_css
    extra_css = """
a{color:inherit}
.tool-card{display:flex;flex-direction:column;justify-content:space-between;gap:10px;padding:14px}
.tool-top{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.tool-num{font:700 22px/1 -apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,'Helvetica Neue',Helvetica,Arial,sans-serif;letter-spacing:-.02em;background:var(--fg);color:var(--bg);padding:2px 7px}
.tool-card.hot .tool-num{background:var(--acc);color:#000}
.tool-tag{font-size:11px;color:var(--g2);text-transform:uppercase;font-weight:700}
.tool-title{font:700 22px/1.15 -apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,'Helvetica Neue',Helvetica,Arial,sans-serif;letter-spacing:-.015em;margin:6px 0 4px}
.tool-desc{font-size:13px;line-height:1.4;margin:0}
.btn{display:inline-block;background:var(--fg);color:var(--bg);text-decoration:none;font:600 15px/1.2 -apple-system,BlinkMacSystemFont,'SF Pro Text','Segoe UI',Inter,'Helvetica Neue',Helvetica,Arial,sans-serif;letter-spacing:.02em;padding:10px 14px;border:1px solid var(--fg);align-self:flex-start}
.btn:hover,.btn:focus-visible{background:var(--bg);color:var(--fg);border-color:var(--fg);outline:none}
.tool-card.door{box-shadow:inset 4px 0 0 var(--acc);padding-left:22px}
.door-ico{width:26px;height:36px;flex:none;color:var(--fg);overflow:visible}
.door-ico .hoja{fill:var(--acc);transform-box:fill-box;transform-origin:left center;transition:transform .3s}
.tool-card.door:hover .door-ico .hoja,.tool-card.door:focus-within .door-ico .hoja{transform:scaleX(.45)}
.door-sign{display:inline-block;background:var(--acc);color:#000;font:700 11px/1 ui-monospace,'SF Mono',Menlo,Consolas,monospace;letter-spacing:.08em;padding:3px 6px;margin-left:6px;vertical-align:middle}
@media (prefers-reduced-motion:reduce){.door-ico .hoja{transition:none}}
.tools-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr))}
.out-wrap{padding:12px 16px 18px;overflow-x:auto}
"""

    s = summary
    alert_cls = " w" if (s["fails"] or s["open_disc"] > 0) else ""
    next_items = []
    if s["next_lvl"]:
        for c in s["next_lvl"]["criterios"]:
            v = s["val"].get(c["id"], 0)
            ok = v >= c["min"] if "min" in c else v <= c["max"]
            tgt = f"≥ {c['min']}" if "min" in c else f"≤ {c['max']}"
            cls = "ok" if ok else "ko"
            sym = "✓" if ok else "✗"
            next_items.append(
                f'<li class="{cls}"><b>{sym}</b> {E(c["label"])}: <strong>{v}</strong> (meta {tgt})</li>'
            )
    else:
        next_items.append('<li class="ok"><b>✓</b> Todos los niveles del sistema cumplidos.</li>')

    fail_items = []
    for lbl, items in s["fails"]:
        sample = ", ".join(str(x) for x in items[:4])
        fail_items.append(f'<li class="ko"><b>✗</b> {E(lbl)}: {E(sample)}</li>')
    if s["open_disc"] > 0:
        fail_items.append(
            f'<li class="ko"><b>✗</b> Discrepancias abiertas con el registro de fuentes: {s["open_disc"]}</li>'
        )
    if not fail_items:
        fail_items.append('<li class="ok"><b>✓</b> Sin fallas estructurales detectadas en esta compilación.</li>')

    cards_html = []
    for idx, t in enumerate(tools, 1):
        hot = " hot" if t.get("hot") else ""
        door = " door" if t.get("door") else ""
        ico = ('<svg class="door-ico" viewBox="0 0 22 30" aria-hidden="true"><rect x="1" y="1" width="20" height="28" '
               'fill="none" stroke="currentColor" stroke-width="2"/><rect x="3" y="3" width="16" height="26" fill="currentColor"/>'
               '<g class="hoja"><rect x="3" y="3" width="16" height="26"/><rect x="14" y="15" width="2.5" height="2.5" fill="#000"/>'
               '</g></svg>') if door else ""
        sign = '<span class="door-sign">ENTRA ▸</span>' if door else ""
        cards_html.append(
            f"""<article class="c tool-card{hot}{door}">
  <div>
    <div class="tool-top">
      <span class="tool-num">{idx:02d}</span>
      <span class="tool-tag">{E(t['tag'])}</span>
      {ico}
    </div>
    <div class="tool-title">{E(t['title'])}{sign}</div>
    <p class="tool-desc">{E(t['desc'])}</p>
  </div>
  <a class="btn" href="{E(t['href'])}">{E(t['cta'])} ↗</a>
</article>"""
        )

    if html_outputs:
        rows_html = []
        for o in html_outputs:
            rows_html.append(
                f"""<tr>
  <td><code>{E(o['name'])}</code></td>
  <td class="r">{E(o['size_kb'])} KB</td>
  <td><a class="btn" style="padding:4px 8px;font-size:13px" href="{E(o['href'])}">ABRIR ↗</a></td>
</tr>"""
            )
        outputs_block = f"""<table>
  <thead><tr><th>Archivo en research/_outputs/</th><th class="r">Tamaño</th><th>Acción</th></tr></thead>
  <tbody>{''.join(rows_html)}</tbody>
</table>"""
    else:
        outputs_block = '<p class="n">No hay entregables HTML en research/_outputs/ en esta rama.</p>'

    next_hdr = (
        f"QUÉ FALTA PARA N{s['next_lvl']['n']} ({E(s['next_lvl']['nombre'])})"
        if s["next_lvl"]
        else "ESCALERA COMPLETA"
    )

    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MU — Índice público de instrumentos</title>
<style>
{base_css}
{extra_css}
</style>
</head>
<body>
<header>
  <h1>MU</h1>
  <p>SEGUNDO CEREBRO · PORTAL PÚBLICO DE INSTRUMENTOS · {E(today)} · {E(branch)}@{E(commit)}</p>
</header>

<section>
  <h2>00 ESTADO VIVO — ¿qué contiene hoy esta rama?</h2>
  <div class="body hero">
    <div class="nv">
      <div class="big2">N{s['lvl']}<span>/{s['lvl_max']}</span></div>
      <div class="lab2">{E(s['lvl_name'])}</div>
      <p style="margin:8px 0 0;font-size:12px">{E(s['lvl_def'])}</p>
    </div>
    <div>
      <div class="g">
        <div class="c">
          <div class="big">{s['fuentes']}</div>
          <div class="lab">FUENTES EN EL CÓDICE</div>
          <div class="sub">{s['fuentes_ab']} de rigor primario u oficial (A+B)</div>
        </div>
        <div class="c">
          <div class="big">{s['nodes']}</div>
          <div class="lab">TEMAS ACTIVOS</div>
          <div class="sub">{s['links']} enlaces ({s['recip_pct']}% recíprocos)</div>
        </div>
        <div class="c">
          <div class="big">{s['sem_pct']}%</div>
          <div class="lab">GRAFO SEMÁNTICO</div>
          <div class="sub">{s['entidades']} entidades · {s['relaciones']} relaciones</div>
        </div>
        <div class="c{alert_cls}">
          <div class="big">{s['checks_ok']}/{s['n_checks']}</div>
          <div class="lab">CHEQUEOS DE SALUD</div>
          <div class="sub">auditoría determinista de integridad</div>
        </div>
      </div>
      <h3>{next_hdr}</h3>
      <ul>{''.join(next_items)}</ul>
      <h3>ESTADO DE INTEGRIDAD</h3>
      <ul>{''.join(fail_items)}</ul>
    </div>
  </div>
</section>

<section>
  <h2>01 INSTRUMENTOS — ¿qué paneles y simuladores se pueden abrir?</h2>
  <div class="tools-grid">
    {''.join(cards_html)}
  </div>
</section>

<section>
  <h2>02 ENTREGABLES HTML — presentaciones y artefactos publicados</h2>
  <div class="out-wrap">
    {outputs_block}
  </div>
</section>

<section>
  <h2>03 CÓMO SE ACTUALIZA — reglas de publicación</h2>
  <div class="body">
    <div>
      <h3>FLUJO AUTOMÁTICO EN GITHUB</h3>
      <ul>
        <li class="ok"><b>✓</b> Cada push a <code>main</code> recompila los paneles desde cero con <code>build_pages.py --refresh</code> y publica este sitio en GitHub Pages.</li>
        <li class="ok"><b>✓</b> Todo indicador sale de contar archivos reales del repositorio sin estimaciones de modelos de lenguaje.</li>
      </ul>
    </div>
    <div>
      <h3>EJECUCIÓN LOCAL</h3>
      <ul>
        <li class="ok"><b>✓</b> Comando: <code>python3 research/grafo/build_pages.py --refresh</code></li>
        <li class="ok"><b>✓</b> Salida estática lista para abrir en navegador: <code>dist/pages/index.html</code></li>
      </ul>
    </div>
  </div>
</section>

<footer>
  Generado el {E(today)} por <code>research/grafo/build_pages.py</code> (solo librería estándar de Python) sobre <code>Rumipyramid/Machine_Learning</code> ({E(branch)}@{E(commit)}). Límites: citar ≠ validar; un número alto mide material enlazado, no veracidad ni calidad de las decisiones.
</footer>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Construye el portal estático de GitHub Pages para Mu.")
    ap.add_argument("--refresh", action="store_true", help="Regenera primero grafo, panel Mu y corpus.")
    ap.add_argument("--out", default=str(ROOT / "dist" / "pages"), help="Directorio de salida.")
    ap.add_argument("--buenas-mierdas", default="", help="Ruta al dist compilado de buenas-mierdas (opcional).")
    args = ap.parse_args()

    py = sys.executable or "python3"
    if args.refresh:
        run_step([py, HERE / "build_grafo.py"])
        run_step([py, HERE / "mu.py"])
        corpus_py = HERE / "preguntar" / "build_corpus.py"
        if corpus_py.exists():
            run_step([py, corpus_py])
        bolsillo_py = HERE / "preguntar" / "build_bolsillo.py"
        if bolsillo_py.exists():
            run_step([py, bolsillo_py])

    out_dir = Path(args.out).resolve()
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ".nojekyll").write_text("")

    tools = []

    # 1. Pregúntale a Mu — Versión completa (index.html + mu-corpus.json + herramientas agénticas + Backlog e Impacto N7)
    web_py = HERE / "preguntar" / "build_web.py"
    corpus_json = HERE / "preguntar" / "mu-corpus.json"
    if web_py.exists() and corpus_json.exists():
        run_step([py, web_py, "--out", out_dir / "preguntar"])
        tools.append({
            "title": "Pregúntale a Mu (Completo)",
            "tag": "CONSOLA COMPLETA · GRAFO + HERRAMIENTAS + N7",
            "desc": "Versión completa conectada a mu-corpus.json con 2 saltos de grafo, herramientas agénticas activas (buscar_en_mu, leer_fuente), Backlog de Temas, Protocolo e Impacto Medido.",
            "href": "preguntar/index.html",
            "cta": "ABRIR MU COMPLETO",
            "hot": True,
        })

    # 2. Panel Mu
    if (HERE / "mu.html").exists():
        shutil.copy2(HERE / "mu.html", out_dir / "mu.html")
        tools.append({
            "title": "Panel Mu",
            "tag": "TABLERO · 10 SECCIONES",
            "desc": "Indicadores crudos de nivel de inteligencia (N6/7), salud estructural, falsabilidad, riqueza del códice, evolución y mapas radiales por tema.",
            "href": "mu.html",
            "cta": "ABRIR PANEL",
            "hot": not (web_py.exists() and corpus_json.exists()),
        })

    # 3. Mu de bolsillo (edición descargable en un solo archivo para uso sin conexión)
    bolsillo_src = HERE / "preguntar" / "mu-bolsillo.html"
    if bolsillo_src.exists():
        shutil.copy2(bolsillo_src, out_dir / "bolsillo.html")
        tools.append({
            "title": "Mu de bolsillo (Sin red)",
            "tag": "ARCHIVO ÚNICO · DESCARGABLE",
            "desc": "Edición autónoma en un solo archivo HTML con el corpus embebido para guardar en el teléfono o consultar en modo avión.",
            "href": "bolsillo.html",
            "cta": "ABRIR BOLSILLO",
        })

    # 3. Visor del grafo
    if (HERE / "grafo.html").exists():
        shutil.copy2(HERE / "grafo.html", out_dir / "grafo.html")
        tools.append({
            "title": "Grafo de Conocimiento",
            "tag": "VISOR INTERACTIVO · RED",
            "desc": "Explorador visual de los documentos temáticos, sus enlaces recíprocos, los entregables derivados y las fuentes del códice que cita cada uno.",
            "href": "grafo.html",
            "cta": "EXPLORAR GRAFO",
        })

    # 4. Grafo semántico
    rel_html = HERE / "relaciones" / "relaciones.html"
    if rel_html.exists():
        shutil.copy2(rel_html, out_dir / "relaciones.html")
        tools.append({
            "title": "Grafo Semántico",
            "tag": "ENTIDADES · TENSIONES",
            "desc": "Red de afirmaciones, convergencias sostenidas por dos o más estudios y contradicciones abiertas extraídas fuente por fuente.",
            "href": "relaciones.html",
            "cta": "VER RELACIONES",
        })

    # 5. Guía de arquitectura e identidad
    if (HERE / "mu_guia.html").exists():
        shutil.copy2(HERE / "mu_guia.html", out_dir / "mu_guia.html")
        tools.append({
            "title": "Arquitectura e Identidad",
            "tag": "SISTEMA · MANUAL VISUAL",
            "desc": "Diagrama de las seis capas del segundo cerebro (investigación, registro, temas, grafo, panel y auditoría) y reglas de diseño industrial de Mu.",
            "href": "mu_guia.html",
            "cta": "VER ARQUITECTURA",
        })

    # 5 bis. Archivo social: prensa y redes (/social). Lo que circula; nunca respaldo.
    social_py = HERE / "archivo_social.py"
    if social_py.exists():
        run_step([py, social_py, "html", "--out", out_dir / "social.html"])
        tools.append({
            "title": "Archivo Social",
            "tag": "PRENSA · REDES · FOROS",
            "desc": "Noticias y conversación en redes, foros y reseñas sobre los temas de Mu. Al códice solo entra lo riguroso; esto sirve para saber qué circula y nunca respalda una respuesta.",
            "href": "social.html",
            "cta": "ABRIR ARCHIVO",
        })

    # 6. Simulador La Puerta (reglas)
    reglas_dir = RES / "personas" / "apps" / "reglas"
    standalone = reglas_dir / "explorador_standalone.html"
    if standalone.exists():
        lp_out = out_dir / "lapuerta"
        lp_out.mkdir(parents=True, exist_ok=True)
        shutil.copy2(standalone, lp_out / "index.html")
        if (reglas_dir / "engine.js").exists():
            shutil.copy2(reglas_dir / "engine.js", lp_out / "engine.js")
        tools.append({
            "title": "La Puerta — Simulador",
            "tag": "PERSONAS SINTÉTICAS · PERÚ",
            "desc": "Explorador interactivo por reglas de consumidores peruanos de seguros calibrado con microdatos ENAHO, SBS y economía del comportamiento.",
            "href": "lapuerta/index.html",
            "cta": "ABRIR SIMULADOR",
            "door": True,
        })

    # Buenas Mierdas (3D) no es parte de Mu: se copia a su propia ruta para que siga en línea,
    # pero no aparece como instrumento en el portal de Mu.
    if args.buenas_mierdas:
        bm_src = Path(args.buenas_mierdas).resolve()
        if bm_src.exists() and (bm_src / "index.html").exists():
            shutil.copytree(bm_src, out_dir / "buenas-mierdas")

    # Entregables HTML en research/_outputs/
    html_outputs = []
    outputs_src = RES / "_outputs"
    if outputs_src.exists():
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import privacidad  # documentos con riesgo de privacidad de RIMAC: no se publican en el portal
        privados = privacidad.rutas_completas()
        for p in sorted(outputs_src.rglob("*.html")):
            rel = p.relative_to(outputs_src)
            if ("research/_outputs/" + rel.as_posix()) in privados:
                print(f"privacidad: no se publica {rel}")
                continue
            dest = out_dir / "outputs" / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dest)
            html_outputs.append({
                "name": str(rel),
                "size_kb": f"{round(p.stat().st_size / 1024):,}",
                "href": f"outputs/{rel.as_posix()}",
            })

    summary = compute_summary()
    commit = git_info("rev-parse", "--short", "HEAD")
    branch = git_info("branch", "--show-current") or "main"
    today = dt.date.today().isoformat()

    index_html = render_index(summary, tools, html_outputs, commit, branch, today)
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    print(
        f"[build_pages] listo en {out_dir} · {len(tools)} instrumentos · "
        f"{len(html_outputs)} entregables HTML · N{summary['lvl']}/{summary['lvl_max']}"
    )


if __name__ == "__main__":
    main()
