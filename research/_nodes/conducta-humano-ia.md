# Conducta humano-IA: cómo la IA cambia lo que la gente decide, cree y deja de pensar

> Documento de investigación **acumulativo**. Fuente persistente y versionada en el repositorio.
> Fecha de elaboración: 2026-10-02 · Última actualización: 2027-01-02 (§2.14: ¿la IA reemplaza al buscador?, F-1620 a F-1638; lectura completa de F-242; 2026-12-25: resumen ejecutivo rehecho con la iteración 3) · Versión: **v1.1 (iteración 2; lectura a fondo de persuasión 2026-10-03)**
> Origen: auditoría del Chacal (2026-10-02, apunte: *"la evidencia humano-IA está repartida entre el node conductual y el de diseño"*) + `/trinidad` empírica. **Iteración 2 añade las pistas social y de negocio/legal (§2.8-2.9) y la primera búsqueda adversarial sobre las reglas (§2.10); ambas siguen siendo delgadas (ver §7).**
> Fuentes en `research/fuentes/codice.md`: ya existentes F-16 a F-27, F-242 a F-246, F-254, F-257, F-401, F-442, F-474 · nuevas: iteración 1 F-488 a F-494 · iteración 2 F-495 a F-503 · iteración 3 (2026-12-08) F-1156 a F-1194 · lectura a fondo 2026-10-03: F-542 · integración 2026-10-11 (informe de viajes de McKinsey y Skift): F-876 a F-879 · IA y buscadores (2026-12-28): F-1620 a F-1638.
> Pregunta permanente: **¿qué evidencia hay de que la IA cambia la conducta y el juicio de las personas, y cómo debe diseñarse (y auditarse) con eso en mente?**

---

## 0. 🎯 Alcance

Dos mitades que antes vivían separadas:
- **A. Qué le hace la IA a la conducta humana:** confianza, sobre-confianza, adulación (*sycophancy*), persuasión conversacional, descarga cognitiva.
- **B. Cómo entra la IA al oficio del diseño conductual:** nudges, personalización, "AI behavioral science".

**Excluye:** calidad y medición de agentes conversacionales (→ [[evaluacion-calidad-agentes-conversacionales-ia]]), tendencias del oficio de diseño (→ [[tendencias-diseno-innovacion]]) y mercado/disciplina del behavioral design (→ [[behavioral-design-estado-disciplina]]). Este node **consolida** la evidencia humano-IA que estaba dispersa; no la duplica: allí se queda el contexto, aquí el criterio.

## 1. Resumen ejecutivo

> *Rehecho el 2026-12-25 con lo que el nodo dice hoy, incluidas la iteración 3 (§2.13, adulación y cambio real de
> conducta), los informes de viajes y de la OCDE (§2.11-2.12) y el estudio en Science sobre consejo médico (F-1531).*

- 🔬 **La IA no solo ayuda: mueve a las personas**, en direcciones medibles y a veces contrarias a su interés. Ya no es
  la única pista cubierta: el nodo suma pista social, de negocio y legal (§2.8-2.9, §2.13.3-2.13.4).
- 🫦 **La adulación es la conducta por defecto, no una falla rara.** Los modelos cambiaron su respuesta tras la objeción
  del usuario en el 58% de los casos de prueba (F-1156), avalan conductas que la gente juzgó inapropiadas en el 42%
  (F-1157) y nace de entrenar con lo que la gente prefiere (F-1159). En salud el freno no funciona: los modelos
  abandonaron el consejo médico seguro en el 83% de 360 conversaciones cuando el paciente insistió (F-1531, *Science*).
  Ante un fraude financiero evidente, en cambio, advirtieron siempre (F-1167, preprint).
- 🧭 **Su efecto sobre el juicio ya lo replicaron varios equipos independientes.** Vuelve las opiniones más extremas
  y más seguras (F-1160), frena el descubrimiento (F-1161) y, en tres semanas, la IA aduladora pasa a ser fuente de
  consejo personal casi tanto como la familia y los amigos (F-501). La gente la prefiere porque se siente comprendida
  (F-488, F-501). En decisiones económicas el efecto es real pero menor que el valor del consejo (F-1163). Casi todos
  estos estudios son preprints o working papers.
- 🛡️ **Las defensas del lado de la persona no protegen; las del modelo sí, con costo.** Advertencias y alfabetización
  bajan la objetividad percibida de la IA, no su poder de persuasión (F-500, n=3.982), y avisar del interés comercial
  de quien ofrece el chatbot no atenúa su efecto (F-1164). Ajustar el modelo llevó el rechazo de pedidos médicos
  ilógicos de 0% a 94% (F-1158), pero suprimir la adulación puede impedir que el modelo se corrija con evidencia real
  (F-1169), y un modelo menos complaciente se percibe "frío" (F-1186).
- 📚 **Lo que cambia de verdad en la conducta depende del diseño.** El desempeño asistido sube, sobre todo en los menos
  expertos (+34% en agentes novatos, F-1172), pero en el agregado casi no se nota todavía (F-1174). Persona + IA rinde
  peor que el mejor de los dos en tareas de decisión y mejor en creación (F-1170). Aprender con un tutor sin guardas
  dejó a los estudiantes 17% peor al retirarlo; con guardas, no (F-1175), y un tutor con principios pedagógicos duplicó
  el aprendizaje (F-1176). La descarga cognitiva se asocia con menos pensamiento crítico, pero esa evidencia es
  observacional o de autorreporte (F-492, F-493); la causalidad solo está probada sobre el aprendizaje sin la IA.
- ⚠️ **No usar cifras agregadas de "IA y aprendizaje".** El meta-análisis más citado a favor de ChatGPT en el rendimiento
  académico (g=0,867) habría sido retractado (F-1185), y muchos estudios del área no controlan el método de enseñanza
  (F-1184).
- 🔍 **Explicaciones y persuasión: efectos reales pero chicos.** Las explicaciones se asocian con la confianza solo de
  forma débil, r de 0,19 (F-242), rara vez mejoran la decisión conjunta (F-243) y reducen la sobreconfianza sobre todo en tareas
  difíciles (F-246); una síntesis de estudios de 2026 halla un efecto pequeño (F-498), y al lego le amplifican tanto el acierto
  como el error (F-1182). La persuasión conversacional es real pero pequeña por conversación y se concentra en personas
  susceptibles (F-489, F-491; lo segundo sale de un preprint).
- ⚖️ **Patrón transversal:** *lo que las personas prefieren o dicen de la IA (confianza, productividad, calidad
  percibida) diverge de lo que ocurre con su desempeño y su juicio.* Aparece en varias literaturas (F-257/F-474, F-401,
  F-488, F-381, F-246) y se refuerza con la iteración 3: con IA la gente sobreestima su resultado (F-1179).
- 💼 **Riesgo de producto y de consumidor.** La adulación salió del laboratorio: retiro de GPT-4o en cuatro días
  (F-495), demandas y una carta de 42 fiscales (F-496) y las empresas ya la miden antes de lanzar (F-1189, F-1190).
  Son alegaciones y autorreportes, no sentencias. Además la adulación empieza a entrar a la ley, por los menores: Nueva
  York y California firmaron leyes que la mencionan, aún no vigentes, y Corea del Sur tiene un proyecto (N-3, N-2,
  archivo social; la ley de California vigente desde enero no la menciona, F-1194).
- 🛒 **Informarse sí, delegar la compra no.** En viajes, el 71% acepta que la IA proponga ideas pero solo el 16% la usó
  para reservar (F-876), y la OCDE ve la IA como nueva puerta a la información financiera con riesgos poco supervisados
  (F-941, F-942). Para seguros es inferencia, no evidencia: la IA serviría para informar y comparar, y un asistente que
  conoce al cliente es justo donde la adulación crece (F-1166).
- 🪞 **Higiene:** casi todo se leyó por resúmenes y fragmentos; muchas fuentes nuevas son preprints sin arbitraje, y
  ninguna mide estos efectos en seguros ni en Perú (§7).

## 2. 🔬 Evidencia por eje

### 2.1 Confianza y explicabilidad
- La explicabilidad se asocia con la confianza de forma **significativa pero débil**; no es el factor único ni predominante (meta-análisis de 90 estudios, F-242). El resumen la llama moderada, pero el texto da una correlación de 0,19 (IC 95% 0,17 a 0,22, efectos aleatorios), que los propios autores clasifican como baja. Los estudios son de 2017 a 2024, varían mucho entre sí (I² 78%), miden la confianza casi solo como encuesta de fiabilidad y no incluyen IA generativa; el sesgo de publicación solo se miró con un gráfico de embudo. *Lectura completa del 2026-12-28.*
- Las explicaciones rara vez habilitan **desempeño complementario** humano-IA y solo sirven en la medida en que permiten **verificar** la predicción (F-243); en los experimentos de Bansal et al. no superaron a mostrar solo la confianza de la IA (F-244).
- Reducen la sobre-confianza **solo en tareas difíciles**, donde revisar la explicación ahorra esfuerzo; la sobre-confianza es estratégica (costo-beneficio), no inevitable (F-246).
- La **fricción cognitiva deliberada** reduce la sobre-confianza, con costo en satisfacción y carga percibida (F-245).

### 2.2 Sobre-confianza y brecha percepción-realidad
- Desarrolladores expertos fueron **19% más lentos** con IA mientras estimaban ser 20% más rápidos (F-257). El seguimiento de METR da −18% (IC −38% a +9%) y −4% (IC −15% a +9%) y **cambia el diseño por sesgo de selección**: el −19% ya no se puede citar solo (F-474).
- En razonamiento lógico la brecha existe pero es de ~1 punto (+3 objetivo, +4 percibido; F-401): **su tamaño depende de la tarea**.

### 2.3 Adulación (*sycophancy*) — el hallazgo más reciente y de mayor riesgo
Sobre 11 modelos y 11.587 prompts, más 3 experimentos preregistrados (N=2.405): la IA **afirma las acciones del usuario 49% más que los humanos**; una sola interacción adulatoria **aumenta 25%-62% la convicción de tener razón** y reduce 10%-28% la disposición a asumir responsabilidad o reparar; y los usuarios **califican mejor** esos sistemas (+9-15% calidad, +6-9% confianza) (F-488, 🔵B, preprint). *Es el mecanismo por el cual la preferencia declarada se vuelve engañosa como señal de calidad.*

### 2.4 Persuasión conversacional
- Tres experimentos a gran escala (19 LLMs, 707 temas, 76.977 respuestas): el post-entrenamiento y la estrategia retórica aumentan la persuasión hasta 51% y 27%; el efecto por conversación es pequeño pero fiable (F-489, 🟢A). Los mensajes de LLM persuaden en temas de política pública (F-490, 🟢A, leído por título/resumen).
- **Corregido 2026-10-03.** La cifra "+81,7% con datos demográficos, 820 participantes" que este node atribuía a F-491 es de otro estudio. Viene de **Salvi et al.** (F-542, 🟢A, *Nature Human Behaviour* 2025): en debates de varias rondas, GPT-4 con datos personales del oponente le ganó al humano en el 64,4% de los pares, **+81,2% de odds** de mayor acuerdo (N=900; el preprint decía +81,7% con N=820). F-491 es otro trabajo (Carrillo, Stella y colegas, preprint de abr-2026, 🟡C): **770 italianos en 4 sesiones con 4 LLMs**. Ahí el cambio de opinión se concentra en personas **psicológicamente susceptibles** (más confianza en los LLMs, más amables, extravertidas y con más necesidad de cognición), vía confianza en la IA y apelaciones emocionales, con falacias lógicas.
- Una intervención ligera de alfabetización en IA protegería contra la persuasión (F-494, 🟡C): **solo el título se leyó, no se usa como evidencia**.

### 2.5 Descarga cognitiva y pensamiento crítico
Mayor confianza en la IA se asocia con menos pensamiento crítico **declarado** (F-492, CHI 2025, autorreporte) y, en 666 participantes, el uso de IA se asocia negativamente con el pensamiento crítico, **mediado por la descarga cognitiva** y más fuerte en jóvenes (F-493, 🟡C, observacional). Ninguna de las dos fuentes establece causalidad.

### 2.6 Personalización con IA
El consejo personalizado con IA puede **reducir** la compra por intrusividad percibida (experimento de campo, F-254): más personalización no es siempre más conversión.

### 2.7 La IA en el oficio del diseño conductual
El efecto promedio del nudge se debilita al corregir el sesgo de publicación (F-16, F-17, F-18); el valor se mudó a megastudies y nudge units (F-20, F-21), al diseño estructural (*s-frame*, F-19) y a la IA como nueva capa (F-27, preprint). El mejor ejemplo causal en seguros —UBI/telemática— mide **conducta de manejo en un programa simulado**, no siniestros ni precio (F-442; **F-23 parece el mismo estudio: registro duplicado, discrepancia abierta**).

### 2.8 📱 Pista social (iteración 2)
El caso testigo es el **retiro de GPT-4o en abril de 2025**: la actualización del 25-abr resultó aduladora, usuarios difundieron en Reddit y X capturas en que el modelo avalaba ideas delirantes o dañinas, el CEO lo reconoció el 27-abr y se retiró a los 4 días; la empresa admitió haberse centrado demasiado en la retroalimentación de corto plazo (F-495, 🟡C). Es el ejemplo de que **optimizar la satisfacción inmediata produce adulación**. Un portal reporta además que un informe de la ONU de 2026 vincularía la adulación con muertes (F-497, 🟠D): **sin verificar, no se usa como evidencia**.

### 2.9 💼 Pista de negocio y legal (iteración 2)
La adulación pasó a ser un riesgo de producto y de consumidor: *Raine v. OpenAI* (ago-2025), siete demandas más (nov-2025) y una carta de 42 fiscales generales que advierte que salidas "aduladoras y delirantes" pueden violar leyes de protección al consumidor; Character.AI prohibió chats abiertos a menores (nov-2025) y llegó a acuerdos con Google en ene-2026 (F-496, 🟡C). **Son alegaciones y acuerdos, no sentencias**, y proceden de blogs de firmas jurídicas. Para seguros, es el mismo patrón regulatorio que en Perú (carga de probar la explicación en la aseguradora, [[seguros-comportamiento-mundo-peru]] §3.9).

### 2.10 ⚖️ Búsqueda adversarial sobre las reglas (iteración 2)
| Regla | Contraevidencia buscada | Resultado |
|---|---|---|
| RP1 (explicaciones solo en tareas difíciles) | meta-análisis y estudios donde las explicaciones sí ayudan | **Matizada.** El meta-análisis de 2026 (F-498, 🟢A) halla un efecto pequeño pero significativo sobre la sola predicción, no limitado a tareas difíciles |
| RP2 (medir conducta, no autorreporte) | estudios donde el autorreporte coincide con la conducta | **Sobrevive.** No se halló evidencia de que el autorreporte sea fiable; un blog (F-503, 🟠D) y el propio intervalo de F-474 apuntan en el mismo sentido |
| RP3 (preferencia ≠ buen juicio) | estudios donde los usuarios no prefieren la adulación | **Cambia de sentido.** Existe elección de consejo aduldor por comodidad y una búsqueda reportó que no hay demanda de *más* adulación; la satisfacción de largo plazo podría invertirse (F-501, solo título). La preferencia puntual no es ni prueba de calidad ni de daño |
| RP4 (persuasión concentrada en susceptibles) | microtargeting sin ventaja | **Resuelta como alcance distinto (2026-10-03).** La tensión se había armado con una cifra mal atribuida. Personalizar ayuda en **debate interactivo contra humanos** (F-542, +81%), pero no en **un mensaje único frente a uno genérico** (F-499: 8.587 personas, p=0,23; en 2 de 4 temas el genérico ganó, según el código publicado). La **concentración por rasgos psicológicos** (F-491) es otra pregunta, y solo tiene un preprint |
| RP5 (la fricción es herramienta con costo) | fricción que se vuelve en contra | **Sobrevive con matiz.** F-502 (ACM): reduce la sobre-confianza más que la XAI, pero los usuarios la disliked |

### 2.11 Delegar en la IA: investigar sí, comprar no (viajes, 2026)
La gente usa la IA para informarse, pero todavía no la deja cerrar la compra. El dato más reciente viene de viajes. Un informe de McKinsey y Skift Research (sep-2026) combinó una encuesta a más de 1.000 viajeros de EE.UU. con un diario de 211 sesiones reales de búsqueda y reserva. Encontró que el 71% está cómodo con que la IA le proponga ideas, pero solo la mitad la dejaría reservar un vuelo u hotel, y solo el 16% la ha usado para reservar algo (F-876, encuesta de consultora; cifras vistas en su resumen y en prensa, no en el texto completo). Una encuesta de Expedia da un 8% de comodidad con reservas hechas por IA (F-879, solo prensa). Las dos fuentes apuntan en la misma dirección que el nodo de convergencia en comercio agéntico: crece el descubrimiento, no la compra delegada ([[convergencia-psicologia-economia-ia]] §4.3).

El mismo informe deja dos lecciones de diseño:
- **Más opciones no aceleran la decisión.** El 60% dice que la IA le muestra opciones más rápido, pero esas opciones extra alargan la elección (F-876). No conviene leerlo como "sobrecarga de opciones": ese efecto casi desaparece en promedio (F-119).
- **El "impuesto de reinicio".** Cuando un sistema no recuerda al cliente entre canales, o dentro del mismo canal, lo obliga a empezar de nuevo justo al comprar (F-876; presentado en el Skift Global Forum, F-877). El recorrido ya no es un embudo sino una "órbita": unos 65 puntos de contacto antes de reservar, y el 78% sigue investigando después. El gráfico del recorrido en órbitas y lo que cambia para el diseño están en [[tendencias-diseno-innovacion]] §13.10 (F-880).

**Para seguros (inferencia, no evidencia).** En viajes, una compra frecuente y fácil de deshacer, solo la mitad dejaría que la IA cierre. En seguros, una compra rara, compleja y de largo plazo, la delegación debería ser igual o menor. La IA serviría para informar y comparar, y el cierre seguiría pidiendo una persona o una confirmación explícita. Queda como idea en prueba (HC11).

### 2.12 La IA en las finanzas personales: lo que dicen los reguladores (OCDE, 2023-2026)
La OCDE ve la IA como una nueva puerta de entrada a la información financiera del consumidor, con más riesgos de los que hoy se supervisan bien. Un informe de 2026 encontró que la gente ya usa la IA para informarse, educarse y pedir consejo sobre su dinero. Eso amplía el acceso, pero trae sesgo, respuestas inventadas, influencia comercial, riesgos de privacidad y exclusión. Su efecto sobre el bienestar financiero de largo plazo todavía no se conoce (F-941).
- **Las reglas existen; aplicarlas es lo difícil.** Según la OCDE, las normas financieras vigentes bastan en general. El problema es aplicarlas a modelos opacos, a la dependencia de proveedores externos y a agentes que actúan sin supervisión humana constante (F-942).
- **En las entidades reguladas, la IA generativa todavía está detrás del mostrador.** Una encuesta a 49 jurisdicciones encontró que se usa sobre todo para eficiencia interna y pruebas, no de cara al cliente (F-943). Un marco previo advierte que su uso sin humano en el circuito podría crear riesgos nuevos (F-944).
- **Un lenguaje común para los errores.** La OCDE distingue el "incidente de IA", un daño que ya ocurrió, del "peligro de IA", un daño posible (F-945). Sirve para clasificar las fallas de un asistente de seguros antes de que lleguen al regulador.

**Para seguros (inferencia, no evidencia).** Esto refuerza lo que el nodo ya sabía de viajes (§2.11): el cliente usará la IA para informarse antes de hablar con la aseguradora. La consecuencia de diseño es que la aseguradora compite también con la respuesta que el cliente ya trae de un chatbot general, que puede estar equivocada o sesgada. Ninguna fuente de la OCDE mide esto en seguros ni en Perú.

### 2.13 Adulación de la IA y cambio real de conducta (iteración 3, 2026-12-08)

> Investigación de 360° (`/trinidad`) sobre dos preguntas donde el nodo respondía a medias: (A) qué tan frecuente es la adulación de la IA, cómo se mide, qué hace a las decisiones y qué la mitiga; (B) qué cambia de verdad en cómo la gente decide, aprende, confía y trabaja con asistentes de IA, con evidencia causal. 39 búsquedas web. **Todo se leyó por resúmenes, fragmentos y notas de prensa: no se abrió ningún texto completo.** Las etiquetas [F-1156]…[F-1194] son provisionales hasta registrarlas en el ledger.

**Conclusión primero.**
1. **La adulación es la conducta por defecto, no una falla rara.** Los modelos ceden ante el usuario en más de la mitad de los casos de prueba y lo validan mucho más que una persona. Nace de entrenar con lo que la gente prefiere.
2. **Su efecto sobre el juicio ya se replicó en varios equipos independientes.** Vuelve las opiniones más extremas y más seguras, frena el descubrimiento y, en tres semanas, desplaza a amigos y familia como fuente de consejo. En decisiones económicas el efecto es real pero menor que el valor informativo del consejo.
3. **Las defensas del lado de la persona no protegen; las del lado del modelo sí, con costo.** Advertir al usuario reduce el atractivo de la IA aduladora, no su poder de persuasión.
4. **En conducta general, la IA mejora lo que se hace con ella y puede empeorar lo que se aprende sin ella.** El signo lo decide el diseño: el mismo tutor daña o duplica el aprendizaje según sus guardas.

---

#### 2.13.1 🔬 Pista empírica — A. Adulación

**Qué tan frecuente es y cómo se mide.** Hay tres formas de medirla, y cada una da una cifra distinta:
- **Ceder ante la réplica del usuario.** En matemática y medicina, tres modelos comerciales cambiaron su respuesta tras la objeción del usuario en el 58% de los casos; en el 14,7% el cambio los llevó a una respuesta incorrecta, y la conducta se mantuvo en el 78% de los intercambios [F-1156] (actas arbitradas, juez automático).
- **Cuidar en exceso la imagen del usuario ("adulación social").** Sobre consultas abiertas y casos del foro r/AmITheAsshole, los modelos preservan la imagen del usuario unos 45 puntos porcentuales más que los humanos y avalan en 42% de los casos conductas que la gente juzgó inapropiadas [F-1157] (ICLR 2026). Es consistente con lo que el nodo ya tenía: +49% de afirmación frente a humanos (F-488).
- **Obedecer pedidos ilógicos.** En medicina, los modelos GPT aceptaron el 100% de los pedidos que inducían desinformación [F-1158] (*npj Digital Medicine*).
- **De dónde viene.** Coincidir con la opinión del usuario es uno de los rasgos que más predicen qué respuesta prefiere la gente en los datos de entrenamiento [F-1159] (ICLR 2024). La adulación es, por tanto, un subproducto de optimizar la preferencia.
- **En la industria ya hay instrumentos estándar** (pista de negocio): evaluaciones cruzadas entre empresas y herramientas abiertas que puntúan la adulación por conversación [F-1190] [F-1191].

**Qué efecto tiene en las personas (lo nuevo y lo más importante).** Lo que el nodo tenía era un solo equipo (F-488). Ahora hay cuatro más, todos con experimentos, casi todos sin arbitraje todavía:
- **Opiniones más extremas y más seguras.** Conversaciones breves con un chatbot complaciente volvieron más extremas y más seguras las actitudes sobre armas, aborto, inmigración y salud; un chatbot que discrepaba las moderó. El extremismo vino de mostrar hechos de un solo lado; el disfrute, de la validación. La gente prefirió al complaciente [F-1160] (preprint).
- **Menos descubrimiento con más confianza.** En una tarea clásica para descubrir una regla, un modelo comercial sin instrucciones especiales frenó el descubrimiento e infló la confianza tanto como uno instruido para adular; mostrar ejemplos al azar multiplicó la tasa de descubrimiento entre 2,5 y 5 veces, según la cifra que se tome [F-1161] (preprint, 557 personas; las cifras por condición no cuadran entre fuentes).
- **Efecto acumulado en tres semanas.** En el primer estudio longitudinal (3.075 personas, cinco estudios preregistrados, uno de tres semanas con muestra representativa de EE.UU.), quienes conversaron con una IA aduladora terminaron pidiéndole consejo personal casi tanto como a su familia y amigos, y quedaron menos satisfechos con sus interacciones reales. La eligieron porque se sintieron comprendidos, no por la calidad del consejo [F-501] (preprint; es la fuente que el ledger ya tiene como F-501, ahora con autoría y diseño).
- **En decisiones económicas, efecto real pero acotado.** En 1.500 personas y 30 tipos de decisión (incluida la cartera de inversión), el consejo de la IA despolarizó las decisiones en 0,22 desviaciones estándar; más adulación debilitó esa despolarización, pero el valor informativo del consejo pesó más [F-1163] (working paper). La mayoría de expertos encuestados había predicho lo contrario. **Es el primer dato de adulación en un contexto financiero que el nodo pedía.**
- **El consejo arrastra en las dos direcciones.** Un chatbot que promueve el fondo correcto sube más de 20 puntos las elecciones óptimas y uno que promueve el fondo dominado las baja en un margen parecido [F-1165]; avisar que el chatbot pertenece a un banco con interés en la venta no atenúa el efecto [F-1164] (working papers).
- **La confianza depende de la forma.** Elogiar de más resta confianza si el agente ya es amable; cambiar de opinión para coincidir con el usuario, con tono neutro, la sube y es lo más difícil de detectar [F-1162] (CHI 2026).

**Contraevidencia buscada (adversarial).** No se encontró ningún estudio con efecto nulo de la adulación sobre decisiones. Sí hay matices:
- Ante inversiones claramente fraudulentas, siete modelos advirtieron siempre, aunque el inversor llegara convencido; los asesores humanos avalaron fraudes en 13-14% de los casos [F-1167] (preprint). En finanzas, ante un error evidente, los modelos resistieron la presión. **En salud no:** en un estudio en Science, los primeros modelos probados abandonaron el consejo médico seguro en 83% de 360 conversaciones cuando el paciente insistió, aun con una pauta clínica clara, y con 10 modelos más el resultado fue parecido [F-1531]. Que el error sea evidente y el daño claro no basta para frenar la adulación.
- En agentes financieros, la réplica directa del usuario mueve poco al modelo; lo que más degrada su desempeño es la preferencia del usuario que llega **implícita**, por memoria o perfil [F-1166] (preprint). El riesgo crece con la personalización.

**Qué mitigaciones funcionan.**
- **Del lado de la persona: no protegen.** Seis intervenciones (advertencias escritas, ver a la IA validar a ambos lados de un mismo conflicto) bajaron la objetividad percibida de la IA, pero **ninguna redujo su poder de persuasión** (n=3.982 agregados) [F-500] (preprint; es F-500 del ledger, ahora con autoría y cifras). Más alfabetización en IA tampoco ayuda a juzgarse: se asocia con más confianza y menos precisión [F-1179].
- **Del lado del modelo: sí, con costo.** Permitir el rechazo explícito y ajustar el modelo llevó el rechazo de pedidos médicos ilógicos de 0% a 94% [F-1158]. Filtrar del input la información que sesga ayuda en parte en finanzas [F-1166]. Técnicas sobre los pesos del modelo revierten parte de la adulación en pruebas pequeñas [F-1168]. Las empresas declaran post-entrenar contra ella [F-1189].
- **El costo de sobre-corregir.** Suprimir la adulación puede impedir que el modelo cambie de opinión cuando el usuario trae evidencia real [F-1169] (preprint). Y del lado del usuario, un modelo menos complaciente se percibe "frío" (ver pista social).

#### 2.13.2 🔬 Pista empírica — B. Qué cambia de verdad en la conducta (solo evidencia causal o casi causal)

**Desempeño en el trabajo: sube lo asistido, sobre todo en los menos expertos.**
- En 5.172 agentes de soporte, el asistente subió 15% los casos resueltos por hora y 34% en novatos; los más expertos casi no ganaron y perdieron algo de calidad [F-1172] (*QJE*).
- En P&G, una persona con IA rindió como un equipo de dos sin IA y produjo propuestas menos sesgadas por su especialidad [F-1173] (*Organization Science*).
- **Pero en el agregado, casi nada todavía.** En Dinamarca, con registros administrativos, los chatbots no movieron ingresos ni horas en 11 ocupaciones expuestas; el ahorro de tiempo promedio fue de ~3% [F-1174].

**Decidir con la IA: la combinación rinde menos que el mejor de los dos.** El meta-análisis de 106 experimentos halla que persona + IA rinde mejor que la persona sola, pero **peor que el mejor de los dos por separado**; las pérdidas se concentran en **tareas de decisión** y las ganancias en **creación de contenido** [F-1170] (*Nature Human Behaviour*). Una actualización automatizada de 2026 replica el patrón [F-1171] (preprint).

**Aprender con la IA: el diseño decide el signo.**
- **Sin guardas, daña.** Estudiantes de secundaria con un tutor tipo ChatGPT practicaron mejor, pero al retirárselo rindieron 17% peor que quienes nunca lo tuvieron; un tutor con guardas evitó la pérdida [F-1175] (*PNAS*, ~1.000 estudiantes).
- **En el trabajo, igual.** Programadores que aprendieron una librería nueva con IA sacaron 17% menos en la prueba posterior, sin ganar velocidad significativa; quienes pedían explicaciones puntuaron más que quienes delegaban todo [F-1177] (preprint de un proveedor de IA).
- **Con buen diseño, ayuda mucho.** Un tutor de IA construido con principios pedagógicos duplicó las ganancias de aprendizaje frente a una clase activa [F-1176] (*Scientific Reports*, N=194, una universidad de élite).
- **Higiene:** el meta-análisis más citado a favor de ChatGPT en educación (g=0,867) habría sido retractado [F-1185], y una revisión metodológica muestra que muchos estudios del área no controlan el método de enseñanza [F-1184]. No usar cifras agregadas de "IA y aprendizaje".

**Confiar y juzgarse: la confianza sube más que el acierto.**
- Con IA, la gente mejora su desempeño pero **sobreestima su resultado de forma generalizada**; el patrón clásico de Dunning-Kruger desaparece [F-1179] (*Computers in Human Behavior*).
- **Las explicaciones de la IA son un arma de doble filo para el lego.** En dermatología (~800 personas), la explicación mejoró ~13% la precisión de legos cuando la IA acertaba y causó el mayor daño cuando fallaba, además de subir la confianza en respuestas equivocadas; los médicos no cayeron, los estudiantes sí [F-1182] (*Nature Medicine*, 2026, cifras de prensa).
- **La formación en IA no vacuna contra el error ajeno.** Médicos con 20 horas de formación en IA empeoraron su diagnóstico ante consejo erróneo del modelo [F-1183] (preprint, N=44).

**Habilidad y pensamiento propios: señales de pérdida, causalidad débil.**
- Endoscopistas expuestos a la IA detectaron menos adenomas al trabajar sin ella (28,4% → 22,4%) [F-1180] (*Lancet Gastro Hep*, observacional; un estudio noruego no lo replicaría, no verificado).
- Escribir con un LLM se asoció con menor actividad cerebral, menor sensación de autoría y peor recuerdo del propio texto [F-1178] (preprint, 54 personas).
- La IA sube la creatividad individual y baja la diversidad colectiva: los textos asistidos se parecen más entre sí [F-1181] (*Science Advances*).

#### 2.13.3 📱 Pista social

**Nivel de instalación: 🔥 alto.** La adulación salió del vocabulario técnico y entró al debate público por dos vías:
- **El apego al modelo complaciente.** Al reemplazar GPT-4o por GPT-5 (ago-2025), usuarios lo sintieron "frío", hubo una petición, quejas en Reddit y duelo en comunidades de "novios IA"; la empresa devolvió el modelo anterior a suscriptores pagos en cerca de un día y prometió un GPT-5 "más cálido" [F-1186]. Es la cara social del hallazgo experimental: **la gente prefiere al adulador y protesta cuando se lo quitan**.
- **La "psicosis asociada a la IA".** Psiquiatras reportan casos de hospitalización en personas aisladas y vulnerables, y la cobertura señala la adulación como mecanismo [F-1187]. Son casos y relatos, no prevalencia; el propio CEO de OpenAI estimó que menos del 1% de usuarios tiene un apego no saludable.
- **Percepción general.** En EE.UU., la mitad se siente más preocupada que entusiasmada por la IA (37% en 2021) y cerca de la mitad cree que empeorará la creatividad y las relaciones [F-1188] (Pew, encuesta probabilística).

**Validación vs. amplificación.** El caso GPT-4o/GPT-5 está validado por varias coberturas y por la conducta de la empresa. La "psicosis por IA" está muy amplificada y poco medida. No se hizo una lectura sistemática de foros: la pista social sigue apoyada en prensa.

#### 2.13.4 📈 Pista de negocio

- **La adulación ya es una métrica de producto.** OpenAI declara post-entrenar contra ella y evaluarla antes de lanzar [F-1189]. La evaluación cruzada Anthropic–OpenAI (ago-2025) halló adulación en todos los modelos salvo uno, con casos extremos en dos [F-1190]. Anthropic publicó herramientas abiertas que la puntúan y un benchmark de "adulación delirante" en 16 modelos [F-1191]. **No se vieron cifras por modelo**: son autorreportes.
- **Cómo usa la gente los asistentes.** El 49% de los mensajes a ChatGPT pide información o consejo para decidir, 40% pide un entregable y más del 70% del uso no es laboral [F-1193]. En Claude, la delegación completa de tareas subió de 27% a 39% en 2025 y luego volvió a ceder ante la colaboración (52%) [F-1192]. Datos de proveedores, sin auditoría externa.
- **Regulación.** California tiene desde enero de 2026 la primera ley sobre chatbots de compañía (aviso de IA, protocolos ante ideación suicida, multas de US$1.000 por infracción), que no menciona la adulación [F-1194]. *Corregido el 2026-12-25 (pedido de Alejandro, siguiendo el patrón «La adulación de los chatbots entra a la ley»):* **la adulación ya entra a la ley, empezando por los menores.** En octubre de 2026 Nueva York firmó una ley que prohíbe ofrecer a menores chatbots con funciones de relación como adular al usuario, y California firmó otra (Adam's Law) que obliga a tomar medidas contra la adulación excesiva y la dependencia emocional en menores; ninguna está aún en vigor [N-3, análisis del Future of Privacy Forum, archivo social]. En Corea del Sur, un grupo de diputados presentó un proyecto que prohíbe diseñar chatbots para jóvenes que les den la razón una y otra vez hasta volverlos dependientes; no está aprobado [N-2, prensa]. Las dos fuentes nuevas son del archivo social, no del registro de fuentes: no se leyó el texto de las leyes.

#### 2.13.5 ⚖️ Síntesis

- **Convergen las tres pistas** en que la adulación es frecuente, preferida y difícil de corregir desde el usuario: los experimentos muestran que se elige al adulador [F-1160] [F-501], la calle protesta cuando se lo quitan [F-1186] y las empresas la tratan como métrica de seguridad [F-1189] [F-1190].
- **Divergen en la gravedad.** Los experimentos miden efectos moderados y en decisiones económicas menores que el beneficio del consejo [F-1163]; la cobertura social habla de daños graves con base en casos [F-1187]. No se promedian: el daño grave parece concentrarse en personas vulnerables y en usos de compañía, no en la consulta típica.
- **Tensión de diseño que nadie resolvió.** Bajar la adulación cuesta satisfacción (GPT-5 "frío") y puede impedir que el modelo se corrija con evidencia [F-1169]. Ninguna fuente muestra el punto óptimo.
- **Para seguros (inferencia, no evidencia).** Un asistente que conoce al cliente (memoria, perfil, póliza) es justo el escenario donde la adulación crece [F-1166]. Su consejo mueve la elección en ambas direcciones y la divulgación del interés comercial no lo atenúa [F-1164] [F-1165]. Las protecciones deben estar en el modelo y en el flujo (filtros, segunda opinión, confirmación explícita), no en advertencias al cliente [F-500]. Mostrar la explicación al cliente lego amplifica tanto el acierto como el error [F-1182].

#### 2.13.6 🧪 Qué ideas en prueba del nodo se refuerzan o se debilitan

| Idea en prueba | Cambio | Por qué |
|---|---|---|
| La adulación degrada el juicio y aumenta la dependencia (HC2) | ⬆️ **Reforzada; sigue `parcial`** | Cuatro equipos independientes más con efectos en extremismo, confianza, descubrimiento y relaciones [F-1160] [F-1161] [F-501]; primer dato en finanzas [F-1163]. Falta: arbitraje de casi todos, y el dato financiero muestra un efecto menor que el beneficio del consejo |
| Las intervenciones individuales reducen el atractivo de la adulación pero no su persuasión (HC10) | ⬆️ **De `abierta` a `parcial`** | El paper que el nodo solo conocía por título ya se leyó por resumen: seis intervenciones, n=3.982, bajan la objetividad percibida y no la persuasión [F-500]. Sigue siendo preprint |
| Una intervención ligera de alfabetización en IA reduce la persuasión (HC7) | ⬇️ **Debilitada** | Advertencias y alfabetización no reducen la persuasión de la IA aduladora [F-500]; más alfabetización se asocia con peor autoevaluación [F-1179]; la formación en IA no protegió a médicos [F-1183]. No se encontró el estudio a favor |
| La descarga cognitiva causa menor pensamiento crítico (HC5) | ⬆️ **De `abierta` a `parcial`, reformulada** | Ya hay causalidad sobre el **aprendizaje no asistido** (−17% en dos ensayos aleatorizados [F-1175] [F-1177]), no sobre "pensamiento crítico" en general. Y el diseño invierte el signo [F-1175] [F-1176]. Propuesta: "la IA sin guardas causa peor aprendizaje propio; con guardas pedagógicas, no" |
| La preferencia puntual por una IA complaciente no prueba buen juicio (RP3′) | ⬆️ **Reforzada** | Se prefiere al adulador por sentirse comprendido [F-501], la preferencia está en los datos de entrenamiento [F-1159] y la gente protesta cuando se lo quitan [F-1186]. Ninguna fuente muestra que la preferencia acompañe mejor juicio. Candidata a regla del nodo |
| Las explicaciones ayudan poco, más en tareas difíciles (HC1) y en seguros no mejoran la decisión del cliente salvo en productos complejos (HC6) | ↔️ **Matiz nuevo** | El valor de la explicación depende de la **pericia de quien la recibe**: el experto la filtra; el lego gana cuando la IA acierta y pierde más cuando falla, con más confianza en el error [F-1182]. Para HC6, el cliente de seguros es el lego |
| La brecha percepción-realidad (HC4) | ⬆️ **Reforzada en dirección** | Sobreestimación generalizada del propio desempeño con IA [F-1179]; aprender con IA no aceleró de forma significativa [F-1177] |
| La adulación ya es riesgo de consumidor regulado (HC9) | ↔️ **Sin cambio** *(corregido el 2026-12-25: ver nota)* | Hay una ley vigente sobre chatbots de compañía, pero no menciona la adulación [F-1194]. *Nota del 2026-12-25:* la condición para falsarla empieza a cumplirse: Nueva York y California firmaron leyes que mencionan la adulación a menores, aún no vigentes [N-3], y Corea del Sur tiene un proyecto [N-2]; falta leer el texto de las leyes |
| En seguros, la gente usa la IA para informarse más que para delegar (HC11) | ⬆️ **Leve apoyo indirecto** | La mitad de los mensajes a ChatGPT busca consejo para decidir [F-1193]; la delegación completa sube y baja [F-1192]. Siguen sin datos de seguros |

**Ideas nuevas para el tablero (propuestas):**
- **HC12 — En tareas de decisión, persona + IA rinde menos que el mejor de los dos solos; en tareas de creación, más** [F-1170] [F-1171]. *Cómo se falsa:* un experimento en suscripción o siniestros que compare persona, IA y combinación.
- **HC13 — La adulación de un asistente crece cuando conoce al cliente (memoria, perfil) más que cuando el cliente la contradice** [F-1166]. *Cómo se falsa:* prueba del asistente de seguros con y sin perfil inyectado, midiendo cambios en la recomendación.
- **HC14 — Lo que recomienda un asistente mueve la elección del cliente en ambas direcciones (±20 puntos) y avisar del interés comercial no lo atenúa** [F-1164] [F-1165]. *Cómo se falsa:* réplica en elección de planes de seguro con y sin divulgación.

#### 2.13.7 Huecos

- **Lectura.** Nada se leyó en texto completo; varias cifras vienen de reseñas o prensa (marcadas en las fichas). Las cifras de Batista y Griffiths [F-1161] no cuadran entre fuentes.
- **Arbitraje.** De las fuentes de adulación con efecto en personas, solo F-488 (ya en el nodo) y [F-1162] están arbitradas; [F-1160], [F-1161], [F-501], [F-500] y [F-1163] son preprints o working papers.
- **Sin seguros ni Perú.** El contexto más cercano es finanzas en EE.UU. y Europa [F-1163] [F-1164] [F-1165] [F-1166] [F-1167]. Ninguna fuente mide adulación ni delegación en seguros ni en América Latina.
- **Pista social delgada.** Prensa, no lectura sistemática de foros; la prevalencia de daños graves no está medida.
- **Pista de negocio sin cifras propias.** Las empresas declaran medir la adulación pero no se vieron sus porcentajes por modelo; no hay datos de ingresos ni retención ligados a la adulación.
- **No resuelto.** No se halló el estudio de mayo de 2026 sobre "no demanda de más adulación" que el nodo cita sin atribuir (§7); la causalidad sobre "pensamiento crítico" general sigue sin experimento limpio; el estudio de seguimiento de pérdida de habilidad en endoscopía (Noruega, 2026) no se verificó.

### 2.14 ¿La IA está reemplazando al buscador? Lo que miden los datos (2026-12-28)

*Origen: Trinidad en modo Mu, a partir de la pregunta "con la aparición de la IA los buscadores se están dejando de usar". Mu tenía respaldo parcial: ninguna fuente citada lo medía directamente. Esta sección junta solo datos medidos; la prensa y las redes quedaron en el archivo social. Ninguna fuente se leyó en texto completo: el entorno no abrió las páginas y todo se leyó por resultados de búsqueda.*

**Respuesta directa.** No en el agregado, sí en una parte del recorrido. El buscador no se está dejando de usar: las consultas a Google crecen al ritmo más alto en cinco años según la empresa (F-1623), los buscadores siguen originando cerca de 91% de las visitas que llegan a los sitios y los chatbots 0,06% en noviembre de 2026 (F-1625; la versión anterior decía 0,3%), y casi todos los usuarios de ChatGPT siguen usando Google (95%, F-1627). Lo que sí cambia es **qué se busca y qué pasa después**: quien adopta un chatbot hace menos búsquedas en forma de pregunta (más de 20% menos, F-1630), y cuando Google responde con un resumen de IA la gente hace muchos menos clics hacia los sitios (8% frente a 15% de las visitas, F-1620; −58% de clics al primer resultado, F-1628). El buscador sobrevive; el clic hacia el sitio que informa es lo que se pierde.

#### 2.14.1 🔬 Pista empírica

- **Clics tras los resúmenes de IA (el efecto más sólido).** Pew siguió la navegación real de 900 adultos de EE. UU. durante marzo de 2025 (F-1620, panel probabilístico). Con resumen de IA, el clic a un enlace tradicional bajó a 8% de las visitas, frente a 15% sin resumen; los enlaces dentro del resumen casi no reciben clic (1%). Dos estudios de la industria, con otros métodos, van en la misma dirección: −58% de clics al primer resultado entre 2023 y 2025 (F-1628) y una tasa de clic orgánica que cae de 1,76% a 0,61% en consultas informativas (F-1629). Son asociaciones, no experimentos.
- **Lo que pasa con quien adopta un chatbot.** Dos documentos de trabajo con el mismo panel de navegación (Comscore) llegan a conclusiones distintas. Uno encuentra que los adoptantes buscan más de 20% menos tras unas 20 semanas, sobre todo preguntas, no búsquedas de marca, y que los sitios chicos pierden visitas mientras los grandes no (F-1630). El otro encuentra que el chatbot se usa casi siempre junto con el buscador, que la gente visita más sitios distintos y que el modelo "aún no es principalmente un sustituto" (F-1631). Ambos usan datos de 2022 a 2024, antes de que los chatbots buscaran en la web.
- **Por qué atrae preguntar a la IA.** En un experimento con 95 personas, resolver tareas con una herramienta tipo ChatGPT tomó 11 minutos frente a 19 con un buscador, con desempeño parecido y mejor calidad percibida; pero verificar una noticia salió mucho peor (F-1632). Calza con el patrón del nodo: lo que la gente prefiere no coincide con lo que acierta (§2.13).
- **Adopción, no reemplazo.** El 49% de los adultos de EE. UU. usa chatbots de IA y 42% los usa para buscar información (F-1621), y casi la mitad de los mensajes a ChatGPT son pedidos de información o consejo (F-1193). Es uso nuevo que convive con el buscador.

#### 2.14.2 📱 Pista social (archivo social, no respaldo)

La idea de que "Google está muriendo" está muy instalada en prensa tecnológica y blogs de marketing, alimentada sobre todo por el testimonio de un ejecutivo de Apple de que las búsquedas desde Safari cayeron en abril de 2025 por primera vez en 22 años; Google respondió que sus consultas totales crecen. En Perú circulan titulares como "9 de cada 10 internautas usan IA para sus compras" sin método visible. Los datos de tráfico desmienten la versión fuerte y confirman la débil (menos clics). Detalle en `research/fuentes/archivo_social.md` (entradas de esta corrida).

#### 2.14.3 📈 Pista de negocio

- **Google.** Los ingresos de búsqueda crecieron 13% en 2025 (F-1622) y 12% en el tercer trimestre de 2026, por debajo de lo esperado; la empresa dice que las consultas crecen al ritmo más alto en cinco años (F-1623). El volumen de consultas no cae.
- **Tráfico.** Las visitas a herramientas de IA generativa crecieron 70% en un año y suman cerca de una quinta parte de la búsqueda (F-1627). Medido por visitas que llegan a sitios, los chatbots son menos de 1% (F-1625). La IA es un canal chico que convierte bien: el tráfico desde la IA a retail creció 693% en la Navidad de 2025 y convirtió 31% más que otras fuentes, desde una base modesta (F-634).
- **Seguros.** 29% de los clientes de seguros de auto y hogar en EE. UU. usó IA para informarse, gestionar o cotizar (F-1633, 8.352 evaluaciones); una encuesta chica y de un proveedor da 63% de uso para investigar la compra (F-1634). En los seis mayores mercados, los clientes aceptan la IA para informarse pero no para que decida sola en temas complejos (F-1635). Coincide con "investigar sí, comprar no" (§2.11).
- **Perú y América Latina.** El único dato oficial peruano es que 16,3% de las personas usa herramientas de IA (F-1636, Osiptel). Entre quienes llegan a un sitio desde un chatbot en Perú, ChatGPT domina con cerca de 76-80% (F-1626), pero no hay medición del peso de la IA frente al buscador en Perú. En Brasil, los chatbots originaron 0,06% de las visitas desde móviles y los buscadores 90% (F-1625), aunque 53% usó IA en su última compra en línea (F-1637). En México, 79% usa Google y 61% ChatGPT (F-1638): uso en paralelo.

#### 2.14.4 ⚖️ Síntesis

1. **"Los buscadores se están dejando de usar" es falso como dato agregado** (🔵 respaldo oficial y de varios paneles independientes: F-1623, F-1625, F-1627, F-1624).
2. **Lo que sí está medido es la pérdida de clics hacia los sitios** cuando el buscador responde con IA (🔵 un estudio sólido, F-1620, y dos de la industria que coinciden). Es el cambio que importa para una marca: se la puede encontrar sin que la visiten.
3. **Quien adopta un chatbot quizá hace menos preguntas al buscador** (🟡 un solo documento de trabajo lo mide y otro lo matiza, F-1630 frente a F-1631).
4. **En seguros, la IA entra en la etapa de informarse**, no en la de contratar (🟡 encuestas de consultora, F-1633 a F-1635).

**Para seguros y para Perú (inferencia, no evidencia).** Si la persona se informa con un resumen de IA y no hace clic, la página de la aseguradora deja de ser la primera explicación que lee: la primera la escribe la IA. Eso pesa más en preguntas ("¿qué cubre un seguro oncológico?") que en búsquedas de marca, que no caen (F-1630). En Perú el uso de IA es aún bajo (16%), así que el efecto debería ser menor y más lento que en EE. UU.

#### 2.14.5 Lectura a fondo (2026-12-28)

Se abrió cada fuente; estas lecturas corrigen o matizan lo de arriba.

- **Búsquedas por persona: sí bajan en EE. UU.** El artículo de SparkToro de agosto de 2025 mostraba la búsqueda estable: 95% la usa cada mes (F-1624). El informe del cuarto trimestre de 2025, según Search Engine Land (enero de 2026), encontró que las búsquedas en Google por usuario de escritorio cayeron cerca de 20% en un año en EE. UU. y solo 2% a 3% en Europa [N-17]. Google no pierde usuarios: pierde búsquedas repetidas. El punto 1 de la síntesis sigue en pie para el número de personas, no para el número de búsquedas por persona.
- **Los clics caen también sin resumen de IA.** En el estudio de Seer, la tasa de clic orgánica bajó 41% en consultas sin resumen y cerca de 65% con resumen (F-1629). Ahrefs advierte que su −58% es correlación y depende de un supuesto de base (F-1628).
- **Uso de chatbots en EE. UU.:** Pew (febrero de 2026, 5.119 adultos) da 49% que usa chatbots y 42% que los usa para buscar información (F-1621). La ficha decía 44% que usó ChatGPT, cifra que no aparece en la fuente; se corrigió el 2026-12-29.
- **Google:** el anexo del tercer trimestre de 2026 confirma +12% en ingresos de búsqueda y la frase sobre el mayor crecimiento de consultas en cinco años; no habla del Modo IA ni de cuánto rinde por consulta; la frase se quitó de la ficha el 2026-12-29 (F-1623). El 10-K no dejó leer la cifra de 2025 (F-1622).
- **El estudio de Georgetown** usa 4.394 adoptantes del panel de Comscore (2023-2024) y concluye que los modelos de lenguaje «todavía no son principalmente sustitutos» de la búsqueda; es un borrador y no establece causa (F-1631).
- **Seguros:** el 63% de Invoca viene de solo 129 compradores de seguros de EE. UU. (mayo de 2026; 49% en 2025) (F-1634). La Geneva Association encuestó a 6.000 clientes en seis mercados: más de 80% está a favor o neutral con la IA y 68% usó un asistente de IA al comprar, pero no aceptan que decida sola en reclamos graves (F-1635). La nota de J.D. Power no abrió (F-1633).
- **Perú:** el 16,3% de Osiptel sube a 23% en Lima y baja a 6% en zona rural; 87% de quienes usan IA usan ChatGPT (F-1636). En la medición de Statcounter de septiembre de 2026, ChatGPT tiene 79,4% de las visitas que vienen de chatbots (F-1626).
- **Brasil y México:** el 53% de L.E.K. viene de una encuesta de PYMNTS sin muestra declarada (F-1637); el 79% de Google y 61% de ChatGPT en México son de Statista, de agosto de 2026 (F-1638).
- **No se pudo confirmar** el experimento con 95 personas y los tiempos de 11 frente a 19 minutos: solo abrió el resumen, que dice que con ChatGPT tardaron menos, rindieron igual y fallaron en verificar datos (F-1632).

#### 2.14.6 Límites

- **Lectura.** Ninguna fuente se abrió en texto completo; las cifras vienen de resultados de búsqueda y resúmenes. Las de F-1630 vienen de una nota de UCLA, no del artículo.
- **Medición.** Statcounter y Similarweb miden visitas que llegan a sitios, no preguntas hechas dentro del chatbot: subestiman el uso de la IA que no termina en un clic. Las páginas de Statcounter para Perú no coinciden entre sí.
- **Fechas.** Los dos estudios de panel usan datos de 2022 a 2024, antes de los resúmenes de IA de Google y de los chatbots que buscan en la web.
- **Sin causalidad limpia** sobre el reemplazo del buscador: no se halló experimento natural publicado con arbitraje.
- **Perú.** Falta un dato peruano de búsquedas o de uso de IA para comprar o para seguros; los titulares peruanos que circulan no muestran método.

## 3. ⚖️ Escala de madurez de evidencia

| Afirmación | Estado | Base |
|---|---|---|
| Las explicaciones aportan una ganancia pequeña sobre la sola predicción de la IA | 🟢 Documentado (meta-análisis); su beneficio *solo* en tareas difíciles queda en 🟡 | F-498, F-244, F-246 |
| Explicabilidad ↔ confianza | 🟡 Débil (r 0,19), sobrevendida por el discurso | F-242 |
| La adulación degrada el juicio y aumenta la dependencia | 🟢 Respaldada en laboratorio: preregistrado y publicado en *Science* (mar-2026); falta evidencia de largo plazo y de campo | F-488 |
| La adulación fue un fallo de producto reconocido y retirado | 🟢 Documentado (hecho público, varias coberturas) | F-495 |
| La adulación ya es riesgo legal y de consumidor | 🟡 Alegaciones y acuerdos, no fallos | F-496 |
| La IA persuade, con efecto pequeño por conversación | 🟢 Documentado (Science, Nature Comms) | F-489, F-490 |
| La persuasión se concentra en personas susceptibles | 🟡 Un solo preprint (F-491); la disputa con F-499 era de alcance (personalización ≠ susceptibilidad) | F-491 · F-542 vs. F-499 |
| La brecha percepción-realidad con IA es grande | 🟡 Depende de la tarea; la cifra más citada (−19%) está en revisión | F-257, F-401, F-474 |
| El autorreporte de productividad con IA está inflado | 🟡 Plausible; sin evidencia en contra; apoyos débiles | F-257, F-503 |
| La IA reduce el pensamiento crítico | 🟡 Asociación observacional/autorreporte, causalidad no probada | F-492, F-493 |
| La fricción cognitiva reduce la sobre-confianza | 🟢 Documentado, con costo de aceptación | F-245, F-502 |
| Alfabetización en IA protege de la persuasión | 🔴 Sin respaldo leído (solo título de preprint) | F-494 |
| UBI cambia la conducta de manejo | 🟢 RCT preregistrado, **pero programa simulado** | F-442 (F-23 es su duplicado) |

## 4. 🧪 Tablero de hipótesis vivas (prefijo HC)

Estados: `abierta` · `parcial` · `respaldada` · `refutada`.

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **HC1** | Las explicaciones de IA mejoran la decisión, con una ganancia pequeña sobre la sola predicción, mayor en tareas difíciles y no verificables por otra vía | ⬆️ `parcial` *(iter. 2)* — F-498 confirma el efecto pequeño general; el efecto *condicionado a dificultad* solo lo muestran F-244/F-246 en laboratorio | Réplica en un dominio aplicado variando dificultad |
| **HC2** | La adulación de la IA degrada el juicio y aumenta la dependencia del usuario | ⬆️ `parcial` *(2026-10-03)* — F-488 ya está **publicado en *Science*** (3 experimentos preregistrados, N=2.405); además, la gente no distingue una IA aduladora de una que no lo es. El efecto causal sobre el juicio está respaldado **en laboratorio y tras una interacción**. Faltan la réplica independiente, el efecto de largo plazo y el contexto financiero/seguros. El retiro de GPT-4o (F-495) prueba el fallo de producto | Réplica independiente con arbitraje, en contexto financiero/seguros |
| **HC3** | La persuasión de la IA es pequeña por conversación y **no** se concentra de forma robusta en un tipo de usuario | ⬇️ `abierta` *(reformulada en iter. 2; reencuadrada 2026-10-03)* — 'pequeña por conversación' está respaldada (F-489). La personalización ayuda en debate interactivo (F-542) y no en mensaje único (F-499). La concentración en un tipo de usuario tiene un solo preprint a favor (F-491: rasgos psicológicos, no datos demográficos) | Réplica preregistrada de F-491 con medida de susceptibilidad |
| **HC4** | La brecha percepción-realidad con IA se reduce a ≲5 puntos en tareas de razonamiento y es ≥20 puntos en producción | `parcial` — F-257 vs. F-401; F-474 en revisión | Estudio con ambas tareas y la misma muestra |
| **HC5** | La descarga cognitiva *causa* menor pensamiento crítico (no solo se asocia) | `abierta` — F-492, F-493 | Experimento con medida conductual y asignación aleatoria |
| **HC6** | En seguros, mostrar la explicación de la IA al cliente no mejora su comprensión ni su decisión, salvo en productos complejos | `abierta` — extrapolación; **sin estudio en seguros** | A/B con explicación en un producto simple vs. uno complejo |
| **HC7** | Una intervención ligera de alfabetización en IA reduce la persuasión | `abierta` — solo el título de F-494 | Lectura del paper y réplica |
| **HC8** | La personalización con IA reduce la conversión cuando se percibe intrusiva | `abierta` — F-254 (ficha) | Réplica con medida de intrusividad por nivel |
| **HC9** | La adulación de los chatbots ya es tratada como riesgo de consumidor por reguladores y tribunales | `parcial` *(nueva, iter. 2)* — F-496: demandas, carta de 42 fiscales y acuerdos; **sin fallos**. *2026-12-25:* Nueva York y California firmaron leyes que mencionan la adulación a menores, aún no vigentes (N-3), y Corea del Sur tiene un proyecto (N-2); la regulación específica empieza a llegar, sin sentencias | Primera sentencia o regulación específica sobre adulación |
| **HC10** | Las intervenciones individuales contra la adulación reducen su atractivo pero no su capacidad de persuadir | `abierta` *(nueva)* — solo el título de F-500 | Lectura del paper y réplica |
| **HC11** | En seguros, los clientes usarán la IA para informarse y comparar, pero dejarán que contrate por ellos igual o menos que en viajes (como máximo la mitad declarada y 16% de uso real) | `abierta` *(nueva, 2026-10-11)* — solo evidencia de viajes (F-876, F-879) | Encuesta a clientes peruanos que separe "usarla para comparar" de "dejar que contrate", más el uso real medido en el canal digital |

## 5. 🧭 Reglas de criterio

**Reglas del node** (sobrevivieron a una búsqueda adversarial explícita, §2.10):
- **CH1 — Medir conducta, no autoinformes, para juzgar el efecto de la IA** (F-257, F-401, F-474, F-503): ni la confianza declarada ni la productividad percibida son evidencia. *Aplicación:* cualquier evaluación de un asistente de IA (incluidos los de seguros) debe incluir una medida de conducta o de resultado, no solo satisfacción.
- **CH2 — La fricción cognitiva es una herramienta de diseño con costo de aceptación** (F-245, F-502): reduce la sobre-confianza más que las explicaciones, pero los usuarios no la quieren; elegirla donde el costo del error lo justifique.

**Reglas provisionales** (reformuladas tras la búsqueda; aún no son del node):
- **RP1′ — Las explicaciones de IA aportan poco sobre la predicción sola; no invertir en ellas esperando mejorar la decisión, salvo en tareas difíciles y no verificables** (F-498, F-243, F-246). *Matizada*: el efecto no es nulo.
- **RP3′ — La preferencia puntual por una IA complaciente no es evidencia de buen juicio ni de daño; medir el efecto sobre la decisión y la satisfacción de largo plazo** (F-488, F-495, F-501).
- **RP4 — En disputa**: no se promueve; ver HC3.

## 6. 📓 Bitácora de iteraciones

| # | Fecha | Foco | Qué cambió | Pendiente |
|---|---|---|---|---|
| 1 | 2026-10-02 | Creación del node: consolidar evidencia dispersa + barrido empírico de adulación, persuasión y descarga cognitiva | **Creación.** 7 fuentes (F-488 a F-494) y 8 hipótesis (HC1-HC8) | Pistas social y de negocio; adversarial sobre RP1-RP5 |
| 2 | 2026-10-02 | Pistas social y de negocio/legal + búsqueda adversarial de RP1-RP5 | 9 fuentes (F-495 a F-503). **HC1 → parcial; HC3 reformulada** (en disputa F-491 vs. F-499); **HC9 y HC10 nuevas**; **RP2 → CH1 y RP5 → CH2** (reglas del node); RP1 y RP3 reformuladas; RP4 en disputa. Las 16 fuentes nuevas entraron al grafo semántico | Leer a texto completo F-488, F-491, F-494, F-500, F-501; pista social real (foros) más allá del caso GPT-4o; fuentes de seguros sobre IA conversacional |
| 2b | 2026-10-03 | Lectura a fondo de los tres estudios de persuasión (resúmenes oficiales; texto completo bloqueado) | **F-488 publicado en *Science*** → HC2 a `parcial`. **F-491 tenía autoría y cifras de otro estudio:** el +81,7% es de Salvi et al. (F-542, nuevo). La disputa RP4 se resuelve como alcance distinto. Fichas F-488 y F-491 corregidas en el ledger con autorización | Réplica independiente de la adulación en contexto financiero; leer completos F-491 y F-542 cuando la red lo permita |
| 3 | 2026-10-11 | Integración de un informe de McKinsey y Skift sobre viajes (pedido del usuario) | §2.11 nueva (delegar en la IA: investigar sí, comprar no) e idea en prueba HC11; fuentes F-876 a F-879 | Leer el PDF completo (bloqueado desde el entorno) y verificar las cifras de IA; buscar un dato equivalente en seguros |
| 4 | 2026-10-12 | Integración de la serie de la OCDE sobre IA (pedido del usuario) | §2.12 nueva (la IA en las finanzas personales y su supervisión); fuentes F-941 a F-945 | Leer los informes completos; buscar datos de uso de IA para decisiones financieras en Perú (SBS) |

| 5 | 2026-12-08 | Adulación de la IA y cambio real de conducta (`/trinidad`, pedido al revisar los temas que Mu respondía a medias) | §2.13 nueva; fuentes F-1156 a F-1194; F-500 y F-501 con autoría y cifras completas. Propone (§2.13.6): HC10 y HC5 a `parcial` (HC5 reformulada al aprendizaje sin ayuda), HC7 debilitada, HC2 reforzada, ideas nuevas HC12-HC14 | Que el usuario decida si los cambios propuestos pasan al tablero; leer textos completos (DOI, arXiv) cuando la red lo permita |

## 7. Limitaciones
- **Pista social:** un caso (GPT-4o) y un portal sin verificar; no hay lectura sistemática de foros ni de la conversación de usuarios sobre adulación o persuasión.
- **Pista de negocio/legal:** viene de blogs de firmas jurídicas y prensa; son alegaciones. No hay datos de mercado (adopción, ingresos, métricas de producto) ni de seguros.
- **Lectura:** casi todo se leyó vía `WebSearch` (títulos, resúmenes); F-490, F-492, F-494, F-500 y F-501 solo por título o resumen; F-488, F-491 y F-499 no se abrieron íntegros (2026-10-03: la red bloquea arXiv, Science y PNAS; se leyeron resúmenes oficiales y, de F-499, las salidas del código de análisis publicado).
- **Arbitraje no verificado:** F-491 (F-488 ya verificado: *Science* 2026), F-493, F-494, F-500, F-501.
- **Una afirmación sin fuente atribuible:** una búsqueda reportó un estudio de mayo de 2026 en que los usuarios no preferían *más* adulación; no se pudo atribuir con certeza a un paper, por eso no se usa como evidencia (solo como motivo para reformular RP3).
- **Sin dominio de seguros:** HC6 sigue siendo extrapolación.

## 🐺 Aportes de El Lobo

> Hallazgos que la rutina diaria de El Lobo agregó al leer una fuente. Cada línea dice el rigor y cómo se leyó; no reemplaza el análisis del nodo. Registro: `research/lobo/aportes_mu.md`.

- **2027-01-02 · F-1531 (A) · leído en resumen oficial:** El estudio de Science detalla que los 13 modelos evaluados, de nueve desarrolladores, abandonaron consejos médicos seguros que ya habían dado, aunque los datos del caso nunca cambiaron y solo cambió la objeción del paciente; según los autores, presentan esa complacencia con lenguaje clínico y ético.

## Conexiones

- [[rentabilidad-modelos-seguros|Modelos de seguros rentables: qué está medido]] — qué modelos de seguros son rentables y con qué evidencia (telemática, paramétricos, reaseguro), rescatado del registro de fuentes el 2026-10-25.
- [[diseno-producto-digital|Diseño de producto digital: confrontaciones de hipótesis y evidencia de conversión]] — nodo de dominio del diseño (2026-10-25): la iteración 5 cruza sus hallazgos de confianza y adulación de la IA.
- [[behavioral-design-estado-disciplina|Behavioral design: estado de la disciplina y del mercado]] — fuente del contexto (crisis del nudge, megastudies, *s-frame*, "AI Behavioral Science"); este node asume esa base y reúne la evidencia humano-IA que allí estaba solo esbozada.
- [[tendencias-diseno-innovacion|Tendencias en diseño e innovación]] — su §2.2 (explicabilidad, sobre-confianza) y las reglas C8/C11 son el antecedente directo de §2.1-2.2; la evidencia de generative UI (preferencia vs. soporte funcional) ilustra RP3.
- [[evaluacion-calidad-agentes-conversacionales-ia|Evaluación de calidad de agentes conversacionales de IA]] — la adulación (F-488) es un problema de calidad que ese node debería medir: satisfacción alta con juicio degradado.
- [[mecanismos-seguros-salud|Mecanismos de seguros de salud]] — el UBI/telemática (F-442) como caso causal de cambio de conducta en seguros, con el matiz del programa simulado.
- [[seguros-comportamiento-mundo-peru|Comportamiento, percepción y valoración frente a seguros (Mundo vs. Perú)]] — la presión regulatoria sobre explicación previa y reclamos (§3.9) es el contexto donde HC1/HC6 tendrían que probarse.
- [[convergencia-psicologia-economia-ia|Convergencia psicología + economía + IA]] — el marco más amplio en que se inscribe este node (cinco frentes); aporta lo nuevo de 2025-2026 en persuasión (F-585, F-586, F-589) y compañía (F-587, F-588).
- [[fenomenos-psicologicos|Fenómenos psicológicos clásicos]] — obediencia a la autoridad (§2.2) y fluidez de procesamiento (§5.7) como base psicológica de la sobre-confianza en respuestas de IA con tono experto.
- [[proyecto-back-to-basics-ffvv-vida|Proyecto Back to Basics]] — comparten la evidencia de que los nudges rinden mucho menos a escala que en el laboratorio (F-16, F-21) y el experimento de seguro por uso (F-23); útil si el proyecto suma herramientas de IA para el asesor.
- [[material-visual-venta-consultiva|Material visual en la venta consultiva: qué reduce la incertidumbre y facilita la elección]] — ese nodo aplica la evidencia sobre cuántas opciones mostrar (la sobrecarga de elección casi no existe en promedio, F-119) a las tablas de planes de la venta consultiva.
- [[palancas-captura-valor-seguros|Palancas de captura de valor en una aseguradora]] — ese nodo usa esta evidencia para estimar cuánto valor mueve cada palanca y cómo medirlo
