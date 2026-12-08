# research/ — Investigación y modelo de personas sintéticas

Índice de la carpeta de investigación de seguros (Perú) y del modelo de usuarios sintéticos.

## Conocimiento de investigación → ver [`alma.md`](alma.md)

Las investigaciones de `/seeker` y `/trinidad` (seguros, salud, Perú) se organizan con el método
**Many Brains**: cada tema vive en un solo `.md` ("node") dentro de [`_nodes/`](_nodes/), y
[`alma.md`](alma.md) es el mapa que conecta todo — qué node existe, cuándo se actualizó y qué se
relaciona con qué. Empieza por ahí, no por esta tabla.

| Ruta | Qué es |
|---|---|
| [`personas/generador/`](personas/generador/) | **Fuente de verdad del modelo**: generador, esquema, matriz y dataset de ejemplo. |
| [`personas/laminas/`](personas/laminas/) | Lámina explicativa del sistema (script `build_lamina_detalle.py` + PNG). |
| [`personas/apps/reglas/`](personas/apps/reglas/) | App web autocontenida: preguntas por reglas (gráficos + insights), sin servidor. |
| [`personas/apps/llm/`](personas/apps/llm/) | App de preguntas libres respondidas por Claude (backend Flask + API). |
| [`updates/`](updates/) | Reportes quincenales de fortalecimiento + `generate_report.py` (usado por el Action). |
| [`yopersona/perfil.md`](yopersona/perfil.md) | Perfil profesional del usuario (CV): fuente de verdad para cartas de presentación y asesoría de carrera. |
| [`lobo/opinion_experto.md`](lobo/opinion_experto.md) | Opinión de negocio acumulada de "El Lobo", refinada contra el ledger de `cronista`. |
| [`lobo/retos.md`](lobo/retos.md) · [`lobo/predicciones.md`](lobo/predicciones.md) · [`lobo/intuiciones_casos.md`](lobo/intuiciones_casos.md) | Cómo se corrige El Lobo (2026-12-05): retos diarios a sus tesis, predicciones con vencimiento y los casos de lectura detrás de sus 24 heurísticas madre (`lobo/lobo.py`). |

## Modelo de personas sintéticas — `personas/generador/`

- `generate_synthetic_users.py` — generador (solo stdlib).
  - `python research/personas/generador/generate_synthetic_users.py --n 1000 --out usuarios.csv --seed 42`
- `synthetic_user_schema.json` — distribuciones calibradas (editable; cada variable marca `dato`/`supuesto`).
- `matriz_usuarios_sinteticos.md` — matriz completa, grafo de dependencias y arquetipos.
- `usuarios_sinteticos_ejemplo.csv` — muestra de 200 perfiles.

> El skill **`/lapuerta`** (`.claude/skills/lapuerta/`) lleva una copia autocontenida de estos
> activos + el motor de simulación por reglas, para compartir sin depender del repo.

## Reportes quincenales — `updates/`

Generados a demanda con el skill **`/cerrajero`** o de forma desatendida por el GitHub Action
(`.github/workflows/fortalecimiento-modelo.yml`). El índice de reportes se mantiene en
[`CLAUDE.md`](../CLAUDE.md).

## Nota
Datos sintéticos: no representan personas reales. Para prototipado, exploración de hipótesis y
diseño de mensajes; no sustituyen una encuesta de mercado.
