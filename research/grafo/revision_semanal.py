#!/usr/bin/env python3
"""Ayuda fija para la revisión semanal de Mu (solo stdlib). Lee la base del artefacto exportada con ArtifactData
(`list` con `out_dir`): <dir>/consultas, <dir>/temas y <dir>/usos, un JSON por documento.

  novedades --db DIR   Dice, en JSON, qué cambió desde la última foto (research/grafo/impacto.json):
                       consultas y valoraciones nuevas, decisiones, respuestas "no me sirvió", protocolos sin avisar,
                       y si toca el resumen mensual. También lo que El Lobo le dejó a Mu en los últimos 7 días
                       y las fichas que marcó como no vigentes y esperan que el usuario las confirme o las revierta
                       (research/lobo/aportes_mu.md): van en el checklist de la revisión. "hay_novedades": false significa que no hace falta regenerar nada.
  backlog --db DIR     Regenera research/garaje/backlog_temas.md completo, ordenado por consultas sin cobertura.
  resumen-hecho        Anota hoy como fecha del último resumen mensual (research/grafo/revision_estado.json).
"""
import json, sys, datetime as dt
from collections import Counter, defaultdict
from pathlib import Path

H = Path(__file__).resolve().parent
RAIZ = H.parent.parent
IMPACTO, ESTADO = H / "impacto.json", H / "revision_estado.json"
BACKLOG = RAIZ / "research/garaje/backlog_temas.md"
APORTES_LOBO = RAIZ / "research/lobo/aportes_mu.md"
UMBRAL = 3          # igual que la página: protocolo con MÁS de 3 consultas sin cobertura
DIAS_RESUMEN = 28   # cada cuántos días va el resumen mensual aunque no haya novedades


def docs(d):
    out = {}
    for p in sorted(d.glob("*.json")) if d.exists() else []:
        j = json.loads(p.read_text(encoding="utf-8"))
        out[j.get("id", p.stem) if isinstance(j, dict) and "data" in j else p.stem] = j.get("data", j)
    return out


def leer(db):
    d = Path(db)
    return docs(d / "consultas"), docs(d / "temas"), docs(d / "usos")


def estado():
    return json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}


def lobo(hoy):
    """Lo que El Lobo le dejó a Mu: conteo de la semana y vigencias por confirmar."""
    filas = []
    if APORTES_LOBO.exists():
        for l in APORTES_LOBO.read_text(encoding="utf-8").splitlines():
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) == 5 and c[0][:2] == "20":
                filas.append(dict(zip(("fecha", "tipo", "fuente", "que", "estado"), c)))
    desde = (hoy - dt.timedelta(days=7)).isoformat()
    semana = Counter(f["tipo"] for f in filas if f["fecha"] >= desde)
    pend = [{"fecha": f["fecha"], "fuente": f["fuente"], "que": f["que"]} for f in filas
            if f["tipo"] == "vigencia" and f["estado"] == "por confirmar"]
    return {"semana": dict(semana), "vigencias_por_confirmar": pend}


def black_horse(hoy):
    """Señales de Black Horse de la semana y las que se integraron al registro de fuentes y a Mu al salir del panel."""
    ruta = RAIZ / "research" / "black_horse" / "senales.json"
    todas = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else []
    desde = (hoy - dt.timedelta(days=7)).isoformat()
    semana = [{"id": s["id"], "tema": s["tema_id"], "que": s["que"], "solidez": s["solidez"]}
              for s in todas if s.get("encontrada", "") >= desde]
    # Al salir del panel se integran solas al registro de fuentes y a su nodo (regla de Alejandro, 2026-12-25):
    # aquí se listan las de la semana, y las que señalan una frase del nodo que sigue sin corregir (decisión suya).
    integradas = [{"id": s["id"], "ficha": s["integrada"].get("ficha"), "nodo": s["nodo"] if s["integrada"].get("nodo") else None,
                   "frase_sin_corregir": s.get("nodo_dice", "") if s["integrada"].get("nodo") and s.get("efecto") in ("contradice", "actualiza") else ""}
                  for s in todas if (s.get("integrada") or {}).get("fecha", "") >= desde]
    # Patrones (research/black_horse/patrones.py): los formados que Alejandro aún no revisó y los que proponen revisar
    # una frase del nodo. Solo se listan: revisar o cambiar el nodo es decisión suya.
    pr = RAIZ / "research" / "black_horse" / "patrones.json"
    pats = json.loads(pr.read_text(encoding="utf-8")).get("patrones", []) if pr.exists() else []
    por_revisar = [{"id": p["id"], "nombre": p["nombre"], "senales": [s["id"] for s in p["senales"]]}
                   for p in pats if p["estado"] == "formado" and not p.get("revisado")]
    revisar_nodo = [{"id": p["id"], "nodo": p["nodo"], "frase_nodo": p.get("frase_nodo", "")}
                    for p in pats if p["estado"] == "formado" and p["tipo"] in ("contradiccion", "divergencia")]
    return {"senales_semana": semana, "integradas_semana": integradas,
            "patrones_por_revisar": por_revisar, "patrones_que_piden_revisar_nodo": revisar_nodo}


def novedades(db):
    cons, temas, usos = leer(db)
    base = (json.loads(IMPACTO.read_text(encoding="utf-8")) if IMPACTO.exists() else {}).get("base", {})
    hoy = dt.date.today()
    previas = {(d.get("fecha"), d.get("decision")) for d in base.get("decisiones", [])}
    decisiones = [u for u in usos.values() if u.get("valor") == "decision"
                  and (str(u.get("at", ""))[:10], u.get("decision", "")) not in previas]
    no_util = [{"consulta_id": k, "q": (cons.get(k) or {}).get("q", "")} for k, u in usos.items() if u.get("valor") == "no_util"]
    sin_avisar = [{"tema_id": k, "tema": t.get("tema", k)} for k, t in temas.items() if t.get("protocolo") and not t.get("avisado")]
    nuevas, nuevas_val = len(cons) - base.get("consultas", 0), len(usos) - base.get("valoradas", 0)
    desde = (hoy - dt.timedelta(days=DIAS_RESUMEN)).isoformat()
    ult = estado().get("ultimo_resumen", "")
    toca = not ult or (hoy - dt.date.fromisoformat(ult)).days >= DIAS_RESUMEN
    mes = {"consultas": sum(1 for c in cons.values() if str(c.get("at", "")) >= desde),
           "valoradas": sum(1 for u in usos.values() if str(u.get("at", "")) >= desde),
           "ultima_consulta": max((str(c.get("at", ""))[:10] for c in cons.values()), default="")}
    r = {"consultas_nuevas": nuevas, "valoraciones_nuevas": nuevas_val, "semana_7d": sum(
            1 for c in cons.values() if str(c.get("at", "")) >= (hoy - dt.timedelta(days=7)).isoformat()),
         "decisiones_nuevas": [{"decision": u.get("decision", ""), "donde": u.get("donde", ""), "node": u.get("node", "")} for u in decisiones],
         "no_util": no_util, "protocolos_sin_avisar": sin_avisar,
         "lobo": lobo(hoy),
         "black_horse": black_horse(hoy),
         "hay_novedades": bool(nuevas or nuevas_val or decisiones or no_util or sin_avisar or lobo(hoy)["vigencias_por_confirmar"]
                               or black_horse(hoy)["senales_semana"]),
         "toca_resumen_mensual": toca, "ultimos_28_dias": mes}
    print(json.dumps(r, ensure_ascii=False, indent=1))


def backlog(db):
    cons, temas, _ = leer(db)
    fila = defaultdict(Counter)
    for c in cons.values():
        fila[c.get("tema_id") or "(sin tema)"][c.get("cubierto") or "no"] += 1
    for k in temas:
        fila.setdefault(k, Counter())
    orden = sorted(fila, key=lambda k: (-fila[k]["no"], -fila[k]["parcial"], -sum(fila[k].values()), k))
    activos = 0
    lineas = []
    for k in orden:
        f, t = fila[k], temas.get(k, {})
        prot = "no"
        if t.get("protocolo"):
            activos += 1
            prot = "**sí** desde " + str(t.get("protocolo_fecha", ""))[:10] + (" (avisado)" if t.get("avisado") else "")
        lineas.append(f"| {k} | {sum(f.values())} | {f['no']} | {f['parcial']} | {f['si']} | {prot} |")
    BACKLOG.write_text(f"""# Backlog de temas de Mu

> Generado a partir de las preguntas hechas a Mu (artefacto "Pregúntale a Mu" y sesiones de Claude Code).
> Fuente de verdad: colecciones `consultas` y `temas` de la base del artefacto
> (https://claude.ai/artifact/3564MJATLFeuP7soFwpPSm). Este archivo es una foto que regenera la revisión
> semanal (rutina "Protocolo de temas e impacto de Mu", lunes 8:54 hora de Lima) con
> `python research/grafo/revision_semanal.py backlog --db <dir>`. No editarlo a mano.

**Protocolo:** un tema se activa cuando acumula **más de {UMBRAL} consultas sin cobertura** (Mu no lo tiene guardado o
su respuesta no cita ninguna fuente). Al activarse, se avisa al usuario que debe explorarse como conocimiento
nuevo (por ejemplo con `/trinidad`) y crear o ampliar su nodo.

| Tema | Consultas | ✗ sin cobertura | ~ parcial | ✓ cubiertas | Protocolo |
|---|---|---|---|---|---|
""" + "\n".join(lineas) + f"""

*Última revisión: {dt.date.today().isoformat()} ({len(cons)} consultas, {len(fila)} temas, {activos} protocolos activos).*
""", encoding="utf-8")
    print(f"ok: {BACKLOG.relative_to(RAIZ)} · {len(fila)} temas")


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("novedades", "backlog", "resumen-hecho"):
        sys.exit(__doc__)
    if a[0] == "resumen-hecho":
        e = estado()
        e["ultimo_resumen"] = dt.date.today().isoformat()
        ESTADO.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return print("ok")
    if "--db" not in a:
        sys.exit("falta --db DIR")
    db = a[a.index("--db") + 1]
    (novedades if a[0] == "novedades" else backlog)(db)


if __name__ == "__main__":
    main()
