#!/usr/bin/env python3
"""Motor de respuestas POR REGLAS para usuarios sintéticos de seguros (Perú) — v1.5.

Hace preguntas predeterminadas a una población generada y devuelve la distribución
de respuestas (y, opcionalmente, el desglose por segmento).

Distingue explícitamente dos tipos de pregunta:
  - variable_calibrada: lee directamente una variable calibrada del esquema.
  - regla_heuristica:   calcula una postura por logit ordenado estocástico
                        (no determinista) a partir de los rasgos del perfil.

Solo usa la librería estándar + el generador del mismo skill.

Ejemplos:
  python scripts/simulate_rules.py --question confianza --n 1000 --seed 42
  python scripts/simulate_rules.py --question contratar --n 1000 --by nse
  python scripts/simulate_rules.py --question marca --brand "RIMAC" --filter nse=A --by generacion
  python scripts/simulate_rules.py --list
"""
from __future__ import annotations

import argparse
import collections
import importlib.util
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("synthgen", os.path.join(HERE, "generate_synthetic_users.py"))
synthgen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(synthgen)


# ---- Definición de preguntas (label, origen, categorías, función de respuesta, favorable) ----
def _q_confianza(u, brand=None, rng=None):
    return u["confianza_aseguradora"]


def _q_contratar(u, brand=None, rng=None):
    if u["tenencia_seguro"] == "voluntario":
        return "si"
    s = 0.0
    s += {"confia_plena": 2.0, "neutral": 0.0, "desconfia": -1.5}[u["confianza_aseguradora"]]
    s += {"A": 1.5, "B": 1.5, "C": 0.3, "D": -0.5, "E": -1.0}[u["nse"]]
    s += {"alto": -1.2, "medio": -0.3, "bajo": 0.5}[u["sesgo_presente"]]
    s += {"alta": 0.8, "media": 0.2, "baja": -0.4}[u["educacion_financiera"]]
    if u.get("composicion_hogar") in ("con_hijos", "con_adulto_mayor", "hijos_y_adulto_mayor"):
        s += 0.3
    r = rng if rng is not None else random.Random(0)
    return synthgen.ordered_logit_choice(r, s, 1.5, -0.6, escala=0.75,
                                         labels=("si", "condiciones", "no"))


def _q_tenencia(u, brand=None, rng=None):
    return u["tenencia_seguro"]


def _q_marca(u, brand=None, rng=None):
    s = 0.0
    s += {"confia_plena": 2.0, "neutral": 0.0, "desconfia": -2.0}[u["confianza_aseguradora"]]
    s += {"voluntario": 1.0, "solo_obligatorio": 0.0, "ninguno": -0.5}[u["tenencia_seguro"]]
    s += {"broker_corredor": 1.0, "bancaseguros": 0.7, "directo_digital": -0.3, "ninguno": -0.5}[u["canal_preferido"]]
    s += {"positiva": 0.8, "ninguna": 0.0, "negativa_propia_o_cercana": -1.0}[u.get("experiencia_siniestro", "ninguna")]
    r = rng if rng is not None else random.Random(0)
    return synthgen.ordered_logit_choice(r, s, 1.5, -0.6, escala=0.8,
                                         labels=("positiva", "neutral", "critica"))


def _q_datos_ia(u, brand=None, rng=None):
    return u["disposicion_compartir_datos_pricing"]


def _q_microseguro(u, brand=None, rng=None):
    return u["propension_microseguro"]


def _q_desastres(u, brand=None, rng=None):
    return "si" if u["seguro_desastres_naturales"] else "no"


QUESTIONS = {
    "confianza": {
        "label": "¿Confías en las aseguradoras?",
        "origen": "variable_calibrada",
        "cats": [("confia_plena", "Confío"), ("neutral", "Neutral"), ("desconfia", "Desconfío")],
        "answer": _q_confianza, "favorable": "confia_plena",
    },
    "contratar": {
        "label": "¿Contratarías un seguro hoy?",
        "origen": "regla_heuristica",
        "cats": [("si", "Sí"), ("condiciones", "Sí, con condiciones"), ("no", "No")],
        "answer": _q_contratar, "favorable": "si",
    },
    "tenencia": {
        "label": "¿Tienes algún seguro actualmente?",
        "origen": "variable_calibrada",
        "cats": [("voluntario", "Seguro voluntario"), ("solo_obligatorio", "Solo obligatorio"), ("ninguno", "Ninguno")],
        "answer": _q_tenencia, "favorable": "voluntario",
    },
    "marca": {
        "label": "¿Qué piensas de {brand}?", "needs_brand": True,
        "origen": "regla_heuristica",
        "cats": [("positiva", "Positiva"), ("neutral", "Neutral / evalúa"), ("critica", "Crítica")],
        "answer": _q_marca, "favorable": "positiva",
    },
    "datos_ia": {
        "label": "¿Compartirías tus datos de conducta con una aseguradora para pricing con IA?",
        "origen": "variable_calibrada",
        "cats": [("alta", "Sí, sin problema"), ("media", "Con reservas"), ("baja", "No")],
        "answer": _q_datos_ia, "favorable": "alta",
    },
    "microseguro": {
        "label": "¿Contratarías un microseguro de S/ 5–15 al mes?",
        "origen": "variable_calibrada",
        "cats": [("alta", "Alta propensión"), ("media", "Propensión media"), ("baja", "Baja propensión")],
        "answer": _q_microseguro, "favorable": "alta",
    },
    "desastres": {
        "label": "¿Cuentas con seguro contra desastres naturales?",
        "origen": "variable_calibrada",
        "cats": [("si", "Sí"), ("no", "No")],
        "answer": _q_desastres, "favorable": "si",
    },
}

DIM_FIELDS = [
    "nse", "generacion", "genero", "region", "composicion_hogar",
    "canal_preferido", "experiencia_siniestro", "educacion_financiera",
    "sesgo_presente", "situacion_laboral", "acceso_digital",
    "tenencia_vivienda", "enfermedad_cronica", "exposicion_inundacion_nino",
]


def sample(n, seed, filters):
    rng = random.Random(int(seed))
    schema = synthgen.load_schema()
    out, i, guard = [], 0, 0
    while len(out) < n and guard < 5_000_000:
        u = synthgen.generate_user(rng, schema, i)
        i += 1
        guard += 1
        if all(str(u.get(k)) == v for k, v in filters.items()):
            out.append(u)
    return out


def eval_answers(users, q, brand, seed=42):
    rng = random.Random(int(seed) + 9973)
    return [q["answer"](u, brand, rng) for u in users]


def tally_answers(answers, q):
    counts = collections.Counter(answers)
    n = len(answers) or 1
    return [(key, label, counts.get(key, 0), round(100 * counts.get(key, 0) / n, 1)) for key, label in q["cats"]]


def bootstrap_cis(answers, q, B=1000, seed=0, alpha=0.05):
    """IC percentil (95%) por categoría, re-muestreando las respuestas obtenidas."""
    n = len(answers)
    keys = [k for k, _ in q["cats"]]
    if n == 0:
        return {k: (0.0, 0.0) for k in keys}
    rng = random.Random(seed)
    dist = {k: [] for k in keys}
    for _ in range(B):
        c = collections.Counter(answers[rng.randrange(n)] for _ in range(n))
        for k in keys:
            dist[k].append(100 * c.get(k, 0) / n)
    out = {}
    for k in keys:
        s = sorted(dist[k])
        lo = s[int((alpha / 2) * B)]
        hi = s[min(B - 1, int((1 - alpha / 2) * B))]
        out[k] = (round(lo, 1), round(hi, 1))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description="Simula respuestas por reglas de usuarios sintéticos de seguros.")
    p.add_argument("--question", help="id de la pregunta (ver --list)")
    p.add_argument("--brand", default="la marca", help="marca para la pregunta 'marca'")
    p.add_argument("--n", type=int, default=1000)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--by", choices=DIM_FIELDS, help="desglosar por esta dimensión")
    p.add_argument("--filter", action="append", default=[], metavar="campo=valor",
                   help="filtrar segmento (repetible), p. ej. --filter nse=A")
    p.add_argument("--bootstrap", type=int, default=0, metavar="B",
                   help="añade IC 95%% por categoría con B réplicas bootstrap (p. ej. 1000)")
    p.add_argument("--list", action="store_true", help="listar preguntas")
    args = p.parse_args(argv)

    if args.list or not args.question:
        print("Preguntas disponibles:")
        for k, q in QUESTIONS.items():
            print(f"  {k:12} [{q['origen']:18}] → {q['label']}")
        return 0

    q = QUESTIONS[args.question]
    filters = dict(f.split("=", 1) for f in args.filter)
    users = sample(args.n, args.seed, filters)
    label = q["label"].replace("{brand}", args.brand)
    fdesc = (" · " + ", ".join(f"{k}={v}" for k, v in filters.items())) if filters else ""
    orig_txt = ("variable calibrada del esquema"
                if q["origen"] == "variable_calibrada"
                else "regla heurística probabilística (exploratoria, no calibrada contra encuesta)")
    print(f"Pregunta: {label}")
    print(f"Origen:   {orig_txt}")
    print(f"Muestra:  {len(users)} usuarios (semilla {args.seed}){fdesc}\n")
    if not users:
        print("Ningún usuario cumple esos filtros.")
        return 0

    answers = eval_answers(users, q, args.brand, seed=args.seed)
    cis = bootstrap_cis(answers, q, B=args.bootstrap, seed=args.seed) if args.bootstrap else None
    print("Distribución:" + (f" (IC 95%, bootstrap B={args.bootstrap})" if cis else ""))
    for key, lbl, cnt, pct in tally_answers(answers, q):
        bar = "█" * int(pct / 2)
        ci = f"  [{cis[key][0]:.1f}–{cis[key][1]:.1f}]" if cis else ""
        print(f"  {lbl:22} {pct:5.1f}%{ci}  {bar}")

    if args.by:
        print(f"\nDesglose por {args.by} (% '{dict(q['cats'])[q['favorable']]}'):")
        groups = collections.defaultdict(list)
        for u, a in zip(users, answers):
            groups[u[args.by]].append(a)
        for lvl in sorted(groups, key=str):
            sub = groups[lvl]
            fav = sum(1 for a in sub if a == q["favorable"])
            print(f"  {str(lvl):26} {round(100*fav/len(sub),1):5.1f}%  (n={len(sub)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
