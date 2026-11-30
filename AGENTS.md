# Guía para agentes de código e investigación (`AGENTS.md`)

Este archivo orienta a cualquier agente autónomo (Claude Code, Antigravity, Codex, Cursor, GitHub Copilot) que trabaje en este repositorio. No duplica reglas: apunta a las fuentes únicas de verdad.

## 1. Lectura obligatoria al iniciar
1. **[`CLAUDE.md`](CLAUDE.md)** — Memoria operativa del proyecto, arquitectura de carpetas, convenciones del Códice y reglas de integridad.
2. **[`research/alma.md`](research/alma.md)** — Mapa maestro de los nodos de conocimiento vigentes (`research/_nodes/`) y entregables (`research/_outputs/`).
3. **[`.claude/skills/mentes/REDACCION.md`](.claude/skills/mentes/REDACCION.md)** — Estándar obligatorio de comunicación: español claro y directo, conclusión en la primera frase, oraciones cortas y cero códigos internos sin explicar.

## 2. Reglas innegociables de integridad
- **No inventar fuentes ni niveles de lectura**: toda cifra o hallazgo nuevo se registra primero en `research/fuentes/codice.md` con su URL real y nivel de rigor (`A` a `E`). En el grafo semántico (`research/grafo/relaciones/`), usa `lectura: "abstract"` solo cuando hayas leído el resumen oficial real de la fuente.
- **No alterar hallazgos sin permiso**: los datos bibliográficos verificados (autor, año, título exacto, revista, volumen, DOI) pueden completarse dejando marca explícita `⚠️ corregido YYYY-MM-DD`; cambiar números, conclusiones o rigor exige autorización expresa del usuario.
- **Enlaces recíprocos y fechas al día**: si un nodo enlaza a otro en `## Conexiones`, el destino debe enlazar de vuelta. Si editas un nodo en `research/_nodes/`, actualiza su fecha en `research/alma.md`.
- **Paridad de `lapuerta`**: si modificas `generate_synthetic_users.py` o `synthetic_user_schema.json` en `research/personas/generador/`, sincroniza la copia en `.claude/skills/lapuerta/scripts/` y ejecuta `python3 research/personas/generador/validate.py --check`.

## 3. Verificación antes de abrir un Pull Request
Ejecuta siempre estos comandos desde la raíz del repositorio y confirma cero errores:

```bash
python3 research/grafo/build_grafo.py
python3 research/grafo/relaciones/relaciones.py check
python3 research/grafo/mu.py
python3 research/personas/generador/validate.py --check
```
