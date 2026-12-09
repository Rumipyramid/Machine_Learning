#!/usr/bin/env python3
"""
validate.py — Harness de validacion del generador de usuarios sinteticos (lapuerta v1.4).

Mide la calidad del generador en cinco ejes:

  1) MARGINALES vs OBJETIVO (con tolerancia)   -> validez de calibracion + golden test
  2) ASOCIACIONES + SEGMENTOS + VARIANZA       -> estructura interna, anclas regionales/etarias y varianza intra-celda
  3) INTERVALOS bootstrap                      -> incertidumbre de muestreo
  4) INCERTIDUMBRE DE PARAMETROS (--sensitivity)-> incertidumbre epistemica sobre supuestos (RF6/PF6)
  5) ESTABILIDAD (--stability)                 -> varianza vs n minimo por segmento
  6) BENCHMARK EXTERNO (--benchmark csv)       -> contraste por segmento contra microdato real (p. ej. ENAHO)

Uso:
  python validate.py                      # reporte completo (n grande)
  python validate.py --n 20000 --seed 7
  python validate.py --check              # solo pass/fail; exit code 1 si algo falla (CI)
  python validate.py --sensitivity        # incluye rango por incertidumbre de parametros
  python validate.py --stability          # incluye la curva varianza vs n (mas lento)
  python validate.py --joint fitted.csv   # validar sembrando desde una conjunta IPF/ENAHO
  python validate.py --benchmark real.csv # comparar tasas por segmento contra CSV externo

Solo libreria estandar + el generador del mismo directorio.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import math
import os
import random
import statistics
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("synthgen", os.path.join(HERE, "generate_synthetic_users.py"))
synthgen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(synthgen)


# --------------------------------------------------------------------------- #
# Generacion de poblacion (con o sin semilla conjunta / perturbacion)
# --------------------------------------------------------------------------- #

def gen_population(n: int, seed: int, joint_path: str | None = None,
                   schema: dict | None = None) -> list[dict]:
    rng = random.Random(seed)
    sc = schema if schema is not None else synthgen.load_schema()
    sampler = None
    if joint_path:
        _, sampler = synthgen.load_joint_sampler(joint_path)
    return [synthgen.generate_user(rng, sc, i,
                                   base_override=sampler(rng) if sampler else None)
            for i in range(n)]


def rate(U: list[dict], pred) -> float:
    return sum(1 for u in U if pred(u)) / (len(U) or 1)


# --------------------------------------------------------------------------- #
# 1) Marginales vs objetivo (con tolerancia)
# --------------------------------------------------------------------------- #
# (objetivo, tolerancia_abs, predicado). Objetivos anclados en SBS/APESEG/BCRP/INEI/F-772.

TARGETS = {
    "any_insurance (tiene seguro)":  (0.40,  0.04,  lambda u: u["tenencia_seguro"] != "ninguno"),
    "desconfia":                     (0.48,  0.05,  lambda u: u["confianza_aseguradora"] == "desconfia"),
    "seguro_desastres":              (0.033, 0.015, lambda u: u["seguro_desastres_naturales"]),
    "bancarizado":                   (0.59,  0.05,  lambda u: u["bancarizado"]),
    "sin cobertura previsional":     (0.60,  0.07,  lambda u: u["cobertura_previsional"] == "ninguna"),
    "comparte datos pricing (alta)": (0.15,  0.05,  lambda u: u["disposicion_compartir_datos_pricing"] == "alta"),
    "trabajo plataforma digital":    (0.07,  0.025, lambda u: u["trabajo_plataforma_digital"]),
    "propension microseguro (alta)": (0.34,  0.06,  lambda u: u["propension_microseguro"] == "alta"),
    "exposicion inundacion (alta)":  (0.575, 0.04,  lambda u: u["exposicion_inundacion_nino"] == "alta"),
}


def report_marginales(U: list[dict]) -> bool:
    print("── 1. MARGINALES vs OBJETIVO " + "─" * 40)
    print(f"{'indicador':32} {'modelo':>8} {'objetivo':>9} {'tol':>6}  estado")
    all_ok = True
    for name, (target, tol, pred) in TARGETS.items():
        val = rate(U, pred)
        ok = abs(val - target) <= tol
        all_ok &= ok
        print(f"{name:32} {val:8.3f} {target:9.3f} {tol:6.3f}  {'OK' if ok else 'FUERA'}")
    print(f"  → {'TODAS dentro de tolerancia' if all_ok else 'HAY MARGINALES FUERA DE RANGO'}\n")
    return all_ok


# --------------------------------------------------------------------------- #
# 2) Asociaciones por pares, segmentos anclados y varianza intra-celda
# --------------------------------------------------------------------------- #

def cond_rate_by(U, dim, pred):
    """Tasa de `pred` por nivel de `dim`."""
    g = defaultdict(list)
    for u in U:
        g[u[dim]].append(u)
    return {lvl: rate(sub, pred) for lvl, sub in g.items()}


def is_monotonic(rates: dict, order: list, decreasing=True, slack=0.015) -> bool:
    """Verifica monotonia a lo largo de `order` (permite pequeno ruido `slack`)."""
    seq = [rates[k] for k in order if k in rates]
    for a, b in zip(seq, seq[1:]):
        if decreasing and b > a + slack:
            return False
        if not decreasing and b < a - slack:
            return False
    return True


def cramers_v(U, a, b) -> float:
    """Cramer's V entre dos variables categoricas (0=independencia, 1=asociacion total)."""
    rows = sorted({u[a] for u in U})
    cols = sorted({u[b] for u in U})
    ri = {v: i for i, v in enumerate(rows)}
    ci = {v: i for i, v in enumerate(cols)}
    table = [[0] * len(cols) for _ in rows]
    for u in U:
        table[ri[u[a]]][ci[u[b]]] += 1
    n = len(U)
    rt = [sum(r) for r in table]
    ct = [sum(c) for c in zip(*table)]
    chi2 = 0.0
    for i in range(len(rows)):
        for j in range(len(cols)):
            exp = rt[i] * ct[j] / n if n else 0
            if exp > 0:
                chi2 += (table[i][j] - exp) ** 2 / exp
    k = min(len(rows), len(cols))
    return math.sqrt(chi2 / (n * (k - 1))) if n and k > 1 else 0.0


def report_asociaciones(U: list[dict]) -> bool:
    print("── 2. ASOCIACIONES, SEGMENTOS Y VARIANZA INTRA-CELDA " + "─" * 15)
    ok_all = True

    checks = [
        ("Tenencia ↑ con NSE (A→E decrec.)", "nse", ["A", "B", "C", "D", "E"], True,
         lambda u: u["tenencia_seguro"] != "ninguno"),
        ("Tenencia ↓ con sesgo presente (bajo→alto decrec.)", "sesgo_presente", ["bajo", "medio", "alto"], True,
         lambda u: u["tenencia_seguro"] != "ninguno"),
        ("Tenencia ↑ con educacion (alta→baja decrec.)", "educacion_financiera", ["alta", "media", "baja"], True,
         lambda u: u["tenencia_seguro"] != "ninguno"),
        ("Educacion financiera alta ↑ con NSE (A→E decrec.)", "nse", ["A", "B", "C", "D", "E"], True,
         lambda u: u["educacion_financiera"] == "alta"),
        ("Sesgo presente alto ↓ con NSE (E→A decrec.)", "nse", ["E", "D", "C", "B", "A"], True,
         lambda u: u["sesgo_presente"] == "alto"),
        ("Vivienda formal ↑ con NSE (A→E decrec.)", "nse", ["A", "B", "C", "D", "E"], True,
         lambda u: u["tenencia_vivienda"] == "propietario_formal"),
        ("Enfermedad cronica ↑ con generacion (Boomer→GenZ decrec.)", "generacion",
         ["Boomer_60_mas", "Gen_X_44_59", "Millennial_28_43", "Gen_Z_18_27"], True,
         lambda u: u["enfermedad_cronica"]),
        ("Canal directo digital ↑ en jovenes (GenZ→Boomer decrec.)", "generacion",
         ["Gen_Z_18_27", "Millennial_28_43", "Gen_X_44_59", "Boomer_60_mas"], True,
         lambda u: u["canal_preferido"] == "directo_digital"),
        ("Desastres ↑ con exposicion sismica (alta→baja decrec.)", "exposicion_riesgo_sismico",
         ["alta", "media", "baja"], True,
         lambda u: u["seguro_desastres_naturales"]),
        ("Comparte datos ↑ con apertura_datos_ia (alta→baja decrec.)", "apertura_datos_ia",
         ["alta", "media", "baja"], True,
         lambda u: u["disposicion_compartir_datos_pricing"] == "alta"),
        ("Comparte datos ↑ con confianza_aseguradora (confia→desconfia decrec.)", "confianza_aseguradora",
         ["confia_plena", "neutral", "desconfia"], True,
         lambda u: u["disposicion_compartir_datos_pricing"] == "alta"),
        ("Desconfianza ↑ con experiencia negativa de siniestro (neg→pos decrec.)", "experiencia_siniestro",
         ["negativa_propia_o_cercana", "ninguna", "positiva"], True,
         lambda u: u["confianza_aseguradora"] == "desconfia"),
        ("Tenencia de auto ↑ con NSE (A→E decrec.)", "nse", ["A", "B", "C", "D", "E"], True,
         lambda u: u["tenencia_vehiculo"] == "auto"),
    ]
    for desc, dim, order, dec, pred in checks:
        rates = cond_rate_by(U, dim, pred)
        ok = is_monotonic(rates, order, decreasing=dec)
        ok_all &= ok
        seq = "  ".join(f"{k}={rates.get(k,0):.2f}" for k in order)
        print(f"  [{'OK' if ok else '!!'}] {desc}\n         {seq}")

    # Anclas de segmento reales (APEIM 2025 F-1204 e INEI ENAHO 3T 2024 F-1205)
    lima = [u for u in U if u["region"] == "Lima_Metropolitana"]
    sierra = [u for u in U if u["region"] == "Sierra"]
    p_ab_lima = rate(lima, lambda u: u["nse"] in ("A", "B"))
    p_ab_sierra = rate(sierra, lambda u: u["nse"] in ("A", "B"))
    ok_lima = abs(p_ab_lima - 0.21) <= 0.03 and p_ab_lima > p_ab_sierra * 2.5
    ok_all &= ok_lima
    print(f"  [{'OK' if ok_lima else '!!'}] Segmento APEIM 2025 (F-1204): Lima NSE A/B={p_ab_lima:.3f} (obj 0.210) >> Sierra={p_ab_sierra:.3f}")

    boomers = [u for u in U if u["generacion"] == "Boomer_60_mas"]
    p_cron_60 = rate(boomers, lambda u: u["enfermedad_cronica"])
    ok_cron = abs(p_cron_60 - 0.798) <= 0.03
    ok_all &= ok_cron
    print(f"  [{'OK' if ok_cron else '!!'}] Segmento INEI 3T 2024 (F-1205): cronica en 60+={p_cron_60:.3f} (obj 0.798)")

    # Broker eleva confianza: P(desconfia|broker) < P(desconfia|global)
    p_broker = rate([u for u in U if u["canal_preferido"] == "broker_corredor"],
                    lambda u: u["confianza_aseguradora"] == "desconfia")
    p_global = rate(U, lambda u: u["confianza_aseguradora"] == "desconfia")
    ok = p_broker < p_global
    ok_all &= ok
    print(f"  [{'OK' if ok else '!!'}] Broker reduce desconfianza: broker={p_broker:.2f} < global={p_global:.2f}")

    # WTP asegurado > no asegurado
    wtp_a = statistics.mean([u["wtp_ratio"] for u in U if u["tenencia_seguro"] != "ninguno"] or [0])
    wtp_n = statistics.mean([u["wtp_ratio"] for u in U if u["tenencia_seguro"] == "ninguno"] or [0])
    ok = wtp_a > wtp_n
    ok_all &= ok
    print(f"  [{'OK' if ok else '!!'}] WTP asegurado > no asegurado: {wtp_a:.2f} > {wtp_n:.2f}")

    # Varianza intra-celda no nula en acceso_digital y propension_microseguro
    cells_acc = defaultdict(set)
    cells_mic = defaultdict(set)
    for u in U:
        cells_acc[(u["region"], u["nse"], u["generacion"])].add(u["acceso_digital"])
        cells_mic[(u["nse"], u["situacion_laboral"], u["acceso_digital"])].add(u["propension_microseguro"])
    var_acc = sum(1 for v in cells_acc.values() if len(v) > 1) / (len(cells_acc) or 1)
    var_mic = sum(1 for v in cells_mic.values() if len(v) > 1) / (len(cells_mic) or 1)
    ok_var = var_acc >= 0.75 and var_mic >= 0.75
    ok_all &= ok_var
    print(f"  [{'OK' if ok_var else '!!'}] Varianza intra-celda (>1 valor): acceso_digital={var_acc:.0%}, microseguro={var_mic:.0%}")

    # Fuerza de asociacion (informativo)
    print("\n  Fuerza de asociacion (Cramer's V):")
    print(f"    region × NSE                = {cramers_v(U, 'region', 'nse'):.3f}")
    print(f"    NSE × educacion_financiera  = {cramers_v(U, 'nse', 'educacion_financiera'):.3f}")
    print(f"    NSE × tenencia_seguro       = {cramers_v(U, 'nse', 'tenencia_seguro'):.3f}")
    print(f"    region × exposicion_sismica = {cramers_v(U, 'region', 'exposicion_riesgo_sismico'):.3f}")
    print(f"  → {'estructura coherente' if ok_all else 'REVISAR: alguna relacion no se cumple'}\n")
    return ok_all


# --------------------------------------------------------------------------- #
# 3) Intervalos bootstrap (incertidumbre de muestreo)
# --------------------------------------------------------------------------- #

def bootstrap_ci(flags01: list[int], B: int = 1000, seed: int = 0, alpha: float = 0.05):
    """IC percentil para una proporcion a partir de indicadores 0/1."""
    rng = random.Random(seed)
    n = len(flags01)
    if n == 0:
        return (0.0, 0.0)
    means = []
    for _ in range(B):
        s = sum(flags01[rng.randrange(n)] for _ in range(n))
        means.append(s / n)
    means.sort()
    lo = means[int((alpha / 2) * B)]
    hi = means[min(B - 1, int((1 - alpha / 2) * B))]
    return (lo, hi)


def report_bootstrap(U: list[dict], B: int = 1000, seed: int = 0) -> None:
    print(f"── 3. INTERVALOS BOOTSTRAP (muestreo · B={B}, IC 95%) " + "─" * 15)
    for name, (_, _, pred) in TARGETS.items():
        flags = [1 if pred(u) else 0 for u in U]
        est = sum(flags) / (len(flags) or 1)
        lo, hi = bootstrap_ci(flags, B=B, seed=seed)
        print(f"  {name:32} {est:6.3f}  IC95% [{lo:.3f}, {hi:.3f}]  (±{(hi-lo)/2:.3f})")
    print()


# --------------------------------------------------------------------------- #
# 4) Incertidumbre de parametros / supuestos (RF6/PF6)
# --------------------------------------------------------------------------- #

def report_sensitivity(n: int = 3000, reps: int = 30, seed: int = 42,
                       joint: str | None = None) -> None:
    print(f"── 4. INCERTIDUMBRE DE PARAMETROS (supuestos · {reps} escenarios, n={n}) ─")
    base_schema = synthgen.load_schema()
    rng_p = random.Random(seed + 777)
    vals = {name: [] for name in TARGETS}
    for r in range(reps):
        sc = synthgen.perturb_schema(base_schema, rng_p)
        U = gen_population(n, seed=2000 + r, joint_path=joint, schema=sc)
        for name, (_, _, pred) in TARGETS.items():
            vals[name].append(rate(U, pred))
    print(f"{'indicador':32} {'mediana':>8} {'p05–p95 (supuestos)':>22} {'ancho':>7}")
    for name in TARGETS:
        s = sorted(vals[name])
        med = statistics.median(s)
        lo = s[max(0, int(0.05 * len(s)))]
        hi = s[min(len(s) - 1, int(0.95 * len(s)))]
        print(f"  {name:30} {med:8.3f}   [{lo:.3f}, {hi:.3f}]   ±{(hi-lo)/2:.3f}")
    print("  → refleja cuanto mueve los resultados la incertidumbre sobre supuestos (incl. sesgo_presente RF6).\n")


# --------------------------------------------------------------------------- #
# 5) Estabilidad (varianza vs n)
# --------------------------------------------------------------------------- #

def report_stability(ns=(100, 500, 1000, 5000), reps: int = 30, joint=None) -> None:
    print(f"── 5. ESTABILIDAD (any-insurance · {reps} semillas por n) " + "─" * 13)
    print(f"{'n':>7} {'media':>8} {'desv.est':>9} {'rango (min–max)':>22}")
    for n in ns:
        vals = []
        for r in range(reps):
            U = gen_population(n, seed=1000 + r, joint_path=joint)
            vals.append(rate(U, lambda u: u["tenencia_seguro"] != "ninguno"))
        sd = statistics.pstdev(vals)
        print(f"{n:7d} {statistics.mean(vals):8.3f} {sd:9.3f}   {min(vals):.3f}–{max(vals):.3f}")
    print("  → a mayor n, menor desviacion. Usa esto para fijar el n minimo por segmento.\n")


# --------------------------------------------------------------------------- #
# 6) Benchmark externo por segmento (p. ej. ENAHO)
# --------------------------------------------------------------------------- #

def report_benchmark(U: list[dict], path: str) -> None:
    """Compara proporciones por segmento contra un CSV externo con columnas:
    dimension, nivel, indicador, tasa_real (donde indicador es campo=valor)."""
    print(f"── 6. BENCHMARK EXTERNO ({os.path.basename(path)}) " + "─" * 24)
    with open(path, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print("  [!] archivo vacio.\n")
        return
    print(f"{'segmento':28} {'indicador':24} {'modelo':>7} {'real':>7} {'diff':>7}")
    diffs = []
    for r in rows:
        dim, lvl, ind = r["dimension"].strip(), r["nivel"].strip(), r["indicador"].strip()
        real = float(r["tasa_real"])
        field, val = ind.split("=", 1)
        sub = [u for u in U if str(u.get(dim)) == lvl]
        mod = rate(sub, lambda u, f=field, v=val: str(u.get(f)).lower() == v.lower())
        d = mod - real
        diffs.append(abs(d))
        print(f"  {dim}={lvl:20} {ind:24} {mod:7.3f} {real:7.3f} {d:+7.3f}")
    print(f"  → error absoluto medio (MAE) = {statistics.mean(diffs):.3f}\n")


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Harness de validacion del generador de usuarios sinteticos.")
    p.add_argument("--n", type=int, default=20000, help="tamano de la muestra de validacion")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--bootstrap", type=int, default=1000, help="replicas bootstrap (0 = omitir)")
    p.add_argument("--sensitivity", action="store_true",
                   help="incluir analisis de incertidumbre epistemica sobre parametros (RF6/PF6)")
    p.add_argument("--sens-reps", type=int, default=30, help="escenarios para --sensitivity")
    p.add_argument("--stability", action="store_true", help="incluir curva varianza vs n (mas lento)")
    p.add_argument("--joint", default=None, help="sembrar variables base desde una conjunta IPF/ENAHO")
    p.add_argument("--benchmark", default=None, help="CSV de tasas reales por segmento para contraste")
    p.add_argument("--check", action="store_true",
                   help="modo CI: solo pass/fail de marginales+asociaciones; exit 1 si falla")
    args = p.parse_args(argv)

    U = gen_population(args.n, args.seed, joint_path=args.joint)
    seed_note = f" · joint={args.joint}" if args.joint else ""
    print(f"\nVALIDACION · n={len(U)} · semilla={args.seed}{seed_note}\n")

    ok_marg = report_marginales(U)
    ok_assoc = report_asociaciones(U)

    if args.check:
        ok = ok_marg and ok_assoc
        print(f"RESULTADO: {'PASS ✓' if ok else 'FAIL ✗'}")
        return 0 if ok else 1

    if args.bootstrap:
        report_bootstrap(U, B=args.bootstrap, seed=args.seed)
    if args.sensitivity:
        report_sensitivity(reps=args.sens_reps, seed=args.seed, joint=args.joint)
    if args.stability:
        report_stability(joint=args.joint)
    if args.benchmark:
        report_benchmark(U, args.benchmark)

    print("Listo. (usa --check para CI, --sensitivity para supuestos, --stability para varianza vs n)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
