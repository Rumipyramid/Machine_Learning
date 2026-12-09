#!/usr/bin/env python3
"""Motor de respuestas POR REGLAS para usuarios sintéticos de seguros (Perú) — v1.6.

Carga dinámicamente el catálogo declarativo `preguntas_lapuerta.json` (26 preguntas
en 6 temas: mercado, salud, vida, desastres, canales_ia, microseguros). Cualquier
persona puede agregar nuevas preguntas editando el JSON sin tocar código.

Distingue explícitamente dos tipos de pregunta:
  - variable_calibrada: lee directamente una variable calibrada del esquema.
  - regla_heuristica:   calcula una postura por logit ordenado estocástico
                        (no determinista) a partir de los rasgos del perfil.

Solo usa la librería estándar + el generador del mismo skill.

Ejemplos:
  python scripts/simulate_rules.py --list
  python scripts/simulate_rules.py --list --tema salud
  python scripts/simulate_rules.py --question triaje_ia_farmacia --n 1000 --by nse
  python scripts/simulate_rules.py --question seguro_parametrico_nino --by region
"""
from __future__ import annotations

import argparse
import collections
import importlib.util
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG_PATH = os.path.join(HERE, "preguntas_lapuerta.json")
_spec = importlib.util.spec_from_file_location("synthgen", os.path.join(HERE, "generate_synthetic_users.py"))
synthgen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(synthgen)

DIM_FIELDS = [
    "nse", "generacion", "genero", "region", "composicion_hogar",
    "canal_preferido", "experiencia_siniestro", "educacion_financiera",
    "sesgo_presente", "situacion_laboral", "acceso_digital",
    "tenencia_vivienda", "enfermedad_cronica", "exposicion_inundacion_nino",
]


def load_catalog(path: str = CATALOG_PATH) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _norm_val(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)


def eval_question_for_user(u: dict, q: dict, rng: random.Random) -> str:
    if q["tipo"] == "campo":
        return _norm_val(u.get(q["campo"]))

    cond = q.get("si_campo_igual")
    if cond and _norm_val(u.get(cond["campo"])) == str(cond["valor"]):
        return cond["retorna"]

    s = float(q.get("intercepto", 0.0))
    for field, weights in q.get("pesos", {}).items():
        val = _norm_val(u.get(field))
        s += float(weights.get(val, 0.0))

    keys = tuple(c["key"] for c in q["cats"])
    return synthgen.ordered_logit_choice(
        rng, s,
        float(q.get("umbral_hi", 1.2)),
        float(q.get("umbral_mid", -0.4)),
        escala=float(q.get("escala", 0.75)),
        labels=keys,
    )


def sample(n, seed, filters):
    rng = random.Random(int(seed))
    schema = synthgen.load_schema()
    out, i, guard = [], 0, 0
    while len(out) < n and guard < 5_000_000:
        u = synthgen.generate_user(rng, schema, i)
        i += 1
        guard += 1
        if all(_norm_val(u.get(k)) == v for k, v in filters.items()):
            out.append(u)
    return out


def eval_answers(users, q, seed=42):
    rng = random.Random(int(seed) + 9973)
    return [eval_question_for_user(u, q, rng) for u in users]


def tally_answers(answers, q):
    counts = collections.Counter(answers)
    n = len(answers) or 1
    return [(c["key"], c["label"], counts.get(c["key"], 0), round(100 * counts.get(c["key"], 0) / n, 1))
            for c in q["cats"]]


def bootstrap_cis(answers, q, B=1000, seed=0, alpha=0.05):
    n = len(answers)
    keys = [c["key"] for c in q["cats"]]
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
    p.add_argument("--tema", help="filtrar --list por tema (mercado, salud, vida, desastres, canales_ia, microseguros)")
    p.add_argument("--catalog", default=CATALOG_PATH, help="ruta a un catálogo JSON de preguntas")
    p.add_argument("--brand", default="la marca", help="marca para la pregunta 'marca'")
    p.add_argument("--n", type=int, default=1000)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--by", choices=DIM_FIELDS, help="desglosar por esta dimensión")
    p.add_argument("--filter", action="append", default=[], metavar="campo=valor",
                   help="filtrar segmento (repetible), p. ej. --filter nse=A")
    p.add_argument("--bootstrap", type=int, default=0, metavar="B",
                   help="añade IC 95%% por categoría con B réplicas bootstrap (p. ej. 1000)")
    p.add_argument("--list", action="store_true", help="listar preguntas disponibles")
    args = p.parse_args(argv)

    cat = load_catalog(args.catalog)
    preguntas = cat["preguntas"]
    by_id = {q["id"]: q for q in preguntas}

    if args.list or not args.question:
        temas_lbl = {t["id"]: t["label"] for t in cat["temas"]}
        print(f"Catálogo lapuerta ({len(preguntas)} preguntas):\n")
        for t in cat["temas"]:
            if args.tema and t["id"] != args.tema:
                continue
            qs = [q for q in preguntas if q["tema"] == t["id"]]
            print(f"[{t['id']}] {temas_lbl[t['id']]} ({len(qs)})")
            for q in qs:
                tag = "CAL" if q["origen"] == "variable_calibrada" else "HEU"
                print(f"  {q['id']:26} [{tag}] {q['label']}")
            print()
        return 0

    if args.question not in by_id:
        raise SystemExit(f"[!] Pregunta '{args.question}' no existe. Usa --list para ver las {len(preguntas)} disponibles.")

    q = by_id[args.question]
    filters = dict(f.split("=", 1) for f in args.filter)
    users = sample(args.n, args.seed, filters)
    label = q["label"].replace("{brand}", args.brand)
    fdesc = (" · " + ", ".join(f"{k}={v}" for k, v in filters.items())) if filters else ""
    orig_txt = ("variable calibrada del esquema"
                if q["origen"] == "variable_calibrada"
                else "regla heurística probabilística (exploratoria, no calibrada contra encuesta)")
    print(f"Pregunta: {label}")
    print(f"Tema:     {q['tema']} · Origen: {orig_txt}")
    print(f"Muestra:  {len(users)} usuarios (semilla {args.seed}){fdesc}\n")
    if not users:
        print("Ningún usuario cumple esos filtros.")
        return 0

    answers = eval_answers(users, q, seed=args.seed)
    cis = bootstrap_cis(answers, q, B=args.bootstrap, seed=args.seed) if args.bootstrap else None
    print("Distribución:" + (f" (IC 95%, bootstrap B={args.bootstrap})" if cis else ""))
    for key, lbl, cnt, pct in tally_answers(answers, q):
        bar = "█" * int(pct / 2)
        ci = f"  [{cis[key][0]:.1f}–{cis[key][1]:.1f}]" if cis else ""
        print(f"  {lbl:24} {pct:5.1f}%{ci}  {bar}")

    if args.by:
        fav_lbl = next((c["label"] for c in q["cats"] if c["key"] == q["favorable"]), q["favorable"])
        print(f"\nDesglose por {args.by} (% '{fav_lbl}'):")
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
