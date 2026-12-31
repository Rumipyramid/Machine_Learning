# Registro de privacidad de RIMAC

Documentos del repositorio que contienen información interna de RIMAC: proyectos, personas, decisiones de gerencia, material de capacitación o el tablero de trabajo. Fecha: 2026-12-09.

**Cómo se protegen.** Cada documento lleva al inicio la etiqueta 🔒 Privacidad RIMAC. En Pregúntale a Mu, ese conocimiento sale del índice público y viaja cifrado: solo lo ve quien escribe el código en el ojo, junto a la puerta. Quien no tiene el código usa todo lo demás. El portal de GitHub Pages ya no publica los entregables restringidos.

**Límite importante.** El repositorio es público. Las etiquetas y el ojo no impiden leer estos archivos en GitHub. Para protegerlos de verdad hay que sacarlos del repositorio o volverlo privado.

**Reglas.**

- Riesgo alto: el documento entero es interno. Mu lo esconde completo.
- Riesgo medio: el documento es público en su mayor parte, pero algunas secciones citan material interno. Mu esconde solo los fragmentos que tocan esos marcadores.
- Marcadores que delatan contenido interno: `Playbook del [Aa]sesor`, `Back to Basics`, `FFVV`, `documento maestro`, `Estrategia [0-9]+ de RIMAC`, `\bAIDA\b`, `Milagros`, `\bVP\b`, `decks? internos?`, `capacitación interna`, `_fuentes_internas`, `\bAlejo\b`.
- Fuente de verdad: `research/fuentes/privacidad.json`. `python research/grafo/privacidad.py etiquetar` pone las etiquetas, `check` (corre en CI) falla si falta alguna.
- El código del ojo nunca se escribe en el repositorio. Se pasa solo al regenerar el corpus: `MU_CODIGO_OJO=… python research/grafo/preguntar/build_corpus.py`. Sin esa variable, el corpus sale sin el conocimiento restringido.
- La gestión del equipo (sprints, tareas, ausencias, prioridades y su captura de valor) **no va en Mu**: vive cifrada en `equipo/`, que Mu no lee (regla del usuario, 2026-12-09). El conocimiento interno de RIMAC que sí suma al cerebro (investigaciones, insumos, datos) va en nodos etiquetados aquí y viaja tras el ojo.

## Riesgo alto

| Documento | Alcance | Motivo |
|---|---|---|
| `research/_fuentes_internas/Playbook_del_asesor.md` | completo | Manual interno de ventas de RIMAC para su fuerza de ventas: guiones, objeciones y recorrido del cliente. |
| `research/_fuentes_internas/matriz_productos_vida_rimac_notas.md` | completo | Notas armadas con decks internos de capacitación y de repricing de productos de vida de RIMAC. |
| `research/_nodes/proyecto-back-to-basics-ffvv-vida.md` | completo | Estado y decisiones internas de un proyecto de RIMAC: presentación al VP, diagnóstico, plan piloto, estrategias de contacto y nombres de personas. |
| `research/_nodes/matriz-productos-vida-rimac.md` | completo | Catálogo de productos de vida construido con decks internos de RIMAC, con decisiones del equipo sobre nombres comerciales. |
| `research/_outputs/back-to-basics-presentacion-milagros-2026-07-23.md` | completo | Preparación de una presentación interna para una persona con nombre propio. |
| `research/_outputs/back-to-basics-presentacion-lowfi-2026-07-27.html` | completo | Deck interno del proyecto Back to Basics. Se publicaba en el portal público de GitHub Pages. |
| `TABLERO_BEHOLDER.md` | completo | Tablero interno del equipo de Behavioral Design: proyectos, fechas y carga de trabajo de personas con nombre. |
| `reportes/Status_Proyectos_Behavioral_Design.xlsx` | completo | Matriz de estado de proyectos internos del equipo. |
| `reportes/beholder.config.md` | completo | Configuración del tablero interno con el nombre y el correo del aprobador. |
| `reportes/historial/CAMBIOS.md` | completo | Historial de cambios de fechas de proyectos internos y de quién los pidió. |
| `reportes/historial/CAMBIOS.csv` | completo | Historial de cambios de fechas de proyectos internos y de quién los pidió. |

## Riesgo medio

| Documento | Alcance | Motivo |
|---|---|---|
| `research/_nodes/transicion-venta-fria-a-opt-in.md` | secciones | Investigación externa, pero varias secciones describen estrategias internas de contacto de RIMAC y su documento maestro. |
| `research/_nodes/glosario-seguro-vida-peru.md` | secciones | Glosario público, con secciones que describen cómo se insertó en el manual interno del asesor. |
| `research/_nodes/valor-diseno-innovacion-negocio.md` | secciones | Evidencia externa de diseño e innovación con algunas aplicaciones al proyecto interno de RIMAC (heredado del nodo de tendencias, 2026-12-31). |
| `research/_nodes/mercado-diseno-innovacion.md` | secciones | Evidencia externa de mercado con una advertencia al proyecto interno de RIMAC (heredado del nodo de tendencias, 2026-12-31). |
| `research/_nodes/material-visual-venta-consultiva.md` | secciones | Investigación externa con referencias al manual interno del asesor. |
| `research/_nodes/behavioral-design-estado-disciplina.md` | secciones | Investigación externa con referencias al manual interno del asesor. |
| `research/_nodes/venta-vida-digital-hibrida-latam.md` | secciones | Investigación de mercado con referencias al proyecto interno. |
| `research/_nodes/evaluacion-calidad-agentes-conversacionales-ia.md` | secciones | Plan de evaluación aplicado al equipo comercial de RIMAC. |
| `research/lobo/opinion_experto.md` | secciones | Algunas tesis y lecciones de El Lobo hablan del deck al VP y del manual interno. |
| `research/lobo/intuiciones_casos.md` | secciones | Algunos casos de lectura se aplican al proyecto interno de RIMAC. |

## Revisados sin riesgo alto

| Documento | Por qué no |
|---|---|
| `research/_outputs/informe-el-nino-oportunidades-rimac-2026-10-07.md` | Estrategia propuesta para RIMAC, armada solo con fuentes públicas. No trae datos internos. |
| `.claude/skills/rimac-slides/` | Plantilla de marca para presentaciones. No trae datos de clientes ni de proyectos. |
| `.claude/skills/presentaciones-rimac/` | Plantilla de marca para presentaciones. No trae datos de clientes ni de proyectos. |
| `research/yopersona/perfil.md` | CV del usuario: dato personal propio, no de RIMAC. Ya es público en el repositorio. |
| `research/personas/datasets/` | Personas sintéticas: no son personas reales. |
| `research/fuentes/codice.md` | Fichas de fuentes públicas. Algunas columnas de uso nombran el proyecto, sin datos internos. |
