# Machine_Learning — Segundo cerebro, Mu y simulación conductual

Repositorio de investigación aplicada, **segundo cerebro trazable** y herramientas de simulación conductual para seguros, salud, diseño e inteligencia artificial (con foco en Perú y Latinoamérica).

La memoria operativa del proyecto vive en [`CLAUDE.md`](CLAUDE.md) y el mapa maestro de nodos vive en [`research/alma.md`](research/alma.md).

## Portal en vivo (GitHub Pages)

El portal estático publica los paneles e instrumentos interactivos del repositorio en:
- **https://rumipyramid.github.io/Machine_Learning/** — Portal principal, panel **Mu**, **Mu de bolsillo**, visor del **Grafo**, red semántica de **Relaciones**, simulador **La Puerta**. Buenas Mierdas, que no es parte de Mu, vive aparte en https://rumipyramid.github.io/Machine_Learning/buenas-mierdas/.

## Mapa del repositorio

| Ruta | Qué contiene |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Memoria operativa, reglas de rigor y convenciones de trabajo del repositorio. |
| [`AGENTS.md`](AGENTS.md) | Punto de entrada rápido para agentes de programación externos (Codex, Antigravity, Cursor, Copilot). |
| [`research/alma.md`](research/alma.md) | Índice vivo de los nodos de conocimiento (`research/_nodes/`) y entregables (`research/_outputs/`). |
| [`research/fuentes/codice.md`](research/fuentes/codice.md) | **Códice** bibliográfico centralizado: fuentes numeradas (`F-n`), nivel de rigor (`A–E`), URL y trazabilidad. |
| [`research/grafo/`](research/grafo/) | **Mu** y auditoría del segundo cerebro (`build_grafo.py`, `mu.py`, grafo semántico `relaciones/`, buscador `preguntar/`). |
| [`research/personas/`](research/personas/) | Modelo **`lapuerta`** de usuarios sintéticos de seguros en Perú (20 variables calibradas con SBS, APESEG, BCRP e INEI). |
| [`research/lobo/`](research/lobo/) | Tesis acumulativa de negocio contrastada contra la evidencia del Códice. |
| [`buenas-mierdas/`](buenas-mierdas/) | Aplicación web curatorial construida con React + Vite. |
| [`.claude/`](.claude/) | Ecosistema de **22 skills** y **3 agentes** instalables como plugin de Claude Code. |
| [`.github/workflows/`](.github/workflows/) | Integridad automática en PRs (`ci-cerebro.yml`), sincronización de Mu (`sync-mu.yml`), despliegue en Pages y ciclo quincenal. |

## Pilares principales

### 1. Segundo cerebro y panel Mu (`research/`)
- **Un nodo vivo por tema** en `research/_nodes/`, conectado con enlaces recíprocos verificados automáticamente.
- **Trazabilidad estricta**: cada afirmación cuantitativa o empírica remite a su ficha en `research/fuentes/codice.md` con calificación explícita de evidencia (`A` primaria arbitrada u oficial hasta `E` opinión o foro).
- **Grafo semántico y panel Mu**: extrae relaciones estructuradas (`sujeto → relación → objeto`), detecta contradicciones y mide la salud e inteligencia del corpus sin dependencias externas (solo librería estándar de Python 3.12).

### 2. Usuarios sintéticos de seguros (`lapuerta`)
- Genera poblaciones sintéticas peruanas y simula encuestas o reacciones a productos (por reglas deterministas o con modelos de lenguaje).
- Incluye arnés de validación estadística (`python3 research/personas/generador/validate.py --check`) que verifica distribuciones marginales y monotonía entre pares de variables en cada Pull Request.

### 3. Catálogo de skills y agentes (`.claude/`)
- **Navegación y auditoría del cerebro**: `/mu`, `/razonar-mu`, `/grafo`, `/criterio`, `/sintetizar`, `/codice`, `/cronista`, `/actualizar`, `/beholder`, `/many-brains`.
- **Investigación en tres pistas**: `/trinidad` (coordina `/seeker` empírico, `/gossiper` social y `/marketer` de negocio) y `/contexto-peruano`.
- **Simulación y mantenimiento del modelo**: `/lapuerta` y `/cerrajero`.
- **Revisión crítica, carrera y entregables**: `/mentes` (agentes `mago` y `papisa`), `/edipo2`, `/chacal`, `/presentaciones-rimac` y `/rimac-slides`.

## Verificación rápida en local

Todo el núcleo de auditoría usa únicamente la librería estándar de Python 3.12:

```bash
# 1. Auditar integridad estructural y regenerar ESTADO.md y grafo
python3 research/grafo/build_grafo.py

# 2. Verificar el almacén semántico y regenerar el panel Mu (cuando está presente)
python3 research/grafo/relaciones/relaciones.py check
python3 research/grafo/mu.py

# 3. Ejecutar el arnés estadístico del generador de personas sintéticas
python3 research/personas/generador/validate.py --check
```

## Convenciones
- Los artefactos pesados o regenerables (`.zip`, `dist/`, `node_modules/`, CSV generados, `mu-corpus.json`, `mu-bolsillo.html`) no se versionan.
- Todo cambio pasa por ramas de trabajo y Pull Requests verificados por `ci-cerebro.yml`.
