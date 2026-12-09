#!/usr/bin/env python3
"""
Generador de usuarios sinteticos - consumidores de seguros (Peru).

Muestrea perfiles a partir de la matriz de variables y modelos derivados
definidos en synthetic_user_schema.json (v1.5, 27 variables, calibrados con
SBS 2023, APESEG, APEIM 2025/ENAHO 2024, INEI ENAHO 2024-2025 y literatura
conductual; ver research/_nodes/modelo-personas-sinteticas.md).

Uso:
    python generate_synthetic_users.py --n 1000 --out usuarios.csv --seed 42
    python generate_synthetic_users.py --n 5            # imprime en consola
    python generate_synthetic_users.py --n 1000 --perturb-params --seed 42

Solo usa la libreria estandar (random, json, csv, argparse, math, copy).
"""
from __future__ import annotations

import argparse
import copy
import csv
import json
import math
import os
import random
import sys

SCHEMA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "synthetic_user_schema.json")


def load_schema(path: str = SCHEMA_PATH) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# Alias: columna de la tabla conjunta (IPF/ENAHO) -> campo base del generador.
JOINT_ALIASES = {
    "nse": "nse", "nse_proxy": "nse",
    "region": "region",
    "educacion": "educacion_financiera", "educacion_financiera": "educacion_financiera",
    "generacion": "generacion",
    "genero": "genero",
    "sesgo_presente": "sesgo_presente",
    "canal_preferido": "canal_preferido",
    "tenencia_vivienda": "tenencia_vivienda",
}


def load_joint_sampler(path: str):
    """Lee una tabla conjunta ajustada (salida de ipf.py o enaho_loader.py) y
    devuelve (campos_base_cubiertos, funcion_muestreo(rng)->dict campo->valor)."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        ignore = {"peso", "peso_expandido", "proporcion"}
        w_idx = None
        for cand in ("peso", "peso_expandido"):
            if cand in header:
                w_idx = header.index(cand)
                break
        if w_idx is None:
            raise SystemExit(f"[!] {path}: no encuentro columna de peso (peso/peso_expandido)")
        dim_cols = [(i, c) for i, c in enumerate(header) if c not in ignore]
        mapped = [(i, JOINT_ALIASES[c]) for i, c in dim_cols if c in JOINT_ALIASES]
        if not mapped:
            raise SystemExit(f"[!] {path}: ninguna columna mapea a una variable base "
                             f"({sorted(set(JOINT_ALIASES.values()))})")
        keys, weights = [], []
        for row in reader:
            if not row:
                continue
            try:
                w = float(row[w_idx])
            except ValueError:
                continue
            keys.append(tuple(row[i] for i, _ in mapped))
            weights.append(w)
    fields = [f for _, f in mapped]

    def sampler(rng: random.Random) -> dict:
        choice = rng.choices(keys, weights=weights, k=1)[0]
        return dict(zip(fields, choice))

    return fields, sampler


def weighted_choice(rng: random.Random, dist: dict) -> str:
    """Elige una clave segun el peso (probabilidad) asociado."""
    keys = list(dist.keys())
    weights = list(dist.values())
    return rng.choices(keys, weights=weights, k=1)[0]


def sigmoid(x: float) -> float:
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


def ordered_logit_choice(rng: random.Random, score: float, umbral_alta: float,
                         umbral_media: float, escala: float = 0.65,
                         labels: tuple[str, str, str] = ("alta", "media", "baja")) -> str:
    """Muestrea 3 niveles ordenados desde un modelo logit ordenado estocastico.
    Evita celdas deterministas (varianza cero) preservando la monotonia del score."""
    hi, mid, lo = labels
    if escala <= 0:
        if score >= umbral_alta:
            return hi
        if score >= umbral_media:
            return mid
        return lo
    p_hi = sigmoid((score - umbral_alta) / escala)
    p_hi_or_mid = sigmoid((score - umbral_media) / escala)
    u = rng.random()
    if u < p_hi:
        return hi
    if u < p_hi_or_mid:
        return mid
    return lo


def perturb_schema(schema: dict, rng: random.Random) -> dict:
    """Devuelve una copia del schema perturbada dentro de `incertidumbre_parametros`."""
    sc = copy.deepcopy(schema)
    rangos = sc.get("incertidumbre_parametros", {}).get("rangos", {})
    if not rangos:
        return sc

    if "sesgo_presente_escala" in rangos:
        r = rangos["sesgo_presente_escala"]
        factor = rng.uniform(r["min"], r["max"])
        for model_key, dict_key in (("tenencia_seguro", "drivers"),
                                    ("propension_microseguro", "score")):
            sp = sc["modelos_derivados"][model_key][dict_key]["sesgo_presente"]
            for k in sp:
                sp[k] = round(sp[k] * factor, 4)

    if "confianza_desconfia_delta" in rangos:
        r = rangos["confianza_desconfia_delta"]
        delta = rng.uniform(r["min"], r["max"])
        m = sc["modelos_derivados"]["confianza_aseguradora"]["marginal_objetivo"]
        new_d = max(0.05, min(0.85, m["desconfia"] + delta))
        diff = new_d - m["desconfia"]
        m["desconfia"] = new_d
        m["neutral"] = max(0.05, m["neutral"] - diff * 0.5)
        m["confia_plena"] = max(0.05, m["confia_plena"] - diff * 0.5)
        tot = sum(m.values())
        for k in m:
            m[k] /= tot

    if "tenencia_intercepto_delta" in rangos:
        r = rangos["tenencia_intercepto_delta"]
        sc["modelos_derivados"]["tenencia_seguro"]["drivers"]["intercepto"] += rng.uniform(r["min"], r["max"])

    if "bancarizado_intercepto_delta" in rangos:
        r = rangos["bancarizado_intercepto_delta"]
        sc["variables"]["bancarizado"]["score"]["intercepto"] += rng.uniform(r["min"], r["max"])

    if "disposicion_datos_escala" in rangos:
        r = rangos["disposicion_datos_escala"]
        factor = rng.uniform(r["min"], r["max"])
        tabla = sc["modelos_derivados"]["disposicion_compartir_datos_pricing"]["tabla"]
        for ap in tabla:
            for cf in tabla[ap]:
                row = tabla[ap][cf]
                new_alta = max(0.01, min(0.85, row["alta"] * factor))
                rem = 1.0 - new_alta
                old_rem = row["media"] + row["baja"]
                if old_rem > 0:
                    row["alta"] = new_alta
                    row["media"] = rem * (row["media"] / old_rem)
                    row["baja"] = rem * (row["baja"] / old_rem)
    return sc


def sample_generacion(rng: random.Random, schema: dict, region: str) -> str:
    var = schema["variables"]["generacion"]
    if "tabla" in var and region in var["tabla"]:
        return weighted_choice(rng, var["tabla"][region])
    return weighted_choice(rng, var["categorias"])


def sample_edad(rng: random.Random, schema: dict, generacion: str) -> int:
    cfg = schema["variables"]["edad"]["rangos"][generacion]
    lo, hi = cfg["min"], cfg["max"]
    if "moda" in cfg:
        return int(round(rng.triangular(lo, hi, cfg["moda"])))
    return rng.randint(lo, hi)


def sample_nse(rng: random.Random, schema: dict, region: str) -> str:
    var = schema["variables"]["nse"]
    if "tabla" in var:
        return weighted_choice(rng, var["tabla"][region])
    return weighted_choice(rng, var["categorias"])


def sample_composicion_hogar(rng: random.Random, schema: dict, generacion: str) -> str:
    return weighted_choice(rng, schema["variables"]["composicion_hogar"]["tabla"][generacion])


def sample_educacion(rng: random.Random, schema: dict, nse: str) -> str:
    var = schema["variables"]["educacion_financiera"]
    if "tabla" in var:
        return weighted_choice(rng, var["tabla"][nse])
    return weighted_choice(rng, var["categorias"])


def sample_sesgo(rng: random.Random, schema: dict, nse: str) -> str:
    var = schema["variables"]["sesgo_presente"]
    if "tabla" in var:
        return weighted_choice(rng, var["tabla"][nse])
    return weighted_choice(rng, var["categorias"])


def sample_canal(rng: random.Random, schema: dict, generacion: str) -> str:
    var = schema["variables"]["canal_preferido"]
    if "tabla" in var:
        return weighted_choice(rng, var["tabla"][generacion])
    return weighted_choice(rng, var["categorias"])


def sample_experiencia_siniestro(rng: random.Random, schema: dict, nse: str) -> str:
    return weighted_choice(rng, schema["variables"]["experiencia_siniestro"]["tabla"][nse])


def sample_confianza(rng: random.Random, schema: dict, canal: str,
                     experiencia: str, edu: str, nse: str) -> str:
    model = schema["modelos_derivados"]["confianza_aseguradora"]
    base = dict(model["marginal_objetivo"])
    shift = (
        float(model.get("ajuste_por_canal", {}).get(canal, 0.0))
        + float(model.get("ajuste_por_experiencia", {}).get(experiencia, 0.0))
        + float(model.get("ajuste_por_educacion", {}).get(edu, 0.0))
        + float(model.get("ajuste_por_nse", {}).get(nse, 0.0))
    )
    base["confia_plena"] = max(0.02, min(0.85, base["confia_plena"] + shift))
    base["desconfia"] = max(0.02, min(0.88, base["desconfia"] - shift))
    tot = sum(base.values())
    for k in base:
        base[k] /= tot
    return weighted_choice(rng, base)


def sample_enfermedad_cronica(rng: random.Random, schema: dict, generacion: str) -> bool:
    p = schema["variables"]["enfermedad_cronica"]["prob_por_generacion"][generacion]
    return rng.random() < p


def sample_tenencia_vivienda(rng: random.Random, schema: dict, nse: str) -> str:
    return weighted_choice(rng, schema["variables"]["tenencia_vivienda"]["tabla"][nse])


def sample_situacion_laboral(rng: random.Random, schema: dict, nse: str, region: str) -> str:
    var = schema["variables"]["situacion_laboral"]
    dist = dict(var["tabla"][nse])
    mult = var.get("multiplicador_formal_por_region", {}).get(region, 1.0)
    dist["formal_dependiente"] = max(0.02, dist["formal_dependiente"] * mult)
    tot = sum(dist.values())
    for k in dist:
        dist[k] /= tot
    return weighted_choice(rng, dist)


def sample_tenencia_vehiculo(rng: random.Random, schema: dict, region: str, nse: str) -> str:
    var = schema["variables"]["tenencia_vehiculo"]
    base = dict(var["tabla"][region])
    mults = var.get("multiplicadores_por_nse", {}).get(nse, {})
    for k in base:
        base[k] *= mults.get(k, 1.0)
    tot = sum(base.values()) or 1.0
    for k in base:
        base[k] /= tot
    return weighted_choice(rng, base)


def sample_cobertura_previsional(rng: random.Random, schema: dict, situacion: str) -> str:
    return weighted_choice(rng, schema["variables"]["cobertura_previsional"]["tabla"][situacion])


def sample_acceso_digital(rng: random.Random, schema: dict, region: str, nse: str,
                          generacion: str, genero: str) -> str:
    s = schema["variables"]["acceso_digital"]["score"]
    score = (s["intercepto"] + s["region"][region] + s["nse"][nse]
             + s["generacion"][generacion] + s.get("genero", {}).get(genero, 0.0))
    return ordered_logit_choice(rng, score, s["umbral_alta"], s["umbral_media"],
                                s.get("escala", 0.65))


def sample_bancarizado(rng: random.Random, schema: dict, nse: str, region: str,
                       acceso: str, genero: str) -> bool:
    s = schema["variables"]["bancarizado"]["score"]
    score = (s["intercepto"] + s["nse"][nse] + s["region"][region]
             + s["acceso_digital"][acceso] + s.get("genero", {}).get(genero, 0.0))
    return rng.random() < sigmoid(score)


def sample_trabajo_plataforma_digital(rng: random.Random, schema: dict, situacion: str,
                                      generacion: str, acceso: str) -> bool:
    s = schema["variables"]["trabajo_plataforma_digital"]["score"]
    score = (s["intercepto"] + s["situacion_laboral"][situacion]
             + s["generacion"][generacion] + s["acceso_digital"][acceso])
    return rng.random() < sigmoid(score)


def sample_tenencia(rng: random.Random, schema: dict, nse: str, edu: str, sesgo: str,
                    confianza: str, situacion: str, bancarizado: bool, vehiculo: str,
                    cobertura_prev: str) -> str:
    d = schema["modelos_derivados"]["tenencia_seguro"]["drivers"]
    score = (d["intercepto"]
             + d["nse"][nse]
             + d["educacion_financiera"][edu]
             + d["sesgo_presente"][sesgo]
             + d["confianza_aseguradora"][confianza]
             + d["situacion_laboral"][situacion]
             + d["bancarizado"]["true" if bancarizado else "false"]
             + d["tenencia_vehiculo"][vehiculo]
             + d["cobertura_previsional"][cobertura_prev])
    p_any = sigmoid(score)
    if rng.random() >= p_any:
        return "ninguno"
    sp = schema["modelos_derivados"]["tenencia_seguro"]["split_voluntario"]
    p_voluntario = sp["p_voluntario_por_nse"][nse]
    if situacion == "formal_dependiente":
        p_voluntario *= sp["factor_formal_dependiente"]
    if vehiculo == "auto":
        p_voluntario *= sp["factor_auto"]
    return "voluntario" if rng.random() < p_voluntario else "solo_obligatorio"


def sample_desastres(rng: random.Random, schema: dict, nse: str,
                     exposicion_sismica: str, exposicion_nino: str,
                     tenencia: str, vivienda: str) -> bool:
    cfg = schema["modelos_derivados"]["seguro_desastres_naturales"]
    base = cfg["marginal_objetivo"] * cfg.get("factor_calibracion", 1.0)
    mult = 1.0
    mult *= {"A": 4.0, "B": 2.5, "C": 1.0, "D": 0.4, "E": 0.2}[nse]
    mult *= {"alta": 1.4, "media": 1.0, "baja": 0.6}[exposicion_sismica]
    mult *= {"alta": 1.15, "media": 1.0, "baja": 0.85}[exposicion_nino]
    mult *= {"voluntario": 3.0, "solo_obligatorio": 0.8, "ninguno": 0.1}[tenencia]
    mult *= cfg.get("multiplicadores_vivienda", {}).get(vivienda, 1.0)
    p = min(0.95, base * mult)
    return rng.random() < p


def sample_disposicion_datos(rng: random.Random, schema: dict, apertura: str, confianza: str) -> str:
    tabla = schema["modelos_derivados"]["disposicion_compartir_datos_pricing"]["tabla"]
    return weighted_choice(rng, tabla[apertura][confianza])


def sample_wtp(rng: random.Random, schema: dict, tenencia: str,
               enfermedad_cronica: bool, composicion_hogar: str) -> float:
    cfg = schema["modelos_derivados"]["wtp_ratio"]
    dist = cfg["distribucion"]
    params = dist["asegurado"] if tenencia != "ninguno" else dist["no_asegurado"]
    tiene_dep = composicion_hogar in ("con_hijos", "con_adulto_mayor", "hijos_y_adulto_mayor")
    media = (params["media"]
             + (cfg.get("ajuste_enfermedad_cronica", 0.0) if enfermedad_cronica else 0.0)
             + (cfg.get("ajuste_dependientes", 0.0) if tiene_dep else 0.0))
    val = rng.gauss(media, params["sd"])
    return round(max(0.0, val), 3)


def sample_propension_microseguro(rng: random.Random, schema: dict, nse: str, situacion: str,
                                  acceso: str, trabajo_plataforma: bool, sesgo: str) -> str:
    s = schema["modelos_derivados"]["propension_microseguro"]["score"]
    score = (s["intercepto"] + s["nse"][nse] + s["situacion_laboral"][situacion]
             + s["acceso_digital"][acceso]
             + s["trabajo_plataforma_digital"]["true" if trabajo_plataforma else "false"]
             + s["sesgo_presente"][sesgo])
    return ordered_logit_choice(rng, score, s["umbral_alta"], s["umbral_media"],
                                s.get("escala", 0.6))


def generate_user(rng: random.Random, schema: dict, idx: int,
                  base_override: dict | None = None) -> dict:
    v = schema["variables"]
    ov = base_override or {}
    region = ov.get("region") or weighted_choice(rng, v["region"]["categorias"])
    generacion = ov.get("generacion") or sample_generacion(rng, schema, region)
    edad = sample_edad(rng, schema, generacion)
    genero = ov.get("genero") or weighted_choice(rng, v["genero"]["categorias"])
    nse = ov.get("nse") or sample_nse(rng, schema, region)
    composicion_hogar = sample_composicion_hogar(rng, schema, generacion)
    edu = ov.get("educacion_financiera") or sample_educacion(rng, schema, nse)
    sesgo = ov.get("sesgo_presente") or sample_sesgo(rng, schema, nse)
    canal = ov.get("canal_preferido") or sample_canal(rng, schema, generacion)
    experiencia_siniestro = sample_experiencia_siniestro(rng, schema, nse)

    exposicion_sismica = weighted_choice(rng, v["exposicion_riesgo_sismico"]["tabla"][region])
    exposicion_nino = weighted_choice(rng, v["exposicion_inundacion_nino"]["tabla"][region])
    apertura = weighted_choice(rng, v["apertura_datos_ia"]["tabla"][generacion])
    enfermedad_cronica = sample_enfermedad_cronica(rng, schema, generacion)
    vivienda = ov.get("tenencia_vivienda") or sample_tenencia_vivienda(rng, schema, nse)
    situacion = sample_situacion_laboral(rng, schema, nse, region)
    cobertura_prev = sample_cobertura_previsional(rng, schema, situacion)
    vehiculo = sample_tenencia_vehiculo(rng, schema, region, nse)
    acceso = sample_acceso_digital(rng, schema, region, nse, generacion, genero)
    bancarizado = sample_bancarizado(rng, schema, nse, region, acceso, genero)
    trabajo_plataforma_digital = sample_trabajo_plataforma_digital(rng, schema, situacion, generacion, acceso)

    confianza = sample_confianza(rng, schema, canal, experiencia_siniestro, edu, nse)
    disposicion_datos = sample_disposicion_datos(rng, schema, apertura, confianza)
    tenencia = sample_tenencia(rng, schema, nse, edu, sesgo, confianza, situacion, bancarizado, vehiculo, cobertura_prev)
    desastres = sample_desastres(rng, schema, nse, exposicion_sismica, exposicion_nino, tenencia, vivienda)
    wtp = sample_wtp(rng, schema, tenencia, enfermedad_cronica, composicion_hogar)
    propension_microseguro = sample_propension_microseguro(rng, schema, nse, situacion, acceso,
                                                            trabajo_plataforma_digital, sesgo)

    return {
        "id": f"user_{idx:06d}",
        "generacion": generacion,
        "edad": edad,
        "genero": genero,
        "nse": nse,
        "region": region,
        "composicion_hogar": composicion_hogar,
        "educacion_financiera": edu,
        "sesgo_presente": sesgo,
        "canal_preferido": canal,
        "experiencia_siniestro": experiencia_siniestro,
        "situacion_laboral": situacion,
        "cobertura_previsional": cobertura_prev,
        "tenencia_vehiculo": vehiculo,
        "tenencia_vivienda": vivienda,
        "acceso_digital": acceso,
        "bancarizado": bancarizado,
        "trabajo_plataforma_digital": trabajo_plataforma_digital,
        "enfermedad_cronica": enfermedad_cronica,
        "exposicion_riesgo_sismico": exposicion_sismica,
        "exposicion_inundacion_nino": exposicion_nino,
        "apertura_datos_ia": apertura,
        "confianza_aseguradora": confianza,
        "disposicion_compartir_datos_pricing": disposicion_datos,
        "tenencia_seguro": tenencia,
        "seguro_desastres_naturales": desastres,
        "wtp_ratio": wtp,
        "propension_microseguro": propension_microseguro,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Genera usuarios sinteticos de seguros (Peru).")
    parser.add_argument("--n", type=int, default=10, help="numero de usuarios a generar")
    parser.add_argument("--out", type=str, default=None, help="ruta de salida CSV (opcional)")
    parser.add_argument("--seed", type=int, default=None, help="semilla para reproducibilidad")
    parser.add_argument("--schema", type=str, default=SCHEMA_PATH, help="ruta del schema JSON")
    parser.add_argument("--joint", type=str, default=None,
                        help="tabla conjunta ajustada (ipf.py/enaho_loader.py): siembra las "
                             "variables base desde el dato real en vez de marginales independientes")
    parser.add_argument("--perturb-params", action="store_true",
                        help="sortea una perturbacion de los parametros inciertos del schema "
                             "antes de generar la muestra (incertidumbre epistemica)")
    args = parser.parse_args(argv)

    rng = random.Random(args.seed)
    schema = load_schema(args.schema)
    if args.perturb_params:
        schema = perturb_schema(schema, rng)
    joint_sampler = None
    if args.joint:
        cubiertos, joint_sampler = load_joint_sampler(args.joint)
        print(f"Sembrando variables base desde {args.joint}: {cubiertos}", file=sys.stderr)
    users = [generate_user(rng, schema, i,
                           base_override=joint_sampler(rng) if joint_sampler else None)
             for i in range(args.n)]
    fields = list(users[0].keys())

    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(users)
        print(f"Generados {len(users)} usuarios -> {args.out}")
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=fields)
        writer.writeheader()
        writer.writerows(users)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
