# CLAUDE.md — Codex de conocimiento del proyecto

Bóveda persistente que Claude Code carga al iniciar cualquier sesión sobre
`Rumipyramid/Machine_Learning`. Índice único de qué hay, dónde está y cómo se usa.

## 🗺️ Mapa de archivos

| Ruta | Qué es | Uso / notas |
|---|---|---|
| `Proyecto_ML_1.ipynb` | Notebook principal de ML | Origen Colab |
| `buenas-mierdas/` | Altar/archivo 3D web "Buenas Mierdas" (arte, web vernácula, hauntología) | Vite+React+R3F; `cd buenas-mierdas && npm install && npm run dev`; ver su `README.md`. **No es parte de Mu** (regla del usuario, 2026-12-09): el portal de Mu no lo lista; se publica en su propia ruta de GitHub Pages |
| `Self driving car/` | Simulación de auto autónomo (Pygame + red neuronal) | Entrada: `self driving car.py`; config en `config_file.txt` |
| `research/alma.md` | **Mapa del conocimiento de investigación** (Many Brains: nodes + outputs) | Punto de entrada; ver regla de mantenimiento más abajo |
| `research/_nodes/seguros-comportamiento-mundo-peru.md` | Comportamiento/percepción y mercado global de seguros (Mundo vs. Perú) | Fuentes OECD, McKinsey, EY, Bain, Swiss Re, APESEG, SBS, Rothschild-Stiglitz, Arrow, Kunreuther… |
| `research/_nodes/modelo-salud-ia-farmacias-peru.md` | Modelo de triage IA + farmacias + atención humana (`/trinidad` + `/seeker`) | Gestión de salud del peruano, PL 08488, RE-AIM (25 RQs), estrategias de testeo (silent trial, stepped-wedge, CFIR…) |
| `research/_nodes/mecanismos-seguros-salud.md` | Mecanismos de seguros de salud: presión de costo/demografía, balance financiero global y modelos que la navegan | Singapur 3M, NHS, capitación, Discovery Vitality, Kaiser, Oak Street, ChenMed, MLR/regla 80-20, Optum/PBM… |
| `research/_nodes/glosario-seguro-salud-peru.md` | Glosario de seguro de salud en Perú en lenguaje claro | Derivado de /seeker; alineado a glosario SBS |
| `research/_nodes/behavioral-design-estado-disciplina.md` | Estado del behavioral design como disciplina/mercado + checklist para ser los mejores (seguros/Rimac) | Migrado a Many Brains desde `main`; pistas empírica/social/negocio; fuentes F-16 a F-27 |
| `research/_nodes/material-visual-venta-consultiva.md` | Material visual en venta consultiva: qué reduce incertidumbre y facilita la elección | Fuentes F-119 a F-127 |
| `research/_nodes/transicion-venta-fria-a-opt-in.md` | Cómo transicionan organizaciones de venta fría a opt-in; reducir desconfianza al pedir datos | Fuentes F-128 a F-146 |
| `research/_nodes/evaluacion-calidad-agentes-conversacionales-ia.md` | Escalas y metodologías para medir calidad de agentes de IA conversacionales | Fuentes F-147 a F-159 |
| `research/_nodes/tendencias-diseno-innovacion.md` | **Node acumulativo** de tendencias en **diseño e innovación**: impacto tangible demostrado vs. propuesta sin respaldo | ⚠️ **Alcance ampliado el 2026-08-02** de "diseño" a "diseño e innovación" (§0 del node manda sobre el prompt de la rutina, que todavía dice solo "diseño"); el node se renombró de `tendencias-diseno.md`. Se enriquece en cada corrida recurrente de `/trinidad`: escala de madurez de evidencia, tablero de hipótesis vivas (confrontar antes que buscar novedad), reglas de criterio destiladas y bitácora de iteraciones. **v4.1 (iter. 5, 2026-10-02; 5f-5g 2026-10-03: §2.9 puente A/B, H7/H9 parcial, H25 respaldada, H13 degradada a parcial; 5i: H22, H30 y H27 refutadas, H23 parcial, H35 nueva, F-529 a F-541; 5j 2026-10-11: recorrido del cliente en órbitas, §13.10, H36, F-880; iter. 6 2026-10-12: diseño de producto digital y de servicios, §14, F-881 a F-909; iter. 7 2026-10-12: qué diseño tiene efecto medido en conversión o retención, §15, F-910 a F-935, lectura a fondo de F-519; iter. 8 2026-10-12: serie OECD AI Papers sobre productividad, trabajo y agentes, §16, F-936 a F-940; iter. 9 2026-10-12: diseño de servicios, políticas públicas y salud, §17, F-947 a F-977)**: 35 hipótesis, 22 reglas (iter. 4: 2026-08-02). Iter. 5 = F-469 a F-476. **Ledger: F-1 a F-1224** (iteración de seguros 2026-10-02: F-477 a F-487). 🎨 Diseño: F-237 a F-328, F-380 a F-398, F-399 a F-429 · 💡 Innovación: F-430 a F-468 |
| `research/_nodes/diseno-*.md` · `innovacion-evidencia.md` | **Nodos de dominio del diseño** (2026-10-25): `diseno-producto-digital` (iteraciones 2, 3, 5-7), `innovacion-evidencia` (4 y 8), `diseno-servicios-politicas-salud` (9), y cinco dominios nuevos por /trinidad: `diseno-estrategico-organizacional` (iteración 2 el 2026-12-08: relevancia actual, F-1132 a F-1155), `diseno-producto-fisico-industrial`, `diseno-espacios-ciudad`, `diseno-sostenibilidad-circularidad`, `diseno-social-participativo` (F-986 a F-1053) | El nodo `tendencias-diseno-innovacion` (v5.0) queda como **índice y criterio común**: alcance §0, escala §5, hipótesis §6, reglas §7, bitácora §8; las secciones movidas conservan su numeración (§10-17). Las métricas de diseño de `build_grafo.py` cuentan la familia completa |
| `research/_nodes/rentabilidad-modelos-seguros.md` · `recomendaciones-acciones-2026.md` | Nodos **rescatados del registro de fuentes** (2026-10-25): investigaciones /trinidad de julio que nunca se guardaron como nodo | Escritos solo con las fichas; el de acciones es una foto fechada, no asesoría |
| `research/grafo/examen/` | **Examen fijo de calidad de Mu** (2026-10-25): `preguntas.json` (20 preguntas con nodo esperado, fuentes clave, ideas obligatorias y prohibidas; las respuestas de referencia esperan revisión del usuario), `examen.py recuperar` (corre la página real sin conexión con `recuperar.cjs`) y `examen.py calificar --respuestas` | Correrlo antes y después de cada cambio a la búsqueda o al prompt de Mu; resultados en `RESULTADOS.md` e `historial.jsonl`. Agregar preguntas en vez de editarlas |
| `research/fuentes/fichas_meta.json` · `research/grafo/fichas_meta.py` | **Calidad por ficha** (2026-12-11): cómo se leyó cada fuente (completa, resumen, fragmento, ficha), contexto, temas, si sigue vigente (reemplazada o cifra que no debe usarse), preprint y fecha para revisar datos de coyuntura. Prellenado por reglas; lo que fija una persona va en `revisado` y no se sobrescribe | `fichas_meta.py prellenar|check|resumen` (`check` corre en CI). Lo usan el Criterio (`criterio.py` y la página: una fuente no vigente nunca sostiene "firme"; prueba de paridad `preguntar/prueba_criterio.py`) y el examen. El examen corre también sin navegador (`examen.py recuperar --motor node`), mide en qué puesto sale la fuente clave, y `examen/congelado.py` impide en CI cambiar el calificador junto con Mu o editar preguntas existentes |
| `research/fuentes/archivo_social.md` · `research/grafo/archivo_social.py` · `.claude/skills/social/` · `research/grafo/escalar.py` | **Archivo social: prensa y redes** (`/social`; 2026-12-25, absorbe el registro social del 2026-12-09): prensa y noticias (`N-n`) y redes, foros y reseñas (`S-n`), aparte del códice. Nunca es respaldo. Vista en el portal: `social.html`. Y la regla que decide cuándo Mu llama a Trinidad | `archivo_social.py agregar --json …|listar|recientes|check|html` (`check` corre en CI y avisa si entra al códice una ficha no rigurosa); `registro_social.py` solo reenvía al nuevo. `escalar.py --criterio <json>`. Ver "Archivo social" y "Trinidad como función de Mu" abajo |
| `research/fuentes/privacidad.json` (regla de RIMAC en Mu) | **Qué de RIMAC entra a Mu** (regla del usuario, 2026-12-09): solo los **insumos de conocimiento, investigaciones y datos** de RIMAC que sumen al segundo cerebro, como nodos o secciones etiquetadas en `privacidad.json`; viajan cifrados en el corpus y se abren con el código del **ojo** de Pregúntale a Mu. **La gestión del equipo nunca entra a Mu**, ni tras el ojo | El código del ojo va solo en `MU_CODIGO_OJO` al regenerar (`MU_CODIGO_OJO=<código> python research/grafo/preguntar/build_corpus.py`) y se republica `mu-corpus.json`; nunca se escribe en el repo. Lo público siempre queda abierto. Prueba: `MU_CODIGO_OJO=<código> node research/grafo/preguntar/prueba_ojo.cjs`. La antigua bóveda `research/boveda/` se deshizo el 2026-12-09: su contenido era gestión del equipo y pasó a `equipo/` |
| `equipo/` (`equipo.py`, `equipo.boveda.json`, `build_panel.py` → `panel.html`) | **Gestión del equipo, interna de RIMAC** (2026-12-09): sprints, historias y tareas, capacidad, vacaciones y ausencias, prioridades del equipo y su captura de valor; cifrados (AES-GCM, entradas `E-n`) y guardados tal cual los da el usuario | **Regla del usuario:** todo lo de gestión del equipo va solo aquí; ningún script de `research/` lo lee. La contraseña va en `EQUIPO_CLAVE` solo al correr el comando, nunca en el repo; si la sesión no la tiene, pedírsela al usuario. **Sí se puede** usar el segundo cerebro y las skills (`/pregunta`, `/razonar-mu`, `/trinidad`, `/criterio`…) para contrastar temas del equipo cuando el usuario lo pida: se lee `equipo/` en la sesión y se cruza con Mu, sin escribir datos del equipo en nodos, ledger ni corpus. **Es el Beholder v2** (2026-12-09, decisión del usuario; `/beholder` abre solo esta versión; la anterior, tablero en Markdown, quedó como `/beholder-beta`): panel del líder: `EQUIPO_CLAVE=<contraseña> python equipo/build_panel.py` → `panel.html`, datos cifrados adentro (se abre con la contraseña), anotaciones cifradas en la cuenta del líder. Artefacto privado: https://claude.ai/artifact/J4aahP3aGMvbHqom6GHbmk (republicar `panel.html` como `index.html` tras regenerarlo). Ver `equipo/README.md` |
| `research/fuentes/privacidad.json` · `privacidad_rimac.md` · `research/grafo/privacidad.py` | **Privacidad RIMAC** (2026-12-09): 20 documentos con información interna de RIMAC, etiquetados con 🔒 al inicio (11 de riesgo alto, enteros; 9 de riesgo medio, solo las secciones con marcadores). En Pregúntale a Mu ese conocimiento sale del corpus público y viaja cifrado (AES-GCM); solo se abre con el código del **ojo**, junto a la puerta. El portal de Pages no publica los entregables restringidos | `privacidad.py etiquetar|check|lista` (`check` corre en CI). Regenerar el corpus con `MU_CODIGO_OJO` en el entorno (secreto del usuario, **nunca** en el repo); sin él, lo restringido simplemente no viaja. Documento nuevo con información interna → agregarlo a `privacidad.json` y etiquetar. ⚠️ El repo es público: el ojo no impide leer esos archivos en GitHub |
| `research/fuentes/lectura_pendiente.md` · `research/fuentes/textos/` | Lista priorizada de fuentes para leer en texto completo (`python research/grafo/lectura_pendiente.py`) y carpeta para subir sus PDF | El entorno en la nube no abre páginas ni PDFs; el README dice qué dominios habilitar en la red |
| `research/grafo/preguntar/build_bolsillo.py` → `mu-bolsillo.html` | **Mu de bolsillo** (2026-11-08): la misma página de "Pregúntale a Mu" en un solo archivo HTML con el cerebro adentro. Sin internet, muestra la evidencia ordenada (fragmentos por nodo, fuentes por solidez, disputas, ideas en prueba, lecciones). Con internet se conecta solo al mejor modelo disponible con `motor.js` (2026-11-30): sesión de claude.ai → clave guardada con escalera de modelos (Gemini 4 Carbon → Neon → Hydrogen → 3.8 Flash; Claude Opus 5.5 → Sonnet 5.5) → Puter sin clave (Claude Opus 5.5 → Gemini 4 Carbon → GPT-6.2 Sol, un clic para iniciar sesión gratis) → respaldo gratuito ligero (Pollinations, 15.000 caracteres). Pide clave solo si todo eso falla, y repite la pregunta sola. Prueba: `node research/grafo/preguntar/prueba_motor.cjs research/grafo/preguntar/motor.js` | `python research/grafo/preguntar/build_corpus.py && python research/grafo/preguntar/build_bolsillo.py`; el HTML no se versiona (pesa como el corpus): regenerarlo y enviarlo al usuario cuando cambie el cerebro |
| `mu-pi/` | **Mu en un Raspberry Pi** (2026-11-08): `servidor.py` (solo stdlib) sirve "Pregúntale a Mu" en la red de la casa y elige solo: con internet y clave redacta Claude (la clave vive en `/etc/mu-pi.env`, nunca en el navegador); sin internet, un modelo local de Ollama opcional; sin ninguno, la evidencia ordenada. Búsqueda, Criterio por reglas, registro de temas y "¿Te sirvió?" funcionan siempre y se guardan en el Pi con el formato que lee `impacto.py --db` | `sudo bash mu-pi/instalar.sh [--modelo-local]`; cron nocturno `actualizar.sh`; guía en `mu-pi/README.md`. Probado con servidores simulados, no en un Pi real |
| `mu-web/` | **Mu en la web con clave compartida** (2026-12-09): el mismo `mu-pi/servidor.py` con `MU_CLAVE_ACCESO` (pantalla de ingreso, cookie firmada de 30 días, bloqueo tras 10 intentos fallidos, límites de llamadas al modelo por hora y por día) desplegado en Fly.io (`Dockerfile`, `fly.toml`); se redespliega solo desde `main` con el secreto `FLY_API_TOKEN` (`.github/workflows/deploy-mu-web.yml`) | Guía en `mu-web/README.md`. Las claves van como secretos de Fly, nunca en el repo. Sin `MU_CLAVE_ACCESO`, el servidor funciona abierto como en el Pi. **Voz** (2026-12-23): botón HABLAR (reconocimiento del navegador, solo fuera de un marco: no aparece en claude.ai ni en la app de Claude, donde queda el dictado del teclado) y `?q=` en la dirección, que envía la pregunta sola y sobrevive a la pantalla de clave; lo usa el atajo de Siri «Pregúntale a Mu» (pasos en `mu-web/README.md`) **Falso Mu** (2026-12-09, `mu-pi/senuelo.py`): con `MU_CLAVE_SENUELO` (secreto de Fly, nunca en el repo), esa clave abre la misma página con un cerebro mínimo, sin modelo ni guardado, y anota cada visita en `senuelo.log` |
| `.claude/skills/pregunta/` · `research/grafo/preguntar/pregunta.py` | Skill `/pregunta` (2026-12-08): **Pregúntale a Mu desde Claude Code**. Corre la página real sin conexión para una pregunta (`pregunta.py recuperar`), la sesión planifica y redacta con los mismos prompts (`pregunta.py armar`), cierra con el Criterio y registra la consulta en el backlog | Respaldo sin Playwright: búsqueda manual en los nodos. Viaja con el marketplace de skills |
| Revisión del examen (artefacto privado https://claude.ai/artifact/SGfvTrKx4bZWc4TZ6Xtby3) | Página para que el usuario marque 5 respuestas de referencia del examen (Q04, Q05, Q07, Q11, Q23) como correcta, le falta o está mal | Las marcas quedan en la colección `revision` del artefacto; se leen con `ArtifactData list` y pasan a `preguntas.json` (`revisada: true` o referencia corregida) |
| `research/garaje/invitacion_mu.md` | Kit para el piloto de uso real de Mu con 3-4 colegas (mensaje, preguntas de arranque, qué medir) | Meta: los criterios del nivel de impacto (N7) |
| `research/_nodes/conducta-humano-ia.md` | **Node** de conducta humano-IA: confianza/explicabilidad, sobre-confianza, adulación, persuasión conversacional y descarga cognitiva; tablero de hipótesis HC1-HC8 y reglas provisionales | v1.1 (iteración 2, 2026-10-02: empírica + social + negocio/legal + adversarial); fuentes F-488 a F-503 + consolida F-16 a F-27, F-242 a F-246, F-254, F-257, F-401, F-442, F-474 · §2.11 "investigar sí, comprar no" (informe de viajes McKinsey-Skift 2026, F-876 a F-879) e idea en prueba HC11 · §2.12 IA en finanzas personales y su supervisión (serie OECD AI Papers, F-941 a F-945) · §2.13 adulación de la IA y cambio real de conducta (iteración 3, 2026-12-08, F-1156 a F-1194) |
| `research/_nodes/convergencia-psicologia-economia-ia.md` | **Node** de convergencia psicología + economía + IA: LLMs como sujetos simulados (homo silicus) y sus fallas, modelos fundacionales de cognición (Centaur), sesgos en la IA, agentes como actores económicos, negocio de encuestados sintéticos | v1.0 (`/trinidad`, 2026-10-03); fuentes F-543 a F-645 (empírica F-543 a F-598 · social F-599 a F-616 · negocio F-617 a F-645). §6 evalúa qué fallas de las muestras sintéticas afectan a `lapuerta`; tablero PE1-PE8 |
| `research/_nodes/fenomenos-psicologicos.md` | **Capa transversal** de fenómenos psicológicos clásicos (44) con su estado de replicación: influencia social (Asch, Milgram, Stanford, espectador, disonancia), percepción (tiempo, forma, color, Gestalt, cegueras de atención), cognición encarnada y priming, juicio y memoria | v1.0 (2026-10-04); fuentes F-647 a F-741 (sin F-734, duplicado retirado); estados 🟢/🔵/🟡/🟠/🔴; reglas RF1-RF6 y preguntas PF1-PF6. **Antes de apoyar una decisión en un efecto psicológico, consultar su estado aquí** |
| `research/_nodes/fenomeno-el-nino-impacto-personas.md` | Impacto del Fenómeno El Niño en la vida de las personas (cuanti + cualitativo; empírica, social y negocio) | `/trinidad` 2026-10-07, v1.1; incluye coyuntura del Niño Costero extraordinario 2026-27 (ENFEN/NOAA/BCRP) y §8 oportunidades para RIMAC (output: `research/_outputs/informe-el-nino-oportunidades-rimac-2026-10-07.md`); fuentes F-742 a F-801 (renumeradas desde F-529 a F-588 al integrar la rama de N6) |
| `research/_nodes/conciencia-cuantica.md` | **Node** de conciencia cuántica (`/trinidad`): Orch-OR y su crítica, evidencia experimental 2020-2025, *quantum cognition* (otra cosa), circulación mediática, misticismo cuántico, financiamiento y sanciones | v1.0 (2026-10-10); fuentes F-802 a F-875 (empírica F-802 a F-837 · social F-838 a F-857 · negocio F-858 a F-875); escala de evidencia §6, preguntas CQ1-CQ5 |
| `research/_nodes/palancas-captura-valor-seguros.md` | Evidencia pública por palanca de captura de valor en seguros (renovación corporativa, conocimiento compartido, comunicación de cambios, autoatención, pago automático, segmentación B2B, copilotos, ecosistemas LATAM) | `/trinidad` 2026-12-09, v1.0; F-1206 a F-1224, S-1 a S-3. Solo evidencia externa; el contraste con las prioridades internas del equipo está en `equipo/` (E-5), fuera de Mu |
| `research/_nodes/lealtad-gamificacion-recompensas-retail.md` | Gamificación, recompensas y programas de lealtad en retail: catálogo de intervenciones y efecto demostrado | `/trinidad` 2026-10-15, v1.0; fuentes F-1066 a F-1110; solo un experimento fuerte de gamificación (F-1071); sin evidencia causal en LatAm; decisión que alimenta sin definir |
| `research/_nodes/modelo-personas-sinteticas.md` | Historia conceptual del modelo `lapuerta` (excepción de alcance de `alma.md`: no cubre `research/personas/`, pero este node sí existe) | No mueve el código/schema — solo los cita |
| `research/personas/generador/` | Fuente de verdad del modelo de personas sintéticas | generador + esquema + matriz + tooling de calibración |
| `research/personas/generador/synthetic_user_schema.json` | Esquema machine-readable (v1.3, 20 variables: 14 de base y 6 derivadas) | Lo consume el generador |
| `research/personas/generador/matriz_usuarios_sinteticos.md` | Matriz legible: variables, distribuciones, grafo causal, arquetipos | Deriva de la investigación base |
| `research/personas/generador/generate_synthetic_users.py` | Generador de perfiles (solo stdlib) | `python … --n 1000 --out usuarios.csv --seed 42` · `--joint` siembra desde ENAHO/IPF |
| `research/personas/generador/enaho_loader.py` | Carga/cruza microdato ENAHO → tabla conjunta ponderada | Aplica factor de expansión; recodifica a categorías del modelo |
| `research/personas/generador/ipf.py` | Iterative Proportional Fitting (raking) | Ajusta la semilla ENAHO a marginales objetivo conservando asociación |
| `research/personas/generador/validate.py` | Harness de validación | Marginales+tolerancia, asociaciones, IC bootstrap, estabilidad; `--check` para CI |
| `research/personas/datos_enaho/` | Microdato ENAHO (guía + carpeta de trabajo) | CSV/ZIP gitignored (pesados, regenerables); ver su `README.md` |
| `research/personas/datasets/` | Datasets de ejemplo del generador | ejemplo (200), muestra 22, grupo NSE A |
| `research/personas/laminas/` | Lámina explicativa del sistema (script + PNG) | — |
| `research/personas/apps/reglas/` · `apps/llm/` | Apps web: explorador por reglas (autocontenido) y preguntas libres con Claude (API) | — |
| `research/updates/` | Reportes quincenales de fortalecimiento del modelo | Indexados en este códice (bloque gestionado) |
| `research/fuentes/codice.md` | Ledger de evidencia: resumen, rigurosidad, autor y año | Lo mantiene el skill `cronista`; se consulta con `/codice` |
| `research/grafo/` | **Grafologización** del segundo cerebro: `build_grafo.py` → `ESTADO.md` (estado, evolución, enriquecimiento, auditoría), `grafo.json`, `grafo.html` (visor), `historial.jsonl` | Determinista, solo stdlib; `python research/grafo/build_grafo.py`; definiciones en `METRICAS.md`; skill `/grafo`. Nunca edita nodes/ledger. **Grafo semántico** incremental en `research/grafo/relaciones/` (lotes de 5 fuentes → `RELACIONES.md`, `relaciones.html`) |
| `research/yopersona/perfil.md` | Nodo de conocimiento: perfil profesional del usuario (CV) | Fuente de verdad para cartas de presentación, CVs adaptados y asesoría de carrera |
| `research/lobo/opinion_experto.md` | Opinión de negocio acumulada de "El Lobo" | Tesis (con retos) + Oportunidades + Riesgos + 🧠 24 heurísticas madre (generadas por `lobo.py madres`) + Bitácora corta; ver el proceso diario más abajo |
| `research/lobo/fuentes_leidas_lobo.md` | Registro de qué fuentes ya leyó a fondo El Lobo para intuición | Evita repetir lectura; independiente del `revision_profunda.md` de `cronista` (ver sección abajo) |
| `research/lobo/lobo.py` · `retos.md` · `predicciones.md` · `intuiciones_casos.md` · `madres.json` · `pendientes_cronista.md` · `aportes_mu.md` · `PROMPT_RUTINA.md` | Mecanismo de corrección de El Lobo (2026-12-05) y de cómo alimenta a Mu (2026-12-11) | `lobo.py estado/reto/sorteo/madres/cerrar` y `pendientes/leida/aporte/destino/cita/vigencia/guardia` (ver "El Lobo alimenta a Mu"); retos diarios a sus tesis, predicciones con vencimiento y calibración, 360 casos de lectura agrupados en 24 heurísticas madre, cola de avisos para `cronista`, prompt de la rutina |
| `research/black_horse/` (`black_horse.py`, `senales.json` → `SENALES.md`, `PROMPT_RUTINA.md`, `PROMPT_SEMANAL.md`) | **Black Horse** (2026-12-12): rutina cada 2 días que busca señales recientes (últimos 60 días) sobre los 5 temas más consultados en Mu; revisión semanal que manda lo riguroso al códice y la prensa al archivo social (2026-12-25) | `black_horse.py temas|turno|entrega|senal|buscado|resumen|banco|descartar|restaurar|semanal|integrar|guardia|check|md`; ver "Black Horse" abajo. No toca a El Lobo |
| `research/black_horse/patrones.py` · `ejes.json` → `patrones.json` · `PATRONES.md` | **Patrones entre señales** (2026-12-24; desde el 2026-12-25 lee también lo que entró al códice y al archivo social en los últimos 60 días): agrupa el banco de señales por eje (afirmación concreta) y forma un patrón con 3 señales, 2 fuentes independientes (o una sola oficial que se repite), 1 oficial o con método y 14 días de separación, en 180 días | `patrones.py calcular|listar|check|auto|asignar|quitar|origen|eje|revisar`; `entrega` lo recalcula solo. Sección «Patrones» bajo Señales en Pregúntale a Mu. Ver "Black Horse" abajo |
| `.claude/skills/lapuerta/` | Skill `/lapuerta`: generar + simular usuarios sintéticos | Autocontenido (incluye generador, ipf, validate, simulate_rules) |
| `.claude/skills/cerrajero/` | Skill `/cerrajero`: barrido incremental (grupos de 5) de literatura 🟢A del códice para el modelo `lapuerta` | Nunca aplica solo — memoria en `research/updates/cerrajero_barrido_estado.json`, siempre pregunta antes de tocar el modelo |
| `.claude/skills/edipo2/` | Skill `/edipo2`: oráculo personal (I Ching + astros sobre Lima + tarot de Marsella en clave junguiana) cruzado con lo que se sabe del usuario | Autocontenido (solo stdlib); efemérides calculadas en local; no persiste lecturas salvo pedido explícito |
| `.claude/skills/chacal/` · `research/grafo/chacal.py` · `research/garaje/` | Skill `/chacal`: **auditor** que le hace 3 preguntas a Mu (diseño · conducta humano-IA · seguros), mide la evidencia detrás de cada respuesta con semáforos deterministas (`chacal_rubrica.json`) y deja apuntes en el **garaje** (`research/garaje/`: auditorías, `bitacora.jsonl`, `INDICE.md`) | Solo escribe en `garaje/`; no edita nodes/ledger; fuera del alcance de `alma.md` |
| `.claude/skills/elsanto/` · `research/grafo/elsanto.py` | Skill `/elsanto`: **El Santo, guardián de la salud de Mu** (2026-12-25). Junta en un solo reporte los chequeos que ya existían y agrega los que faltaban: sistema de razonamiento (con énfasis: reglas, cambios y respuestas guardadas), integridad, deuda del registro de fuentes, coherencia entre repo, Pregúntale a Mu y el portal, rutinas, examen de búsqueda frente a la línea base, calidad de respuesta (valoraciones, Criterio, cola de Trinidad), señales y patrones, riesgo de errores humanos o de la IA, y la medición del Chacal. Entrega reporte de salud, amenazas y sugerencias junto con `/chacal` | **Solo lee:** no corrige nada y deshace lo que los chequeos escriben al correr; cada corrección espera el sí del usuario. `python research/grafo/elsanto.py --db <dir> --corpus-vivo <json> --pagina-viva <html> --rutinas <json>` (todo opcional; sin datos vivos, esas áreas salen en gris) |
| `.claude/skills/mu/` · `research/grafo/mu.py` → `mu.html` | Skill `/mu`: panel **brutalista** (HTML autocontenido, SVG sin JS) con indicadores y gráficos de salud, madurez, riqueza, evolución y peso por node | `python research/grafo/mu.py`; titulares = cifras crudas de `METRICAS.md`; no edita nodes/ledger. 🎨 **Identidad de marca de Mu** (2026-10-03): `.claude/skills/mu/IDENTIDAD.md` + `mu-base.css` — **toda pieza que se pida de Mu usa ese estilo** (blanco cálido/negro carbón + naranja solo de alerta, logo MU en Impact, títulos y lectura en sans moderna, mono para datos, esquinas rectas, reglas finas: 3px entre secciones, 1px en cajas; menos industrial desde el 2026-12-24 por decisión del usuario). Guía de uso: `research/grafo/mu_guia.html`. 💬 **Pregúntale a Mu** (artefacto privado https://claude.ai/artifact/3564MJATLFeuP7soFwpPSm): `research/grafo/preguntar/index.html` + `build_corpus.py` (regenerar `mu-corpus.json` y republicar cuando cambien nodes o ledger). El corpus lleva también las relaciones del grafo semántico; la búsqueda (2026-10-12) elige primero los nodos que tratan la pregunta, descarta lo que queda lejos del mejor fragmento, resta peso a palabras genéricas ("relevante", "mejor") y omite secciones de índice (Conexiones, Bitácora). El Criterio y las mentes ya no escriben un borrador oculto. **Pensar en dos pasos (2026-10-25):** cada respuesta primero pide un plan en JSON en el nivel de más razonamiento (`PLANIFICAR`: tipo de pregunta, criterio, afirmaciones con fuente y alcance, choques, hilo, descartes, conclusión, implicación) que no se muestra; `planTexto()` lo valida (descarta códigos F-n inexistentes) y la segunda llamada lo redacta (regla 11). Si el plan falla, responde en un paso como antes. El examen lo prueba con `examen.py armar --planes`. **Juicio acumulado (2026-10-27):** en preguntas de prioridad, decisión o comparación (`EVALUATIVA`), la búsqueda agrega siempre hasta 2 secciones de síntesis, escala de madurez o criterio y hasta 3 lecciones del equipo (El Lobo), que el plan usa para fijar el criterio. Capacidades `sample`, `db`, `user`: lleva el **backlog de temas**, el protocolo de temas sin cobertura y el **instrumento de impacto** "¿Te sirvió?" (ver secciones abajo) |
| `.claude/skills/criterio/` · `.claude/agents/criterio.md` · `research/grafo/criterio.py` | Skill `/criterio`: el **Criterio de Mu** — razona la pregunta contra fuentes y conocimiento, contrasta la primera respuesta y **agrega al final 1-2 párrafos con la respuesta más directa que se sostiene** (y el camino para saber lo que falta). Una balanza con reglas fijas (`criterio.py`) da el nivel de respaldo (🟢 firme · 🟡 parcial · 🟠 solo heurística · 🔴 sin base) y la **relevancia** de cada fuente para la pregunta (directa · cercana · lejana), y detecta códigos F-n inventados y afirmaciones sin fuente; el análisis es interno y no se muestra | **Siempre**, después de cada respuesta de Mu (a diferencia de las mentes). El nivel es un **techo**: el texto puede bajarlo, nunca subirlo. Sin base → "Mu no tiene una respuesta para esto todavía". En "Pregúntale a Mu" corre solo (bloque ⚖️ CRITERIO) y guarda `criterio` en la consulta |
| `.claude/skills/mentes/` · `.claude/agents/{mago,papisa}.md` · `research/grafo/{mago,papisa}.py` | Skill `/mentes`: **mentes arquetípicas** (subagentes con el estilo de un arcano mayor del tarot) que releen una respuesta ya dada. Activas: **El Mago** (conexiones ocultas → hecho del ledger o intuición declarada; caza el truco; cierra con un primer gesto) y **La Papisa** (lo que la respuesta calló: sabido y no dicho, sabido a medias, no sabido; cierra con la pregunta que no se hizo) | **Opcional y posterior:** solo tras una primera respuesta y a pedido del usuario; nunca por defecto ni ofrecida proactivamente. `mago.py` pone la mesa (puentes, entidades puente, tensiones, cadenas inferidas); `papisa.py` abre el libro y el velo (fuentes no citadas, hipótesis vivas, disputas, lecturas a medias, backlog). Solo stdlib; solo leen. En "Pregúntale a Mu", fila opcional **Otras miradas** (Mago y Papisa) bajo cada respuesta. Redacción: `REDACCION.md` |
| `.claude/skills/razonar-mu/` | Skill `/razonar-mu`: método de razonamiento de Mu (responder solo con evidencia guardada, citar `F-n`, marcar disputas y huecos) | Mismas reglas que la página "Pregúntale a Mu"; ejecutado desde Claude Code sobre el repo |
| `.claude/skills/sintetizar/` | Skill `/sintetizar`: sintetiza una transcripción con rigor (dicho vs. inferido vs. hipótesis) y la deja en un **documento privado** de Claude Docs | Repo público: nunca guarda transcripciones ni síntesis en el repo ni en el ledger; cruzar con el cerebro es un paso aparte (`/razonar-mu`) |
| `.claude/skills/grafo/` | Skill `/grafo`: regenera y explica `research/grafo/ESTADO.md` y conduce el barrido semántico del códice por lotes | Reporta fallas de integridad sin maquillar |
| `.claude/skills/monolito/` | Skill `/monolito`: presentaciones **brutalistas low-fi** (fondo casi negro, texto violeta, Archivo Black + Space Mono, reglas gruesas) que argumentan como manifiesto o propuesta: hilo en partes con puentes, redacción de experto, evidencia citada y láminas con **figura central** (triángulo para 3 ideas, cuadrado para 4, círculo para ciclos, rombo para un concepto general sobre sus partes) y anexo de referencias | Se publica con el tipo de Artifact «Slides»; `scripts/figuras.py` genera las figuras con sus etiquetas posicionadas (solo stdlib); plantillas en `references/layouts.md`, arco narrativo en `references/narrativa.md`. Ejemplo de referencia: deck «El diseño conductual ha muerto. Larga vida al diseño conductual.». No reemplaza a `presentaciones-rimac` / `rimac-slides` (marca Rimac) ni a la identidad de Mu |
| `.claude/skills/cronista/` · `codice/` · `seeker/` · `gossiper/` · `marketer/` · `trinidad/` · `beholder/` (v2) · `beholder-beta/` · `presentaciones-rimac/` · `rimac-slides/` · `actualizar/` · `contexto-peruano/` · `many-brains/` | Otras skills del proyecto | Fuentes (registrar / consultar), investigación (empírica/teórica, social, de negocio, o las tres a la vez), tablero Jira, decks Rimac (HTML + on-brand), publicar a main, data pública peruana (INEI/SBS/BCRP), organización de conocimiento |
| `.github/workflows/` | Action programado (reporte quincenal desatendido) | — |
| `.claude-plugin/marketplace.json` · `plugin.json` | Marketplace personal de plugins | Expone `.claude/skills/` como plugin instalable en cualquier máquina/cuenta — ver sección abajo |

## Base de conocimiento (codex)

## 📊 Datos clave — seguros (Perú vs. Mundo)

- **Penetración:** Perú ~**2.0-2.1%** del PBI (SBS: 2,06% a set-2025; est. 2,01% al 2T 2026) · LatAm 3.2% · Chile 4.6%. CAGR ~12% proyectado (2026-2031) ⚠️ **a revisar**: una nota de prensa reporta primas del 1S 2026 con solo +1,1% (F-506; corroborada por 2ª búsqueda el 2026-10-03, falta la tabla oficial de la SBS); Rímac utilidad −40% en el 2T 2026 (F-504).
- **Confianza:** **25%** confía, pero solo **4%** plenamente; **48% desconfía** (SBS 2023, 1.223 jefes de hogar de 5 regiones, no nacional; F-1). Causa #1 de desconfianza: **no cumplen el servicio ofrecido** (47%); la falta de información pesa entre los indecisos. El 14% atribuido a Ipsos (F-1128, cita de un ejecutivo en prensa) no tiene estudio original. Verificado 2026-12-08.
  Global cross-industria ~39%. El **broker eleva la confianza** (intermediación).
- **Tenencia:** ~**4/10** tiene/tuvo seguro en 2 años. SOAT conocido por **94%**.
- **Desastres naturales:** solo ~**3.3% de hogares** asegurados, en país altamente sísmico.
- **Brecha de protección global:** ~**US$1.8 billones** para 2022 (Swiss Re 2023, F-1062; US$1,83 billones en el Resilience Index 2024, F-1063); 60% de pérdidas por catástrofe (2024) sin asegurar.
- **Barreras:** precio, desconfianza, baja educación financiera, **sesgos** (present bias, inercia).

## 🧑‍🤝‍🧑 Personas sintéticas — parámetros del generador

- **Matriz legible:** `research/personas/generador/matriz_usuarios_sinteticos.md`
- **Esquema (machine-readable):** `research/personas/generador/synthetic_user_schema.json`
- **Generador:** `research/personas/generador/generate_synthetic_users.py` (solo stdlib)
  - Uso: `python research/personas/generador/generate_synthetic_users.py --n 1000 --out usuarios.csv --seed 42`
  - `--joint fitted.csv` siembra las variables base desde una conjunta ENAHO/IPF (preserva correlaciones).
  - **Semilla estándar: `--seed 42`.** Úsala siempre que se generen usuarios sintéticos (ejemplos,
    pruebas, exploración), salvo que el usuario pida explícitamente otra semilla o pida variedad/
    aleatoriedad real (ahí sí, omitir `--seed`). Mantiene los ejemplos reproducibles y comparables
    entre sesiones.
- **Calibración con dato real:** `enaho_loader.py` (ENAHO → conjunta ponderada) → `ipf.py` (raking a
  marginales objetivo) → generador `--joint` → `validate.py` (mide si calibrar mejoró). Guía en
  `research/personas/datos_enaho/README.md`.
- **Validación:** `research/personas/generador/validate.py` — marginales+tolerancia, asociaciones
  (monotonía + Cramér's V), IC bootstrap, estabilidad (varianza vs n) y `--check` para CI.
- **Datasets de ejemplo:** `research/personas/datasets/` (ejemplo 200, muestra 22, grupo NSE A).
- **Lámina explicativa:** `research/personas/laminas/` (script `build_lamina_detalle.py` + PNG)
- **Apps web:** `research/personas/apps/reglas/` (explorador por reglas, autocontenido) y
  `research/personas/apps/llm/` (preguntas libres con Claude vía API).
- Variables (27, esquema v1.5): generación (por región), edad, género, región, NSE (por región,
  APEIM 2025 F-1204), **composición del hogar**, educación financiera (por NSE), sesgo del presente (por NSE),
  canal (por generación), **experiencia previa de siniestro** (F-1), situación laboral (NSE+región),
  cobertura previsional, tenencia de vehículo (región+NSE), tenencia de vivienda, acceso digital (logit
  ordenado estocástico), bancarizado, trabajo en plataforma digital, enfermedad crónica (INEI 3T 2024 F-1205),
  exposición sísmica, exposición a inundación/El Niño (F-772), apertura a datos/IA, confianza (canal +
  experiencia de siniestro + educación + NSE), disposición a compartir datos para pricing, tenencia de seguro,
  seguro de desastres, WTP ratio, propensión a microseguro (logit ordenado estocástico). Incluye
  `incertidumbre_parametros`, soporte ENAHO Módulo 400 + `--benchmark`, reglas heurísticas probabilísticas con
  origen en `simulate_rules.py` y entrevistas independientes en paralelo en `apps/llm/app.py`.
- Marginales validadas (v1.5, n=20 000, semilla 42): any-insurance 0.387, desconfía 0.484, desastres 0.032,
  bancarizado 0.587, sin cobertura previsional 0.608, comparte datos pricing (alta) 0.146,
  trabajo en plataforma digital 0.072, propensión microseguro (alta) 0.342, inundación (alta) 0.572,
  Lima NSE A/B 0.209, crónica 60+ 0.793.
- **v1.3 (2026-07-06):** `disposicion_compartir_datos_pricing` separa la confianza *abstracta*
  en IA de la disposición *conductual* real a compartir datos para UBI/pricing con IA — brecha
  actitud-conducta calibrada con hallazgos de `/trinidad` sobre modelos de seguros rentables
  (telemática, seguros paramétricos, riesgo reputacional de IA no transparente en claims). Ver
  `research/personas/generador/matriz_usuarios_sinteticos.md` §3.
- **v1.3 (2026-07-19):** `trabajo_plataforma_digital` y `propension_microseguro` — únicas
  propuestas de prioridad Alta del reporte 2026-08-05, incorporadas por el mecanismo de
  **incorporación automática**: las propuestas de prioridad Alta de cada reporte quincenal
  (`research/updates/`) se aplican solas al esquema/generador y se re-validan con
  `validate.py --check`; si no pasa, se revierte y la variable queda pendiente. En `/cerrajero`
  (a demanda) el cambio va a la rama de trabajo actual; en el ciclo **desatendido** (GitHub
  Action) va a un **PR aparte** (`lapuerta/alta-auto-AAAA-MM-DD` contra main) para revisión
  humana antes de mergear — nunca se pushea directo a main. ⚠️ Esto describe cómo operaba
  `/cerrajero` **hasta 2026-07-22**; desde 2026-07-23 la versión a demanda ya no aplica Alta
  sola — ver mecanismo nuevo (barrido de literatura verde) más abajo y en
  `.claude/skills/cerrajero/`. El ciclo desatendido (GitHub Action) sigue igual que aquí.

### 📌 Familia de skills de investigación (`seeker` / `gossiper` / `marketer`)
Tres skills comparten el mismo mecanismo de ancho de banda de búsqueda (tipologización
previa → búsquedas paralelas con expansión de términos → ampliación por snowballing y
rastreo por autor/fuente → clasificación de fuentes → chequeo de eco de cita → tabla
resumen → búsqueda adversarial de contraevidencia antes de cerrar el veredicto), pero
cada uno cubre un registro distinto de evidencia:

- **`/seeker`** (`.claude/skills/seeker/`): registro empírico + teórico/crítico. Rigor
  académico y metodológico (papers, meta-análisis, teoría).
- **`/gossip`** (`.claude/skills/gossiper/`): registro social/mediático — X/Twitter,
  Reddit, foros, TikTok, comentarios de noticias. La validez se mide en **frecuencia de
  cobertura** y **validación social** (comentarios que confirman/desmienten), no en rigor
  académico.
- **`/marketer`** (`.claude/skills/marketer/`): registro de negocio — benchmarks de
  startups nacientes o empresas consolidadas. La validez se mide en **resultados
  publicados y verificables** (ROI, market share, filings, rondas de financiamiento).

Los tres califican sus fuentes con la misma rúbrica A-E de `cronista`. **Desde el 2026-12-25 (regla del usuario) al
ledger (`research/fuentes/codice.md`, `/codice`) solo entra lo riguroso (A, B o C)**; lo que sería D o E (prensa,
blogs, redes, foros) va al archivo social (`research/fuentes/archivo_social.md`, `/social`). `gossiper` llena sobre
todo el archivo social; `marketer`, sobre todo el códice (filings, informes de mercado).

- **`/trinidad`** (`.claude/skills/trinidad/`): orquesta a los tres a la vez sobre el
  mismo tema — los corre en paralelo, mantiene sus criterios de validez separados (no
  mezcla rigor académico con tracción social ni con evidencia de negocio) y consolida
  todo en un reporte único de 360°, registrando también en `cronista`.
- **Trinidad como función de Mu (2026-12-09, pedido del usuario).** Si el Criterio de una respuesta de Mu no alcanza
  respaldo suficiente, Mu llama a Trinidad. La regla fija es `research/grafo/escalar.py`: **obligatoria** con "sin
  base", "solo heurística" o sin ninguna fuente citada; **sugerida** con respaldo parcial y flojo (fuentes de otro
  contexto, ninguna directa o mayoría débiles). En `/pregunta` la obligatoria corre sola; en la página, la sección
  "03 · Trinidad" deja el pedido en la colección `investigar` del artefacto, que se procesa con `/trinidad cola`. **La cola nunca se investiga sin autorización del usuario, y la autorización es un
  checklist:** en la página ("Pendientes de investigar o leer", antes "Cola de Trinidad", solo para el dueño; desde el 2026-12-25 junta también los pedidos del botón LEER, con casillas y "Ejecutar marcados", y "Respuestas pendientes de valorar" muestra solo las de los últimos 7 días), con **`/babilonia`** desde Claude Code
  (`.claude/skills/babilonia/`) o en la rutina de los lunes (AskUserQuestion con casillas). Solo se investiga lo marcado.
- **Archivo social: prensa y redes (`/social`; regla del usuario, 2026-12-25: "necesito que crees otro repositorio
  como el códice pero que se llame archivo social prensa y redes, evocable con comando /social. Ahí deberán ir las
  noticias y hallazgos en redes sociales como reddit, foros, etc. A ese archivo deberán ir los datos en espacios
  sociales o de noticias que obtengas usando trinidad").** Vive en el mismo repo, al lado del códice:
  `research/fuentes/archivo_social.md`, con `python research/grafo/archivo_social.py agregar|listar|recientes|check|html`.
  Absorbe el registro social del 2026-12-09 sin perder nada: las señales sociales siguen siendo `S-n` (escala 🔥 🌡️ 💬
  🧊, validación) y la prensa entra como `N-n` (medio, quién, titular, fecha de publicación, qué dice, cita literal,
  enlace, tema, nodo). `registro_social.py` quedó como reenvío al script nuevo. **Al códice solo entra lo riguroso (A, B
  o C)**: prensa, blogs, redes, foros y reseñas van aquí, vengan de Trinidad, `gossiper`, `marketer`, Black Horse o El
  Lobo. Nada del archivo social es respaldo en el Criterio. Las fichas D y E registradas en el códice antes del
  2026-12-25 se quedan donde están (los nodos las citan); `archivo_social.py check` avisa si después de F-1532 entra al
  códice una ficha no rigurosa. Vista en el portal: `social.html` (https://rumipyramid.github.io/Machine_Learning/social.html).

### 📌 Skill: `codice` (consulta del ledger de fuentes)
`cronista` **registra** fuentes en `research/fuentes/codice.md`; el skill `/codice`
(`.claude/skills/codice/`) **muestra y responde consultas** sobre lo ya registrado —
buscar por ID (`F-n`), autor, tema/node o nivel de rigurosidad A-E. No reemplaza a
`cronista` (que sigue disparándose automáticamente para registrar evidencia nueva), es
el punto de invocación explícito para leer el códice en vez de escribirlo.

### 📌 Mantenimiento del hub de conocimiento (Many Brains, `research/`)

`research/` usa un `alma.md` en su raíz como índice vivo de todo el conocimiento de
investigación (seguros, salud, Perú) — **no** cubre `research/personas/` (subsistema del
generador de personas sintéticas) ni `research/updates/` (reportes quincenales), que ya
tienen su propia estructura documentada arriba. Léelo (`research/alma.md`) al inicio de
cualquier sesión que investigue o cite conocimiento del proyecto: es tu mapa de qué node
es la fuente de verdad de cada tema, cuándo se actualizó y qué se relaciona con qué.

El flujo es generativo: las investigaciones cristalizan en **nodes** temáticos (`.md`
planos en `research/_nodes/`, uno por tema, kebab-case), y de esos nodes se derivan
**outputs** (presentaciones, informes) en `research/_outputs/`. Como `_nodes/` es plano,
la navegación no la dan carpetas: la dan `alma.md` y la sección `## Conexiones`
(wikilinks `[[...]]`, recíprocos) de cada node. Mantén esto vivo sin que el usuario lo
pida:

1. **Una fuente de verdad por tema.** No dupliques contenido entre nodes; si ya existe un
   node del tema, amplíalo en vez de crear uno nuevo.
2. **`/seeker` y `/trinidad` escriben directo a `_nodes/`, no solo responden en el chat.**
   Al terminar una investigación con hallazgos que valga la pena retener, créala o
   ampliala como node (proponlo si no está claro que el usuario lo quiere guardado), cita
   las fuentes por ID (`F-n`) del ledger de `cronista` (`research/fuentes/codice.md`,
   consultable con `/codice` — no se movió a `_nodes/`), y cierra con `## Conexiones`
   recíprocas a los nodes relacionados.
3. **Versionado solo por cambio estructural** (premisa, modelo, alcance); lo incremental
   solo actualiza la fecha de cabecera del node.
4. **Actualiza `alma.md`** al crear, mover o modificar un node: fila en "Nodes vigentes",
   fecha, versión. Marca `requiere refresh` cualquier output que dependa de un node que
   cambió.
5. **Nunca borres nodes existentes.** Si un node queda obsoleto, dilo y pregunta antes de
   tocarlo.

### 📌 Protocolo de backlog de temas (preguntas a Mu)
Cada pregunta que se le hace a Mu alimenta un **backlog de temas** (regla del usuario, 2026-10-04):

- **Dónde vive:** base de datos del artefacto "Pregúntale a Mu" (https://claude.ai/artifact/3564MJATLFeuP7soFwpPSm):
  colección `consultas` (una entrada por pregunta: `q`, `tema_id`, `tema`, `cubierto` si/parcial/no, `node`,
  `fuentes_citadas`, `at`, `quien`) y colección `temas` (`tema`, `creado`, `protocolo`, `protocolo_fecha`,
  `protocolo_consultas`, `avisado`, `avisado_fecha`). Foto legible en `research/garaje/backlog_temas.md`.
- **Clasificación:** tras cada respuesta, una llamada rápida asigna el tema (reutiliza el `tema_id` si ya existe) y la
  cobertura; regla fija: si la respuesta no cita ninguna fuente del ledger, cuenta como **sin cobertura**.
- **Protocolo:** un tema con **más de 3 consultas sin cobertura** se marca `protocolo: true` (alerta naranja en la página)
  y la rutina semanal "Protocolo de temas e impacto de Mu" (lunes 8:54 Lima, trigger `trig_01A1iWxo1HNptWpthvm5hapP`; usa `research/grafo/revision_semanal.py` para ver qué cambió y regenerar el backlog, y manda un resumen de una línea cada 4 semanas aunque no haya novedades) le avisa al
  usuario que debe explorarse como conocimiento nuevo, marca `avisado` y regenera el backlog del repo.
- **Preguntas hechas en una sesión de Claude Code** (no en el artefacto): si la pregunta va dirigida a Mu o a lo que
  sabe el cerebro, regístrala igual con `ArtifactData` `set` en `consultas` (doc_id nuevo, mismo esquema), reutilizando
  el `tema_id` existente si lo hay; si con eso un tema supera el umbral, actualiza `temas` y avísale al usuario en el acto.

### 📌 Instrumento de impacto (nivel N7 de Mu)
Desde 2026-10-04 el impacto de Mu fuera del repo se mide (antes N7 era inalcanzable por falta de instrumento):

- **En el artefacto:** debajo de cada respuesta, "¿Te sirvió?" (sí, decidí o hice algo · útil, sin decisión · no me
  sirvió); si hubo decisión se anota qué y dónde. Va a la colección `usos` (doc_id = id de la consulta: `consulta_id`,
  `tema_id`, `node`, `fuentes`, `valor` decision/util/no_util, `decision`, `donde`, `at`, `quien`). Panel "IMPACTO MEDIDO"
  en la página.
- **Ficha de feedback (v3, 2026-12-11):** debajo de cada respuesta, "¿Qué tal esta respuesta?" pide lo que un lector
  puede juzgar sin verificar fuentes: ¿te sirve? (obligatoria, alimenta `valor`), ¿entiendes qué responde?, ¿el
  razonamiento te hace sentido?, qué saltos de inferencia ve (concluye de más, aplica a Perú o seguros algo de otro
  contexto, trata como causa lo que solo va junto, la recomendación no sale de lo explicado, se contradice), otros
  problemas, hasta 5 frases marcadas y "¿qué esperabas?". **Un solo feedback por respuesta**: tras enviarlo, la ficha
  queda cerrada (`usos` con doc_id = id de la consulta; si ya existe, no se sobrescribe). Cada consulta guarda la
  respuesta de Mu, y "Valora tus respuestas pendientes" muestra las 3 más recientes sin feedback con la misma ficha
  (los editores ven las de todos) para valorarlas en desfase. Guarda además el nivel del Criterio y los nodos buscados
  (`v: 3`; la v2 con correcta/clara/fallas se sigue leyendo). Sin permiso de escritura, la ficha va como comentario que
  empieza con "Feedback a Mu". `python research/grafo/feedback.py resumen|propuestas|aplicar` convierte el feedback en
  propuestas (revisar fichas, revisar razonamiento, pregunta nueva al examen). **Regla del usuario: nada del feedback
  cambia a Mu sin su aprobación en checklist** (rutina de los lunes, paso 5 bis); las decisiones quedan en
  `research/garaje/feedback_decisiones.jsonl` (solo claves) y el resumen en `research/garaje/feedback_mu.md` (solo conteos).
- **Fuera del artefacto:** si el usuario cuenta en una sesión que usó a Mu para decidir algo (reunión, propuesta,
  producto), agrégalo como una línea JSON en `research/grafo/impacto_manual.jsonl` (`fecha`, `decision`, `donde`, `node`,
  `fuentes`, `evidencia`).
- **Foto en el repo:** `python research/grafo/impacto.py --db <dir exportado con ArtifactData list out_dir>` →
  `research/grafo/impacto.json` (solo conteos, nunca ids de personas) → lo leen `/mu` (N7) y `ESTADO.md` (M8). **Se pone
  al día solo en cada guardado de Black Horse (cada 2 días; pedido del usuario, 2026-12-27: "Sí, actualízalo"):** la
  sesión fija exporta también `usos` y `black_horse.py temas --db` corre `impacto.py --db`; el push a `main` reconstruye
  el panel. Si la exportación no trae `usos` o `consultas`, `impacto.py` no toca la foto anterior (antes la dejaba en
  cero). Antes de esto, la última foto de la base era del 2026-12-21. Criterios N7 en `niveles.json`: ≥30 preguntas reales, ≥2 personas, ≥10 valoradas, ≥60% útiles,
  ≥3 decisiones. Las decisiones son **autodeclaradas**: prueban uso, no que la decisión fuera buena.

### 📌 Skill: `lapuerta` (usuarios sintéticos de seguros)
Generador + simulador de usuarios sintéticos empaquetado como **skill compartible** (autocontenido).

- **Invocación:** `/lapuerta`
- **Ubicación:** `.claude/skills/lapuerta/`
- **Contenido:** `SKILL.md` (es) + `SKILL.en.md` (en) + `scripts/generate_synthetic_users.py`
  + `scripts/simulate_rules.py` + `scripts/synthetic_user_schema.json`
  + `references/matriz_usuarios_sinteticos.md`.
- **Uso:** generar/consultar perfiles sintéticos de asegurados peruanos y simular respuestas
  (por reglas o con LLM). Para compartir, copiar la carpeta a `.claude/skills/` (proyecto)
  o `~/.claude/skills/` (personal).

### 📌 Reportes quincenales (fortalecimiento del modelo)
Investigación recurrente (cada ~15 días) que busca evidencia nueva y propone cómo incorporar
variables al modelo `lapuerta`.

- **A demanda:** skill `/cerrajero` (`.claude/skills/cerrajero/`) — desde 2026-07-23 **ya no
  busca evidencia nueva en la web**: barre en grupos de 5, con memoria persistente
  (`research/updates/cerrajero_barrido_estado.json`), la literatura de rigor 🟢A que otras
  investigaciones del proyecto ya registraron en `research/fuentes/codice.md`, evalúa si
  implica una variable/recalibración para `lapuerta`, y **siempre pregunta al usuario** antes
  de aplicar — nunca aplica solo, ni la prioridad Alta. No necesita API key.
- **Automatización (desatendida):** GitHub Action `.github/workflows/fortalecimiento-modelo.yml`
  (cron días 1 y 16) ejecuta `research/updates/generate_report.py` (API de Claude + búsqueda
  web) — **este mecanismo no cambió**: sigue buscando evidencia nueva (no relee el códice) y
  sigue aplicando sola la prioridad Alta (con PR aparte para revisión). Las dos versiones de
  "fortalecimiento del modelo" divergen deliberadamente en mecanismo desde 2026-07-23.
- **Requisitos:** secreto `ANTHROPIC_API_KEY` en el repo + Actions habilitado. El `schedule` solo
  corre desde la rama por defecto (mergear allí para activarlo); se puede probar con "Run workflow".
- **Índice de reportes (auto-actualizado):**
<!-- LAPUERTA_REPORTS_START -->
- 2026-08-05 — `research/updates/2026-08-05_fortalecimiento_modelo.md`
- 2026-07-21 — `research/updates/2026-07-21_fortalecimiento_modelo.md`
- 2026-07-06 — `research/updates/2026-07-06_fortalecimiento_modelo.md`
- 2026-06-21 — `research/updates/2026-06-21_fortalecimiento_modelo.md`
<!-- LAPUERTA_REPORTS_END -->

### 📌 Proceso diario: opinión de negocio de "El Lobo"
Proceso automatizado (fuera de `.claude/skills/`, disparado por una tarea programada a nivel de cuenta, no por un cron
de este repo) que cada día mantiene `research/lobo/opinion_experto.md`. Cada corrida es una sesión nueva sin memoria:
esta regla manda sobre el prompt externo si difieren. **Rediseño del 2026-12-05 (pedido del usuario):** El Lobo debe
poder equivocarse y corregirse, no solo acumular. Prompt vigente para pegar en la tarea: `research/lobo/PROMPT_RUTINA.md`
(el antiguo apuntaba a `registro_fuentes.md`, que no existe: el ledger es `research/fuentes/codice.md`).

1. **`python research/lobo/lobo.py estado`** primero: dice si el ledger cambió desde la última corrida (foto en
   `research/lobo/ultimo_ledger.json`), qué predicciones vencieron y cuántos pendientes para `cronista` siguen abiertos.
   **Las tesis solo se revisan si el ledger cambió.**
2. **Reto diario** (`lobo.py reto`): una tesis por día, buscando a propósito evidencia en contra (ledger primero, web
   después). Resultado en `research/lobo/retos.md`; si cae, la confianza baja o la tesis se reformula. Las fuentes
   nuevas se registran en el ledger con el formato de `cronista`.
3. **Predicciones** (`research/lobo/predicciones.md`): con probabilidad (10%-90%), fecha de vencimiento y forma de
   verificación. Se resuelven al vencer (acertó, falló o anulada); nunca se editan abiertas. `estado` calcula la
   calibración (Brier). Todo reto que cambie una tesis deja al menos una predicción.
4. **Lectura diaria de 3 fuentes** (`lobo.py sorteo`): una que sostiene una tesis de confianza media o baja, una de un
   tema del backlog de Mu con cobertura parcial o nula, y una al azar por rigor (agotar 🟢A, luego 🔵B, 🟡C, 🟠D, 🔴E;
   reiniciar al agotar). El conteo es por emoji: hasta el 2026-12-04 no veía las fichas «🟢 A» con espacio y dio el nivel
   A por agotado con 65 pendientes. Antes de buscar en la web, mirar `research/fuentes/textos/`.
5. **Cada lectura es un caso** al final de `research/lobo/intuiciones_casos.md`, con `- **Heurística madre:** N` y
   `- **Lectura:** completa|débil`. Una lectura por búsqueda, resumen, fichas o prensa es **débil** y el caso queda
   provisional (al 2026-12-05: 357 de 360 casos débiles, ninguno completo). Los casos alimentan las **24 heurísticas
   madre** (`research/lobo/madres.json`); la sección "🧠 Intuición acumulada" de `opinion_experto.md` se regenera con
   `lobo.py madres` y no se edita a mano. Una madre es *firme* con al menos dos casos de lectura completa. Si un caso no
   cabe en ninguna madre, se propone una nueva en vez de forzarlo. `fuentes_leidas_lobo.md` sigue siendo el registro
   de lo leído.
6. **Pendientes para `cronista`** (DOI, autor, réplica o cifra que la ficha no recoge) van como fila `abierto` en
   `research/lobo/pendientes_cronista.md`, nunca en la Bitácora; El Lobo no corrige el ledger. Los consume la revisión
   profunda de `cronista`.
7. **Bitácora corta:** una línea (tres como máximo) por corrida en los últimos ~30 días; lo más viejo, un resumen
   mensual de cinco líneas como máximo.
8. Al final, `lobo.py cerrar` (foto del ledger), commit «Lobo: refinamiento diario de opinión (YYYY-MM-DD)» y push a
   `main`, sin pull request.

**El Lobo alimenta a Mu (regla del usuario, 2026-12-11: "quisiera que el lobo vaya alimentando Mu").** Cada corrida deja
algo en Mu, con `lobo.py` y registro en `research/lobo/aportes_mu.md`:
- **Lecturas que apuntan a los huecos de Mu:** el sorteo prioriza fichas A-B que los nodos ya citan pero de las que solo
  hay ficha o fragmento, y fuentes de Perú o seguros. `lobo.py leida F-n resumen|completa` sube la lectura en
  `fichas_meta.json` (solo hacia arriba), y con eso el Criterio puede dar más respuestas por firmes.
- **Hallazgos a los nodos:** `lobo.py aporte F-n <nodo> "…"` agrega una frase a la sección "🐺 Aportes de El Lobo" del
  nodo, con rigor y nivel de lectura. Solo con resumen oficial o texto completo, ficha vigente, máximo 3 por día;
  actualiza la fecha del nodo y su fila en `alma.md`. Mu la busca como cualquier otra sección.
- **Avisos de cita cerrados:** 2 por corrida (`lobo.py pendientes`), dentro de la excepción permanente (autor, año,
  revista, volumen, DOI verificados contra el resumen oficial, anotados con `lobo.py cita`). Lo demás queda como
  `requiere autorización`.
- **Vigencia tras un reto:** `lobo.py vigencia` marca una ficha como reemplazada o como cifra que no debe usarse. Solo
  puede bajar el respaldo. **Cuenta desde el primer día** (decisión del usuario, 2026-12-11: "Que cuente ya"): el
  Criterio deja de usar la ficha como respaldo en cuanto se marca. Queda *por confirmar*: la revisión semanal de los
  lunes las lista en su checklist para que el usuario las confirme o las revierta.
- **Guardia:** `lobo.py guardia` corre la búsqueda del examen sin navegador y sin dejar rastro en su historial; si Mu
  encuentra peor que en la última corrida registrada, se deshacen los aportes a nodos del día. Los aportes nunca tocan
  el calificador ni las preguntas del examen (`congelado.py`).

Mu lee a El Lobo: `build_corpus.py` lleva las tesis y las heurísticas madre con sus casos, y "Pregúntale a Mu" entrega
cada lección con su caso más cercano a la pregunta (marcado como provisional si se leyó solo por resumen).

### 📌 Black Horse: señales sobre lo más consultado en Mu
Regla del usuario (2026-12-12): "Crea otra capacidad llamada black horse que cada 2 días busque señales sobre los
principales temas consultados en mu". El Lobo sigue igual; Black Horse es aparte. Lo dispara una tarea programada de
la cuenta cada 2 días con `research/black_horse/PROMPT_RUTINA.md`; esta sección manda si difieren.

- **Temas:** `black_horse.py temas --db <dir>` ordena los temas de la base del artefacto "Pregúntale a Mu" (colección
  `consultas`) por número de consultas, y las de los últimos 60 días pesan doble. Sin la base, usa la foto
  `research/garaje/backlog_temas.md`. Al repo solo van conteos y nombres de tema, nunca las preguntas. Si la exportación trae también `usos`, `temas` pone al día `research/grafo/impacto.json` (panel de salud, N7).
- **Rotación por todo el backlog (pedido del usuario, 2026-12-26: "que black horse busque señales a partir del
  backlog de temas que se le pregunta a mu dándole prioridad a los más consultados"):** `temas.json` guarda todos los
  temas del backlog (ninguno sale: el que ya estaba y no aparece se conserva con sus conteos). Cada tema tiene un
  intervalo ideal entre búsquedas, 2 × (puntaje del más consultado / su puntaje)^0,75 días, entre 2 y 30 (puntaje =
  consultas + consultas de los últimos 60 días). Cada corrida, `turno` toma los 4 temas más atrasados frente a su
  intervalo (un tema nunca buscado va primero). **Solo entran a la rotación los temas con 3 consultas o más** (regla del
  usuario, 2026-12-26: "Pongamos un umbral de mínimo 3 consultas sobre el tema para que black horse busque"); los demás
  siguen en `temas.json` sin intervalo y entran solos al llegar a 3. Con los datos del 2026-12-26 quedan 9 temas: los
  más consultados se buscan cada 2 o 3 días y los de 3 consultas cada ~10; `turno --simular 120` lo muestra. La sesión que guarda cada entrega
  regenera `temas.json` desde la base de Pregúntale a Mu, así que la rutina siempre lee una lista de hace 2 días o
  menos; `turno` avisa si tiene más de 7. Si un tema no tiene nodo en las consultas, el nodo sale por palabras y el
  turno pide confirmarlo.
- **Temas fuera del core que se vuelven recurrentes (pedido del usuario, 2026-12-26: "si algún tema que está por fuera
  de esos parámetros es muy recurrente en las consultas, en el backlog de temas, debemos evaluar sumarlo también al
  core de temáticas de Mu"):** `research/black_horse/core.json` define la identidad de Mu (diseño, conducta, seguros)
  por nodos y palabras. `temas` marca cada tema como del core, candidato, en observación o fuera. **Candidato al core:**
  un tema de fuera con 3 consultas o más que además está entre los 5 temas con más puntaje del backlog o tiene 3
  consultas o más en los últimos 60 días; con 2 consultas queda en observación. Cada candidato lleva su evidencia
  (consultas, cobertura de las respuestas, si Mu tiene nodo y cuántas fuentes, qué faltaría). `temas` avisa al guardar
  cuando aparece uno nuevo, y la revisión de feedback de los lunes los lista (`black_horse.py core`). **Sumar al core es
  decisión de Alejandro, caso por caso:** `core --decidir <tema> --como core|lateral|descartado --motivo "…"`, solo con
  su sí. La decisión no cambia la rotación de Black Horse.
- **Qué es una señal:** un hecho publicado en los últimos 60 días, leído en la página misma, nuevo frente al nodo y que
  cambia algo que Mu respondería o una decisión de negocio. Lleva tema, nodo, qué pasó, quién lo dice, fecha, enlace,
  solidez (🏛️ oficial · 📊 con método · 📰 prensa · 💬 social) y qué cambia. Máximo 5 por día. Lo social se registra
  antes en el registro social (`S-n`). Desde el 2026-12-12 lleva además la **cita** literal de la página (toda cifra de
  la señal debe estar en ella o en el enlace), el **efecto** (contradice, actualiza o amplía) y, si contradice o
  actualiza, la frase del nodo que cambia copiada tal cual (`nodo_dice`); `reemplaza` deja vieja una señal anterior.
- **Cómo se guarda:** la rutina no puede escribir en GitHub. Busca y termina con un bloque «Para guardar:» (un JSON
  con `buscados` y `senales`); una sesión fija con acceso al repositorio abre cada enlace, confirma la cita y lo guarda
  con `black_horse.py entrega --json <archivo> --verificada`, que valida todo antes. `turno` avisa si pasaron más de 3
  días sin una corrida guardada.
- **Dónde queda:** `research/black_horse/senales.json` (IDs `B-n`), con vista por tema en `SENALES.md`. Black Horse
  nunca escribe en `research/lobo/`; al registro de fuentes, al archivo social y a los nodos solo llega por la revisión
  semanal y la integración al salir del panel.
- **Revisión semanal de la bóveda de señales (regla del usuario, 2026-12-25: "Tú debes revisar cada semana la bóveda
  de señales y enviar solo los documentos rigurosos al códice"):** `black_horse.py semanal [--json]` propone a dónde va
  cada señal sin destino: **rigurosa** (oficial o con método, o con `rigor` A, B o C fijado) → ficha `F-n` en el
  códice; **prensa** → `N-n` en el archivo social; lo social ya tiene su `S-n`. Quien revisa puede excluir una señal
  esta semana, mandarla al archivo social o fijarle el rigor (`--decision` con `{"excluir", "a_social", "rigor"}`);
  `semanal --aplicar` ejecuta. Una señal vigente puede entrar al códice antes de salir del panel; su línea en el nodo
  llega al salir. La rutina semanal usa `research/black_horse/PROMPT_SEMANAL.md` (revisa y propone, sin escritura) y la
  sesión fija del hilo Black Horse aplica. La primera revisión se aplicó el 2026-12-25 (8 señales al códice, F-1533 a
  F-1540; 4 de prensa al archivo social, N-1 a N-4).
- **Al salir del panel, al códice y a Mu (regla del usuario, 2026-12-25: "Al salir del panel de señales intégralas al
  códice y a mu"; ajustada el mismo día: al códice solo lo riguroso):** cuando una señal vence (60 días) o queda
  reemplazada, `black_horse.py integrar` (lo corre solo `entrega`) la integra. Si ya tiene ficha `F-n` (de la revisión
  semanal), gana su línea en la sección «🐎 Señales integradas» de su nodo (fecha del nodo y de `alma.md` al día). Si
  nadie la ruteó, se rutea con la misma regla: rigurosa → ficha `F-n` en `research/fuentes/codice.md` con sus metadatos
  en `fichas_meta.json` (lectura «fragmento»: se confirmó la cita, no se leyó el documento) y su línea en el nodo;
  prensa → `N-n` en el archivo social, sin ficha ni línea en el nodo. Rigor por solidez: oficial B, con método C, salvo
  `rigor` fijado al verificarla (p. ej. A si es revisado por pares). Queda en el banco con `integrada` y `registro`.
  **No se integran** las retiradas ni las descartadas; lo social no va al códice (queda su `S-n`). Una reemplazada entra marcada `no_usar_como_dato`, sin línea en el nodo, y pasa a «reemplazada por» la ficha
  de la nueva cuando esa se integra. La integración nunca reescribe el texto del nodo: si contradice o actualiza una
  frase que sigue igual, la línea lo señala para que el usuario decida. Si ya tenía `F-n` (como B-14), no se duplica.
  `check` avisa de las que salieron sin integrarse. Pruebas: `prueba_integrar.py`. El marcador `al_codice` queda como
  dato histórico.
- **Cómo llega a Mu:** `build_corpus.py` agrega cada señal vigente como fragmento del nodo que toca, con la sección
  "🐎 Señal reciente B-n". No lleva código `F-n`, así que el Criterio nunca la cuenta como respaldo.
- **Banco de señales (regla del usuario, 2026-12-12: "Las señales no deben desaparecer, deben ir a un banco de
  señales"):** ninguna señal se borra. Cada una tiene un estado: vigente (cuenta para Mu), vencida (cumplió 60 días),
  reemplazada (otra más nueva la dejó vieja, `reemplazada_por`), retirada (la sacó la guardia) o descartada (a mano,
  con motivo). Vigente y vencida se calculan con la fecha; las otras tres se guardan con `estado`, `estado_fecha` y
  `estado_motivo`. Solo cambia si cuenta para las respuestas de Mu: todas siguen consultables por tema con
  `black_horse.py banco [--tema] [--json]` y en `SENALES.md`. `banco()` es el formato para el panel Señales;
  `descartar B-n --motivo` y `restaurar B-n` cambian el estado a mano.
- **Panel «Señales» en Pregúntale a Mu (2026-12-12, pedido del usuario):** `build_corpus.py` lleva además
  `senales` en `mu-corpus.json`: las vigentes (`lista`), las que ya no cuentan (`banco`, de `black_horse.banco()` con
  `estado`, `desde`, `estado_motivo` y `reemplazada_por`) y los 5 temas vigilados con consultas y fecha de búsqueda. La
  página muestra una señal con detalle (qué pasó, quién, fecha, solidez, días que le quedan, qué cambia, nodo, enlace) y
  el banco filtrable por tema, en un panel aparte de las respuestas. Las señales del tema elegido van en un carrusel
  (2026-12-14, vista previa): se pasa de una a otra deslizando con el dedo, con ◀ ▶, con los puntos o con las flechas
  del teclado; primero las vigentes y al final las que ya no cuentan; los días se recalculan en el navegador con la fecha
  de hoy. Las que ya no cuentan salen en un bloque aparte, «Fuera de vigencia», con su estado (reemplazada, vencida,
  retirada por la guardia o descartada); nunca entran al aviso bajo una respuesta. Bajo una respuesta sale un aviso de
  borde discontinuo («fuera del respaldo») que lleva al panel **solo si una señal vigente trata lo que se preguntó**
  (regla del usuario, 2026-12-25: "en esta sección solo debe aparecer una señal si es relevante para la pregunta"):
  `senalesRelevantes()` en `index.html` pide que su nodo esté entre los que la búsqueda eligió de entrada y que comparta
  con la pregunta palabras que pesan (al menos una específica, rara en el cerebro); si ninguna pasa, no sale nada.
  Antes bastaba con el mismo nodo y salía la primera de la lista. Prueba: `preguntar/prueba_senal_relevante.cjs` (en CI;
  con preguntas como argumentos muestra la regla vieja frente a la nueva). **Después de
  cada guardado** (regla del usuario, 2026-12-25: los patrones se actualizan solos con cada señal), la sesión que guarda
  pone al día Pregúntale a Mu: `python research/grafo/preguntar/build_corpus.py`, baja el `mu-corpus.json` en vivo del
  artefacto, corre `python research/grafo/preguntar/parchar_senales.py <en_vivo.json> <salida.json>` (cambia solo
  señales, patrones, sus fragmentos y las fichas que vienen de una señal integrada; conserva el conocimiento interno cifrado) y vuelve a subir solo `mu-corpus.json`.
  GitHub Pages y Mu web se reconstruyen solos con cada push a `main`.
- **Patrones (pedido del usuario, 2026-12-24):** `research/black_horse/patrones.py` vive detrás de cualquier interfaz:
  lee el banco entero (vigentes y fuera de vigencia, salvo las descartadas, hasta 180 días), lo agrupa por **eje**
  (`ejes.json`: una afirmación concreta, con su nodo, las palabras clave y su frase del nodo si la cambia) y escribe
  `patrones.json` y `PATRONES.md`. Un patrón se forma con **3 señales** del mismo eje, **2 fuentes independientes** (o
  una sola fuente oficial que se repite: tendencia), **1 oficial o con método** y **14 días** entre la primera y la
  última; si no, queda «en formación» con lo que le falta. Dos señales son de la misma fuente si comparten origen,
  dominio (salvo arXiv y similares) o un apellido u organización en «quien» (regla conservadora). Tipos: convergencia,
  tendencia, contradicción acumulada y divergencia; nunca se cruzan temas. Un patrón formado conserva su `P-n`, cae si
  deja de cumplir los mínimos y pasa a histórico a los 90 días sin señal nueva: nunca se borra. Lo que infiere va en
  condicional («Si …»). **No es respaldo**: sin código F-n, el Criterio no lo cuenta, y solo entra a las respuestas de
  Mu cuando Alejandro lo revisa (`patrones.py revisar P-n`, solo a pedido suyo), y aun entonces **solo si la pregunta
  está relacionada** (regla del usuario, 2026-12-25: "Si ya es un patrón que aparezca pero solo si la pregunta está
  relacionada"): su fragmento lleva las palabras clave de su eje (`patron_palabras`) y la búsqueda de la página
  (`patronAfin()` en `index.html`, también en Mu web y `/pregunta`) lo descarta si la pregunta no nombra ninguna; además
  tiene que ganar su lugar en la búsqueda como cualquier fragmento. Prueba: `preguntar/prueba_patron_afin.cjs` (corre en
  CI). Primer patrón revisado: P-1, «La adulación de los chatbots entra a la ley» (aprobado el 2026-12-25). `entrega` asigna eje a cada señal
  nueva (el que trae en `ejes`, o por palabras clave, marcado «por reglas») y origen (`origen`), recalcula y suma al
  aviso los patrones que se forman, cambian de tipo o caen; también recalculan `senal`, `descartar`, `restaurar` y la
  guardia, y `build_corpus.py` los calcula al momento (sin escribir) para que cuente el paso del tiempo. Además avisa
  cuando un mismo origen concentra la mitad o más de las señales de un nodo (eco). La página muestra la sección
  «Patrones» bajo Señales (`senales.patrones` en `mu-corpus.json`) como **manchas** (2026-12-25, pedido del usuario):
  tamaño por cantidad de señales, condensación por cuántos mínimos cumple (gotas sueltas, relleno pálido y borde
  punteado mientras se forma; amarillo sólido al formarse; borde marcado si se revisó; gris si quedó fuera de vigencia),
  un punto por señal, la señal más nueva entra a su mancha, quietas con reducir movimiento; al tocar una se abre su
  detalle, y debajo van una leyenda y la lista en texto. La revisión de los lunes lista los formados sin revisar.
  Pruebas: `prueba_patrones.py`.
- **Nombres que siguen a sus señales (pedido del usuario, 2026-12-25: "conforme se van formando los patrones revisa sus nombres y ajústalos de acuerdo a su nueva estructura con nuevas señales"):** cada eje guarda con qué señales se revisó su nombre (`nombre_revisado_con`). Si un patrón suma o pierde señales, `calcular`, `listar` y el aviso de `entrega` lo marcan «nombre por revisar»; la sesión que guarda lee lo que dicen sus señales de hoy y corre `patrones.py nombre <eje> --nombre "…" --motivo "…"` (o `--mantener`). El nombre anterior queda en `nombres_anteriores` con fecha y motivo, se ve en `PATRONES.md` y nunca se borra; renombrar no le quita a un patrón su revisión. Cada renombre se le avisa al usuario. Primera revisión (2026-12-25): 3 renombrados, 7 se mantienen.
- **Patrones con lo reciente del códice y del archivo social (pedido del usuario, 2026-12-25: "Cada dos días el
  mecanismo que crea los patrones en mu deberá revisar tanto el archivo social como el códice. En ambos casos solo
  revisa lo más reciente y úsalo para la creación de patrones"):** cada cálculo (en cada guardado de Black Horse, cada
  2 días, y en `build_corpus.py`) suma a los ejes lo que entró al códice o al archivo social en los **últimos 60 días**
  (`RECIENTE`); en el códice, solo lo publicado este año o el anterior. Esas entradas no se guardan en `ejes.json`: se
  asignan en cada cálculo a los ejes de su mismo nodo con **3 palabras clave o más** y quedan «por reglas». Una ficha
  del códice con rigor A, B o C cuenta como con método; D, E, la prensa (`N-n`) y lo social (`S-n`) cuentan como prensa
  o social y **nunca como sólidos**, aunque vengan mal marcados. Su fecha es la de entrada a Mu (el códice guarda solo
  el año de publicación). No se cuenta dos veces lo que ya es el `registro` de una señal del banco, ni una ficha no
  vigente. `patrones.py quitar F-n <eje>` la excluye para siempre (`excluidas`). En la página salen punteadas, sin
  enlace a Señales, con «del códice» o «del archivo social». Primer resultado: se formó «La adulación de los chatbots
  entra a la ley» con dos señales de prensa y la ley SB 243 de California (F-1194), sin revisar.
- **Guardia:** `black_horse.py guardia` corre la búsqueda del examen sin dejar rastro; si Mu encuentra peor que en la
  última corrida registrada, pasa las señales del día al banco como retiradas (siguen guardadas).
- **Informe:** si no hay nada que valga, la corrida termina con «Black Horse: sin señales que valgan la pena». Si hay,
  una línea y hasta 3 viñetas: qué pasó, quién y cuándo, solidez y qué cambia para él. **Aviso (decisión del usuario,
  2026-12-12):** solo se le avisa si al menos una señal es oficial o con método y contradice o actualiza a Mu; la
  rutina lo marca con «avisar: sí/no» antes del bloque «Para guardar:», que va siempre. `entrega` y `resumen` aplican
  la misma regla (`fuerte()` en `black_horse.py`).

### 📌 Criterio de Mu (`/criterio`, razonar la primera respuesta)
Regla del usuario (2026-10-11): toda respuesta de Mu termina con el **Criterio**: uno o dos párrafos con la respuesta
más directa posible y bien redactada. Su proceso (interno, no se muestra) es analizar la pregunta y razonar
contrastando con las fuentes y el conocimiento del cerebro. No inventa ni fuerza: donde no hay conocimiento ni lecciones
o heurísticas asentadas del equipo, es conservador o admite que no hay respuesta, y sugiere el camino para responderla.

- **Balanza:** `python research/grafo/criterio.py --pregunta "…" --respuesta <archivo|-> [--json]` (solo stdlib; reusa
  `build_corpus.py` y el filtro de `papisa.py`). Niveles: 🟢 firme (≥3 fuentes válidas, mitad A-B, sin códigos inventados,
  sin desacuerdos abiertos, ≤1 afirmación fuerte sin fuente, ≥2 fuentes de relevancia directa) · 🟡 parcial · 🟠 solo heurística (sin fuentes, pero con
  lecciones de El Lobo: solo como intuición declarada) · 🔴 sin base.
- **Criterio de relevancia (2026-10-11):** cada fuente citada se califica según si estudia lo mismo que se pregunta
  (tema, contexto —Perú, seguros, salud, IA, diseño—, resultado y vigencia): **directa** · **cercana** (otro contexto
  o datos de más de 5 años; se usa diciendo de dónde viene) · **lejana** (no sostiene nada y no cuenta como base). El
  encabezado muestra `respaldo <nivel> · relevancia alta/media/baja`. Detalle: `.claude/skills/criterio/SKILL.md` §2 bis.
- **El nivel es un techo de firmeza:** el texto (Claude en el artefacto, el subagente `criterio` o la sesión) puede ser
  más prudente que él tras verificar las fichas en el ledger; nunca más seguro. No rellena con conocimiento general.
- **En "Pregúntale a Mu":** corre solo bajo cada respuesta (segunda llamada a `sample`); si falla, muestra el camino
  calculado por reglas. La consulta guarda `criterio`; un nivel sin base o solo heurística cuenta como **sin cobertura**
  para el protocolo de temas.
- **En una sesión de Claude Code:** al responder una pregunta dirigida a Mu o a lo que sabe el cerebro, cerrar con el
  Criterio (`⚖️ Criterio de Mu · respaldo <nivel> · relevancia <grado>` + 1-2 párrafos; en línea o con el subagente `criterio`). No cuenta como consulta nueva.
- **Límites:** la relevancia se mide por palabras clave (raíces de 6 letras), así que puede errar; el texto corrige hacia
  abajo, no hacia arriba.

### 📌 Sistema de mentes (`/mentes`, lecturas arquetípicas)
Capa de interpretación del segundo cerebro (2026-10-10): cada **mente** es un subagente con la personalidad de un
arcano mayor del tarot que relee una respuesta ya dada desde su ángulo. No es oráculo (sin tirada ni azar; eso es
`/edipo2`) ni reemplaza la respuesta: agrega una segunda lectura rotulada.

- **Regla de activación:** opcional y **posterior a la primera respuesta**. Solo cuando el usuario la pide ("¿qué ve
  el Mago?", "léelo con el Mago", "¿qué calló la respuesta?", `/mentes papisa`, botones de "Otras miradas" en el artefacto). Nunca se aplica por defecto, nunca se mezcla en la primera
  respuesta y no se ofrece de forma proactiva.
- **Activa: El Mago** (`.claude/skills/mentes/mago.md`, subagente `mago`): ve conexiones ocultas entre nodes y
  fuentes con `python research/grafo/mago.py --tema "…"`, baja cada una a tierra (⚡ firme · 🔗 plausible ·
  🌙 intuición, apoyada en las heurísticas de El Lobo o declarada · 🎭 truco descartado) y cierra con un primer gesto.
- **Activa: La Papisa** (`.claude/skills/mentes/papisa.md`, subagente `papisa`): lo que la respuesta calló, con
  `python research/grafo/papisa.py --tema "…" --cito F-a,F-b` — 📖 callado · 🌫️ a medias · 🕯️ velado (dice si cambia
  la decisión) · 🤫 incubar (solo con fecha) — y cierra con la pregunta que no se hizo.
- **En "Pregúntale a Mu":** fila opcional **Otras miradas** bajo cada respuesta, con un botón por mente (🎩 El Mago,
  📖 La Papisa). La página traduce a lenguaje llano lo que cada mente revisa antes de enviarlo a Claude (las conexiones
  del Mago y las lecciones de El Lobo viajan en `mu-corpus.json` vía `build_corpus.py`). No se registra como consulta.
- **Redacción:** toda lectura sigue `.claude/skills/mentes/REDACCION.md` (ver la regla general de redacción en
  Convenciones).
- **Propuestas** (sin diseñar): Emperador, Justicia, Torre, Luna — registro en `.claude/skills/mentes/SKILL.md` §4.
- Las mentes **solo leen**; lo que valga guardar lo proponen. Una lectura de mente no cuenta como consulta nueva en el
  backlog de Mu.

### 📌 Skill: `edipo2` (oráculo personal)
Lectura del presente y del futuro que cruza cuatro fuentes: (1) lo que el repo y la sesión
saben del usuario como persona (`research/yopersona/perfil.md`, actividad reciente, nodes,
agenda si el conector está disponible), (2) una tirada simulada de **I Ching** nueva en cada
ejecución, (3) el **cielo del día sobre Lima** con posiciones planetarias calculadas en local,
y (4) una tirada de **tarot de Marsella** leída con el marco de **Jung** (sincronicidad,
sombra, ánima, función inferior, individuación).

- **Invocación:** `/edipo2` (con pregunta opcional; sin pregunta, la lectura es espontánea).
- **Ubicación:** `.claude/skills/edipo2/` — `SKILL.md`, `scripts/` (`tirada.py` orquestador +
  `iching.py`, `astro.py`, `tarot.py`, todos solo stdlib) y `references/` (64 hexagramas,
  78 cartas con clave junguiana, `marco-jungiano.md` con la regla de convergencia).
- **Astronomía real, no inventada:** `astro.py` usa elementos keplerianos de la JPL para los
  planetas, la fórmula de baja precisión del Astronomical Almanac para la Luna, y calcula
  Ascendente/MC por tiempo sidéreo local para Lima (UTC-5, 12°02'S). Verificado contra
  ingresos planetarios y lunaciones conocidas: Sol exacto en equinoccios/solsticios, planetas
  ~0.05°, Luna ~0.25°.
- **Reglas propias:** nunca `--seed` en consulta real (cada tirada debe ser nueva); nunca
  inventar cartas ni posiciones; correspondencia privada (Gmail/Drive) solo si el usuario lo
  pide en esa consulta; la lectura **no se guarda** en el repo salvo pedido explícito (y si se
  guarda, va a `research/_outputs/edipo2/` con su fila en `research/alma.md`).

### 📌 Marketplace personal de skills (portabilidad entre máquinas/cuentas)
Este repo se auto-referencia como un **marketplace de plugins de Claude Code**
(`.claude-plugin/marketplace.json` + `.claude-plugin/plugin.json`), sin mover ni duplicar
nada de `.claude/skills/` — el plugin declara ese mismo directorio como su fuente de skills.

- **Qué resuelve:** las skills dejan de depender de tener este repo abierto en una sesión
  de Claude Code — se instalan una vez y quedan disponibles en cualquier proyecto, máquina
  o cuenta (incluida una laptop corporativa con su propia cuenta de Claude), sin exponer
  el resto del repo ni requerir acceso de esa cuenta a este código.
- **Instalar desde cualquier Claude Code (una sola vez por máquina/cuenta):**
  ```
  /plugin marketplace add Rumipyramid/Machine_Learning
  /plugin install rumipyramid-skills@rumipyramid-machine-learning
  ```
- **Actualizar tras un cambio en `.claude/skills/`:** `/plugin marketplace update rumipyramid-machine-learning`.
- **Sesiones en la nube sobre cualquier repo (2026-11-26):** el script de configuración del entorno "Garden" clona
  este repo en `~/mu-cerebro` y copia `.claude/skills/` y `.claude/agents/` al nivel de usuario (no lo hace si la
  sesión ya tiene este repo). Las skills de Mu (`mu`, `razonar-mu`, `mentes`, `grafo`, `chacal`, `codice`, `cronista`)
  y los subagentes `mago`/`papisa` abren con "Dónde está el cerebro": si el directorio actual no tiene
  `research/alma.md`, usan `$MU_HOME` o `~/mu-cerebro` como raíz, de solo lectura.
- **Regla de consolidación:** ninguna skill debe quedar viviendo solo en el historial de una
  conversación o como archivo suelto fuera de `.claude/skills/<nombre>/SKILL.md` — si se redacta
  una skill nueva en una sesión, se commitea aquí antes de darla por terminada (ver caso
  `contexto-peruano`, que existía como archivo suelto y por eso Claude Code no la reconocía).

## Convenciones
- **Redacción de experto en todo output escrito (regla del usuario, 2026-10-10).** Respuestas en el chat, nodes,
  outputs, lecturas de las mentes, notas del garaje, mensajes de commit y textos de las páginas se escriben como lo
  haría un experto en redacción: primero la conclusión, una idea por frase, frases cortas y **autoexplicativas**. Nunca
  se nombra algo que solo el sistema conoce sin decir qué es: ✗ "la intuición 23 del Lobo", "H13 parcial", "el node
  back-to-basics" → ✓ la lección, la idea o el tema dichos con palabras (el código, si hace falta, va entre paréntesis
  después). Las fuentes se cuentan (qué encontró, quién, cuándo, qué tan sólida es). Guía completa:
  `.claude/skills/mentes/REDACCION.md`.
- **Las respuestas de Mu entregan lo razonado, no el proceso (regla del usuario, 2026-12-25: "Yo necesito ya lo
  razonado y que seas más claro con lo que dices").** Nada de "ordeno los puntos por…", "es deducción mía" o "mantengo
  una firmeza media": la firmeza va en una frase breve de la apertura y en el verbo de cada afirmación. Todo grupo,
  causa u opción que se nombra se desarrolla: quiénes son, qué los distingue y qué hacer con cada uno. Vive en las
  reglas 4 y 5 de `research/grafo/preguntar/index.html` (también Mu web y `/pregunta`); antes y después en
  `research/garaje/redaccion_antes_despues_2026-12-25.md`.
  Mismo día, propuestas aprobadas por el usuario («1, 2, 4 y 5»): (1) la búsqueda solo suma una ficha citada en un
  fragmento, una síntesis, un puente o una tesis si la ficha misma comparte palabras con la pregunta (`FICHA_AFIN` en
  `index.html`), y las secciones de método (limitaciones, tableros de hipótesis) pesan la mitad; fuentes ajenas de 37% a
  12% en el examen. (2) `build_corpus.py` corta los fragmentos por párrafo, ítem o fin de frase (`punto_de_corte`),
  no a los 1.800 caracteres exactos. (4) `research/grafo/examen/redaccion.py` revisa la forma (largo, puntos, frases
  de proceso) y `examen.py calificar` la reporta aparte del puntaje. (5) La revisión semanal del feedback tiene prompt
  nuevo en `research/grafo/PROMPT_FEEDBACK_SEMANAL.md` (la rutina solo propone; aplica el hilo Black Horse con su sí).
  Tarde del mismo día (pedido del usuario: «Puedes agregar un poco de extensión a cambio de que recuperemos claridad»):
  respuestas de 300 a 600 palabras (tope 650), regla 10 «claridad antes que brevedad» (frases de 20 palabras o menos,
  palabras de uso diario, términos técnicos nombrados y explicados), cada punto abre con su idea central en palabras
  simples y los puntos van por importancia para quien pregunta. El plan ya no obliga a cruzar dominios: une temas solo si
  aclara el porqué y prefiere fuentes de Perú y del mismo sector. Antes y después en
  `research/garaje/redaccion_claridad_2026-12-25.md`.
  Ajuste del usuario (2026-12-25: «el lugar no sea un contexto que excluya respuestas que pueden ser principios humanos
  universales»): los estudios de otros países o sectores que muestran un principio humano general entran como
  complemento de lo local, diciendo dónde se midieron; solo se descarta lo propio de otro mercado. **Botón amarillo
  LEER:** bajo cada respuesta, la página lista las fuentes citadas que Mu no leyó completas (`lec` distinto de
  `completa` en `fichas_meta.json`) y el botón deja un pedido en la colección `lectura` del artefacto (id = F-n,
  estado `pendiente`; muestra «En cola de lectura» o «Ya en cola»). La revisión semanal del feedback los lista
  (`research/grafo/lectura.py cola --db DIR`); Alejandro marca cuáles leer y el hilo Black Horse los lee, sube la ficha
  con `lectura.py leida F-n completa` (o `no_se_pudo`), suma lo que aporte al nodo y marca el pedido `leida`. Registro
  sin datos personales en `research/garaje/lectura_pedidos.md`.
- **"Diseño" es global, no digital (regla del usuario, 2026-10-12).** Cuando el usuario dice "diseño" sin precisar, se
  entiende la disciplina completa: producto digital e interfaces, servicios y experiencia, políticas e intervenciones
  públicas, salud, comunicación y marca, estratégico y organizacional, producto físico e industrial, espacios y ciudad,
  sostenibilidad y sistemas, y diseño social y especulativo. Investigaciones, nodos y respuestas de Mu no lo reducen a
  lo digital; si la evidencia cubre solo algunos dominios, lo dicen. Mapa de cobertura en el §0 del nodo de diseño.
- **Terminología (regla del usuario, 2026-10-11; cambiada el 2026-12-24):** los temas del segundo cerebro
  (`research/_nodes/*.md`) se llaman **nodos**, nunca "documentos", en las páginas que muestran la estructura (panel
  de salud, grafo, panel de fuentes de Pregúntale a Mu). **Las respuestas de Mu, el Criterio y las mentes no hablan de
  nodos:** nombran el estudio, quién lo hizo y cuándo, y si hace falta dicen "lo que Mu tiene sobre…" (decisión del
  usuario: le resultaba raro que la respuesta mencionara el nodo).
- Documentación de investigación → `research/` (con índice en `research/README.md`).
- Modelo de personas sintéticas → `research/personas/generador/` (fuente de verdad de desarrollo);
  el skill `lapuerta` lleva su propia copia autocontenida para compartir.
- Láminas/figuras → `research/personas/laminas/`; apps web → `research/personas/apps/`.
- Skills del proyecto → `.claude/skills/<nombre>/SKILL.md` (nunca como archivo suelto ni
  solo dentro de una conversación — si no está commiteado así, Claude Code no la reconoce).
  Se distribuyen a otras máquinas/cuentas vía el marketplace personal (ver sección arriba).
- Reportes quincenales → `research/updates/` (indexados arriba).
- Datasets/salidas generadas → `research/personas/datasets/`; microdato ENAHO → `research/personas/datos_enaho/`.
- Spec (`synthetic_user_schema.json`) y matriz legible (`.md`) se mantienen sincronizados con el generador.
- Artefactos generados (CSV de muestras, ZIP, `__pycache__`, `dist/`) NO se versionan.
- **Evidencia → `cronista` (lo riguroso) o archivo social (prensa y redes):** toda fuente referenciable usada para
  crear o fundamentar se registra. Si es rigurosa (A, B o C), en `research/fuentes/codice.md` (resumen, rigurosidad,
  autor, año), consultable con `/codice`. Si sería D o E (prensa, blogs, redes, foros, reseñas), en
  `research/fuentes/archivo_social.md` (`N-n` o `S-n`), consultable con `/social` (regla del usuario, 2026-12-25).
  Aplica a `/seeker`, `/gossip`, `/marketer`, `/trinidad`, Black Horse y El Lobo.
- **Correcciones al ledger:** cifras, hallazgos, rigor o URL de una ficha solo se corrigen con autorización del
  usuario. **Excepción permanente (2026-10-03):** autor, año, revista, volumen o DOI faltantes o mal registrados se
  corrigen sin preguntar cuando se verificaron contra el resumen oficial; se anota en la ficha y se informa al cierre
  (detalle en `.claude/skills/grafo/SKILL.md`).
- ⚠️ Datos sintéticos: prototipado/balanceo/simulación, **no** inferencia causal ni personas reales.

---
*Investigación recopilada 2026-06-21 · codex reorganizado 2026-06-22.*
