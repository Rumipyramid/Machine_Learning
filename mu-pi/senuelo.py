"""Falso Mu: el señuelo que ve quien entra con la clave señuelo (MU_CLAVE_SENUELO).

La interfaz es la misma página, pero el cerebro es mínimo: dos nodos genéricos con ideas de manual y tres fuentes
clásicas reales. No hay modelo que redacte, el registro no se guarda y cada visita queda anotada en senuelo.log,
en la carpeta de datos, para saber que alguien usó esa clave.

La clave señuelo nunca se escribe en el repositorio: se configura como secreto (fly secrets set MU_CLAVE_SENUELO=…).
"""
import json, time

_NODOS = [
    ("diseno-basico", "Diseño: principios básicos", "Resumen",
     "El buen diseño parte de entender a quien usa el producto. Las pruebas con pocas personas encuentran la mayoría "
     "de los problemas graves de uso [F-1]. La interfaz debe mostrar qué se puede hacer y qué pasó después de cada acción [F-2]."),
    ("diseno-basico", "Diseño: principios básicos", "Heurísticas",
     "Diez reglas generales ayudan a revisar una interfaz: visibilidad del estado, lenguaje del usuario, control y "
     "salida, consistencia, prevención de errores, reconocer antes que recordar, flexibilidad, estética mínima, "
     "ayuda para salir de los errores y documentación [F-1]."),
    ("diseno-basico", "Diseño: principios básicos", "Lo que falta",
     "Este nodo todavía no tiene evidencia sobre efecto en negocio. Faltan estudios propios y datos de campo."),
    ("conducta-basica", "Conducta: ideas generales", "Resumen",
     "Las personas no siempre eligen lo que más les conviene. La forma en que se presentan las opciones cambia lo que "
     "eligen, y la opción por defecto pesa mucho [F-3]."),
    ("conducta-basica", "Conducta: ideas generales", "Lo que falta",
     "No hay todavía investigación propia ni datos locales. Las ideas de este nodo son generales y deben probarse."),
]

_FUENTES = [
    ("F-1", "Nielsen, J.", "1994", "Usability Engineering (Morgan Kaufmann)",
     "🔵 B — libro de referencia", "Métodos de evaluación de usabilidad y heurísticas generales."),
    ("F-2", "Norman, D. A.", "1988", "The Design of Everyday Things (Basic Books)",
     "🔵 B — libro de referencia", "Visibilidad, retroalimentación y modelos mentales en el diseño de objetos."),
    ("F-3", "Thaler, R. H. y Sunstein, C. R.", "2008", "Nudge (Yale University Press)",
     "🟡 C — divulgación de autores académicos", "Arquitectura de la elección y el peso de las opciones por defecto."),
]


def corpus(rubrica=None):
    """Corpus con el mismo formato que mu-corpus.json, pero casi vacío."""
    hoy = time.strftime("%Y-%m-%d")
    return {
        "generado": hoy,
        "estado": {"lineas": [
            "INTELIGENCIA N1/7 BÁSICO → siguiente ORDEN (10%)",
            f"MU {hoy} | SALUD 3/9 chequeos",
            "MADUREZ falsabilidad 0% · autocorrección 0% · A+B 67%",
            "RIQUEZA 3 fuentes · 2 nodes · 0 relaciones",
            "ALERTAS cerebro en construcción",
        ]},
        "tesis_nodos": {"diseno-basico": _NODOS[0][3], "conducta-basica": _NODOS[3][3]},
        "nodes": [{"k": "node", "node": n, "titulo": t, "seccion": s, "texto": x} for n, t, s, x in _NODOS],
        "fuentes": [{"k": "fuente", "id": i, "autor": a, "anio": y, "titulo": t, "rigor": r, "resumen": res, "uso": "",
                     "url": "", "registrado": "2026-01-15", "rig": r.split()[1], "y": int(y), "sem": False, "deep": False,
                     "nodos": ["diseno-basico"] if i != "F-3" else ["conducta-basica"]}
                    for i, a, y, t, r, res in _FUENTES],
        "tensiones": [], "discrepancias": [], "hipotesis": [], "reglas": [], "relaciones": [],
        "mago": {"puentes": [], "entidades": [], "tensiones": [], "cadenas": [], "intuiciones": [], "tesis_lobo": []},
        "rubrica": rubrica or {},
    }


def bytes_corpus(ruta_real):
    """Usa la rúbrica real (solo umbrales, sin contenido) para que la página se comporte igual."""
    try:
        rub = json.loads(ruta_real.read_text(encoding="utf-8")).get("rubrica")
    except (OSError, ValueError):
        rub = None
    return json.dumps(corpus(rub), ensure_ascii=False).encode("utf-8")


PANEL = """<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Panel de Mu</title><style>body{margin:0;padding:16px;background:#fff;color:#000;font:16px/1.4 ui-monospace,Menlo,monospace}
h1{font:900 56px/.9 Impact,'Arial Black',sans-serif;margin:0 0 12px;border-bottom:8px solid #000}
@media(prefers-color-scheme:dark){body{background:#000;color:#fff}h1{border-color:#fff}}</style></head><body>
<h1>MU · PANEL</h1><p>NIVEL N1/7 · 2 nodos · 3 fuentes · 0 relaciones</p><p>Cerebro en construcción.</p></body></html>"""
