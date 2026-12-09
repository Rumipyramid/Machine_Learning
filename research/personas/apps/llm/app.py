#!/usr/bin/env python3
"""
Backend de preguntas libres a usuarios sintéticos, respondidas por Claude (v1.5).

Flujo (entrevistas independientes en paralelo para evitar contaminación de contexto):
  1. Muestrea N perfiles con el generador calibrado v1.5 (27 variables).
  2. Construye un ancla situacional breve por persona (hogar, experiencia previa con
     siniestros, vivienda, salud crónica, trabajo en plataforma) y entrevista a CADA
     persona en una llamada independiente en paralelo (ThreadPoolExecutor), con orden
     aleatorizado de etiquetas de sentimiento para mitigar sesgo de posición (F-560).
  3. Una llamada final de síntesis agrega las respuestas independientes y reporta
     tanto la tendencia como la dispersión y las contradicciones del grupo.
  4. Sirve la interfaz (index.html) y expone POST /api/ask.

Requisitos: pip install -r requirements.txt   y   export ANTHROPIC_API_KEY=...
Ejecutar:   python app.py   →   http://localhost:5000/
Dry-run:    python app.py --dry-run --n 3
"""
from __future__ import annotations

import concurrent.futures
import importlib.util
import json
import os
import random

APP_DIR = os.path.dirname(os.path.abspath(__file__))
GEN_PATH = os.path.normpath(os.path.join(APP_DIR, "..", "..", "generador", "generate_synthetic_users.py"))

# --- Cargar el generador calibrado como módulo ---
_spec = importlib.util.spec_from_file_location("synthgen", GEN_PATH)
synthgen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(synthgen)
_SCHEMA = synthgen.load_schema()

INTERVIEW_MODEL = os.environ.get("LAPUERTA_INTERVIEW_MODEL", "claude-sonnet-4-5")
SYNTHESIS_MODEL = os.environ.get("LAPUERTA_SYNTHESIS_MODEL", "claude-opus-4-8")
MAX_N = 25
MAX_WORKERS = 6

FIELD_MAP = {
    "nse": "nse",
    "generacion": "generacion",
    "region": "region",
    "canal": "canal_preferido",
}

PERSONA_FIELDS = [
    "id", "generacion", "edad", "genero", "nse", "region", "composicion_hogar",
    "educacion_financiera", "sesgo_presente", "canal_preferido",
    "experiencia_siniestro", "situacion_laboral", "cobertura_previsional",
    "tenencia_vehiculo", "tenencia_vivienda", "acceso_digital", "bancarizado",
    "trabajo_plataforma_digital", "enfermedad_cronica", "exposicion_riesgo_sismico",
    "exposicion_inundacion_nino", "apertura_datos_ia", "confianza_aseguradora",
    "disposicion_compartir_datos_pricing", "tenencia_seguro",
    "seguro_desastres_naturales", "wtp_ratio", "propension_microseguro",
]

INTERVIEW_SYSTEM = """\
Eres un simulador de entrevistas individuales de consumidores peruanos de seguros (lapuerta v1.5).
Recibes UNA SOLA PERSONA SINTÉTICA con sus 27 atributos calibrados y un ancla situacional breve,
y una PREGUNTA. Responde EN PRIMERA PERSONA como esa persona concreta, en español peruano natural.

Reglas:
1. Coherencia estricta con los atributos: experiencia previa con siniestros, composición del hogar,
   confianza en aseguradoras, nivel socioeconómico, sesgo del presente y tenencia actual.
2. Evita el tono adulador o genérico: refleja dudas, contradicciones humanas reales y fricción.
3. Devuelve 1 a 3 oraciones en "quote" y clasifica "sentiment" frente a la pregunta.
4. No sabes qué respondieron otras personas: responde de forma completamente independiente.
"""

SYNTHESIS_SYSTEM = """\
Eres un investigador de mercado senior que analiza un conjunto de entrevistas independientes a
personas sintéticas (consumidores peruanos de seguros, lapuerta v1.5).
Redacta "insights" en español claro y directo:
- "headline": 1 frase con la conclusión principal y el dato clave.
- "findings": 3 a 5 hallazgos que reporten TANTO el patrón dominante COMO la dispersión,
  los subgrupos que discrepan y las contradicciones (evita promedios planos).
- "recommendation": 1 acción concreta y accionable para diseño de producto o mensaje.
Recuerda: estas respuestas sirven para ordenar hipótesis, no para estimar magnitudes ni sustituir campo real.
"""

SINGLE_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "sentiment": {"type": "string", "enum": ["favorable", "neutral", "desfavorable"]},
        "quote": {"type": "string"},
    },
    "required": ["sentiment", "quote"],
    "additionalProperties": False,
}

INSIGHTS_SCHEMA = {
    "type": "object",
    "properties": {
        "headline": {"type": "string"},
        "findings": {"type": "array", "items": {"type": "string"}},
        "recommendation": {"type": "string"},
    },
    "required": ["headline", "findings", "recommendation"],
    "additionalProperties": False,
}


def build_situational_anchor(u: dict) -> str:
    """Construye una viñeta situacional concreta para evitar respuestas estereotipadas."""
    hogar_txt = {
        "solo": "vive solo/a",
        "pareja_sin_hijos": "vive en pareja sin hijos",
        "con_hijos": "tiene hijos a cargo",
        "con_adulto_mayor": "cuida o convive con un adulto mayor",
        "hijos_y_adulto_mayor": "tiene hijos y un adulto mayor en casa",
    }.get(u.get("composicion_hogar", ""), "")
    exp_txt = {
        "positiva": "tuvo una experiencia positiva con un reclamo o cobertura previa",
        "negativa_propia_o_cercana": "recuerda una mala experiencia (propia o de un familiar) en la que una aseguradora demoró o no cubrió un siniestro",
        "ninguna": "nunca ha pasado por un siniestro con una aseguradora",
    }.get(u.get("experiencia_siniestro", ""), "")
    extras = []
    if u.get("enfermedad_cronica"):
        extras.append("maneja una condición de salud crónica")
    if u.get("trabajo_plataforma_digital"):
        extras.append("trabaja en apps de reparto o movilidad sin cobertura laboral propia")
    if u.get("tenencia_vehiculo") == "moto_mototaxi":
        extras.append("se mueve en moto/mototaxi")
    elif u.get("tenencia_vehiculo") == "auto":
        extras.append("tiene auto en el hogar")
    partes = [p for p in (hogar_txt, exp_txt, ", ".join(extras)) if p]
    return f"Persona de {u.get('edad')} años ({u.get('genero')}, NSE {u.get('nse')}, {u.get('region')}): " + "; ".join(partes) + "."


def sample_users(n: int, seed: int, filters: dict) -> list[dict]:
    """Muestrea n usuarios que cumplan los filtros (oversampling si hace falta)."""
    n = max(1, min(int(n), MAX_N))
    rng = random.Random(int(seed))
    out, i, guard = [], 0, 0
    active = {FIELD_MAP[k]: set(v) for k, v in (filters or {}).items() if v}
    while len(out) < n and guard < 200_000:
        u = synthgen.generate_user(rng, _SCHEMA, i)
        i += 1
        guard += 1
        if all(u[field] in vals for field, vals in active.items()):
            u["id"] = f"p{len(out):02d}"
            out.append({k: u[k] for k in PERSONA_FIELDS})
    return out


def build_persona_message(question: str, user: dict, rng: random.Random):
    """Arma el prompt individual con orden aleatorizado de etiquetas (mitiga sesgo de orden F-560)."""
    labels = ["favorable", "neutral", "desfavorable"]
    rng.shuffle(labels)
    anchor = build_situational_anchor(user)
    user_msg = (
        f"PREGUNTA:\n{question.strip()}\n\n"
        f"CONTEXTO SITUACIONAL:\n{anchor}\n\n"
        f"ATRIBUTOS COMPLETOS:\n{json.dumps(user, ensure_ascii=False)}\n\n"
        f"Clasifica 'sentiment' eligiendo una de estas opciones (orden aleatorio): {', '.join(labels)}."
    )
    system = [{"type": "text", "text": INTERVIEW_SYSTEM, "cache_control": {"type": "ephemeral"}}]
    return system, [{"role": "user", "content": user_msg}]


def _interview_one(client, question: str, user: dict, seed: int) -> dict:
    rng = random.Random(seed)
    system, messages = build_persona_message(question, user, rng)
    resp = client.messages.create(
        model=INTERVIEW_MODEL,
        max_tokens=450,
        output_config={"format": {"type": "json_schema", "schema": SINGLE_RESPONSE_SCHEMA}},
        system=system,
        messages=messages,
    )
    text = next((b.text for b in resp.content if b.type == "text"), None)
    if not text:
        raise RuntimeError(f"Respuesta vacía para {user['id']}.")
    parsed = json.loads(text)
    return {"id": user["id"], "sentiment": parsed["sentiment"], "quote": parsed["quote"]}


def _synthesize(client, question: str, users: list[dict], responses: list[dict]) -> dict:
    by_id = {u["id"]: u for u in users}
    bundle = [
        {"id": r["id"], "sentiment": r["sentiment"], "quote": r["quote"],
         "nse": by_id[r["id"]]["nse"], "region": by_id[r["id"]]["region"],
         "edad": by_id[r["id"]]["edad"], "confianza": by_id[r["id"]]["confianza_aseguradora"],
         "experiencia_siniestro": by_id[r["id"]]["experiencia_siniestro"]}
        for r in responses
    ]
    user_msg = (
        f"PREGUNTA:\n{question.strip()}\n\n"
        f"RESPUESTAS INDEPENDIENTES ({len(bundle)}):\n{json.dumps(bundle, ensure_ascii=False)}"
    )
    resp = client.messages.create(
        model=SYNTHESIS_MODEL,
        max_tokens=2000,
        output_config={"format": {"type": "json_schema", "schema": INSIGHTS_SCHEMA}},
        system=[{"type": "text", "text": SYNTHESIS_SYSTEM}],
        messages=[{"role": "user", "content": user_msg}],
    )
    text = next((b.text for b in resp.content if b.type == "text"), None)
    if not text:
        raise RuntimeError("Respuesta vacía en síntesis.")
    return json.loads(text)


def ask_claude(question: str, users: list[dict], seed: int = 42) -> dict:
    import anthropic

    client = anthropic.Anthropic()
    ordered = [None] * len(users)
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(MAX_WORKERS, len(users))) as ex:
        futs = {
            ex.submit(_interview_one, client, question, u, seed * 100 + idx): idx
            for idx, u in enumerate(users)
        }
        for fut in concurrent.futures.as_completed(futs):
            ordered[futs[fut]] = fut.result()
    insights = _synthesize(client, question, users, ordered)
    return {"responses": ordered, "insights": insights}


def create_app():
    from flask import Flask, jsonify, request, send_from_directory

    app = Flask(__name__, static_folder=None)

    @app.route("/")
    def index():
        return send_from_directory(APP_DIR, "index.html")

    @app.route("/api/ask", methods=["POST"])
    def api_ask():
        body = request.get_json(force=True) or {}
        question = (body.get("question") or "").strip()
        if not question:
            return jsonify({"error": "Falta la pregunta."}), 400
        if not os.environ.get("ANTHROPIC_API_KEY"):
            return jsonify({"error": "Configura ANTHROPIC_API_KEY en el entorno para usar el cerebro de Claude."}), 503

        seed = int(body.get("seed", 42))
        users = sample_users(body.get("n", 12), seed, body.get("filters", {}))
        if not users:
            return jsonify({"error": "Ningún usuario cumple esos filtros. Amplía la muestra o relaja los segmentos."}), 200
        try:
            result = ask_claude(question, users, seed=seed)
        except Exception as e:  # noqa: BLE001
            return jsonify({"error": f"{type(e).__name__}: {e}"}), 502
        return jsonify({
            "question": question,
            "interview_model": INTERVIEW_MODEL,
            "synthesis_model": SYNTHESIS_MODEL,
            "mode": "independent_parallel",
            "users": users,
            "result": result,
        })

    return app


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Construye los prompts individuales sin llamar a la API")
    parser.add_argument("--question", default="¿Por qué contratarías o no un seguro hoy?")
    parser.add_argument("--n", type=int, default=3)
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()

    if args.dry_run:
        users = sample_users(args.n, 42, {})
        print(f"Modo: entrevistas independientes en paralelo ({len(users)} llamadas + 1 síntesis)")
        print(f"Modelos: entrevista={INTERVIEW_MODEL} · síntesis={SYNTHESIS_MODEL}")
        sys0, msg0 = build_persona_message(args.question, users[0], random.Random(42))
        print(f"System chars: {len(sys0[0]['text'])} · Persona 0 chars: {len(msg0[0]['content'])}")
        print("--- ancla persona 0 ---")
        print(build_situational_anchor(users[0]))
    else:
        create_app().run(host="0.0.0.0", port=args.port, debug=False)
