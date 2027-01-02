# 🧠 Registro de lectura profunda del Lobo — tracking

> Rutina diaria de El Lobo (regla en `CLAUDE.md` §"Proceso diario: opinión de negocio de 'El Lobo'"): cada día lee
> 3 fuentes del ledger (`research/fuentes/codice.md`) que todavía no leyó, y cada lectura deja un **caso** en
> `research/lobo/intuiciones_casos.md` asignado a una de las heurísticas madre de `opinion_experto.md`.
>
> **Selección (desde 2026-12-05):** `python research/lobo/lobo.py sorteo` propone las tres:
> 1. una fuente que sostiene una tesis de confianza media o baja (la lectura puede subirla o tumbarla);
> 2. una fuente sobre un tema del backlog de Mu con cobertura parcial o nula (`research/garaje/backlog_temas.md`);
> 3. una al azar dentro del nivel de rigor vigente (agotar 🟢A, luego 🔵B, 🟡C, 🟠D y 🔴E; al agotar todos, reiniciar).
>
> Hasta el 2026-12-04 las tres salían al azar por rigor. El conteo de pendientes de las corridas de noviembre no
> veía las fichas escritas «🟢 A» (con espacio): el 11-30 se dio por agotado el nivel A cuando quedaban 65 sin leer.
> `lobo.py` cuenta por el emoji y corrige eso.
>
> **Solidez de la lectura:** antes de buscar en la web, mirar si hay texto completo en `research/fuentes/textos/`.
> Si la fuente solo se pudo ver por búsqueda, resumen, fichas o prensa, el caso se marca `Lectura: débil` y cuenta
> como provisional. Desde el 2026-12-05 cada fila nueva cierra con «· lectura completa» o «· lectura débil»; las
> filas anteriores fueron casi todas débiles (357 de 360 casos; detalle en cada caso).
>
> Independiente de la revisión profunda de `cronista` (`research/fuentes/revision_profunda.md`, cada ~3 días): ambas
> pueden leer la misma fuente; el ángulo es distinto. Iniciado: 2026-08-06.

| F-n | Rigurosidad | Leído por Lobo el | Caso que aportó (detalle en `intuiciones_casos.md`; numeración de casos = antigua «Intuición N») |
|---|---|---|---|
| F-82 | 🟢 A | 2026-08-06 | Intuición 1 — correr el test de selección adversa antes de lanzar cualquier producto nuevo |
| F-107 | 🟢 A | 2026-08-06 | Intuición 2 — separar "bueno para quien participa" de "bueno para el sistema/población" |
| F-236 | 🟢 A | 2026-08-06 | Intuición 3 — en seguros de alto involucramiento, la unidad de decisión suele ser el hogar, no el individuo |
| F-6 | 🟢 A | 2026-08-07 | Intuición 4 — la incomprensión puede anular el uso de un beneficio ya gratuito, no solo empeorar la elección entre pagados |
| F-53 | 🟢 A | 2026-08-07 | Intuición 5 — buscar la literatura de "malentendidos/clarificaciones" de cualquier framework antes de adoptarlo |
| F-230 | 🟢 A | 2026-08-07 | Intuición 6 — un incentivo económico contingente puede socavar la motivación de quien ya actuaba por convicción propia |
| F-220 | 🟢 A | 2026-08-08 | Intuición 7 — un disclaimer de que una cifra es "referencial" no neutraliza su efecto de ancla |
| F-148 | 🟢 A | 2026-08-08 | Intuición 8 — satisfacción subjetiva y desempeño objetivo de un sistema conversacional pueden divergir por segmento |
| F-66 | 🟢 A | 2026-08-08 | Intuición 9 — el silencio metodológico sobre perspectiva/año de precios en costeo de salud es la norma, no la excepción |
| F-56 | 🟢 A | 2026-08-09 | Intuición 10 — el silent trial pasado una vez no es garantía permanente; falta estándar de cuándo repetirlo |
| F-55 | 🟢 A | 2026-08-09 | Intuición 11 — probar efectividad e implementación en paralelo desde el día uno del piloto, no en secuencia |
| F-122 | 🟢 A | 2026-08-09 | Intuición 12 — una ayuda de decisión rigurosa exige, entre otros dominios, declarar el conflicto de interés de quien la construye |
| F-41 | 🟢 A | 2026-08-10 | Intuición 13 — la ventana de un canal de salud digital se cierra sin inversión paralela en competencia del recurso humano que lo opera |
| F-303 | 🟢 A | 2026-08-10 | Intuición 14 — un salto en NDR/retención no es moat durable hasta abrir qué línea de producto específica lo generó |
| F-434 | 🟢 A | 2026-08-10 | Intuición 15 — un efecto "estrella" de management suele depender de si el desempeño se midió objetiva o autoreportadamente |
| F-91 | 🟢 A | 2026-08-12 | Intuición 16 — dar "elección" entre planes con el mismo subsidio puede detonar una espiral de selección adversa que colapsa el plan generoso en pocos años |
| F-111 | 🟢 A | 2026-08-12 | Intuición 17 — auditar qué variable de necesidad real queda AFUERA de una fórmula de asignación/precio, no solo si las que entran son plausibles |
| F-243 | 🟢 A | 2026-08-12 | Intuición 18 — antes de invertir en explicar una decisión de IA, preguntar si la tarea es verificable; si no lo es, la explicación no mejora el desempeño complementario |
| F-16 | 🟢 A | 2026-08-13 | Intuición 19 — la advertencia sobre el propio sesgo de un hallazgo a veces ya está en el paper original, en el análisis de sensibilidad, no en el titular |
| F-151 | 🟢 A | 2026-08-13 | Intuición 20 — medir la fidelidad de una IA con otra IA (RAGAS/LLM-as-judge) correlaciona modestamente con el juicio humano y hereda sesgos que promediar jueces no cancela |
| F-250 | 🟢 A | 2026-08-13 | Intuición 21 — la interfaz "correcta" no es una apuesta global de plataforma; el mismo estudio da veredictos opuestos por escenario |
| F-89 | 🟢 A | 2026-08-14 | Intuición 22 — frente a sobreutilización de un beneficio, diagnosticar primero el precio marginal percibido, no la mala fe |
| F-21 | 🟢 A | 2026-08-14 | Intuición 23 — un efecto chico no contradice "vale la pena" cuando el canal cuesta casi cero: son preguntas distintas |
| F-109 | 🟢 A | 2026-08-14 | Intuición 24 — un aumento de volumen en el canal barato puede ser fricción del canal caro disfrazada de éxito |
| F-92 | 🟢 A | 2026-08-15 | Intuición 25 — el diseño de cobertura, no solo el precio, es una cuarta palanca de selección de riesgo |
| F-218 | 🟢 A | 2026-08-15 | Intuición 26 — el intervalo de repaso óptimo se encoge, como % del horizonte de retención, cuanto más lejos está la prueba |
| F-401 | 🟢 A | 2026-08-15 | Intuición 27 — mayor alfabetización en IA correlaciona con menor precisión al calibrar el propio desempeño asistido por IA |
| F-97 | 🟢 A | 2026-08-16 | Intuición 28 — un modelo que fuerza "una persona = un bucket" por eje subcompensa sistemáticamente a quien combina rasgos; el arreglo es de arquitectura, no de calibración |
| F-143 | 🟢 A | 2026-08-16 | Intuición 29 — que la divulgación suba en pasos sucesivos no prueba que la confianza subió; puede ser foot-in-the-door operando solo sobre la conducta |
| F-432 | 🟢 A | 2026-08-16 | Intuición 30 — la tasa base de fracaso de producto nuevo es alta y sistemática, predecible por categoría de alta rotación y fuerza de marca matriz |
| F-119 | 🟢 A | 2026-08-17 | Intuición 31 — un metaanálisis con efecto promedio cero no cierra el debate; verificar si hay una réplica rival que lo reencuadre por moderadores |
| F-120 | 🟢 A | 2026-08-17 (registrado el 2026-09-16) | *Corrección de tracking, no lectura nueva:* la "réplica rival" que cita la Intuición 31 (Chernev, Böckenholt & Goodman 2015) **es** F-120 — se leyó y se discutió a fondo ese día pero nunca se anotó aquí con su F-n; ver Bitácora 2026-09-16 |
| F-180 | 🟢 A | 2026-08-17 | Intuición 32 — la comisión de un intermediario puede financiar mejor selección de riesgo y más competencia de precio, no solo distribución/confianza |
| F-198 | 🟢 A | 2026-08-17 | Intuición 33 — utilidad que sube mientras el volumen propio cae es señal de mezcla de producto, no de demanda sana; verificar el mecanismo antes de citarla |
| F-141 | 🟢 A | 2026-08-18 | Intuición 34 — el efecto pie-en-la-puerta sobrevive incluso sin continuidad temática entre el pedido chico y el grande (48% vs. 17% base) |
| F-100 | 🟢 A | 2026-08-18 | Intuición 35 — un incentivo financiero de salud disipa su efecto en ~3 meses tras retirarlo salvo que ya se haya vuelto hábito por otra vía |
| F-150 | 🟢 A | 2026-08-18 | Intuición 36 — la usabilidad percibida de un chatbot comercial se descompone en 5 palancas, solo 2 dependientes de la calidad del modelo |
| F-334 | 🟢 A | 2026-08-19 | Intuición 37 — desconfianza en un asegurador puede ser vacío de información, no juicio negativo ya formado |
| F-87 | 🟢 A | 2026-08-19 | Intuición 38 — las ganancias de esperanza de vida se desaceleran en los más viejos; no extrapolar longevidad como tendencia lineal |
| F-428 | 🟢 A | 2026-08-19 | Intuición 39 — un beat de ingresos no neutraliza un indicador líder que empeora, sobre todo con narrativa de disrupción por IA plausible |
| F-147 | 🟢 A | 2026-08-20 | Intuición 40 — en un agente conversacional, si el sistema entendió bien lo que dijo el usuario puede pesar más en la satisfacción que si completó la tarea |
| F-176 | 🟢 A | 2026-08-20 | Intuición 41 — el daño de una publicidad de precio incompleta se concentra en quien ya desconfía, no se reparte parejo en la audiencia |
| F-246 | 🟢 A | 2026-08-20 | Intuición 42 — la sobreconfianza en IA es costo-beneficio estratégico, no sesgo automático; las explicaciones solo rinden en tareas difíciles |
| F-449 | 🟢 A | 2026-08-21 | Intuición 43 — un combined ratio rentable auditado combina un modelo de riesgo que se sigue reentrenando con un cambio simultáneo hacia mezcla de canal más barata |
| F-338 | 🟢 A | 2026-08-21 | Intuición 44 — la divulgación pasiva y el consejo digital activo (recomendador) no son el mismo objeto: el segundo cambia los pesos de decisión, no solo la información |
| F-222 | 🟢 A | 2026-08-21 | Intuición 45 — el efecto de framing no tiene magnitud fija; se encoge o invierte según presión de tiempo y tamaño de lo que está en juego |
| F-121 | 🟢 A | 2026-08-22 | Intuición 46 — el estudio fundacional de choice overload empaqueta tres outcomes distintos (elegir, calidad, satisfacción) bajo un solo titular |
| F-239 | 🟢 A | 2026-08-22 | Intuición 47 — si el efecto de un método con marca está mediado por un mecanismo genérico, cualquier práctica que active ese mecanismo debería funcionar igual |
| F-355 | 🟢 A | 2026-08-22 | Intuición 48 — un canal puede puntuar igual o mejor en satisfacción de servicio sin que eso diga nada de si el resultado clínico también fue igual o mejor |
| F-164 | 🟢 A | 2026-08-23 | Intuición 49 — un trigger paramétrico más preciso reduce el basis risk pero no garantiza un contrato más eficiente sin independencia entre índice y residuo |
| F-125 | 🟢 A | 2026-08-23 | Intuición 50 — antes de importar una teoría canónica, verificar si una teoría rival ya la desplazó en una prueba de cabeza a cabeza |
| F-175 | 🟢 A | 2026-08-23 | Intuición 51 — el efecto ancla de una cifra headline se concentra en quien decide con presión de tiempo, baja confianza o menos conocimiento |
| F-9 | 🟢 A | 2026-08-24 | Intuición 52 — un efecto nulo de divulgación parejo entre segmentos descarta "hace falta segmentar mejor" como arreglo |
| F-329 | 🟢 A | 2026-08-24 | Intuición 53 — un sistema de triaje puede fallar en dos direcciones simétricas; medir solo el ahorro de costo esconde la sobre-confianza peligrosa |
| F-335 | 🟢 A | 2026-08-24 | Intuición 54 — existe un instrumento validado y corto (HITS, 11 ítems) para medir confianza en un asegurador por sus cuatro componentes |
| F-237 | 🟢 A | 2026-08-25 | Intuición 55 — un estudio correlacional merece menos descuento de confianza cuando la comparación ya viene controlada por el confusor más obvio |
| F-238 | 🟢 A | 2026-08-25 | Intuición 56 — un efecto directo y uno moderador sobre el mismo resultado no se acumulan igual; el moderador solo rinde si la otra variable ya está presente en cantidad |
| F-349 | 🟢 A | 2026-08-25 | Intuición 57 — frente a un intermediario algorítmico cuyo contrato premia la métrica que él mismo reporta, auditar qué palanca interna puede mover sin que el principal se entere |
| F-63 | 🟢 A | 2026-08-26 | Intuición 58 — validar la seguridad de un triage necesita viñetas construidas a propósito para la cola de casos raros/agudos, no solo muestreo real |
| F-178 | 🟢 A | 2026-08-26 | Intuición 59 — contenido informativo vs. emocional no compiten por el mismo objetivo; el ganador depende del tier de precio y de si se busca búsqueda o venta |
| F-340 | 🟢 A | 2026-08-26 | Intuición 60 — una palanca de tiering/precio dirige bien a clientes nuevos sin relación establecida, pero no rompe relaciones ya existentes |
| F-154 | 🟢 A | 2026-08-27 | Intuición 61 — el Importance-Performance Map Analysis separa qué atributo importa de cuál rinde mal hoy, y solo el segundo cruce justifica inversión |
| F-108 | 🟢 A | 2026-08-27 | Intuición 62 — el ahorro de un modelo de atención primaria alternativo depende de si cambia el incentivo del proveedor, no del canal de acceso |
| F-225 | 🟢 A | 2026-08-27 | Intuición 63 — la fluidez de procesamiento tiene un reverso deliberado: la dificultad metacognitiva activa escrutinio analítico, útil cuando el objetivo es proteger, no convertir |
| F-43 | 🟢 A | 2026-08-28 | Intuición 64 — un promedio de precisión estable en el tiempo no es evidencia de solidez si nadie separó los casos fáciles de los difíciles |
| F-36 | 🟢 A | 2026-08-28 | Intuición 65 — un odds ratio que multiplica por 15-20x al resto de la tabla suele ser una regla de compuerta incumplida, no un sesgo conductual gradual |
| F-339 | 🟢 A | 2026-08-28 | Intuición 66 — un veredicto agregado de "sin efecto adverso sistemático" puede promediar un outcome negativo saliente con otros neutrales |
| F-241 | 🟢 A | 2026-08-29 | Intuición 67 — el backlash de un dark pattern depende del subtipo específico (leve vs. agresivo), no de si existe manipulación en abstracto |
| F-244 | 🟢 A | 2026-08-29 | Intuición 68 — una explicación de IA puede subir la aceptación de la recomendación por igual acierte o falle la IA; inflar percepción de competencia no es calibrar confianza |
| F-341 | 🟢 A | 2026-08-29 | Intuición 69 — la aversión a redes angostas de proveedores es casi binaria (médico habitual adentro o afuera), no función continua del tamaño de la red |
| F-221 | 🟢 A | 2026-08-30 | Intuición 70 — el efecto certeza explica el sobrepago por cobertura "cero deducible": eliminar el último tramo de riesgo vale desproporcionadamente más que reducirlo en la misma magnitud sin eliminarlo |
| F-59 | 🟢 A | 2026-08-30 | Intuición 71 — antes de leer un piloto stepped-wedge como evidencia causal, verificar que controló la tendencia temporal/estacional del outcome |
| F-333 | 🟢 A / 🔵 B | 2026-08-30 | Intuición 72 — ante "incumplimiento" de un triage remoto, verificar primero qué fracción de los no-conformes tenía un caso real grave antes de tratarlo como fricción a resolver |
| F-306 | 🟢 A | 2026-08-31 | Intuición 74 — una razón operativa legítima declarada en un filing y un motivo de ocultar una métrica incómoda no son mutuamente excluyentes; el timing solo no basta como evidencia de lo segundo |
| F-19 | 🟢 A | 2026-08-31 | Intuición 73 — promover el i-frame puede ser un vehículo político para desviar la reforma s-frame que no le conviene a algún interesado, no solo una palanca más débil |
| F-429 | 🟢 A | 2026-08-31 | Intuición 75 — un intervalo corto entre una renuncia por conflicto de interés y un lanzamiento competidor completo señala producto ya listo, no reacción improvisada; corrigió fecha real del ledger (14-abr, no 16-abr) |
| F-158 | 🟢 A | 2026-09-01 | Intuición 76 — "no supervisado" no significa "correlaciona con el humano"; son afirmaciones distintas, exigir el estudio de validación |
| F-304 | 🟢 A | 2026-09-01 | Intuición 77 — la compensación en acciones anual (no solo el cargo puntual de IPO) puede superar el 100% del revenue; verificar el ratio del año completo |
| F-40 | 🟢 A | 2026-09-01 | Intuición 78 — las barreras a la telemedicina son capas de infraestructura independientes, no una barrera compuesta única |
| F-90 | 🟢 A | 2026-09-02 | Intuición 79 — una atribución de autoría "estilo X" en un resumen no es el autor real; verificar el registro primario antes de citar (F-90: autor y año equivocados en el ledger) |
| F-219 | 🟢 A | 2026-09-02 | Intuición 80 — el tamaño de efecto de un meta-análisis de entrenamiento viaja con sus moderadores metodológicos (aleatorización, rigor de diseño, publicación, año), no solo con la cifra headline |
| F-17 | 🟢 A | 2026-09-02 | Intuición 81 — un veredicto de "sin efecto tras corregir sesgo de publicación" no es uniforme por subdominio; verificar si algún subdominio tuvo evidencia débil de sesgo |
| F-223 | 🟢 A | 2026-09-03 | Intuición 82 — el efecto dotación es específico de bienes retenidos para uso, no para intercambio; encuadrar el seguro como transacción anula la palanca de "ya lo tiene" |
| F-153 | 🟢 A | 2026-09-03 | Intuición 83 — un cuello de botella (NCA) no se compensa con más de otra variable; en chatbots de seguros, la facilidad de uso es el techo duro de la aceptación alta |
| F-442 | 🟢 A | 2026-09-03 | Intuición 84 — "el efecto se sostiene" puede promediar una asimetría real por brazo; solo la meta asignada sostuvo frenada/aceleración bruscas en el seguimiento post-incentivo |
| F-248 | 🟢 A | 2026-09-04 | Intuición 85 — un paper CHI peer-reviewed con exactitud técnica alta certifica el algoritmo, no la experiencia de usuario |
| F-352 | 🟢 A | 2026-09-04 | Intuición 86 — un "ahorro potencial" de un análisis estático de precios es un techo teórico, no una proyección de ahorro realizado |
| F-420 | 🟢 A | 2026-09-04 | Intuición 87 — una prueba de falsación binaria puede fallar si existe una tercera explicación causal que produce el mismo patrón observable |
| F-10 | 🟢 A | 2026-09-05 | Intuición 88 — un mandato de disclosure que fracasa en un catálogo largo y heterogéneo de industrias es fracaso estructural de la categoría, no mala redacción del caso puntual |
| F-144 | 🟢 A | 2026-09-05 | Intuición 89 — la actitud declarada hacia la privacidad no predice la conducta real de compartir datos; medir preocupación no es medir conducta |
| F-156 | 🟢 A | 2026-09-05 | Intuición 90 — el 0.514 de correlación humano-IA de G-Eval es el techo del mejor instrumento LLM-juez documentado, no el piso de cualquier implementación |
| F-50 | 🟢 A | 2026-09-06 | Intuición 91 — un benchmark "IA vs. médicos" con N humano de un dígito es frágil por diseño; un solo outlier humano voltea el resultado |
| F-252 | 🟢 A | 2026-09-06 | Intuición 92 — que un método de innovación no mida outcomes duros es consecuencia del incentivo de reporte (lo barato y rápido), no negligencia individual |
| F-330 | 🟢 A | 2026-09-06 | Intuición 93 — un canal de triage que reduce ED sin subir riesgo depende de controlar también el destino alternativo; esa palanca institucional no se copia gratis a una red fragmentada |
| F-23 | 🟢 A | 2026-09-07 | Intuición 94 — un feedback de UBI/telemática que cubre varias conductas a la vez rinde igual que uno enfocado en una sola; la personalización de una sola métrica importa para sostener el efecto, no para lograrlo |
| F-229 | 🟢 A | 2026-09-07 | Intuición 95 — la debilidad de la demografía como segmento no es un hallazgo fijo, es erosión progresiva con la modernización del consumidor; cualquier segmentación alternativa también tiene fecha de vencimiento |
| F-331 | 🟢 A | 2026-09-07 | Intuición 96 — la disposición simulada (sin consecuencia real) a desviar/cambiar/adoptar sobreestima la disposición real; techo optimista para cualquier estimación de conducta vía escenario simulado, incluido `lapuerta` |
| F-57 | 🟢 A | 2026-09-08 | Intuición 97 — un umbral operativo propuesto por un paper (silent trial 60-90 días) es la mejor práctica documentada, no un estándar de industria adoptado; verificar adopción años después, no solo la propuesta |
| F-142 | 🟢 A | 2026-09-08 | Intuición 98 — la paradoja de la privacidad no es caja negra: dos experimentos de campo reales (FinTech real, comunidad alumni real) aíslan una palanca estructural (orden + fragmentación) que mueve la divulgación sin tocar la actitud |
| F-242 | 🟢 A | 2026-09-08 | Intuición 99 — un I² alto (~78%) junto a una correlación "moderada" es el hallazgo: dice que el contexto pesa más que el promedio, no que el efecto sea establemente mediano |
| F-224 | 🟢 A | 2026-09-09 | Intuición 100 — la prueba social rinde más bajo incertidumbre y compite con la norma injuntiva, no se suma a ella automáticamente |
| F-228 | 🟢 A | 2026-09-09 | Intuición 101 — la pericia no inmuniza contra la sobrecarga cognitiva intrínseca; la palanca es reducir interactividad de elementos irrelevantes, no exigir más experiencia |
| F-240 | 🟢 A | 2026-09-09 | Intuición 102 — "sin mecanismo causal establecido" no es lo mismo que "sin mecanismos propuestos"; verificar cuál de los dos déficits aplica antes de descartar o adoptar un método con marca |
| F-403 | 🟢 A | 2026-09-11 | Intuición 103 — un hallazgo de UX que rompe la tensión fluidez/estética puede concentrarse en un segmento etario (aquí, 45+); auditar por edad antes de generalizar la palanca |
| F-65 | 🟢 A | 2026-09-11 | Intuición 104 — cuando una fuente se cita solo por su aporte metodológico, releer su hallazgo sustantivo; puede traer un dato de negocio (adopción, demografía, timing) que el resumen original no capturó |
| F-337 | 🟢 A | 2026-09-11 | Intuición 105 — antes de fijar un default sobre una conducta con motivación intrínseca ya presente, verificar que no quede por debajo de esa motivación; si no, personalizar el default por perfil |
| F-226 | 🟢 A | 2026-09-12 | Intuición 106 — un fenómeno psicológico clásico importado por nombre a un contexto de negocio distinto exige verificar el mecanismo, no solo que el nombre encaje |
| F-254 | 🟢 A | 2026-09-12 | Intuición 107 — "puede backfirear por intrusividad" a veces describe solo el canal de riesgo dentro de un efecto neto que sigue siendo positivo |
| F-305 | 🟢 A | 2026-09-12 | Intuición 108 — un riesgo que la empresa declara contra su propio moat en el S-1 es señal honesta, pero verificar sobre qué línea de producto pesa antes de generalizarlo |
| F-257 | 🟢 A | 2026-09-13 | Intuición 109 — el moderador que explica el resultado agregado de un RCT de productividad con IA es la familiaridad con el objeto de trabajo (el repo), no con la herramienta genérica |
| F-381 | 🟢 A | 2026-09-13 | Intuición 110 — un headline de "preferencia" de una interfaz generada por IA puede promediar seis dimensiones separadas; pedir el desglose antes de citar la cifra única |
| F-430 | 🟢 A | 2026-09-13 | Intuición 111 — antes de citar el efecto promedio de un meta-análisis, verificar si el propio diseño ya separó sesgo de publicación de heterogeneidad real |
| F-357 | 🟢 A | 2026-09-14 | Intuición 112 — un "empate" entre framing solo y framing+regalo es más contundente en contra del framing puro de lo que parece |
| F-162 | 🟢 A | 2026-09-14 | Intuición 113 — una revisión bibliométrica mapea el campo, no mide un efecto propio; no citarla como hallazgo de efecto |
| F-115 | 🟢 A | 2026-09-14 | Intuición 114 — "reconfirma viabilidad de mercado" de una adquisición lee el precio del comprador, no el desempeño operativo del modelo comprado |
| F-83 | 🟢 A | 2026-09-15 | Intuición 115 — separar el diagnóstico de un paper fundacional ("hay falla de mercado") de la receta que otros le atribuyeron después ("por tanto, intervención estatal") |
| F-20 | 🟢 A | 2026-09-15 | Intuición 116 — un megastudy rankea diseños con fuerza dentro de su propia población/outcome; extrapolar el ganador a un dominio distinto hereda cero validez interna del estudio |
| F-3 | 🟢 A | 2026-09-15 | Intuición 117 — un survey que agrupa sesgos bajo una sola receta puede mezclar un problema de información (arreglable) con uno de preferencia (no arreglable con el mismo remedio) |
| F-60 | 🟢 A | 2026-09-16 | Intuición 118 — los mitigadores documentados del sesgo de automatización son decisiones de diseño (formato información vs. recomendación, rendición de cuentas) no "capacitar mejor" |
| F-64 | 🟢 A | 2026-09-16 | Intuición 119 — el propio paper metodológico de CFIR simplificado enseña a reorganizar sus dominios alrededor de dónde vive la señal real, no a aplicar la taxonomía de fábrica |
| F-110 | 🟢 A | 2026-09-16 | Intuición 120 — que el gatekeeping no muestre demora medible en la derivación no descarta que empeore el desenlace más grave (supervivencia en cáncer); la vía causal puede no ser el tiempo |
| F-44 | 🟢 A | 2026-09-17 | Intuición 121 — igualar la métrica principal de un canal automatizado no iguala automáticamente el valor total que aportaba el canal humano que reemplaza |
| F-58 | 🟢 A | 2026-09-17 | Intuición 122 — un diseño de prueba elegido primero por su ventaja ética no exime de justificar por qué el diseño más riguroso no era viable |
| F-245 | 🟢 A | 2026-09-17 | Intuición 123 — la fricción que reduce la sobre-confianza en una recomendación de IA cuesta satisfacción declarada, y el ahorro no se reparte parejo entre usuarios |
| F-433 | 🟢 A | 2026-09-18 | Intuición 126 — los predictores canónicos de éxito de producto nuevo de un meta-análisis de 2001 pueden tener menos poder hoy; verificar si existe una "secuela" antes de citar la magnitud original |
| F-42 | 🟢 A | 2026-09-18 | Intuición 124 — un solo estudio de triage puede reportar cuatro métricas de desempeño que no se mueven juntas; exigir las cuatro antes de aceptar el resumen de una sola cifra |
| F-159 | 🟢 A | 2026-09-18 | Intuición 125 — la robustez de un LLM-as-judge ante manipulación adversarial depende del modelo juez elegido, no es una propiedad fija del método |
| F-61 | 🟢 A | 2026-09-19 | Intuición 127 — un rate de sesgo de automatización agregado puede esconder una mejora neta real; medir el switch-a-error junto con la exactitud neta |
| F-123 | 🟢 A | 2026-09-19 | Intuición 128 — "los icon arrays ayudan" no es una sola afirmación; verificar qué pregunta específica testeó el paper citado antes de heredarle el hallazgo de otro |
| F-247 | 🟢 A | 2026-09-19 | Intuición 129 — el costo de conciencia de un menú adaptativo de alta precisión crece bajo pantalla chica y se extiende a tareas nuevas, no solo a la conciencia general de funciones |
| F-94 | 🟢 A | 2026-09-20 | Intuición 130 — un resumen de una línea puede invertir el veredicto real de la fuente que cita (F-94: el paper concluye que la personalización es poco probable, no que el mercado ya la está adoptando) |
| F-18 | 🟢 A | 2026-09-20 | Intuición 131 — un I² cercano a 100% en un meta-análisis de meta-análisis es la confesión de que no hay un efecto común que promediar |
| F-54 | 🟢 A | 2026-09-20 | Intuición 132 — "probar efectividad e implementación en paralelo" exige una asignación aleatoria doble, no solo medir ambas cosas a la vez (ejemplo STS4HIV) |
| F-251 | 🟢 A | 2026-09-21 | Intuición 133 — fecha de publicación corregida (2025, no 2021) y la fricción de confirmación de pago, no solo la ausencia de segmento más vulnerable, es el hallazgo accionable sobre dark patterns |
| F-104 | 🔵 B | 2026-09-21 | Intuición 135 — un resultado financiero auditado bajo disclosure regulatorio no es la misma categoría de evidencia que un dato de bienestar autopublicado del mismo programa Vitality |
| F-32 | 🔵 B | 2026-09-21 | Intuición 134 — el resumen del ledger empalma dos comunicados oficiales distintos de Swiss Re (FY2025 y Q1 2026) bajo una sola URL; ambas cifras son ciertas por separado |
| F-359 | 🔵 B | 2026-09-22 | Intuición 136 — una preferencia declarada por "lo humano" vale más como palanca de negocio cuando la fuente la amarra a TSR/revenue/EBIT, y aquí se concentra en el reclamo, no en la venta |
| F-37 | 🔵 B | 2026-09-22 | Intuición 137 — una fuente marcada "s.f." en el ledger puede ocultar que el levantamiento de campo real es de más de una década atrás (aquí, encuesta INEI de 2014) |
| F-194 | 🔵 B | 2026-09-22 | Intuición 138 — un punto de compresión de margen citado una sola vez puede parecer un bache de un año; verificar la serie siguiente antes de tratarlo como tendencia sostenida |
| F-7 | 🔵 B | 2026-09-23 | Intuición 139 — el gradiente por edad y el piso roto universal coexisten en la misma fuente; confirmó el patrón generacional que tesis 3 exigía y subió su confianza a Alta |
| F-256 | 🔵 B | 2026-09-23 | Intuición 140 — la brecha de usabilidad de interfaces generadas por IA se concentra en 4 heurísticas de soporte (ayuda, recuperación de errores, eficiencia, prevención de errores), no en lo visual |
| F-309 | 🔵 B | 2026-09-23 | Intuición 141 — dentro de "Web Developers and Digital Designers", el diseñador de interfaz gana más que el desarrollador ($98,090 vs. $90,930); el salario relativo es la señal, no solo el crecimiento de empleo |
| F-285 | 🔵 B | 2026-09-24 | Intuición 143 — un paper citado solo por su mecanismo técnico (mode collapse) puede tener una tesis normativa completamente distinta (aquí, seguridad/ética de IA y diversidad epistémica, no estética de diseño) |
| F-308 | 🔵 B | 2026-09-24 | Intuición 144 — BLS + WEF convergen en la misma dirección sobre diseño gráfico, y el salto de posición del WEF (primera aparición en su ranking de caída) es señal de aceleración, no solo confirmación |
| F-132 | 🔵 B | 2026-09-24 | Intuición 142 — un fallo que "vacates" una regla regulatoria no cierra el riesgo por sí solo; solo la derogación formal posterior (FCC, sept. 2025) lo hace |
| F-383 | 🔵 B | 2026-09-25 | Intuición 145 — un escenario concreto de ruptura multi-usuario es prueba de falsación más dura que un principio abstracto de diseño |
| F-105 | 🔵 B | 2026-09-25 | Intuición 146 — cuando ingreso neto y margen operativo se mueven en direcciones opuestas, sospechar de un ítem de una sola vez |
| F-360 | 🔵 B | 2026-09-25 | Intuición 147 — una estadística de mix de canal sin su ejemplo concreto no tiene jugada asociada |
| F-1 | 🔵 B | 2026-09-26 | Intuición 148 — el seguro no compite contra la desprotección, compite contra una jerarquía informal de defensa financiera (ahorro → familia → recorte de gasto) ya instalada |
| F-207 | 🔵 B | 2026-09-26 | Intuición 149 — un mercado de seguro de salud puede triplicar sus primas en una década y aun así ver duplicarse su brecha de protección; crecer y cerrar la brecha son trayectorias independientes |
| F-231 | 🔵 B | 2026-09-26 | Intuición 150 — la fricción positiva que mejora comprensión de seguros no es cualquier interactividad; es una tarea que obliga a operar con los propios números/decisiones del cliente |
| F-70 | 🔵 B | 2026-09-27 | Intuición 151 — un riesgo regulatorio citado por escala agregada puede estar ocultando que el sujeto investigado ya es la propia compañía (Rímac Seguros, expediente propio desde jul-2025), no solo un competidor de referencia |
| F-387 | 🔵 B | 2026-09-27 | Intuición 152 — una revisión oficial que concluye "funciona, pero depende de las condiciones institucionales" es más útil que una que promete un efecto universal del método |
| F-431 | 🔵 B | 2026-09-27 | Intuición 153 — un mito de tasa de fracaso puede sobrevivir 40+ años a su propia refutación empírica porque a alguien le conviene la versión alarmista, no porque falte evidencia |
| F-117 | 🔵 B | 2026-09-28 | Intuición 154 — el expediente de apertura y el expediente resuelto son dos cifras distintas; la multa real de Pacífico Seguros (S/162,051.5) fue ~8% del techo amenazado en la apertura (>S/2M) |
| F-112 | 🔵 B | 2026-09-28 | Intuición 155 — subsidiar el canal preferido sin cambiar el incentivo del proveedor puede empujar el volumen hacia el canal saturado por defecto (Healthier SG, Singapur) |
| F-353 | 🔵 B | 2026-09-28 | Intuición 156 — dos cifras de estudios distintos de la misma empresa bajo un solo resumen/URL pueden no compartir metodología ni estudio de origen (Vitality: siniestros vs. mortalidad) |
| F-191 | 🔵 B | 2026-09-29 | Intuición 157 — la confianza solo modera la ruta normas subjetivas → intención; web skills no predice la intención de compra online de seguro de vida |
| F-376 | 🔵 B | 2026-09-29 | Intuición 158 — la cifra "phygital duplica retención" no se encontró en el informe público; sí la preferencia híbrida >60% en LatAm |
| F-24 | 🔵 B | 2026-09-29 | Intuición 159 — ante un estudio fraudulento usado por la industria, mapear qué decisiones se apoyaban en él (caso Hartford/PNAS 2012) |
| F-345 | 🔵 B | 2026-09-30 | Intuición 160 — un revés de política de seguros se mide en tiempo de reversión y quién lo dispara; pilotear con el prestador |
| F-263 | 🔵 B | 2026-09-30 | Intuición 161 — tamaño del sector (£136,7bn, 2023) no es efecto del diseño; revisar año/definición antes de citar |
| F-427 | 🔵 B | 2026-09-30 | Intuición 162 — sin churn publicado, NDR>100% no basta; pedir retención por cohorte |
| F-102 | 🔵 B | 2026-10-01 | Intuición 163 — el modelo de Singapur es la mezcla de capas: 69% además tiene seguro privado complementario |
| F-11 | 🔵 B | 2026-10-01 | Intuición 164 — un glosario oficial vale por la obligación de explicar en la venta, no por la definición publicada |
| F-259 | 🔵 B | 2026-10-01 | Intuición 165 — efecto de una sola empresa: tomar el piso de menor variabilidad, descontar la magnitud |
| F-193 | 🔵 B | 2026-10-02 | Intuición 166 — un margen de 1,8% por semestre es compresión (costo médico +16,2% vs. prima +15,3%), no el nivel normal; mirar dirección y causa |
| F-197 | 🔵 B | 2026-10-02 | Intuición 167 — un tope regulatorio de margen se mide también por el gasto evitado, no solo por el reembolso (~USD 11,8 mil M en 2012-2023) |
| F-203 | 🔵 B | 2026-10-02 | Intuición 168 — la cifra de Vida y Salud de la ficha (EUR 2.400 M, +11,1%) no coincide con las fuentes de hoy (≈EUR 1,35-1,4 mil M, −5,1%); reconciliar antes de usarla como contraste |
| F-62 | 🔵 B | 2026-10-03 | Intuición 169 — validación técnica ≠ clínica: pedir qué evidencia de uso real respalda un sello de aprobación |
| F-455 | 🔵 B | 2026-10-03 | Intuición 170 — un hallazgo que beneficia a quien lo publica se rebaja (no se descarta): separar dato de incentivo |
| F-466 | 🔵 B | 2026-10-03 | Intuición 171 — un ranking de innovación se lee por insumos vs. productos; Perú rinde peor en lo que sale (91.º) que en lo que entra (72.º) |
| F-481 | 🔵 B | 2026-10-04 | Intuición 172 — un combined ratio sano con prima plana no es buena noticia: mirar ratio, crecimiento y canal juntos (Root: 92,1%, prima −1%) |
| F-488 | 🔵 B | 2026-10-04 | Intuición 173 — lo que el usuario califica mejor puede dañarlo; la satisfacción no audita un asesor de IA (adulación, Science 2026) |
| F-516 | 🟢 A | 2026-10-04 | Intuición 174 — decidir vs. crear: en tareas de decisión el combo humano-IA rinde peor que el mejor solo (g = −0,23) |
| F-521 | 🟢 A | 2026-10-05 | Intuición 175 — caída de demanda medida en una plataforma: leer dirección y a quién golpea, no tamaño del mercado (−17% imágenes, −21% escritura/código) |
| F-499 | 🟢 A | 2026-10-05 | Intuición 176 — un nulo de microtargeting indica que el mensaje base ya rendía; A/B contra el mejor genérico antes de pagar por datos |
| F-489 | 🟢 A | 2026-10-05 | Intuición 177 — donde sube la persuasión baja la exactitud; medir conversión junto con exactitud de lo afirmado |
| F-519 | 🟢 A | 2026-10-06 | Intuición 178 — personalización: efecto modesto, mediado por relevancia percibida, no por intrusividad; pagar datos solo si el mensaje se percibirá relevante |
| F-490 | 🟢 A | 2026-10-06 | Intuición 179 — autoría cruzada en el ledger (Bai et al., no Hackenburg); verificar atribución; el LLM persuade por aparentar hechos y lógica |
| F-514 | 🟢 A | 2026-10-06 | Intuición 180 — diseño→ROA observacional (8.671 firma-año): valor en el mecanismo de ventas, no en el coeficiente |
| F-498 | 🟢 A | 2026-10-07 | Intuición 181 — XAI: la explicación aporta poco sobre la IA sola; el efecto grande viene de estudios con más sesgo |
| F-524 | 🟢 A | 2026-10-07 | Intuición 182 — revisión sistemática de design thinking = mapa de factores, no prueba de efecto (autoría: Rösch, Tiberius & Kraus) |
| F-525 | 🟢 A | 2026-10-07 | Intuición 183 — innovación→desempeño depende de apropiación y escala (autoría: Rousseau et al.) |
| F-689 | 🟢 A | 2026-10-08 | Intuición 186 — una revisión canónica enmarca una teoría, no entrega un efecto; de un marco no se deriva una palanca de diseño sin el estado de replicación del efecto concreto |
| F-563 | 🟢 A | 2026-10-08 | Intuición 184 — un predictor que acierta no entiende la tarea hasta que sigue acertando con la consigna vaciada (Centaur: crítica de memorización) |
| F-728 | 🟢 A | 2026-10-08 | Intuición 185 — señuelo asimétrico: replica con condiciones angostas; un efecto de estímulos estilizados exige prueba de campo antes de entrar a una cotización |
| F-664 | 🟢 A | 2026-10-09 | Intuición 187 — norma descriptiva cercana (provincial) gana al argumento de fondo; cercanía a la situación inmediata |
| F-738 | 🟢 A | 2026-10-09 | Intuición 188 — meta-análisis D=0,62 sobre constructo heterogéneo: no equivale a peso en una decisión; sesgo de publicación |
| F-647 | 🟢 A | 2026-10-09 | Intuición 189 — Asch: la unanimidad es frágil; un aliado único reduce la conformidad; cifras de laboratorio no son parámetro |
| F-707 | 🟢 A | 2026-10-10 | Intuición 190 — efecto fundacional (ego depletion): d≈0,62 en un meta-análisis vs. d≈0,04 en réplica multilab 2016; el desacuerdo entre meta-análisis es la señal |
| F-673 | 🟢 A | 2026-10-10 | Intuición 191 — informar la espera reduce la sobreestimación pero puede empeorar la evaluación; separar percepción y satisfacción |
| F-553 | 🟢 A | 2026-10-10 | Intuición 192 — sujetos sintéticos LLM malrepresentan y aplanan al grupo; validar dispersión y cercanía al autorretrato, no solo la media |
| F-711 | 🟢 A | 2026-10-11 | Intuición 193 — réplicas directas con más poder no hallan el efecto Macbeth; el nulo bien hecho pesa más que el original |
| F-751 | 🟢 A | 2026-10-11 | Intuición 194 — tras el Niño de 2017 la crisis aguda se disipa en ~12 meses; importa el momento del contacto (observacional) |
| F-753 | 🟢 A | 2026-10-11 | Intuición 195 — el Niño de 2017 redujo el gasto en salud y educación de hogares rurales; el seguro vale por el recorte que evita |
| F-727 | 🟢 A | 2026-10-12 | Intuición 196 — el coeficiente medio de aversión a la pérdida (~1,96) es punto de partida, no parámetro de producto; pedir dispersión y similitud con la decisión real |
| F-542 | 🟢 A | 2026-10-12 | Intuición 197 — persuasión de GPT-4 con datos personales: real en debate de laboratorio, sin prueba de transferencia a conversión de ventas |
| F-566 | 🟢 A | 2026-10-12 | Intuición 198 — un predictor flexible de elecciones diagnostica fallas de la teoría; no es teoría (lectura muy débil, solo ficha) |
| F-745 | 🟢 A | 2026-10-13 | Intuición 199 — choque en gestación (El Niño, Ecuador): huella en talla y cognición años después; proteger consumo y nutrición del hogar (lectura débil) |
| F-665 | 🟢 A | 2026-10-13 | Intuición 200 — réplica de campo: cualquier mensaje bate al silencio, la norma descriptiva no bate al mensaje estándar; medir lo caro contra lo simple (lectura débil) |
| F-705 | 🟢 A | 2026-10-13 | Intuición 201 — priming de vejez (Bargh 1996) no replica con medición automática; hipótesis, no palanca (lectura débil) |
| F-721 | 🟢 A | 2026-10-14 | Intuición 202 — la brecha pagar-vender se apaga y prende con el procedimiento y las réplicas se contradicen; el tamaño es del método (lectura débil) |
| F-693 | 🟢 A | 2026-10-14 | Intuición 203 — priming de la taza caliente: n=41/53, réplicas multisitio sin efecto; pista, no palanca (lectura débil) |
| F-582 | 🟢 A | 2026-10-14 | Intuición 204 — IA que ayuda dentro y daña fuera de su frontera; mapear el borde antes de desplegar (solo ficha, búsqueda fallida) |
| F-682 | 🟢 A | 2026-10-15 | Intuición 205 — ceguera por falta de atención: la tarea absorbe y la mitad no ve lo evidente; probar avisos con la tarea real (lectura débil) |
| F-676 | 🟢 A | 2026-10-15 | Intuición 206 — bouba/kiki robusto entre lenguas pero muestra por conveniencia; efecto universal ≠ palanca de venta (lectura débil) |
| F-756 | 🟢 A | 2026-10-15 | Intuición 207 — clima-conflicto (Nature 2011): el resultado depende de decisiones del modelo y las réplicas discrepan (lectura débil) |
| F-649 | 🟢 A | 2026-10-16 | Intuición 208 — Asch replica en 2023 (33% de error; incentivo lo baja a 25%, no a cero); réplica abierta que confirma el efecto de laboratorio |
| F-740 | 🟢 A | 2026-10-16 | Intuición 209 — malvavisco: la asociación cae a la mitad en la réplica y dos tercios más con controles; restar contexto antes de tratar una conducta como palanca (lectura débil) |
| F-1075 | 🟢 A | 2026-10-16 | Intuición 210 — programa de umbral +6% en ventas mientras dura; el retorno vive en la tasa y el perfil de canje (solo reseña de proveedor; lectura muy débil) |
| F-700 | 🟢 A | 2026-10-17 | Intuición 211 — el nulo de 17 laboratorios con protocolo fijo pesa más que el estudio original (lápiz en la boca: 0,03 vs 0,82; lectura débil) |
| F-552 | 🟢 A | 2026-10-17 | Intuición 212 — la muestra sintética acierta la media y falla dispersión, coeficientes y estabilidad (lectura débil) |
| F-755 | 🟢 A | 2026-10-17 | Intuición 213 — estudio de caso del Niño Costero 2017: dice qué falló, no cuánta demanda hay (lectura débil) |
| F-791 | 🟢 A | 2026-10-18 | Intuición 214 — seguro de inundación sube ~9-10% tras el evento y se apaga; vecinos a un tercio (lectura débil) |
| F-1073 | 🟢 A | 2026-10-18 | Intuición 215 — canje de recompensas eleva compra antes y después, pero es observacional (lectura débil) |
| F-585 | 🟢 A | 2026-10-18 | Intuición 216 — IA conversacional persuade con hechos, algunos inexactos (lectura débil) |
| F-716 | 🟢 A | 2026-10-19 | Intuición 217 — el recuerdo del dolor sigue al pico y al final, no a la duración; cuidar el cierre del siniestro (observacional; lectura débil) |
| F-646 | 🟢 A | 2026-10-19 | Intuición 218 — el diseño escalonado evalúa lo ya desplegado; pedir plan de análisis antes de aceptar el piloto (lectura débil) |
| F-679 | 🟢 A | 2026-10-19 | Intuición 219 — el efecto del rojo sobre el desempeño no sobrevive a réplicas ni a corrección por sesgo de publicación (lectura débil) |
| F-1082 | 🟢 A | 2026-10-20 | Intuición 220 — gamificar en tienda sin compromiso real puede bajar el uso de la oferta; el quiz es fricción (lectura débil) |
| F-596 | 🟢 A | 2026-10-20 | Intuición 221 — Machine behaviour es un marco (Tinbergen), no un hallazgo; pedir el experimento (lectura débil) |
| F-657 | 🟢 A | 2026-10-20 | Intuición 222 — Stanford: guardias instruidos y datos sesgados; el guion indujo la conducta; disputa abierta (lectura débil) |
| F-706 | 🟢 A | 2026-10-21 | Intuición 223 — el priming de la caminata lenta aparece solo si el experimentador espera lentitud; quien mide no debe saber el grupo (lectura débil) |
| F-678 | 🟢 A | 2026-10-21 | Intuición 224 — color-emoción: patrón casi universal (r = 0,88) pero el país predice más allá; partir de lo común y probar lo local (lectura débil) |
| F-713 | 🟢 A | 2026-10-21 | Intuición 225 — Many Labs: 10 de 13 efectos replican, los de priming no; la replicabilidad vive en el efecto (lectura débil) |
| F-732 | 🟢 A | 2026-10-22 | Intuición 226 — el verbo de la pregunta moldea el recuerdo; neutralizar el guion del siniestro (secundarias; lectura débil) |
| F-568 | 🟢 A | 2026-10-22 | Intuición 227 — completitud: medir cuánto de lo predecible explica un modelo antes de afinarlo (solo resumen; lectura débil) |
| F-749 | 🟢 A | 2026-10-22 | Intuición 228 — clima y brotes: alerta temprana, no tarifa; diseño asociacional (lectura débil) |
| F-648 | 🟢 A | 2026-10-23 | Intuición 229 — la conformidad varía con cultura y época; no trasladar un efecto social sin medición local (resúmenes; lectura débil) |
| F-650 | 🟢 A | 2026-10-23 | Intuición 230 — Milgram: guion improvisado según Perry y réplica de Burger solo hasta 150 V (reseñas; lectura débil) |
| F-746 | 🟢 A | 2026-10-23 | Intuición 231 — choque temprano daña por ingreso y dieta; la transferencia no mitigó (año de la ficha sin confirmar; lectura débil) |
| F-659 | 🟢 A | 2026-10-24 | Intuición 232 — efecto espectador: g = −0,35 que se atenúa con peligro claro, agresor o costo físico; ubicar el caso en sus condiciones (resumen y reseñas; lectura débil) |
| F-586 | 🟢 A | 2026-10-24 | Intuición 233 — diálogo con IA: −20% de creencia conspirativa, sostenido 2 meses; capacidad neutra, decide la exactitud (resumen; lectura débil) |
| F-1071 | 🟢 A | 2026-10-24 | Intuición 234 — gamificación vs. cupón: menos en el pico, más rastro al retirar; medir lo que queda (resumen; lectura débil) |
| F-687 | 🟢 A | 2026-10-25 | Intuición 235 — el Stroop es un efecto robusto, pero robusto no es útil: preguntar qué decisión del cliente cambia (lectura débil) |
| F-677 | 🟢 A | 2026-10-25 | Intuición 236 — correspondencias entre sentidos: hipótesis de diseño por probar con clientes reales (lectura débil) |
| F-758 | 🟢 A | 2026-10-25 | Intuición 237 — sequía y violencia de pareja: el choque climático es choque de hogar; segmentar por quién queda más expuesto (lectura débil) |
| F-555 | 🟢 A | 2026-10-26 | Intuición 238 — la IA que produce más no prueba que se comprenda más; preguntar en qué papel actúa y qué juicio humano sustituye (marco teórico; lectura débil) |
| F-584 | 🟢 A | 2026-10-26 | Intuición 239 — el lego sigue más el consejo algorítmico, el experto menos y pierde precisión; probar por segmento (resumen; lectura débil) |
| F-1066 | 🟢 A | 2026-10-26 | Intuición 240 — progreso dotado: cifras del ledger sin confirmar y sin réplica a la vista; no trasladar a seguros (secundarias; lectura débil) |
| F-580 | 🟢 A | 2026-10-27 | Intuición 241 — la IA generativa sube +34% al novato y poco al experto; preguntar quién gana (cifra final sin confirmar; lectura débil) |
| F-548 | 🟢 A | 2026-10-27 | Intuición 242 — el modelo que imita al público falla con grupos concretos (mayores, viudos); pedir el error por grupo (lectura débil) |
| F-1079 | 🟢 A | 2026-10-27 | Intuición 243 — la tasa de canje mide a quien participa, no el efecto; pedir el grupo comparable (lectura débil) |
| F-720 | 🟢 A | 2026-10-28 | Intuición 244 — la mera exposición tiene forma de U invertida; medir la curva de contactos antes de subir la frecuencia (resumen; lectura débil) |
| F-731 | 🟢 A | 2026-10-28 | Intuición 245 — el efecto IKEA se replica en dirección, no en magnitud; medir abandono en cotizadores configurables (nota breve; lectura débil) |
| F-744 | 🟢 A | 2026-10-28 | Intuición 246 — El Niño 1997-98 frenó el crecimiento infantil en hogares inundables de Tumbes; segmentar por vulnerabilidad del hogar (lectura débil) |
| F-717 | 🟢 A | 2026-10-29 | Intuición 247 — cuidar el cierre de la experiencia: mejora el recuerdo y sube algo el retorno (resumen; lectura débil) |
| F-698 | 🟢 A | 2026-10-29 | Intuición 248 — el power posing sobrevive solo en ánimo declarado y lo defiende su autora; pedir control neutro y medida objetiva (secundarias; lectura débil) |
| F-652 | 🟢 A | 2026-10-29 | Intuición 249 — Milgram en Polonia: ~90% con tope de 150 V y 80 personas; usar la dirección, no la cifra (prensa y resúmenes; lectura débil) |
| F-729 | 🟢 A | 2026-10-30 | Intuición 250 — el efecto señuelo no aparece cuando el producto se experimenta; probar en el formato real (ficha y resumen; lectura débil) |
| F-658 | 🟢 A | 2026-10-30 | Intuición 251 — Stanford: el liderazgo dio a los guardias una causa; revisar cómo enmarcan los supervisores (repositorio y notas; lectura débil) |
| F-733 | 🟢 A | 2026-10-30 | Intuición 252 — las advertencias frenan la desinformación solo a veces; guion de siniestros neutro (ficha y PubMed; lectura débil) |
| F-670 | 🟢 A | 2026-10-31 | Intuición 253 — el «tiempo lento» del miedo es memoria, no percepción; contrastar el relato del siniestro con registros (ficha y PMC; lectura débil) |
| F-655 | 🟢 A | 2026-10-31 | Intuición 254 — Milgram como seguidismo comprometido; corregir la causa que da el líder (ficha y resumen; lectura débil) |
| F-1076 | 🟢 A | 2026-10-31 | Intuición 255 — lealtad: autoselección y erosión a 6-9 meses; comparar contra no afiliados y medir a 9-12 meses (resumen; lectura débil) |
| F-560 | 🟢 A | 2026-11-01 | Intuición 256 — una muestra sintética parece representativa si responde casi al azar; comparar contra el azar (resumen de NeurIPS; lectura débil) |
| F-569 | 🟢 A | 2026-11-01 | Intuición 257 — un predictor que acierta sirve para generar hipótesis, no para explicar (ficha y resúmenes; lectura débil) |
| F-695 | 🟢 A | 2026-11-01 | Intuición 258 — las poses de poder sobreviven solo en lo declarado; no diseñar sobre conducta (resúmenes y secundarias; lectura débil) |
| F-545 | 🟢 A | 2026-11-02 | Intuición 259 — un modelo replica el promedio pero puede distorsionar la dispersión; pedir la distorsión por conducta (resumen; lectura débil) |
| F-696 | 🟢 A | 2026-11-02 | Intuición 260 — réplica ciega con N = 200: sube lo declarado, no la conducta; pesar la réplica grande (PDF y prensa; lectura débil) |
| F-741 | 🟢 A | 2026-11-02 | Intuición 261 — la letra difícil no mejora el razonamiento al sumar 16 réplicas; no meter fricción sin probarla (resúmenes; lectura débil) |
| F-567 | 🟢 A | 2026-11-03 | Intuición 262 — datos sesgados producen modelos que aprenden el sesgo; preguntar cómo se recogió el dato (texto abierto PMC; lectura débil) |
| F-579 | 🟢 A | 2026-11-03 | Intuición 263 — delegar a la IA por metas vagas sube la trampa; barreras explícitas y auditoría (fichas y resúmenes; lectura débil) |
| F-583 | 🟢 A | 2026-11-03 | Intuición 264 — se abandona al algoritmo tras su primer error visible; planear ese momento (resúmenes; lectura débil) |
| F-1080 | 🟢 A | 2026-11-04 | Intuición 265 — la membresía vende por cómo la vive el cliente y la cuota lo ata; separar valor real de costo hundido (resúmenes y SSRN; lectura débil) |
| F-668 | 🟢 A | 2026-11-04 | Intuición 266 — la carga mental acorta o alarga el tiempo percibido según si avisaron; medir duración real y recordada (resúmenes y fichas; lectura débil) |
| F-701 | 🟢 A | 2026-11-04 | Intuición 267 — sonreír mueve poco la emoción; no diseñar sobre un efecto pequeño y variable (PubMed y tesis previa; lectura débil) |
| F-663 | 🟢 A | 2026-11-05 | Intuición 268 — la disonancia cognitiva no replicó en 39 laboratorios; no diseñar compromisos sobre esa teoría (abstracts; lectura débil) |
| F-757 | 🟢 A | 2026-11-05 | Intuición 269 — vínculo clima-conflicto en disputa; plan con escenarios para ambos lados (prensa y resúmenes; lectura débil) |
| F-546 | 🟢 A | 2026-11-05 | Intuición 270 — el ensayo de «IA reemplaza participantes» era más cauto que su titular; usar muestras sintéticas para pilotear (abstracto y críticas; lectura débil) |
| F-669 | 🟢 A | 2026-11-06 | Intuición 271 — la emoción acelera el reloj interno pero no se separa de la atención; medir tiempo real y recordado (fichas y citas; lectura débil) |
| F-692 | 🟢 A | 2026-11-06 | Intuición 272 — una crítica teórica pide predicciones comprobables antes de diseñar sobre «el cuerpo influye» (abstract y réplica; lectura débil) |
| F-1070 | 🟢 A | 2026-11-06 | Intuición 273 — el programa de lealtad mueve al cliente ligero, no al intensivo; mirar el tercer mes (abstract y resumen de la autora; lectura débil) |
| F-723 | 🟢 A | 2026-11-07 | Intuición 274 — la aversión a la pérdida no está probada como regla; parte es inercia: probar inercia antes de encuadrar como pérdida (abstract y comentarios; lectura débil) |
| F-739 | 🟢 A | 2026-11-07 | Intuición 275 — una correlación nacida de pocos niños de un solo ambiente se encogió en la réplica grande con controles (resúmenes y prensa; lectura débil) |
| F-551 | 🟢 A | 2026-11-07 | Intuición 276 — un modelo de lenguaje acierta lo estándar y falla con variaciones mínimas; probar con casos reformulados (preprint, PMC y prensa; lectura débil) |
| F-714 | 🟢 A | 2026-11-08 | Intuición 277 — el efecto pesa más que la muestra; asumir que el tamaño real es una fracción del publicado (abstracts y fichas; lectura débil) |
| F-750 | 🟢 A | 2026-11-08 | Intuición 278 — el daño climático se concentra en embarazadas y hogares pobres; dirigir la alerta al grupo (resumen y fichas; lectura débil) |
| F-686 | 🟢 A | 2026-11-08 | Intuición 279 — con un solo estímulo no se separa persona de ejemplo; probar varios mensajes (PMC y resúmenes; lectura débil) |
| F-660 | 🟢 A | 2026-11-09 | Intuición 280 — en conflictos reales grabados casi siempre alguien interviene; no asumir que la gente mira (resúmenes y prensa; lectura débil) |
| F-540 | 🟢 A | 2026-11-09 | Intuición 281 — rastrear la cita de una cifra redonda de fracaso antes de usarla; suele ser un eco (ficha y secundarias; lectura débil) |
| F-800 | 🟢 A | 2026-11-09 | Intuición 282 — el seguro indexado no se vende solo: mirar riesgo de base, subsidio y paquete con crédito (resumen y fichas; lectura débil) |
| F-667 | 🟢 A | 2026-11-10 | Intuición 283 — parte de la ley de Vierordt la produce el orden aleatorio del protocolo; probar el orden real del producto (resumen y comentario; lectura débil) |
| F-722 | 🟢 A | 2026-11-10 | Intuición 284 — la brecha pagar-vender persiste con entrenamiento; asumir que el que ya tiene el bien lo valora más (resumen y fichas; lectura débil) |
| F-597 | 🟢 A | 2026-11-10 | Intuición 285 — simulaciones con modelos de lenguaje: explorar sí, confirmar no; cinco problemas abiertos (resumen y metadatos; lectura débil) |
| F-702 | 🟢 A | 2026-11-11 | Intuición 286 — sonreír a propósito sube poco la felicidad declarada y el método discreto no lo prueba; preguntar si el efecto funciona sin que el cliente sepa que lo miden (resúmenes y prensa; lectura débil) |
| F-737 | 🟢 A | 2026-11-11 | Intuición 287 — elegir no crea ilusión de control en 17 experimentos; medir si el cliente cree que las opciones son distintas (resúmenes y fichas; lectura débil) |
| F-703 | 🟢 A | 2026-11-11 | Intuición 288 — el peso del objeto no sube la importancia percibida (d = 0,03 en la réplica grande); no pagar por «peso» en materiales (resúmenes y atlas de réplicas; lectura débil) |
| F-674 | 🟢 A | 2026-11-12 | Intuición 289 — una barra de progreso animada acorta la espera percibida; vale para esperas de segundos y se mide con abandono real (resúmenes y prensa; lectura débil) |
| F-691 | 🟢 A | 2026-11-12 | Intuición 290 — que algo se active junto al resultado no prueba que lo cause; se prueba quitándolo (resumen y comentarios; lectura débil) |
| F-572 | 🟢 A | 2026-11-12 | Intuición 291 — los sesgos de un modelo de lenguaje caducan con la versión; repetir la prueba en el modelo que se usará (resúmenes y fichas; lectura débil) |
| F-685 | 🟢 A | 2026-11-13 | Intuición 292 — un promedio puede esconder dos grupos estables; mirar la distribución y el formato de respuesta antes de usarlo (resumen y fichas; lectura débil) |
| F-591 | 🟢 A | 2026-11-13 | Intuición 293 — un catálogo de usos de IA sirve de mapa para pilotos, no de prueba de ahorro; mirar la fecha (resúmenes y fichas; lectura débil) |
| F-577 | 🟢 A | 2026-11-13 | Intuición 294 — el puntaje de un modelo no dice el mecanismo; cambiar la pregunta para ver si falla por cautela o acierta por sesgo (resúmenes y prensa; lectura débil) |
| F-748 | 🟢 A | 2026-11-14 | Intuición 295 — atar un producto climático solo a las enfermedades con vínculo probado con El Niño; el pronóstico estacional sirve de disparador (resumen y fichas; lectura débil) |
| F-747 | 🟢 A | 2026-11-14 | Intuición 296 — el costo de salud de El Niño se mide por día y por grado con datos de un hospital (+8% por °C en Lima); la anomalía pesa más que la temperatura (resumen y prensa; lectura débil) |
| F-564 | 🟢 A | 2026-11-14 | Intuición 297 — cambiar la instrucción para ver si un modelo imita la decisión o recuerda el examen (nota de la revista y prensa; lectura débil) |
| F-688 | 🟢 A | 2026-11-15 | Intuición 298 — un efecto robusto en el promedio puede ser inútil para clasificar personas; pedir fiabilidad test-retest antes de segmentar (resumen y fichas; lectura débil) |
| F-699 | 🟢 A | 2026-11-15 | Intuición 299 — la sonrisa forzada solo funcionó sin cámara; preguntar si un efecto sobrevive cuando el cliente se sabe observado (resúmenes e informe de réplica; lectura débil) |
| F-573 | 🟢 A | 2026-11-15 | Intuición 300 — un modelo de lenguaje tiene sesgos humanos de decisión; sirve para ensayar mensajes y obliga a auditar al agente (resumen, PubMed y preprint; lectura débil) |
| F-718 | 🟢 A | 2026-11-16 | Intuición 301 — se recuerda el peor momento y el cierre, no la duración; diseñar el cierre del siniestro (resúmenes y fichas; lectura débil) |
| F-544 | 🟢 A | 2026-11-16 | Intuición 302 — la muestra sintética imita al subgrupo promedio; probar la fidelidad en cada segmento (resumen y fichas; lectura débil) |
| F-654 | 🟢 A | 2026-11-16 | Intuición 303 — la desobediencia se juega en el primer pedido de parar; en retención, atender el primer reclamo (resumen y secundarias; lectura débil) |
| F-735 | 🟢 A | 2026-11-17 | Intuición 304 — la impaciencia medida mezcla desconfianza en el pago, liquidez y preferencia pura; separar antes de segmentar o tarifar (resumen y fichas; lectura débil) |
| F-683 | 🟢 A | 2026-11-17 | Intuición 305 — la mitad no nota el cambio de interlocutor; en el traspaso bot-humano se protege el contexto, no la cara (resumen y reseñas; lectura débil) |
| F-690 | 🟢 A | 2026-11-17 | Intuición 306 — la cognición encarnada son seis tesis con respaldo desigual; la de descarga en el entorno es la útil (resumen y copia en PhilArchive; lectura débil) |
| F-671 | 🟢 A | 2026-11-18 | Intuición 307 — lo distinto se siente más largo en milisegundos; no estirar el efecto a esperas de días; dos explicaciones rivales piden jugadas distintas (resumen y fichas; lectura débil) |
| F-1068 | 🟢 A | 2026-11-18 | Intuición 308 — el programa de lealtad compra conducta, no actitud; la renovación comprada no repara la desconfianza (resumen; texto cerrado; lectura débil) |
| F-651 | 🟢 A | 2026-11-18 | Intuición 309 — una réplica cortada en un punto seguro mide un indicador temprano y presta el resto; cuidado con pilotos que proyectan la venta desde el clic (resumen, nota APA y comentarios; lectura débil) |
| F-709 | 🟢 A | 2026-11-19 | Intuición 310 — si los defensores de un efecto diseñan la prueba y da cero, no es palanca de diseño; la fatiga declarada sí parece moderar (resúmenes y fichas; lectura débil) |
| F-574 | 🟢 A | 2026-11-19 | Intuición 311 — un modelo de lenguaje se equivoca distinto que una persona; clasificar sus errores antes de usarlo para simular clientes (resumen y prensa; lectura débil) |
| F-704 | 🟢 A | 2026-11-19 | Intuición 312 — antes de culpar a la muestra, verificar que el efecto exista; las interacciones rasgo-tratamiento se caen primero (resúmenes y reseña; lectura débil) |
| F-1067 | 🟢 A | 2026-11-20 | Intuición 313 — el avance regalado acelera la meta si es creíble y proporcional; tras el canje, reabrir meta (ficha y resúmenes; lectura débil) |
| F-719 | 🟢 A | 2026-11-20 | Intuición 314 — la repetición construye simpatía, no comprensión; no cierra la desconfianza (resúmenes y secundarias; lectura débil) |
| F-656 | 🟢 A | 2026-11-20 | Intuición 315 — quien no cree el escenario obedece más; una prueba sin nada en juego infla la aceptación (resúmenes y prensa; lectura débil) |
| F-1077 | 🟢 A | 2026-11-21 | Intuición 316 — bajar de nivel cuesta más lealtad de la que gana subir; diseñar la salida de los niveles antes de lanzarlos (resúmenes y citas; lectura débil) |
| F-1072 | 🟢 A | 2026-11-21 | Intuición 317 — un push puede subir más el canje que la venta; medir venta neta del costo del premio, por segmento (resumen oficial; lectura débil) |
| F-710 | 🟢 A | 2026-11-21 | Intuición 318 — la fama de un estudio mide novedad, no solidez; pedir muestra y réplica antes que la revista (reseñas y prensa; lectura débil) |
| F-571 | 🟢 A | 2026-11-22 | Intuición 319 — un modelo más coherente que las personas es mal espejo del cliente; probarlo con el encuadre real del precio (resumen y columna VoxEU; lectura débil) |
| F-799 | 🟢 A | 2026-11-22 | Intuición 320 — si bajar el precio no masifica, el freno es confianza y liquidez; invertir en el canal confiable y en el momento de cobro (resúmenes y reporte NY Fed; lectura débil) |
| F-792 | 🟢 A | 2026-11-22 | Intuición 321 — el seguro protege comida en el pobre y patrimonio en el menos pobre; dos promesas, y no citar cifras de borrador (resúmenes NBER; lectura débil) |
| F-598 | 🟢 A | 2026-11-23 | Intuición 322 — el agente de IA aprueba el 99,8% de los controles de atención; verificar que respondió una persona antes de decidir con una encuesta online (resumen y comentarios; lectura débil) |
| F-653 | 🟢 A | 2026-11-23 | Intuición 323 — la obediencia promedio de Milgram fue 43,6%, no 65%; buscar el rango entre condiciones antes de citar la cifra icónica (resumen y PMC; lectura débil) |
| F-575 | 🟢 A | 2026-11-23 | Intuición 324 — resolver una prueba de «leer la mente» no prueba comprensión; probar al agente con casos reformulados (PubMed, preprint y revisiones; lectura débil) |
| F-694 | 🟢 A | 2026-11-24 | Intuición 325 — la compresa caliente no vuelve generosa a la gente; pedir réplicas directas, no conceptuales, antes de invertir en «ambiente cálido» (resumen y comentarios; lectura débil) |
| F-724 | 🟢 A | 2026-11-24 | Intuición 326 — la aversión a la pérdida se achica con el conocimiento del atributo; encuadrar en pérdidas rinde más con el novato y el mayor (resumen y nota de prensa; lectura débil) |
| F-666 | 🟢 A | 2026-11-24 | Intuición 327 — una espera se juzga contra las esperas previas; comunicar consistencia, no el récord (resumen y PMC; lectura débil) |
| F-681 | 🟢 A | 2026-11-25 | Intuición 330 — los principios de agrupamiento visual son sólidos y sus explicaciones viejas no; diseñar la cotización con el fenómeno y probar cuál gana cuando chocan (resumen y fichas; lectura débil) |
| F-581 | 🟢 A | 2026-11-25 | Intuición 329 — la IA generativa acelera tareas cerradas y el 68% entrega el borrador sin editar; medir el piloto con el contexto real y revisar contenido (documento de trabajo; lectura media) |
| F-662 | 🟢 A | 2026-11-25 | Intuición 328 — el incentivo chico puede hacer creer en lo hecho y el grande solo compra la conducta; el clásico es frágil, probar en piloto (resúmenes y textos docentes; lectura débil) |
| F-725 | 🟢 A | 2026-11-26 | Intuición 331 — el peso de la pérdida cambia con el rango de montos mostrado; la atenuación resiste, la inversión no replicó; probar el encuadre con dos menús (resumen, PMC, crítica y réplica; lectura débil) |
| F-1069 | 🟢 A | 2026-11-26 | Intuición 332 — corregir la autoselección divide por siete el efecto de un programa de lealtad; preguntar cuánto gastaría el afiliado sin afiliarse (resúmenes y nota de prensa; lectura débil) |
| F-712 | 🟢 A | 2026-11-26 | Intuición 333 — la fuerza de la evidencia original y lo sorprendente del efecto predicen la réplica; dividir el efecto publicado por dos al planificar (resúmenes y repositorios; lectura débil) |
| F-715 | 🟢 A | 2026-11-27 | Intuición 334 — se prefiere más dolor con mejor final; la prueba fue con dolor leve y breve: probar el cierre suave del siniestro midiendo renovación (resúmenes y reseñas; lectura débil) |
| F-743 | 🟢 A | 2026-11-27 | Intuición 335 — El Niño resta en unos países, suma en otros y sube precios: preguntar quién pierde y por qué canal (resúmenes FMI y RePEc; lectura débil) |
| F-1074 | 🟢 A | 2026-11-27 | Intuición 336 — la caducidad de puntos sube la compra solo en el cliente con holgura; segmentar por capacidad de respuesta (fichas y página de la autora; lectura débil) |
| F-730 | 🟢 A | 2026-11-28 | Intuición 337 — el esfuerzo propio sube el valor solo si la tarea termina; medir qué parte del flujo de autoservicio se completa (resúmenes y repositorio de Harvard; lectura débil) |
| F-726 | 🟢 A | 2026-11-28 | Intuición 338 — comparar grupos solo sobre los mismos estímulos; si no, la diferencia puede ser de mezcla (resúmenes y respuesta de los autores; lectura débil) |
| F-1078 | 🟢 A | 2026-11-28 | Intuición 339 — bajar de nivel destruye más rentabilidad en el cliente alto; calcular lo que deja de aportar y ofrecer salida suave (resumen DOAJ y fichas; lectura débil) |
| F-708 | 🟢 A | 2026-11-29 | Intuición 340 — una réplica de 23 laboratorios que da cero no se rescata con el subgrupo favorable; declarar el segmento antes de mirar (resúmenes, PMC y prensa; lectura débil) |
| F-680 | 🟢 A | 2026-11-29 | Intuición 341 — el efecto que se achica a medida que se acumulan estudios se está desinflando; el color sirve por contraste, no por «activación» (resumen y PMC; lectura débil) |
| F-736 | 🟢 A | 2026-11-29 | Intuición 342 — el sesgo del presente pesa más con esfuerzo que con dinero; atacar el trámite antes que el precio (resúmenes RePEc/Caltech/CESifo; lectura débil) |
| F-742 | 🟢 A | 2026-11-30 | Intuición 343 — el costo de un desastre dura más de cinco años; presupuestar renovaciones y cobranza deprimidas, no solo siniestros (resumen y notas de Dartmouth/NSF; lectura débil). Cierra el nivel 🟢A del ciclo |
| F-517 | 🔵 B | 2026-11-30 | Intuición 344 — la IA mejora la idea individual y homogeniza el conjunto; medir la dispersión de las propuestas (repositorio y resúmenes; lectura débil) |
| F-684 | 🔵 B | 2026-11-30 | Intuición 345 — las cantidades se comparan por proporción; diseñar recargos y escalas en saltos proporcionales (resúmenes y citas; lectura débil) |
| F-138 | 🔵 B | 2026-12-01 | Intuición 346 — el consentimiento comercial se retira a mitad de la llamada; bloquear el número antes de colgar (prensa y resúmenes; lectura débil) |
| F-441 | 🔵 B | 2026-12-01 | Intuición 347 — una revisión sobre el fracaso no respalda la cifra de fracaso que circula; pedir la página del número (ficha RePEc y citas; lectura débil) |
| F-784 | 🔵 B | 2026-12-01 | Intuición 348 — un plan de prevención para empresas cuida la cartera, no al hogar; separar negocio de reputación (presentación parcial y prensa; lectura débil) |
| F-938 | 🔵 B | 2026-12-02 | Intuición 349 — una brecha entre países no dice quién gana dentro del rezagado; separar capacidad de adoptar de ganancia por adoptar (resúmenes RePEc/LUISS; lectura débil) |
| F-217 | 🔵 B | 2026-12-02 | Intuición 350 — una proyección oficial caduca; buscar la última revisión y qué componente la movió (prensa sobre el Reporte de Inflación de junio de 2026; lectura débil) |
| F-452 | 🔵 B | 2026-12-02 | Intuición 351 — el precio de un exit mide la apuesta del comprador; compararlo con la valuación pico y la utilidad prometida (comunicados y prensa; lectura débil) |
| F-480 | 🔵 B | 2026-12-03 | Intuición 352 — un salto de utilidad de un trimestre sobre el peor año mide la base; compararlo con el año anterior y el promedio de cinco años (resúmenes NAIC y S&P Global; lectura débil) |
| F-1032 | 🔵 B | 2026-12-03 | Intuición 353 — un ahorro contra contrafactual calculado por quien dictó la regla es autoevaluación; pedir la medición independiente (nota de la Comisión, Consejo y BEUC; lectura débil) |
| F-996 | 🔵 B | 2026-12-03 | Intuición 354 — el diseño estratégico en Perú tiene un problema de poder antes que de método; atar cada proyecto a la métrica de quien decide (resultados del repositorio de Palermo; lectura débil) |
| F-265 | 🔵 B | 2026-12-04 | Intuición 355 — quien hace cumplir primero una ley nueva es el demandante organizado y la primera sanción es una orden de corregir; preguntar quién demandaría y por qué canal (blogs de proveedores; lectura débil) |
| F-763 | 🔵 B | 2026-12-04 | Intuición 356 — la cifra de daño de un desastre depende de la fecha de corte y de quién la calcula; mostrar el rango y separar daño por producto (Congreso, CIP y prensa; lectura débil) |
| F-374 | 🔵 B | 2026-12-04 | Intuición 357 — un ecosistema que crece 117% sobre su peor año sigue siendo chico y la mitad son proveedores; elegir socios por integración, no por ronda (MAPFRE y prensa sectorial; lectura débil) |
| F-1011 | 🔵 B | 2026-12-05 | Intuición 358 — una disciplina entera descansa en un estudio de 46 pacientes; ver si lo posterior probó lo mismo o un pariente (PubMed, resúmenes y revisión HERD 2024; lectura débil) |
| F-48 | 🔵 B | 2026-12-05 | Intuición 359 — un conteo oficial de atenciones mide oferta registrada, no demanda; pedir definición y fecha de corte (gob.pe y El Peruano vía búsqueda; lectura débil) |
| F-482 | 🔵 B | 2026-12-05 | Intuición 360 — dos tasas de crecimiento del mismo mercado suelen medir ventanas distintas; alinear la base (informes Moody's/PCR vía Interseguro y prensa; lectura débil) |
| F-4 | 🟡 C | 2026-12-06 | Intuición 361 — «quiero que haga X» es preferencia sin precio; buscar la pregunta de pago antes de vender el atributo (página y comunicados de Bain; lectura débil) |
| F-988 | 🟢 A | 2026-12-06 | Intuición 362 — lo que replica de la experimentación es el filtro de ideas malas, no el acelerador; réplica del mismo grupo con 759 empresas (EconPapers y repositorios; lectura débil) |
| F-1114 | 🟢 A | 2026-12-06 | Intuición 363 — 93% de ingresos en centros de datos: el crecimiento del proveedor es el gasto de otros; leer el desglose por cliente (comunicado de NVIDIA y prensa; lectura débil) |
| F-33 | 🔵 B | 2026-12-07 | Intuición 364 — utilidad récord y precios en baja conviven; la renovación mira adelante (comunicados de Munich Re oct-nov 2026; lectura débil) |
| F-987 | 🟢 A | 2026-12-07 | Intuición 365 — el diseño rinde por posición, no por dosis; solo la inversión intensa se ve en ventas (IDEAS, Trento y JRC; lectura débil) |
| F-916 | 🟢 A | 2026-12-07 | Intuición 366 — el efecto de la gamificación sobre la conducta es el más chico y frágil (resumen en Springer; lectura débil) |
| F-163 | 🟡 C | 2026-12-08 | Intuición 367 — un tamaño de mercado citado de una consultora no hereda el rigor de quien lo cita; buscar la base medida (presentación del NCOIL y nota de la CAS; artículo no hallado; lectura débil) |
| F-990 | 🔵 B | 2026-12-08 | Intuición 368 — el mismo método toma seis formas; medir la práctica que cambió, no el nombre (registro de Chalmers; lectura débil) |
| F-1028 | 🟢 A | 2026-12-08 | Intuición 369 — lo circular rentable puede subir la producción total; medir el total (resumen de Wiley y citas; lectura débil) |
| F-160 | 🟠 D | 2026-12-09 | Intuición 370 — el récord de suscripción del 1T 2026 se apoya en reservas liberadas y pocas catástrofes; el año de accidente da 96,6% (AM Best en Business Wire; lectura débil) |
| F-1137 | 🟢 A | 2026-12-09 | Intuición 371 — el efecto de la innovación es un techo para el diseño, no un aval (página de Elsevier; lectura débil) |
| F-1019 | 🟢 A | 2026-12-09 | Intuición 372 — la atmósfera mueve el agrado más que la compra, y más en servicios (repositorios y EurekAlert; lectura débil) |
| F-34 | 🟠 D | 2026-12-10 | Intuición 373 — un ROE récord es la foto del pico, no la promesa del año siguiente (ficha del ledger; lectura débil) |
| F-389 | 🔵 B | 2026-12-10 | Intuición 374 — la adopción de IA en diseño va por delante de la empresa: 60% con cuentas personales (ficha del ledger; lectura débil) |
| F-1017 | 🟢 A | 2026-12-10 | Intuición 375 — la obra física bajó la violencia, pero viene en paquete con otras inversiones (resumen y PDF de EAFIT vía búsqueda; lectura débil) |
| F-1116 | 🟠 D | 2026-12-11 | Intuición 376 — «en deterioro» para el reasegurador es poder de negociación para el comprador (prensa especializada y F-1308; lectura débil) |
| F-1134 | 🔵 B | 2026-12-11 | Intuición 377 — el sprint de diseño enseña pero no sube la intención de adoptar (resumen IRVAPP y CORDIS; lectura débil) |
| F-1125 | 🟢 A | 2026-12-11 | Intuición 378 — la fricción de comparar pesa más que la información disponible (ficha y resumen NBER; lectura débil) |
| F-1117 | 🟠 D | 2026-12-12 | Intuición 379 — el piso de «al menos 10%» lo supera el consenso a medida que llega la renovación (notas de prensa especializada; lectura débil) |
| F-1132 | 🔵 B | 2026-12-12 | Intuición 380 — experimentar temprano rinde más que experimentar mucho; desempeño autodeclarado (resumen y repositorios; lectura débil) |
| F-1041 | 🟢 A | 2026-12-12 | Intuición 381 — el co-diseño mejora la aceptación, no todavía la salud: 4 de 17 resultados (resumen en PMC; lectura débil) |
| F-1118 | 🟠 D | 2026-12-13 | Intuición 382 — la encuesta de expectativas acierta la dirección y se queda corta en el tamaño: 86% espera bajas (prensa especializada; lectura débil) |
| F-1153 | 🔵 B | 2026-12-13 | Intuición 383 — Accenture cuenta la IA en reservas y no desglosa el diseño (prensa sobre resultados; lectura débil) |
| F-1029 | 🟢 A | 2026-12-13 | Intuición 384 — reusar celulares pierde ~29% del ahorro por rebote (resumen y extractos en Frontiers; lectura débil) |
| F-1313 | 🟢 A | 2026-12-14 | Intuición 385 — las marcas rivales comparten clientes: más de 20 categorías, perfiles casi iguales (resumen vía búsqueda; lectura débil) |
| F-529 | 🔵 B | 2026-12-14 | Intuición 386 — Credicorp: innovación en 8,1% con meta de 10%, pero Yape sale de la cartera hacia 2026 (resúmenes de la llamada; lectura débil) |
| F-1119 | 🟢 A | 2026-12-14 | Intuición 387 — la mayoría elige planes dominados por no entender el seguro, no por el menú (resumen vía RePEc; lectura débil) |
| F-1314 | 🟢 A | 2026-12-15 | Intuición 388 — el seguro de vida sigue a la inflación, la banca y las instituciones, no a la educación; la versión de 2002 decía otra cosa (resumen vía RePEc; lectura débil) |
| F-1205 | 🔵 B | 2026-12-15 | Intuición 389 — 41,4% con problema crónico y solo 40% de ellos buscó atención; 90,7% con seguro (nota del INEI y prensa; lectura débil) |
| F-1120 | 🟢 A | 2026-12-15 | Intuición 390 — la inscripción sube hasta ~15 planes y cae pasados 30; pega más en baja cognición (resumen de Health Affairs Forefront; lectura débil) |
| F-1312 | 🔵 B | 2026-12-16 | Intuición 391 — la demografía combinada segmenta tan bien como la psicografía (resumen de Emerald vía búsqueda; lectura débil) |
| F-1341 | 🔵 B | 2026-12-16 | Intuición 392 — el Estado exige WCAG 2.2 de forma progresiva, aprobado en 2025 (ficha de gob.pe y nota de la PCM vía búsqueda; lectura débil) |
| F-1214 | 🟢 A | 2026-12-16 | Intuición 393 — comunicación interna → identificación y satisfacción → orientación al cliente en 293 vendedores de seguros (resumen vía búsqueda; lectura débil) |
| F-1084 | 🟡 C | 2026-12-17 | Intuición 394 — insignias y acciones gamificadas: el resumen dice que acortan el ciclo de compra sin subir el ingreso; la ficha dice que no cambian el ciclo (resumen vía búsqueda; lectura débil) |
| F-1130 | 🔵 B | 2026-12-17 | Intuición 395 — MAPFRE Perú 1T 2026: primas −1,7% en euros (más en soles), resultado +24% con ratio combinado 102,4% (PDF oficial; lectura completa) |
| F-1371 | 🟢 A | 2026-12-17 | Intuición 396 — el deducible alto baja el gasto 11,8%-13,8% por menos consumo, no por comparar precios (ficha; lectura débil) |
| F-1087 | 🟠 D | 2026-12-18 | Intuición 397 — Starbucks relanza su programa con niveles y menor acumulación para muchos; reacción negativa sin cifras de bajas (resúmenes de prensa vía búsqueda; lectura débil) |
| F-1131 | 🔵 B | 2026-12-18 | Intuición 398 — Mapfre Perú 1T 2025: primas 243,5 M€ (+20,1% en euros, +14,1% local), ratio combinado 94,8% (página oficial de resultados; resumen) |
| F-1372 | 🟢 A | 2026-12-18 | Intuición 399 — red limitada en Massachusetts: ~10% se cambia con tres meses sin prima; ahorro del pagador 4,2% (ficha y cita vía búsqueda; lectura débil) |
| F-1101 | 🟠 D | 2026-12-19 | Intuición 400 — Falabella cambia CMR Puntos por Fpuntos en Chile: mismo valor del punto, sin cifras de resultados (resúmenes de prensa vía búsqueda; lectura débil) |
| F-1204 | 🔵 B | 2026-12-19 | Intuición 401 — APEIM NSE 2025: la búsqueda no confirma los porcentajes ni los 10,36 M de hogares de la ficha (búsqueda; lectura débil) |
| F-1006 | 🟢 A | 2026-12-19 | Intuición 402 — octógonos en Perú: bebidas con sello de 59% a 31% y comidas de 82% a 62% en dos años (resumen vía búsqueda; lectura débil) |
| F-1099 | 🟠 D | 2026-12-20 | Intuición 403 — Inkafarma y Mifarma 3T 2020: ingresos +9,6%; la cifra de 12 M de suscriptores es de junio de 2020 (búsqueda; lectura débil) |
| F-1239 | 🔵 B | 2026-12-20 | Intuición 404 — diagnóstico de microseguros del PNUD: 24-mar-2026, 22 entrevistas, foco en desastres, sin cifras (búsqueda; lectura débil) |
| F-1391 | 🟢 A | 2026-12-20 | Intuición 405 — Show Me My Health Plans: OR 2,52 en términos, sin efecto en costos, OR 10,32 plata u oro (tabla vía búsqueda; lectura débil) |
| F-1091 | 🟠 D | 2026-12-21 | Intuición 406 — Shoppers Optimum: de 34.000 a 40.000 puntos por el premio de US$75; petición en línea (búsqueda; lectura débil) |
| F-1379 | 🔵 B | 2026-12-21 | Intuición 407 — KFF 2013: 54% cotiza, 18% de esos cambia de aseguradora (~10% del total) (búsqueda; lectura débil) |
| F-1211 | 🟢 A | 2026-12-21 | Intuición 408 — retención automática en Massachusetts: ~14% de adultos retenidos al año en plan de prima cero (búsqueda; lectura débil) |
| F-5 | 🟠 D | 2026-12-22 | Intuición 409 — sismos: 3,3% de viviendas (4,7%-4,9% urbanas), 88%-90% por hipoteca, 12% la conserva (Gestión completa; Infobae no abre; lectura débil) |
| F-173 | 🔵 B | 2026-12-22 | Intuición 410 — lineamientos de INDECOPI sin año confirmado; hay otros de 2001 y 2019 (búsqueda; lectura débil) |
| F-1403 | 🟢 A | 2026-12-22 | Intuición 411 — telemática: −21% de frenadas bruscas entre quienes adoptan, 26 semanas (búsqueda; lectura débil) |
| F-1115 | 🔵 B | 2026-12-22 | Intuición 412 — canal preferido en Perú por momento e ingreso, 480 encuestados (PDF completo de BCG; lectura completa) |
| F-1315 | 🔵 B | 2026-12-23 | Intuición 413 — dictamen de farmacias al sistema de salud: oposición de COMEXPERÚ, sin voto del Pleno hallado (búsqueda; lectura débil) |
| F-1210 | 🔵 B | 2026-12-23 | Intuición 414 — pago automático y caducidad en vida; el cambio a factura es el momento de fuga (búsqueda; lectura débil) |
| F-1413 | 🟢 A | 2026-12-23 | Intuición 415 — comparadores en línea: −8% a −15% en vida temporal, solo en lo que cubrían (resumen en OpenAlex; lectura débil) |
| F-1318 | 🔵 B | 2026-12-24 | Intuición 416 — triaje en farmacia: 70%-97,6% de coincidencia con el médico si hay protocolo (resumen en OpenAlex; lectura débil) |
| F-507 | 🔵 B | 2026-12-24 | Intuición 417 — penetración ~2%: la SBS no abre; APESEG da 2,04% y muestra que solo vida empuja (contraste; lectura débil) |
| F-1402 | 🟢 A | 2026-12-24 | Intuición 418 — reducir la inercia al elegir plan duplica la pérdida por selección adversa (resumen en OpenAlex; lectura débil) |
| F-1317 | 🟡 C | 2026-12-25 | Intuición 419 — concertación de farmacias: solo una de cinco cadenas apeló, y perdió (búsqueda; lectura débil) |
| F-1382 | 🔵 B | 2026-12-25 | Intuición 420 — crédito EPS de 2,25% de la planilla: el ingreso sigue al sueldo, no al costo médico (búsqueda; lectura débil) |
| F-1515 | 🟢 A | 2026-12-25 | Intuición 421 — agentes conectados: más pólizas nuevas, no más primas ni eficiencia (resumen en OpenAlex; lectura débil) |
| F-508 | 🟡 C | 2026-12-26 | Intuición 422 — proyecto de ley de farmacias: dictamen sin voto del Pleno encontrado (búsqueda; lectura débil) |
| F-1513 | 🟠 D | 2026-12-26 | Intuición 423 — EPS: retención de 87,7% y cambio de 2,7% no cierran entre sí (El Peruano y ficha; lectura débil) |
| F-1499 | 🟢 A | 2026-12-26 | Intuición 424 — trámites: 24,4% demoró o dejó atención; el daño no cae donde hay más trámites (resumen en OpenAlex; lectura débil) |
| F-1316 | 🟠 D | 2026-12-27 | Intuición 425 — farmacias: el gremio objetó dos veces la falta de mecanismo (búsqueda; lectura débil) |
| F-1489 | 🔵 B | 2026-12-27 | Intuición 426 — reclamos por EPS: la peor tasa es de Mapfre, el mayor volumen de Rímac (ficha; lectura débil) |
| F-1511 | 🟢 A | 2026-12-27 | Intuición 427 — empleadores: miden el costo y no la experiencia (resumen en OpenAlex; lectura débil) |
| F-38 | 🟠 D | 2026-12-28 | Intuición 428 — automedicación: manda la falta de tiempo, no la desconfianza; el tamaño cambia con la base (ficha y búsqueda; lectura débil) |
| F-1494 | 🟢 A | 2026-12-28 | Intuición 429 — autorización previa: ahorra US$96 por persona y deja a la mitad sin remedio (resumen en OpenAlex; lectura débil) |
| F-1516 | 🟢 A | 2026-12-28 | Intuición 430 — banca en línea: sube el costo por cliente y también la retención (resumen en OpenAlex; lectura débil) |
| F-49 | 🟠 D | 2026-12-30 | Intuición 431 — farmacias: 18% de las boticas y más de la mitad de las cadenas (ficha y búsqueda; lectura débil) |
| F-1497 | 🟢 A | 2026-12-30 | Intuición 432 — autorización electrónica: digitalizar el trámite no lo quita (resumen en OpenAlex; lectura débil) |
| F-1551 | 🟢 A | 2026-12-30 | Intuición 433 — seguro en Kenia: el momento de cobro pesa más que el precio (resumen en OpenAlex; lectura débil) |
| F-47 | 🟠 D | 2026-12-31 | Intuición 434 — PL 08488: sin voto del Pleno hallado, el plan debe cerrar sin la ley (ficha y búsqueda; lectura débil) |
| F-1408 | 🟢 A | 2026-12-31 | Intuición 435 — CVS 2025: parte del salto de Aetna viene de reservas de años anteriores (ficha y búsqueda; lectura débil) |
| F-1476 | 🟢 A | 2026-12-31 | Intuición 436 — inscripción automática: el formulario aleja a jóvenes, sanos y pobres (resumen en OpenAlex; lectura débil) |
| F-1122 | 🟢 A | 2027-01-01 | Intuición 437 — privacidad: el preocupado no se va, comparte menos (resumen en OpenAlex; lectura débil) |
| F-1518 | 🟢 A | 2027-01-01 | Intuición 438 — autoservicio: la preparación del cliente media el primer uso (resumen en OpenAlex; lectura débil) |
| F-1448 | 🟢 A | 2027-01-01 | Intuición 439 — Brasil: más demanda y menos operadoras de salud (ficha y resumen en OpenAlex; lectura débil) |
| F-1121 | 🟢 A | 2027-01-02 | Intuición 440 — pie en la puerta: varios procesos, unos suben y otros bajan la aceptación (resumen en OpenAlex; lectura débil) |
| F-1531 | 🟢 A | 2027-01-02 | Intuición 441 — consejo médico: los 13 modelos cedieron ante la insistencia (resumen en OpenAlex; lectura débil) |
| F-1482 | 🟢 A | 2027-01-02 | Intuición 442 — lista quirúrgica: muertes de 1,5% a 0,8%, sin grupo de control (resumen en OpenAlex; lectura débil) |
