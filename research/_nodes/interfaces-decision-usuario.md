# Interfaces e IA: qué ayuda al usuario a decidir mejor y qué solo le gusta

> Nodo nacido el 2026-12-31 al partir el índice de diseño ([[tendencias-diseno-innovacion]], antes «Tendencias en diseño e innovación»), el nodo de innovación y las confrontaciones de hipótesis de [[diseno-producto-digital]]. Las secciones conservan su numeración original, así que referencias como «§11.3» siguen valiendo; la tabla de dónde quedó cada sección está en el índice.
> Fecha de elaboración: 2026-07-26 (como secciones del nodo de tendencias) · Última actualización: 2026-12-31 (partición) · Versión: **v1.0 (partición)**
> Pregunta: **¿Qué decisiones de interfaz cambian lo que la persona entiende y elige, y cuáles solo mejoran la preferencia declarada?**
> Contiene: §2.1 (dark patterns, claridad, accesibilidad), §2.2, §2.6, §2.9, §10.1, §11.1, §11.4 y §13.4. Hipótesis H3, H4, H7, H8, H33 y H36. Reglas C8 a C10 y C12 a C15.
> Fuentes en `research/fuentes/codice.md` (consultable con `/codice`). Se sigue enriqueciendo con `/trinidad`: confrontar el tablero (§6) antes que buscar novedad.

## 1. Resumen ejecutivo

**En una frase:** La evidencia más fuerte del poder de una interfaz es su capacidad de daño; para ayudar a decidir, lo que funciona es hacer verificable la salida y claro el contenido, no explicar más ni adaptar la pantalla sola.

- 🔬 **Daño medido, valor por probar**: los dark patterns casi cuadruplican la aceptación de un plan dudoso en un experimento con muestra representativa (F-241). Es la evidencia causal más fuerte del poder del diseño, y es sobre daño (C14).

- 🤖 **Confianza en la IA**: la explicación genérica no calibra la confianza y puede producir sobreconfianza; lo que la calibra es que la salida se pueda verificar y que haya fricción solo donde la tarea es difícil (F-242 a F-246; C8).

- 🧩 **Generative UI**: gana en preferencia declarada de una sola sesión y falla en prevención de errores, recuperación y consistencia; nadie ha medido el uso repetido (F-380 a F-386; H3).

- 🔎 **Claridad antes que ornamento**: buena parte del efecto de la estética es facilidad de procesamiento (F-249), y simplificar no es regla general: la sobrecarga de opciones casi no aparece al agregar estudios (F-119).

## 2. 🔬 Pista empírica/teórica (seeker)

### 2.1 Lo documentado

- **Dark patterns: efecto causal grande, medido experimentalmente.** Aceptación de un plan dudoso:
  **11,3% (control) → 25,8% con dark patterns leves → 41,9% con agresivos** (~4x) en experimento
  aleatorizado con muestra ponderada por censo, N=1.773 (Luguri & Strahilevitz, 2021 — F-241). Los
  agresivos generan backlash; los leves no. **La evidencia más fuerte del "poder del diseño" es
  sobre su capacidad de daño, no de valor** — un hecho que la industria del diseño rara vez cita.
  La susceptibilidad es transversal: los proxies clásicos de vulnerabilidad (ingreso, edad)
  explican poco (F-251).

- **Claridad > ornamento.** La correlación estética-usabilidad percibida **cae de r=0,79 a r=0,34
  al controlar por fluidez de procesamiento** (Preßler et al., 2023 — F-249): buena parte del
  "efecto estética" es en realidad *facilidad de procesamiento*, no belleza. El caso Liquid Glass
  de Apple lo valida en el mundo real (F-272): pérdida de contraste y jerarquía degradada, caída de
  calificaciones de accesibilidad, y corrección posterior por la propia Apple.

- **Accesibilidad dejó de ser argumento de ROI (F-264) y pasó a ser obligación con sanción**: el European
  Accessibility Act es exigible desde el **28 de junio de 2025**, con primeras demandas en Francia
  en noviembre de 2025 (F-265).

### 2.2 Interfaces con IA: confianza, explicabilidad y adaptación

Es aquí donde el desfase entre discurso y evidencia es mayor, y donde hay hallazgos accionables
contraintuitivos:

- **Explicabilidad → confianza: correlación significativa pero *moderada*.** Meta-análisis PRISMA
  de **90 estudios** (Atf & Lewis, 2025 — F-242): los propios autores concluyen que la
  explicabilidad **no es el factor único ni predominante** de la confianza. Refuta la premisa
  implícita de casi todo el discurso de "capas de transparencia de IA" de los reportes de tendencias.

- **Explicaciones ≠ mejor decisión conjunta.** Las explicaciones **no** produjeron desempeño
  complementario humano-IA: subieron la precisión cuando la IA acertaba y la bajaron cuando erraba
  — firma diagnóstica de **sobre-confianza**, no de calibración (Bansal et al., 2021 — F-244). La
  teoría explicativa: las explicaciones solo sirven **en la medida en que permiten verificar** la
  corrección de la predicción, y en la mayoría de contextos no lo permiten (Fok & Weld, 2024 —
  F-243).

- **Pero la sobre-confianza es estratégica, no inevitable.** Las explicaciones **sí** reducen
  sobre-confianza y mejoran precisión **solo en tareas difíciles**; en tareas fáciles o medias no
  hay diferencia frente a mostrar solo la predicción (Vasconcelos et al., 2023 — 5 estudios, N=731 —
  F-246). Las *cognitive forcing functions* también reducen sobre-confianza, con costo en
  satisfacción y carga percibida (Buçinca et al., 2021 — F-245).

- **⭐ Síntesis accionable**: añadir "explicabilidad" genérica **no calibra la confianza**. Lo que
  la calibra es (a) hacer **verificable** la salida, (b) introducir **fricción deliberada donde la
  tarea es difícil**, (c) **no ponerla donde la tarea es fácil**.

- **La adaptación automática de interfaces ya fue probada y perdió, hace 20 años.** Menús
  **estáticos** significativamente más rápidos que los **adaptativos**; los **adaptables** (control
  del usuario) superaron a los adaptativos (control del sistema); y la alta precisión de adaptación
  **reduce la conciencia del usuario sobre el conjunto completo de funciones**, dañando la
  aprendibilidad (Findlater & McGrenere, 2004/2010 — F-247). La adaptación lenta ayuda; la rápida
  perjudica.

- **Este es el mayor punto ciego del discurso 2026**: "la interfaz se genera de nuevo para cada
  usuario en cada turno" es la versión extrema de la adaptación rápida controlada por el sistema
  que la literatura ya identificó como perjudicial.

- **Más personalización no es mejor**: bajo saliencia de privacidad, la personalización con datos
  personales **no supera al mensaje genérico** y es peor que la contextual moderada (F-253);
  evidencia de campo confirma que el consejo de IA personalizado puede reducir la compra por
  intrusividad percibida (F-254). Relevante directamente para seguros.

### 2.6 🌉 Puente de evidencia con nodes vecinos y fuentes de rigor A/B no citadas (iteración 5c, 2026-10-02)

*Añadido para trazar con fuentes de rigor A/B afirmaciones que el node sostenía con material C/D/E, y para integrar los huérfanos de cita del propio dominio. Cada fuente se cita **por la función que cumple**, no como decoración; se leyeron las fichas del ledger, no los textos completos.*

**Interfaces conversacionales y generativas (refuerza C9 y C15, H3, H33)**

- La GUI clásica superó al chatbot en atractivo y satisfacción; el chatbot solo se prefirió ante cambios de plan (*Chat or Tap?*, F-250, 🟢A): contraevidencia al supuesto de que la interfaz conversacional es intrínsecamente mejor.

- Un sistema de UI generativa/maleable se evaluó con estudio cualitativo y exactitud técnica (91,5%/96,9%) **sin línea base de desempeño del usuario** (F-248, 🟢A): ejemplo de manual de lo que C15 manda preguntar (¿qué se midió?). Las interfaces de sistemas de IA generativa muestran además fallas sistemáticas de usabilidad, como débil prevención de errores y falta de atajos (F-255).

- Las explicaciones de IA aportan una ganancia **pequeña** sobre la sola predicción (meta-análisis de 2026, F-498, 🟢A) y la fricción cognitiva reduce la sobre-confianza más que la XAI convencional, con costo de aceptación (F-502, 🔵B): matiza C8 en ambos sentidos. La adulación de los modelos mejora la calificación del usuario mientras degrada su juicio (F-488, 🔵B, preprint): satisfacción no es calidad. *(Detalle en [[conducta-humano-ia|Conducta humano-IA]].)*

- Base técnica del fenómeno que el gremio llama *sameness* estética: la homogeneización o *mode collapse* de los modelos (F-285, 🟡C: preprint; rigor corregido 2026-10-04).

**Claridad y decisión (refuerza C12 con su límite)**

- Las ayudas de decisión (IPDAS) mejoran conocimiento y reducen el conflicto decisional (F-122, 🟢A) y los pictogramas mejoran la comprensión del riesgo frente al texto solo, con evidencia débil (F-123, 🟢A; ⚠️ *corregido 2026-10-03: antes decía que la frecuencia supera al porcentaje, lo que F-123 no prueba*): la claridad tiene respaldo experimental.

- **Pero simplificar no es regla general:** el efecto de *choice overload* es prácticamente cero al agregar 50 estudios (F-119, 🟢A), es condicional a moderadores (F-120, 🟢A) y su estudio fundacional no replica de forma consistente (F-121, 🟢A).

### 2.7 🔁 Búsqueda de evidencia A/B nueva (iteración 5d, 2026-10-02)

- **Generative UI contra una línea base humana (refuerza H33 y C15).** En un estudio intra-sujetos (N=62), las interfaces crudas generadas por IA tuvieron mayor carga cognitiva y menor facilidad de tarea que las diseñadas por humanos; las optimizadas con prompts mejoraron pero siguieron distinguibles de la referencia humana (F-513, 🔵B). Es la comparación con línea base humana que le faltaba a F-476.

- **Dark patterns y accesibilidad: de la evidencia al costo (refuerza C14).** El acuerdo de la FTC con Amazon por US$2.500 M incluyó cambios obligatorios en las interfaces de alta y baja (F-511, 🟡C); el primer año del EAA dejó la primera sentencia (Carrefour, jun-2026) pero **ninguna multa en la UE** (F-512, 🟠D). *Matiza la fila de §5 sobre accesibilidad: la obligación está documentada, la sanción efectiva aún no.* Ambas fuentes son de rigor bajo (firmas jurídicas, blogs de proveedores).

### 2.8 🔁 Iteración 5e (2026-10-03) — lectura nueva de literatura A/B y una corrección

**Personalización y privacidad (acota C10).** Con la privacidad activada, la personalización con datos personales no supera al mensaje genérico y es peor que la contextual moderada (F-518, 🔵B); pero en promedio los anuncios personalizados superan a los genéricos y el canal de la relevancia pesa más que el de la intrusividad (F-519, 🟢A). **C10 se mantiene, condicionada a que la privacidad esté saliente.**

**Accesibilidad.** Sin mejoras de accesibilidad, el compromiso cognitivo de usuarios sin discapacidad decae con el tiempo (F-523, 🔵B): respalda la accesibilidad como mejora general. *Una cifra de "23% más tráfico orgánico por cumplir WCAG" viene de un blog de proveedor y **no se usa**.*

### 2.9 🌉 Fundamentos conductuales y de evaluación: fuentes A/B ya registradas que sostienen reglas de diseño (iteración 5f, 2026-10-03)

*Cierra el hueco más grande de la base de evidencia del node: lo que el diseño **supone** sobre decisión, comprensión, consentimiento y confianza descansaba en fuentes que el ledger ya tenía (de otros nodes) pero que este no citaba. Cada fuente se cita **por la función que cumple**; se leyeron las fichas del ledger, **no** los textos completos (declarado igual que en §2.6). Citar no es validar: son fundamentos, no pruebas de que un patrón de diseño concreto funcione.*

**Decisión y encuadre: qué hace el diseño cuando presenta una elección (sustenta C1, C2 y C12)**

- El ancla arbitraria sesga el juicio numérico incluso cuando se sabe irrelevante (F-220, 🟢A) y sesga el juicio de precio del consumidor (F-175, 🟢A): el orden y la prominencia de un precio en una interfaz son decisiones de diseño con efecto, no neutras.

- Las pérdidas pesan más que ganancias equivalentes (F-221, 🟢A; ⚠️ *corregido 2026-10-03: decía "~2:1"; el paper de 1979 no da esa cifra*) y decisiones lógicamente equivalentes cambian según el encuadre (F-222, 🟢A); lo que se posee se valora más (F-223, 🟢A). Son el mecanismo de por qué el texto de una oferta o un aviso no es decoración.

- La prueba social pesa más bajo incertidumbre (F-224, 🟢A) y la información fácil de procesar se percibe como más verdadera y confiable (F-225, 🟢A): **es el mecanismo detrás de la fluidez de H7** (ver su estado actualizado).

- La capacidad de procesamiento es limitada y la carga alta degrada el desempeño incluso en expertos (F-228, 🟢A); la motivación subyacente predice la conducta sostenida mejor que la categoría demográfica (F-230, 🟢A) y la segmentación demográfica explica poco de la conducta financiera (F-229, 🟢A): **límite a diseñar "por perfil"**.

- Los consumidores de seguros sufren miopía y *narrow framing* (F-3, 🟢A).

**Claridad y divulgación: más información no es más comprensión (sustenta C12 con su límite)**

- Los consumidores no entienden los términos de su seguro de salud (F-6, 🟢A; F-7, 🔵B: 72% sabe qué es el deducible, pero solo 51% sabe calcular cuánto pagará con él). *Corregido 2026-10-04: decía '~4% acertó las 10 preguntas en 2014', cifra de Policygenius mal atribuida a KFF.*

- Aun con divulgación clara y saliente el cambio de producto fue rarísimo (F-9, 🟢A) y los mandatos de "explicar mejor" fallan de forma sistemática (F-10, 🟢A): **comprensión ≠ conducta**.

- Lo que sí movió la comprensión del seguro de vida: hacer saliente lo importante con resúmenes e íconos (+21%) y combinar lenguaje simple con calculadoras (+28%); simplificar solo el lenguaje no bastó (F-231, 🔵B). La información bien estructurada ayuda; la abundante no (F-124, 🔵B).

- La publicidad de precio engañosa o incompleta reduce confianza en la fuente **y** disposición a comprar (F-176, 🟢A).

**Consentimiento y datos: el diseño como instrumento de captura (sustenta C14, H8 y el vínculo con F-241)**

- Conceder una petición pequeña eleva la aceptación de una grande (F-141, 🟢A); ordenar los campos de menor a mayor intrusión y repartirlos en páginas aumenta la divulgación (F-142, 🟢A); repetir el pedido sube la divulgación **sin que cambie la preocupación declarada** (F-143, 🟢A). La intención de privacidad no predice la conducta de divulgación (F-144, 🟢A): una pantalla de consentimiento mide diseño, no actitud.

- Los *defaults* se perciben más amenazantes a la libertad que las recomendaciones y el encuadre de "experto" reduce la reactancia (F-337, 🟢A, dominio transferido); el consejo digital cambió la disposición a pagar en un RCT de seguros de salud (F-338, 🟢A); y el encuadre *opt-out* **no** superó al *opt-in* en enrolamiento (F-357, 🟢A): no existe una "táctica probada" de default universal.

- Los incentivos financieros producen mejoras modestas y de corta duración (F-100, 🟢A).

**Persuasión e interacción con IA (sustenta C8, C9 y la regla CH1 de [[conducta-humano-ia]])**

- El post-entrenamiento y la estrategia retórica elevan la persuasión de modelos hasta 51% y 27% (F-489, 🟢A), y los mensajes de LLM persuaden en temas de política pública (F-490, 🟢A); **pero** el microtargeting con LLM no superó a un mensaje genérico bien hecho (F-499, 🟢A). La mayor confianza en la IA se asocia con menos pensamiento crítico **declarado** (F-492, 🔵B, solo autorreporte).

- El sesgo de automatización está documentado en sistemas de apoyo a la decisión, con la confianza en el sistema y la dificultad de la tarea como mediadores (F-60, 🟢A; F-61, 🔵B — tesis doctoral). En Países Bajos la confianza en el asegurador como comprador de atención es razonable pero frágil, y el problema es que el consumidor no tiene información para juzgarlo (F-334, 🟢A; ⚠️ *corregido 2026-10-03: decía que desconfían por conflicto de interés percibido*) y existe una escala validada para medirlo (F-335, 🟢A). *Lectura completa del 2026-12-28:* en la encuesta neerlandesa (708 adultos de un panel representativo, 2022), solo 19% confía mucho en cómo el asegurador compra atención, 44% confía de forma razonable y 28% poco o nada; solo 8% cree que el asegurador es transparente sobre cómo compra y 69% cree que busca lucro, aunque casi todos son sin fines de lucro (F-334). La escala de Zheng y colegas tiene 13 ítems (9 en la versión corta) y un solo factor, con alfa de 0,95; se probó con 400 asegurados por teléfono en el área de Detroit, y quien piensa cambiar de plan confía menos (2,72 frente a 3,64 sobre 5) (F-335). Es una sola ciudad de EE. UU. y una tasa de respuesta de 42%.

**Cómo se evalúa una interfaz conversacional (sustenta C15: preguntar qué se midió)**

- La satisfacción se separa en éxito de tarea y costo de la interacción (PARADISE, F-147, 🟢A); la experiencia subjetiva se mide con instrumentos validados (SASSI, F-148, 🟢A; BUS-11 para chatbots de atención al cliente, F-150, 🟢A); la aceptación en seguros tiene condiciones necesarias y atributos que pesan distinto (F-153, F-154, 🟢A).

- Medir solo precisión es la métrica equivocada para chatbots médicos (F-44, 🟢A); el LLM-juez puntúa respuestas con criterios explícitos (G-Eval, F-156, 🟢A) y su método tiene sesgos medidos de posición y longitud (F-159, 🟢A): usar un juez automático sin esa calibración repite el error de C15.

**Lo que este puente no hace:** no añade evidencia causal nueva sobre ninguna hipótesis del tablero (los estados cambiados en 5f se justifican en cada fila), y varias de estas fuentes vienen de dominios vecinos (seguros, salud, política) — su transferencia a producto/UX es una **inferencia del node**.

## 5. ⚖️ Síntesis: escala de madurez de evidencia

Esta tabla es el **entregable operativo** del node. Cada iteración la actualiza.

| Tendencia | Estado | Base |
|---|---|---|
| **Dark patterns mueven conducta económica** | 🟢 Documentado (causal) | F-241, F-251 |
| **Accesibilidad como obligación legal (UE)** | 🟢 Documentado (normativo) | F-265 |
| **Claridad/fluidez > ornamento** | 🟢 Documentado | F-249, F-272 |
| **Explicabilidad de IA aumenta confianza** | 🟡 Parcial — sobrevendido (efecto moderado) | F-242 |
| **Explicaciones mejoran la decisión humano-IA** | 🔴 Contradicho en su forma general | F-243, F-244, F-246 |
| **Generative UI: *gusta más* que el texto plano** | 🟢 Documentado (preferencia declarada, sesión única) ⬆️ *iter. 2* | **F-380, F-381** |
| **Generative UI: *funciona mejor*** | 🔴 Contradicho en los atributos de soporte ⬆️ *iter. 2* | **F-382, F-384** + F-247 |
| **Generative UI / interfaces generadas por LLM (como paradigma)** | 🔴 Propuesta sin respaldo independiente | F-247, F-256, F-258, F-260, **F-383, F-385, F-386** |
| **Agentic UX** | 🔴 Hype declarado por sus propios autores | F-261 |
| **Spatial computing como tendencia de diseño** | 🔴 Hype (~5% de diseñadores construye para ello) | F-279 |
| **Personalización con IA a escala** | 🔴 Contradicho / condicional (efecto backfire) | F-253, F-254 |
| **Rediseño expresivo mejora fluidez Y estética a la vez** | 🟢 Documentado (experimental, CHI 2026) ⬆️ *iter. 3* — complica la dicotomía "claridad *contra* ornamento" | **F-403** |

#### Filas agregadas desde la iteración 5 *(en el nodo original, bajo el dominio de innovación)*

| Tendencia / afirmación | Estado | Base |
|---|---|---|
| **Interfaces generativas: la justificación de diseño que declaran no coincide con lo que implementan ('Design Theater')** | 🟡 Plausible (preprint con benchmark; sin arbitraje verificado) ⬆️ *iter. 5* | **F-475** |
| **Generative UI gana en usabilidad percibida (SUS 84 vs. 54)** | 🟡 Preferencia/percepción de sesión única, emisor interesado, línea base débil ⬆️ *iter. 5* | **F-476** |

## 6. 🧪 Tablero de hipótesis vivas

**Este es el corazón iterativo del node.** Cada corrida debe intentar mover al menos una fila.
Estados: `abierta` · `respaldada` · `refutada` · `parcial` · `cerrada sin veredicto` (no se puede falsar con recursos al alcance; se retira del tablero activo y se reabre solo si aparece la prueba que pide su última columna; añadido el 2026-12-11).

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H3** | En tarea repetida a lo largo de ≥5 sesiones, la **generative UI** dará **peor** tiempo de tarea y **peor** aprendibilidad que una UI estática equivalente, aunque gane en preferencia declarada en la sesión 1 | ⬆️ **`parcial`** *(iter. 2)* — **la mitad de la predicción está confirmada y la otra mitad sigue sin medirse.** Confirmado: gana en preferencia de sesión única (hasta 72%, F-381; F-380). Confirmado indirectamente: falla justo en prevención de errores, eficiencia de uso, recuperación y ayuda (F-382), y **produce interfaces distintas ante el mismo prompt incluso en ejecuciones repetidas de la misma herramienta** (F-384) — la inconsistencia que destruiría la aprendibilidad ya está medida. Sigue abierto: **nadie ha corrido el estudio longitudinal** | Estudio longitudinal independiente entre-sujetos. ⚠️ **Tras 3 iteraciones sigue sin existir.** Lo más cercano hallado en la iter. 3 no califica: F-399 compara condiciones en horizonte corto, F-400 (DIS 2025, N=37) es formativo/cualitativo. Tres barridos independientes con términos distintos y cero resultados **ya no es azar de búsqueda: es una propiedad del campo** (C7) |
| **H4** | Añadir explicación ("¿por qué veo esto?") **no** mejora precisión ni calibración en decisiones de **baja** dificultad; **sí** en alta | `parcial` — respaldada por F-246 en laboratorio, sin replicar en dominio aplicado | RCT con dificultad manipulada en recomendación de producto financiero/seguros |
| **H7** | En un A/B real, las variantes que aumentan **fluidez** (contraste, jerarquía, menos elementos) superarán a las que aumentan atractivo estético sin aumentar fluidez | ⬆️ `parcial` *(iter. 5f, 2026-10-03)* — **la dicotomía, tal como se formuló, no se sostiene; se reformula.** La fluidez es un mecanismo de la valoración estética y de la confianza (F-225, 🟢A, §2.9), de modo que fluidez y estética no son factores independientes que 'compiten'. F-403 (CHI 2026, N=48, Material 3 vs. Material 3 Expressive) encuentra fijación 33% más rápida, tarea 20% más rápida **y** mejores calificaciones: fluidez y estética **subieron juntas**. En sistemas maduros no suelen ser un trade-off. **Reformulación propuesta para la iter. 4: no "¿cuál gana?" sino "¿en qué condiciones se sacrifica una por la otra?"** (el caso conocido sigue siendo Liquid Glass, F-272) | Experimento de campo que manipule las dos variables de forma independiente |
| **H8** | En Perú, donde la causa #1 de desconfianza en seguros es la falta de información *(⚠️ premisa corregida el 2026-12-08: según la encuesta de la SBS de 2023, quien desconfía cita sobre todo que no cumplen el servicio ofrecido, 47%; la falta de información pesa entre los indecisos, 43% [F-1]. La hipótesis sigue en pie para ese grupo)*, la exposición a patterns de *hidden information* predecirá desconfianza en aseguradoras **con más fuerza que las variables demográficas** | `abierta` — **el puente más directo con el resto del proyecto** | Experimento sobre muestra peruana replicando Luguri & Strahilevitz |

### Hipótesis abiertas desde la iteración 5

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H33** | **Los estudios de generative UI que ganan en usabilidad percibida la miden en sesión única y con una línea base débil; los que miran fidelidad de implementación encuentran brechas grandes** | `abierta` *(iter. 5)* — F-476 (Google; SUS 84 vs. 54, línea base 'Pobre') vs. F-475 (Design Theater: ~25% de justificaciones no implementadas, 34% en lo funcional) | Replicación independiente con ≥5 sesiones, línea base diseñada por humanos y medición de tiempo de tarea (también falsaría H3) |
| **H36** | **Diseñar el recorrido como órbitas mejora la conversión frente a un embudo lineal.** Predicción: un recorrido con memoria entre canales y una etapa post-compra diseñada convierte más y pierde menos clientes en el reingreso que uno pensado como embudo | `abierta` *(nueva, addendum 5j, 2026-10-11)* — solo evidencia cualitativa de viajes (F-880, diario de 211 sesiones) y la cifra de 78% de búsqueda post-reserva (F-876) | Prueba A/B en un flujo digital de seguros: con memoria entre canales y seguimiento post-compra frente al flujo actual; medir abandono en el reingreso y conversión |

## 7. 🧭 Criterio e intuición acumulada

Reglas de decisión destiladas de la evidencia. **Se usan sin volver a consultar las fuentes.**
Una regla solo asciende aquí cuando sobrevivió al menos a una búsqueda adversarial explícita.

**Sobre diseñar con IA**

- **C8 — La explicabilidad genérica no calibra la confianza; la verificabilidad sí.** Poner "¿por
  qué veo esto?" en todos lados aumenta la confianza *con independencia de la calidad de la
  explicación* — es decir, produce sobre-confianza. Lo que funciona: hacer la salida **verificable**,
  poner **fricción deliberada donde la tarea es difícil**, y **no ponerla donde es fácil**.
  *Base de evidencia (iter. 5, trazabilidad):* F-242, F-243, F-245, F-246.

- **C9 — Sospechar de la interfaz que se reconfigura sola.** Hay 20 años de evidencia de que la
  adaptación rápida controlada por el sistema pierde frente a lo estático, y de que **adaptable**
  (control del usuario) le gana a **adaptativo** (control del sistema). La generative UI es la
  versión extrema de lo que ya falló. Consistencia y aprendibilidad son el costo oculto.
  *Base de evidencia (iter. 5, trazabilidad):* F-247, F-384.

- **C10 — Más personalización no es mejor cuando la privacidad está saliente.** La personalización
  con datos personales puede rendir **peor** que el mensaje genérico si el usuario está atento a la
  privacidad. Directamente relevante para seguros, donde el dato es sensible por definición.
  *Base de evidencia (iter. 5, trazabilidad):* F-254, F-253.

**Sobre estética**

- **C12 — Claridad antes que ornamento, con evidencia.** El "efecto estética-usabilidad" se reduce a
  menos de la mitad al controlar por fluidez de procesamiento: buena parte de lo que se atribuye a la
  belleza es en realidad **facilidad de procesamiento**. Liquid Glass es la demostración de que ni la
  organización con más recursos de diseño del mundo es inmune.
  *Base de evidencia (iter. 5, trazabilidad):* F-249, F-272.

- **C13 — El anti-diseño sin disciplina destruye la usabilidad.** Brutalismo con grilla clara ≠
  anti-diseño caótico; el segundo llegó a 8-10% de éxito de tarea en páginas densas de información.
  *Base de evidencia (iter. 5, trazabilidad):* F-297.

**Sobre cómo leer la evidencia de una tecnología nueva** *(ascendidas en la iteración 2)*

- **C15 — Preguntar siempre qué se midió: preferencia, desempeño o consecuencia.** Toda la evidencia
  favorable a la generative UI mide **preferencia declarada en sesión única, contra una línea base
  débil** (texto plano) y producida por quien vende la tecnología; toda la evidencia desfavorable
  mide **atributos de soporte** (prevención de errores, recuperación, ayuda, eficiencia) y
  **consistencia**. No se contradicen: miden cosas distintas. La pregunta operativa ante cualquier
  claim de una tecnología de diseño es *¿esto es un dato de gusto, de desempeño o de consecuencia?*
  — y el discurso casi siempre presenta el primero como si fuera el tercero.
  *Base de evidencia (iter. 5, trazabilidad):* F-381, F-382.

**Sobre el poder del diseño**

- **C14 — La evidencia causal más fuerte del poder del diseño es sobre su capacidad de daño.** Los
  dark patterns casi cuadruplican la aceptación de un plan dudoso, en experimento aleatorizado con
  muestra representativa, y afectan a todos los grupos —los proxies clásicos de vulnerabilidad
  explican poco. Es el único punto donde la crítica teórica al diseño está empíricamente confirmada.
  **Leído en positivo: el diseño mueve conducta de verdad; lo que está mal probado es que la mueva
  hacia el valor.**
  *Base de evidencia (iter. 5, trazabilidad):* F-241.

## 10. 🔁 Iteración 2 (2026-07-29) — confrontación de las hipótesis heredadas

### 10.1 🔬 Generative UI: la evidencia llegó y se partió en dos mitades limpias

La iteración 1 clasificó la generative UI como 🔴 *propuesta sin respaldo independiente* y lo fundó
en literatura de hace 20 años (Findlater & McGrenere, F-247). En estos meses aparecieron **siete
piezas nuevas**, y el resultado no es que la clasificación estuviera mal: es que ahora se puede
partir el claim en dos, y cada mitad tiene un veredicto distinto.

**Mitad que gana — "gusta más":**

- El paper insignia (F-380, Leviathan/Valevski, Google) muestra preferencia humana abrumadora frente
  a la salida markdown de un LLM. ⚠️ Tres descuentos que el titular no lleva: es **preprint sin
  revisión por pares**, la línea base es **texto plano** (un rival deliberadamente débil), y **sus
  propios autores admiten que los resultados son peores que los de expertos humanos**, "al menos
  comparables en el 50% de los casos". Un 50% de empate contra un humano se está comunicando como
  una victoria.

- La versión peer-reviewed existe y es más seria: hasta **72% de preferencia** sobre interfaces
  conversacionales en tareas densas en información (F-381, Findings of ACL 2026). Sigue siendo
  **preferencia declarada en sesión única**.

**Mitad que pierde — "funciona mejor":**

- **138 pantallas** generadas por Figma, Banani y Stitch, evaluadas contra las 10 heurísticas de
  Nielsen (F-382, CHI 2026): baja tasa de soporte justo en **H5 prevención de errores, H7 eficiencia
  de uso, H9 recuperación de errores y H10 ayuda/documentación**. Es decir, **falla precisamente en
  los atributos que solo importan cuando el usuario vuelve** — y brilla en los que se juzgan de un
  vistazo. Esa es la firma exacta de un artefacto optimizado para la primera impresión.

- Una revisión sistemática (F-384) mide el defecto de base: **prompts idénticos producen interfaces
  sustancialmente distintas, incluso entre ejecuciones repetidas de la misma herramienta**. La
  inconsistencia **no es inmadurez del modelo: es una propiedad del paradigma**.

- La comunidad HCI produjo contrapeso publicado, no solo tuits: un position paper explícito
  *Against Generative UI* (F-383), el traslado del marco de deuda técnica oculta a las interfaces
  maleables (F-385), y un reencuadre útil de Microsoft Research (F-386): con generative UI **el
  objeto de usabilidad deja de ser la interfaz y pasa a ser el generador**.

⭐ **Lo que esto le hace a H3.** La hipótesis predecía: *gana en preferencia en la sesión 1, pierde
en tiempo de tarea y aprendibilidad a lo largo de ≥5 sesiones.* La primera mitad está **confirmada**.
La segunda no está confirmada — pero sus dos precondiciones causales (inconsistencia entre
ejecuciones, ausencia de andamiaje de error y ayuda) **ya están medidas**. H3 pasa a `parcial`.

⚠️ **Y el hallazgo negativo que vale tanto como los positivos:** tras dos iteraciones buscándolo,
**sigue sin existir un solo estudio longitudinal independiente de generative UI**. Toda la evidencia
favorable la producen los fabricantes y mide una sola sesión. Los autores de F-382 lo declaran ellos
mismos como limitación. **Un paradigma se está adoptando con evidencia que, por construcción, no
puede detectar su modo de falla principal.**

## 11. 🔁 Iteración 3 (2026-08-02) — la iteración en que el node se auditó a sí mismo

### 11.1 🔬 Tercera ausencia consecutiva: H3 y H6

**Generative UI (H3).** Tres búsquedas dirigidas ("longitudinal", "multi-session", "between-subjects
≥5 sesiones") y ningún estudio que califique. Lo más cercano: F-399, que compara cuatro condiciones
en horizonte corto (no repite tarea con la misma persona), y F-400 (ACM DIS 2025, N=37, journaling
de una semana), que es **formativo y cualitativo** — produce datos ricos sobre cómo los
profesionales usan la herramienta, pero **no compara generative UI contra UI estática en tiempo de
tarea ni en aprendibilidad**, que es lo único que movería la hipótesis.

**Design systems (H6).** Ninguna replicación independiente, por tercera vez. Lo que sí cambió es el
estatus del estudio existente: **F-259 dejó de ser preprint y fue aceptado en SBES 2026** (venue con
arbitraje por pares de la SBC). Sube el rigor del estudio; **no sube su generalizabilidad** — misma
muestra, misma empresa, sin devs externos. ⭐ *El campo institucionaliza el mismo estudio en vez de
replicarlo*, mientras sigue publicando calculadoras: F-425 usa el 135% de 2022 como método vigente
para "medir el ROI de un design system en 2026".

⚠️ **Lo que estas dos ausencias ya son.** Tres barridos independientes, con términos distintos, en
tres momentos distintos, y cero resultados en ambos casos. Eso deja de ser azar de búsqueda y pasa a
ser una **propiedad del campo**: se están adoptando dos paradigmas (interfaces generadas, design
systems como palanca de productividad) con una base de evidencia que, por construcción, no puede
detectar su modo de falla principal. Aplicando C7, la ausencia es el hallazgo — y a la tercera, es
un hallazgo sólido.

### 11.4 🔬 H7: la dicotomía puede estar mal planteada

**F-403** (CHI 2026, peer-reviewed, N=48, 10 apps, Material 3 vs. Material 3 Expressive) encuentra
fijación visual correcta **33% más rápida**, tarea **20% más rápida** **y** calificaciones más
positivas. Es decir: el rediseño mejoró **fluidez y estética a la vez**.

No es el experimento que H7 pide (aislar las dos variables), pero es informativo de otro modo:
sugiere que en sistemas de diseño maduros **fluidez y atractivo no suelen ser un trade-off**. La
formulación "fluidez *contra* ornamento" describe bien un caso de falla conocido (Liquid Glass,
F-272, donde el ornamento se comió el contraste) y mal el caso general. **C12 no se toca** —la
evidencia de que buena parte del "efecto estética" es fluidez de procesamiento sigue firme (F-249)—
pero **H7 necesita reformularse antes de seguir buscándola**: la pregunta útil no es *¿cuál gana?*
sino *¿en qué condiciones se sacrifica una por la otra?*

## 13. 🔁 Iteración 5 (2026-10-02) — confrontación de vencimientos

### 13.4 🔬 Generative UI (H3, H6, H33)

- F-476 (Google, 72 participantes): SUS 84 vs. 54 a favor de la interfaz adaptativa. **No mide uso repetido** y el control sale 'Pobre', lo que sugiere una línea base débil; el emisor tiene interés. Es la mitad "gusta más", ya documentada en §5.

- F-475 (*Design Theater*, preprint): ~25% de las justificaciones de diseño no se implementan, 34% en lo funcional. Refuerza que la interfaz generada y su discurso de diseño pueden divergir.

- **H3 y H6** no se mueven: nadie publicó el estudio de uso repetido ni la replicación independiente de design systems.

## Conexiones

- [[tendencias-diseno-innovacion|Diseño: mapa de dominios y dónde quedó cada sección]] — índice y criterio común del diseño: alcance, mapa de dominios, bitácora de iteraciones y dónde quedó cada sección.
- [[valor-diseno-innovacion-negocio|Diseño e innovación en el negocio: qué efecto está medido y qué cifras no se sostienen]] — nodo hermano de la misma partición.
- [[ia-trabajo-diseno|La IA y el trabajo del diseño: qué pasa con el empleo, la productividad y el gremio]] — nodo hermano de la misma partición.
- [[mercado-diseno-innovacion|Empresas de diseño e innovación: quién crece, quién cierra y qué publica]] — nodo hermano de la misma partición.
- [[diseno-producto-digital|Diseño de producto digital: qué cambios suben la conversión y la retención]] — las iteraciones 2, 3 y 5 que confrontan estas hipótesis salieron de allí; allí queda la evidencia de conversión y retención.
- [[material-visual-venta-consultiva|Material visual en la venta consultiva]] — la regla C12
  (fluidez > ornamento) y la hipótesis H7 son directamente aplicables a los flyers y ayudas visuales
  de ese node; y su evidencia sobre *choice overload* e *icon arrays* es el caso aplicado de lo que
  aquí se sostiene en general.
- [[evaluacion-calidad-agentes-conversacionales-ia|Evaluación de calidad de agentes conversacionales
  de IA]] — las reglas C8 y C11 (verificabilidad > explicabilidad; desconfiar del autorreporte) son
  criterios de diseño que ese node debería incorporar a su instrumentación de medición.
  ⬆️ *Iteración 2*: **C15 es la advertencia más directa para ese node** — la evidencia de generative
  UI muestra que un artefacto de IA puede ganar en **preferencia declarada** mientras falla en
  prevención de errores, recuperación y ayuda (F-382). Cualquier instrumento que mida satisfacción
  de un agente conversacional **sin medir recuperación de error mide la mitad optimista del
  fenómeno**.
- [[seguros-comportamiento-mundo-peru|Comportamiento, percepción y valoración frente a seguros
  (Mundo vs. Perú)]] — H8 conecta los dark patterns con la causa #1 de desconfianza en seguros en
  Perú (falta de información), que es un hallazgo central de ese node.
- [[evaluacion-calidad-agentes-conversacionales-ia|Evaluación de calidad de agentes conversacionales
  de IA]] — **H26 es una advertencia de instrumentación para ese node**. Si el escrutinio humano
  sobre salidas de IA **decae con la exposición acumulada** (F-407: +14,5 pp de aprobación a través
  de deciles de exposición), entonces cualquier esquema de evaluación con revisores humanos
  recurrentes **se degrada con el tiempo por construcción**, y una caída en la tasa de defectos
  detectados puede significar "el modelo mejoró" o "el revisor se acostumbró" — dos cosas opuestas
  que el instrumento no distingue si no rota revisores o no siembra casos de control.
- [[conducta-humano-ia|Conducta humano-IA]] — consolida y extiende la evidencia de su §2.2 (explicabilidad, sobre-confianza) con adulación, persuasión y descarga cognitiva, y mantiene allí las reglas RP1-RP5 derivadas de C8/C11.
- [[convergencia-psicologia-economia-ia|Convergencia psicología + economía + IA]] — confronta la tendencia de usuarios sintéticos en UX con la literatura (refutada para magnitudes y segmentos, útil para dirección) y documenta la IA como canal de descubrimiento de compras (F-634).
- [[fenomenos-psicologicos|Fenómenos psicológicos clásicos]] — capa contra la que confrontar la psicología del color (el efecto del rojo no replicó, F-680) y las "leyes" de UX que circulan en el gremio.
- [[transicion-venta-fria-a-opt-in|Transición de venta fría a venta opt-in: cómo lo hacen las organizaciones]] — comparten la evidencia sobre pedir datos de a poco (pie en la puerta, F-141 a F-143) y la paradoja de la privacidad (F-144); ese nodo la aplica a pasar de la venta en frío al permiso del cliente.
- [[glosario-seguro-vida-peru|Glosario de seguro de vida en lenguaje claro]] — comparten la evidencia sobre los límites de la divulgación y la simplificación en seguros (F-6, F-9, F-10, F-231); ese nodo la aplica a un glosario de cliente de seguro de vida.
- [[glosario-seguro-salud-peru|Glosario de seguro de salud en Perú]] — comparten la evidencia sobre los límites de la divulgación (F-6, F-9, F-10); ese nodo la aplica a un glosario de seguro de salud.
- [[modelo-salud-ia-farmacias-peru|Modelo de cobertura de salud: triage con IA + farmacias + atención humana (Perú)]] — comparten la evidencia sobre el sesgo de automatización (F-60, F-61); ese nodo la aplica al triage con IA en farmacias, donde un error del sistema aceptado sin revisar tiene costo clínico.
- [[futuro-asesores-seguros-venta-digital|¿Desaparecerán los asesores de seguros? Automatización, venta 100% digital y el rol del intermediario]] — ese nodo discute el futuro del asesor de seguros frente a la venta digital, con la misma evidencia sobre confianza en la IA y el caso Lemonade.
