#!/usr/bin/env python3
"""¿Debe Mu llamar a Trinidad? Regla fija sobre el resultado del Criterio (criterio.py).

Mu responde primero con lo que tiene guardado. Si el respaldo no alcanza, Trinidad investiga el tema en tres pistas
(académica, social y de negocio) y lo que encuentre entra al cerebro: las fuentes académicas y de negocio al registro
de fuentes (research/fuentes/codice.md) si son rigurosas (A, B o C), y la prensa y las señales sociales al archivo social
(research/fuentes/archivo_social.md).

Regla (la misma que usa la página "Pregúntale a Mu"):
  Obligatoria (Mu no tiene con qué responder):
  - sin base, solo heurística, o parcial sin ninguna fuente citada
  Sugerida (Mu responde, pero el respaldo es flojo):
  - parcial con relevancia baja (las fuentes estudian otra cosa u otro contexto)
  - parcial sin ninguna fuente de relevancia directa
  - parcial con menos de 2 fuentes directas y más de la mitad débiles (C, D o E)
  No escalar: firme, o parcial con base suficiente.

Uso:
  python research/grafo/escalar.py --criterio <criterio.json>
  python research/grafo/escalar.py --pregunta "…" --respuesta <archivo|->
Salida: JSON con escalar (true/false), motivo, pistas y foco (qué buscar primero). Solo stdlib; solo lee.
"""
import argparse, json, sys
from pathlib import Path

H = Path(__file__).resolve().parent

INSUFICIENTE = ("sin_base", "heuristica")


def decidir(B):
    """Devuelve escalar, tipo (obligatoria o sugerida), motivo, pistas y foco."""
    nivel = B["nivel"]
    rel = B.get("relevancia", {})
    cit = B.get("citadas", {})
    directas = rel.get("directas", [])
    validas, debiles = cit.get("validas", []), cit.get("debiles", [])
    tipo = None
    if nivel == "sin_base":
        tipo, motivo = "obligatoria", "Mu no tiene evidencia propia sobre esto"
    elif nivel == "heuristica":
        tipo, motivo = "obligatoria", "Mu solo tiene lecciones del equipo, no evidencia"
    elif nivel == "parcial" and not validas:
        tipo, motivo = "obligatoria", "la respuesta no pudo citar ninguna fuente del cerebro"
    elif nivel == "parcial" and rel.get("global") == "baja":
        tipo, motivo = "sugerida", "las fuentes que Mu tiene estudian otro tema u otro contexto"
    elif nivel == "parcial" and not directas:
        tipo, motivo = "sugerida", "ninguna fuente citada estudia directamente lo que se pregunta"
    elif nivel == "parcial" and len(directas) < 2 and len(debiles) > len(validas) / 2:
        tipo, motivo = "sugerida", "el respaldo es parcial y descansa sobre todo en fuentes débiles"
    if not tipo:
        return {"escalar": False, "tipo": None, "nivel": nivel, "motivo": "el respaldo alcanza", "pistas": [], "foco": []}
    # Foco: lo que el propio Criterio dice que falta, sin el paso que remite a Trinidad.
    foco = [c for c in B.get("camino", []) if "/trinidad" not in c and "protocolo" not in c][:3]
    return {"escalar": True, "tipo": tipo, "nivel": nivel, "motivo": motivo,
            "pistas": ["empirica", "social", "negocio"], "foco": foco}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--criterio", help="JSON que produjo criterio.py --json")
    ap.add_argument("--pregunta")
    ap.add_argument("--respuesta", help="archivo con la respuesta, o - para stdin")
    a = ap.parse_args()
    if a.criterio:
        B = json.loads(Path(a.criterio).read_text(encoding="utf-8"))
    elif a.pregunta and a.respuesta:
        sys.path.insert(0, str(H))
        from criterio import balanza
        txt = sys.stdin.read() if a.respuesta == "-" else Path(a.respuesta).read_text(encoding="utf-8")
        B = balanza(a.pregunta, txt)
    else:
        ap.error("usa --criterio, o --pregunta con --respuesta")
    print(json.dumps(decidir(B), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
