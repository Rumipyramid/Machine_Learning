# Back to Basics — Presentación para Milagros: afirmaciones fortalecidas + estructura de deck

> **🔒 Privacidad RIMAC · riesgo alto.** Información interna de RIMAC. En Pregúntale a Mu solo se ve con el código del ojo. Motivo: Preparación de una presentación interna para una persona con nombre propio. Registro: `research/fuentes/privacidad_rimac.md`.


> Output. Construido sobre: [[transicion-venta-fria-a-opt-in]], [[behavioral-design-estado-disciplina]],
> [[material-visual-venta-consultiva]], [[futuro-asesores-seguros-venta-digital]],
> [[seguros-comportamiento-mundo-peru]], [[proyecto-back-to-basics-ffvv-vida]]. Fuentes nuevas registradas para este output:
> F-218, F-219 (`research/fuentes/codice.md`).
> Fecha original: 2026-07-23 · **Actualizado: 2026-11-30** (alineado con las correcciones de `F-123`, `F-191`, `F-80` y `F-145`, actualización de Lemonade 2T 2026 `F-509`/`F-510` y plan puente sin IA de `proyecto-back-to-basics-ffvv-vida` §9) · Basado en `presentacion_back_to_basics.md`.

---

## Parte 1 — Revisión y fortalecimiento de las afirmaciones

Leyenda: ✅ **confirmada** (ya sostenida por evidencia de rigor A/B en el proyecto) · 🔧 **fortalecida**
(le añado cita que no tenías) · ⚠️ **matizar** (la afirmación es defendible pero necesita un ajuste de
lenguaje o un caveat para no sobre-prometer frente a Milagros).

### Contexto — el problema de negocio y el riesgo legal

| Afirmación del doc | Veredicto | Fortalecimiento |
|---|---|---|
| Penetración de seguros Perú ~2.08% del PBI vs. 4.6% Chile | ✅ | Cifra validada en `seguros-comportamiento-mundo-peru.md` §1 y §3.9 (~2.01% estimada en 2025-2026, con concentración mundial en EE.UU.+China+Reino Unido ≈60% según datos NAIC 2022 verificados en F-80). |
| Tenencia ~4/10, desconfianza ~48% (causa #1: falta de información) | ✅ | Mismo node, mismas fuentes — dato repetido y estable en el proyecto, no una cifra suelta. |
| Ley 32323 prohíbe contacto comercial sin consentimiento previo, expreso e inequívoco | ✅ | Texto legal primario registrado (F-69): art. 58.1.e del Código de Protección al Consumidor, vigente desde 10/05/2025. |
| Sanciones hasta 450 UIT (~S/2.4M), fiscalización activa | ✅ | Comunicado oficial de INDECOPI (F-70): confirma el tope de 450 UIT, uso de IA para analizar >7M audios de llamadas, 26 empresas ya sancionadas en 2025 por S/2.6M en conjunto. |
| Caso BBVA por una llamada; Scotiabank por más de S/2.4M | ✅ | F-70 (comunicado INDECOPI) confirma "Scotiabank con multa potencial >S/2.4M" textual. F-138 (INDECOPI/prensa) documenta el caso BBVA de una sola llamada tras pedido explícito de exclusión (S/63,800, confirmado en instancia final) — más un caso previo de BBVA por S/1,537,250 (F-118). |
| **(no está en el doc — recomiendo añadirla, es la más fuerte para tu jefa)** | 🔧 **añadir** | **INDECOPI ya abrió proceso de sanción a Pacífico Seguros** (F-117) — multa potencial superior a S/2 millones, por 50,000 audios de llamadas de un call center externo (Impulsa365) ofreciendo productos de la aseguradora sin autorización. Es el precedente **directo del sector seguros**, no de banca — el argumento de urgencia deja de ser "los bancos ya cayeron" y pasa a ser "un competidor directo en seguros ya está en proceso de sanción, con la misma exposición estructural que RIMAC (contacto vía call center tercerizado sin CUA)". |

**Sugerencia de framing para Milagros:** el riesgo legal ya no es hipotético ni ajeno al sector — hay
precedente en tu categoría exacta (Pacífico), en bancos comparables por tamaño (BBVA, Scotiabank), y
el regulador ya automatizó la fiscalización con IA sobre millones de audios. Esto cambia el "por qué
ahora" de "cumplimiento preventivo" a "ventana de exposición activa que ya afectó a un competidor".

### El problema conductual detrás

| Afirmación del doc | Veredicto | Fortalecimiento |
|---|---|---|
| Sobrecarga cognitiva degrada la decisión incluso de un vendedor experimentado | ✅ (con cita) | Principio clásico de carga cognitiva (Sweller, 1988, registrado en F-228, 🟢A). En la práctica de venta (`material-visual-venta-consultiva.md`), la variable que rompe la decisión no es "cuántas herramientas hay" sino **complejidad de comparación y ausencia de estructura clara**; además, reducir fricción de campos innecesarios evita abandono en formularios de autorregistro (benchmark de usabilidad Baymard, F-145, 🟡C: 11,3 campos promedio cuando bastan 8). |
| Ausencia de práctica espaciada + feedback explica el ramp-up lento | ✅ (ahora con cita externa) | 🔧 **F-218** (Cepeda et al., 2006, *Psychological Bulletin* — meta-análisis, 317 experimentos, 839 comparaciones): la práctica espaciada supera a la práctica masiva con un beneficio promedio de ~15% en retención de aprendizaje, en niños y adultos. Es una de las conclusiones más replicadas de toda la psicología del aprendizaje — puedes decirle a Milagros que Universidad Vida no está aplicando una moda pedagógica, está aplicando el hallazgo más robusto que existe sobre cómo se aprende de verdad. |

### Por qué importa a nivel de negocio (el asesor como palanca)

| Afirmación del doc | Veredicto | Fortalecimiento |
|---|---|---|
| El asesor es el punto de contacto humano que puede revertir la desconfianza | ✅ fuertemente (con matiz en complejidad) | `futuro-asesores-seguros-venta-digital.md` (F-180 a F-192): el marco causal de por qué el intermediario persiste no es inercia — mitiga asimetría de información y selección adversa (Cummins & Doherty, 2006, F-180, 🟢A). Dato duro: en Corea del Sur el canal 100% online de seguros de vida **retrocedió 33.6% en una década** mientras el canal de agentes retenía participación; el mercado global de brokers crece; y Lemonade, aunque mejoró su siniestralidad bruta a ~67% en el 2T 2026 (F-509), **sigue en pérdida neta contable GAAP** (F-510). ⚠️ *Nota de rigor actualizada:* para la tesis específica de complejidad percibida del producto en compra online no apoyarse en F-191 (Hanaysha et al., 2023 mide confianza, utilidad y seguridad web, no complejidad) sino en el mecanismo estructural de F-180, con F-192 solo como apoyo exploratorio (revista no verificada). |

### Materiales de venta y storytelling

| Afirmación del doc | Veredicto | Fortalecimiento |
|---|---|---|
| Materiales simplificados reducen carga cognitiva y jerarquizan beneficios | ✅ (ajustada F-123) | `material-visual-venta-consultiva.md`: la revisión sistemática más fuerte (IPDAS, 105 ensayos aleatorizados, F-122, 🟢A) demuestra que ayudas de decisión bien estructuradas mejoran el conocimiento y reducen el conflicto decisional, y en seguro de vida combinar resúmenes salientes con íconos (+21%) o lenguaje simple con calculadoras (+28%) elevó la comprensión mientras simplificar solo el texto no bastó (F-231, 🔵B). ⚠️ *Actualizado 2026-11-30:* F-123 (Recchia et al., 2021) **solo respalda que un arreglo de pictogramas supera al texto puro con evidencia débil**, y **no** compara formato de frecuencia contra porcentaje; sustentar el rediseño visual en **estructura + íconos + calculadora concreta** (F-122, F-231), sin presentar "frecuencia > porcentaje" como hallazgo probado por F-123. |
| Modelo de venta consultiva ancla la oferta en motivaciones del cliente | ✅ | Consistente con la Teoría de Reducción de Incertidumbre (Berger & Calabrese, 1975, F-125): en un primer contacto las personas buscan activamente reducir incertidumbre sobre la otra parte — el material/guion actúa como sustituto de señales no verbales, con más peso en canal virtual que presencial. |
| **(caveat que vale la pena anticipar)** | ⚠️ matizar | Si el playbook usa el argumento de "menos opciones = mejor decisión" (choice overload) para justificar el formato de 2-3 opciones, cuidado: dos metaanálisis (F-119, F-120) encuentran que ese efecto promedio es prácticamente cero una vez agregada toda la evidencia. La recomendación de 2-3 opciones sigue siendo correcta, pero por otra razón mejor evidenciada — reduce conflicto decisional y aprovecha el efecto señuelo, no porque "menos opciones siempre convierte más". Vale la pena decirlo así frente a Milagros para que el argumento resista si alguien en la sala conoce la literatura. |

### Estrategias para mitigar el golpe de CUA (programa de referidos)

| Afirmación del doc | Veredicto | Fortalecimiento |
|---|---|---|
| El referido convierte mejor por prueba social y reciprocidad | ✅ | `transicion-venta-fria-a-opt-in.md` §3.4: leads referidos producen 40-50% del valor de una conversión inicial a ~25% del costo de adquisición (fuente D, dato direccional, no de rigor A). Mecanismo reforzado por foros reales de asesores de seguros en EE.UU. (F-137): varios asesores ya migran a referidos por **iniciativa propia**, no solo por presión de compliance — señal de que el programa tendría aceptación orgánica en la fuerza de venta, no solo resistencia. |
| El referido evita por completo el riesgo de contacto no autorizado | ⚠️ **matizar, importante** | Esto es el punto más delicado para llevar a la reunión tal cual. El referido reduce mucho el riesgo (introducción cálida ≠ contacto frío), pero el estándar legal de Ley 32323 exige consentimiento "previo, expreso e inequívoco" — una introducción por referido no sustituye automáticamente el registro formal de consentimiento salvo que el flujo lo capture explícitamente en el primer contacto. Recomiendo decirle a Milagros: "el referido mitiga el riesgo reputacional y de originación, pero el flujo todavía necesita capturar consentimiento explícito en el primer contacto — lo estamos validando con Legal/Cumplimiento", en vez de presentarlo como solución legal completa. Es más creíble y evita que Legal te corrija en la siguiente reunión. |
| **(hallazgo que conviene anticipar, no ocultar)** | ⚠️ **honestidad estratégica** | La investigación de 360° sobre esta transición (`transicion-venta-fria-a-opt-in.md`, síntesis) encuentra que **ningún caso documentado logra transicionar de frío a opt-in sin contracción real de volumen** — el caso cuantificado más directo (acuerdo NAR en real estate, EE.UU.) proyecta hasta 30% de contracción del pool económico del canal. Si el "documento maestro FFVV" interno ya estima algo similar (~15-20% del volumen actual bajo CUA estricto), es información consistente con el patrón externo, no una señal de mal diseño del proyecto. Vale la pena que la conversación con Milagros incluya esto de forma proactiva — "vamos a compensar con mejor conversión y LTV, no vamos a mantener el volumen bruto intacto" es un mensaje más defendible en el tiempo que prometer neutralidad de volumen. |

### AIDA Skill Trainer y Universidad Vida

| Afirmación del doc | Veredicto | Fortalecimiento |
|---|---|---|
| El simulador de role-play con IA acelera la curva de aprendizaje sin costo de clientes reales | ✅ (ahora con cita externa fuerte) | 🔧 **F-219** (Sitzmann, 2011, *Personnel Psychology* — meta-análisis, 65 estudios, N=6,476, población de entrenamiento **adulta/laboral**, no estudiantes): comparado con grupos control, el entrenamiento con simulación mejora autoeficacia +20%, conocimiento declarativo +11%, conocimiento procedimental +14%, retención +9%. Es la evidencia académica más directamente comparable a AIDA que existe — misma población (adultos en contexto de trabajo), mismo mecanismo (simulación con feedback). ⚠️ Caveat honesto para la reunión: la propia meta-análisis reporta sesgo de publicación fuerte en esta literatura — usa las cifras como dirección razonable, no como techo garantizado de resultado. |
| Impacto esperado: −25–40% ramp-up, +20–30% agendamiento, S/1.8M ahorro (AIDA) | ⚠️ matizar | Ya están correctamente etiquetadas como "(estimado)" en el doc — mantenlo así. Dato de contexto útil si Milagros pregunta "¿de dónde sale ese rango?": el −25–40% de ramp-up es más agresivo que el +9-14% de mejora directa en conocimiento/retención que muestra la meta-análisis externa (F-219) — no es necesariamente incorrecto (ramp-up es un outcome organizacional distinto, compuesto de varios factores, no solo conocimiento), pero conviene tenerlo enmarcado como hipótesis a validar en los pilotos en curso, no como cifra ya demostrada — coherente con que la V1 todavía tiene 4 hitos de calibración pendientes antes del despliegue completo. |

---

## Parte 2 — Estructura y contenido de la presentación

Pensada para una reunión ejecutiva con tu jefa: 10-12 slides, cada una con **una idea central**, texto
mínimo, y las cifras más fuertes en pantalla (no las de rigor D/E). Formato pensado para el sistema
"Editorial Presentations" del CoE (ver skills `/presentaciones-rimac` o `/rimac-slides` si quieres que
te lo arme como deck HTML on-brand después de validar el contenido).

### Slide 1 — Portada
**Back to Basics** · Fuerza de Venta Vida Individual · Prioridad #1 del comité CoE X, Q3 2026
Equipo: Melissa, Alejandro, César (Lead Service Design)

### Slide 2 — El problema en una frase
"La Fuerza de Venta de Vida Individual vende sin estrategia de contacto unificada, sin modelo de
venta estandarizado, y con más de la mitad de su originación hoy fuera del marco legal vigente."
*(3 sub-bullets: agendamiento disperso · onboarding sin estructura → ramp-up lento y costoso ·
consentimiento no resuelto)*

### Slide 3 — Por qué ahora: el riesgo ya no es hipotético
- Ley 32323 (vigente 2025): consentimiento previo, expreso e inequívoco, obligatorio.
- INDECOPI fiscaliza con IA >7M audios de llamadas comerciales; 26 empresas ya sancionadas en 2025.
- Multas de hasta 450 UIT (~S/2.4M) — Scotiabank ya con multa potencial superior a esa cifra.
- **Pacífico Seguros, competidor directo, ya está en proceso de sanción por el mismo patrón**
  (call center tercerizado sin autorización, exposición >S/2M).
> *Este es el slide que justifica la prioridad #1 — llévalo con la cifra de Pacífico en grande, es
> el argumento más persuasivo del set porque es del sector, no de banca.*

### Slide 4 — Por qué el asesor, no la automatización total
- Framework causal: el asesor mitiga asimetría de información — función estructural, no inercia (F-180).
- Corea del Sur (mercado hiper-digital): canal 100% online de vida **retrocedió 33.6% en 10 años**.
- El mercado global de brokers **crece**; Lemonade mejoró siniestralidad bruta (~67% en 2T 2026, F-509), pero **sigue en pérdida neta contable GAAP** más de una década después (F-510).
- Vida es exactamente el producto de alta carga emocional y asimetría donde esto aplica con más fuerza.
> *Este slide responde preventivamente a la pregunta "¿por qué no automatizamos todo con IA?" antes
> de que alguien la haga.*

### Slide 5 — Qué ya está construido (V1) — evidencia primero
Organizar en 3 columnas, no en lista larga:
| Estrategia de contacto | Playbook y materiales | Formación del asesor |
|---|---|---|
| Informe validado con Legal/Cumplimiento/CUA (con y sin consentimiento) | Venta consultiva + storytelling + materiales simplificados | Universidad Vida (onboarding + competencias) |
| Plantillas WhatsApp/correo (flujo con consentimiento) | Statement de vida + motivaciones | AIDA Skill Trainer (simulador IA) |

### Slide 6 — Por qué el diseño es así, no arbitrario
- Materiales visuales: reducción de conflicto decisional documentada (105 ensayos aleatorizados, F-122) y mayor comprensión en seguro de vida al combinar resúmenes salientes con íconos (+21%) o calculadoras (+28%, F-231; pictogramas con evidencia débil frente a texto solo en F-123).
- Formación: práctica espaciada supera práctica masiva (~15% más retención, meta-análisis de 317
  experimentos) — Universidad Vida aplica el hallazgo más replicado de la ciencia del aprendizaje.
- AIDA: simulación con feedback mejora conocimiento procedimental +14% y retención +9% en
  adultos en contexto laboral (meta-análisis de 65 estudios).
> *Este slide es el que separa el proyecto de "una intuición de diseño" a "decisiones con evidencia
> detrás" — vale la pena si Milagros valora rigor, no solo resultado.*

### Slide 7 — Impacto esperado de la V1 (con honestidad sobre qué es estimado)
- ↓ curva de aprendizaje / ↑ conversión de venta
- −25–40% ramp-up de asesores junior *(estimado — a validar en pilotos)*
- +20–30% agendamiento de citas *(estimado — a validar en pilotos)*
- Ahorro proyectado S/1.8M vía AIDA *(estimado)*
> *Etiqueta "estimado" visible en el slide, no solo en el habla — genera más confianza que ocultarlo,
> y conecta directo con el siguiente slide (los pilotos existen justamente para pasar de estimado a medido).*

### Slide 8 — Qué falta para cerrar la V1: los pilotos y el plan puente sin IA
Calibración inicial → prueba en campo → segunda calibración con esa evidencia → validación técnica
de que el copiloto de IA reproduce fielmente el modelo calibrado. *(Nota de actualización oct-2026, `proyecto-back-to-basics-ffvv-vida` §9: como el área de GenAI bloqueó el prototipo publicado en Vercel, el despliegue arranca con un **plan puente sin IA** — talleres + Playbook. Precisión 2026-12-11: la carga del Playbook en AIDA no está bloqueada por seguridad; depende de presupuesto y refactoring.)*
> *Mensaje clave: no se despliega a ciegas ni se frena el negocio por el trámite de IA — el modelo sale primero en talleres y se calibra con datos reales antes de escalar.*

### Slide 9 — Qué viene después (siguientes pasos, resumido)
1. Entrenamiento continuo (modelo por competencias + AIDA de piloto a herramienta diaria)
2. Escalar dentro de Vida (otros canales, mismo producto)
3. Transversalizar a AMI (metodología, no piezas de comunicación)
4. Mitigar el golpe de CUA: alertas de CRM + programa de referidos

### Slide 10 — El programa de referidos, con el matiz legal correcto
- Mecanismo: introducción cálida = prueba social + reciprocidad → mejor conversión que frío.
- Evidencia externa: asesores de seguros en EE.UU. ya migran a referidos por iniciativa propia
  (no solo por compliance) — aceptación orgánica esperable en la fuerza de venta.
- **Honestidad necesaria**: el referido reduce mucho el riesgo, pero el flujo debe seguir
  capturando consentimiento explícito en el primer contacto — se está validando con Legal.
- **Expectativa realista de volumen**: la evidencia externa (transición forzada de frío a opt-in
  en otros sectores) no muestra ningún caso sin contracción de volumen — la conversación correcta
  es "compensamos con mejor conversión/LTV", no "mantenemos el volumen intacto".

### Slide 11 — La pregunta para Milagros (el ask)
Formato claro de decisión — ejemplos según lo que realmente necesites de ella:
- ¿Aprueba el alcance de los 4 pilotos de calibración antes del despliegue completo?
- ¿Prioriza la reunión con GenAI para evolucionar AIDA de piloto a herramienta diaria?
- ¿Respalda la coordinación con el equipo dueño del CRM para las alertas de consentimiento?

### Slide 12 — Resumen de una línea (cierre)
"Back to Basics no es un proyecto de contenido — es la respuesta al riesgo legal más urgente del
canal (ya con precedente en el sector) y a la única palanca de negocio que la evidencia externa dice
que sigue funcionando: el asesor humano bien entrenado y bien protegido legalmente."

---

## Notas de honestidad para ti (no van en el deck)

- Las cifras más fuertes que tienes (penetración, desconfianza, Ley 32323, Pacífico Seguros,
  Corea del Sur) son de rigor A/B — puedes defenderlas si alguien pregunta la fuente.
- Las cifras de impacto interno (ramp-up, agendamiento, ahorro AIDA) son estimados internos, no
  validados externamente — trátalas así en la conversación, es más creíble que presentarlas como
  hechos.
- El punto del referido como "solución legal completa" es el que más fácil te puede cuestionar
  Legal/Cumplimiento — llévalo ya matizado, no esperes a que te lo corrijan en la sala.
- Si quieres, en el siguiente paso puedo armarte el deck HTML on-brand (Editorial Presentations)
  con este contenido usando `/presentaciones-rimac` — este documento es el contenido validado, ese
  sería el siguiente paso de producción visual.
