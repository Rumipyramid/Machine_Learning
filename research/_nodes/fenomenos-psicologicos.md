# Fenómenos psicológicos clásicos: qué sobrevive a la replicación

> Documento de investigación **acumulativo** — capa transversal del segundo cerebro. Fuente persistente y versionada en el repositorio.
> Fecha de elaboración: 2026-10-04 · Última actualización: 2026-12-31 · Versión: **v1.0**
> Origen: pedido del usuario: *"busca fenómenos psicológicos como el registrado por Asch, el de Milgram o los estudios en percepción del tiempo, forma, color, cognición encarnada, etc. como una capa más de conocimiento"*.
> Método: cuatro investigaciones en paralelo (registro empírico + teórico/crítico); cada fuente verificada contra su resumen o ficha oficial. Fuentes **F-647 a F-741** (nuevas) + F-220 a F-226 y F-545 (ya en el ledger).

## 0. 🎯 Alcance: por qué es una "capa"

Los otros nodes del cerebro son **temas** (seguros, diseño, IA). Este es una **capa de base**: el catálogo de los fenómenos psicológicos clásicos que esos temas citan —a veces sin decirlo— para justificar decisiones de diseño, de venta o de modelado. Cada fenómeno trae su **estado de replicación**, porque buena parte de la psicología popular que se usa en diseño y marketing no sobrevivió a las réplicas a gran escala de la última década.

**Úsalo así:** antes de apoyar una decisión en un efecto psicológico ("el rojo da urgencia", "la gente obedece a la autoridad", "los clientes se agotan al decidir"), busca aquí su estado. Si dice 🔴 o 🟠, el argumento necesita otra base.

**Fuera de alcance:** la evidencia de *nudges* aplicados (está en [[behavioral-design-estado-disciplina]]) y la conducta frente a la IA (está en [[conducta-humano-ia]]); aquí van los fenómenos de base que ambos usan.

## 1. Cómo leer el estado

| Estado | Qué significa | Criterio |
|---|---|---|
| 🟢 ROBUSTO | El efecto aparece de forma consistente | Meta-análisis, réplica multi-laboratorio o estudio transcultural grande que lo confirma |
| 🔵 REPLICADO CON MATICES | El efecto existe, pero más chico, más variable o con otra explicación que la original | Réplicas lo confirman con condiciones, moderadores o tamaño menor |
| 🟡 MIXTO | Réplicas a favor y en contra sin resolver | Resultados dispares según contexto o método |
| 🟠 EN DISPUTA | El efecto mismo se discute (dato vs. artefacto de medición) | Hay crítica metodológica publicada y respuesta, sin cierre |
| 🔴 NO REPLICADO | Réplicas de alto poder no lo encuentran | Registered Replication Report, Many Labs o réplica directa preregistrada con efecto ≈ 0 |

**Tablero (44 fenómenos):** 🟢 ROBUSTO 13 · 🔵 REPLICADO CON MATICES 19 · 🟡 MIXTO 2 · 🟠 EN DISPUTA 2 · 🔴 NO REPLICADO 8

**Dato verificado vs. inferencia:** "Qué es", "Replicación" y "Tamaño" vienen de los resúmenes oficiales verificados (cuando una cifra viene de una fuente secundaria se dice). "Para diseño, seguros e IA" es **inferencia** de este cerebro: hipótesis a probar, no hallazgo.

### 1.1 Tabla rápida
| Fenómeno | Estado | Bloque | Estudio canónico |
|---|---|---|---|
| Conformidad con la mayoría (paradigma de Asch) | 🔵 REPLICADO CON MATICES | §2 | F-647 |
| Obediencia a la autoridad (paradigma de Milgram) | 🔵 REPLICADO CON MATICES | §2 | F-650 |
| Experimento de la prisión de Stanford (crueldad por rol) | 🔴 NO REPLICADO | §2 | F-657 |
| Efecto espectador (bystander effect) | 🔵 REPLICADO CON MATICES | §2 | F-226 |
| Formación de normas grupales ante la ambigüedad (Sherif, efecto autocinético) | 🔵 REPLICADO CON MATICES | §2 | F-661 |
| Disonancia cognitiva por complacencia inducida | 🔴 NO REPLICADO | §2 | F-662 |
| Prueba social con normas descriptivas ('la mayoría hace X') | 🟡 MIXTO | §2 | F-664 |
| Ley de Vierordt (efecto de tendencia central en el tiempo) | 🔵 REPLICADO CON MATICES | §3 | F-666 |
| Modelo de compuerta atencional (Zakay y Block): atención, carga y duración percibida | 🟢 ROBUSTO | §3 | F-668 |
| Dilatación del tiempo por emoción y miedo | 🔵 REPLICADO CON MATICES | §3 | F-669 |
| Efecto oddball (lo inesperado dura más) | 🔵 REPLICADO CON MATICES | §3 | F-671 |
| Espera percibida en servicios y barras de progreso | 🔵 REPLICADO CON MATICES | §3 | F-672 |
| Efecto bouba/kiki (forma-sonido) | 🟢 ROBUSTO | §3 | F-675 |
| Correspondencias crossmodales | 🟢 ROBUSTO | §3 | F-677 |
| Asociaciones color-emoción transculturales | 🟢 ROBUSTO | §3 | F-678 |
| Efecto del rojo en el desempeño | 🔴 NO REPLICADO | §3 | F-679 |
| Principios Gestalt de organización perceptual | 🟢 ROBUSTO | §3 | F-681 |
| Ceguera por falta de atención (gorila invisible) | 🟢 ROBUSTO | §3 | F-682 |
| Ceguera al cambio | 🟢 ROBUSTO | §3 | F-683 |
| Ley de Weber-Fechner | 🔵 REPLICADO CON MATICES | §3 | F-684 |
| Efecto McGurk | 🔵 REPLICADO CON MATICES | §3 | F-685 |
| Efecto Stroop | 🟢 ROBUSTO | §3 | F-687 |
| Cognición encarnada (marco teórico) | 🟠 EN DISPUTA | §4 | F-689 |
| Calidez física → calidez social | 🔴 NO REPLICADO | §4 | F-693 |
| Poses de poder | 🔵 REPLICADO CON MATICES | §4 | F-695 |
| Feedback facial (sonreír para sentirse mejor) | 🔵 REPLICADO CON MATICES | §4 | F-699 |
| Peso físico → importancia | 🔴 NO REPLICADO | §4 | F-703 |
| Priming de vejez → caminar más lento | 🔴 NO REPLICADO | §4 | F-705 |
| Agotamiento del ego | 🔴 NO REPLICADO | §4 | F-707 |
| Efecto Macbeth (limpieza física ↔ moralidad) | 🔴 NO REPLICADO | §4 | F-710 |
| Crisis de replicación: qué sobrevivió | 🟢 ROBUSTO | §4 | F-712 |
| Regla pico-final y negligencia de la duración | 🔵 REPLICADO CON MATICES | §5 | F-715 |
| Efecto de mera exposición | 🔵 REPLICADO CON MATICES | §5 | F-719 |
| Efecto de dotación (brecha WTA-WTP) | 🟠 EN DISPUTA | §5 | F-223 |
| Aversión a la pérdida | 🔵 REPLICADO CON MATICES | §5 | F-221 |
| Efecto señuelo (atracción o dominancia asimétrica) | 🔵 REPLICADO CON MATICES | §5 | F-728 |
| Efecto IKEA | 🔵 REPLICADO CON MATICES | §5 | F-730 |
| Fluidez de procesamiento | 🔵 REPLICADO CON MATICES | §5 | F-225 |
| Memoria reconstructiva y efecto de desinformación | 🟢 ROBUSTO | §5 | F-732 |
| Anclaje | 🟢 ROBUSTO | §5 | F-220 |
| Encuadre ganancia vs. pérdida | 🟢 ROBUSTO | §5 | F-222 |
| Descuento hiperbólico / sesgo del presente | 🔵 REPLICADO CON MATICES | §5 | F-735 |
| Ilusión de control | 🔵 REPLICADO CON MATICES | §5 | F-737 |
| Test del malvavisco (demora de la gratificación) | 🟡 MIXTO | §5 | F-739 |

## 2. Influencia social y obediencia

### 2.1 Conformidad con la mayoría (paradigma de Asch) — 🔵 REPLICADO CON MATICES

- **Qué es:** Ante una mayoría unánime que da una respuesta claramente equivocada (comparar largos de líneas), una parte de las personas repite la respuesta del grupo aunque contradiga lo que ven.
- **Replicación:** El meta-análisis de Bond & Smith (1996; 133 estudios, 17 países) confirma el efecto pero muestra que no es una constante universal: es mayor en culturas colectivistas y en EE.UU. bajó desde los años 50 (F-648). La réplica de Franzen & Mader (2023, N=210, Suiza) obtuvo 33% de error en ensayos críticos, igual que Asch; con incentivo monetario por acertar baja a 25% y en opiniones políticas sube a 38% (F-649).
- **Tamaño del efecto:** ~1/3 de ensayos críticos conformes (Asch 1956; Franzen & Mader 2023: 33%; 25% con incentivo). Bond & Smith: magnitud media no disponible en el resumen leído.
- **Mecanismo:** Dos motivos clásicos: influencia informativa (el grupo como evidencia de lo correcto) e influencia normativa (evitar desentonar/rechazo); ver F-224 (metas de precisión, afiliación y autoimagen). Que el incentivo reduzca pero no elimine la conformidad sugiere que ambos operan. Los rasgos de personalidad casi no la predicen (solo apertura, en Franzen & Mader).
- **Para diseño, seguros e IA (inferencia):** en venta asistida o en grupo (familia, comité de empresa) la opinión de la mayoría presente puede pesar más que el análisis de la póliza; poner en juego la precisión (consecuencias reales de equivocarse, como el incentivo) reduce el arrastre. En interfaces con varios agentes de IA o con 'votos' visibles, una mayoría unánime puede arrastrar el juicio del usuario aunque esté equivocada; mostrar disenso o evidencia independiente es una salvaguarda. El efecto varía por cultura: no transferir cifras de EE.UU./Europa a Perú sin medir.
- **Actualización 2026-10-25 (/seeker, búsqueda adversarial):**
  - *Asch midió más independencia que conformidad.* Cerca de dos tercios de los ensayos críticos fueron correctos y solo 6 de 123 personas se conformaron siempre; los manuales lo cuentan al revés (F-985, leído en fuente secundaria).
  - *El efecto depende de quién y cuándo.* Una réplica exacta con estudiantes británicos de ciencias casi no lo encontró: 1 de 396 ensayos (F-984, débil: boletín breve y otra muestra). Una réplica en Japón sin actores lo reprodujo en mujeres (4,41 de 12 ensayos frente a 3,44 en Asch) y no en hombres (F-983).
  - *¿Cambia lo que se ve o solo lo que se dice?* Las dos cosas, según la tarea. Con líneas claras, como en Asch, la mayoría de quienes se conformaron sabía en privado que el grupo se equivocaba: es complacencia pública. Con estímulos ambiguos, la mayoría sesga la información sensorial que la persona absorbe y no solo su criterio de respuesta (modelo de difusión y EEG: F-981, F-982; muestras pequeñas y tareas simples).
  - *Lectura:* "un tercio se conforma" es cierto como promedio de ensayos en ciertas muestras, no como rasgo humano fijo. Para seguros: la presión del grupo pesa más cuando la decisión es ambigua (cuánto cubrir), justo donde además cambia la percepción y no solo la respuesta.
- **Fuentes:** F-647, F-648, F-649, F-224, F-981, F-982, F-983, F-984, F-985

### 2.2 Obediencia a la autoridad (paradigma de Milgram) — 🔵 REPLICADO CON MATICES

- **Qué es:** Personas comunes siguen órdenes de un experimentador de dar descargas eléctricas (falsas) cada vez más fuertes a otra persona, en el contexto de un supuesto estudio de aprendizaje.
- **Replicación:** La conducta se reproduce: Burger (2009, N=70) detuvo el experimento en 150 V por ética y halló tasas de obediencia solo algo menores que 45 años antes (F-651); Doliński et al. (2017, Polonia) reportan ~90% dispuesto a llegar al nivel más alto del generador acotado (F-652). Pero la tasa varía mucho según la variante: síntesis de 21 condiciones (N=740) da 43,6% de obediencia hasta 450 V, no 65% (F-653). Lo que está en disputa es la interpretación ('obediencia ciega'): el archivo de Yale muestra participantes identificados con la causa científica (F-655) y un análisis inédito indica que quienes dudaban de que el dolor fuera real obedecían más (F-656).
- **Tamaño del efecto:** Milgram 1963: 26 de 40 (65%) llegaron a 450 V. Síntesis de 21 condiciones: 43,6% (N=740). Doliński 2017: ~90% hasta el máximo de su versión acotada. Packer 2008: 36,8% de los que desobedecen lo hacen justo en 150 V (vs 3,5% esperado al azar).
- **Mecanismo:** Explicación clásica: 'estado agéntico' (la persona se ve como instrumento de la autoridad). Alternativa vigente: seguidismo comprometido (engaged followership) — se obedece cuando uno se identifica con la meta colectiva que la autoridad encarna (la ciencia) (F-655). Moduladores con evidencia: legitimidad y consistencia del experimentador, cercanía con la víctima, presión del grupo para desobedecer (F-653). Punto de quiebre: el primer pedido explícito de la víctima de parar (150 V) concentra la desobediencia (F-654). Amenaza a la validez: incredulidad de los participantes (F-656).
- **Para diseño, seguros e IA (inferencia):** en servicios y en IA conversacional, una 'autoridad' (asesor, médico, agente de IA con tono experto) puede llevar a aceptar recomendaciones sin examen, sobre todo si se enmarca como parte de una causa compartida ('cuidar a tu familia'). Diseño defensivo: hacer visible y fácil el 'no' (el pedido explícito de parar es el momento en que más gente se detiene), dar a los usuarios señales de que otros también rechazan, y no usar la legitimidad de marca para empujar decisiones. Para personas sintéticas: F-545 (Aher et al. 2023) ya replica Milgram con LLMs; esta evidencia muestra que el 'valor humano de referencia' es muy variable (43,6% a 90%), lo que limita usarlo como prueba de fidelidad.
- **Fuentes:** F-650, F-651, F-652, F-653, F-654, F-655, F-656

### 2.3 Experimento de la prisión de Stanford (crueldad por rol) — 🔴 NO REPLICADO

- **Qué es:** Estudio de 1971 en que estudiantes asignados al azar como 'guardias' o 'presos' en una prisión simulada; se popularizó como prueba de que el rol, por sí solo, produce crueldad.
- **Replicación:** No hay réplica que lo sostenga y el análisis de archivo lo desarma: Le Texier (2019) revisó el archivo y entrevistó a 15 participantes; halló que los guardias recibieron instrucciones precisas sobre cómo tratar a los presos, no sabían que eran sujetos, la recolección de datos fue sesgada e incompleta y el diseño se basó en un ejercicio previo de alumnos (F-657). Haslam, Reicher & Van Bavel (2019) muestran, con grabaciones del archivo, que el experimentador alentó activamente a los guardias a 'ser duros' (F-658). No se encontró informe primario revisado por pares de Zimbardo que permita evaluar el efecto con datos (se publicó como relato, no como experimento controlado).
- **Tamaño del efecto:** no reportado (no hubo grupo de control ni medida cuantitativa del efecto)
- **Mecanismo:** La lectura clásica (el rol basta) queda refutada en la práctica por características de demanda (los participantes actúan lo que creen que se espera). Alternativa: liderazgo de identidad — la crueldad aparece cuando un líder convence a un grupo de que ser duro sirve a una causa compartida (F-658).
- **Para diseño, seguros e IA (inferencia):** no usar el SPE como argumento de 'la situación manda' en capacitaciones de fuerza de venta o diseño de cultura. Lo que sí sugiere la crítica: las conductas agresivas de un equipo (p. ej. venta presionada) suelen venir de lo que los líderes piden y premian, no del puesto; el control está en las instrucciones e incentivos.
- **Fuentes:** F-657, F-658

### 2.4 Efecto espectador (bystander effect) — 🔵 REPLICADO CON MATICES

- **Qué es:** Cuantas más personas presencian una emergencia, menor es la probabilidad de que cada una, individualmente, ayude.
- **Replicación:** Meta-análisis de Fischer et al. (2011; >7.700 participantes, 105 tamaños de efecto, 1960s-2010): efecto global g=-0,35, pero se atenúa cuando la situación se percibe peligrosa, hay un agresor presente o el costo de intervenir es físico (F-659). En la vida real, con 219 conflictos grabados por CCTV en Ámsterdam, Ciudad del Cabo y Lancaster, en 9 de cada 10 al menos un testigo intervino, y más testigos se asociaron con mayor probabilidad de que alguien intervenga (F-660).
- **Tamaño del efecto:** g = -0,35 (Fischer et al. 2011, nivel individual). Philpot et al. 2020: intervención en ~9/10 conflictos (nivel grupo).
- **Mecanismo:** Difusión de la responsabilidad, ignorancia pluralista (cada uno interpreta la calma de los demás como señal de que no pasa nada) y temor a quedar mal. Matiz clave: el efecto es sobre la probabilidad individual; a nivel grupo, más testigos pueden significar más ayuda total (F-660). En emergencias claras y peligrosas el efecto casi desaparece (F-659).
- **Para diseño, seguros e IA (inferencia):** en canales con muchos posibles 'ayudantes' (chats grupales, foros de clientes, alertas enviadas a toda una familia o a varios asesores) conviene asignar responsabilidad nominal ('Ana, ¿puedes confirmar?') en vez de avisos generales. En siniestros, una señal clara de peligro/urgencia reduce la pasividad. La cita F-226 ya advirtió que transferirlo a la venta 1-a-1 no está validado.
- **Fuentes:** F-226, F-659, F-660

### 2.5 Formación de normas grupales ante la ambigüedad (Sherif, efecto autocinético) — 🔵 REPLICADO CON MATICES

- **Qué es:** Ante un estímulo ambiguo (un punto de luz fijo en la oscuridad que parece moverse), las estimaciones de las personas convergen hacia una norma de grupo que luego persiste cuando juzgan solas.
- **Replicación:** En este bloque no se verificó ningún meta-análisis ni réplica multi-laboratorio moderna; el estado se apoya en que el hallazgo es la base aceptada de la influencia informativa (revisión F-224). Tratar el tamaño del efecto como no establecido.
- **Tamaño del efecto:** no reportado
- **Mecanismo:** Influencia informativa: cuando no hay criterio objetivo, los demás son la mejor información disponible; la norma se internaliza (persiste a solas), a diferencia de la conformidad pública de Asch.
- **Para diseño, seguros e IA (inferencia):** los seguros son productos ambiguos (difícil juzgar 'cuánto cubrir'); en esa ambigüedad las primeras referencias del grupo (familia, asesor, comparador) fijan la norma y persisten. Ofrecer referencias explícitas y bien fundadas (p. ej. coberturas típicas de personas parecidas) aprovecha el mecanismo sin manipular.
- **Fuentes:** F-661, F-224

### 2.6 Disonancia cognitiva por complacencia inducida — 🔴 NO REPLICADO

- **Qué es:** Al hacer o decir algo contrario a lo que uno piensa con poca justificación externa, la persona ajusta su actitud para que coincida con lo que hizo.
- **Replicación:** Replicación multi-laboratorio de Vaidis et al. (2024; 39 labs, 19 países, N=4.898): NO hubo diferencia de actitud entre escribir un ensayo contrario a la propia opinión con alta vs baja elección (la predicción central de la disonancia). Sí hubo cambio de actitud tras escribir el ensayo contrario frente a un ensayo neutro (F-663). Comentarios posteriores discuten si la condición de 'baja elección' realmente se percibió así.
- **Tamaño del efecto:** Festinger & Carlsmith 1959 (según reproducciones del artículo): agrado de la tarea +1,35 con US$1 vs -0,05 con US$20 y -0,45 control (escala -5 a +5). Vaidis 2024: diferencia alta-baja elección no significativa (no se obtuvo la cifra de d del resumen).
- **Mecanismo:** Teoría clásica: el malestar por la inconsistencia motiva a cambiar la actitud cuando no hay excusa externa (poca paga, alta elección). La réplica sugiere una alternativa más simple: el solo hecho de argumentar una postura (autopersuasión / generar argumentos) cambia la actitud, con o sin sensación de elección.
- **Para diseño, seguros e IA (inferencia):** técnicas de venta del tipo 'que el cliente se convenza solo por coherencia con un sí previo' descansan en un paradigma que no replicó en su forma clave. Lo que sí parece robusto es que pedirle a alguien que formule razones (p. ej. por qué protegería a su familia) mueve su actitud; usarlo con transparencia y sin forzar compromisos.
- **Fuentes:** F-662, F-663

### 2.7 Prueba social con normas descriptivas ('la mayoría hace X') — 🟡 MIXTO

- **Qué es:** Informar qué hace la mayoría de personas parecidas (norma descriptiva) para inducir la misma conducta; el caso emblemático son las tarjetas de reutilizar toallas en hoteles.
- **Replicación:** Goldstein, Cialdini & Griskevicius (2008, experimentos de campo en un hotel de EE.UU.): el mensaje 'la mayoría de huéspedes reutiliza' superó al mensaje ambiental estándar y la norma 'provincial' (huéspedes de esta habitación) fue la más eficaz (F-664). La réplica de Bohner & Schlüter (2014; dos hoteles en Alemania, N=724 y N=204): ambos mensajes subieron la reutilización frente a no poner mensaje, pero la norma descriptiva NO superó al mensaje estándar y el efecto de 'esta habitación' fue inconsistente (F-665).
- **Tamaño del efecto:** Goldstein 2008: 35,1% → 44,1% de participación (estándar vs norma descriptiva; cifra de difusión de los propios autores, no del resumen). Bohner & Schlüter 2014: sin ventaja de la norma descriptiva sobre el mensaje estándar.
- **Mecanismo:** Influencia informativa/normativa (F-224): la conducta de pares similares indica qué es correcto y aceptado; mayor efecto cuanto más parecido o cercano el grupo de referencia. Matiz: cuando la línea base ya es alta (Alemania), queda poco margen y el contenido específico del mensaje importa menos que poner un recordatorio.
- **Para diseño, seguros e IA (inferencia):** en seguros, mensajes tipo '7 de cada 10 familias como la tuya eligen cobertura X' pueden ayudar, pero la evidencia no garantiza que superen a un buen mensaje de beneficio; testear con A/B en el contexto peruano antes de escalar. Cuidado: si la norma real es baja (solo ~4/10 tiene seguro, 3,3% de hogares con seguro de desastres), comunicarla puede normalizar NO asegurarse. Las cifras deben ser verdaderas (si no, es un patrón engañoso).
- **Fuentes:** F-664, F-665, F-224

## 3. Percepción: tiempo, forma, color y atención

### 3.1 Ley de Vierordt (efecto de tendencia central en el tiempo) — 🔵 REPLICADO CON MATICES

- **Qué es:** Al estimar duraciones, las cortas se sobreestiman y las largas se subestiman: los juicios se 'jalan' hacia el promedio de lo que se viene experimentando.
- **Replicación:** El sesgo hacia la media es robusto en laboratorio y se modela bien como inferencia bayesiana (F-666). Pero F-667 muestra que buena parte lo produce el protocolo de orden aleatorio: con secuencias que cambian lentamente (más naturales) la tendencia central disminuye.
- **Tamaño del efecto:** no reportado en los resúmenes (efecto cualitativo: regresión sistemática hacia la media)
- **Mecanismo:** Vigente: el cerebro combina la medición sensorial (ruidosa) con una expectativa previa (prior) y se apoya más en la expectativa cuanto más incierta es la medición. Alternativa/crítica: parte del efecto es artefacto de cómo se ordenan los estímulos en el laboratorio.
- **Para diseño, seguros e IA (inferencia):** Las estimaciones de tiempo de los clientes ('me tuvieron horas') están ancladas en su experiencia previa de esperas: si un canal suele ser lento, una espera corta igual se recordará 'normal-larga'. Para medir tiempos de espera percibidos conviene no mezclar al azar escenarios muy distintos en una misma encuesta o test.
- **Fuentes:** F-666, F-667

### 3.2 Modelo de compuerta atencional (Zakay y Block): atención, carga y duración percibida — 🟢 ROBUSTO

- **Qué es:** Cuanta más atención se presta al paso del tiempo, más largo parece; si la mente está ocupada, el tiempo vivido pasa más rápido, pero al recordarlo después puede parecer más largo.
- **Replicación:** Meta-análisis de 117 experimentos (F-668): más carga cognitiva acorta la duración prospectiva y alarga la retrospectiva. Consistente con la compuerta atencional para lo prospectivo y con modelos de memoria para lo retrospectivo.
- **Tamaño del efecto:** no reportado en el resumen (dirección consistente en 117 experimentos)
- **Mecanismo:** Un 'marcapasos' emite pulsos; una compuerta controlada por la atención deja pasar más pulsos cuanto más se atiende al tiempo. Para juicios retrospectivos el mecanismo es otro: la cantidad de cambios guardados en memoria.
- **Para diseño, seguros e IA (inferencia):** Explica el 'a watched pot never boils': una espera vacía en la que el cliente solo mira el reloj se siente larga. Ocupar la espera (tarea útil, contenido, pasos del trámite) acorta la vivencia, pero una espera muy cargada puede recordarse luego como larga: diseñar para ambos momentos (vivido y recordado).
- **Fuentes:** F-668

### 3.3 Dilatación del tiempo por emoción y miedo — 🔵 REPLICADO CON MATICES

- **Qué es:** Los estímulos emocionales, sobre todo los de alta activación (ira, miedo), se perciben como más largos; en peligro extremo la gente reporta 'cámara lenta'.
- **Replicación:** La sobreestimación de estímulos de alta activación es consistente en laboratorio (F-669; rostros de ira > alegres > tristes). Pero la 'cámara lenta' del miedo real no es perceptiva: en caída libre de 31 m no aumentó la resolución temporal, aunque la caída propia se recordó 36% más larga (F-670).
- **Tamaño del efecto:** +36% en la duración retrospectiva de la propia caída frente a la de otros (Stetson 2007); sin d resumido en la revisión
- **Mecanismo:** Vigente: el arousal acelera el reloj interno (más pulsos = más duración). Para el miedo extremo: codificación de memoria más rica que alarga el recuerdo, no la percepción en vivo.
- **Para diseño, seguros e IA (inferencia):** En momentos de alta ansiedad (siniestro, urgencia médica, reclamo) la espera se siente y se recuerda más larga: los tiempos de respuesta de un servicio de seguros en un siniestro deben ser más cortos que en una consulta comercial para producir la misma percepción, y conviene reducir la activación (información clara, contacto humano).
- **Fuentes:** F-669, F-670

### 3.4 Efecto oddball (lo inesperado dura más) — 🔵 REPLICADO CON MATICES

- **Qué es:** Un estímulo distinto dentro de una serie repetida se percibe como más largo que los estímulos estándar de igual duración.
- **Replicación:** El efecto se replica ampliamente, pero su magnitud (citada como ~30-50% para Tse 2004) se discute: trabajos posteriores sugieren que un efecto de asimetría o la repetición del estándar (que acorta lo repetido) inflan la diferencia. No se verificó un meta-análisis en este bloque.
- **Tamaño del efecto:** ~30-50% de expansión subjetiva (según citas posteriores de F-671; no verificado en el abstract)
- **Mecanismo:** Vigente: mayor atención y procesamiento ante lo nuevo (F-671). Alternativa: los estímulos repetidos se 'comprimen' por supresión de la repetición, más que el raro se expanda.
- **Para diseño, seguros e IA (inferencia):** Un evento inesperado en un flujo (un mensaje de error, una pantalla diferente) roba atención y se siente más largo; la consistencia visual entre pasos de un trámite ayuda a que el proceso se perciba más corto.
- **Fuentes:** F-671

### 3.5 Espera percibida en servicios y barras de progreso — 🔵 REPLICADO CON MATICES

- **Qué es:** Cómo se vive una espera depende de la información, la justicia y lo que la ocupa, no solo de los minutos reales.
- **Replicación:** Las proposiciones de Maister (1985) y Larson (F-672) son conceptuales. Evidencia experimental: en un call center, informar el tiempo esperado redujo la sobreestimación pero empeoró la evaluación cuando la espera era larga (F-673). Barras de progreso animadas reducen la duración percibida en esperas cortas de 5 s (F-674, muestra pequeña).
- **Tamaño del efecto:** ~10% más rápida percibida con animación de barra (prensa sobre F-674, no verificado); efectos de información significativos sin d resumido (F-673)
- **Mecanismo:** Combinación de atención al tiempo (compuerta atencional), incertidumbre/ansiedad, y juicio de justicia. La percepción de espera sigue una función de potencia (F-673): los primeros minutos pesan más.
- **Para diseño, seguros e IA (inferencia):** Para venta y servicio de seguros: dar estimados honestos de espera (y cumplirlos), respetar orden de llegada visible, ocupar la espera con pasos útiles, y usar indicadores de progreso animados en apps y chatbots. Ojo: anunciar una espera larga puede empeorar la evaluación aunque reduzca la sobreestimación; para respuestas de IA que tardan, mostrar progreso real vale más que solo un spinner.
- **Fuentes:** F-672, F-673, F-674

### 3.6 Efecto bouba/kiki (forma-sonido) — 🟢 ROBUSTO

- **Qué es:** La gente asocia palabras inventadas de sonido 'redondo' (bouba) con formas curvas y de sonido 'agudo' (kiki) con formas puntiagudas.
- **Replicación:** Ramachandran y Hubbard reportan 95-98% en EE. UU. y tamil (método poco documentado). La prueba transcultural más fuerte: 917 hablantes de 25 lenguas y 10 escrituras muestran el efecto en general (>70% según prensa), casi independiente del alfabeto; rumano, turco y mandarín más débiles u opuestos (F-676).
- **Tamaño del efecto:** >70% de respuestas congruentes en promedio en 25 lenguas (prensa sobre F-676); 95-98% en la demostración de 2001
- **Mecanismo:** Correspondencia crossmodal entre rasgos de la voz (y la forma de la boca) y la forma visual; no se explica por la forma de las letras.
- **Para diseño, seguros e IA (inferencia):** Los nombres de marca y producto 'suenan' a formas y personalidades: un nombre con sonidos suaves/redondos encaja con una propuesta de cuidado y protección; uno con sonidos agudos, con rapidez o precisión. Útil para naming de productos de seguros, con prueba local porque el efecto varía por lengua.
- **Fuentes:** F-675, F-676

### 3.7 Correspondencias crossmodales — 🟢 ROBUSTO

- **Qué es:** Emparejamientos consistentes entre rasgos de distintos sentidos (tono agudo = pequeño, brillante, arriba).
- **Replicación:** Revisión de amplia literatura experimental (F-677); el bouba/kiki transcultural (F-676) es un caso particular replicado. No se verificó un meta-análisis global.
- **Tamaño del efecto:** no reportado (revisión)
- **Mecanismo:** Varias explicaciones coexistentes: estadísticas del entorno (lo grande suena grave), estructurales (codificación neural compartida de intensidad) y semánticas (palabras compartidas como 'alto/agudo').
- **Para diseño, seguros e IA (inferencia):** Coherencia entre sonido, color, forma y tono del mensaje en interfaces y marca (p. ej. sonidos de notificación, voz del asistente de IA, iconografía) aumenta la sensación de un todo coherente y fluido.
- **Fuentes:** F-677, F-676

### 3.8 Asociaciones color-emoción transculturales — 🟢 ROBUSTO

- **Qué es:** Las personas de distintos países asocian colores con emociones de forma muy parecida (p. ej. rojo con amor e ira).
- **Replicación:** Un estudio grande (4.598 personas, 30 países, 22 lenguas) con similitud promedio r = .88, más diferencias predecibles por cercanía lingüística/geográfica (F-678). Es evidencia de asociación declarada, no de efecto causal del color sobre conducta.
- **Tamaño del efecto:** similitud promedio entre países r = .88
- **Mecanismo:** Mezcla de universales (posibles bases perceptivas o experiencias comunes) y aprendizaje cultural/lingüístico.
- **Para diseño, seguros e IA (inferencia):** Las connotaciones emocionales de una paleta de marca viajan bien entre países, pero conviene validar en Perú. Asociar un color con una emoción no implica que ese color cambie decisiones de compra (ver efecto del rojo).
- **Fuentes:** F-678

### 3.9 Efecto del rojo en el desempeño — 🔴 NO REPLICADO

- **Qué es:** Hipótesis de que ver rojo antes de una prueba empeora el rendimiento por activar motivación de evitación.
- **Replicación:** Efectos iniciales grandes (d de −0,51 a −1,14; F-679) no se sostienen: meta-análisis de 67 efectos encuentra d ≈ −0,06 (anagramas) y −0,04 (conocimiento), d = −0,34 en razonamiento, y nada tras corregir sesgo de publicación; réplicas directas d = 0,04 y −0,23 (F-680).
- **Tamaño del efecto:** d = −0,06 / −0,04 / −0,34 (F-680), sin evidencia tras corrección por sesgo de publicación
- **Mecanismo:** Propuesto: rojo = peligro de fracaso → evitación. Explicación actual del patrón: efectos iniciales inflados por muestras pequeñas y sesgo de publicación.
- **Para diseño, seguros e IA (inferencia):** No usar 'psicología del color' de efecto directo (rojo bloquea, azul da confianza) como argumento de diseño o venta: la evidencia causal es débil. Elegir colores por legibilidad, contraste y coherencia de marca, y testear con A/B.
- **Fuentes:** F-679, F-680

### 3.10 Principios Gestalt de organización perceptual — 🟢 ROBUSTO

- **Qué es:** Tendemos a ver elementos cercanos, parecidos o alineados como grupos, y a separar figura de fondo.
- **Replicación:** Los fenómenos de agrupamiento y figura-fondo son centrales y bien establecidos; la revisión de 100 años (F-681) señala que las explicaciones originales tenían problemas empíricos y conceptuales, hoy reformulados con métodos cuantitativos.
- **Tamaño del efecto:** no reportado (revisión)
- **Mecanismo:** De las 'leyes' descriptivas de la escuela de Berlín a modelos actuales probabilísticos y neuronales del agrupamiento.
- **Para diseño, seguros e IA (inferencia):** Base de la jerarquía visual en formularios y comparadores de seguros: agrupar coberturas relacionadas por proximidad y semejanza reduce el esfuerzo de lectura; mal agrupado, el usuario 've' relaciones que no existen.
- **Fuentes:** F-681

### 3.11 Ceguera por falta de atención (gorila invisible) — 🟢 ROBUSTO

- **Qué es:** Al concentrarse en una tarea, muchas personas no ven un evento inesperado aunque esté a la vista.
- **Replicación:** Cerca de la mitad no ve al gorila (F-682); la tarea más difícil aumenta la ceguera. Ampliamente replicado (no se verificó un meta-análisis en este bloque).
- **Tamaño del efecto:** ~46-50% no detecta el evento; 45% vs 64% de detección con tarea difícil vs fácil (cifras de resúmenes del paper)
- **Mecanismo:** La percepción consciente depende de la atención: lo que no se atiende no se registra, aunque los ojos lo 'vean'.
- **Para diseño, seguros e IA (inferencia):** Un aviso importante (exclusión de cobertura, cargo extra) colocado mientras el usuario está concentrado en otra tarea (llenar datos, pagar) puede pasar inadvertido aunque sea visible: no basta 'estaba en pantalla' como prueba de información. Relevante para transparencia y para auditar chatbots que entregan avisos en medio de la conversación.
- **Fuentes:** F-682

### 3.12 Ceguera al cambio — 🟢 ROBUSTO

- **Qué es:** No notar cambios grandes en la escena o en una persona cuando ocurren durante una interrupción.
- **Replicación:** Solo la mitad notó el reemplazo del interlocutor en un experimento de campo; quienes eran del mismo grupo social lo notaron más (F-683). Replicado en muchos paradigmas (no se verificó meta-análisis aquí).
- **Tamaño del efecto:** ~50% no detecta el cambio de persona
- **Mecanismo:** Representamos poco detalle de lo que vemos; comparamos escenas solo en lo que atendemos y codificamos.
- **Para diseño, seguros e IA (inferencia):** Cambios en condiciones, precios o términos entre pantallas o versiones de una póliza pueden pasar inadvertidos si no se resaltan explícitamente (comparación lado a lado, 'qué cambió').
- **Fuentes:** F-683

### 3.13 Ley de Weber-Fechner — 🔵 REPLICADO CON MATICES

- **Qué es:** La diferencia mínima que notamos es proporcional a la magnitud de base (Weber); la sensación crecería como el logaritmo del estímulo (Fechner).
- **Replicación:** Weber es robusto en rangos medios y tiene correlato neuronal para cantidades (F-684). La forma logarítmica de Fechner compite con la ley de potencia de Stevens: la espera telefónica percibida se ajusta mejor a una función de potencia (F-673).
- **Tamaño del efecto:** no reportado
- **Mecanismo:** Codificación comprimida (logarítmica o de potencia) de magnitudes; las neuronas de número muestran ancho de sintonía proporcional a la cantidad.
- **Para diseño, seguros e IA (inferencia):** Las diferencias de precio o de tiempo se perciben en términos relativos: S/ 10 de diferencia pesa mucho en una prima de S/ 50 y poco en una de S/ 1.000; reducir una espera de 2 a 1 min se nota más que de 20 a 19.
- **Fuentes:** F-684, F-673

### 3.14 Efecto McGurk — 🔵 REPLICADO CON MATICES

- **Qué es:** Ver labios que dicen una sílaba mientras se oye otra produce percibir una tercera sílaba: la vista cambia lo que se oye.
- **Replicación:** Existe, pero con variabilidad enorme: la tasa de ilusión va de 0% a 100% entre personas, 77% casi siempre o casi nunca la ve, y es estable a un año (F-685); también varía mucho entre estímulos, por lo que un solo estímulo no permite conclusiones generales (F-686).
- **Tamaño del efecto:** tasa de ilusión 0-100% entre personas; 77% en extremos (>90% o <10%)
- **Mecanismo:** Inferencia causal bayesiana: el cerebro integra voz y labios si juzga que vienen de la misma fuente; cada persona tiene distinto ruido y umbral (modelo NED).
- **Para diseño, seguros e IA (inferencia):** En avatares o videos con voz sintética, un desfase entre labios y audio puede alterar lo que se entiende, y de forma muy distinta entre personas; probar con usuarios diversos. Advertencia metodológica general: un efecto 'promedio' puede ocultar que una parte de la población no lo experimenta.
- **Fuentes:** F-685, F-686

### 3.15 Efecto Stroop — 🟢 ROBUSTO

- **Qué es:** Tardamos más en nombrar el color de la tinta cuando la palabra escrita es otro color (ROJO escrito en azul).
- **Replicación:** Uno de los efectos más replicados de la psicología: ~400 estudios y 18 hallazgos confiables (F-687). Matiz: como medida de diferencias individuales es poco fiable (ICC .60-.67) precisamente porque el efecto es tan uniforme entre personas (F-688).
- **Tamaño del efecto:** no reportado en los resúmenes; fiabilidad test-retest ICC .60-.67 (F-688)
- **Mecanismo:** Procesamiento automático de la lectura que compite con la tarea pedida; modelos de control atencional y de conflicto.
- **Para diseño, seguros e IA (inferencia):** Etiquetas cuyo texto contradice su color o ícono (botón 'Cancelar' en verde, 'Aceptar' en rojo) generan conflicto y errores. Y no usar tareas tipo Stroop como 'test' individual de perfiles de clientes: sirven para efectos de grupo, no para clasificar personas.
- **Fuentes:** F-687, F-688

## 4. Cognición encarnada, priming y la crisis de replicación

### 4.1 Cognición encarnada (marco teórico) — 🟠 EN DISPUTA

- **Qué es:** Idea de que pensar no es manipular símbolos abstractos sino re-usar los sistemas del cuerpo (percepción, movimiento, emociones) y el entorno. No es una sola tesis: Wilson separa seis, de solidez muy distinta.
- **Replicación:** No es un efecto sino un marco: Barsalou 2008 reúne evidencia conductual y neural; Wilson 2002 da por al menos parcialmente ciertas 4 de 6 tesis y 'profundamente problemática' la de mente extendida; Mahon y Caramazza 2008 y Goldinger et al. 2016 sostienen que la activación sensoriomotora no prueba la encarnación y que el marco aporta poco poder explicativo. Los efectos 'encarnados' más mediáticos (calidez, peso, poses, limpieza) cayeron en réplicas preregistradas, lo que debilita la versión fuerte pero no la versión débil (simulación modal en lenguaje y memoria).
- **Tamaño del efecto:** no aplica (marco teórico)
- **Mecanismo:** Vigente: simulación modal (Barsalou). Alternativa: conceptos abstractos 'instanciados' por lo sensoriomotor ('fundamentación por interacción', Mahon y Caramazza) o activación que se propaga sin que lo corporal sea constitutivo.
- **Para diseño, seguros e IA (inferencia):** la tesis robusta para diseño es la 'descarga cognitiva en el entorno' (Wilson): interfaces que externalizan memoria y cálculo (comparadores, resúmenes, checklists) son una aplicación con base teórica sólida; no lo son los trucos sensoriales (temperatura, peso, postura) para 'mover' decisiones de compra de seguros.
- **Fuentes:** F-689, F-690, F-691, F-692

### 4.2 Calidez física → calidez social — 🔴 NO REPLICADO

- **Qué es:** Sostener algo caliente haría percibir a otros como más 'cálidos' y actuar de forma más generosa.
- **Replicación:** Lynott et al. 2014: tres réplicas de alto poder del estudio 2 (compresa caliente vs. fría → regalo para un amigo), sin efecto en ningún laboratorio ni en conjunto (N = 861).
- **Tamaño del efecto:** Original: ~75% vs. 54% de elección prosocial (cifras de divulgación); réplica: sin efecto detectable (N = 861).
- **Mecanismo:** Original: metáfora encarnada (la ínsula procesaría temperatura y confianza). Alternativa vigente: falso positivo de muestra pequeña; el resultado no sobrevivió a réplicas directas.
- **Para diseño, seguros e IA (inferencia):** no usar 'café caliente en la sucursal' o ambientes tibios como palanca de confianza o venta; la evidencia actual no lo respalda.
- **Fuentes:** F-693, F-694

### 4.3 Poses de poder — 🔵 REPLICADO CON MATICES

- **Qué es:** Adoptar posturas expansivas por un par de minutos cambiaría hormonas (testosterona, cortisol) y aumentaría la tolerancia al riesgo.
- **Replicación:** Ranehill et al. 2015 (N = 200, experimentador ciego): sin efecto en hormonas ni en tres tareas conductuales, pero sí en sensación de poder autorreportada. Carney 2016 (autora principal) desautoriza el efecto y describe prácticas cuestionables en el original. Cuddy et al. 2018 (p-curve) defienden valor evidencial solo para efectos afectivos/autorreportados.
- **Tamaño del efecto:** No reportado en los resúmenes consultados; hormonas y riesgo: sin efecto significativo con N = 200.
- **Mecanismo:** La versión fisiológica (hormonas) está refutada. Queda un efecto pequeño en sensación subjetiva de poder, que puede deberse a retroalimentación postural o a demanda experimental (el participante adivina qué se espera).
- **Para diseño, seguros e IA (inferencia):** no prometer cambios fisiológicos ni de desempeño con 'posturas' en capacitaciones de fuerza de venta; a lo sumo, un efecto menor en cómo se siente la persona.
- **Fuentes:** F-695, F-696, F-697, F-698

### 4.4 Feedback facial (sonreír para sentirse mejor) — 🔵 REPLICADO CON MATICES

- **Qué es:** Hipótesis de que la expresión del rostro influye en la emoción sentida: sonreír haría sentir más felicidad.
- **Replicación:** RRR de 17 laboratorios (Wagenmakers et al. 2016): 0,03 puntos (IC 95% −0,11 a 0,16) vs. 0,82 del original con el método del lápiz. Meta-análisis de 286 efectos (Coles et al. 2019): d = 0,20, pequeño y variable. Many Smiles 2022 (N = 3.878, 19 países): sonrisas imitadas o voluntarias sí aumentan la felicidad; el lápiz encubierto sigue sin evidencia concluyente.
- **Tamaño del efecto:** d = 0,20 (meta-análisis 2019); lápiz: 0,03 puntos en escala de 10 (RRR 2016).
- **Mecanismo:** Retroalimentación de músculos faciales a la experiencia emocional; alternativa: conocimiento de lo que se espera y conciencia de estar sonriendo (el efecto aparece cuando la sonrisa es explícita, no cuando es encubierta). Strack propuso que la cámara de video moderó el RRR (hipótesis post hoc).
- **Para diseño, seguros e IA (inferencia):** efecto real pero pequeño; no justifica diseñar interfaces o guiones que 'hagan sonreír' para cambiar la evaluación de un producto. Como métrica, recuerda que cambios pequeños en el estado afectivo no equivalen a cambios de decisión.
- **Fuentes:** F-699, F-700, F-701, F-702

### 4.5 Peso físico → importancia — 🔴 NO REPLICADO

- **Qué es:** Sostener algo pesado haría juzgar los asuntos como más importantes o valiosos.
- **Replicación:** Many Labs 3 (Ebersole et al. 2016): con N = 2.285 en laboratorio, portapapeles pesado y liviano dieron la misma importancia (dato del atlas FORRT, no del resumen).
- **Tamaño del efecto:** Original: no reportado en el resumen; réplica: sin diferencia significativa.
- **Mecanismo:** Original: metáfora 'importante = pesado' fundamentada en la experiencia corporal. Alternativa vigente: falso positivo; no sobrevivió a una réplica de alta potencia.
- **Para diseño, seguros e IA (inferencia):** el 'peso' del material impreso (pólizas en papel grueso, kits pesados) no tiene respaldo como señal de valor o importancia.
- **Fuentes:** F-703, F-704

### 4.6 Priming de vejez → caminar más lento — 🔴 NO REPLICADO

- **Qué es:** Leer palabras asociadas a la vejez, sin notarlo, haría caminar más lento al salir del laboratorio.
- **Replicación:** Doyen et al. 2012: con cronometraje automático y más muestra, sin efecto; el efecto apareció solo cuando los experimentadores esperaban la marcha lenta. Many Labs 1 (Klein et al. 2014): otros dos efectos de priming (bandera, dinero) tampoco replicaron.
- **Tamaño del efecto:** No reportado en los resúmenes consultados.
- **Mecanismo:** Original: activación automática de estereotipos que guía la conducta. Alternativa con evidencia: expectativas del experimentador (y medición manual) producen el efecto.
- **Para diseño, seguros e IA (inferencia):** desconfiar de promesas de 'priming' sutil en interfaces o anuncios (palabras o imágenes que cambiarían conducta sin que se note); y en estudios propios con usuarios, ciego del investigador y medición automática.
- **Fuentes:** F-705, F-706, F-713

### 4.7 Agotamiento del ego — 🔴 NO REPLICADO

- **Qué es:** El autocontrol gastaría un recurso limitado: tras resistir una tentación, la persona tendría menos autocontrol para la siguiente tarea.
- **Replicación:** RRR de 23 laboratorios (Hagger et al. 2016, N = 2.141): d = 0,04 (IC 95% −0,07 a 0,15). Prueba multisitio de 36 sitios liderada por los defensores (Vohs et al. 2021, N = 3.531): d = 0,06 no significativo; datos 4 veces más probables bajo la nula.
- **Tamaño del efecto:** d = 0,04 (2016) y d = 0,06 (2021), compatibles con cero.
- **Mecanismo:** Original: recurso común limitado. Alternativas: cambios de motivación o atención, expectativas sobre la fuerza de voluntad; ninguna versión del recurso limitado sobrevive en réplicas preregistradas.
- **Para diseño, seguros e IA (inferencia):** el argumento de 'fatiga de decisión' para simplificar formularios de seguros no debe apoyarse en el agotamiento del ego; se sostiene mejor con evidencia de sobrecarga de opciones y fricción medida en el propio funnel.
- **Fuentes:** F-707, F-708, F-709

### 4.8 Efecto Macbeth (limpieza física ↔ moralidad) — 🔴 NO REPLICADO

- **Qué es:** Una falta moral aumentaría el deseo de limpiarse físicamente, y lavarse aliviaría la culpa.
- **Replicación:** Earp et al. 2014: réplicas directas del estudio 2 con materiales originales, muestras de varios países y más poder; no detectaron el efecto en ningún experimento.
- **Tamaño del efecto:** Original: no reportado en el resumen; réplicas: sin efecto detectable.
- **Mecanismo:** Original: metáfora encarnada pureza física = pureza moral. Alternativa vigente: falso positivo de muestras pequeñas.
- **Para diseño, seguros e IA (inferencia):** no apoyar mensajes de marca ('limpio', 'transparente') en este efecto; la confianza en la aseguradora se gana con información clara y conducta, no con metáforas sensoriales.
- **Fuentes:** F-710, F-711

### 4.9 Crisis de replicación: qué sobrevivió — 🟢 ROBUSTO

- **Qué es:** Proyectos a gran escala que re-hicieron estudios publicados para estimar cuántos se sostienen.
- **Replicación:** OSC 2015: 36% de réplicas significativas vs. 97% de originales; efectos de la mitad del tamaño; 39% juzgados replicados. Many Labs 1 (2014): 10 de 13 efectos replicaron (fallaron 2 de priming). Many Labs 2 (2018): 54% replicó con p < 0,05; la variación dependió del efecto, no de la cultura o la muestra.
- **Tamaño del efecto:** Efectos de réplica ~50% del original (OSC 2015).
- **Mecanismo:** Sesgo de publicación, muestras pequeñas y prácticas cuestionables inflan los originales; la fuerza de la evidencia original predice la replicación mejor que el equipo que replica.
- **Para diseño, seguros e IA (inferencia):** para el segundo cerebro, un efecto conductual 'clásico' sin réplica preregistrada debe tratarse como hipótesis; al calibrar `lapuerta` o diseñar intervenciones, descontar ~la mitad del tamaño publicado y preferir evidencia multilaboratorio.
- **Fuentes:** F-712, F-713, F-714

## 5. Juicio, memoria y preferencia

### 5.1 Regla pico-final y negligencia de la duración — 🔵 REPLICADO CON MATICES (bajó de 🟢 ROBUSTO el 2026-10-25)

- **Qué es:** Al recordar una experiencia, la gente la juzga sobre todo por su peor (o mejor) momento y por cómo terminó; la duración casi no cuenta.
- **Replicación:** Confirmado en clínica (colonoscopía n=154, litotricia n=133; F-716), en un RCT con 682 pacientes (F-717) y en meta-análisis de 174 efectos: r=0,581 (IC95% 0,487-0,661), con efecto de la duración esencialmente nulo (F-718). Matiz: el pico-final predice tanto como el promedio de todos los momentos, no más.
- **Tamaño del efecto:** r=0,581 (IC95% 0,487-0,661) sobre la evaluación retrospectiva (F-718)
- **Mecanismo:** La memoria guarda 'momentos representativos' y no integra la experiencia a lo largo del tiempo (Kahneman: yo que experimenta vs. yo que recuerda). Alternativa: el pico y el final son simplemente buenos indicadores del promedio, por eso predicen casi igual que la media.
- **Para diseño, seguros e IA (inferencia):** En siniestros y reclamos, el recuerdo del cliente lo definirán el peor momento (p. ej., un rechazo o una espera) y el cierre: invertir en un cierre cálido (pago confirmado, llamada de seguimiento) y en suavizar el pico, más que en acortar todo el proceso. En agentes de IA: cuidar el último turno de la conversación. El RCT de 2003 sugiere efecto en la conducta (volver a repetir el procedimiento), no solo en la opinión.
- **Actualización 2026-10-25 (/seeker, búsqueda adversarial). Por qué bajó a "replicado con matices":**
  - *Sólido en experiencias cortas, simples y dolorosas.* Agua fría y procedimientos médicos (F-715 a F-717); el meta-análisis lo confirma (F-718).
  - *No supera al promedio.* El pico y el final predicen el recuerdo igual que el promedio de todos los momentos, no mejor (F-718). En vacaciones reales de una semana no fue mejor predictor que el promedio diario (F-978). En una experiencia compleja de realidad virtual predijo peor que el promedio (F-979).
  - *Falla con experiencias positivas pequeñas.* Una réplica con 988 personas de 2 a 97 años no lo encontró al recibir regalos (F-980).
  - *Lo que sí se sostiene:* la duración casi no cuenta en el recuerdo, y un final mejor puede mejorar el recuerdo de un episodio desagradable.
  - *Lectura para servicios:* sirve para suavizar el peor momento y cuidar el cierre de un trámite doloroso (siniestro, reclamo). No justifica descuidar el resto del recorrido: en experiencias largas y variadas, el recuerdo sigue al conjunto. No se encontró evidencia de campo que mida su efecto en satisfacción o lealtad de clientes.
- **Fuentes:** F-715, F-716, F-717, F-718, F-978, F-979, F-980

### 5.2 Efecto de mera exposición — 🔵 REPLICADO CON MATICES

- **Qué es:** Ver repetidamente un estímulo, sin ninguna otra razón, aumenta cuánto agrada.
- **Replicación:** El meta-análisis de 268 curvas de 81 artículos (F-720) confirma el efecto pero con forma de U invertida: el agrado sube con la repetición y luego decae; la U aparece con estímulos visuales, no auditivos, y depende de la duración de exposición. Los modelos teóricos vigentes no explican bien esa forma.
- **Tamaño del efecto:** no reportado como un único tamaño de efecto (se modela una curva: pendiente positiva y término cuadrático negativo)
- **Mecanismo:** Fluidez de procesamiento: lo familiar se procesa con más facilidad y esa facilidad se atribuye a agrado (conecta con F-225). Alternativas: modelos de dos factores (aprendizaje vs. aburrimiento/saciedad) que explicarían la caída tras muchas exposiciones.
- **Para diseño, seguros e IA (inferencia):** Repetir marca y piezas visuales de seguros ayuda hasta un punto; la sobreexposición (p. ej., el mismo aviso o mensaje de bot repetido) puede revertir el agrado. Variar formato antes de saturar.
- **Fuentes:** F-719, F-720

### 5.3 Efecto de dotación (brecha WTA-WTP) — 🟠 EN DISPUTA

- **Qué es:** La gente pide más por vender algo que ya tiene (WTA) que lo que pagaría por comprarlo (WTP).
- **Replicación:** Plott & Zeiler 2005 mostraron que con controles de malentendidos del procedimiento la brecha para tazas se puede 'apagar' (F-721); Fehr, Hakimov & Kübler 2015 replicaron esos controles y la brecha persistió (F-722). El debate sigue abierto entre 'preferencia real' y 'artefacto de medición'.
- **Tamaño del efecto:** no reportado en los abstracts leídos
- **Mecanismo:** Explicación clásica: aversión a la pérdida aplicada a lo que se posee (F-221, F-223). Alternativas: malentendidos sobre el mecanismo de subasta (BDM), propiedad psicológica, o heurísticas de 'no vender barato'.
- **Para diseño, seguros e IA (inferencia):** Clientes con una póliza vigente pueden sobrevalorarla frente a una alternativa mejor (dificulta migrar productos) y, al revés, ofrecer períodos de prueba puede crear sentido de posesión. Que la brecha dependa del procedimiento advierte contra medir disposición a pagar con una sola técnica.
- **Fuentes:** F-223, F-721, F-722

### 5.4 Aversión a la pérdida — 🔵 REPLICADO CON MATICES

- **Qué es:** Una pérdida pesa más en las decisiones que una ganancia del mismo tamaño.
- **Replicación:** Gal & Rucker 2018 sostuvieron que la evidencia no respalda que las pérdidas pesen más en balance (F-723). Mrkva et al. 2020 (N=17.720) la encuentran con moderadores: menos con conocimiento, más con la edad (F-724). Walasek & Stewart 2015 la hicieron desaparecer e invertir cambiando el rango de montos (F-725), pero André & de Langhe 2021 mostraron que eso era un artefacto de medición (F-726). El meta-análisis de 607 estimaciones da lambda=1,955 (IC95% 1,820-2,102) (F-727).
- **Tamaño del efecto:** lambda medio 1,955 (IC95% 1,820-2,102) (F-727)
- **Mecanismo:** Función de valor más empinada para pérdidas (F-221). Alternativas: construcción de preferencias cuando falta conocimiento (F-724), sesgo hacia el status quo, emociones anticipadas, sentido de propiedad, o efectos del rango de montos vistos (decisión por muestreo, hoy cuestionada).
- **Para diseño, seguros e IA (inferencia):** Encuadrar el seguro como evitar una pérdida tiene base, pero el efecto es menor y más variable de lo que dice la divulgación; será más fuerte en clientes mayores y en atributos que el cliente conoce poco (coberturas complejas). En lapuerta, una aversión a la pérdida fija para todos sería una simplificación.
- **Fuentes:** F-221, F-723, F-724, F-725, F-726, F-727

### 5.5 Efecto señuelo (atracción o dominancia asimétrica) — 🔵 REPLICADO CON MATICES

- **Qué es:** Agregar una opción claramente peor que una alternativa (pero no que la otra) aumenta la elección de la alternativa que la supera.
- **Replicación:** Robusto cuando las opciones se describen con números estilizados, pero Frederick, Lee & Baskin 2014 encontraron que no suele aparecer si el producto se experimenta o si un atributo se presenta de forma perceptual (F-729). Los autores originales respondieron que el efecto replica cuando se reproducen sus condiciones (réplica de 2014, no registrada aquí).
- **Tamaño del efecto:** no reportado (la cifra de +9% promedio de 1982 solo aparece en fuentes secundarias)
- **Mecanismo:** Comparaciones relativas: la dominancia hace fácil justificar la opción objetivo (razones para elegir). Alternativa: solo opera cuando la comparación atributo por atributo es fácil (números), no con información perceptual.
- **Para diseño, seguros e IA (inferencia):** Tablas de planes de seguro con atributos numéricos (montos, deducibles) son justo el formato donde el señuelo funciona; su uso deliberado roza la manipulación y riesgo regulatorio. En conversaciones con IA o productos experimentados, esperar poco efecto.
- **Fuentes:** F-728, F-729

### 5.6 Efecto IKEA — 🔵 REPLICADO CON MATICES

- **Qué es:** Se valora más lo que uno mismo construyó o armó, aunque el resultado sea amateur.
- **Replicación:** Réplica conceptual independiente que confirma la mayor disposición a pagar y señala a la propiedad psicológica como mecanismo (F-731). Matiz: requiere completar la tarea (F-730). Un meta-análisis de 2025 (55 estudios, d=0,57) aparece en fuentes secundarias pero no se pudo verificar: no se registra. Cautela adicional: Ariely, coautor, tiene otros trabajos retractados (F-615).
- **Tamaño del efecto:** no reportado en los abstracts verificados
- **Mecanismo:** Propiedad psicológica (F-731), sensación de competencia por completar la tarea, y justificación del esfuerzo.
- **Para diseño, seguros e IA (inferencia):** Dejar que el cliente 'arme' su plan (elegir coberturas en un configurador) puede aumentar el apego al producto, siempre que la tarea sea completable sin frustración; un configurador que se abandona a medias no genera el efecto.
- **Fuentes:** F-730, F-731

### 5.7 Fluidez de procesamiento — 🔵 REPLICADO CON MATICES

- **Qué es:** Lo que se procesa con facilidad parece más verdadero, agradable y familiar.
- **Replicación:** La revisión integradora (F-225) respalda los efectos de fluidez sobre juicios. Pero la idea derivada de que la disfluencia (tipografía difícil) mejora el razonamiento no replicó: con el estudio original más 16 réplicas no hubo efecto bajo ningún moderador (F-741).
- **Tamaño del efecto:** efecto nulo para disfluencia→razonamiento (F-741); para fluidez→juicios no reportado aquí
- **Mecanismo:** Señal metacognitiva: la facilidad se usa como pista de verdad, agrado o frecuencia (F-225). La versión 'la dificultad activa pensamiento reflexivo' no se sostiene.
- **Para diseño, seguros e IA (inferencia):** Textos claros en pólizas y respuestas de IA aumentan credibilidad y agrado; no hay base para 'dificultar' la lectura a propósito para que el cliente reflexione. Cuidado: la fluidez también hace creíbles respuestas fluidas pero erróneas de un LLM.
- **Fuentes:** F-225, F-741

### 5.8 Memoria reconstructiva y efecto de desinformación — 🟢 ROBUSTO

- **Qué es:** El recuerdo de un evento se reconstruye y puede alterarse por cómo se pregunta o por información engañosa posterior.
- **Replicación:** La revisión de 30 años de Loftus (F-733) describe el efecto en muchas condiciones y especies; las advertencias lo frenan solo en circunstancias limitadas. No se revisó aquí una réplica directa preregistrada del experimento de los verbos.
- **Tamaño del efecto:** no reportado en los abstracts leídos
- **Mecanismo:** La información posterior se integra al recuerdo o compite con él (debate sobre si el rastro original se borra o solo se vuelve inaccesible). Fuentes de origen confundidas.
- **Para diseño, seguros e IA (inferencia):** En la declaración de siniestros, las preguntas del agente o del chatbot (p. ej., '¿cuándo se estrelló?') pueden sesgar el relato del cliente; usar preguntas abiertas y neutrales y registrar primero el relato libre. Relevante para evaluar fraude: inconsistencias no implican mala fe.
- **Fuentes:** F-732, F-733

### 5.9 Anclaje — 🟢 ROBUSTO

- **Qué es:** Un número visto antes de estimar arrastra la estimación hacia él, aunque sea irrelevante.
- **Replicación:** En Many Labs 1 (36 muestras, 6.344 personas) el anclaje estuvo entre los 10 de 13 efectos que replicaron de forma consistente (F-713). Fuentes secundarias indican que su efecto fue incluso mayor que el original (por cambio de diseño), dato no leído en el abstract.
- **Tamaño del efecto:** no leído por efecto en el abstract de Many Labs 1
- **Mecanismo:** Ajuste insuficiente desde el ancla (F-220) y accesibilidad selectiva de información coherente con el ancla.
- **Para diseño, seguros e IA (inferencia):** El primer precio o suma asegurada que ve el cliente fija su referencia; en cotizadores y en agentes de IA, el orden de presentación de montos importa. También ancla a los ajustadores de siniestros (primer monto estimado).
- **Fuentes:** F-220, F-713

### 5.10 Encuadre ganancia vs. pérdida — 🟢 ROBUSTO

- **Qué es:** Problemas lógicamente equivalentes, descritos como ganancia o como pérdida, producen elecciones distintas.
- **Replicación:** En Many Labs 1 el encuadre ganancia/pérdida estuvo entre los 10 de 13 efectos que replicaron de forma consistente en 36 muestras (F-713).
- **Tamaño del efecto:** no leído por efecto en el abstract de Many Labs 1
- **Mecanismo:** Función de valor de la teoría prospectiva (F-221): aversión al riesgo en ganancias y búsqueda de riesgo en pérdidas.
- **Para diseño, seguros e IA (inferencia):** La misma cobertura descrita como 'protege el 90%' o 'te deja expuesto al 10%' puede mover decisiones; probar ambos encuadres con usuarios reales y no asumir que los sintéticos de lapuerta reproducen la magnitud.
- **Fuentes:** F-222, F-713

### 5.11 Descuento hiperbólico / sesgo del presente — 🔵 REPLICADO CON MATICES

- **Qué es:** Se da un peso desproporcionado a lo inmediato frente a lo futuro, lo que genera planes que luego no se cumplen (inconsistencia temporal).
- **Replicación:** La revisión canónica documenta variación 'espectacular' de tasas de descuento entre estudios y la confusión con otros factores (F-735). El meta-análisis de 220 estimaciones con presupuestos convexos encuentra sesgo del presente promedio, pero heterogéneo, sobrerreportado por reporte selectivo y dependiente del tipo de recompensa (F-736).
- **Tamaño del efecto:** no reportado en el abstract de F-736 (parámetro beta promedio no leído)
- **Mecanismo:** Modelo beta-delta (cuasi-hiperbólico) y demanda de compromiso (Laibson 1997, no registrado). Alternativas: incertidumbre sobre el pago futuro, costos de transacción, utilidad cóncava; con dinero, el sesgo puede deberse a la confianza en que se pagará.
- **Para diseño, seguros e IA (inferencia):** Explica por qué se posterga comprar seguros pese a intención: compromisos (débito automático, inscripción por defecto) ayudan. La variable 'sesgo del presente' de lapuerta debería tratarse con un rango amplio de incertidumbre, no como parámetro fijo.
- **Fuentes:** F-735, F-736

### 5.12 Ilusión de control — 🔵 REPLICADO CON MATICES

- **Qué es:** Creer que se puede influir en resultados de azar cuando hay señales de habilidad (elegir, participar, competir, familiaridad).
- **Replicación:** Meta-análisis de experimentos: D=0,62 (IC95% 0,49-0,75) (F-738). Matiz: el meta-análisis no informa corrección por sesgo de publicación en lo leído, y trabajos críticos sugieren que la gente subestima su control cuando éste es alto (no registrado aquí por dudas sobre su autora, ver F-24).
- **Tamaño del efecto:** D=0,62 (IC95% 0,49-0,75) (F-738)
- **Mecanismo:** Confusión entre situaciones de habilidad y de azar. Alternativa: calibración imperfecta del control percibido (sobreestimar cuando es bajo, subestimar cuando es alto).
- **Para diseño, seguros e IA (inferencia):** Conductores o emprendedores con alta ilusión de control subestiman su riesgo y la utilidad del seguro; mensajes de 'lo que no controlas' pueden ser más pertinentes que apelar a la prudencia.
- **Fuentes:** F-737, F-738

### 5.13 Test del malvavisco (demora de la gratificación) — 🟡 MIXTO

- **Qué es:** La capacidad de un niño de esperar por una recompensa mayor se ha presentado como predictor del éxito posterior.
- **Replicación:** La réplica conceptual con muestra mayor y diversa encontró una asociación la mitad de grande (~0,1 DE de logro por minuto de espera) que se reduce ~2/3 al controlar familia, habilidad temprana y hogar, y casi no predice conductas a los 15 años (F-740). El test replica como medida, pero su poder predictivo independiente es pequeño.
- **Tamaño del efecto:** +1 min de espera a los 4 años ≈ +0,1 DE de logro a los 15; ~2/3 menos con controles (F-740)
- **Mecanismo:** Autocontrol como rasgo estable (lectura original). Alternativa: la espera refleja entorno socioeconómico, habilidad cognitiva y confianza en que el adulto cumplirá.
- **Para diseño, seguros e IA (inferencia):** Advierte contra usar rasgos de 'autocontrol' como predictores fuertes de conducta financiera (p. ej., para segmentar o tarifar); el contexto socioeconómico explica gran parte. Coherente con no sobre-dimensionar el sesgo del presente en lapuerta.
- **Fuentes:** F-739, F-740

## 6. ⚖️ Patrones transversales (lectura de este cerebro)

Lo que sigue es **inferencia** a partir de los 44 fenómenos; cada patrón cita los casos que lo sostienen.

1. **Lo que cae son los efectos "sorprendentes" de manipulación mínima.** Calidez de una taza (F-693 → F-694), peso de un portapapeles (F-703 → F-704), lavarse las manos tras una falta (F-710 → F-711), palabras de vejez que hacen caminar lento (F-705 → F-706), autocontrol que "se gasta" (F-707 → F-708, F-709), el rojo que empeora el rendimiento (F-679 → F-680) y la predicción central de la disonancia (F-662 → F-663). Todos comparten: un estímulo sutil, un efecto grande y muestras pequeñas en el original. Es el mismo perfil que la Open Science Collaboration encontró a escala: 36% de réplicas significativas y efectos de la mitad del tamaño (F-712).
2. **Lo que sobrevive son los paradigmas simples con medida directa.** Stroop (F-687), agrupamiento Gestalt (F-681), cegueras de atención (F-682, F-683), bouba/kiki en 25 lenguas (F-676), anclaje y encuadre en 36 muestras (F-713), pico-final en meta-análisis y en un RCT clínico (F-717, F-718), aunque solo en episodios cortos y desagradables: en experiencias largas, complejas o positivas no supera al promedio (F-978 a F-980).
3. **A veces no cae el dato sino la interpretación.** La obediencia de Milgram se reproduce (F-651, F-652), pero su promedio real es más bajo (43,6% en 21 condiciones, F-653) y la explicación "obediencia ciega" compite con la de "seguidores comprometidos con una causa" (F-655, F-656). En Stanford, el archivo muestra que a los guardias se les pidió dureza (F-657, F-658). El efecto espectador baja la ayuda individual (F-659) pero en conflictos reales grabados casi siempre alguien interviene (F-660). Las poses de poder cambian cómo se siente la persona, no sus hormonas (F-696).
4. **El promedio esconde a las personas.** El efecto McGurk va de 0% a 100% según la persona (F-685); la conformidad cambia con la cultura y la época (F-648); la aversión a la pérdida es mayor en personas mayores y menor en quien conoce el producto (F-724), aunque su promedio se sostiene (λ ≈ 1,96, F-727). Para segmentar clientes, el promedio de un efecto clásico dice poco.
5. **"Asociar" no es "causar".** El color se asocia con emociones de forma muy parecida en 30 países (F-678), pero el efecto causal del rojo sobre el rendimiento desaparece al corregir el sesgo de publicación (F-680). La psicología del color usada en marketing suele confundir ambos.
6. **La espera es psicológica, y no siempre conviene "informar más".** El tiempo vacío y vigilado se alarga (F-668), la ansiedad lo alarga al recordarlo (F-670), y anunciar la espera reduce la sobreestimación pero empeora la evaluación cuando la espera es larga (F-673).

## 7. 🧭 Reglas de uso de esta capa

- **RF1 — Ningún efecto clásico se cita sin su estado.** Si un node, deck o propuesta usa un fenómeno de esta capa, debe decir si es 🟢, 🔵, 🟡, 🟠 o 🔴. Base: patrón 1 y F-712.
- **RF2 — Descontar la mitad.** Al usar el tamaño de efecto de un estudio original sin réplica multilaboratorio, asumir que el efecto real es cerca de la mitad (F-712) o menos.
- **RF3 — Nada de trucos sensoriales como palanca de venta.** Temperatura, peso, limpieza, color "que da urgencia" o posturas: 🔴 o sin efecto conductual demostrado (F-680, F-694, F-696, F-704, F-711). Lo que sí tiene base es la descarga cognitiva en el entorno: comparadores, resúmenes y listas que liberan memoria (F-690).
- **RF4 — En siniestros y reclamos, diseñar el peor momento y el cierre.** Es el hallazgo más robusto y más aplicable de la capa (F-718, F-717); la duración total pesa poco.
- **RF5 — "Estaba en pantalla" no es "fue visto".** Un aviso importante durante una tarea concentrada puede pasar inadvertido (F-682); los cambios entre versiones deben resaltarse (F-683).
- **RF6 — Para `lapuerta`, los sesgos son rangos, no constantes.** El sesgo del presente varía mucho entre estudios y está sobrerreportado (F-735, F-736); el autocontrol infantil predice poco una vez controlado el hogar (F-740).

## 8. 🔗 Cómo se cruza con el resto del cerebro

- **Con [[behavioral-design-estado-disciplina]]:** la crisis del nudge (F-17, F-21) y la de estos fenómenos son la misma crisis vista desde dos lados: intervenciones aplicadas allá, efectos de laboratorio aquí. Los fraudes ya registrados (F-24, F-615) explican por qué el IKEA (F-730) se marca con cautela.
- **Con [[convergencia-psicologia-economia-ia]]:** los LLM se usan para "replicar" estudios clásicos. Aher et al. 2023 (F-545) reprodujeron con modelos de lenguaje el experimento de Milgram, el juego del ultimátum y las oraciones de "camino del jardín" (garden path), y encontraron una distorsión de hiperprecisión en la "sabiduría de las multitudes". La pregunta abierta PF4 es si un LLM también "replica" los efectos que en humanos **no** replicaron.
- **Con [[conducta-humano-ia]]:** obediencia a la autoridad (§2.2) y fluidez (§5.7) son la base psicológica de la sobre-confianza en respuestas de IA con tono experto y redacción fluida.
- **Con [[material-visual-venta-consultiva]]:** Gestalt (§3.10), señuelo (§5.5) y anclaje (§5.9) son los mecanismos que explican por qué funcionan —o manipulan— las tablas de planes.
- **Con [[interfaces-decision-usuario]]:** la psicología del color (§3.8-3.9) y las "leyes" de UX que circulan en el gremio deberían confrontarse con esta capa antes de aceptarse.
- **Con [[seguros-comportamiento-mundo-peru]]:** aversión a la pérdida (§5.4) y sesgo del presente (§5.11) son las barreras conductuales que ese node lista para la compra de seguros; aquí está su estado real.
- **Con [[modelo-personas-sinteticas]]:** RF6 y PF6 afectan cómo `lapuerta` parametriza el sesgo del presente.

## 9. 🧪 Preguntas abiertas para probar (prefijo PF)

| ID | Hipótesis | Estado | Cómo probarla |
|---|---|---|---|
| **PF1** | En siniestros, mejorar el cierre sube la evaluación del servicio más que acortar todo el proceso | `abierta` — base clínica sólida (F-717, F-718), sin prueba en seguros | A/B en el flujo de siniestros: llamada o mensaje de cierre vs. control; medir satisfacción a 30 días |
| **PF2** | Anunciar el tiempo de espera estimado mejora la evaluación solo en esperas cortas | `parcial` — F-673 (call center) | A/B en el canal de atención: con y sin estimado, segmentado por duración real |
| **PF3** | En Perú, la norma descriptiva ("7 de cada 10 familias como la tuya…") no supera a un buen mensaje de beneficio | `abierta` — F-664 a favor, F-665 en contra | A/B con tres mensajes: beneficio, norma descriptiva y ambos |
| **PF4** | Los LLM "replican" también los efectos que en humanos no replicaron (imitan la literatura, no la conducta) | `abierta` — extrapolación de F-545 | Correr en la app LLM de `lapuerta` dos efectos 🟢 (anclaje, encuadre) y dos 🔴 (agotamiento del ego, calidez); si "replica" los 🔴, es una señal de alarma |
| **PF5** | Las exclusiones mostradas durante una tarea concentrada (llenar datos, pagar) se recuerdan poco | `abierta` — F-682, F-683 | Prueba de usabilidad: preguntar por la exclusión al final del flujo, comparando ubicación del aviso |
| **PF6** | Tratar el sesgo del presente como rango (no como un valor fijo) mejora la validez de `lapuerta` | `parcial` — F-735, F-736, F-740 | Correr `lapuerta` con valor fijo vs. rango y comparar con una muestra real |

## 10. 📓 Bitácora

| # | Fecha | Qué se hizo | Resultado |
|---|---|---|---|
| 1 | 2026-10-04 | Creación de la capa: cuatro investigaciones en paralelo (influencia social, percepción, cognición encarnada, juicio y memoria) | **Creación.** 44 fenómenos, 94 fuentes nuevas (F-647 a F-741, sin el número 734, que se retiró por ser un duplicado de F-713), todas cargadas al grafo semántico; 6 reglas (RF1-RF6) y 6 preguntas (PF1-PF6) |

## 11. Limitaciones

- **Sin texto completo.** La red bloqueó PubMed, Crossref y los sitios de las revistas: todo se verificó contra resúmenes y fichas oficiales vistos en búsquedas. Ninguna relación del grafo de esta capa está marcada como lectura "completa".
- **Cifras de segunda mano, marcadas.** Algunas cifras vienen de prensa o de reproducciones del artículo, no del resumen: Festinger (+1,35 / −0,05), Goldstein (35,1% → 44,1%), barras de progreso (~10%), oddball (30-50%), bouba/kiki en 25 lenguas (>70%), gorila (46%), calidez (75% vs. 54%), y el N de Many Labs 3 (atlas FORRT).
- **DOIs no confirmados se dejaron en blanco** (Milgram 1963, Droit-Volet & Meck 2007, Dehaene 2003, Antonides 2002, entre otros) en vez de escribirlos de memoria.
- **Sherif (F-661) quedó sin réplica moderna verificada:** su estado descansa en la revisión F-224.
- **Cobertura:** 44 fenómenos no son todo el canon (faltan, por ejemplo, el efecto de posición serial, el sesgo de confirmación y el efecto Dunning-Kruger). Se agregan en próximas iteraciones.
- **Las aplicaciones a diseño, seguros e IA son inferencias,** no hallazgos: las preguntas PF son la forma de probarlas.

## 🐺 Aportes de El Lobo

> Hallazgos que la rutina diaria de El Lobo agregó al leer una fuente. Cada línea dice el rigor y cómo se leyó; no reemplaza el análisis del nodo. Registro: `research/lobo/aportes_mu.md`.

- **2026-12-27 · F-1550 (A) · leído en resumen oficial:** Poder elegir casi nunca crea ilusión de control: en 17 experimentos con 10.825 personas, la gente no se sintió más capaz de lograr el resultado, salvo cuando elegir de verdad lo hacía más probable. Contradice la parte de la elección en el estudio clásico de Langer (F-737).
- **2026-12-31 · F-1662 (A) · leído en resumen oficial:** La idea de que la cámara apagó el efecto de la sonrisa en las 17 réplicas de 2016 ya se probó: en un experimento, el efecto apareció sin cámara y desapareció con ella. Es un solo laboratorio, así que no zanja la disputa.


### Lectura a fondo (2026-12-31)

- **La cámara y el efecto de la sonrisa (F-1662):** 166 personas analizadas, cerca de 40 por grupo, con plan preregistrado. Sin cámara, sostener el lápiz con los dientes subió la gracia de las caricaturas (5,75 frente a 4,92); con cámara no hubo diferencia (5,21 frente a 5,15). La diferencia entre ambas condiciones fue solo marginal (p = 0,051 a una cola) y los autores dicen que la prueba tenía poco poder. Es un estudio con caricaturas en hebreo, así que apoya la explicación de la cámara pero no la confirma.


### Fuentes del registro enlazadas (2026-12-31)

Fichas que ya estaban en el registro de fuentes pero ningún nodo citaba. Cada línea dice qué sostiene la ficha, su rigor y cómo se leyó; ninguna se volvió a leer para esto.

- **F-1225:** Anclaje (§5.9): en disposición a pagar o aceptar, el efecto es moderado y menor que en los primeros estudios; pesa más fuera del laboratorio y con anclas no aleatorias, y menos en tareas de venta (Li, Maniadis y Sedikides, 2021; 🟢 A; resumen).
- **F-1226:** Anclaje (§5.9): las réplicas en disposición a pagar dan resultados mixtos, pero el efecto resiste cambios de procedimiento, población y entorno (Yoon, Fong y Dimoka, 2019; 🟢 A; resumen).
- **F-1399:** Poses de poder (§4.3): tras tomar en cuenta el reporte selectivo, los estudios no tienen valor como evidencia del efecto (Simmons y Simonsohn, 2017; 🟢 A; fragmento).
- **F-1400:** Poses de poder (§4.3): las posturas inducidas sí cambian cómo se siente y se evalúa la persona, con efectos menos claros en la conducta y ninguno fiable en hormonas (Körner y colegas, 2022; 🟢 A; fragmento).
- **F-1404:** Efecto señuelo (§5.5): sus autores aceptan los límites que mostraron las réplicas, pero sostienen que el efecto sigue sirviendo para entender cómo se forman las preferencias (Huber, Payne y Puto, 2014; 🟢 A−; fragmento).
- **F-1405:** Prisión de Stanford (§2.3): Le Texier responde a la defensa de Zimbardo y Haney y sostiene que el experimento sigue sin probar que el rol produce crueldad por sí solo (2020; 🟡 C, sin arbitraje; fragmento).
- **F-1406:** Tiempo en un accidente (§3.3): propone que el tiempo sí puede vivirse más lento, no solo recordarse así. Es una hipótesis, no un experimento (Arstila, 2012; 🟡 C; fragmento).
- **F-1429:** Aversión a la pérdida (§5.4): la crítica de Gal y Rucker es exagerada, pero la aversión es menos firme y universal de lo que se asume y conviene tratarla como un efecto que depende de condiciones (Simonson y Kivetz, 2018; 🟢 A−; resumen).
- **F-1430:** Aversión a la pérdida (§5.4): lo firme es que un punto de referencia vuelve a la gente más sensible a los cambios; según la meta y la situación pesa más la pérdida o la ganancia (Higgins y Liberman, 2018; 🟢 A−; resumen).

## Conexiones

- [[recomendaciones-acciones-2026|Recomendaciones de acciones (julio 2026): qué sostiene cada señal]] — foto fechada (julio 2026) de recomendaciones de acciones, separadas por tipo de evidencia; rescatada del registro de fuentes el 2026-10-25.
- [[behavioral-design-estado-disciplina|Behavioral design: estado de la disciplina y del mercado]] — la crisis del nudge allá, la de los efectos de laboratorio aquí; misma lección de replicación.
- [[convergencia-psicologia-economia-ia|Convergencia psicología + economía + IA]] — los LLM como sujetos que "replican" estudios clásicos (F-545, Milgram); PF4 prueba si imitan la literatura.
- [[conducta-humano-ia|Conducta humano-IA]] — obediencia a la autoridad y fluidez como base de la sobre-confianza en la IA.
- [[material-visual-venta-consultiva|Material visual en la venta consultiva]] — Gestalt, señuelo y anclaje en tablas de planes.
- [[interfaces-decision-usuario|Interfaces e IA: qué ayuda al usuario a decidir mejor y qué solo le gusta]] — psicología del color y "leyes" de UX a confrontar con esta capa.
- [[seguros-comportamiento-mundo-peru|Comportamiento, percepción y valoración frente a seguros]] — estado real de las barreras conductuales (aversión a la pérdida, sesgo del presente).
- [[modelo-personas-sinteticas|Modelo de personas sintéticas (lapuerta)]] — RF6 y PF6: sesgos como rangos.
- [[conciencia-cuantica|Conciencia cuántica]] — caso aplicado de la regla RF1/RF2: un hallazgo de un solo laboratorio (F-814) amplificado por prensa como si estuviera establecido; mismo patrón que los efectos 🔴 de esta capa.
- [[proyecto-back-to-basics-ffvv-vida|Proyecto Back to Basics]] — los clásicos de heurísticas, encuadre, efecto dotación e influencia social (F-220 a F-226) que ese proyecto usa en el playbook del asesor tienen aquí su estado de replicación; consultarlo antes de convertirlos en guion de venta.
- [[lealtad-gamificacion-recompensas-retail|Gamificación, recompensas y lealtad en retail]] — dónde se aplican la aversión a la pérdida (caducidad, niveles) y el progreso dotado en programas de lealtad, y qué demuestra el campo.
