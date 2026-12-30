# Registro de privacidad de RIMAC

Documentos del repositorio que contienen información interna de RIMAC: proyectos, personas, decisiones de gerencia, material de capacitación o el tablero de trabajo. Fecha: 2026-12-09.

**Cómo se protegen.** Cada documento lleva al inicio la etiqueta 🔒 Privacidad RIMAC. En Pregúntale a Mu, ese conocimiento sale del índice público y viaja cifrado: solo lo ve quien escribe el código en el ojo, junto a la puerta. Quien no tiene el código usa todo lo demás. El portal de GitHub Pages ya no publica los entregables restringidos.

**Límite importante.** El repositorio es público. Las etiquetas y el ojo no impiden leer estos archivos en GitHub. Para protegerlos de verdad hay que sacarlos del repositorio o volverlo privado.

**Reglas.**

- Riesgo alto: el documento entero es interno. Mu lo esconde completo.
- Riesgo medio: el documento es público en su mayor parte, pero algunas secciones citan material interno. Mu esconde solo los fragmentos que tocan esos marcadores.
- Marcadores que delatan contenido interno: `Playbook del [Aa]sesor`, `Back to Basics`, `FFVV`, `documento maestro`, `Estrategia [0-9]+ de RIMAC`, `AIDA`, `Milagros`, `VP`, `decks? internos?`, `capacitación interna`, `_fuentes_internas`, `Alejo`, `JTBD`, `Jobs to be Done`, `hipótesis del estudio de campo`, `Preguntas para el campo`, `transformacion-procesos-salud-colectiva`, `rimac-salud-colectiva`.
- Fuente de verdad: `research/fuentes/privacidad.json`. `python research/grafo/privacidad.py etiquetar` pone las etiquetas, `check` (corre en CI) falla si falta alguna.
- **Recordar en la cuenta (2026-12-09).** Quien abre el ojo puede marcar «Recordar en mi cuenta de Claude». El código queda en `data/users/<id>/ojo` de la base del artefacto, una ruta que solo esa cuenta puede leer (ni el dueño ve la de otros), y el ojo se abre solo en las visitas siguientes. «Olvidar en mi cuenta» lo borra.
- **Salud colectiva (2026-12-09).** Las transcripciones y documentos del proyecto de transformación de procesos de salud colectiva viven en `research/_fuentes_internas/rimac-salud-colectiva/` y su análisis en un nodo de riesgo alto. Mu no lee las transcripciones: solo el nodo, tras el ojo. Regla: no se pushean mientras el repositorio sea público.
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
| `research/_nodes/transformacion-procesos-salud-colectiva-rimac.md` | completo | Análisis de dolores construido con entrevistas y sesiones internas de RIMAC: nombres y roles de colaboradores, cuentas de clientes, incidentes y cifras de la operación de salud colectiva. |
| `research/_fuentes_internas/rimac-salud-colectiva/00_indice.md` | completo | Índice interno de personas, roles y sistemas del proyecto de salud colectiva de RIMAC. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-11-11_entrevista_gerente-pagos-operaciones-empresa.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-11-17_entrevista_jefa-comercial-adquisicion-empresas.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-11-18_entrevista_gerente-producto-salud-colectiva_relacionamiento-comercial.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-11-23_entrevista_subgerente-comercial-segmento-empresas.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sesiones-validacion-as-is/2026-11_sesion-as-is_cobranza-empresas.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sesiones-validacion-as-is/2026-11_sesion-as-is_configuracion-de-planes.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sesiones-validacion-as-is/2026-11_sesion-as-is_emision.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sesiones-validacion-as-is/2026-11_sesion-as-is_facturacion.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2023_doc_diagrama-venta-nueva-eps-as-is-nivel-02.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-11-19_doc_informe-discovery-tres-voces.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-12-16_doc_informe-as-is-v9.md` | completo | Informe interno del proyecto de salud colectiva de RIMAC: proceso de punta a punta, dolores, cifras de la operación y nombres de clientes y brokers; las personas aparecen solo por su rol. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-12-16_doc_informe-as-is-v10.md` | completo | Informe interno del proyecto de salud colectiva de RIMAC: proceso de punta a punta, dolores, cifras de la operación y nombres de clientes y brokers; las personas aparecen solo por su rol. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-12-22_doc_informe-as-is-v15.md` | completo | Informe interno del proyecto de salud colectiva de RIMAC: proceso de punta a punta, dolores, cifras de la operación y nombres de clientes y brokers; las personas aparecen solo por su rol. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-12-22_doc_informe-as-is-v16.md` | completo | Informe interno del proyecto de salud colectiva de RIMAC: proceso de punta a punta, dolores, cifras de la operación y nombres de clientes y brokers; las personas aparecen solo por su rol. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-12-24_doc_informe-as-is-v19.md` | completo | Informe interno del proyecto de salud colectiva de RIMAC: proceso de punta a punta, dolores, cifras de la operación y nombres de clientes y brokers; las personas aparecen solo por su rol. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-11-24_doc_cruce-as-is-vs-plan-investigacion.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-11_doc_as-is-md-madre-salud-colectivos.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-11_doc_journey-as-is-deck.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/sintesis-y-documentos/2026-11_doc_plan-investigacion-jtbd-salud-colectiva.md` | completo | Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-07_entrevista_jefa-operacion-marsh.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con nombres de colaboradores y clientes, primas, condiciones de renovación, datos de salud y familiares de personas del equipo y un tema regulatorio sensible. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-03_entrevista_equipo-fiduciario-marsh.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con la visión del equipo fiduciario de Marsh: canales, acuerdos de servicio, cartera antigua, comisiones y clientes nombrados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-10_entrevista_implant-cuenta-cencosud.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con el nombre del cliente Cencosud, su cadena de aprobación de pagos, primas, errores de configuración y datos de salud de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-14_entrevista_implant-cuenta-repsol.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con el nombre del cliente Repsol, montos de recupero, condiciones de facturación, errores operativos y un caso de salud de un asegurado. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-14_entrevista_implant-cuenta-antapacay.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con el nombre del cliente Antapacay, su circuito de recupero, errores de configuración, opiniones sobre clínicas y proveedores y relación con sindicatos. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-15_entrevista_ejecutiva-servicio-e1-brokers.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con nombres de brokers y clientes, cupos internos de priorización, errores operativos, reclamos y criterios de cambio de plan. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-21_entrevista_ejecutiva-servicio-brokers.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con nombres de brokers, circuitos internos de auditoría, cobranza y rehabilitación, carga del equipo y casos de afiliados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-21_entrevista_ejecutiva-servicio-eps-y-ramos.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con nombres de clientes, circuitos internos de facturación, cobranza y urgencias, y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-23_entrevista_ejecutiva-servicio-estrategicos-1.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con nombres de brokers y clínicas, circuitos internos de cartas de garantía, autorizaciones y auditoría médica, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-23_sesion_equipo-procesos-subway-map-venta-nueva.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con el equipo de Procesos: mapa de la venta nueva, cuellos de botella de Suscripción y Operaciones, cifras declaradas, clientes nombrados y planes internos con proveedores. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-10_entrevista_implant-cuenta-ferreycorp_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-11_entrevista_ejecutiva-comercial-segmento-estado_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-14_entrevista_coordinadora-de-implants_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-14_entrevista_ejecutiva-posventa-corredores-claves_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-15_entrevista_ejecutiva-comercial-e3-venta-cruzada_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-15_entrevista_ejecutiva-comercial-eps-provincia-norte-2_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-18_entrevista_ejecutiva-comercial-e3-mantenimiento_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-18_entrevista_jefa-comercial-provincia-norte-1_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-21_entrevista_ejecutiva-comercial-laborales-sur_UXR.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC, hecha por el UX researcher, con nombres de clientes, brokers y clínicas, circuitos internos de operación y servicio, accesos a sistemas y casos de asegurados. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-16_entrevista_ejecutiva-corredores.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con nombres de brokers y clientes, montos de cuentas, circuitos internos de emisión, renovación, cobranza y anulación, y casos de asegurados en implementación. |
| `research/_fuentes_internas/rimac-salud-colectiva/entrevistas/2026-12-17_entrevista_ejecutiva-comercial-corredores.md` | completo | Transcripción interna del proyecto de salud colectiva de RIMAC con nombres de brokers, clientes y clínicas, juicios sobre áreas y gerencias, permisos comerciales entre brokers, desfase de la data de siniestralidad y factores de renovación. |

## Riesgo medio

| Documento | Alcance | Motivo |
|---|---|---|
| `research/_nodes/transicion-venta-fria-a-opt-in.md` | secciones | Investigación externa, pero varias secciones describen estrategias internas de contacto de RIMAC y su documento maestro. |
| `research/_nodes/glosario-seguro-vida-peru.md` | secciones | Glosario público, con secciones que describen cómo se insertó en el manual interno del asesor. |
| `research/_nodes/tendencias-diseno-innovacion.md` | secciones | Índice de diseño con algunas aplicaciones al proyecto interno de RIMAC. |
| `research/_nodes/material-visual-venta-consultiva.md` | secciones | Investigación externa con referencias al manual interno del asesor. |
| `research/_nodes/behavioral-design-estado-disciplina.md` | secciones | Investigación externa con referencias al manual interno del asesor. |
| `research/_nodes/venta-vida-digital-hibrida-latam.md` | secciones | Investigación de mercado con referencias al proyecto interno. |
| `research/_nodes/evaluacion-calidad-agentes-conversacionales-ia.md` | secciones | Plan de evaluación aplicado al equipo comercial de RIMAC. |
| `research/lobo/opinion_experto.md` | secciones | Algunas tesis y lecciones de El Lobo hablan del deck al VP y del manual interno. |
| `research/lobo/intuiciones_casos.md` | secciones | Algunos casos de lectura se aplican al proyecto interno de RIMAC. |
| `research/_nodes/emision-salud-colectiva-modelo-operativo.md` | secciones | Desk research con fuentes públicas, pero el encargo, las preguntas para el campo y la lectura de hipótesis vienen del estudio interno de RIMAC. |

## Revisados sin riesgo alto

| Documento | Por qué no |
|---|---|
| `research/_outputs/informe-el-nino-oportunidades-rimac-2026-10-07.md` | Estrategia propuesta para RIMAC, armada solo con fuentes públicas. No trae datos internos. |
| `.claude/skills/rimac-slides/` | Plantilla de marca para presentaciones. No trae datos de clientes ni de proyectos. |
| `.claude/skills/presentaciones-rimac/` | Plantilla de marca para presentaciones. No trae datos de clientes ni de proyectos. |
| `research/yopersona/perfil.md` | CV del usuario: dato personal propio, no de RIMAC. Ya es público en el repositorio. |
| `research/personas/datasets/` | Personas sintéticas: no son personas reales. |
| `research/fuentes/codice.md` | Fichas de fuentes públicas. Algunas columnas de uso nombran el proyecto, sin datos internos. |
