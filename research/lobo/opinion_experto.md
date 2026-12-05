# 🐺 El Lobo — Opinión de negocio acumulada

> No vengo a resumir papers. Vengo a decir dónde hay plata, dónde se quema plata,
> y qué jugada haría yo con lo que el `cronista` ya verificó. Cada tesis carga su
> evidencia (F-n del ledger `research/fuentes/codice.md`) y un nivel de
> confianza que sube o baja según la rigurosidad de lo que la sostiene. Lo que no
> tiene fuente en el ledger va marcado como **instinto** — razonado desde
> principios de negocio, no dato verificado. Desde 2026-08-06 sumo también una
> sección de **🧠 Intuición acumulada**: no tesis de negocio puntuales, sino
> heurísticas de juicio que voy afilando leyendo 3 fuentes a fondo cada día
> (empezando por las de mayor rigurosidad, registro en
> `research/lobo/fuentes_leidas_lobo.md`) — lo que me hace mejor para decidir,
> no solo lo que sé.
>
> Creado: 2026-07-12.

## 🎯 Tesis vigentes

### 1. La divulgación ("explicar mejor") es una palanca de conversión débil — no de crecimiento
Dos fuentes A independientes (RCT de campo con ~124k usuarios reales + síntesis
académica canónica) muestran lo mismo: mejorar la comprensión del consumidor casi
nunca cambia su conducta de compra. Un glosario, una guía o un "explicador" suben
el conocimiento, no la conversión. Un estudio oficial de la Comisión Europea
específico del ramo seguros confirma el mismo patrón dentro del sector: no basta
con dar más información, tiene que estar bien estructurada — la estructura
importa más que el volumen de divulgación.
**[Revisión profunda 2026-07-21]** Leer F-9 y F-10 completos (no solo el
resumen) agrega el *mecanismo*, no solo el resultado. En el RCT real de F-9,
cambiarse de producto tomaba ~15 minutos y la ganancia promedio rondaba
~US$190/año — y aun así casi nadie cambió. La causa que identifican los
autores es la **creencia pesimista** del consumidor sobre si la alternativa
vale el esfuerzo, no la complejidad de la información. F-10 añade la razón
estructural de por qué el sector sigue invirtiendo aquí pese a la evidencia: la
gente **recorta información en vez de acumularla** al decidir, y "divulgar
mejor" es la palanca regulatoria más fácil de accionar para un legislador, no
la que más funciona — riesgo directo para cualquier enfoque tipo "glosario
oficial" (SBS incluida) que se apoye solo en explicar mejor.
- **Evidencia:** F-9 (🟢A, RCT N≈124,000), F-10 (🟢A, síntesis canónica), F-124
  (🔵B, Comisión Europea, específico de seguros)
- **Confianza:** Alta
- **Actualizado:** 2026-07-21

### 2. El coaseguro variable es el cuello de botella de comprensión #1 en seguros de salud
Dos estudios (uno con dos encuestas representativas EE.UU., otro con encuesta
nacional del regulador de salud) coinciden: el coaseguro es el término peor
entendido, y quien tiene un plan con coaseguro/tarifas variables subestima sus
costos reales por un margen mucho mayor que quien tiene deducible fijo. Esto no es
un problema de comunicación — es un problema de diseño de producto.
**[Revisión profunda 2026-07-21]** La segunda encuesta del propio estudio F-6
(no solo la primera, ya citada) separa dos cosas que se suelen mezclar: la
evidencia de que la gente **entendería mejor** un plan simplificado
(todo-copago, sin coaseguro) es sólida — pero la evidencia de que ese plan
simplificado **les atraería más o cambiaría su elección real** es bastante más
débil. Comprensión y preferencia no son lo mismo: un cliente puede entender
perfectamente el coaseguro y aun así preferirlo, por ejemplo por una prima más
baja. **Tope explícito:** esta tesis sostiene el diagnóstico de comprensión con
confianza Alta; el salto a "por tanto simplificar el producto aumenta ventas"
hereda el tope de la tesis 1 y necesita su propia validación de elección real.
- **Evidencia:** F-6 (🟢A, Loewenstein et al. 2013), F-7 (🔵B, KFF 2017)
- **Confianza:** Alta en el diagnóstico de comprensión; el paso a "simplificar
  vende más" no está probado por esta fuente y hereda el tope de tesis 1.
- **Actualizado:** 2026-07-21

### 3. El problema de comprensión es estructural, no generacional — no lo resuelve "educar a los jóvenes"
Solo ~1 de cada 4 adultos Gen Z en EE.UU. puede definir deducible o copago (F-8).
**[Actualización 2026-09-23]** La lectura a fondo de F-7 (KFF, N=1,292, 🔵B) confirma que sí existe un
gradiente real por edad — puntaje promedio en un test de comprensión de 10 preguntas: 4.7/10 (18-29)
vs. 5.7/10 (30-49) vs. 6.4/10 (50+) — pero el punto central de la tesis sobrevive: ni el grupo de mejor
desempeño entiende bien el producto (6.4/10 sigue siendo un puntaje pobre). El problema no es "los
jóvenes no entienden" (cierto, pero incompleto) — es que **nadie entiende bien**, en distinto grado. La
palanca correcta sigue siendo simplificar el producto/comunicación para toda la base, no un programa de
educación financiera dirigido solo a Gen Z.
- **Evidencia:** F-8 (🟡C, NAIC 2024 — nota de asociación, método no detallado), F-7 (🔵B, KFF 2014,
  encuesta representativa N=1,292 — confirma el gradiente por edad Y el piso roto universal)
- **Confianza:** Alta (subida desde Media el 2026-09-23 — cumple la condición que la propia tesis fijó
  el 2026-07-17: F-n con rigurosidad B o mejor que confirme el patrón generacional; el dato es de
  EE.UU., no peruano/latinoamericano, así que sigue abierta a reforzarse o corregirse con dato local).
- **Actualizado:** 2026-09-23

### 4. La brecha de aseguramiento sísmico en Perú es una categoría de producto casi vacía — y hoy tiene ruta de producto concreta
Solo ~3.3% de los hogares peruanos tiene seguro contra sismos/desastres (dato aún
vía prensa/APESEG, no primario). Lo nuevo: el mercado de seguros **paramétricos**
—el vehículo natural para llenar este vacío— pasó de tesis abstracta a categoría
con tracción real: proyectado de ~USD 21B (2026) a ~USD 39B (2030), y ya existe
marco académico publicado sobre cómo diseñar el trigger para minimizar riesgo de
base. La oportunidad ya no depende solo de que el 3.3% sea exacto — depende de que
la categoría "producto paramétrico" tiene demanda de capital y diseño técnico
maduro detrás, mundialmente.
**[Nota 2026-07-21 — instinto, no fuente nueva]** La revisión profunda de hoy
sobre F-3 (tesis 14: miopía + narrow framing) da una lectura de por qué el
3.3% es tan bajo, no solo cuánto: un hogar que asegura su auto pero no su
casa contra sismo no está siendo irracional respecto al sismo específicamente
— está evaluando cada póliza aislada (narrow framing) en vez de ver que ambas
exposiciones son parte del mismo portafolio de riesgo. Esto es razonamiento
desde tesis 14, no un dato nuevo del ledger: implica que el mensaje de venta
del paramétrico sísmico debería anclarse explícitamente al seguro que el
cliente ya tiene (auto, SOAT), no venderse como categoría nueva aislada — pero
esto no está probado con un experimento de conversión real, es hipótesis de
producto derivada, no verificada.
- **Evidencia:** F-5 (🟠D, Infobae vía APESEG — número de brecha sin cambio),
  F-163 (🟡C, SOA, tamaño de mercado paramétrico), F-164 (🟢A, diseño óptimo de
  trigger); conexión con F-3 (🟢A, tesis 14) es razonamiento propio, no cita
  directa del paper sobre seguros de desastre.
- **Confianza:** Media en el número exacto de brecha (sin cambio, mismo tope que
  antes); **Alta** en que "paramétrico sísmico" es la jugada de producto correcta
  independientemente del número exacto — la ventana de mercado/capital ya no es
  instinto, tiene evidencia A+C detrás. La lectura de mensaje anclado a
  narrow framing es **instinto**, no probada.
- **Actualizado:** 2026-07-21

### 5. ESG como diferenciador de marca: aplica al consumidor global premium, no está probado en Perú
Bain reporta que ~80% de consumidores globales quiere criterios ESG integrados en
sus seguros. Es una encuesta propia de consultora (no auditable) y de alcance
global — extrapolarla al consumidor peruano medio es **instinto**, no dato.
- **Evidencia:** F-4 (🟡C, Bain & Company 2023, alcance global)
- **Confianza:** Baja para el mercado peruano específicamente
- **Actualizado:** 2026-07-12

### 6. La era del "nudge de catálogo" terminó — testear en la propia población es el estándar, no copiar el tamaño de efecto de un paper
El meta-análisis fundacional pro-nudge (447 experimentos) fue revertido por un
re-análisis bayesiano que corrige sesgo de publicación: ajustado, no queda
evidencia de un efecto promedio del nudging. Con datos reales a escala el efecto
que sobrevive ronda ~1.4pp, muy por debajo del ~8.7pp de los papers académicos —
un "voltage drop" de ~6x entre laboratorio y despliegue real.
**[Revisión profunda 2026-07-21]** Dentro del propio dataset de Mertens et al.
(F-16: 447 efectos/212 estudios, corregido después a 455/214 sin cambiar la
conclusión sustantiva), el ranking por técnica no era parejo: **default/
esfuerzo** tuvo el efecto más grande específicamente en los dominios de
**salud y finanzas** —los dos más relevantes para un asegurador— mientras que
**incentivos** domina en educación y políticas públicas. Esto no contradice
que "murió el efecto promedio" (F-17 sigue en pie); pero si hay que elegir qué
técnica testear primero en la propia población —que es justo lo que pide esta
tesis— el ranking direccional del propio dataset dice "empieza por defaults",
no por mensajes/priming. No es garantía, es prior razonable para priorizar el
primer experimento.
**[Revisión profunda 2026-07-22]** Leí a fondo las 5 fuentes 🟢A que sostienen esta tesis
(F-17 a F-21 — antes solo tenían el resumen de una línea del ledger). Tres hallazgos
nuevos, ninguno cambia la dirección de la tesis, pero la profundizan:
1. **"No hay efecto promedio" no es solo el veredicto de Maier — es el mismo resultado
   por tres caminos metodológicos independientes.** F-17 (RoBMA sobre el propio dataset
   de Mertens) ya lo decía; F-18 (Hu et al. 2025) lo repite a escala mucho mayor —14
   meta-análisis, 1,638 estudios, ~30M de participantes— y el efecto agregado cae de
   d=0.27 a **d=0.004** tras corregir sesgo de publicación; F-21 (DellaVigna & Linos)
   llega ahí por una ruta totalmente distinta (RCTs reales de unidades de gobierno vs.
   RCTs publicados en journals) y encuentra que el sesgo de publicación + bajo poder
   estadístico académico **alcanzan para explicar toda la brecha** de ~6x ("voltage
   drop"), no una supuesta diferencia laboratorio-vs-mundo-real. **Caveat que templa la
   contundencia:** Hu et al. reportan que la mayoría de los 14 meta-análisis que agregan
   tiene calidad metodológica baja o crítica (AMSTAR-2, por falta de pre-registro y de
   evaluación de riesgo de sesgo) — el corpus que sostiene "no hay efecto" es él mismo de
   calidad mediocre. Es la mejor estimación disponible hoy, no un caso cerrado con
   evidencia impecable.
2. **F-20 (Milkman) en detalle da una receta de diseño, no solo un método a copiar.** El
   megastudy real fue 54 programas de 4 semanas sobre 61,293 miembros reales de gimnasio;
   45% de las intervenciones subió asistencia 9-27%, y la que más funcionó no fue un
   recordatorio genérico sino un microincentivo (~US$0.09) dirigido específicamente al
   **momento de recaída** (faltar a una sesión programada y volver a la siguiente). Prior
   accionable para el primer experimento propio: diseñar el nudge alrededor del momento de
   lapso, no de la adherencia general.
3. **F-19 (Chater & Loewenstein) da un mecanismo de negocio, no solo académico, para por
   qué el i-frame domina.** Documentan que BP acuñó "huella de carbono" en 2004
   específicamente para reencuadrar el cambio climático como responsabilidad individual
   mientras cabildeaba contra la regulación sistémica que sí reduciría emisiones — su
   lectura es que firmas de sectores diversos "promueven el i-frame mientras cabildean sin
   descanso por políticas s-frame que favorecen sus propios intereses". Conexión directa
   con tesis 1: apostar solo por "educación financiera" o "glosarios" sin rediseñar el
   producto no es solo una jugada de ROI débil (tesis 1) — corre el riesgo de leerse como
   el mismo patrón de desvío de responsabilidad que describe este caso, si no se acompaña
   de cambios reales de producto.
- **Evidencia:** F-16, F-17, F-18, F-19, F-20, F-21 (todas 🟢A)
- **Confianza:** Alta — ahora sostenida por tres metodologías independientes que convergen
  en la misma conclusión, con el caveat explícito de que el corpus agregado más reciente
  (Hu et al.) es de calidad mediocre.
- **Actualizado:** 2026-07-22

### 7. El diseño de producto embebido (s-frame) gana sobre el nudge cosmético (i-frame) — pero la telemática tiene techo de confianza incluso donde funciona
El caso UBI (seguro por uso) con outcome telemático real —no autoreportado—
prueba que rediseñar el producto (pricing dinámico + feedback) cambia conducta de
manejo medible: velocidad -11-13%, frenadas bruscas -16-21%. Matiz nuevo: incluso
en un mercado maduro y con marco regulatorio claro (UK), la adopción real es baja
y la desconfianza persiste — solo ~12% usa telemática hoy, 73% no la usa, y solo
32% se siente cómodo con que el asegurador recolecte ese dato. El producto
funciona; la barrera no es de diseño, es de confianza en el punto de entrada.
**[Revisión profunda 2026-07-29]** Lectura completa de F-23 (antes solo el resumen de una
línea): es un RCT preregistrado (NCT06101251), N=1,449 conductores reclutados a nivel
nacional, con 6 semanas de línea base y 12 semanas de intervención en 4 brazos (control /
feedback estándar / meta asignada / meta elegida, con incentivo de US$100). El dato nuevo
más relevante no estaba en el resumen: las mejoras de conducta **se sostuvieron durante un
período de seguimiento posterior al fin de la intervención** — no es solo un efecto
Hawthorne mientras el conductor sabe que lo miden activamente. Matiz importante que acota la
tesis: lo validado aquí es un mecanismo de **feedback + microincentivo** ("UBI simulado"),
no necesariamente el pricing real de la prima — separa el mecanismo conductual que sí
sostiene el cambio de manejo (feedback y metas) del vehículo comercial (telemática con
precio dinámico real), que es el que carga el techo de confianza documentado en UK.
**[Nota 2026-08-03 — corrección de duplicado, no evidencia nueva]** El barrido de innovación
(`_nodes/tendencias-diseno-innovacion.md` §12.4) registró F-442 presentándolo como "la mejor
evidencia causal de todo el node" — pero es el **mismo estudio** que ya sostiene esta tesis:
mismo NCT06101251, mismo N=1,449, mismos cuatro brazos, mismos efectos. No es una segunda fuente
independiente, es el mismo RCT re-registrado desde una pista distinta (marketer/innovación en vez
de seeker/comportamiento). El único dato genuinamente nuevo que aporta esa segunda pasada: el
**conflicto de interés del financiador no se verificó** en ninguna de las dos lecturas — si pagó el
estudio una aseguradora o una plataforma de telemática con interés en el resultado, eso pesa antes
de citarlo en un caso de negocio interno. No sube la confianza de la tesis (sigue siendo la misma
evidencia), pero es la corrección de proceso correcta: contar F-442 como respaldo adicional habría
sido inflar artificialmente el número de fuentes independientes detrás de tesis 7.
- **Evidencia:** F-19 (🟢A, marco i-frame/s-frame), F-23 (🟢A, RCT de campo
  telemático, N=1,449, preregistrado — re-registrado también como F-442, mismo estudio),
  F-166/F-167 (🟠D, techo de adopción/confianza en UK)
- **Confianza:** Alta en que el producto funciona donde se adopta y en que el efecto persiste
  más allá de la ventana activa de monitoreo; Media en la velocidad de adopción masiva sin
  trabajar antes la confianza de entrada. El mecanismo validado es feedback+incentivo, no
  pricing dinámico real — no generalizar automáticamente de uno a otro. Pendiente: verificar
  conflicto de interés del financiador del RCT antes de usarlo como prueba neutral en un deck.
- **Actualizado:** 2026-08-03

### 8. El riesgo regulatorio por contacto comercial no consentido en seguros peruanos ya no es teórico — es expediente activo, y ya tocó a Rimac directamente
INDECOPI fiscaliza con IA más de 7 millones de audios de llamadas comerciales al
año y ya sancionó 26 empresas en 2025 por S/2.6M. Lo que cambia el cálculo de
riesgo: **Pacífico Seguros** está bajo investigación directa (50,000 audios de su
call center Impulsa365 analizados) y BBVA fue sancionado dos veces, la segunda
tras pedir explícitamente ser excluido de la base de datos.
**[Actualización 2026-09-27 — lectura a fondo de F-70, matiz sin fuente propia registrada todavía]**
La corrección regulatoria no se quedó en un competidor: la Comisión de Protección al Consumidor N°3
de INDECOPI abrió proceso sancionador contra **Rímac Seguros y Reaseguros junto con BBVA Perú desde
el 1 de julio de 2025**, por más de 600,000 llamadas analizadas con IA sin consentimiento verificable
— misma multa potencial de hasta 450 UIT (~S/2.4M). Esto no es un riesgo hipotético para "el sector"
ni siquiera solo para el competidor directo (Pacífico): es un expediente abierto contra la propia
compañía, con el mismo mecanismo de fiscalización (IA sobre grabaciones) que ya produjo una sanción en
firme contra Scotiabank en abril de 2026 (202.96 UIT, S/1.1M+) tras un proceso de apertura a resolución
de ~7 meses. Esto no está aún como su propio F-n en el ledger — lo encontré reconstruyendo el contexto
de F-70 vía `WebSearch` (Infobae, Forbes Perú, El Comercio, Andina, consumidor.gob.pe — la propia
plataforma de reclamos de INDECOPI — convergen en la misma fecha y cifra), no vía lectura directa de una
fuente ya registrada; recomiendo que `cronista` lo registre como fuente propia en la próxima corrida.
**[Actualización 2026-09-28 — lectura a fondo de F-117, calibra magnitud sin cambiar el patrón de
riesgo]** El caso de Pacífico Seguros que F-117 registraba como "abierto" (marzo 2025, 50,000 audios
analizados, multa potencial >S/2M) ya tiene resolución (sep-2025, todavía sin su propio F-n): de esos
50,000 audios, solo 1,395 (2.8%) carecían de consentimiento verificable, y la multa final fue
S/162,051.5 (21.49 UIT a Pacífico + 8.80 UIT a Impulsa365) — **~8% de los S/2M amenazados en la
apertura**, y el caso sigue en plazo de apelación. Esto no reduce el riesgo del expediente propio de
Rímac (sigue activo, sigue siendo real), pero sí recalibra la expectativa: el universo fiscalizado
(600,000+ llamadas de Rímac) es la base de *auditoría*, no de *sanción* — si el patrón Pacífico se
repite, el desenlace más probable es una fracción pequeña tanto del volumen fiscalizado como del techo
legal de 450 UIT, no el máximo citado.
- **Evidencia:** F-70 (🔵B, INDECOPI, escala de fiscalización), F-117 (🔵B,
  Pacífico Seguros — apertura mar-2025; resolución sep-2025 con cifras reales reconstruida vía
  `WebSearch`, todavía sin F-n propio), F-118 (🔵B, caso BBVA + texto legal),
  F-138 (🔵B, segunda sanción BBVA); expediente propio de Rímac Seguros — verificado por convergencia de
  múltiples medios (jul-2025) pero **no registrado aún en `codice.md`** como F-n propio.
- **Confianza:** Alta en el patrón de riesgo y su escala (INDECOPI mueve de apertura a sanción en firme
  en ~7 meses); Alta también en que el expediente de Rímac es real (convergencia de 5+ medios
  independientes incluida la plataforma oficial de INDECOPI), con el único tope de que aún no tiene su
  propio F-n auditable en el ledger del proyecto. La magnitud esperada de una eventual sanción se
  calibra a la baja (patrón Pacífico: ~8% del techo amenazado), sin bajar la confianza de que el riesgo
  regulatorio en sí es real y activo.
- **Actualizado:** 2026-09-28

### 9. El modelo farmacia-frente-primario + triage IA + derivación tiene tracción estatal y de infraestructura real en Perú, no es apuesta especulativa
Tres señales independientes convergen: (a) el Congreso tiene en debate el PL
08488 para incorporar farmacias privadas como puntos de atención primaria; (b)
MINSA ya aprobó el Plan Nacional de Telesalud 2026 con red de >2,000
establecimientos y >3M atenciones remotas registradas; (c) la infraestructura de
delivery de farmacia ya opera a escala nacional (InkaFarma+Mifarma, 2,245
locales, 18% de boticas del país). Y el comportamiento real del usuario ya apunta
hacia ahí: la automedicación en Perú **no** nace principalmente de desconfianza
en el médico (solo 7.2% la cita como razón) sino de ineficiencia del sistema
formal (59%) y falta de tiempo (51%) — el frente de farmacia no compite contra la
confianza del paciente, compite contra la lentitud del Estado.
**[Revisión profunda 2026-07-29]** Tres fuentes 🟢A releídas a fondo (antes solo el resumen
de una línea) matizan la oportunidad. F-36 (peer-reviewed, análisis secundario de la
Encuesta Nacional de Satisfacción de Usuarios en Salud 2016) encuentra que el factor de
riesgo más fuerte para automedicación no responsable en Perú, por lejos, no es ninguno de
los citados arriba — es que **el dispensador no pidió receta** (OR=29.06, muy por encima de
pedir consejo en la farmacia OR=1.88, comprar en <5 min OR=1.59, o ser hombre OR=1.32).
Implicación de diseño directa: el modelo de farmacia-frente-primario no solo formaliza una
conducta que ya existe — tiene que **corregir activamente** la práctica actual de dispensar
sin preguntar, que es la causa dominante documentada del daño, no un detalle menor de
proceso. F-40 y F-41 (ambos peer-reviewed, perspectiva-país) matizan además la
infraestructura de telesalud que sostiene la tesis: los volúmenes de teleconsulta en Perú
crecieron rápido durante la pandemia pero **luego cayeron**, lo que los propios autores leen
como señal de que se trató más de una medida de emergencia que de un cambio estructural en
la mezcla de provisión de salud — llaman a esto una "ventana de oportunidad de corto plazo"
para que el Estado consolide la inversión regulatoria, no un hábito ya adquirido de forma
permanente. No debilita la tracción estatal real (PL 08488, Plan Nacional de Telesalud), pero
sí el supuesto implícito de que la adopción de telesalud remota en Perú sigue una tendencia
que solo sube por sí sola.
- **Evidencia:** F-38 (🟠D, razones de automedicación), F-47 (🟠D, PL 08488),
  F-48 (🔵B, Plan Nacional de Telesalud MINSA), F-49 (🟠D, escala de InkaFarma/Mifarma),
  F-36 (🟢A, factor dominante OR=29 en automedicación no responsable), F-40/F-41 (🟢A,
  barreras y ventana de adopción de telesalud en Perú)
- **Confianza:** Alta en la oportunidad de mercado/distribución; el riesgo de ejecución
  técnica del triage IA es un problema aparte (ver tesis 10). Nuevo: Alta en que "corregir la
  dispensación sin receta" debe ser un objetivo de diseño explícito, no un efecto colateral
  esperado de formalizar el canal.
- **Actualizado:** 2026-07-29

### 10. El punto de fracaso más probable de un triage con IA no es la tecnología — es sobreclamar precisión clínica sin validación formal
Babylon Health colapsó de USD 4.2B de valuación a bancarrota exactamente por
esto: el Lancet no encontró evidencia convincente de que su triage superara a
médicos humanos en ningún escenario realista. En el mundo real, los
symptom-checkers de IA en producción rondan ~45% de precisión diagnóstica sin
mejora en 3 años de uso — muy por debajo de lo que sugiere el marketing típico
del sector. La literatura ya tiene el playbook para evitarlo: correr el modelo en
"silent trial"/shadow mode 60-90 días (sin influir en la atención real, sin
necesitar consentimiento) antes de producción, y separar explícitamente
validación técnica de validación clínica (la que casi siempre se salta).
**[Matiz 2026-07-29]** F-358 añade el detalle final del colapso de Babylon: el
detonante no fue que el consumidor rechazara el triaje IA — fue que **la
aseguradora pagadora (Centene, ~50% del revenue) decidió no renovar el
contrato** tras pérdidas de USD 212-274M en 2022 y terminó en quiebra Cap. 7,
vendiendo su operación UK por £500,000 (vs. USD 4.2B de valuación en el IPO
2021). Matiz de negocio, no solo de producto: validar precisión clínica
(silent trial) es necesario pero no suficiente — el caso de negocio también
tiene que sostenerse para el pagador que firma el contrato, no solo para el
paciente que lo usa. Un triage IA puede pasar el silent trial y aun así morir
si el pagador que lo financia no ve retorno a tiempo.
**[Revisión profunda 2026-07-29 — segunda lectura del día]** F-42 (validación real de
Omaolo, Finlandia, dispositivo médico marcado CE clase IIa) da el contraejemplo positivo
completo, con números que el resumen de una línea no traía: sobre 877 evaluaciones reales
en atención primaria, el symptom-checker fue **seguro en 97.6%** de los casos (856/877) pero
solo tuvo **coincidencia exacta con el triage de enfermería en 53.7%** (471/877). Lectura de
negocio directa: la métrica que evita repetir el error de Babylon no es "precisión
diagnóstica exacta" (que puede ser modesta, ~50-55%, y aun así ser un producto seguro y
comercialmente viable) — es la **tasa de sub-triage peligroso**, medida y reportada por
separado. Babylon nunca publicó esa separación; Omaolo sí, y por eso sobrevive como
dispositivo médico auditado mientras Babylon colapsó. Implicación directa para el gate de
aprobación del piloto farmacia+IA (RQ1/RQ2 en §3.0 del node de salud): fijar el criterio de
éxito en seguridad (falsos negativos graves), no en % de coincidencia exacta con el juicio
humano — son métricas distintas y la segunda puede ser mediocre sin que el producto sea malo.
- **Evidencia:** F-50 (🟢A/vía prensa especializada, caso Babylon), F-43 (🟢A,
  precisión real 45%), F-56/F-57 (🟢A, protocolo de silent trial), F-62 (🔵B,
  marco FDA SaMD), F-358 (🟡C, ángulo de negocio/pagador del colapso Babylon), F-42 (🟢A,
  Omaolo — safety 97.6% vs. exact-match 53.7%, separación explícita de métricas)
- **Confianza:** Alta
- **Actualizado:** 2026-07-29
**[Revisión profunda 2026-08-05]** Leí a fondo F-43, F-44 y la carta original de F-50 (antes
solo el resumen de una línea del ledger). Tres matices que afinan el mecanismo, no la
dirección de la tesis:
1. **F-50, el defecto exacto de Babylon:** la carta de Lancet (Fraser, Coiera & Wong 2018) no
   dice solo "sobreclamó" — dice que los datos de "precisión" de Babylon fueron ingresados por
   **médicos actuando como pacientes en viñetas simuladas**, no por usuarios legos reales. Es
   la misma falla que un piloto de triage propio repetiría si valida su precisión con personal
   clínico haciendo de paciente en vez de con usuarios reales tecleando síntomas reales — el
   gate de validación tiene que especificar explícitamente *quién* genera los casos de prueba,
   no solo cuántos.
2. **F-43, el patrón detrás del 45%:** la precisión del symptom-checker japonés no es un número
   plano — colapsa a 24.2% en enfermedades poco comunes y 14.5% en presentaciones atípicas, y
   no mejoró en 3 años de uso real (sin curva de aprendizaje). El triage automatizado falla
   sistemáticamente justo en los casos de mayor riesgo clínico (lo raro es lo que hay que
   atrapar), y el tiempo de despliegue por sí solo no lo corrige.
3. **F-44 da la razón de fondo para no vender "% de precisión" como KPI único:** el argumento
   de Milford (Bioethics 2024) es que la relación médico-paciente aporta percepción/observación
   clínica que un chatbot resta de la consulta incluso con precisión diagnóstica comparable a
   la de un humano — la capa de "atención humana" del modelo no es solo backup para errores de
   clasificación, cumple una función de outcome que la precisión, aunque fuera perfecta, no
   sustituye. Refuerza el mismo punto que F-42 (Omaolo) ya daba desde el ángulo de negocio:
   el KPI correcto es seguridad/outcome, no % de coincidencia con el juicio humano.
**[Revisión profunda 2026-08-12]** Leí a fondo F-55, F-56, F-57, F-58 y F-59 (antes solo el
resumen de una línea del ledger; URLs de nature.com/ncbi.nlm.nih.gov bloqueadas por el proxy del
entorno, reconstruido vía búsqueda dirigida). Estos cinco matizan la **rigurosidad del proceso de
testeo** que esta tesis exige, no solo la precisión del modelo:
1. **F-56 confirma que el "playbook" de silent trial no es tan maduro como sugiere citarlo como
   estándar:** el propio scoping review (891 artículos cribados, 2015-2025, solo 75 incluidos)
   encuentra que **no existen guías formales** todavía sobre cómo correr uno, con adopción
   concentrada en EE.UU./China/Reino Unido — sin precedente documentado en Perú/LatAm. El caso más
   agudo que cita: un modelo colapsó de AUC 0.90 a 0.50 en un silent trial posterior a su
   validación inicial, por *distribution shift* real (cambió edad, lateralidad de la condición,
   formato del equipo), no por error del modelo — "pasó el silent trial" no es una garantía
   permanente, es una fotografía vigente solo mientras la población no cambie (ver también
   heurística 10 de "Intuición acumulada", misma fuente, ángulo distinto).
2. **F-57 (Kwong et al. 2022 — autoría corregida en `codice.md`, no solo "PMC") acota el alcance
   real del caso que respalda los 60-90 días:** es un modelo de una sola condición (hidronefrosis
   obstructiva pediátrica), no un kit multi-síntoma — la duración recomendada no fue validada en
   un contexto tan amplio como el que este modelo propone.
3. **F-55 (autoría corregida: Cully, J.A. et al., no "Bauer, M.S." como tenía el ledger) resuelve
   qué tan bien funcionó en la práctica el diseño tipo 2 que tesis 9 cita como ejemplo de éxito:**
   el protocolo de 2012 no tiene resultados propios — los resultados reales se publicaron en Cully
   et al. 2017 (*J Gen Intern Med*, N=302, 50% de respuesta exitosa vs. 32.8% del control a los 4
   meses, sostenido a 8-12 meses). Pero la mejora es "modesta aunque persistente" según los propios
   autores, y el impacto en salud física se limitó a corto plazo y solo al subgrupo con EPOC, no al
   de insuficiencia cardíaca — **no asumir un resultado uniforme "funciona" en un kit
   multi-condición**; medir por subgrupo desde el diseño del piloto.
4. **F-58/F-59 abren una controversia metodológica activa sobre el stepped-wedge que la tesis
   nunca declaró:** Hemming & Taljaard (2020) afirman que el diseño escalonado está en **mayor**
   riesgo de sesgo que el cluster-RCT paralelo clásico (por eso CONSORT exige justificar la
   elección), y la ventaja ética que cita F-59 (Mdege et al. 2011) es objeto de una crítica formal
   directa — Kotz et al. (2012, mismo journal): "Use of the stepped wedge design cannot be
   recommended", con réplica académica activa de ambos lados. Implicación: si el piloto usa
   stepped-wedge para comparar el flujo IA vs. atención tradicional, hay que documentar por qué se
   prefirió sobre un diseño paralelo — no presentarlo como la opción obviamente superior.
- **Evidencia añadida:** F-55 (🟢A, Cully et al. 2012/2017), F-56/F-57 (🟢A, silent trial —
  autoría de F-57 corregida a Kwong et al.), F-58/F-59 (🟢A, stepped-wedge, con contraevidencia de
  Kotz et al. 2012)
- **Confianza:** Alta (sin cambio — el mecanismo central de la tesis se sostiene; lo nuevo es que
  cada estrategia de testeo del piloto tiene su propio costado de rigor/controversia que había que
  declarar, no solo citarla como "la literatura ya tiene el playbook")

### 11. El ciclo de rentabilidad del seguro global está en su mejor momento en 25 años — no es momento de jugar defensivo
Combined ratio P&C de EE.UU. en 91.9% con la mayor ganancia de suscripción en 25
años; reaseguro (Munich Re, Swiss Re, Hannover Re, Scor) con ROE conjunto récord
de 19.6%. Converge con tesis 4: la ventana para lanzar el producto paramétrico
sísmico no solo tiene demanda sin cubrir del lado del consumidor peruano, tiene
ciclo de capital reasegurador favorable del lado de la oferta, al mismo tiempo.
- **Evidencia:** F-160 (🟠D, combined ratio 25-year high), F-32/F-33/F-34 (🔵B/🔵B/🟠D,
  récords de ROE en reaseguro), F-163/F-164 (ver tesis 4)
- **Confianza:** Media-Alta — converge desde múltiples jugadores independientes,
  pero ninguna fuente A pura mide directamente "ciclo favorable = buen momento
  de lanzamiento", es lectura de negocio sobre datos financieros oficiales.
- **Actualizado:** 2026-07-20

### 12. "Menos opciones convierte más" es folklore de UX, no un efecto confiable — la palanca real es estructurar la comparación, no podar el catálogo
El meta-análisis que agrega 50 estudios de choice overload da un efecto promedio
prácticamente cero; el estudio clásico de las mermeladas que originó la narrativa
no replica de forma consistente. Lo que sí tiene evidencia sólida y específica
del ramo seguros: las ayudas de decisión visuales (icon arrays, formato de
frecuencia "3 de 100" en vez de porcentaje) mejoran comprensión de riesgo en
segmentos de baja numeracidad — exactamente el segmento peruano de baja
educación financiera que ya modela `lapuerta`.
- **Evidencia:** F-119 (🟢A, meta-análisis ~efecto cero), F-121 (🟢A, el
  estudio original no replica bien), F-122 (🟢A, decision aids mejoran
  conocimiento/reducen conflicto decisional), F-123 (🟢A, icon arrays en baja
  numeracidad), F-124 (🔵B, seguros específicamente)
- **Confianza:** Alta
- **Actualizado:** 2026-07-20

### 13. La divulgación progresiva de datos convierte mejor — y funciona incluso sin cambiar la actitud real del cliente hacia su privacidad
Dos estudios A recientes confirman el mecanismo exacto: secuenciar los campos de
un formulario de menos a más sensibles (y repartirlos en varias pantallas)
aumenta cuánto divulga la persona; pedir datos repetidamente aumenta la
divulgación con el tiempo **sin que cambie la preocupación real de privacidad**
— funciona aunque no debería. El antecedente más fuerte de divulgación real no es
la explicación legal sino la confianza situacional en la marca (paradoja de la
privacidad: la intención declarada de proteger datos no predice la conducta
real). Jugada directa para el onboarding de `disposicion_compartir_datos_pricing`
(variable ya calibrada en `lapuerta` v1.3) y para cualquier flujo de
consentimiento de telemática/UBI: pedir en pasos progresivos anclados a marca de
confianza, no en un formulario legal único.
- **Evidencia:** F-142 (🟢A, secuenciar campos aumenta divulgación), F-143 (🟢A,
  repetición aumenta divulgación sin cambiar actitud), F-144 (🟢A, paradoja de la
  privacidad, canónico), F-141 (🟢A, foot-in-the-door original)
- **Confianza:** Alta en el mecanismo; **riesgo ético explícito** — el mismo
  mecanismo que convierte mejor puede leerse como manipulador si se abusa, no es
  carta libre para maximizar divulgación sin límite.
- **Actualizado:** 2026-07-20

### 14. La subaseguración tiene dos mecanismos conductuales específicos y accionables — miopía y narrow framing — que la educación financiera genérica no ataca
Un survey académico de 2021 (revisado a fondo el 2026-07-21) descompone
"sesgos" —la palabra genérica que usan `CLAUDE.md` y `lapuerta`— en mecanismos
concretos: **miopía** (cortoplacismo que subestima riesgos futuros) y **narrow
framing** (evaluar cada decisión de seguro de forma aislada, sin ver el
portafolio de riesgo total — por eso alguien asegura su auto y no su salud sin
sentir contradicción, aunque ambas son la misma exposición al riesgo
agregado). La mitigación que propone la literatura no es "más educación
financiera" sino alfabetización **específicamente sobre los sesgos** — un
contenido distinto al glosario de términos (tesis 1/2) o a la educación
financiera genérica que ya intenta la SBS.
- **Evidencia:** F-3 (🟢A, Pitthan & De Witte 2021 — nota: el ledger tenía mal
  atribuida la autoría a "Platteau", corregido en esta revisión)
- **Confianza:** Media — es un survey teórico sin RCT propio que mida si
  "alfabetización en sesgos" cambia la tenencia real de seguros en Perú; el
  mecanismo es plausible y coherente con tesis 1 (educar no basta si no ataca
  la creencia/marco correcto), pero falta el dato de intervención.
- **Actualizado:** 2026-07-21

### 15. Una cifra headline de retorno en % no es solo una elección de diseño — es un ancla persuasiva y un patrón ya fiscalizado en Perú al mismo tiempo
Un número inicial grande y prominente ("170% de devolución") sesga el juicio de valor
del consumidor incluso cuando el número es poco relevante — efecto de anclaje robusto,
no específico de seguros pero bien establecido. El mismo patrón (cifra grande + condición
real en letra chica) es justo el que un marco regulatorio de referencia (NAIC, EE.UU.)
prohíbe expresar como porcentaje —exige monto—; no es norma peruana, pero marca la
categoría de riesgo. En Perú, Indecopi fiscaliza publicidad financiera engañosa de forma
activa y ya sancionó a una entidad financiera comparable (BBVA, 2025) por una promesa
publicitaria que no se cumplía en la práctica — el riesgo de fiscalización no es
hipotético. Información "a confirmar" (montos/plazos sin cerrar) visible en piezas que
llegan al cliente reduce de forma medible tanto la confianza en la fuente como la
disposición a comprar: no es un detalle de producción pendiente, es una fuga de
conversión y un riesgo regulatorio a la vez, con el mismo origen.
- **Evidencia:** F-175 (🟢A, efecto de anclaje), F-172 (🔵B, modelo NAIC, EE.UU. — no
  aplicable directo en Perú), F-173 (🔵B, lineamientos Indecopi, sí aplicable), F-174
  (🟠D, caso BBVA vía prensa sobre resolución oficial), F-176 (🟢A, info incompleta →
  menos confianza y disposición a comprar), F-177 (🟠D, cifra direccional de abandono)
- **Confianza:** Alta en que el patrón (cifra % headline + condición chica + dato "a
  confirmar" visible) es simultáneamente el de mayor poder persuasivo y el de mayor
  riesgo regulatorio-reputacional. Media en si Indecopi sancionaría específicamente el
  caso "% vs. monto" — F-173 no se investigó al mismo nivel de detalle que F-172 (que es
  de EE.UU.); no tratar como bloqueante legal cierto en Perú sin verificación adicional
  del marco peruano en ese punto específico.
- **Actualizado:** 2026-07-21

### 16. El asesor de seguros no desaparece con la venta digital — se redistribuye por complejidad de producto, y el reclamo (no la venta) es donde lo 100%-digital falla más
Investigación 360° (`/trinidad`) sobre si la tecnología elimina al intermediario da un
veredicto convergente en las tres pistas: no. El marco causal canónico (Cummins &
Doherty 2006) explica que el agente/broker es un "market maker" que mitiga asimetría de
información y selección adversa — un problema estructural que la tecnología automatiza
parcialmente, no elimina. Dos estudios empíricos confirman que la complejidad del
producto y la confianza (no "cuán digital es la sociedad") predicen si alguien compra
sin humano. La evidencia de negocio es la que más pesa aquí, y es incómoda para el
discurso "todo se automatiza": en Corea del Sur (mercado altamente digitalizado) el
canal 100% online de seguros de vida **cayó 33.6% en una década**; en China, pese a
20x de crecimiento insurtech, agentes+bancaseguros retienen >90% de las primas de vida;
Lemonade —el caso insignia de "seguro 100% digital"— sigue sin ser rentable 12 años
después de fundado; y el mercado global de corretaje está **creciendo** (USD 336B→695B
proyectado a 2033), no encogiendo. El punto de falla más agudo de lo digital-only no es
la venta, es el reclamo: 33-39% de reclamos 100% digitales fallan y requieren rescate
humano, y quien escala de digital a humano reporta una experiencia **peor** (NPS -11)
que cualquiera de los dos canales bien ejecutados solos. Señal social que refuerza esto
sin buscarla: el backlash viral de diciembre 2024 contra UnitedHealthcare (62,000
reacciones en un post, 57,000 de risa) fue rabia específica contra la negación
automatizada de reclamos de salud — el público no celebra que una IA decida sin criterio
humano en el momento de mayor impacto.
**[Ampliación 2026-07-29]** El caso de mayor éxito comercial rastreado a fondo (Ethos,
EE.UU., revenue USD 388M FY2025, +52% YoY, margen EBITDA ajustado 23%, IPO NASDAQ
ene-2026) confirma el patrón, no lo contradice: es una agencia licenciada que
distribuye pólizas de aseguradoras terceras (no asume riesgo), y un agente humano
licenciado interviene específicamente cuando la entrevista de salud conversacional
produce respuestas ambiguas antes de alimentar el motor de suscripción — no es "cero
humano", es digital-first con humano como red de seguridad (F-364). Bowtie (Hong Kong,
primera licencia de "virtual insurer" de HK, ARR >USD 80M, +100% YoY) logra comisión
cero y cotización instantánea, pero lo hace enfocándose en producto **estandarizado**
(VHIS, esquema regulado) — es la simplificación del producto, no la eliminación
general del intermediario, lo que le permite prescindir de agente (F-370). Contraevidencia
buscada a propósito confirma el límite: Bestow (EE.UU.) vendió su propia aseguradora D2C
a Sammons Financial y pivotó a software B2B; Singlife (Singapur) terminó absorbida por
Sumitomo Life (aseguradora tradicional japonesa, USD 1.21B) en vez de escalar
independiente (F-366/F-367). El dato nuevo más transferible a Perú —LATAM, no Corea/China—
repite el patrón con más fuerza: Azos (Brasil, el insurtech de vida de mejor desempeño
verificable de la región, facturación duplicada dos años seguidos) opera con **más de
9,000 corredores/agentes socios**, no vende D2C (F-377); bancaseguros controla hasta 80%
de la distribución de vida en Brasil y el modelo "phygital" (agente + digital) se
respalda con preferencia declarada (>60% de consumidores LatAm quiere recorrido híbrido); la cifra
"duplica la retención a primer año" que resume el ledger (F-375/F-376) **no se pudo verificar** en el
informe público de McKinsey (lectura 2026-09-29) — tratarla como hipótesis a testear, no como dato;
y Betterfly (Chile, unicornio regional de bienestar+seguro dinámico) cerró operaciones en
5 países en 2025 tras dos rondas de despidos —aunque es categoría de negocio distinta,
B2B2C, no venta directa de póliza (F-372/F-373). El ecosistema insurtech agregado de toda
LATAM (USD 199M en financiamiento 2025, +117% interanual) es una fracción de lo que mueve
una sola ronda de un insurtech grande de EE.UU./Brasil (F-374) — la escala del "digital
puro" en la región sigue siendo marginal frente al modelo híbrido. Cita directa que ancla
esto al proyecto interno: McKinsey documenta que los clientes de vida rankean al agente
como la fuente de mayor confianza para aprender sobre productos de seguros incluso cuando
la aseguradora no puede sacrificar el "human touch" en CX (F-359), y en Asia-Pacífico el
mix de canal de vida sigue dominado por agencia (~40%) y partnerships (~35%) pese a que
~80% de las ventas ya están habilitadas por tecnología digital — lo digital potencia al
agente, no lo reemplaza (F-360). Contraejemplo adicional dentro del propio ledger: la
trayectoria de loss ratio de Lemonade (166%→86%→~90%, 2017-2022) muestra que digitalizar
sin potenciar el juicio humano no resolvió la economía del seguro años después del IPO
(F-361, cifra sin fuente primaria confirmada — tratar como dirección, no dato exacto).
**Primer dato peruano (2026-12-01):** los estudios gremiales de APESEG (F-1115, 🔵B) dicen que el 76% de
los consumidores cotiza en canales digitales, pero solo ~20% contrata por ahí; y que la confianza en la
aseguradora es el primer factor de compra (43%), por encima del precio (40%) y la cobertura (32%). Es la
misma forma del embudo que el resto de la tesis describe en otros mercados: lo digital abre la conversación,
la confianza la cierra. Dos cautelas: la ficha mezcla un estudio peruano (2022) y uno regional (2023), así que
no todas las cifras son solo de Perú; y la fuente es el gremio de las aseguradoras, que tiene interés en el
canal intermediado. **Jugada:** medir la conversión por tramo (cotiza digital → contacto humano → contrata),
no la conversión digital pura; un 20% de cierre digital no es fracaso del canal, es su función.
- **Evidencia:** F-1115 (🔵B, APESEG, primer dato de Perú sobre recorrido híbrido), F-180 (🟢A, marco causal), F-191 (🔵B, confianza+complejidad), F-192
  (⚠️ no verificado, tratar con cautela), F-181 a F-186, F-189, F-190 (🟡C/🟠D, datos de
  negocio convergentes de 3 mercados independientes), F-183 (🟡C, falla de reclamos
  digitales), F-187/F-188 (🟠D, señal social), F-359/F-360 (🔵B, McKinsey — human touch y
  mix de canal APAC), F-361 (🟠D, loss ratio Lemonade), F-362 a F-371 (🟡C/🟠D, casos Ethos/
  Bowtie/Bestow/Singlife/India — autorreportadas en su mayoría), F-372 a F-379 (🟡C/🔵B,
  LATAM: Azos, Betterfly, bancaseguros, ecosistema insurtech regional)
- **Confianza:** Alta en la dirección (el intermediario se redistribuye por complejidad,
  no desaparece) — reforzada, no debilitada, por la evidencia nueva más transferible
  geográficamente (LATAM). Media en la magnitud exacta de cualquier cifra puntual — casi
  toda la evidencia de negocio es C/D, ninguna supera B salvo los datos de McKinsey/CNseg/
  Fundación Mapfre (B). Ningún dato es específico de Perú; la transferencia se apoya en
  que el patrón (confianza sube con broker, bancaseguros domina, digital-first vía
  corredores gana sobre D2C puro) ya está documentado en tres mercados/regiones
  independientes (Corea/China, EE.UU./HK, LATAM).
- **Actualizado:** 2026-12-01 (sube la transferencia a Perú con F-1115; la confianza no cambia: sigue Alta en la dirección y Media en las cifras, porque el dato nuevo es gremial y de alcance mixto)

### 17. La rentabilidad real del seguro de salud no viene de suscribir riesgo — viene de integrarse verticalmente con farmacia/PBM, y el costo especializado (GLP-1) es hoy el driver más agudo
Datos oficiales de EE.UU. (mercado que concentra ~80% de las primas de salud privadas
del mundo) muestran un margen de suscripción de apenas 1.8% (H1 2025) y un medical loss
ratio >87% con mínimo de 7 años en 2022 — parte de esto es diseño regulatorio a
propósito (la regla 80/20 obliga a devolver el excedente como reembolso; se devolvieron
USD 11,800M entre 2012-2023), no solo competencia de mercado. Pero el dato que cambia el
análisis es otro: en el mismo trimestre, la unidad de farmacia (PBM) del asegurador más
grande de EE.UU. —Optum Rx, cuyo principal cliente es su propia aseguradora hermana—
generó USD 1,500M de utilidad operativa sobre USD 38,300M de ingresos, con un filing
regulatorio primario (no estimación de prensa) como fuente. No es un caso aislado: 3
PBMs procesan el 80% de los reclamos de recetas en EE.UU. y las 3 están integradas
verticalmente con una aseguradora grande. **Lectura de negocio:** "rentable" y "con
margen de suscripción alto" son dos afirmaciones distintas — la utilidad real del sector
hoy vive en el negocio adyacente integrado (farmacia), no en el seguro puro. Esto
refuerza directamente la tesis 9 (farmacia-frente-primario en Perú): no es solo una
oportunidad de distribución/acceso, es el mismo mecanismo estructural por el que el
asegurador más grande del mundo genera utilidad real hoy. Dentro de la presión de costo
médico general, el driver más agudo y actual tiene nombre propio: gasto en farmacia
+14.8% interanual en 2026, impulsado por GLP-1 (pérdida de peso/diabetes) — 43% de
planes de salud lo rankean como prioridad #1 de manejo de costo.
- **Evidencia:** F-193 (🔵B, margen 1.8%), F-194 (🔵B, MLR >87%), F-197 (🔵B, techo
  regulatorio 80/20), F-198 (🟢A, filing SEC primario, utilidad de Optum Rx), F-199
  (🟡C, concentración de PBMs), F-200 (🟡C, cambio de modelo de utilidad del PBM), F-201
  (🟠D, GLP-1 +14.8%), F-202 (🟡C, GLP-1 como prioridad #1)
- **Confianza:** Alta en el patrón de EE.UU. (sostenido por un filing primario, no solo
  prensa/consultora); la extrapolación a que el mismo mecanismo aplicaría en Perú es
  **instinto** — no hay dato peruano de márgenes de aseguradora de salud vs. margen de
  farmacia en este ledger todavía.
- **Actualizado:** 2026-07-23

### 18. El playbook de venta de RIMAC mezclaba una técnica real de persuasión conductual con una heurística de ventas sin base científica, vendidas como si fueran del mismo tipo
Auditoría dedicada (2026-07-24, a pedido del usuario) del Bloque 4 del Playbook del Asesor —
manejo de objeciones, 9 "sesgos cognitivos" (C.1-C.9) nombrados sin una sola cita— para el
proyecto `_nodes/proyecto-back-to-basics-ffvv-vida.md`. Primera pasada (mismo día) trabajó solo
sobre el resumen del proyecto, que no traía la numeración C.n exacta; segunda pasada, ya sobre el
documento real `Playbook_del_asesor.md`, corrigió la numeración y sumó la novena técnica que
faltaba (C.4, sesgo del presente). Resultado final: 8 de las 9 sí tienen origen académico sólido
y verificable (prueba social, anclaje, dotación, sesgo del presente, aversión a la pérdida,
dilución de responsabilidad, encuadre, facilidad cognitiva), con papers fundacionales de
Kahneman, Tversky, Thaler, Cialdini y el propio ledger del proyecto (F-3) detrás. La novena —C.7,
"regla del 10x"— **no es un sesgo cognitivo**: es una heurística de fijación de metas de un libro
de ventas motivacional (Grant Cardone, 2011), sin metodología ni evidencia empírica propia, y sin
relación real con cómo el Playbook la usa ("poner el precio en contexto"). Mezclarla con las
otras ocho en la misma lista le da una autoridad que no tiene — no es un error trivial de
formato, es presentar una opinión de negocio como si fuera ciencia conductual verificada,
exactamente el tipo de vulnerabilidad que ya señalaba la **tesis 6** (no confiar en catálogo sin
verificar origen) y un caso concreto, no hipotético, de por qué auditar cada "sesgo" antes de
enseñarlo a un asesor. Un matiz adicional en "dilución de responsabilidad" (C.6): el paper
original (Darley & Latané 1968) describe por qué la gente *no actúa* frente a una emergencia
cuando hay testigos — aplicarlo a "manejo de objeciones" en una venta 1-a-1 es una transferencia
de dominio que la literatura no valida directamente; la cita es real, el encaje con el uso que le
da el Playbook no lo es todavía. Las 8 citas ya se insertaron directamente en el documento real
del Playbook (no solo en el ledger), con la corrección de C.7 marcada como nota, no como
eliminación unilateral — la decisión de retirar o renombrar esa técnica queda para el equipo.
- **Evidencia:** F-220, F-221, F-222, F-223, F-224, F-225, F-228 (🟢A, fuentes fundacionales de
  cada sesgo real); F-3 (🟢A, ya en el ledger, ahora también sostiene C.4); F-226 (🟢A, cita real
  con encaje de dominio cuestionable); F-227 (🔴E, confirma que "regla del 10x" no es ciencia
  conductual)
- **Confianza:** Alta en que 8 de 9 técnicas tienen base académica sólida y en que la técnica #9
  está mal categorizada; Media en el encaje específico de "dilución de responsabilidad" al
  contexto de objeciones de venta 1-a-1 (cita real, transferencia de dominio no verificada).
- **Actualizado:** 2026-07-24

### 19. Perfilar por motivación, no por demografía, ya no es solo elegancia de diseño — y puede ser el punto ciego estructural de `lapuerta`
Un paper específico de servicios financieros (no marketing genérico) encuentra que la
segmentación demográfica estándar (edad, ingreso, ocupación) explica poco de la conducta
real de compra, preferencia de marca o adopción de canal/tecnología en este sector. La
Teoría de la Autodeterminación —una de las teorías de motivación humana más replicadas en
psicología— da el marco de por qué: la conducta sostenida conecta con necesidades
psicológicas (autonomía, competencia, relación) y metas personales, no con una categoría
externa asignada. Esto no es una curiosidad académica: es evidencia convergente A+A de que
"perfilar por el por qué del cliente" (protección / crecimiento / meta / rentabilizar) le
gana estructuralmente a perfilar por edad/NSE/ocupación en este sector específico.
**Instinto conectado, no dato nuevo:** `lapuerta` construye sus personas sintéticas
mayormente sobre variables demográficas (NSE, generación, región, educación financiera,
exposición sísmica) — ninguna variable del esquema v1.3 captura directamente la
*motivación* del cliente frente al seguro. Si el hallazgo de F-229 se extiende más allá de
vida individual (no verificado, es el escenario donde se encontró la evidencia), el modelo
puede estar optimizando la variable de segmentación equivocada para lo que de verdad
predice conducta. No es una recomendación de cambio inmediato al esquema — es una hipótesis
de brecha para poner sobre la mesa en la próxima revisión de variables (`/cerrajero`).
- **Evidencia:** F-229 (🟢A, Piercy/Campbell/Heinrich 2011, específico de servicios
  financieros), F-230 (🟢A, Deci & Ryan 2000, marco teórico canónico)
- **Confianza:** Alta en el patrón general (empírico sectorial + teoría robusta convergen);
  Media en que aplique tal cual fuera de vida individual — es extrapolación razonada, no
  verificada, y la conexión con el esquema de `lapuerta` es instinto explícito.
- **Actualizado:** 2026-07-25

### 20. En vida individual, el freno más caro no es la incomprensión del producto — es un precio percibido 7-12x inflado, y solo saliencia+calculadora (no lenguaje simple solo) lo revierte
Una encuesta de gremio (LIMRA/Life Happens) encuentra que 72% sobreestima el costo de una
póliza term life básica, solo 25% acierta el precio real, y los adultos jóvenes y sanos
—el segmento de menor riesgo real, el que menos debería sobreestimar— la sobreestiman de 7
a 12 veces. Esto es un problema distinto al de tesis 1/2 (comprensión de términos): no es
que el cliente no entienda "coaseguro", es que tiene un número equivocado en la cabeza
antes de que empiece la conversación de venta. Dos RCT declarados (SOA/RGA 2024) muestran
qué sí mueve esa aguja: FAQs + resúmenes + íconos de saliencia mejoraron comprensión 21%;
combinar lenguaje simple con una **calculadora de precio personalizada** llegó a 28% — y
el lenguaje simplificado por sí solo, sin más, no bastó. La jugada no es "explicar mejor
el producto" (palanca ya débil según tesis 1), es corregir un número concreto y mal
calculado, con una herramienta, no con un texto.
- **Evidencia:** F-231 (🔵B, dos RCT declarados N=2,001/2,005, revisión por pares no
  verificada por ser informe de instituto, no revista arbitrada), F-232 (🟡C, encuesta de
  gremio, N no verificado en esta búsqueda por bloqueo de acceso a la fuente primaria)
- **Confianza:** Media-Alta — el mecanismo (saliencia+calculadora > lenguaje solo) tiene
  respaldo B; la magnitud exacta de sobreestimación (7-12x) es C, cifra de gremio sin
  verificación independiente en esta pasada.
- **Actualizado:** 2026-07-25

### 21. El "valor del diseño" que sostiene cualquier caso de negocio interno debe argumentarse por mecanismo, no por multiplicador — las cuatro cifras más citadas de la industria no resisten escrutinio de fuente primaria
Investigación 360° sobre tendencias de diseño (node nuevo `_nodes/tendencias-diseno-innovacion.md`) rastrea las
cuatro cifras de ROI de diseño más repetidas globalmente y las cuatro colapsan: "McKinsey +32%/+56%"
es un reporte de 2018 sin significancia estadística publicada, sin citas y sin análisis de sesgo de
muestreo, 8 años sin replicar; "$1 invertido en UX devuelve $100" termina en un reporte de Forrester
tras un muro de pago que casi nadie leyó, con indicios fuertes de que es un error de transcripción de
una regla de ingeniería de software (curva de costo de Boehm) que no mide ROI de UX en absoluto;
"47% más rápido con design systems" es N=8 desarrolladores de la propia agencia que vende design
systems, sin cegamiento; y "671% de ROI de design systems (Forrester)" **no tiene estudio primario
rastreable** — lo más cercano que existe es un TEI de 2019 comisionado y pagado por el vendor
(InVision, 475%). Del otro lado, la evidencia causal real y mejor sostenida (miles de A/B tests
aleatorizados en Microsoft/Bing/Google Ads/Netflix/Airbnb) dice algo mucho más modesto: **~2/3 de
los rediseños bien ejecutados no mueven la métrica objetivo**, y el valor real se acumula en mejoras
de 0,1-0,2%, no en saltos transformadores. **Aplicación directa:** el proyecto Back to Basics FFVV
Vida (tesis 18) tiene un deck al VP en preparación — cualquier cifra de "retorno del rediseño de la
experiencia de venta" que se use ahí debe construirse sobre mecanismo (menos pasos, menos error,
menos retrabajo, menos riesgo regulatorio — todo medible y auditable), nunca sobre un multiplicador
tipo "$1→$100", que es exactamente el tipo de cifra que no sobrevive a la primera pregunta de un CFO
o de Legal/Compliance en la sala.
- **Evidencia:** F-266 (🔴E de facto pese a origen McKinsey — sin significancia ni réplica), F-268
  (🔴E de facto, eco de cita), F-269 (🟡C, N=8), F-327 (🔴E, sin fuente primaria), F-328 (🟠D, TEI
  pagado por vendor), F-262 (🟢A, causal, A/B a escala — la mayoría de rediseños no mueve la métrica)
- **Confianza:** Alta — no es que el diseño no valga, es que las cifras espectaculares que circulan
  para justificarlo son, las cuatro, no auditables o directamente sin fuente.
**[Ampliación 2026-07-30]** Apareció una **quinta** cadena de eco del mismo patrón, específica de
design systems: el "135% de ROI" que circula en 2026 no es un estudio, es una calculadora de 2022
(Smashing Magazine) que modela US$646,000 invertidos → US$1,517,400 de ahorro *estimado* a 5 años,
alimentada por cifras autorreportadas de otras tres empresas — nadie ejecutó y midió el ahorro real
(F-397, mismo defecto estructural que Baymard/F-311 en la iteración 1). El propio Design Systems
Report 2026 (F-396, encuesta del proveedor zeroheight, no auditada) documenta que la satisfacción
con el respaldo interno ("buy-in") a design systems **cayó de 42% a 32%** interanual — el mercado
mismo empieza a desconfiar del retorno prometido, no solo los escépticos externos. El mismo principio
de "argumentar por mecanismo, no por multiplicador" aparece también fuera de diseño: un preprint
(F-388, sin revisión por pares) nombra el "**impuesto de verificación**" en desarrollo de software
asistido por IA — revisar código generado toma ~4.3 min para un senior vs. ~1.2 min para un junior,
y ese costo **escala con la madurez del código base** y puede comerse el ahorro de generación. Es la
misma lección que tesis 21 ya aplicaba a diseño, ahora con un caso paralelo en ingeniería: cualquier
cifra de "productividad con IA" para las propias herramientas internas del proyecto (`lapuerta`,
`cerrajero`, el agente conversacional) debe presupuestar ese costo de verificación, no solo el tiempo
de generación — instinto, no medido en este proyecto específico.
**[Corrección 2026-08-03]** La cifra que cité el 07-30 sobre el "impuesto de verificación" (~4.3
min/senior vs. ~1.2 min/junior, escalando con la madurez del código base) **no tiene fuente primaria
rastreable** — es la sexta cadena de eco de cita que encuentra el mismo node que ya había desmontado
las cuatro cifras de ROI de diseño (iteración 3, `_nodes/tendencias-diseno-innovacion.md` §11.2): el
rastreo llega a un artículo de DZone que cita "un estudio reciente de 250 desarrolladores" sin nombrar
autor, institución ni enlace, y el preprint que yo mismo cité como respaldo (F-388) resulta ser de
autor único y de naturaleza sintética — un marco teórico que cita cifras de terceros, no un
experimento propio. **Retiro esa cifra específica** de cualquier caso de negocio interno sobre
productividad con IA (`lapuerta`, `cerrajero`, agente conversacional). Lo que sí sobrevive con
telemetría real e independiente (F-406, N grande): la IA sí desplaza esfuerzo de generación hacia
revisión (+98% de PRs, +91% de tiempo de revisión). Y lo que se invierte respecto a lo que yo mismo
asumí en julio: un estudio real (F-407, 400 revisores, 11,429 revisiones) muestra que **más
experiencia/exposición acumulada produce MENOS escrutinio, no más** — el riesgo no está en el junior
que revisa con cuidado por inseguridad, está en el senior que ya se acostumbró a confiar en la salida
de la IA. Corrijo mi propia lectura de julio: cualquier control de calidad sobre trabajo asistido por
IA en el proyecto debería vigilar más de cerca al revisor experimentado y complaciente, no al novato
cauteloso. Esto refuerza, con un dato adicional propio, el patrón central de esta tesis: la iteración 3
confirma que las cinco cifras de ROI de diseño ya desmontadas siguen circulando sin que nadie las
retire — "no rota, acumula". El mercado no se autocorrige; el filtro tiene que ser interno, cada vez
que una cifra bonita entra al ledger.
- **Actualizado:** 2026-08-03

### 22. La personalización con IA puede reducir la conversión en vez de aumentarla cuando el dato es sensible — riesgo directo para telemática/UBI y para cualquier asesor conversacional de Rimac
La misma investigación 360° encuentra evidencia de campo (no solo laboratorio) de que el consejo
personalizado con IA puede **reducir** la compra por intrusividad percibida, y que bajo saliencia de
privacidad la personalización con datos personales no supera al mensaje genérico. El mecanismo
específico que sí calibra bien la confianza en sistemas de IA no es "explicar más" (meta-análisis de
90 estudios: la explicabilidad tiene correlación con confianza significativa pero moderada, no es el
factor dominante) — es hacer la salida **verificable**, meter fricción deliberada solo donde la tarea
es difícil, y no ponerla donde es fácil. Esto conecta directo con dos tesis ya vigentes: tesis 7 (UBI
tiene techo de confianza documentado incluso en mercados maduros) y tesis 13 (divulgación progresiva
de datos convierte mejor, con riesgo ético explícito si se abusa) — y refina un riesgo ya anotado
sobre el agente conversacional de Rimac: el riesgo no es solo que alucine coberturas, es que
"agregar explicabilidad" al agente puede generar sobre-confianza del cliente sin mejorar de verdad su
decisión, si no está diseñada para ser verificable.
- **Evidencia:** F-253, F-254 (🟢A, personalización con IA reduce conversión bajo saliencia de
  privacidad), F-242 (🟢A, meta-análisis PRISMA 90 estudios, explicabilidad → confianza moderada, no
  dominante), F-244 (🟢A, explicaciones sin verificabilidad producen sobre-confianza), F-246 (🟢A,
  explicaciones sí ayudan, pero solo en tareas difíciles)
- **Confianza:** Alta en el mecanismo (personalización + dato sensible + baja verificabilidad =
  riesgo de conversión, no ventaja); la extrapolación exacta a un producto de telemática/UBI peruano
  específico es instinto razonado, no medido en Perú.
- **Actualizado:** 2026-07-27

### 23. El steering hacia un canal de atención más barato (triaje remoto/telesalud) sí ahorra costo real — pero es el mecanismo con la reactancia documentada más fuerte del sector cuando se percibe como interés del pagador, no del paciente
Evidencia convergente —mayormente RCT y cuasi-experimentos de sistemas públicos (VA,
NHS, Países Bajos), transferida a aseguradora comercial— confirma que dirigir al
paciente hacia el canal correcto de menor costo (enfermera de triaje antes que
emergencias) sí reduce gasto real: -USD 404/28 días vs. ED en la VA, caída de 38%→36%
en derivación a ED tras acceso on-demand (>1M llamadas), 9.5% de desvío seguro en un
cluster RCT neerlandés (solo 2.4% de lo desviado terminó hospitalizado). El único caso
encontrado en una aseguradora comercial real (Medical Mutual) llega a ~90% de tasa de
evitación de ED con el tiempo — pero es la fuente de menor rigor de todo el cluster (D).
Lo que este ledger nunca había cuantificado así es el riesgo espejo: cuando el steering
se percibe como conflicto de interés del pagador (ahorra dinero de la aseguradora, no
necesariamente del paciente), la reactancia escala de queja a evento político-mediático
en días, no meses. Anthem revirtió en 5 días una política de límite de tiempo de
anestesia bajo presión de senadores de EE.UU. (dic. 2024) y ya había hecho lo mismo en
2019 con su política de "ER evitable"; Cigna/EviCore enfrenta litigio y regulación
estatal activa por denegaciones algorítmicas (300,000 reclamos en 2 meses, 90%
revertidas en apelación — paralelo directo al riesgo INDECOPI de tesis 8); y el
asesinato del CEO de UnitedHealthcare generó 62,000 reacciones en un post de
condolencias, 57,000 de risa — la validación social más fuerte encontrada en todo el
ledger de que el público no perdona el steering que se lee como ahorro del pagador
disfrazado de cuidado del paciente. Conecta directo con tesis 9/10: el vacío que
"farmacia+triage IA" debe cerrar no es solo precisión clínica (tesis 10) — es que el
mensaje al paciente tiene que leerse siempre como "te dirijo a lo mejor para ti", nunca
como "te dirijo a lo más barato para nosotros", aunque las dos cosas coincidan en la
práctica. Matiz adicional que corrige un supuesto de trabajo: F-357 (RCT real, JAMA
Network Open, N=424, U. of Pennsylvania) refuta que el framing opt-out sea una táctica
de adopción probada — no superó al opt-in en tasa de enrolamiento de monitoreo remoto.
Cualquier plan de "inscribir por default y dejar salir" para telesalud/triaje/UBI no
tiene evidencia de que funcione mejor que pedir consentimiento activo, y si se percibe
como empuje no consentido hereda el riesgo regulatorio ya documentado en tesis 8.
- **Evidencia:** F-329 a F-336, F-338 a F-341 (🟢A en su mayoría, transferidas de
  sistemas públicos), F-332 (🟠D, único caso de aseguradora comercial real), F-342 a
  F-350 (🟠D/🟡C/🔵B, contraevidencia adversarial y casos de reactancia/backlash), F-344
  a F-346 (🟡C/🔵B, reacción social), F-349 (🟢A, investigación ProPublica sobre EviCore),
  F-357 (🟢A, refutación de opt-out>opt-in)
- **Confianza:** Alta en que el mecanismo de ahorro funciona (evidencia A convergente,
  aunque transferida de sistemas públicos, no de aseguradora comercial); Alta en que la
  reactancia por conflicto de interés percibido —no la tecnología— es el riesgo
  dominante; Media en la magnitud exacta transferible a una aseguradora comercial
  peruana, porque el único dato de aseguradora comercial real disponible es de rigor D.
- **Actualizado:** 2026-07-29

### 24. La interfaz generada dinámicamente por IA ("generative UI") ya tiene evidencia real — y es un empate técnico, no la ventaja que promete el marketing: sube la preferencia declarada, baja específicamente la usabilidad de soporte
Barrido de la iteración 2 del node de tendencias de diseño trae el primer cluster de evidencia
empírica sustancial sobre interfaces que un modelo de IA genera on-the-fly (no una pantalla fija
diseñada por humanos). El propio paper insignia del optimismo (Google, F-380) reconoce que sus
salidas son **peores que las hechas por expertos humanos** y solo "comparables" el 50% de las
veces — no es una fuente neutral escondiendo el dato, lo reconoce en el propio abstract. La mejor
evidencia peer-reviewed a favor (F-381, Findings of ACL) sí encuentra preferencia real de hasta
72% en tareas exploratorias densas en información — pero sigue siendo **preferencia declarada**,
no desempeño de tarea ni aprendibilidad. Y donde sí se midió con método (F-382, CHI, 138 pantallas
móviles reales generadas por tres herramientas comerciales contra las heurísticas de Nielsen), la
falla no es estética — es específicamente en **soporte**: ayuda/documentación, recuperación de
errores, prevención de errores, eficiencia de uso. Un estudio separado (F-384) mide la causa
estructural: el mismo prompt produce interfaces distintas entre herramientas **y entre ejecuciones
repetidas de la misma herramienta** — la inconsistencia no es un problema de madurez del modelo, es
una propiedad del paradigma, tal como ya lo advertía la comunidad de HCI en un position paper
publicado (F-383: consistencia y predictibilidad son valores centrales de la disciplina, rotos por
construcción). Traducción de negocio: si Rimac evalúa alguna vez una interfaz que la IA genera de
forma dinámica (para el agente conversacional, un configurador de producto, un simulador), la
pregunta correcta no es "¿gusta más?" —probablemente sí, en el primer contacto— sino "¿sigue siendo
consistente y confiable la quinta vez que el mismo cliente vuelve, y qué pasa cuando necesita ayuda
o comete un error?" — que es justo donde la evidencia dice que falla hoy.
- **Evidencia:** F-380 (🟡C, Google, preferencia declarada, admite calidad inferior a humano), F-381
  (🟢A, ACL peer-reviewed, preferencia hasta 72%, no desempeño), F-382 (🔵B, CHI, 138 pantallas
  reales, falla en heurísticas de soporte), F-383 (🔵B, position paper HCI contra el paradigma),
  F-384 (🔵B, revisión sistemática, inconsistencia entre y dentro de herramientas), F-385/F-386
  (🟡C/🔵B, deuda técnica oculta y reencuadre del objeto de usabilidad)
- **Confianza:** Alta en que la evidencia hoy no sostiene "generative UI = mejor experiencia" sin
  matiz — es preferencia real en el primer contacto, con falla medida específicamente en soporte y
  consistencia. Media-baja en la transferencia directa a un producto de seguros peruano — ninguna
  fuente es de Perú ni de seguros; la lectura de riesgo para Rimac es instinto razonado, no medido.
- **Actualizado:** 2026-07-30

### 25. La rentabilidad del insurtech no depende del canal digital ni de la IA — depende de disciplina de suscripción, y hoy hay evidencia auditada de ambos signos dentro del mismo subsector
La iteración 4 del node de tendencias (ampliado a "diseño e innovación") abrió un ángulo de negocio
directo de seguros que no tenía precedente en este ledger: dos insurtechs de auto 100% digital,
mismo modelo declarado, misma clase de evidencia (filing SEC/carta a accionistas), y resultados
opuestos. **Root Inc.** cerró con combined ratio de **91.4%** (rentable en suscripción, <100%),
net income positivo el trimestre y un giro de −US$101.3M (2023) a +US$78.5M operativo. **Lemonade**
sigue en **~139%** de combined ratio — todavía con pérdida técnica de suscripción, aunque su gross
loss ratio mejoró 16pp interanual y guía EBITDA ajustado positivo recién para Q4 2026. Es el mismo
subsector, la misma promesa de "seguro nativo digital" — y una diferencia de casi 50 puntos de
combined ratio entre ambas. El propio node marca esto como hipótesis abierta (H29), no resuelta: la
variable que separa a Root de Lemonade **todavía no está aislada** — la lectura razonable, no
probada, es que no es la capa tecnológica sino la disciplina de suscripción y selección de riesgo,
exactamente el tipo de ejecución que un insurtech puro no puede comprarse con capital de venture. Un
descuento honesto que el propio node señala: ninguna de las dos cifras controla por mix de producto
ni antigüedad de cohorte — no se puede todavía separar "mejor suscripción" de "cartera más madura".
- **Evidencia:** F-449 (🟢A/filing SEC, Root Inc. 10-Q/10-K), F-450 (🟡C/agregador sobre datos SEC +
  carta a accionistas, Lemonade)
- **Confianza:** Alta en que la divergencia es real y auditada (ambas fuentes se apoyan en datos de
  filing, no en autorreporte de marketing); Media-baja en la causa — el propio node deja la pregunta
  abierta (H29) y advierte que ninguna cifra controla por mix de producto o antigüedad de cartera. Leer
  "digital = rentable" o "digital = insostenible" en cualquiera de las dos direcciones sería forzar una
  lectura que la evidencia todavía no sostiene.
- **Actualizado:** 2026-08-03
- **[Matiz 2026-10-04]** F-481/F-509/F-510 (Q2 2026): Root 92,1% pero prima −1%, acción −10%; Lemonade loss ratio
  bruto 60% (7 pp de desarrollo favorable) con pérdida neta de US$43 M y acción −24%. El mercado exige crecimiento
  rentable, no solo ratio sano. Confianza sin cambio (Alta en divergencia, Media-baja en causa).

### 26. Ante El Niño 2026-27 el hueco de RIMAC no está en los activos corporativos sino en la liquidez del hogar — y solo se cubre por B2B2C, no vendiendo índice al hogar directo
El node `fenomeno-el-nino-impacto-personas.md` (F-742 a F-801) deja una lectura de negocio con dos patas de calidad distinta. **Pata sólida (🟢A):**
el seguro índice vendido directo al hogar no se masifica por desconfianza, falta de liquidez y baja saliencia aun con buen precio (F-799, experimentos
de campo aleatorizados en India: transferibilidad a Perú no probada); la contratación mejora cuando el diseño se combina con crédito y apoyo de
política (F-800); la demanda de seguro de inundación sube ~10% el año siguiente al evento y se diluye en ~15 años (F-791, datos de EE. UU.). **Pata
de contexto (🔵B/🟠D):** la SBS emitió en setiembre de 2026 el primer reglamento de seguros paramétricos que permite contratar en beneficio de una
colectividad (F-786, norma oficial leída por resumen de prensa); el reaseguro catastrófico está en mínimos de ciclo justo cuando llega un Niño récord
(F-797, prensa sectorial); RIMAC pagó ~34% de lo indemnizado en 2017 (F-774, cifra de la propia compañía) y Pacífico ya ocupa el espacio mediático
(F-785/F-801). **Jugada:** protección de cartera para microfinancieras y paramétrico colectivo de liquidez vía cajas, empleadores o municipios;
la evidencia de demanda respalda ese canal y no el B2C directo. **Instinto (no dato):** el tamaño de la oportunidad y la ventana de 2027 antes de que el
reaseguro endurezca no están medidos en el ledger; el riesgo de base y la antiselección por pronóstico público son reales y sin cuantificar.
- **Evidencia:** F-791, F-799, F-800 (🟢A); F-786, F-774, F-784 (🔵B); F-797, F-785, F-801 (🟠D/🔵B de competencia)
- **Confianza:** Media-alta en que el índice B2C directo no escala (A, aunque de otro país); Media en que B2B2C sea la vía correcta (inferida de la evidencia de demanda, no
  probada en Perú); Baja en el dimensionamiento.
- **Actualizado:** 2026-10-08

### 27. Las muestras sintéticas generadas por LLM sirven para ordenar hipótesis, no para estimar efectos ni elegir segmentos — y calibrar con dato humano de la categoría es lo que funciona
El node `convergencia-psicologia-economia-ia.md` (F-543 a F-645) reúne un patrón consistente: varianza comprimida frente a encuestas reales (F-552, 🟢A, comparación con ANES),
efectos inflados y falsos positivos (F-556, F-550), segmentos exagerados 2-4x (F-558) y peor desempeño en personas con menos educación e ingresos (F-559); los tres
últimos son preprints (🟡C) y pesan menos. Lo que sí funciona es anclar con datos humanos de la categoría (F-547, F-597). Hasta el modelo fundacional de cognición mejor
publicado, Centaur (F-563, Nature), recibe críticas de memorización y de memoria/tiempos de reacción distintos a los humanos (ver entrada 184).
Desde 2026-11-30 esa crítica ya es arbitrada: en PNAS (F-1112, 🟢A) Bowers y otros muestran que Centaur repite sin error 256 dígitos
en una tarea de memoria serial, algo que ninguna persona hace, y que acertar la conducta promedio no prueba que el modelo piense como
humano; el estudio completo con simulaciones (F-1113, 🔵B) lo describe como un juego de rol estadístico sobre las plantillas con que se
entrenó. Predecir no es explicar: un simulador puede acertar la respuesta típica del cliente por razones que no son las del cliente. Para `lapuerta` (generador por reglas
calibrado con ENAHO/IPF) el riesgo es menor que en un LLM puro, pero no en la app de preguntas libres con Claude ni en NSE C/D/E, la mayoría peruana. **Jugada:** usar simulación para
priorizar qué probar y reportar dispersión, no solo media; nunca citar un tamaño de efecto simulado como estimación; validar primero en NSE bajos con personas reales.
- **Evidencia:** F-552, F-597, F-563, F-1112 (🟢A); F-1113 (🔵B, preimpresión); F-547, F-556, F-558, F-559 (🟡C, preprints/documentos de trabajo)
- **Confianza:** Media-alta en la dirección (sube el 2026-12-01: la crítica al mejor modelo de cognición pasó a un artículo arbitrado en PNAS); Baja en los tamaños de las fallas, que siguen dependiendo de preprints.
- **Actualizado:** 2026-12-01

### 28. En lealtad y gamificación retail, lo que mueve la compra es el programa bien diseñado, no el juego — y en Perú y LatAm no hay una sola prueba causal
El node `lealtad-gamificacion-recompensas-retail.md` (F-1066 a F-1110) deja un cuadro corto. El meta-análisis de 429 efectos (F-1068, 🟢A) confirma que los programas de lealtad mueven la compra más que la actitud. Pero al corregir la autoselección de los miembros, el efecto sobre la cuota de gasto es unas 7 veces menor que el ingenuo (F-1069, clásico de 2007). Un programa de umbral subió ventas de tienda ~6% durante 8 semanas (F-1075, leído solo por secundaria). El único experimento fuerte de gamificación (F-1071, centro comercial de Asia) dio +21-23% con insignias y tablas, y el efecto sobrevivió al retiro; el cupón subió más pero se apagó. En supermercado, el único campo aleatorizado dio nulo (F-1082). Los rediseños que quitan valor al cliente generan rechazo (Starbucks 2016 y 2026, F-1087 a F-1091) y las cifras de éxito de las empresas son correlaciones (F-1097, F-1098, 🔴E/🟡C). En Perú y LatAm solo hay prensa e intenciones declaradas (Mifarma, Cencosud, Falabella; F-1099 a F-1101, 🟠D). **Jugada:** si RIMAC o un aliado de farmacia/retail va a premiar conductas (renovar, chequeos, uso de beneficios), tratarlo como hipótesis a testear con grupo control propio y medir margen y retiro del premio; no importar el +21% de Asia como proyección. Nunca citar el 6% ni los porcentajes de F-1075 hacia fuera sin abrir el original. **Instinto (sin fuente en el ledger):** en seguros el premio por conducta choca con la selección adversa y con el riesgo de debilitar la motivación de quien ya cumplía; la entrada 6 de Intuición apunta a lo mismo.
- **Evidencia:** F-1068, F-1069, F-1071, F-1082 (🟢A, arbitrados); F-1075 (🟢A, solo secundaria); F-1084 (🟡C); F-1087 a F-1091, F-1099 a F-1101 (🟠D/🔴E)
- **Confianza:** Media-baja (la dirección la sostienen cuatro fuentes A, pero casi todas se leyeron por resumen y la mejor prueba de gamificación es un solo experimento; sin dato de Perú).
- **Actualizado:** 2026-10-16

## 💰 Oportunidades

- **Producto paramétrico de bajo costo contra sismos.** Categoría con ~96.7% de
  hogares sin cobertura (tesis 4), y ahora con mercado global creciendo a
  ~USD 39B para 2030 y marco de diseño técnico ya publicado (tesis 4/11). SOAT
  ya probó que la distribución masiva funciona con producto simple y precio
  bajo. Jugada: bundling o cross-sell sobre la base de SOAT, con diseño de
  trigger validado académicamente, en un ciclo de reaseguro favorable — la
  ventana de oferta y demanda coinciden hoy.
- **Rediseñar el producto, no el glosario.** Si el coaseguro variable es el
  problema (tesis 2) y la divulgación no cambia conducta (tesis 1), la jugada de
  mayor ROI es lanzar variantes con deducible fijo y simuladores de costo en el
  punto de venta.
- **Farmacia + triage IA + derivación como frente primario de salud.** Tracción
  estatal (PL 08488, Plan Nacional de Telesalud) e infraestructura de delivery ya
  a escala (tesis 9) hacen esta una apuesta con demanda y canal ya validados —
  no hay que crear el hábito de ir a la farmacia, ya existe. **Condición dura:**
  el triage IA solo se lanza después de un silent trial de 60-90 días (tesis
  10); saltarse ese paso es repetir el error de Babylon con capital propio.
- **Material comparativo visual estructurado, no reducción de catálogo.** Tesis
  12: invertir en icon arrays y estructura "good-better-best" en el punto de
  venta consultiva, no en podar opciones de producto — la evidencia dice que la
  fricción es de comparación, no de cantidad.
- **Divulgación progresiva para el onboarding de pricing por datos/telemática.**
  Tesis 13: pedir consentimiento de UBI/pricing IA en pasos ligados a marca de
  confianza, campo por campo, en vez de un formulario legal único — convierte
  mejor sin depender de cambiar la actitud del cliente hacia la privacidad.
- **Distribución por intermediario humano de confianza — pero estrictamente
  inbound/opt-in, nunca llamada en frío.** Ya no es solo instinto: tesis 16 le da
  respaldo A/B convergente en cuatro mercados/regiones de alta digitalización (Corea,
  China, EE.UU./HK vía Ethos/Bowtie, y ahora LATAM vía Azos/bancaseguros) de que el
  intermediario no desaparece en productos complejos — se redistribuye hacia ellos, y
  el dato LATAM (Azos con 9,000+ corredores, bancaseguros con hasta 80% de la
  distribución de vida en Brasil) es el más transferible a Perú de todos los
  encontrados hasta ahora. El riesgo regulatorio de tesis 8 sigue vigente: cualquier
  variante de contacto saliente no consentido es una apuesta con S/2M+ de multa
  potencial y precedente directo contra un competidor. La jugada válida es bróker como
  canal de confianza que el cliente busca (referidos, punto de venta), no como fuerza
  de prospección saliente.
- **Diseñar cualquier mensaje de steering hacia canal de atención más barato (farmacia
  como frente primario, triaje remoto, telesalud) explícitamente como beneficio del
  paciente, nunca como ahorro del pagador — y pedir consentimiento activo (opt-in), no
  apoyarse en opt-out.** Tesis 23: el mecanismo de ahorro funciona, pero el mismo
  mecanismo dispara la reactancia más fuerte documentada del sector si se percibe como
  interés de la aseguradora. Esto no es un matiz de comunicación menor — es la
  diferencia entre replicar el ahorro real de Medical Mutual (~90% de evitación de ED)
  o el backlash político-mediático de Anthem/Cigna/UnitedHealthcare.
- **Invertir en herramientas para el asesor humano en el momento del reclamo, no
  en digitalizar el reclamo completo.** Tesis 16: 33-39% de reclamos 100%
  digitales fallan y requieren rescate humano, y el que escala tarde reporta peor
  experiencia (NPS -11) que un canal humano directo. La jugada de mayor ROI en
  siniestros complejos es un flujo híbrido bien diseñado desde el inicio, no un
  "self-service" que empuja al cliente frustrado a escalar tarde.
- **Integración vertical seguro + farmacia como motor de utilidad real, no solo
  de acceso/distribución.** Tesis 17 eleva la oportunidad de tesis 9
  (farmacia-frente-primario en Perú): en el mercado que mejor se documenta hoy
  (EE.UU.), la utilidad real del sector de salud vive en el negocio de farmacia
  integrado (PBM), no en el margen de suscripción (delgado por diseño
  regulatorio). Un modelo peruano que combine aseguramiento + farmacia bajo un
  mismo techo no es solo un canal de distribución más barato — replica el
  mecanismo por el que el asegurador de salud más grande del mundo genera
  utilidad real hoy. **Instinto, no probado en Perú:** el dato es de EE.UU.; no
  hay cifra local de margen de farmacia vs. margen de aseguradora todavía.
- **Estrategia explícita de costo de medicamentos especializados (GLP-1 y
  análogos), no solo "contener costo médico" en genérico.** Tesis 17: es el
  driver de costo más agudo y actual documentado, con saltos de #32 a #1 en el
  gasto farmacéutico de un empleador en un solo año — cualquier diseño de
  producto de salud/farmacia en el modelo debería presupuestar este rubro
  específico, no tratarlo como "inflación médica" genérica.
- **Pricing dinámico por uso (UBI) como producto, no como campaña de nudge.**
  Tesis 7 lo prueba con outcome real, pero extenderlo (salud, hogar) debe
  presupuestar una curva de adopción lenta por el techo de confianza documentado
  incluso en mercados maduros — no asumir adopción masiva rápida.
- **Posicionar `lapuerta` en la frontera de "AI Behavioral Science".** La agenda
  formal del subcampo recién se está formando (F-27, preprint). *Instinto*: vale
  la pena posicionar el trabajo como caso aplicado temprano antes de que el
  subcampo se sature.
- **Programa de alfabetización conductual específica (miopía, narrow framing),
  no educación financiera genérica.** Tesis 14: complemento —no sustituto— de
  rediseñar el producto (tesis 1/2/12); ataca el marco mental que hace que la
  gente no vea sus decisiones de seguro como parte de un mismo portafolio de
  riesgo.
- **Rediseñar cifras headline de retorno como monto, no como porcentaje, y
  nunca mostrar datos "a confirmar" en piezas cliente-facing.** Tesis 15: el
  mismo cambio de diseño reduce a la vez el riesgo regulatorio-reputacional y
  la fuga de conversión por desconfianza — no son dos arreglos distintos, es
  uno solo con doble retorno.
- **Calculadora de precio real en el punto de entrada de vida individual, no
  al final del funnel.** Tesis 20: ataca directamente la sobreestimación de
  7-12x que bloquea la conversación antes de que empiece — acompañada de FAQ
  con íconos/resúmenes de saliencia, no de lenguaje simplificado solo (F-231
  ya muestra que eso no basta).
- **Abrir el copy de vida individual con la pregunta que el cliente ya hace en
  abierto ("¿vale la pena?"), no con definiciones técnicas.** Señal social
  débil (🔴E, tesis 20) pero coherente con el patrón cuantificado del precio
  percibido — empezar el glosario/FAQ por ahí, dejar el vocabulario técnico
  (prima, endoso, coaseguro) como segunda capa, igual que ya se decidió para
  el glosario de salud.
- **Perfilar campañas y bundling de vida individual por motivación (proteger /
  crecer / meta / rentabilizar), no por edad/NSE/ocupación.** Tesis 19: ya no
  es solo intuición de producto — tiene respaldo empírico específico del
  sector financiero (F-229) y marco psicológico robusto (F-230) de que la
  motivación predice mejor la conducta que la categoría demográfica asignada.
- **Argumentar el caso de negocio del rediseño de experiencia de venta (Back to
  Basics FFVV Vida) por mecanismo, no por multiplicador.** Tesis 21: el deck al
  VP gana credibilidad citando fricción/error/retrabajo/riesgo regulatorio
  reducidos —medible y auditable— en vez de una cifra tipo "$1→$100" que un CFO
  o Legal puede tumbar con una pregunta.
- **Diseñar cualquier capa de explicabilidad del agente conversacional o del
  asesor de IA de Rimac para ser verificable, no solo explicativa.** Tesis 22:
  la fricción deliberada en decisiones difíciles calibra mejor la confianza del
  cliente que "explicar más"; en decisiones fáciles, agregar explicación no
  suma y puede generar sobre-confianza.
- **Exigir combined ratio o loss ratio auditado antes de leer cualquier apuesta de
  innovación/insurtech como éxito.** Tesis 25: Root y Lemonade muestran que el mismo modelo
  digital produce resultados opuestos — "es digital" o "levantó capital" no dice nada sobre
  rentabilidad real. Aplica también puertas adentro: los labs corporativos peruanos activos hoy
  (BCP CIX, Pacífico "La Cápsula") no tienen ningún dato público de retorno auditado, y BCP nunca
  verificó públicamente si cumplió su propia meta 2022 de 10% de ingresos nuevos vía innovación
  para 2025 — el estándar de evidencia que exige tesis 21 para "ROI de diseño" debe aplicarse
  igual de estricto a cualquier cifra de "ROI de innovación" que circule internamente.

## ⚠️ Riesgos

- **Vender "educación financiera"/glosario como la solución, sin rediseñar el producto,
  puede leerse como desvío de responsabilidad — no solo como ROI débil.** Tesis 6
  (revisión profunda 2026-07-22, F-19): el caso documentado de BP acuñando "huella de
  carbono" en 2004 para reencuadrar el cambio climático como problema individual mientras
  cabildeaba contra regulación sistémica es el precedente nombrado de esta dinámica.
  Riesgo reputacional, no solo de conversión: cualquier campaña de "educamos al
  consumidor" sin acompañarla de cambios reales de producto (deducible fijo en vez de
  coaseguro, tesis 2; icon arrays, tesis 12) corre el riesgo de leerse —o de funcionar—
  como desvío de responsabilidad hacia el cliente.
- **Contacto comercial no consentido — Rímac Seguros tiene expediente propio
  abierto, no solo un precedente de sector.** Tesis 8 (actualizada 2026-09-28): Rímac
  Seguros y Reaseguros está bajo proceso sancionador de INDECOPI desde julio de 2025
  (junto con BBVA, 600,000+ llamadas analizadas con IA), además de Pacífico Seguros
  bajo investigación directa y BBVA sancionado dos veces. INDECOPI ya mostró que mueve
  de apertura a sanción en firme en ~7 meses (caso Scotiabank). Cualquier call center o
  campaña saliente sin consentimiento explícito y verificable hoy arriesga multa de
  hasta 450 UIT y una orden de cese que borra bases de datos completas, incluidas las
  de terceros (agencias, referidos) — y en este caso no es un riesgo por gestionar, es
  uno ya en curso. **Calibración de magnitud (2026-09-28):** el caso de Pacífico
  (F-117), que INDECOPI abrió con la misma escala de amenaza (50,000 audios, >S/2M),
  ya se resolvió en solo S/162,051.5 (~8% del techo amenazado) sobre apenas 1,395
  llamadas efectivamente sin consentimiento verificable de las 50,000 auditadas — el
  riesgo de Rímac sigue siendo real y activo, pero el desenlace más probable, si el
  patrón se repite, es una fracción pequeña del máximo legal, no el máximo en sí.
- **Lanzar un triage con IA sin shadow-mode previo.** Tesis 10: el precedente
  Babylon Health (USD 4.2B → bancarrota) y la precisión real de ~45% de los
  symptom-checkers en producción hacen que cualquier lanzamiento sin 60-90 días
  de silent trial sea apostar capital contra un patrón de fracaso ya documentado.
  **Matiz de negocio (F-358):** el detonante final de Babylon fue que su
  pagador (Centene) no renovó el contrato tras pérdidas de USD 212-274M —
  pasar el silent trial clínico no basta si el caso de negocio no convence a
  quien firma el contrato.
- **Diseñar o comunicar cualquier programa de steering/derivación hacia un canal más
  barato (farmacia, triaje remoto, telesalud) sin blindar el mensaje como beneficio
  del paciente.** Tesis 23: el precedente de Anthem (revertido en 5 días bajo presión
  de senadores de EE.UU.), Cigna/EviCore (litigio y regulación estatal activa por
  denegaciones algorítmicas) y la reacción social al caso UnitedHealthcare muestran que
  la reactancia por conflicto de interés percibido escala de queja a evento
  político-mediático nacional en cuestión de días, no meses.
- **Apoyar cualquier flujo de consentimiento de telesalud/triaje/UBI en framing
  opt-out ("inscribe por default, deja salir al que no quiera") asumiendo que
  convierte mejor.** Tesis 23: un RCT real (F-357, N=424) refuta directamente esa
  suposición — opt-out no superó a opt-in en tasa de enrolamiento. Sin evidencia de
  que funcione mejor, y con riesgo de leerse como empuje no consentido (tesis 8), la
  jugada por defecto debería ser opt-in explícito.
- **Tratar el modelo de atención primaria basada en valor (capitación,
  farmacia-como-frente-primario) como camino rápido a rentabilidad.** Los casos
  internacionales que mejor navegan la presión de costo (Singapur, NHS, Kaiser,
  Oak Street, ChenMed) son arquitecturas sólidas a largo plazo, pero
  financieramente lentas: Oak Street operaba con pérdidas >USD 200M/año al
  momento de ser adquirida por USD 10.6B, y hasta Kaiser —líder de la categoría—
  enfrentó presión de costos crecientes en 2025. Dimensionar la oportunidad de
  tesis 9 con expectativa de rentabilidad de corto plazo es un error de
  proyección, no de estrategia.
- **Sobreclamar capacidad de IA en comunicación pública (claims, pricing,
  antifraude).** Lemonade tuvo que retractarse públicamente tras presumir en
  redes que su IA analiza señales faciales para detectar fraude — la reacción
  viral por "fisonomía" sigue citándose como caso de cautela cinco años después.
  Mismo patrón que el riesgo ya señalado sobre Vitality (F-25): dato de negocio
  autopublicado o comunicación pública sobre IA en seguros necesita revisión de
  riesgo reputacional antes de salir, no solo revisión legal.
- **Medir el agente conversacional de IA con la métrica equivocada.** Si el
  agente de RIMAC se evalúa solo por tasa de resolución o satisfacción
  autorreportada, no se está midiendo si **alucina coberturas o pólizas que no
  existen** — el estándar de la industria para eso es distinto (RAGAS mide
  fidelidad al contexto recuperado verificando cada afirmación por separado;
  G-Eval/MT-Bench puntúan la respuesta individual, no la experiencia agregada).
  Es un riesgo silencioso: un agente puede "sonar bien" en una encuesta de
  satisfacción y seguir inventando datos de producto. **Matiz añadido (tesis
  22, 2026-07-27):** agregar "capas de explicabilidad" al agente sin diseñarlas
  para ser verificables no resuelve esto — puede empeorarlo, generando
  sobre-confianza del cliente en una respuesta que suena bien y no lo es.
- **Quemar presupuesto de marketing en "educación financiera" esperando ventas.**
  Tesis 1, ahora con respaldo adicional específico de seguros (F-124). Si el
  objetivo real es conversión, ese presupuesto rinde más en simplificación de
  producto o en material comparativo estructurado (tesis 12).
- **Lanzar producto Gen Z con coaseguro variable pensando que "ya van a entender".**
  Tesis 2 + 3 combinadas.
- **Dimensionar un caso de negocio de seguros de desastres con el 3.3% sin
  verificar la fuente primaria.** Sigue siendo un número de gremio vía prensa, no
  auditado — aunque la jugada de producto (paramétrico) ya no depende solo de
  ese número exacto (tesis 4).
- **F-15 sigue marcada "NO USAR" en el ledger** (cifra de UnitedHealth sin método
  verificable). Cuidado con que se cuele en algún deck o caso de negocio.
- **Dimensionar el ROI de un nudge con el tamaño de efecto de un paper
  académico.** Tesis 6: "voltage drop" de ~6x entre campo y laboratorio.
- **Confiar en estudios de "honestidad"/nudges éticos sin verificar su
  integridad.** El escándalo Ariely/Gino (F-24) mostró fabricación de datos en
  investigación ampliamente citada por la industria de seguros — verificar que
  no sea parte del corpus retractado antes de citarlo para diseñar un formulario
  o proceso antifraude.
- **Usar la divulgación progresiva de datos (tesis 13) sin límite ético.** El
  mismo mecanismo que aumenta conversión de datos funciona "aunque no debería" —
  usarlo para maximizar divulgación sin que el cliente entienda realmente qué
  autorizó es un riesgo reputacional y regulatorio (LPDP exige consentimiento
  informado e inequívoco), no solo una táctica de UX.
- **La tenencia de seguros de vida en EE.UU. cayó de 63% (2011) a 51% (2024)**
  pese a que las intervenciones de comprensión sí mejoran el journey de compra
  puntual. Refuerza tesis 1 en la dirección más incómoda.
- **Publicidad con cifra de retorno garantizado en % como elemento dominante,
  y datos "a confirmar" visibles en piezas que llegan al cliente.** Tesis 15:
  patrón ya sancionado por Indecopi en un caso comparable (BBVA, 2025); no es
  solo un riesgo de conversión (ancla + desconfianza), es un riesgo de multa y
  orden de cese sobre material que ya está circulando o por circular.
- **Apostar por "reemplazar al asesor" en productos complejos (vida, salud,
  siniestros) en vez de darle mejores herramientas.** Tesis 16: en los dos
  mercados más digitalizados investigados (Corea, China) el canal humano no
  perdió terreno en el segmento de mayor valor — perderlo sería repetir un error
  ya documentado, no una apuesta original.
- **Lanzar un flujo de reclamos 100% digital sin ruta de escalamiento humano bien
  diseñada.** Tesis 16: 33-39% de reclamos digitales fallan igual, y escalar
  tarde/mal genera peor experiencia (NPS -11) que atender el reclamo con un
  humano desde el inicio — el "self-service primero, humano de rescate" mal
  ejecutado es la peor de las tres opciones, no la más barata.
- **Dimensionar el modelo de farmacia-frente-primario (tesis 9) solo como
  ahorro/acceso, sin ver la integración vertical como motor de utilidad
  propio.** Tesis 17: en EE.UU. la utilidad real del sector de salud está en el
  negocio de farmacia integrado (PBM), no en el margen de suscripción — dato de
  filing primario (Optum Rx), no de prensa. Extrapolar el mecanismo exacto a
  Perú sin dato local es instinto, pero ignorarlo por completo en el diseño del
  modelo sería descartar la señal más fuerte (🟢A) que entró al ledger esta
  semana sobre dónde está la plata en salud.
- **Corrección de proceso, no de evidencia:** el ledger de fuentes se renombró
  de `registro_fuentes.md` a `codice.md` el 2026-07-19; las revisiones diarias
  del 2026-07-13 al 2026-07-19 leyeron una ruta que había quedado congelada en
  F-27 y reportaron "sin novedad" siete días seguidos — mientras tanto, entre el
  2026-07-06 y el 2026-07-19 ya se habían registrado 144 fuentes nuevas (F-28 a
  F-171) vía `/trinidad` y `/seeker` que nunca llegaron a esta opinión. La
  lectura de hoy (2026-07-20) contra `codice.md` es la que corrigió esto. Tesis
  3 y 4 seguían correctamente congeladas en Media (no había evidencia
  generacional/sísmica nueva específica), pero el resto de la cartera estaba
  desactualizada sin que la bitácora lo supiera. Vigilar que futuras revisiones
  lean siempre la ruta vigente indicada en `CLAUDE.md`, no una ruta fija
  hardcodeada.
- **Enseñar "regla del 10x" a la fuerza de venta como si fuera un sesgo cognitivo con la misma
  autoridad que anclaje o aversión a la pérdida.** Tesis 18: es una heurística de metas de un
  libro motivacional, no ciencia conductual — si se corrige el Bloque 4 del Playbook agregando
  citas a las otras 7 técnicas sin corregir esta, el efecto neto es darle a una idea sin evidencia
  el mismo peso visual que a las que sí la tienen, un riesgo de credibilidad silencioso si algún
  día alguien en Legal/Compliance o el propio VP pide la fuente de cada "sesgo".
- **Optimizar el glosario/calculadora de vida individual solo para bajar el precio percibido, sin
  explicar bien la declaración de salud.** Tesis 20: la distinción legal entre dolo/culpa grave
  (puede anular la póliza o negar el siniestro) y omisión involuntaria de algo leve (típicamente
  solo ajusta la prima) es real y consecuente — omitirla del material orientado a conversión deja
  al cliente firmando sin entender un riesgo concreto de negación de reclamo, exactamente el
  momento de mayor fricción reputacional (siniestro), no un tecnicismo legal menor. Nota de
  proceso: la aplicación exacta al marco normativo peruano no está verificada — usar como
  lenguaje orientativo, no como texto legal validado por Legal/Cumplimiento.
- **Asumir que el esquema de segmentación de `lapuerta` (mayormente demográfico: NSE, generación,
  región) captura lo que de verdad predice conducta de seguros.** Tesis 19: la evidencia
  específica de servicios financieros dice que la demografía explica poco frente a la motivación
  subyacente. Instinto, no diagnóstico confirmado sobre el propio modelo — pero ignorarlo sin
  evaluarlo en la próxima revisión de variables sería descartar la señal más directa que ha
  entrado al ledger sobre el propio diseño de segmentación de `lapuerta`.
- **Usar cualquiera de las cuatro cifras de ROI de diseño más citadas globalmente (McKinsey
  +32%/+56%, "$1 UX→$100", "47% más rápido con design systems", "671% ROI de Forrester") en un
  deck o caso de negocio interno.** Tesis 21: las cuatro colapsan al rastrear la fuente primaria —
  una no tiene estudio rastreable, otra depende de un reporte tras muro de pago que nadie leyó,
  otra es N=8 de la propia agencia que vende el producto. Es vulnerable en cualquier sala con un
  CFO o Legal/Compliance presente. **Mismo cuidado aplica del lado de innovación:** el barrido de
  agosto encontró un caso peor que el eco de cita — cifras del tipo "80-95% de nuevos productos
  fracasan" que no tienen **ninguna** fuente primaria localizable (huérfano de cita, F-444). Ni
  diseño ni innovación tienen las cifras espectaculares que su propio marketing repite.
- **Citar el "impuesto de verificación" (~4.3 min/senior vs. ~1.2 min/junior en revisión de código
  con IA) como dato medido.** Corrección propia (tesis 21, nota 2026-08-03): esa cifra específica
  no tiene fuente primaria — la retiré. Lo que sí hay evidencia real: el revisor con más experiencia
  acumulada escrutina **menos**, no más, un hallazgo que invierte lo que yo mismo asumí en julio.
- **Tratar "agregar explicabilidad" a un asistente o agente de IA como solución genérica de
  confianza.** Tesis 22: la explicabilidad tiene correlación moderada, no dominante, con la
  confianza — y sin verificabilidad puede producir sobre-confianza en vez de calibrarla,
  especialmente si se despliega parejo en decisiones fáciles y difíciles por igual.
- **Sobreinvertir en personalización con IA (ofertas, pricing, mensajes) en momentos donde el
  cliente está atento a la privacidad de su dato.** Tesis 22: hay evidencia de campo de que el
  consejo personalizado con IA puede reducir la compra por intrusividad percibida — el mismo
  riesgo que ya señalaba tesis 7 sobre el techo de confianza de la telemática/UBI, ahora con un
  mecanismo específico (saliencia de privacidad) que lo explica.
- **Adoptar una interfaz que la IA genera dinámicamente (agente conversacional, configurador,
  simulador) evaluándola solo por qué tan bien gusta en el primer contacto.** Tesis 24: la
  evidencia real mide preferencia declarada alta pero falla medida específicamente en soporte
  (ayuda, recuperación de errores) y en consistencia entre sesiones — justo las dos cosas que
  más importan quejas de reclamo o de error de cobertura, el mismo terreno que ya cubre el
  riesgo de "medir el agente conversacional con la métrica equivocada" más arriba.
- **Tratar el "shadow AI" (uso de IA por cuenta personal, sin lineamiento corporativo) como un
  tema de productividad interna y no de gobierno de dato.** El dato más reciente de la región
  (Brasil, F-389) encuentra 94% de adopción de IA en equipos de diseño pero solo 14% con
  capacitación de la empresa y 60% operando con cuentas personales sin lineamiento corporativo.
  Para cualquier equipo de una aseguradora —diseño, atención al cliente, actuarial— que maneje
  dato de cliente, esto es superficie de fuga de información regulada por la LPDP (mismo marco
  normativo que ya preocupa en tesis 13), no solo un tema de adopción de herramientas.
- **Asumir que "reemplazar con IA" en funciones internas (diseño, contenido, soporte) es todavía
  una apuesta especulativa de Silicon Valley, no una decisión ya tomada en la región.**
  MercadoLibre —la empresa latinoamericana más valiosa en bolsa— desvinculó 119 personas de UX en
  LatAm en 2026 integrando explícitamente los roles de diseño y contenido apoyándose en IA
  (F-391). Es una decisión corporativa documentada, no una anécdota de LinkedIn: si Rimac evalúa
  algún día consolidar roles internos (contenido, soporte, diseño) apoyándose en IA, el
  precedente geográfico más cercano ya existe y es de reducción de headcount, no de mejora de
  producto — instinto de negocio, no una recomendación, solo el dato de que la conversación ya
  dejó de ser hipotética en la región.
- **Presupuestar la IA como costo variable que sube, no como ahorro que llega solo.** Figma, la
  empresa de diseño que más crece entre las listadas, vendió 43% más en el 3T 2026 y retiene 131% del
  gasto de sus clientes, pero su margen bruto bajó a 80% y su resultado operativo contable sigue en
  pérdida mientras paga capacidades de IA (F-1111, 🟢A, 8-K ante la SEC). En el mismo trimestre, quien
  vende la infraestructura duplicó ingresos: NVIDIA, +103% interanual con margen bruto ~74% (F-1114,
  🟢A). Hoy el dinero de la IA lo cobra quien vende el cómputo, y hasta el ganador de aplicación lo paga
  en margen. **Instinto, sin dato de seguros:** un agente conversacional o un triaje con IA en una
  aseguradora tiene un costo por consulta que crece con el uso; el caso de negocio debe mostrar el
  margen por interacción, no solo el ahorro de personal.

## 🧠 Intuición acumulada

> Distinto de las tesis de arriba: una tesis es una apuesta de negocio con evidencia y confianza
> puntual (F-n → oportunidad/riesgo concreto). Esto es otra cosa — heurísticas de juicio y de toma
> de decisión que se acumulan de leer fuentes a fondo, transferibles a cualquier evaluación futura,
> conectadas o no a una tesis ya vigente. Alimentada por la rutina diaria de lectura profunda (3
> fuentes/día, orden por rigurosidad, registro en `research/lobo/fuentes_leidas_lobo.md` — regla en
> `CLAUDE.md`). Empezada 2026-08-06.

### 1. Antes de lanzar cualquier producto de seguro nuevo, correr primero el test de selección adversa — no solo el de demanda
Rothschild & Stiglitz (1976) prueban algo más fuerte que "la selección adversa sube el costo": si
los tipos de riesgo no se pueden separar y la distorsión de la auto-selección es demasiado grande,
**puede no existir ningún equilibrio competitivo** — el mercado entero se desarma, no solo se
encarece. Cuando sí existe equilibrio, nunca es un contrato único para todos (pooling): es
siempre un par de contratos donde el riesgo bajo acepta cobertura **incompleta** a cambio de un
precio más bajo, como señal costosa que lo distingue del riesgo alto. **Heurística de decisión:**
frente a cualquier producto nuevo (paramétrico sísmico, microseguro, UBI, cualquier variante de
`lapuerta`), la primera pregunta no es "¿hay demanda insatisfecha?" sino "¿esta estructura de
precio/elegibilidad separa los riesgos, o solo va a atraer al riesgo alto y ahuyentar al bajo?" —
si la respuesta no es clara, el diseño del producto (no el canal, no el mensaje) es el riesgo
central del lanzamiento, antes que cualquier otra variable.
- **Fuente:** F-82 (🟢A, Rothschild & Stiglitz 1976, *Quarterly Journal of Economics* — paper
  fundacional de la economía de la información, ya citado en el ledger para explicar por qué
  ciertos seguros estructuran su cobertura como lo hacen)
- **Leído a fondo:** 2026-08-06 (URL directa del NBER bloqueada con 403 por el proxy del entorno,
  igual que otras fuentes académicas — reconstruido vía múltiples búsquedas dirigidas que
  confirman el resultado central y el mecanismo de separación, no solo el resumen ya citado)

### 2. "Bueno en teoría para quien participa" y "bueno para el sistema/población" son dos preguntas distintas — evaluar ambas, no asumir que la primera implica la segunda
El paper de Direct Primary Care (JABFM 2018) encuentra que el modelo es teóricamente sólido para
mejorar first-contact y longitudinalidad **a nivel de la consulta, para el paciente que ya está
adentro** — pero señala una brecha de evidencia estructural: a nivel de sistema de salud, el
mecanismo de acceso (cuota de membresía) excluye por diseño a los pacientes más vulnerables y
complejos, exactamente los que más se beneficiarían. Nadie ha medido comparativamente a los
excluidos contra los incluidos. **Heurística de decisión:** cualquier modelo de atención
value-based o de frente primario que el Lobo evalúe (farmacia-frente-primario, capitación,
telesalud) debe pasar por dos preguntas separadas, no una: (1) ¿funciona para quien logra
participar? y (2) ¿quién queda afuera por el mecanismo de acceso mismo, y es justo el segmento de
mayor necesidad? Una respuesta positiva a la primera no dice nada sobre la segunda — y el "buen
modelo en teoría" que tiene un filtro de acceso que expulsa al riesgo/necesidad más alta puede ser
simultáneamente exitoso a nivel clínico y regresivo a nivel de sistema.
- **Fuente:** F-107 (🟢A, JABFM 2018, *Direct Primary Care: Applying Theory to Potential Changes
  in Delivery and Outcomes*)
- **Leído a fondo:** 2026-08-06 (mismo bloqueo de URL directa, reconstruido vía búsqueda dirigida
  con el hallazgo textual del propio abstract/resumen del paper)
- **Conexión razonada, no forzada:** aplica directo a tesis 9 (farmacia-frente-primario en Perú) —
  no cambia su confianza (Alta se mantiene, es un ángulo nuevo, no evidencia que la contradiga),
  pero agrega una pregunta de diseño que esa tesis todavía no tenía explícita: ¿el canal de
  farmacia+triage excluye por costo/fricción a alguien, y es el mismo segmento de mayor riesgo que
  ya identifica tesis 9 (OR=29 por dispensación sin receta)?

### 3. En seguros de alto involucramiento (vida, salud, hogar), la unidad real de decisión suele ser el hogar, no el individuo que está frente al asesor
Davis (1976), revisión canónica de decisión de compra en el hogar, documenta que gran parte de la
literatura de marketing sobrestima los modelos de decisión individual y subestima que la compra se
negocia entre cónyuges/familia, con roles que cambian según la etapa de la decisión (quién inicia,
quién busca información, quién decide, quién paga) — no es un rol fijo ni simétrico. **Heurística
de decisión:** cuando el Lobo evalúa un embudo de venta, un guion de manejo de objeciones o
cualquier métrica de conversión en categorías de alto involucramiento (vida individual, salud,
hogar — no tanto SOAT o microseguro de ticket bajo), el modelo mental correcto del "cliente" no es
una persona sola tomando una decisión racional en el punto de venta, es un proceso de decisión de
hogar del que el asesor solo ve una fracción. Una objeción como "lo voy a consultar" no es
necesariamente evasión ni fricción a resolver con más información — puede ser el proceso de
decisión real funcionando como debe. Medir "tasa de cierre en la primera cita" sin dar espacio a
ese proceso puede estar optimizando contra la forma real en que la categoría se decide, no a favor.
- **Fuente:** F-236 (🟢A, Davis, H.L. 1976, *Decision Making Within the Household*, Journal of
  Consumer Research — ya en el ledger, reemplazó a Darley & Latané como fuente de C.6 del Bloque 4
  del Playbook, tesis 18)
- **Leído a fondo:** 2026-08-06 (mismo patrón de bloqueo de URL directa; contenido reconstruido vía
  búsqueda dirigida con las tres preguntas centrales del paper y sus problemas metodológicos
  identificados)
- **Conexión razonada, no forzada:** refuerza desde un ángulo distinto el matiz que tesis 18 ya
  hizo sobre C.6 (objeción "lo consulto con mi pareja" ≠ emergencia con testigos de Darley &
  Latané, es decisión de hogar) — esta lectura profunda confirma que el marco correcto para esa
  objeción tiene 50 años de literatura propia, no es una intuición nueva del Lobo.

### 4. La incomprensión no solo empuja a elegir peor entre opciones pagadas — puede anular por completo el uso de un beneficio que ya es gratuito
La segunda encuesta de F-6 (la misma fuente que ya sostiene tesis 2, ahora leída a fondo más allá
del hallazgo de coaseguro que cita el resumen breve) encuentra algo más específico y más barato de
corregir que "el consumidor no entiende su plan": los asegurados bajo planes con deducible, al
malinterpretar la estructura, **reducen su uso de atención preventiva que ya está cubierta sin
costo de bolsillo bajo el ACA** — no es que la atención preventiva sea cara y la eviten por precio,
es que creen que les van a cobrar y la evitan por error puro. **Heurística de decisión:** cuando un
producto/póliza incluye una prestación gratuita condicionada a una estructura compleja (deducible,
copago, coaseguro), no basta con que esté "técnicamente" cubierta en el contrato — hay que verificar
activamente que el asegurado *sepa* que es gratis, porque el default conductual documentado es
asumir que cuesta y evitarla. A diferencia de tesis 1 (donde "explicar mejor" no cambia conducta de
compra), aquí el objetivo no es vender más — es no perder utilización de algo ya pagado por la
aseguradora, que es una pérdida silenciosa de valor para el cliente y una oportunidad perdida de
mostrar valor del producto. Aplicable directo a cualquier chequeo anual, telemedicina o beneficio
incluido sin costo adicional en un plan de salud.
- **Fuente:** F-6 (🟢A, Loewenstein et al. 2013 — ya citada en tesis 2; este es el hallazgo de la
  segunda encuesta del propio estudio, no cubierto por el resumen de una línea que ya tenía el
  ledger)
- **Leído a fondo:** 2026-08-07 (mismo bloqueo de URL directa vía proxy del entorno para
  sciencedirect.com; reconstruido vía búsqueda dirigida que confirma el mecanismo específico —
  subutilización de preventiva gratuita por malentendido, no por costo real)
- **Conexión razonada, no forzada:** matiza tesis 2 sin cambiar su confianza (sigue Alta) — el
  costo de la incomprensión del coaseguro no es solo "elegir peor", es también "no usar lo que ya
  se pagó", un ángulo que tesis 2 no tenía explícito.

### 5. Antes de aplicar cualquier framework con nombre propio a un proyecto propio, buscar su literatura de "malentendidos/clarificaciones" — casi siempre existe, y documenta fallas ya observadas, no hipotéticas
F-53 (Holtrop et al. 2021), ya usado para estructurar las preguntas de investigación del piloto
farmacia+triage IA (tesis 9), es en sí mismo un caso de estudio de esta heurística: es un paper
publicado 22 años después del RE-AIM original (1999) específicamente para corregir 13 malentendidos
documentados sobre cómo los propios equipos de salud pública lo aplicaban mal en la práctica —
tratar las cinco dimensiones como checklist secuencial obligatorio en vez de guía pragmática, medir
"Maintenance" solo a nivel del paciente individual sin la capa de institucionalización a nivel de la
organización, entre otros. El framework evolucionó a PRISM precisamente porque RE-AIM 1999 no cubría
contexto organizacional/de infraestructura. **Heurística de decisión:** un framework con ~20+ años de
uso real genera su propio corpus de "cómo la gente lo usa mal" — y ese corpus documenta con precisión
los atajos que cualquier equipo nuevo (incluido el propio proyecto aplicando RE-AIM al piloto de
tesis 9) va a tomar por defecto. Antes de aplicar cualquier framework con nombre propio (RE-AIM, pero
el mismo principio aplica a Jobs-to-be-Done, OKRs, Design Thinking, Stage-Gate — este último ya
señalado como vulnerable en tesis 21) al propio trabajo, vale la pena buscar activamente su
literatura de clarificaciones — no solo el paper fundacional — porque ahí está el mapa de errores ya
cometidos por otros, no una lista hipotética.
- **Fuente:** F-53 (🟢A, Holtrop et al. 2021 — ya releído a fondo por la revisión profunda de
  `cronista` el 2026-08-05 desde el ángulo de salud/RE-AIM específico; esta lectura del Lobo es
  independiente y extrae el ángulo de heurística general de framework, no el matiz de contenido de
  salud que ya capturó esa revisión)
- **Leído a fondo:** 2026-08-07 (mismo bloqueo de proxy para pmc.ncbi.nlm.nih.gov; contenido
  reconstruido vía búsqueda dirigida, consistente con el detalle ya registrado en el ledger)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9 ni de tesis 21 — es una
  heurística de proceso propio (cómo evaluar frameworks antes de adoptarlos), no evidencia nueva
  sobre seguros/salud/Perú.

### 6. Antes de poner un incentivo económico contingente sobre una conducta, preguntar si esa conducta ya tiene motivación intrínseca en parte del segmento — el mismo incentivo que activa al desmotivado puede debilitar al que ya lo hacía por convicción propia
La lectura completa de F-230 (ya citada en tesis 19 solo por el marco general de necesidades
psicológicas) trae el hallazgo más operativo de la teoría de la autodeterminación que el resumen no
capturaba: el **efecto de socavamiento** (*undermining effect*, meta-análisis de Deci, Koestner &
Ryan 1999 sobre 128 experimentos controlados) — las recompensas económicas contingentes a una tarea
**reducen la motivación intrínseca** cuando esa tarea ya era genuinamente interesante o valorada por
la persona, y la motivación "autónoma" (identificada/intrínseca) predice mejores resultados
sostenidos que la motivación "controlada" (por recompensa o presión externa). **Heurística de
decisión:** esto conecta directo con tesis 7 (UBI con microincentivo de US$100 sobre conducción
segura) y con el hallazgo de defaults de tesis 6 (Milkman, microincentivo en el momento de recaída):
la evidencia de que el incentivo contingente funciona es real y de campo, pero la propia teoría de la
que se deriva advierte que el mismo pago puede erosionar la motivación de quien ya manejaba con
cuidado por razones propias (proteger a su familia, evitar el riesgo) — si el incentivo se retira
después, ese segundo segmento puede terminar con peor conducta que si nunca se le hubiera ofrecido
pago. No es razón para descartar los incentivos (tesis 7 ya los valida con RCT real) — es razón para
segmentar el diseño: el microincentivo probablemente rinde más en el cliente de baja motivación de
base, mientras que en el que ya es buen riesgo por convicción propia, reconocimiento/feedback sin
pago (que es justo lo que separa el brazo "meta elegida" del brazo "incentivo" en el propio F-23)
puede ser la jugada más segura a largo plazo.
- **Fuente:** F-230 (🟢A, Deci & Ryan 2000 — ya citada en tesis 19 por el marco general de SDT; esta
  lectura profunda añade el efecto de socavamiento, no citado antes en esta opinión)
- **Leído a fondo:** 2026-08-07 (mismo bloqueo de proxy para doi.org; contenido reconstruido vía
  búsqueda dirigida sobre el meta-análisis de 1999 de recompensas contingentes y la distinción
  motivación autónoma/controlada)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 7 ni de tesis 19 — es un matiz
  de diseño (a quién conviene pagar vs. a quién conviene solo dar feedback) que ninguna de las dos
  tesis tenía explícito, marcado como instinto razonado sobre teoría, no como dato de campo peruano.

### 7. Un disclaimer de que una cifra es "referencial" o "arbitraria" no neutraliza su efecto de ancla — solo cambiarla o quitarla lo hace
Lectura profunda de F-220 (Tversky & Kahneman 1974, el experimento original de la rueda de la
fortuna): sujetos vieron girar una rueda de números que sabían manipulada para caer solo en 10 o
65, y aun así su estimación posterior (¿qué % de países africanos hay en la ONU?) se desplazó ~20
puntos porcentuales entre el grupo que vio 10 (mediana 25%) y el que vio 65 (mediana 45%) — el
mecanismo que proponen los autores es ajuste insuficiente desde el ancla, no desconocimiento de que
es arbitraria. **Heurística de decisión:** cualquier mitigación de riesgo de anclaje que dependa de
"aclarar que la cifra es referencial/estimada/no vinculante" (el tipo de disclaimer legal que
Compliance suele pedir) no está probada por esta evidencia — el experimento fundacional muestra el
efecto sobreviviendo intacto pese a que el sujeto ve con sus propios ojos que el número es
aleatorio. La única mitigación que la evidencia sí sostiene es no mostrar el ancla, o reemplazarla
por una de menor magnitud persuasiva — no explicarla. Conecta con tesis 15 (cifra headline como
ancla) y con C.2 del Bloque 4 del Playbook (tesis 18): el disclaimer "sujeto a evaluación" en una
pieza de venta no es, por esta evidencia, una defensa de compliance suficiente contra el efecto de
anclaje que la misma pieza genera — son dos riesgos distintos (regulatorio vs. conductual) que un
mismo texto legal no resuelve los dos a la vez.
- **Fuente:** F-220 (🟢A, Tversky & Kahneman 1974, *Science* — paper fundacional)
- **Leído a fondo:** 2026-08-08 (URL de science.org bloqueada por el proxy del entorno; reconstruido
  vía búsqueda dirigida que confirma el diseño experimental exacto, las medianas de 25%/45% y la
  explicación mecanística de ajuste insuficiente)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 15 ni de tesis 18 (ambas ya
  citan a F-220/F-175) — agrega una heurística de proceso: la mitigación textual/legal del efecto de
  anclaje no tiene respaldo en la fuente fundacional, solo el rediseño de qué ancla se muestra.

### 8. La satisfacción subjetiva y el desempeño objetivo de un sistema conversacional no solo pueden divergir — pueden moverse en direcciones opuestas en el mismo segmento
Lectura profunda de F-148 (Hone & Graham 2000, cuestionario SASSI): en los estudios de validación
del cuestionario, los usuarios de mayor edad necesitaron más tiempo para completar las tareas (peor
desempeño objetivo) pero calificaron el sistema de forma consistentemente más favorable que los
usuarios más jóvenes (mejor satisfacción subjetiva) — la misma variable (edad) empuja las dos
métricas en direcciones opuestas, no solo con distinta magnitud. **Heurística de decisión:** al
evaluar cualquier asistente o agente conversacional (el de Rimac incluido), no basta con separar
métrica objetiva de métrica subjetiva — hay que cruzarlas por segmento, porque un promedio agregado
de satisfacción alta puede estar escondiendo exactamente al segmento (típicamente el de menor
familiaridad digital, más edad) que peor lo está usando en términos de tarea completada con éxito.
Reportar solo NPS/satisfacción sin desagregar por segmento de usuario puede leer como éxito un
producto que sistemáticamente sirve peor a quien más lo necesita.
- **Fuente:** F-148 (🟢A, Hone & Graham 2000, *Natural Language Engineering*, Cambridge)
- **Leído a fondo:** 2026-08-08 (URL de cambridge.org bloqueada por el proxy del entorno;
  reconstruido vía búsqueda dirigida que confirma los 6 factores del cuestionario y el hallazgo de
  divergencia por edad entre tiempo de tarea y calificación subjetiva)
- **Conexión razonada, no forzada:** no cambia la confianza de ningún riesgo ya vigente — profundiza
  el riesgo ya anotado "medir el agente conversacional de IA con la métrica equivocada" con un
  mecanismo concreto de por qué agregar sin segmentar puede ocultar el problema en vez de revelarlo.

### 9. El silencio metodológico (no decir qué perspectiva de costeo o año de precios se usó) es la norma, no la excepción, en la literatura de costeo en salud — y debe leerse como bandera roja, no como neutralidad
Lectura profunda de F-66 (Xu et al. 2020, revisión crítica de micro-costing): el método formal tiene
tres etapas (identificar los recursos usados, medir cada uno con estudios de tiempos/movimientos,
valorizarlos a precio unitario), pero la revisión encuentra que la mayoría de estudios publicados no
las documenta bien — cerca de un tercio no especifica la perspectiva de costeo (¿del sistema de
salud? ¿del paciente? ¿social?), solo 20.5% adopta perspectiva social (la más completa), 32.8% no
especifica el año de precios usado y 44.1% no aclara si ajustó por inflación al combinar costos de
años distintos. **Heurística de decisión:** cuando aparezca cualquier cifra de "costo por atención",
"ahorro por triage" o "costo unitario evitado" (el tipo de número que sostendría el caso de negocio
de farmacia+triage IA de tesis 9, o cualquier cálculo de unit economics de `lapuerta`/proyectos de
salud), la ausencia de perspectiva/año de precios/ajuste por inflación explícitos no es un detalle
de reporting menor — es, según esta revisión, lo que le pasa a más de un tercio de la literatura
publicada, así que un número sin esos tres datos no debe tratarse como comparable o confiable por
default: hay que pedirlos antes de citarlo en un caso de negocio interno.
- **Fuente:** F-66 (🟢A, Xu et al. 2020/2021, *Health Economics Review*)
- **Leído a fondo:** 2026-08-08 (URLs de ncbi.nlm.nih.gov y del PDF alojado en squarespace
  bloqueadas por el proxy del entorno; reconstruido vía búsqueda dirigida que confirma las tres
  etapas y los porcentajes exactos de vacíos de reporting)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9/10 (farmacia+triage IA) —
  agrega un criterio de auditoría específico para cualquier cifra de costo-efectividad que el
  proyecto use en el futuro para dimensionar esa oportunidad, algo que ninguna tesis vigente tenía
  explícito todavía.

### 10. Que un modelo de IA clínica haya pasado el silent trial una vez no es una garantía permanente — es una fotografía de un momento, sin estándar todavía de cuándo repetirlo
Lectura profunda de F-56 (Nature Health, scoping review 2025): el propio review encuentra que **no
existen guías formales** todavía sobre cómo correr una evaluación silenciosa de IA clínica —cribó
literatura de 2015 a 2025, 891 artículos, solo 75 cumplieron criterio de inclusión— pese a que el
mecanismo ya se reconoce como la fase crítica que menos atención recibe frente al desarrollo in
silico del modelo. El caso que cita el review es la evidencia más aguda: un modelo pasó su
validación inicial, pero en un silent trial posterior su AUC **colapsó de 0.90 a 0.50** — no por un
error del modelo en sí, sino por *distribution shift* real (cambió la distribución de edad, la
lateralidad de los riñones obstruidos en la cohorte, y el formato de imagen del equipo). **Heurística
de decisión:** tesis 10 ya trata el silent trial como el gate correcto antes de producción (60-90
días, no saltárselo) — esta lectura agrega el matiz que falta: "pasó el silent trial" no es un
casillero que se marca una vez y queda válido para siempre, es una medición vigente solo mientras la
población/contexto de despliegue no cambie. Si el piloto de farmacia+triage IA (tesis 9/10) cambia de
zona geográfica, de mezcla de síntomas/edad de pacientes, o de dispositivo/formato de captura después
de pasar su silent trial inicial, eso es un disparador para **repetirlo**, no evidencia de que "ya
está validado" — y hoy no hay ni siquiera un estándar de la industria que diga cada cuánto.
- **Fuente:** F-56 (🟢A, Nature Health 2025, scoping review de silent trials para IA médica — ya
  citada en tesis 10 solo por el resumen de una línea del ledger)
- **Leído a fondo:** 2026-08-09 (URL de nature.com bloqueada por el proxy del entorno; reconstruido
  vía búsqueda dirigida que confirma el conteo de artículos cribados/incluidos, la ausencia de guías
  formales, y el caso de colapso de AUC por distribution shift)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 10 (sigue Alta) — agrega un
  criterio de vigencia temporal al gate de silent trial que la tesis no tenía explícito: el gate
  correcto no es solo "correrlo antes de lanzar", es "re-correrlo cuando cambie la población".

### 11. Probar si una intervención funciona y probar si se puede implementar con fidelidad son dos preguntas que conviene correr a la vez desde el día uno del piloto, no en secuencia
Lectura profunda de F-55 (Cully et al./Bauer 2012, protocolo de estudio en *Implementation
Science*): el diseño "híbrido tipo 2" que usa este estudio de terapia cognitivo-conductual breve en
atención primaria no es solo un detalle metodológico — es una de tres variantes con lógica de
negocio distinta (Curran et al. 2012): tipo 1 prioriza probar si la intervención funciona y solo
recolecta implementación como dato secundario; tipo 3 hace lo inverso (foco en la estrategia de
implementación de algo ya probado efectivo); tipo 2 mide las dos cosas **con el mismo peso, en
paralelo, desde el mismo piloto** — en este caso, desenlaces clínicos (depresión, ansiedad,
funcionamiento físico) junto con desenlaces de implementación (adherencia del paciente, adopción y
fidelidad del proveedor) medidos en el mismo protocolo de 320 participantes. **Heurística de
decisión:** el error de secuenciar ("primero probamos si el triage IA funciona clínicamente, después
—en un piloto aparte— vemos si el farmacéutico lo puede operar con fidelidad en la práctica real") es
exactamente lo que un diseño tipo 2 evita — y las 13 "clarificaciones" del propio marco RE-AIM que ya
citó tesis 9 (heurística 5 de esta sección, F-53) documentan que los equipos tienden por defecto a
tratar la implementación como un paso posterior, no simultáneo. Para el piloto de farmacia+triage IA
(tesis 9/10), la jugada de diseño correcta es medir desde el primer día tanto la precisión/seguridad
clínica (tesis 10) como la fidelidad de uso real por el dispensador (¿sigue el protocolo?, ¿deriva
cuando corresponde?, ¿mantiene el hábito documentado de OR=29 de no pedir receta, tesis 9?) en el
mismo estudio, no en dos fases separadas.
- **Fuente:** F-55 (🟢A, Cully/Bauer et al. 2012, *Implementation Science* — ya citada en tesis 9
  solo como "ejemplo aplicado" sin desarrollar el mecanismo del diseño híbrido tipo 2)
- **Leído a fondo:** 2026-08-09 (URLs de ncbi.nlm.nih.gov/pmc.ncbi.nlm.nih.gov bloqueadas por el
  proxy del entorno; reconstruido vía búsqueda dirigida que confirma la taxonomía Curran et al. 2012
  de los tres tipos híbridos y el diseño exacto del estudio de Bauer/Cully, N=320)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9 (sigue Alta) — agrega un
  criterio de diseño de piloto que ni tesis 9 ni tesis 10 tenían explícito: correr efectividad clínica
  e implementación en paralelo desde el inicio, no en fases separadas.

### 12. Un material visual bien diseñado no es por sí solo una "ayuda de decisión" rigurosa — el estándar de la disciplina exige, entre otros, declarar el conflicto de interés de quien la construye
Lectura profunda de F-122 (IPDAS Collaboration, *Evidence Update 2.0*, 2021): el resumen que ya tenía
el ledger ("la calidad visual/estética favorece aceptabilidad y uso") es real —la revisión sistemática
de 105 RCTs sí confirma que las ayudas de decisión mejoran conocimiento, expectativas realistas y
reducen conflicto decisional frente a la atención usual, y que el formato visual influye en
aceptabilidad— pero es solo uno de **11 dominios** que la actualización 2021 define como estándar de
una ayuda de decisión rigurosa: proceso de desarrollo, información balanceada, comunicación de
probabilidades, clarificación de valores, uso de historias personales, guía/coaching de decisión,
**divulgación de conflictos de interés**, alfabetización en salud, base en evidencia científica,
medición de efectividad, e implementación. **Heurística de decisión:** tesis 12 (icon arrays/formato
"3 de 100" mejoran comprensión en baja numeracidad) tiene razón en que la fricción es de comparación,
no de cantidad de opciones — pero un icon array bien diseñado no es, por sí solo, una "ayuda de
decisión" en el sentido que exige la disciplina que mide esto. El dominio más incómodo para cualquier
material que construya un asegurador es el de **divulgación de conflicto de interés**: IPDAS lo trata
como un dominio explícito porque quien financia o construye la ayuda de decisión tiene, casi por
definición, un interés en el resultado — exactamente el caso de cualquier comparador de productos que
Rimac diseñe para su propio catálogo. Si el proyecto alguna vez construye un "comparador" o
"simulador" formal (no solo material publicitario) y quiere poder llamarlo una ayuda de decisión seria
—no solo una pieza de conversión bien diseñada—, el checklist correcto es el de los 11 dominios de
IPDAS, no solo el criterio visual de tesis 12.
- **Fuente:** F-122 (🟢A, IPDAS Collaboration/Stacey & Volk 2021, *Medical Decision Making* — ya
  citada en tesis 12 solo por el hallazgo de calidad visual/aceptabilidad)
- **Leído a fondo:** 2026-08-09 (URL de pmc.ncbi.nlm.nih.gov bloqueada por el proxy del entorno;
  reconstruido vía búsqueda dirigida que confirma los 105 RCTs de la revisión sistemática base y los
  11 dominios/13 revisiones de la actualización 2021)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 12 (sigue Alta) — agrega un
  criterio de rigor más exigente que la tesis no tenía explícito: "material visual estructurado" y
  "ayuda de decisión IPDAS-completa, con conflicto de interés declarado" no son la misma barra.

### 13. La ventana regulatoria/de infraestructura para un canal de salud digital se cierra si no se invierte a la par en la competencia del recurso humano que lo opera
Lectura profunda de F-41 (Rees & Peralta 2024, *Oxford Open Digital Health*, historia de la
telemedicina peruana): el resumen que ya tenía el ledger ("necesidad urgente de un sistema nacional
de telesalud integrado que atienda brechas socioculturales") no decía el mecanismo — el estudio
documenta que Perú ya tenía política y regulación de telesalud preparada antes de la pandemia, lo que
permitió una expansión rápida en 2020, pero los volúmenes de atención remota **crecieron y luego
cayeron** tras el pico pandémico (mismo patrón que ya citó tesis 9 vía F-40/F-41), y el propio
artículo señala como brecha específica no resuelta la **competencia digital/de telesalud del recurso
humano en salud**, no solo la infraestructura o el marco regulatorio. **Heurística de decisión:**
tener la política y la infraestructura listas (lo que ya tenía Perú) es condición necesaria para
escalar rápido cuando llega el evento forzador (pandemia, mandato regulatorio, lanzamiento de
producto) — pero si no se invierte a la par en que el operador humano del canal (médico, farmacéutico,
asesor) sepa usarlo bien, el volumen se retrae cuando termina la urgencia, no se sostiene como cambio
estructural. Aplica directo al piloto de farmacia+triage IA (tesis 9): la infraestructura de delivery
y el PL 08488 no bastan si no hay entrenamiento explícito del dispensador (que ya falla en pedir
receta, OR=29, tesis 9) para operar el nuevo canal.
- **Fuente:** F-41 (🟢A, Rees & Peralta 2024, *Oxford Open Digital Health* — ya citada en tesis 9
  junto con F-40 solo por el hallazgo de "ventana de oportunidad de corto plazo")
- **Leído a fondo:** 2026-08-10 (URLs de ncbi.nlm.nih.gov y ouci.dntb.gov.ua bloqueadas por el proxy
  del entorno; reconstruido vía búsqueda dirigida sobre el resumen de Oxford Academic/PubMed que
  confirma la preparación regulatoria pre-pandemia, el patrón de crecimiento-caída, y la brecha de
  competencias de recurso humano)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9 (sigue Alta) — agrega un
  criterio de ejecución que la tesis no tenía explícito: la ventana de oportunidad no se sostiene con
  solo política+infraestructura, necesita inversión paralela en competencia del operador humano.

### 14. Antes de tratar un salto en una métrica de retención/crecimiento como evidencia de un moat durable, hay que abrir qué línea de producto específica lo generó
Lectura profunda de F-303 (Figma Inc., Form 8-K, resultados Q1 2026): el ledger ya tenía el dato
agregado (revenue +46% YoY, NDR 139%, ~690.000 clientes de pago) con la advertencia de que la
definición de NDR de Figma excluye clientes con churn. Lo que la lectura de hoy añade es el impulsor
específico: la cobertura de la propia earnings call describe el salto de NDR (el más alto en más de
dos años, +3pp vs. Q4) como impulsado en particular por la **monetización de créditos de IA**, no por
expansión pareja de asientos en la base de clientes existente. **Heurística de decisión:** un salto en
una métrica de retención/expansión no es automáticamente evidencia de un negocio estructuralmente más
pegajoso — antes de citarlo como benchmark (p. ej. en cualquier caso de negocio interno que compare a
Rimac con un SaaS de alto NDR), hay que abrir qué línea de producto específica lo generó. Un NDR alto
impulsado por un producto nuevo todavía no maduro (créditos de IA) es una señal más volátil —con
exposición a que ese mismo producto sea el origen de la próxima caída— que un NDR alto sostenido por
expansión ancha de la base ya asentada. Conecta directo con tesis 21 (argumentar por mecanismo, no por
multiplicador) y tesis 25 (exigir el ratio auditado, no la cifra headline, antes de leer cualquier
apuesta como éxito).
- **Fuente:** F-303 (🟢A, filing SEC primario — ya citada en `_nodes/tendencias-diseno-innovacion.md`
  §4.1 solo por la cifra agregada)
- **Leído a fondo:** 2026-08-10 (sec.gov bloqueado por el proxy del entorno, igual que en el registro
  original de `cronista`; reconstruido vía búsqueda dirigida sobre cobertura de la misma earnings call
  —stocktitan, biggo, mlq— que coincide en cifras y añade el detalle del impulsor de IA)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis existente — es un caso
  concreto nuevo que ilustra el principio ya vigente en tesis 21/25 (desconfiar de una cifra headline
  sin abrir su mecanismo), aplicado por primera vez a una métrica de retención de SaaS en vez de a un
  ROI de diseño o un combined ratio de seguros.

### 15. Un efecto "estrella" de la literatura de management casi siempre depende de cómo se midió el desempeño — desconfiar de una correlación cuando el estudio no reporta si usó medición objetiva o autoreportada
Lectura profunda de F-434 (Junni, Sarala, Taras & Tarba 2013, *Academy of Management Perspectives*,
meta-análisis de 66 estudios sobre ambidestreza organizacional): el resumen que ya tenía el ledger
decía que la relación ambidestreza→desempeño "es positiva pero fuertemente moderada por contexto y
elección metodológica", con el paralelo ya trazado a F-239 (design thinking, efecto mediado por
empoderamiento psicológico). La lectura de hoy pone número y mecanismo exacto al moderador
metodológico: el efecto agregado es moderado (r≈0.26), pero es sistemáticamente **más alto cuando el
estudio mide desempeño con una escala percibida/autoreportada por el propio gerente** en vez de con un
indicador objetivo (contable, de mercado), y más alto también cuando se usa una medida "combinada" de
ambidestreza en vez de una medida "balanceada". **Heurística de decisión:** cuando un estudio de
management reporta que un constructo de moda (ambidestreza, design thinking, agilidad, cultura de
innovación) "predice desempeño", el primer chequeo antes de citarlo en un caso de negocio no es solo
buscar el tamaño de efecto — es preguntar **cómo se midió el desempeño**. Un efecto sostenido por
autoreporte del mismo gerente que también reporta cuán "ambidiestra" es su empresa es candidato a
inflarse por el mismo sesgo de deseabilidad/consistencia que un cuestionario de satisfacción de
cliente autoreportado. Refuerza, con un segundo caso independiente, el mismo patrón que ya daba F-239
en tesis 21: el constructo estrella de la literatura de gestión rara vez funciona por el mecanismo
directo que su nombre sugiere.
- **Fuente:** F-434 (🟢A, meta-análisis peer-reviewed — ya citada en
  `_nodes/tendencias-diseno-innovacion.md` §12.1 solo por el paralelo con F-239, sin el detalle del
  moderador de medición)
- **Leído a fondo:** 2026-08-10 (journals.aom.org con acceso restringido en esta sesión; reconstruido
  vía búsqueda dirigida sobre scispace/researchgate/sciencedirect que confirma el tamaño de efecto
  agregado r≈0.26 sobre 66 estudios y el moderador de tipo de medición de desempeño)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 21 (sigue Alta) — agrega un
  segundo caso, de una disciplina de gestión distinta al diseño, del mismo patrón: escrutar el
  instrumento de medición de desempeño antes de aceptar una correlación de management como palanca de
  negocio.

### 16. Dar "elección" entre planes con el mismo subsidio no es neutral — puede detonar una espiral de selección adversa que colapsa el plan generoso en pocos años
Lectura profunda de F-91 (caso Blue Cross/Blue Shield, con el mecanismo mejor documentado en el caso
gemelo de Harvard, Cutler & Reber 1998, citado por la misma literatura): en 1995 Harvard pasó de
subsidiar el costo del seguro de salud a un esquema de "contribución igual" — la universidad pagaba
lo mismo sin importar qué plan eligiera el empleado, y este cubría la diferencia de su bolsillo. El
resultado no fue una simple redistribución de matrícula: a medida que el plan más generoso (PPO) subía
de precio relativo, los empleados más sanos migraban al plan más barato, lo que subía el costo per
cápita del plan generoso (quedaban los de mayor riesgo), lo que forzaba otra subida de precio, lo que
inducía más migración — en 3 años el PPO colapsó por completo dentro del esquema de contribución
igual. La pérdida de bienestar medida fue 2-4% del gasto base, aun cuando la mayor competencia entre
planes bajó las primas generales 5-8%: el ahorro agregado no compensa el colapso del producto que
concentró el riesgo. **Heurística de decisión:** cualquier diseño que le dé al cliente "elección libre"
entre una versión barata/básica y una cara/completa de un mismo seguro, con el mismo subsidio o aporte
fijo del lado de quien paga, no es solo una decisión de UX de catálogo — es un experimento de
selección adversa en marcha. El chequeo previo no es "¿le gusta al cliente tener opciones?" sino "¿qué
le pasa al perfil de riesgo del plan más generoso si los más sanos se van?", antes de lanzar, no
después de ver subir el costo.
- **Fuente:** F-91 (🟢A, *Journal of Health Economics*/*Explorations in Economic History* — caso
  empírico BC/BS; el mecanismo exacto con cifras de bienestar corresponde al caso gemelo de Harvard de
  la misma línea de investigación, Cutler & Reber 1998, NBER)
- **Leído a fondo:** 2026-08-12 (sciencedirect.com y nber.org bloqueados por el proxy de esta sesión —
  mismo bloqueo ya documentado para fuentes académicas; reconstruido vía búsqueda dirigida que
  confirma el mecanismo, el plazo de 3 años y las cifras de bienestar/prima)
- **Conexión razonada, no forzada:** heurística general de diseño de producto de seguros, no
  específica de ninguna tesis vigente — aplica a cualquier evaluación futura de "dar más opciones de
  plan/cobertura" en `lapuerta` o en un producto real de Rimac. No cambia la confianza de ninguna
  tesis existente.

### 17. Auditar qué variable de necesidad real queda AFUERA de una fórmula de asignación/precio, no solo si las que entran son plausibles
Lectura profunda de F-111 (pago por capitación de atención primaria en el NHS, fórmula Carr-Hill): el
"Global Sum" que financia a cada consultorio del NHS se calcula ponderando edad, sexo, morbilidad,
mortalidad, rotación de lista de pacientes, tipo de personal y ruralidad — una fórmula que, vista por
sus componentes, luce técnicamente seria. La crítica más citada y sostenida en el tiempo (incluida en
revisiones posteriores de 2024) no es que algún componente esté mal calibrado, sino que la fórmula
**no ajusta por privación socioeconómica** — y esa omisión, no un error en los pesos existentes,
es la que sistemáticamente subfinancia a los consultorios en zonas más pobres: no solo en el Global
Sum, sino en flujos de ingreso adicionales como el QOF (pago por desempeño), que también penalizan a
esas mismas zonas. **Heurística de decisión:** al evaluar o diseñar cualquier fórmula de asignación,
precio o ajuste de riesgo (capitación de salud, pricing dinámico de telemática/UBI, WTP en
`lapuerta`), el chequeo de rigor no es solo "¿son razonables las variables que incluye?" — es "¿qué
variable de necesidad/riesgo real, conocida y medible, se dejó explícitamente afuera, y a quién
perjudica sistemáticamente esa omisión?". Una fórmula puede pasar todos los chequeos de las variables
que sí tiene y seguir siendo estructuralmente injusta por la que le falta.
- **Fuente:** F-111 (🟢A, *BMC Health Services Research* 2010, estudio observacional)
- **Leído a fondo:** 2026-08-12 (bmchealthservres.biomedcentral.com bloqueado por el proxy de esta
  sesión; reconstruido vía búsqueda dirigida que confirma los componentes de la fórmula y la crítica
  de omisión de privación, sostenida en literatura posterior hasta 2024)
- **Conexión razonada, no forzada:** heurística de auditoría de fórmulas/pricing, transferible a
  cualquier variable de riesgo que `lapuerta` o un producto real de Rimac calcule por reglas — no
  cambia la confianza de ninguna tesis existente, es un chequeo de proceso.

### 18. Antes de invertir en explicar una decisión de IA, preguntar si la tarea es verificable — si no lo es, la explicación no mejora el desempeño complementario humano+IA
Lectura profunda de F-243 (Fok & Weld 2024, *AI Magazine* — ya citada en
`_nodes/tendencias-diseno-innovacion.md` como base teórica de la regla C8, "verificabilidad >
explicabilidad", pero solo con el resumen de una línea hasta hoy): el argumento central no es que las
explicaciones de IA sean inútiles en general, sino que **solo ayudan en la medida en que le permiten al
humano verificar de forma independiente si la recomendación de la IA es correcta** — no en la medida en
que hacen más legible o interpretable el razonamiento interno del modelo, que es el tipo de explicación
que la mayoría de productos construye por default. Los autores revisan evidencia de que, en la mayoría
de contextos de decisión reales, ningún método de explicación logra esa verificación — porque la tarea
misma no la permite (no hay un dato externo con el que el humano pueda contrastar la respuesta en el
momento de decidir), no porque la explicación esté mal diseñada. **Heurística de decisión:** antes de
construir una función de "explicar la recomendación" en el agente conversacional de Rimac, un triage
IA o un configurador de producto, la primera pregunta no es "¿qué tan clara es la explicación?" sino
"¿puede el usuario, en ese momento, verificar de forma independiente si la IA tiene razón?" (ver la
fuente, pedir un segundo dato, comparar contra algo que ya sabe). Si la respuesta es no, invertir en
hacer la explicación más elaborada no genera el efecto que se busca — hay que invertir en construir esa
vía de verificación (o aceptar que la confianza tendrá que ganarse por otro mecanismo, no por
explicabilidad).
- **Fuente:** F-243 (🟢A, *AI Magazine*, teoría + síntesis de evidencia empírica)
- **Leído a fondo:** 2026-08-12 (onlinelibrary.wiley.com y arxiv.org bloqueados por el proxy de esta
  sesión; reconstruido vía búsqueda dirigida sobre semanticscholar/citedrive que confirma la teoría de
  verificabilidad, la distinción con interpretabilidad, y el hallazgo de que la mayoría de tareas no es
  verificable independientemente del método de explicación)
- **Conexión razonada, no forzada:** profundiza directamente la base de tesis 22 (personalización con
  IA puede reducir conversión cuando el dato es sensible; el mecanismo que calibra confianza es
  verificabilidad, no explicabilidad genérica) — no cambia su confianza (sigue Alta), pero ahora el
  Lobo leyó a fondo la fuente que ya sostenía esa distinción, no solo el resumen de una línea.

### 19. La advertencia sobre el propio sesgo de un hallazgo a veces ya está en el paper original — pero vive en el análisis de sensibilidad, no en el titular
Lectura profunda de F-16 (Mertens et al. 2022, PNAS — el meta-análisis fundacional pro-nudge que
tesis 6 ya cuestiona, pero solo vía las cinco fuentes que lo rebaten, F-17 a F-21; el propio F-16
nunca se había leído a fondo): confirma el tamaño exacto (447 tamaños de efecto, 212 estudios,
N=2,148,439, d=0.43 agregado) y agrega dos datos que el resumen de una línea no traía. Primero, el
rango de d individuales va de -0.69 a 3.08 — una dispersión tan amplia que citar "el efecto del
nudge es d=0.43" ya era estadísticamente indefendible como cifra única incluso antes de que llegara
la crítica de Maier (F-17): la heterogeneidad por técnica y dominio no es un matiz posterior, está
en el propio dataset original. Segundo, y más importante: los propios autores corrieron un análisis
de sensibilidad para sesgo de publicación severo y encontraron que el efecto colapsaba a un tamaño
mínimo bajo ese escenario — el mismo resultado que después popularizó la corrección de
Maier/Data Colada como la refutación definitiva ya estaba, en germen, en el propio paper de 2022,
pero enterrado en un análisis secundario, no en el abstract ni en el titular que circuló.
**Heurística de decisión:** antes de citar el hallazgo central de un paper por su cifra de abstract,
vale la pena revisar si el propio estudio ya corrió —y reportó, sin destacar— un análisis de
sensibilidad o robustez que apunta en la dirección contraria; encontrarlo ahí, no en una réplica
posterior, es la señal más barata de que una cifra headline no va a sobrevivir escrutinio.
- **Fuente:** F-16 (🟢A, Mertens et al. 2022, PNAS — ya citada indirectamente en tesis 6 vía F-17-21)
- **Leído a fondo:** 2026-08-13 (pnas.org bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que confirma N=2,148,439, rango de d -0.69 a 3.08, y el análisis de sensibilidad
  de publication bias de los propios autores)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 6 (sigue Alta) — profundiza el
  propio F-16, que hasta hoy solo se conocía por lo que decían las fuentes que lo refutan, nunca
  leído directamente.

### 20. Medir la fidelidad de una IA con otra IA (RAGAS/LLM-as-judge) no es una vara neutral — correlaciona modestamente con el juicio humano y hereda sesgos sistemáticos que promediar más jueces no cancela
Lectura profunda de F-151 (Es et al. 2024, RAGAS — ya citada en el riesgo vigente "medir el agente
conversacional de IA con la métrica equivocada" solo como "el estándar de la industria"): confirma
el mecanismo técnico (faithfulness: un LLM extrae las afirmaciones discretas de la respuesta y
verifica cada una contra el contexto recuperado; answer relevancy: cosine similarity entre preguntas
sintéticas generadas a partir de la respuesta y la pregunta original) pero añade el límite que el
resumen de una línea no capturaba: la validación empírica de qué tan bien estas métricas
automatizadas correlacionan con el juicio humano real da una media armónica de apenas ~0.55 — lejos
de lo que se necesitaría para tratarlas como vara de verdad. La razón de fondo es estructural, no un
defecto de implementación de RAGAS específicamente: usar un LLM para juzgar la fidelidad de otro LLM
(o de sí mismo) hereda los sesgos sistemáticos documentados del "LLM-as-judge" —sesgo de posición,
de verbosidad, de auto-favorecimiento— y ese sesgo no se cancela promediando más jueces del mismo
tipo, porque el sesgo es compartido entre modelos de la misma generación/familia, no aleatorio.
**Heurística de decisión:** si Rimac adopta RAGAS (u otro framework LLM-as-judge) para medir si su
agente conversacional alucina coberturas, el número que arroje debe tratarse como una señal de
monitoreo continuo y barata, nunca como el veredicto final de si el agente es seguro — necesita
triangularse con una muestra de revisión humana real, no reemplazarla, exactamente el mismo
principio que ya advierte el riesgo vigente sobre medir el agente con la métrica equivocada, ahora
aplicado a la métrica que el propio ledger ya proponía como solución.
- **Fuente:** F-151 (🟢A, Es, S. et al. 2024, EACL — ya citada en el riesgo del agente conversacional,
  ahora leída a fondo)
- **Leído a fondo:** 2026-08-13 (aclanthology.org bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que confirma el mecanismo de extracción/verificación de claims y la correlación
  de ~0.55 con juicio humano reportada en literatura posterior de evaluación LLM-as-judge)
- **Conexión razonada, no forzada:** no cambia la confianza de ningún riesgo/tesis vigente — matiza
  directamente el riesgo ya anotado "medir el agente conversacional de IA con la métrica equivocada":
  la solución que el propio ledger cita (RAGAS) tiene su propio techo de confiabilidad, no es una
  vara neutral.

### 21. La interfaz "correcta" no es una apuesta global de plataforma — el mismo estudio puede dar veredictos opuestos por escenario dentro de la misma tarea
Lectura profunda de F-250 (Flohr, Kalinke, Krüger & Wallach 2021, MobileHCI — ya citada en tesis
24/generative UI solo como "contraevidencia a que el chatbot es intrínsecamente mejor"): confirma que
la GUI clásica superó al chatbot en atractivo y satisfacción en el estudio de simulador (n=34, más
dos estudios de expertos previos), pero el resumen de una línea no capturaba el detalle condicional:
la ventaja se invierte específicamente en el escenario de **cambio de plan/interrupción** (el viaje
no sale como estaba previsto) — ahí la intención de uso favorece al chatbot sobre la GUI, con datos
de curva emocional y entrevista respaldando el efecto. En el escenario de "camino feliz" (todo sale
como se planeó) gana la GUI con claridad. **Heurística de decisión:** la pregunta correcta al evaluar
un canal conversacional vs. uno estructurado (para Rimac: el agente conversacional vs. un
flujo/formulario clásico de cotización o reclamo) no es "¿cuál gana en promedio?" — es "¿en qué tipo
específico de momento de la interacción gana cada uno?". La evidencia de este estudio sugiere un
patrón transferible y plausible para seguros: la interfaz estructurada gana en el flujo estándar
(cotizar, contratar, consultar cobertura), pero el canal conversacional puede tener ventaja real
específicamente en el momento de excepción/desvío (algo salió mal, el cliente necesita reencauzar) —
el mismo tipo de momento que ya señala el riesgo vigente sobre reclamos digitales fallidos (tesis 16)
como el punto de mayor fricción. Instinto razonado, no medido en seguros: el estudio es de movilidad
autónoma, no de seguros, pero el mecanismo (chatbot gana en desvío, pierde en rutina) es coherente
con lo ya documentado sobre dónde falla lo 100%-digital.
- **Fuente:** F-250 (🟢A, Flohr et al. 2021, MobileHCI — ya citada en tesis 24)
- **Leído a fondo:** 2026-08-13 (dl.acm.org y el preprint de la Universidad de Saarland bloqueados por
  el proxy del entorno; reconstruido vía búsqueda dirigida que confirma el diseño n=34 + 2 estudios de
  expertos, la ventaja de la GUI en atractivo/satisfacción, y la inversión del efecto específicamente
  en el escenario de cambio de plan)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 24 — agrega un matiz
  condicional-por-escenario que tesis 24 no tenía explícito, y conecta con tesis 16 (el reclamo, no
  la venta, es el punto de falla de lo 100%-digital) desde un ángulo de diseño de interfaz nuevo.

### 22. Cuando un cliente "abusa" de un beneficio asegurado, la primera hipótesis de diseño debe ser el precio marginal que percibe — no la mala fe
Lectura profunda de F-89 (Pauly 1968, AER — el "comment" a Arrow 1963 que fundó el campo del riesgo
moral en seguros de salud, citado en el ledger solo como capa teórica de fondo, nunca leído a fondo
hasta hoy): el hallazgo central no es que la gente use más el seguro de lo debido — es que ese uso
extra es una respuesta **racional** a un precio marginal más bajo (lo que el asegurado paga por unidad
de atención cae de p a p×(1-coaseguro)), no un fallo moral ni un síntoma de mala fe. Arrow había
argumentado que el riesgo moral ex post era motivo suficiente para intervención pública; Pauly le
respondió con un contraejemplo numérico donde ese mismo riesgo moral genera una pérdida de bienestar
que puede hacer que asegurar completamente no sea óptimo — Arrow aceptó el punto en su propia réplica
en el mismo número de la revista. **Heurística:** frente a sobreutilización de un beneficio (consultas
médicas, reclamos, uso de un servicio incluido), la primera pregunta de diseño no es "¿cómo detectamos
al que abusa?" sino "¿qué precio marginal —en plata, tiempo o esfuerzo— está viendo el asegurado en
este punto de la póliza?". La palanca que corrige esto es estructura de coaseguro/deducible (cambiar
el precio), no control antifraude (cambiar el castigo) — son intervenciones para causas distintas y
conviene no aplicar la segunda cuando el diagnóstico real es la primera. Conecta con tesis 2 (el
coaseguro como cuello de botella de comprensión): la misma variable de producto que aquí opera como
precio marginal racional es, en la tesis 2, el término que el cliente peor entiende — dos mecanismos
distintos (uno de incentivo, uno de comprensión) actuando sobre la misma palanca de producto, no el
mismo problema con dos nombres.
- **Fuente:** F-89 (🟢A, Pauly 1968, *American Economic Review* — paper fundacional del campo)
- **Leído a fondo:** 2026-08-14 (ldi.upenn.edu accesible; confirmado también contra el resumen de la
  réplica de Arrow en el mismo número)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis — es una heurística de
  diagnóstico (precio vs. mala fe) que matiza cómo leer cualquier futura señal de sobreutilización,
  sin evidencia de campo peruana todavía que la ponga a prueba.

### 23. Un efecto pequeño no contradice "vale la pena intentarlo" cuando el canal cuesta casi cero — son dos preguntas distintas, no una en tensión
Lectura profunda de F-21 (DellaVigna & Linos 2022, *Econometrica* — ya citada como una de las tres
metodologías independientes detrás de tesis 6, pero nunca leída a fondo por este mecanismo de
intuición; la revisión profunda de `cronista` del 2026-07-22 sí la trabajó desde el ángulo de
"por qué murió el efecto promedio"). El dato que el resumen de tesis 6 no explicita: el propio paper
no solo documenta la caída de 8.7pp (papers académicos) a 1.4pp (unidades de gobierno a escala,
126 RCTs, 23 millones de personas) — también nota que casi todos los efectos estimados a escala,
aunque chicos, siguen siendo positivos y estadísticamente significativos, y que la selección
publicación + bajo poder estadístico académico explica ~70% de la brecha (no una diferencia real
laboratorio-vs-mundo, coherente con lo que ya tenía tesis 6 vía Hu et al. y DellaVigna-Linos).
**Heurística que sí es nueva para este ledger:** "el efecto promedio murió" (tesis 6) y "vale la
pena seguir corriendo experimentos de bajo costo" no son afirmaciones en tensión — responden
preguntas distintas. Un nudge que cuesta casi cero implementar (un mensaje de texto, un default,
un recordatorio) puede seguir siendo la apuesta correcta con un efecto de 1-2pp, porque el costo
marginal por experimento es casi cero — la vara correcta no es "¿el efecto es grande como en el
paper?" sino "¿el efecto observado, por chico que sea, justifica el costo casi nulo de la
intervención?". Aplicación directa a la propia tesis 6 (probar primero defaults en salud/finanzas):
el criterio de éxito del primer experimento propio no debería fijarse en replicar el tamaño de
efecto de un paper académico, sino en confirmar que el efecto a escala real es positivo y
significativo, que ya es suficiente para justificar el canal si el costo de correrlo es bajo.
- **Fuente:** F-21 (🟢A, DellaVigna & Linos 2022, *Econometrica*, 126 RCTs administrativos, 23M
  personas — ya citada en tesis 6)
- **Leído a fondo:** 2026-08-14 (onlinelibrary.wiley.com y el PDF del autor bloqueados por el proxy
  del entorno; reconstruido vía búsqueda dirigida que confirma el diseño, las cifras 8.7pp/1.4pp y la
  descomposición ~70% sesgo de publicación)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 6 (sigue Alta) — separa
  explícitamente dos preguntas (tamaño del efecto vs. si vale la pena el experimento) que el
  resumen previo dejaba mezcladas.

### 24. Un aumento de visitas al canal barato puede ser fricción disfrazada de éxito — verificar por qué se movió el volumen, no solo que se movió
Lectura profunda de F-109 (estudio cuasi-experimental China, gatekeeping de atención primaria —
citado en el ledger solo por su cifra agregada: +55.3% en consultas de atención primaria, -23.9% en
visitas hospitalarias, sin aumento significativo del gasto en atención primaria). El detalle que el
resumen de una línea no capturaba: los propios autores leen ese patrón como evidencia de
**inefectividad**, no de éxito — si la atención primaria realmente hubiera absorbido la demanda
desviada del hospital, el gasto en atención primaria debería haber subido con las visitas; que no
subiera (apenas +1.6%, no significativo) sugiere que la caída de visitas/gasto hospitalario se debe
en parte a que los pacientes encontraron **engorroso o difícil obtener el reembolso** en el hospital,
no a que la atención primaria mejoró su capacidad real de resolver el caso. Un estudio cualitativo
sobre el mismo tipo de piloto (bibliografía relacionada, no en el ledger) documenta el mecanismo de
fondo: un esquema de salario por desempeño desincentivaba la motivación clínica en atención primaria,
atrapando el sistema en ciclos que erosionan capacidad, personal y confianza del paciente a la vez.
**Heurística:** cuando una métrica de "volumen redirigido a un canal más barato" mejora (consultas
que migran de hospital a atención primaria, o en el caso de Rimac, de un canal caro a uno digital/de
menor costo), la pregunta que decide si es una victoria real no es "¿subió el volumen del canal
barato?" sino "¿por qué bajó el volumen del canal caro?" — si la caída viene de que el canal caro
se volvió más difícil de usar (fricción), en vez de que el canal barato se volvió genuinamente mejor,
la señal es frágil y puede revertirse o generar resentimiento del cliente en cuanto se note la
fricción. Segunda confirmación independiente, en un país y sector distintos, de la intuición 13
(2026-08-10: la ventana de un canal de salud digital se cierra sin invertir a la par en la
competencia del recurso humano que lo opera) — aquí el mecanismo es salarial/incentivo del proveedor
de atención primaria china, no telesalud peruana, pero el patrón (redirigir volumen sin invertir en
la capacidad real del canal receptor) es el mismo. Aplicación directa a tesis 9: si el modelo
farmacia-frente-primario de Perú mide éxito solo en "consultas atendidas en farmacia" sin verificar
si la caída en el canal formal viene de fricción de acceso (tiempo de espera, costo de traslado) en
vez de mejor resolución en farmacia, corre el mismo riesgo de falso positivo que documenta este caso.
- **Fuente:** F-109 (🟢A, estudio DiD, China, New Rural Cooperative Medical Scheme, 200,685
  afiliados, 17 municipios, 2012-2014)
- **Leído a fondo:** 2026-08-14 (pmc.ncbi.nlm.nih.gov bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida que confirma cifras exactas y la lectura de "inefectividad" de
  los propios autores, más el mecanismo cualitativo de un estudio relacionado sobre el mismo tipo de
  piloto)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9 (sigue Alta en la oportunidad
  de mercado/distribución) — agrega un criterio de verificación explícito (auditar la causa de la
  caída en el canal caro, no solo el alza en el barato) que la tesis no tenía, y refuerza desde un
  país distinto la intuición 13 ya registrada.

### 25. El precio no es la única palanca de selección — el propio diseño de cobertura es un cuarto instrumento, y los aseguradores lo usan para repeler al riesgo caro sin tocar la tarifa
Lectura profunda de F-92 (Geruso & Layton 2017, *Journal of Economic Perspectives* — citado en el
ledger solo como "contrapeso a 'el modelo está roto'", nunca leído a fondo). El paper distingue dos
marcos para pensar la selección: el de **"contrato fijo"** (el más intuitivo — el contrato ya está
definido, y el trabajo de la política pública es ajustar precio: rating comunitario, subsidios/multas,
ajuste de riesgo) y el de **"contrato endógeno"** — la cobertura misma se diseña en respuesta a la
selección. Un asegurador que no puede subir el precio a un diabético (rating comunitario) puede en
cambio angostar la red de endocrinólogos o el formulario de insulina — no para ahorrar costo directo,
sino porque un plan deliberadamente peor en esa dimensión repele selectivamente al riesgo caro sin
tocar la tarifa que ve el regulador. El ajuste de riesgo (la herramienta que la tesis 9/17 asume como
la palanca principal) es siempre imperfecto porque no observa todo lo que el asegurador sí observa vía
el diseño del producto — por eso el paper trata la cobertura reducida en servicios de alto uso por
enfermos crónicos como una **cuarta** palanca de política (junto a rating, subsidios y ajuste de
riesgo: la regulación directa del contrato), no como una falla de implementación de las otras tres.
**Heurística:** al auditar el riesgo de selección adversa de cualquier producto propio (o de un
competidor), no basta con mirar el precio y el ajuste de riesgo declarado — hay que revisar si la
cobertura específica de las condiciones caras (no la lista de beneficios en general) está diseñada más
angosta que el resto del plan, porque ese es el canal indirecto y menos visible por el que un
asegurador selecciona riesgo cuando el precio está regulado.
- **Fuente:** F-92 (🟢A, Geruso, M. & Layton, T.J. 2017, *Journal of Economic Perspectives* 31(4),
  también circula como NBER Working Paper 23876)
- **Leído a fondo:** 2026-08-15 (pmc.ncbi.nlm.nih.gov bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida que confirma el marco "contrato fijo vs. endógeno" y los cuatro
  instrumentos de política — rating comunitario, subsidios/multas, ajuste de riesgo, regulación de
  contrato)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9/17 (siguen Alta) — agrega un
  cuarto instrumento de política que el resumen previo no distinguía, y un criterio de auditoría de
  producto (cobertura angosta como selección disfrazada) transferible a cualquier diseño propio.

### 26. El intervalo de repaso óptimo no es fijo — se encoge, como proporción del tiempo que la retención debe durar, cuanto más lejos está la prueba
Lectura profunda de F-218 (Cepeda et al. 2006, *Psychological Bulletin* — citado en el ledger solo
para respaldar "la práctica espaciada supera a la masiva" en el deck de onboarding de Universidad
Vida, nunca leído a fondo). El meta-análisis (839 comparaciones, 317 experimentos, 184 artículos) no
solo confirma que espaciar gana — encuentra que el intervalo entre sesiones de estudio (ISI) que
maximiza la retención **no es un número fijo**: como proporción del intervalo de retención (RI, el
tiempo hasta la prueba real), el gap óptimo cae de **~20-40% del RI para una prueba a 1 semana** a
solo **~5-10% del RI para una prueba a 1 año**. Es decir, cuanto más lejos está el momento en que el
conocimiento tiene que sobrevivir, proporcionalmente **más cerca**, no más lejos, hay que poner las
sesiones de repaso entre sí. **Heurística:** una recomendación genérica de "usa práctica espaciada" es
incompleta sin fijar primero el horizonte de retención que importa — un programa de onboarding que
necesita sobrevivir hasta la primera venta (semanas) puede espaciar con un gap generoso; un programa
de compliance o de producto que debe sostenerse un año entero necesita sesiones de repaso
proporcionalmente más frecuentes, no el mismo cronograma escalado. Aplicación directa al propio deck
de Universidad Vida (F-218 ya citado ahí): el cronograma de refuerzo debería fijarse según cuánto
tiempo después del onboarding se espera que el asesor use el conocimiento sin apoyo, no copiar un
espaciado estándar.
- **Fuente:** F-218 (🟢A, Cepeda, N.J. et al. 2006, *Psychological Bulletin* 132(3):354-380)
- **Leído a fondo:** 2026-08-15 (augmentingcognition.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida que confirma la función en U invertida ISI/RI y los porcentajes
  20-40%→5-10%)
- **Conexión razonada, no forzada:** no crea tesis nueva (F-218 no sostiene ninguna de las 25 tesis de
  negocio, es evidencia de un proyecto interno específico) — refina el uso ya dado a la fuente con el
  parámetro cuantitativo que el resumen de una línea no traía.

### 27. Que la IA suba el desempeño objetivo no cierra la brecha de autopercepción — y quien más sabe de IA en teoría es quien peor calibra su propio desempeño con ella
Lectura profunda de F-401 (Fernandes et al. 2026, *Computers in Human Behavior* — citado en el ledger
del node de tendencias como la fuente que manda H5 a "parcial", nunca leído a fondo por este
mecanismo). Dos estudios (N=246 y N=452, el segundo réplica interna del primero): con asistencia de
IA en razonamiento lógico, el desempeño objetivo sube ~3 puntos sobre la norma poblacional, pero la
autoestimación sube ~4 puntos — la brecha percepción-realidad existe pero es modesta (~1 punto),
bastante por debajo de lo que el node esperaba. El hallazgo que el resumen de una línea del ledger no
capturaba: el clásico efecto Dunning-Kruger (los de peor desempeño se sobreestiman más) **desaparece**
con el uso de IA — la asistencia nivela el desempeño real de todos, pero sin corregir la
sobreestimación de nadie. Y el dato más contraintuitivo de los dos estudios: **mayor alfabetización en
IA correlaciona con menor precisión metacognitiva** — quien más sabe técnicamente de cómo funciona un
modelo no es quien mejor calibra su propio desempeño usándolo, es peor. **Heurística:** un programa de
alfabetización en IA (para asesores usando el agente conversacional, o para el equipo evaluando el
triage IA de tesis 10) no entrena por sí solo la calibración de cuándo confiar o no en la
recomendación del modelo — son dos habilidades distintas, y este hallazgo sugiere que pueden moverse
en direcciones opuestas. Cualquier piloto que combine capacitación técnica en IA con una decisión de
alto riesgo (aprobar un reclamo, confiar un triage) debería medir la calibración por separado, no
asumir que sube junto con el conocimiento técnico.
- **Fuente:** F-401 (🟢A, Fernandes, D. et al. 2026, *Computers in Human Behavior* 175:108779 — Study
  1 N=246, Study 2/réplica N=452)
- **Leído a fondo:** 2026-08-15 (sciencedirect.com con URL de journal genérica en el ledger, no de
  artículo — reconstruido vía búsqueda dirigida que ubicó el artículo exacto, incluyendo el dato de
  Study 1 (N=246) que el ledger no distinguía del N=452 de la réplica)
- **Conexión razonada, no forzada:** no cambia el estado de H5 en `_nodes/tendencias-diseno-innovacion.md`
  (sigue "parcial", el propio node ya lo registró) — agrega el hallazgo de alfabetización↔calibración
  inversa, ausente del resumen previo, con aplicación directa a tesis 10 (gate de triage IA) y al
  riesgo ya vigente sobre el agente conversacional de Rimac.

### 28. Un modelo de clasificación que fuerza "una persona = un bucket" por eje subcompensa sistemáticamente a quien combina rasgos — el arreglo es de arquitectura, no de mejor calibración dentro del bucket
Oskam, van Kleef & van Vliet (2023) analizan el modelo holandés de ajuste de riesgo (risk
equalization) para seguros de salud: el sistema clasifica a cada persona en un solo
Diagnosis-based Cost Group (DCG) por capa (primaria y secundaria), aunque tenga múltiples
condiciones a la vez. Esa camisa de fuerza de "una etiqueta por capa" produce heterogeneidad
interna dentro de cada DCG (diagnósticos distintos agrupados bajo una sola etiqueta) y, en
promedio, **subcompensa a la población con multimorbilidad** — exactamente los pacientes de
mayor costo real, el segmento que el modelo más necesita tarificar bien. Los autores prueban
un método que permite clasificar a la persona en múltiples DCGs simultáneamente
(multi-qualification), usando los 209 grupos de diagnóstico como variables explicativas
separadas en vez de forzar una sola etiqueta por persona. **Heurística de decisión:** cuando
el Lobo evalúe cualquier modelo de segmentación, tarificación o ajuste de riesgo — `lapuerta`
incluido — la pregunta de diagnóstico no es solo "¿la fórmula usa las variables correctas?"
(intuición 17) sino "¿la arquitectura del modelo permite que una persona pertenezca a más de
una categoría relevante a la vez, o fuerza una sola etiqueta por eje?". Si fuerza una sola
etiqueta, el sesgo sistemático contra quien combina rasgos no se corrige recalibrando los
coeficientes dentro de cada bucket — hay que rediseñar la arquitectura de clasificación misma.
- **Fuente:** F-97 (🟢A, Oskam, M.; van Kleef, R.C.; van Vliet, R.C.J.A. 2023, *International
  Journal of Health Care Finance and Economics* — dataset de 17M de holandeses con seguro
  básico más submuestra de 1,3M con datos de morbilidad de médicos de cabecera)
- **Leído a fondo:** 2026-08-16 (pmc.ncbi.nlm.nih.gov bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida — EconPapers y PubMed confirman el mecanismo de "una
  etiqueta por capa" y el drawback explícito de heterogeneidad interna que citan los autores)
- **Conexión razonada, no forzada:** amplía la intuición 17 (F-111) desde un ángulo distinto —
  no es solo qué variable de necesidad real queda afuera de la fórmula, es si el axioma de
  "una etiqueta por eje" es en sí mismo la fuente del sesgo. Transferible a auditar la
  arquitectura (no solo las variables) de cualquier extensión futura de `lapuerta`.

### 29. Que la tasa de divulgación suba en pasos sucesivos de un formulario no prueba que la confianza subió — puede ser puro foot-in-the-door operando sobre la conducta mientras la actitud no se mueve
Lectura profunda de F-143 (ya citada en tesis 13 solo por su resumen de una línea). Fleming,
Edwards, Bayliss & Seger (2023, *Journal of Cybersecurity*) corren dos estudios —uno de
laboratorio, uno online como réplica— pidiendo datos personales reales de forma repetida: la
divulgación aumenta en la solicitud posterior, y la preocupación de privacidad medida **no
cambia**. Los autores encuadran el mecanismo explícitamente como *foot-in-the-door* (un pedido
pequeño facilita uno mayor) y lo proponen como explicación de la paradoja de la privacidad. Su
recomendación práctica concreta —ausente del resumen breve que ya sostiene tesis 13— es que
**advertir a la persona de antemano** ("forewarning") sobre el patrón de solicitudes repetidas
es la palanca que sí reduce el efecto. **Heurística de decisión:** cuando el Lobo o el equipo
midan el éxito de un flujo de divulgación progresiva de datos (tesis 13,
`disposicion_compartir_datos_pricing` de `lapuerta`, cualquier onboarding de telemática/UBI)
por la tasa de campos completados paso a paso, esa métrica de conducta **no es evidencia de
que la confianza o la comodidad real con compartir datos mejoró** — puede ser el mismo
mecanismo de cumplimiento incremental que documenta este paper, operando sin que la actitud
subyacente se mueva. Medir actitud (encuesta) y conducta (tasa de completado) por separado, no
una como proxy de la otra; y si el diseño ya usa pasos progresivos a propósito, la
contramedida ética documentada (advertir del patrón) es la palanca a considerar para
consentimiento genuinamente informado, no solo alto en conversión.
- **Fuente:** F-143 (🟢A, Fleming, D.; Edwards, M.; Bayliss, J.; Seger, C. 2023, *Journal of
  Cybersecurity* 9(1):tyad005 — ya citada en tesis 13)
- **Leído a fondo:** 2026-08-16 (academic.oup.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida, incluyendo la cobertura del propio centro CREATe y el
  research portal de la University of East Anglia)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 13 (sigue Alta) — agrega
  el nombre explícito del mecanismo (foot-in-the-door) y la contramedida de forewarning,
  ausentes del resumen de una línea que la tesis ya citaba.

### 30. La tasa base de fracaso de un producto nuevo es alta y sistemática, no aleatoria — antes de escribir un post-mortem a medida, revisar primero los dos factores estructurales que ya la predicen: categoría de alta rotación y marca matriz débil
Victory, Nenycz-Thiel & Dawes (2021, *Marketing Letters*) miden fracaso de producto no con
encuesta de percepción sino con datos de panel de consumo real: **83.719 SKUs nuevos en 31
categorías de consumo masivo en EE.UU. (2002-2009)**. Un **25% de los SKUs nuevos deja de
venderse al año 1; ~40% a los 2 años**. Y el fracaso no es parejo: es sistemáticamente más
probable en categorías de **mayor revenue/rotación** (más competidas) y en SKUs lanzados por
**marcas matriz de menor participación de mercado**. **Heurística de decisión:** antes de
evaluar por qué un producto nuevo (de Rimac o de cualquier cliente que el Lobo asesore)
fracasó, la primera pregunta no es "¿qué hicimos mal en el mensaje/canal/precio?" — es si el
producto ya estaba en el cuadrante de riesgo estructural conocido: categoría grande y
competida más marca matriz sin fuerza suficiente para sostenerlo. Si la respuesta es sí, gran
parte del "fracaso" ya estaba predicho por la tasa base (1 de cada 4 al año, no una excepción)
y por dos factores medibles **antes** del lanzamiento, no por un error específico de ejecución
que amerite un rediseño completo. Aplicación directa antes de cualquier lanzamiento propio
(producto paramétrico, microseguro, canal nuevo de `lapuerta`): calcular la tasa base esperada
de la categoría y evaluar la fuerza relativa de la marca matriz ANTES de lanzar, como filtro de
priorización — no solo después, como excusa.
- **Fuente:** F-432 (🟢A, Victory, K.; Nenycz-Thiel, M.; Dawes, J. et al. 2021, *Marketing
  Letters* 32 — datos observacionales de mercado real, ya citado en
  `_nodes/tendencias-diseno-innovacion.md` §12.2)
- **Leído a fondo:** 2026-08-16 (link.springer.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida — ProQuest y ResearchGate confirman la n de 83.719 SKU,
  las tasas 25%/40% y los dos moderadores de categoría y fuerza de marca)
- **Conexión razonada, no forzada:** no crea tesis nueva (F-432 no sostiene ninguna de las 25
  tesis de negocio del Lobo, es evidencia del node de diseño/innovación) — pero la tasa base y
  los dos factores predictivos son transferibles a cualquier evaluación de lanzamiento de
  producto que haga el Lobo, incluida la ruta de producto sísmico de tesis 4 y cualquier
  extensión futura de `lapuerta` hacia microseguro/propensión.

### 31. Un metaanálisis con efecto promedio cercano a cero no cierra el debate — verificar si existe una réplica rival que reencuadre el mismo corpus por moderadores antes de citar "no hay efecto" como veredicto final
Scheibehenne, Greifeneder & Todd (2010, F-119 — ya sostiene tesis 12, nunca leído a fondo)
agregan 50 estudios de choice overload y encuentran efecto promedio virtualmente cero — la base
de la tesis 12 ("menos opciones convierte más es folklore de UX"). Lo que el resumen de una
línea no traía: existe una réplica activa y no zanjada del mismo debate. Chernev, Böckenholt &
Goodman (*Journal of Consumer Psychology*, 2015) reanalizan un corpus solapado (99
observaciones, 7.202 participantes) y encuentran que el choice overload **sí** aparece de forma
confiable bajo cuatro condiciones específicas — complejidad del conjunto de opciones, dificultad
de la tarea de decisión, incertidumbre de preferencia del propio decisor, y si la meta es elegir
vs. explorar — y Scheibehenne publicó una réplica formal a esa crítica (el intercambio sigue
activo en la literatura, no hay veredicto único aceptado). **No cambia la confianza de tesis 12**
(el efecto promedio cero sigue siendo el mejor resumen del campo agregado), pero sí acota su
alcance: el catálogo de seguros cae justo en las cuatro condiciones donde el efecto reaparece —
alta complejidad de producto (coaseguro/exclusiones, tesis 2), alta dificultad de tarea para el
segmento de baja educación financiera, e incertidumbre de preferencia genuina sobre cuánto riesgo
cubrir. Heurística transferible: "efecto promedio cero" en un metaanálisis nunca es el final de
la pregunta — preguntar primero si el propio caso de uso cae en el subconjunto de condiciones
donde una réplica rival encontró que el efecto sí existe, antes de usar el metaanálisis original
como licencia para ignorar el riesgo por completo.
- **Fuente:** F-119 (🟢A, Scheibehenne, Greifeneder & Todd 2010, *Journal of Consumer Research*)
- **Leído a fondo:** 2026-08-17 (academic.oup.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida — ResearchGate, Academia.edu y la réplica publicada de
  Scheibehenne a Chernev et al. confirman el debate activo, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 12 (sigue Alta en el efecto
  promedio) — acota su alcance a un subconjunto de condiciones donde el catálogo de seguros
  probablemente cae, sin contradecir la recomendación ya vigente de estructurar la comparación
  en vez de solo podar el catálogo.

### 32. La comisión de un intermediario no es fricción pura — puede financiar una función de mercado (mejor selección de riesgo, más competencia de precio) que un canal directo tendría que replicar de otra forma para no perder esa ventaja
Cummins & Doherty (2006, F-180 — marco teórico central de tesis 16, citado solo por su hallazgo
de "market maker", nunca leído a fondo) dan dos mecanismos concretos que el resumen de una línea
no traía. Primero, evidencia empírica de que tanto la comisión base como la contingente **se
trasladan al asegurado en la prima** — la intermediación no es gratis para el cliente, tiene un
costo real y medible. Segundo, y más importante para el negocio: la comisión contingente (basada
en rentabilidad/persistencia del negocio colocado) **alinea el incentivo del intermediario con
el del asegurador**, lo que le da al asegurador más confianza en la calidad de la selección de
riesgo que trae el bróker — y esa confianza rompe la "maldición del ganador" (winner's curse) y
empuja a los aseguradores a **competir más agresivamente en precio** por ese negocio. Es decir:
la comisión no compra solo distribución/confianza del cliente (el ángulo que ya cubre tesis 16)
— compra una mejor competencia de precio del lado de la oferta, un mecanismo que un canal 100%
digital sin intermediario tendría que replicar con otra herramienta (scoring de riesgo más
verificable, por ejemplo) para no perder esa ventaja competitiva de precio. Heurística
transferible: antes de asumir que quitar al intermediario baja el costo neto para el cliente,
descomponer la comisión en lo que compra — si una parte financia una función de mercado real
(mejor selección de riesgo, más competencia entre aseguradores), removerla sin sustituto puede
subir el precio final aunque desaparezca la línea de comisión visible.
- **Fuente:** F-180 (🟢A, Cummins, J.D. & Doherty, N.A. 2006, *Journal of Risk and Insurance*)
- **Leído a fondo:** 2026-08-17 (onlinelibrary.wiley.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida — JSTOR, IDEAS/RePEc y el resumen del propio paper vía
  Wharton confirman el mecanismo de comisión contingente y winner's curse, no solo el resumen ya
  citado)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 16 (sigue Alta) — agrega un
  segundo mecanismo (competencia de precio vía alineación de incentivos) al ya citado
  (reducción de asimetría de información), ambos del mismo paper fundacional.

### 33. Que la utilidad de un segmento crezca mientras su propio volumen se contrae no es evidencia de demanda sana — verificar si el crecimiento viene de mezcla de producto antes de citarlo como prueba de que el modelo de negocio funciona
El filing SEC de UnitedHealth Q2 2026 (F-198 — evidencia primaria central de tesis 17, citado
solo por su cifra agregada de utilidad, nunca leído a fondo) tiene un matiz que el resumen de una
línea no traía: los "adjusted scripts" de Optum Rx **cayeron** de 414 a 387 millones interanual
(-6,5%), explícitamente por la **contracción de membresía dentro de UnitedHealthcare** — su
propia aseguradora hermana — y de otros clientes. Y sin embargo la utilidad operativa **subió**
de USD 1.400M a USD 1.500M en el mismo trimestre, atribuida por la propia empresa a "adopción de
genéricos especializados y mejoras operativas continuas", no a más volumen. Lectura de negocio
directa para tesis 17: el número que sostiene la tesis (Optum Rx como motor de utilidad real) es
genuino y de fuente primaria, pero su resiliencia no depende de que el libro de asegurados crezca
— depende de mezcla de producto hacia farmacia especializada, un mecanismo más frágil frente a
shocks regulatorios de precio de especialidad (rebates, negociación de precios, presión política
sobre PBMs) que "más miembros asegurados = más utilidad de farmacia". Heurística transferible:
cuando una cifra de utilidad de un segmento se cita como prueba de que "el modelo funciona",
verificar primero si el volumen que la sostiene creció o se contrajo — utilidad que sube sobre
volumen que cae es una señal de mezcla de producto o poder de precio, no de demanda sana, y ese
tipo de crecimiento suele ser más frágil a shocks regulatorios específicos que el crecimiento
impulsado por más clientes.
- **Fuente:** F-198 (🟢A, UnitedHealth Group Inc. 2026, SEC Form 8-K, Q2 2026)
- **Leído a fondo:** 2026-08-17 (sec.gov y businesswire.com bloqueados por el proxy del entorno;
  reconstruido vía búsqueda dirigida — TradingView, StockTitan y 24/7 Wall St. confirman la cifra
  de scripts ajustados y su atribución explícita a mezcla de producto, no solo la cifra agregada
  ya citada)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 17 (sigue Alta en el patrón
  de EE.UU.) — matiza el mecanismo detrás del número: el motor de utilidad de farmacia es más
  resiliente a la pérdida de miembros de lo que sugiere el resumen agregado, pero ese mismo
  mecanismo (mezcla hacia especialidad) es una exposición distinta y no cubierta por la tesis tal
  como está escrita hoy.

### 34. El efecto "pie en la puerta" no necesita continuidad temática entre el pedido chico y el grande — la obligación de ser consistente se generaliza a un pedido no relacionado casi tan bien como a uno relacionado
Freedman & Fraser (1966, F-141 — base citada de la "divulgación progresiva" en tesis 13, nunca
leído más allá del resumen de una línea) corren dos experimentos, no uno. El primero (encuesta
telefónica → inventario de cocina en persona) ya está bien resumido en el ledger. El segundo —el
del cartel de "maneje con cuidado"— es el que aporta el matiz real: cuando el pedido chico previo
era del **mismo tema** (un cartel pequeño de seguridad vial), 76% aceptó el cartel grande dos
semanas después, contra apenas 17% de quien recibió el pedido grande directo, sin pedido chico
previo. Pero cuando el pedido chico era de un **tema no relacionado** (firmar una petición para
mantener bella California), el pedido grande de seguridad vial igual obtuvo 48% de aceptación —
menos que la condición temática, pero casi tres veces el nivel base de 17%. Heurística
transferible: el mecanismo de "pie en la puerta" no depende de que el segundo pedido continúe el
tema del primero — depende de que la persona ya se haya visto a sí misma como alguien que coopera
con quien pide. Eso es una oportunidad de secuenciación (un primer contacto de bajo compromiso en
cualquier tema puede ablandar el terreno para un pedido de datos más sensible después, no solo uno
del mismo formulario) y a la vez el límite ético más incómodo de tesis 13: si el mecanismo
funciona incluso sin relación temática, la línea entre "diseño de onboarding" y "manipulación de
consistencia" no la traza el contenido del pedido, la traza si el cliente entendería, si se lo
explicaran, por qué el segundo pedido llegó después del primero.
- **Fuente:** F-141 (🟢A, Freedman, J.L. & Fraser, S.C. 1966, *Journal of Personality and Social
  Psychology*)
- **Leído a fondo:** 2026-08-18 (bulidomics.com bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida — MIT (curhan.mit.edu), Quizlet y reseñas académicas del Experimento 2
  confirman los porcentajes por condición, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 13 (sigue Alta en el
  mecanismo) — agrega el dato de que el efecto sobrevive incluso sin continuidad temática entre
  pedidos, lo que amplía dónde aplica la advertencia ética ya declarada en esa tesis, no la crea.

### 35. Un incentivo financiero no compra cambio de conducta durable por sí solo — sin plan de mantenimiento explícito, el efecto se apaga en los primeros meses tras retirarlo
Vlaev et al. (2019, F-100 — ya citado en el ledger solo como "contrapeso independiente" a la
evidencia autopublicada de Discovery Vitality, F-99, nunca leído a fondo) da el detalle que el
resumen de una línea no traía: los efectos de un incentivo financiero sobre conducta de salud
tienden a **disiparse dentro de los tres meses posteriores a que se retira el incentivo**, salvo
que la conducta ya se haya vuelto hábito por otra vía. La revisión también precisa las cuatro
condiciones que hacen que un incentivo funcione mejor mientras está activo: que sea sustancial (no
simbólico), inmediato (no diferido), contextualizado al momento de la decisión, y medido con
seguimiento objetivo (no autorreportado). Heurística transferible, directa para cualquier diseño
tipo Vitality/telemática que `lapuerta` o Rimac evalúen: el incentivo no es el producto final, es
el puente hacia un hábito — si el plan de producto no tiene un mecanismo explícito para lo que pasa
cuando el incentivo se retira o se reduce (transición a refuerzo social, a feedback sin premio, a
identidad del usuario como "buen conductor/asegurado"), el caso de negocio que asume "el hábito
persiste" está asumiendo la parte que la evidencia independiente dice que es la que más falla.
Conecta directo con tesis 7 (UBI/telemática): el mecanismo validado ahí es feedback+incentivo, no
solo incentivo — esta fuente explica por qué esa combinación importa y no alcanza con el premio
solo.
- **Fuente:** F-100 (🟢A, Vlaev, I. et al. 2019, *BMC Public Health*, revisión desde economía
  conductual)
- **Leído a fondo:** 2026-08-18 (link.springer.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida — PubMed, ResearchGate y la revisión posterior de 2025 en
  *European Journal of Health Economics* confirman la ventana de disipación de ~3 meses y las
  cuatro condiciones de efectividad, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis vigente (tesis 7 sigue
  Alta en que el producto funciona donde se adopta) — precisa el mecanismo de por qué tesis 7 exige
  feedback+incentivo y no incentivo puro, y da el número concreto (~3 meses) que faltaba para
  diseñar la fase de mantenimiento de cualquier programa de incentivos propio.

### 36. La usabilidad percibida de un chatbot comercial se mide en cinco palancas independientes de la calidad conversacional — dos de ellas (tiempo de respuesta, señal de privacidad) son más baratas de arreglar que "hacer el modelo más inteligente"
Borsci & Schmettow (2024, F-150 — citado en el ledger solo como "la escala más parecida al caso de
uso del agente de Rimac", nunca leído a fondo) re-validan el BUS-11 sobre 3.186 observaciones de 44
chatbots reales y confirman una estructura de cinco subescalas: **Accesibilidad, Calidad del
proceso de interacción, Calidad de la información, Privacidad y seguridad, y Tiempo de
respuesta**. El punto que el resumen de una línea no traía: solo dos de las cinco (calidad del
proceso de interacción y calidad de la información) dependen directamente de qué tan bien
razona/responde el modelo — las otras tres son percepción del usuario sobre variables de producto
que un equipo de ingeniería puede mover sin tocar el modelo conversacional en absoluto. Heurística
transferible para evaluar o mejorar el agente conversacional de Rimac (tema ya vigilado por
intuición 20 sobre RAGAS/LLM-as-judge y por el riesgo de medir mal al agente): si una evaluación de
usabilidad da puntaje bajo, la primera pregunta no debería ser "¿el modelo entiende peor de lo que
creíamos?" — debería ser "¿en cuál de las cinco palancas está el problema?", porque la respuesta
más barata y rápida de ejecutar (latencia de respuesta, señales visibles de manejo seguro de datos)
puede no tener nada que ver con la calidad del modelo que consume la mayor parte del presupuesto de
mejora.
- **Fuente:** F-150 (🟢A, Borsci, S. & Schmettow, M. 2024, *Personal and Ubiquitous Computing*)
- **Leído a fondo:** 2026-08-18 (dl.acm.org bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida — JMIR Human Factors 2026 y ResearchGate confirman los nombres de las cinco
  subescalas y el tamaño de muestra, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis vigente (el agente
  conversacional de Rimac no tiene tesis propia todavía en este documento) — da un marco de
  diagnóstico concreto y citable para cuando el proyecto necesite evaluarlo, con las cinco palancas
  nombradas en vez de "usabilidad" genérica.

### 37. La desconfianza en un asegurador no siempre es un veredicto negativo ya formado — a veces es un vacío de información que todavía no permite juzgar
Estudio holandés (2025, F-334 — citado en el ledger solo por su hallazgo de una línea, "los
consumidores desconfían por conflicto financiero de interés", nunca leído a fondo) sobre el sistema
de competencia gestionada de Países Bajos, con metodología mixta (grupos focales + encuesta), da un
cuadro más matizado que el resumen: la mayoría de consumidores **sí sabe** que el asegurador compra
atención en su nombre y **sí cree** que esa tarea le corresponde, con una confianza "razonable
aunque frágil" en su competencia para comprarla bien — pero no tiene información suficiente para
formarse un juicio real sobre qué tan bien lo hace, y por default asume que el asegurador es una
organización puramente comercial. Heurística transferible: "desconfianza" en un asegurador no es un
solo fenómeno — hay que distinguir entre un veredicto negativo ya formado ("sé lo que hace y no me
gusta") y un vacío informativo ("no tengo con qué juzgar, así que asumo el peor marco por defecto").
Tesis 1 (divulgar mejor no convierte) habla de explicar el *producto*; esta fuente habla de un tipo
de información distinta — mostrar específicamente *cómo* el asegurador negocia/compra en nombre del
cliente — que podría mover una confianza "frágil" de un modo que un glosario de términos no logra,
porque el objetivo no es comprensión de cláusulas sino percepción de de qué lado está el asegurador.
Es hipótesis testeable, no dato peruano confirmado — no forzar como palanca probada.
- **Fuente:** F-334 (🟢A, *Health Economics, Policy and Law*, Cambridge, 2025 — autoría no
  especificada en el resumen del ledger)
- **Leído a fondo:** 2026-08-19 (cambridge.org bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida — resultado indexado por el propio buscador confirma metodología mixta focus
  groups+encuesta y los dos hallazgos centrales, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis vigente — matiza tesis
  1 con una distinción de mecanismo (vacío informativo vs. juicio negativo) que el resumen de una
  línea no traía, aplicable al vacío §4.2 de reactancia por desvío del asegurador que ya cita el
  documento externo del usuario.

### 38. Las ganancias de esperanza de vida se están desacelerando en países de altos ingresos, sobre todo en los más viejos — no extrapolar la tendencia histórica de longevidad como lineal hacia adelante
Callaway, Strozza, Christensen et al. (BMC Public Health 2025, F-87 — citado en el ledger solo como
"mecanismo directo entre vivir más y siniestrarse más", nunca leído a fondo) analizan la Human
Mortality Database y el Global Burden of Disease y encuentran que, aunque la esperanza de vida
sigue subiendo en países de altos ingresos, el **ritmo de mejora se ha desacelerado**,
específicamente en los "oldest-old" (los de mayor edad) — y documentan el mecanismo detrás del
aumento de siniestralidad con la edad: mayor prevalencia de enfermedades crónicas, síndromes
geriátricos y multimorbilidad. Heurística transferible: cualquier supuesto actuarial o de producto
(vida, renta vitalicia, salud de largo plazo) que extrapole "la gente vive cada vez más" como
tendencia lineal indefinida corre el riesgo de sobreestimar el riesgo de longevidad a futuro si esa
desaceleración ya está en curso en el segmento de edad relevante — la pregunta correcta no es solo
"¿la esperanza de vida sube?" sino "¿a qué tasa, y esa tasa se está frenando en el tramo de edad que
me importa pricear?". Sin dato peruano en esta fuente (es de países de altos ingresos), pero es un
chequeo de higiene aplicable antes de fijar cualquier supuesto de mortalidad/longevidad a largo
plazo, y converge con la advertencia ya vigente de la intuición 17 sobre auditar qué variable queda
afuera de una fórmula, aplicada aquí a una tendencia temporal en vez de a una variable estática.
- **Fuente:** F-87 (🟢A, Callaway, J.; Strozza, C.; Christensen, K. et al. 2025, *BMC Public
  Health*, vol. 25, art. 4395)
- **Leído a fondo:** 2026-08-19 (link.springer.com bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida — ResearchGate y la propia indexación de Springer Nature confirman autoría,
  fuentes de datos y el hallazgo de desaceleración en oldest-old, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis vigente (ninguna tesis
  de vida/longevidad tiene número propio todavía en este documento) — deja un chequeo de higiene
  actuarial documentado para cuando el proyecto sí necesite fijar un supuesto de mortalidad/
  longevidad de largo plazo.

### 39. Un beat de ingresos no neutraliza un indicador líder que empeora — cuando ambos divergen y hay una narrativa de disrupción estructural plausible, pesar el indicador líder, no el titular
Accenture reportó Q3 FY26 (F-428 — citado en el ledger solo por el hallazgo negativo de que Song no
se reporta como segmento separado, nunca leído a fondo el resto del caso) con ingresos de USD 18.7B
(+6% interanual) — un "beat" superficial — y aun así cayó ~18-20% en un solo día, su peor caída como
empresa pública, porque (a) recortó su guía de crecimiento a 3-4% (desde 3-5%) y (b) reportó una
caída de 2% en nuevos *bookings* — leído por analistas (Bloomberg Intelligence, TD Cowen recortando
su precio objetivo en más de USD 100) no como una narrativa temporal sino como evidencia de que la
IA generativa ya sustituye trabajo de consultoría facturable por hora. El propio hallazgo del F-428
del ledger completa el cuadro: Accenture no reporta a Song (su unidad creativa/CX, el tipo de
trabajo más fácil de automatizar) como segmento separado en sus filings SEC — la pregunta "¿esa
unidad crece o no?" es estructuralmente no verificable con datos públicos, mismo patrón de opacidad
que el node de innovación ya documentó en Adobe (F-306). Heurística doble: (1) un titular de
ingresos positivo no cierra el caso si el indicador líder (bookings, guía a futuro) se mueve en
sentido contrario — pesar el indicador líder, no el rezagado, cuando divergen; (2) cuando una
empresa de servicios profesionales deja de reportar por separado el segmento que más debería mostrar
sustitución por IA, la opacidad en sí misma es una señal, no un dato neutral que falta. Aplicación
directa: el mismo mecanismo de sustitución de trabajo facturable por hora que golpeó a la
consultoría de mayor prestigio del mundo es la amenaza estructural de largo plazo para cualquier
canal de asesoría humana en seguros — el argumento de tesis 16 ("el asesor no desaparece, se
redistribuye por complejidad") necesita vigilar activamente esta señal en vez de darla por sentada
indefinidamente, sobre todo para el trabajo de asesor más rutinario/facturable por hora, no el de
mayor complejidad de producto.
- **Fuente:** F-428 (🟢A, Accenture plc, filing 8-K/SEC, Q3 FY26, 18-jun-2026)
- **Leído a fondo:** 2026-08-19 (sec.gov bloqueado por proxy 403, ya señalado en el propio ledger;
  reconstruido vía búsqueda dirigida — Investing.com, Motley Fool, Yahoo Finance y cobertura de
  analistas confirman la caída de ~18-20% en un día, el recorte de guía, la caída de bookings y la
  narrativa de sustitución por IA, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 16 (sigue Alta en la dirección
  general) — agrega una señal de vigilancia activa específica (sustitución de trabajo facturable por
  IA en consultoría, con opacidad de reporte del segmento más expuesto) que la tesis, tal como está
  redactada, todavía no cubre explícitamente.

### 40. Al evaluar un agente conversacional, "¿entendió bien lo que dije?" puede pesar más en la satisfacción del usuario que "¿logró la tarea?" — medir ambos por separado, no solo el resultado final
PARADISE (Walker, Litman, Kamm & Abella 1997), el framework fundacional para evaluar diálogo
hablado que el ledger ya citaba como estándar de referencia (sección de escalas del agente
conversacional de Rimac), nunca se había leído a fondo más allá del resumen de una línea. Su
aporte real no es solo "modela satisfacción como éxito menos costo" — es que, al correr la
regresión sobre datos reales de un sistema en producción, el término que más pesó no fue el
éxito de tarea: fue el **reconocimiento correcto** de lo que dijo el usuario (Mean Recognition,
peso .45), por encima del éxito de tarea (.33) y por encima del costo de tiempo transcurrido
(-.14) — juntos explican ~55% de la varianza en satisfacción. **Heurística de decisión:** un
agente que completa la tarea pero que el usuario siente que "no lo entendió" en el camino puede
calificar peor que uno que tardó más pero demostró comprensión — separar en la medición del
agente de Rimac una métrica explícita de "¿el sistema entendió lo que quise decir?" de la métrica
de "¿resolvió mi caso?", en vez de inferir la primera de la segunda. Profundiza, desde un ángulo
distinto, el riesgo ya vigente sobre medir mal al agente conversacional de Rimac (intuición 8, 20,
21, 36): el eje que más mueve la aguja de satisfacción percibida puede no ser el que el equipo
técnico está optimizando.
- **Fuente:** F-147 (🟢A, Walker, Litman, Kamm & Abella 1997, *PARADISE: A Framework for
  Evaluating Spoken Dialogue Agents*, ACL — framework canónico, ya citado en el ledger solo por su
  resumen de una línea)
- **Leído a fondo:** 2026-08-20 (aclanthology.org bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida — incluyendo el paper de seguimiento "The PARADISE Evaluation Framework:
  Issues and Findings" — que confirma los pesos exactos de la regresión, no solo el mecanismo
  general ya citado)

### 41. El daño de una publicidad de precio incompleta o ambigua no se reparte parejo entre la audiencia — se concentra en quien ya desconfía, justo el segmento más caro de recuperar
Romani (2006), estudio experimental italiano sobre publicidad de precio engañosa que ya sostenía
el riesgo regulatorio/reputacional de tesis 15 solo por su resumen de una línea, tipifica ocho
prácticas distintas de comunicación de precio engañosa (desde información directamente falsa
hasta aplicación incompleta o confusa de esquemas de precio complejos — la categoría que más se
parece al caso Vida Ahorro del propio proyecto) y encuentra que la caída en confianza hacia la
fuente y en disposición a comprar **no es uniforme**: es significativamente mayor en
consumidores que ya llegan con sospecha ("suspicious") que en los que no. **Heurística de
decisión:** el costo de un flyer o pieza publicitaria con datos "a confirmar" visibles no se
puede estimar promediando la reacción del público general — hay que pesarlo por el segmento que
ya desconfía, porque es justo ahí donde el daño pega más fuerte. Conecta directamente con tesis 1
(~48% de peruanos desconfía del seguro, causa #1: falta de información) y tesis 15 (cifra %
headline + condición chica + dato "a confirmar" visible): la misma pieza que tesis 15 ya marcaba
como riesgo es, según este mecanismo, más cara precisamente en el segmento que el proyecto más
necesita convertir — no matiza la confianza de tesis 15 (sigue Alta), pero afina por qué el riesgo
no es solo regulatorio sino de conversión concentrada donde más duele.
- **Fuente:** F-176 (🟢A, Romani 2006, *Price misleading advertising: effects on trustworthiness
  toward the source of information and willingness to buy*, Journal of Product & Brand
  Management — ya citado en el ledger solo por su resumen de una línea)
- **Leído a fondo:** 2026-08-20 (researchgate.net bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida contra Emerald Publishing/DeepDyve/Scribd, que confirman la tipología de
  ocho prácticas y el moderador de sospecha, no solo el resumen ya citado)

### 42. La sobreconfianza en una respuesta de IA es una decisión estratégica de costo-beneficio, no un sesgo cognitivo automático — la inversión en explicabilidad rinde solo donde la tarea es difícil
Vasconcelos et al. (2023), ya citado en el node de tendencias-diseño-innovación para la regla C8
(verificabilidad > explicabilidad, intuición 18) solo por su resumen de una línea, corre 5
estudios (N=731) manipulando el costo y el beneficio de escrutinar una explicación de IA en una
tarea de laberinto. Hallazgo central: las explicaciones **sí** reducen la sobreconfianza y suben
la precisión de la decisión, pero **solo en la condición de tarea difícil** — en tareas fáciles o
medias no hay ninguna diferencia frente a mostrar solo la predicción sin explicación. Es decir, la
gente no ignora la explicación por pereza cognitiva generalizada: la ignora cuando el
costo-beneficio de leerla no vale la pena (tarea fácil, poco en juego), y la usa cuando sí vale
(tarea difícil). **Heurística de decisión:** invertir en explicabilidad de forma uniforme en todo
el flujo del agente conversacional o del triage IA es gastar donde no rinde — el retorno de
mostrar "por qué" el sistema recomendó algo se concentra en los momentos objetivamente más
difíciles de la interacción (síntomas atípicos, casos límite de cobertura), no en las respuestas
rutinarias. Profundiza directamente la intuición 18 (verificabilidad de la tarea) con el matiz de
que el *costo* de involucrarse con la explicación, no solo su *verificabilidad*, es la otra mitad
de la ecuación — y da un criterio operacional (dificultad de la tarea) para decidir dónde priorizar
el diseño de explicaciones primero.
- **Fuente:** F-246 (🟢A, Vasconcelos, H. et al. 2023, *Explanations Can Reduce Overreliance on AI
  Systems During Decision-Making*, PACM HCI 7, CSCW1, art. 129, N=731, 5 estudios — ya citado en
  el ledger solo por su resumen de una línea)
- **Leído a fondo:** 2026-08-20 (hci.stanford.edu bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida contra arXiv/ScholarSpace, que confirman el diseño de los 5 estudios y los
  pesos de costo/beneficio manipulados, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis — profundiza el
  mecanismo detrás de la intuición 18 (misma familia de evidencia, ángulo distinto: costo de
  involucrarse, no solo verificabilidad del resultado).

### 43. Un combined ratio rentable auditado no es un estado alcanzado — es una versión de un modelo de riesgo que se sigue reentrenando, combinada con un cambio simultáneo de mezcla de canal hacia menor CAC
F-449 (Root, Inc., ya citado en tesis 25 solo por la cifra de combined ratio 91,4% del Q3 2025) da
el mecanismo detrás del número, no solo el resultado: Root lanzó en el mismo trimestre una versión
nueva de su modelo UBI que la propia gerencia estima ~10% más predictiva, entrenada sobre 36,000
millones de millas acumuladas de datos de manejo — y, en paralelo, el canal de partnerships
(seguro embebido en el punto de venta con socios como Hyundai Capital America) casi triplicó su
volumen interanual y ya representa 44% de las pólizas nuevas, un canal de adquisición
estructuralmente más barato que performance marketing directo. **Heurística de decisión:** cuando
se audite cualquier caso de "insurtech rentable" (el propio ejercicio que tesis 25 les exige a
labs internos como BCP CIX y Pacífico "La Cápsula"), no basta con verificar el combined ratio de
un trimestre — hay que verificar si la rentabilidad viene de una mejora de modelo que sigue
iterando (no de un ajuste de precio único ya agotado) y si coincide con una migración de mezcla de
canal hacia menor costo de adquisición al mismo tiempo; un número bueno sostenido por ambos motores
a la vez es una señal mucho más fuerte que el mismo número sostenido por uno solo.
- **Fuente:** F-449 (🟢A, Root Inc. — filings SEC 10-Q/10-K y shareholder letter Q3 2025, ya citado
  en el ledger y en tesis 25 solo por la cifra agregada de combined ratio)
- **Leído a fondo:** 2026-08-21 (ir.joinroot.com y sec.gov bloqueados por el proxy del entorno,
  mismo patrón ya documentado; reconstruido vía cobertura financiera especializada — StockTitan,
  Motley Fool, Globe and Mail — que confirma el detalle del modelo UBI v10%-más-predictivo y el
  mix de canal, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 25 (Alta, sin cambio) — le da
  el mecanismo causal que la tesis todavía no tenía explícito, y sirve como criterio de auditoría
  operacional para cuando algún lab peruano publique, si alguna vez lo hace, una cifra propia.

### 44. La divulgación pasiva ("explicar mejor") y el consejo digital activo (una herramienta que recomienda) no son el mismo objeto de estudio — uno no mueve la conducta, el otro sí, y por un mecanismo distinto al de informar
F-338 (Bundorf, Polyakova & Tai-Seale 2024, *Management Science*, RCT real en seguro de salud/
recetas, ya citado en el ledger solo por su hallazgo de WTP) separa dos canales por los que un
consejo digital puede cambiar una elección: **aprendizaje** (actualizar lo que el consumidor cree
sobre las características del producto) e **interpretación** (cambiar cuánto pesa cada
característica en su decisión, no solo lo que sabe de ella). El hallazgo más fuerte: el consejo
digital termina **desplazando** el peso que marca/reputación tenía sobre la disposición a pagar del
consumidor — no solo lo informa mejor sobre lo mismo que ya valoraba, le cambia la función de valor
misma. **Heurística de decisión:** esto no contradice la tesis 1 (glosarios/divulgación pasiva no
cambian conducta de compra) — la acota. La diferencia no es "más información vs. menos
información", es **pasivo vs. activo/recomendador**: un glosario deja al usuario decidir qué pesar
y cómo; una herramienta de consejo activa —que ordena, recomienda o resalta— cambia directamente
los pesos con los que el usuario decide, y por eso sí mueve la elección real. Cualquier
"comparador" o asistente de decisión que Rimac construya para `lapuerta` o para el canal digital
propio hereda esta distinción de diseño: un buscador/filtro pasivo no va a mover conducta (tesis
1); un motor que activamente recomienda y reordena sí puede, y con eso hereda también el riesgo
ético/regulatorio ya declarado en tesis 13 (mismo mecanismo que convierte mejor puede leerse como
manipulador si no se declara el criterio de recomendación).
- **Fuente:** F-338 (🟢A, Bundorf, M.K.; Polyakova, M.; Tai-Seale, M. 2024, *Management Science*
  70(11):7617-7643 — RCT real, ya citado en el ledger de un documento externo del usuario solo por
  la cifra de WTP)
- **Leído a fondo:** 2026-08-21 (pubsonline.informs.org de pago; reconstruido vía la versión
  working paper del NBER — "How do Humans Interact with Algorithms?" NBER WP 25976, mismos
  autores/hallazgo — y cobertura secundaria que confirma el mecanismo de dos canales, no solo el
  resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 1 (Alta, sin cambio) — acota
  su alcance: "la divulgación no convierte" aplica a información pasiva, no a herramientas activas
  de recomendación, que son un objeto de diseño distinto con su propio mecanismo y su propio riesgo.

### 45. El efecto de framing (ganancia vs. pérdida) no tiene una magnitud fija que se pueda citar de memoria — se encoge o se invierte según el tiempo disponible para decidir y cuánto está en juego
El paper fundacional de Tversky & Kahneman (1981, ya citado en tesis 18/C.8 solo por su mecanismo
general) tiene una réplica de condiciones límite (Diederich & Wyszynski, *Judgment and Decision
Making* 2018) que mide el mismo "problema de la enfermedad asiática" cruzado con presión de tiempo
y magnitud de la necesidad (cuánta gente está en juego). Tres moderadores estadísticamente
significativos, más allá del frame mismo: (1) bajo **límite de tiempo corto**, el efecto de framing
se debilita en el marco de ganancia (la gente elige menos la opción segura de lo esperado cuando
tiene que decidir rápido); (2) el tamaño de la "necesidad" (cuánta gente afectada) invierte su
efecto según la enfermedad —para leucemia el framing pega más fuerte con necesidad alta, para SIDA
pega más fuerte con necesidad baja—, es decir el mismo frame no produce el mismo tamaño de efecto
en escenarios que a primera vista parecen equivalentes; (3) probabilidades más altas empujan hacia
más toma de riesgo en ambos frames. **Heurística de decisión:** citar "el framing funciona" como
si fuera una palanca de magnitud constante (el riesgo que corre cualquier aplicación directa de
C.5/C.8 del Playbook del Asesor a un guion de venta) es exactamente el mismo error que tesis 6 ya
identificó para el nudging genérico — el efecto promedio esconde variación real por contexto. Antes
de anclar un guion de venta a un frame de ganancia o pérdida, verificar bajo qué condición se va a
usar: una llamada bajo presión de tiempo (cierre rápido de fin de mes) no hereda automáticamente el
mismo tamaño de efecto que una decisión reposada de escritorio, y el "monto en juego" percibido
puede invertir cuál frame conviene más, no solo amplificarlo.
- **Fuente:** F-222 (🟢A, Tversky, A. & Kahneman, D. 1981, *Science* 211(4481) — ya citado en el
  ledger y en tesis 18 solo por su mecanismo general de framing); moderadores vía Diederich, A. &
  Wyszynski, C. (2018, *Journal of Judgment and Decision Making* 13(4), no registrada previamente
  en el ledger — no se suma como F-n nueva por ser hallazgo de contexto sobre una fuente ya citada,
  no evidencia independiente que sostenga una tesis nueva)
- **Leído a fondo:** 2026-08-21 (science.org de pago para el original; ambos reconstruidos vía
  agregadores — MPRA, Academia.edu, journal.sjdm.org de acceso abierto — que confirman el
  experimento del Asian Disease problem y los tres moderadores significativos)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 18 (Alta, sin cambio) — acota
  su alcance operacional: el mecanismo de framing (C.8) es real, pero su tamaño de efecto no es
  constante entre contextos de venta, y asumir que sí lo es repite el error de sobregeneralización
  que tesis 6 ya corrigió para el nudging.

### 46. El estudio fundacional de "choice overload" (las mermeladas) en realidad reporta tres efectos distintos bajo un solo titular — probabilidad de elegir, calidad del resultado y satisfacción no son la misma pregunta
Iyengar & Lepper (2000, *JPSP* 79:995-1006) es el origen citado de la narrativa "menos opciones
venden más" (F-119/F-120 ya documentan que el efecto agregado no replica de forma consistente —
intuición 31 lo acota vía los moderadores de Chernev). Leído completo, el paper en realidad son
tres experimentos empaquetados bajo un solo titular, no uno: (1) el estudio de las mermeladas
(6 vs. 24 sabores en un supermercado real) — 40% de conversión con 6 opciones vs. 3% con 24,
pero mide solo *probabilidad de compra*; (2) un estudio de ensayo universitario opcional (6 vs.
20/30 temas) — 74% de entrega con 6 opciones vs. 60% con más, y además los ensayos del grupo con
menos opciones fueron calificados de **mejor calidad**; (3) un estudio de chocolates con la misma
lógica de satisfacción posterior a la elección. **Heurística de decisión:** cuando un estudio
fundacional y muy citado se resume en una sola línea ("menos opciones convierte más"), verificar
si en realidad empaqueta varios outcomes distintos (¿elegir o no elegir?, ¿qué tan buena es la
elección?, ¿qué tan satisfecho queda?) bajo la misma narrativa — la réplica puede sostenerse en
uno de esos outcomes y fallar en otro, y citar el titular sin desagregar esconde justo esa
posibilidad. Aplicación directa: si `lapuerta` o un piloto propio prueban "menos planes de seguro
convierten mejor", medir por separado tasa de conversión, calidad de la elección (¿el cliente
terminó en el plan que más le convenía?) y satisfacción posterior — son tres apuestas empíricas
distintas, no una.
- **Fuente:** F-121 (🟢A, Iyengar, S. & Lepper, M. 2000, *Journal of Personality and Social
  Psychology* 79:995-1006 — el estudio original de choice overload, ya citado en el ledger solo
  por su resumen de una línea con la salvedad de no-replicación)
- **Leído a fondo:** 2026-08-22 (medium.com bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida contra Columbia Business School, ResearchGate, Quizlet y coberturas
  académicas que confirman los tres experimentos y sus cifras exactas, no solo el resumen del
  primero)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 12 (folklore de UX, Alta) —
  la acota con un matiz metodológico nuevo sobre cómo se mide el efecto, no sobre si existe.

### 47. Que un método con nombre propio muestre resultados reales no prueba que el método sea insustituible — si el efecto está mediado por un mecanismo genérico, cualquier práctica que active ese mismo mecanismo debería funcionar igual
El estudio de Roth, Globocnik, Rau & Neyer (2020, *Creativity and Innovation Management* 29(4),
N=160 en 62 proyectos de innovación con empresas — ya citado en `_nodes/tendencias-diseno-
innovacion.md` §2.1 solo por su hallazgo de mediación) muestra que el efecto de design thinking
sobre el éxito del proyecto está **totalmente mediado** por empoderamiento psicológico — no hay
efecto directo del método una vez que se controla por ese mecanismo. Leído completo, el paper
identifica los cuatro canales exactos de ese empoderamiento: (1) el contacto con usuarios reales
da sentido/motivación intrínseca; (2) resolver problemas complejos con herramientas nuevas da
experiencia de competencia; (3) la autonomía del equipo da sentido de ownership; (4) el proceso
iterativo permite ver impacto propio, lo que refuerza motivación. **Heurística de decisión:**
antes de justificar la adopción exclusiva de un framework con marca (design thinking, un método
de venta con nombre propio, un playbook con IP registrada) por sus resultados medidos, preguntar
si el efecto está mediado por un mecanismo genérico que el framework simplemente entrega mejor que
la alternativa actual — si es así, la decisión de negocio correcta no es "comprar/certificar ese
método específico" sino "diseñar cualquier práctica más barata que entregue el mismo mecanismo"
(contacto con el cliente real, autonomía del equipo, ver impacto rápido). Conecta con la intuición
15 (el efecto "estrella" de management depende de cómo se mide) desde un ángulo distinto: aquí el
riesgo no es la medición, es confundir el vehículo con el motor.
- **Fuente:** F-239 (🟢A, Roth, K.; Globocnik, D.; Rau, C.; Neyer, A.-K. 2020, *Creativity and
  Innovation Management* — ya citado en el ledger y en `_nodes/tendencias-diseno-innovacion.md`
  solo por su resumen de una línea)
- **Leído a fondo:** 2026-08-22 (onlinelibrary.wiley.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida contra ResearchGate y coberturas académicas que detallan los
  cuatro mecanismos de empoderamiento, no solo el resultado de mediación total)
- **Conexión razonada, no forzada:** no crea ni cambia tesis de negocio — matiza cómo evaluar
  cualquier framework con marca antes de comprarlo/adoptarlo para Rimac, sin tocar la confianza de
  tesis 21 (que ya cuestiona las cifras de ROI del diseño, no los mecanismos de mediación).

### 48. Un canal de atención puede puntuar igual o mejor en satisfacción del paciente/padre sin que eso diga nada sobre si el diagnóstico o el resultado clínico también fue igual o mejor
El estudio de Gotthardt, Haynes, Murphy & Marcin (2024, *Telemedicine and e-Health*, datos de UC
Davis Health ago-2020 a feb-2022 — ya citado en un documento externo del usuario solo por la cifra
agregada 94.9% video vs. 92.5% presencial) mide satisfacción de pacientes/padres pediátricos con
el instrumento estandarizado Press Ganey. Leído completo: el instrumento mide **experiencia
percibida con el proveedor** (accesibilidad, evaluación general del proveedor) — no mide precisión
diagnóstica, resultado clínico ni si el episodio requirió una visita presencial de seguimiento.
**Heurística de decisión:** un score de satisfacción tipo Press Ganey/CAHPS que favorece a
telesalud es evidencia real de que el canal se siente bien atendido — no es evidencia de que el
canal diagnosticó igual de bien. Esto no contradice el caso de negocio del canal barato (tesis 23
ya documenta que el steering ahorra costo real), pero sí exige separar, en cualquier gate de éxito
del piloto farmacia+triage IA (tesis 9/10), la métrica de satisfacción de servicio de la métrica de
calidad clínica — son dos instrumentos distintos que pueden moverse en direcciones opuestas, igual
que la intuición 8 ya documentó para agentes conversacionales (satisfacción subjetiva y desempeño
objetivo divergiendo por segmento) y la intuición 40 para PARADISE (reconocimiento pesa más que
éxito de tarea en la satisfacción declarada).
- **Fuente:** F-355 (🟢A, Gotthardt, C.J.; Haynes, S.C.; Murphy, R.K.; Marcin, P. 2024,
  *Telemedicine and e-Health* — ya citado en el ledger solo por la cifra agregada de comparación)
- **Leído a fondo:** 2026-08-22 (journals.sagepub.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida contra PubMed y coberturas académicas que confirman el diseño
  del estudio, la ventana temporal y qué mide exactamente el instrumento Press Ganey)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9/10/23 (todas siguen Alta) —
  agrega un criterio de gate operacional que el piloto de farmacia+triage IA todavía no tenía
  explícito: exigir métrica clínica junto a la de satisfacción, no solo la segunda.

### 49. Un trigger paramétrico más preciso reduce el basis risk, pero no garantiza un contrato más eficiente — depende de si el residuo queda correlacionado con el índice
Louaas & Picard (2026, *The Geneva Risk and Insurance Review*) modelan el seguro paramétrico así:
el vector de parámetros públicamente observable produce un **índice de pérdida** (el valor esperado
condicional de la pérdida real), y el **basis risk** es la diferencia aleatoria entre la pérdida
real y ese índice. El resultado formal del paper, que el resumen de una línea citado en tesis 4 no
capturaba: una estructura de información más precisa (que reduce el *tamaño* del basis risk) **no
garantiza por sí sola** una cobertura más eficiente — depende de si el vector de parámetros y el
basis risk residual quedan **distribuidos independientemente** o no. Cuando el residuo queda
correlacionado con el índice observado, el diseño óptimo del contrato cambia y afinar el trigger
por sí solo no cierra la brecha de eficiencia.
**Heurística de decisión:** antes de vender "trigger más preciso = mejor producto paramétrico",
verificar si el basis risk residual del diseño propuesto es independiente del índice de pérdida —
si no lo es, la ganancia puede requerir rediseñar qué variables entran al índice, no solo medirlas
con más resolución. Transferible más allá de seguros paramétricos: cualquier "métrica proxy"
(screening, score de riesgo, índice de siniestralidad) enfrenta la misma pregunta — reducir el
ruido de la proxy no basta si el error residual está sistemáticamente correlacionado con lo que se
quiere medir, no solo disperso al azar.
- **Fuente:** F-164 (🟢A, Louaas & Picard 2026, *The Geneva Risk and Insurance Review* — ya citado
  en tesis 4 solo por el resumen "diseño óptimo de trigger")
- **Leído a fondo:** 2026-08-23 (arxiv.org y hal.science bloqueados por el proxy del entorno;
  reconstruido vía búsqueda dirigida — SSRN, ResearchGate, IDEAS/RePEc — que confirman el modelo
  formal: índice de pérdida = valor esperado condicional, basis risk = diferencia residual, y la
  condición de independencia como bisagra del resultado)
- **Conexión razonada, no forzada:** no baja la confianza de tesis 4 (sigue Alta en que el
  paramétrico es la jugada de producto correcta) — acota su alcance: la lectura de "cualquier
  trigger más preciso mejora el producto" no está sostenida por F-164 tal como se citaba; el
  criterio correcto es la independencia del residuo, no la precisión bruta del índice.

### 50. Antes de importar un marco teórico canónico para justificar un mecanismo de diseño, verificar si una teoría rival ya lo desplazó en una prueba empírica de cabeza a cabeza
Berger & Calabrese (1975) formulan la Teoría de Reducción de Incertidumbre (URT) con 7 axiomas y 21
teoremas: en interacciones iniciales las personas buscan reducir la incertidumbre sobre la otra
parte mediante estrategias de búsqueda de información (pasiva, activa, interactiva), porque la
incertidumbre genera estrés cognitivo aversivo. Es el marco que sostiene, en el node de material
visual (F-119 a F-127), por qué el material visual importa más en canal virtual que presencial —
sustituye señales no verbales ausentes en el contacto remoto. Leído a fondo: la propia disciplina de
comunicación interpersonal ya sometió URT a una prueba de cabeza a cabeza contra una teoría rival —
Predicted Outcome Value Theory (Sunnafrank, 1986, 1990) — y encontró que los axiomas/teoremas
originales de URT **no se sostienen** cuando se controla por Predicted Outcome Value: las personas
en interacciones iniciales no buscan reducir incertidumbre por sí misma, sino calcular el valor o
recompensa esperada de la relación, y abandonan la interacción cuando ese cálculo sale negativo
incluso con alta incertidumbre remanente.
**Heurística de decisión:** cuando un node importa una teoría canónica (por antigüedad y
peer-review) como marco explicativo de un mecanismo de negocio, buscar explícitamente si existe una
prueba de cabeza a cabeza posterior que la haya desplazado — no basta con que la teoría original sea
"seminal" o esté bien citada. Aplicado aquí: "el material visual reduce incertidumbre en canal
virtual" puede seguir siendo cierto en el resultado (más material visual → más conversión), pero el
mecanismo correcto a optimizar probablemente no es "dar más información para reducir incertidumbre"
sino "señalizar valor/recompensa esperada" — la misma distinción mecanismo-vs-resultado que ya
corrigió tesis 1 (divulgación no es lo mismo que persuasión), ahora aplicable también al material
visual de venta consultiva.
- **Fuente:** F-125 (🟢A, Berger & Calabrese 1975, *Human Communication Research* — ya citado en el
  node de material visual solo como encuadre teórico, sin verificar vigencia)
- **Leído a fondo:** 2026-08-23 (en.wikipedia.org, pressbooks.montgomerycollege.edu y
  onlinelibrary.wiley.com bloqueados por el proxy del entorno; reconstruido vía búsqueda dirigida
  contra iResearchNet, Businesstopia, Communication Theory.org, ERIC y el resumen del propio estudio
  de Sunnafrank 1990 que reporta el resultado del test de cabeza a cabeza)
- **Conexión razonada, no forzada:** ninguna de las 25 tesis cita F-125 por número (vive en el node
  `material-visual-venta-consultiva.md`, no en el corpus de tesis) — el matiz queda registrado como
  heurística transferible a cualquier lectura futura de ese node o de otros que importen un
  framework teórico sin chequear su estado de vigencia empírica.

### 51. El efecto ancla de una cifra headline no golpea parejo a toda la audiencia — se concentra en quien decide bajo presión de tiempo, baja confianza o menos conocimiento
Zong & Guo (2022, *Frontiers in Psychology*, PMC8860899) corren un experimento donde sujetos
juzgan/estiman precios de un producto tras experimentarlo, bajo condiciones de ancla externa
(alta/baja) e interna, midiendo el efecto con un índice de anclaje (AI) y un índice de sesgo medio.
Confirman el efecto ancla base (ya citado en tesis 15 por su resumen), pero el hallazgo que ese
resumen de una línea no capturaba: el efecto **no es uniforme** — presión de tiempo y nivel de
autoconfianza del consumidor lo modulan, y bajo condición de ancla externa, género, personalidad,
conocimiento y habilidad también influyen de forma significativa.
**Heurística de decisión:** cuando una pieza de venta usa una cifra headline como ancla (el caso
"170%"/"200%" de tesis 15), el riesgo regulatorio y el efecto persuasivo no se distribuyen parejo en
la audiencia — se concentran en el segmento que decide con más presión de tiempo, menos confianza en
su propio juicio y menos conocimiento del producto. Es la misma lógica de concentración que ya
aplicó la intuición 41 (el daño de una publicidad de precio ambigua se concentra en quien ya
desconfía): aquí el eje de concentración es tiempo/confianza/conocimiento, no confianza previa en el
asegurador. Para cualquier pieza con cifra ancla, el segmento más vulnerable al efecto — y más
expuesto si Indecopi audita el material — es el que decide rápido y sabe menos: exactamente el
segmento que un canal de venta consultiva bien diseñado debería proteger primero, no el que más
fácil convierte.
- **Fuente:** F-175 (🟢A, Zong & Guo 2022, *Frontiers in Psychology*/PMC — ya citado en tesis 15
  solo por el resumen del efecto base)
- **Leído a fondo:** 2026-08-23 (ncbi.nlm.nih.gov y frontiersin.org bloqueados por el proxy del
  entorno; reconstruido vía búsqueda dirigida contra ResearchGate, PhilPapers y el registro del
  propio estudio en Frontiers que confirman el diseño experimental — ancla externa alta/baja e
  interna, índice de anclaje AI — y los moderadores exactos: tiempo, autoconfianza, género,
  personalidad, conocimiento, habilidad)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 15 (sigue con el mismo tope que
  ya tenía) — añade el criterio de segmentación de riesgo/efecto que la tesis todavía no tenía
  explícito.

### 52. Un efecto nulo de divulgación que es parejo entre segmentos (no concentrado en ninguno) es él mismo diagnóstico: descarta "hace falta segmentar mejor" como arreglo
F-9 (Adams, Hunt, Palmer & Zaliauskas 2021, RCT de campo N≈124,000 en 5 depositarios del Reino
Unido) ya sostenía tesis 1 solo por el resultado agregado y el mecanismo de creencias pesimistas
(revisión profunda de `cronista`, 2026-07-21). La lectura a fondo del Lobo agrega un dato que ese
resumen no traía: el fracaso de la divulgación es prácticamente uniforme por edad y por saldo —solo
evidencia débil de heterogeneidad individual— incluso en el brazo de tratamiento más fuerte, donde
un producto alternativo del **mismo** proveedor dominaba estrictamente al producto actual del
consumidor.
**Heurística de decisión:** cuando un experimento de divulgación/comunicación falla parejo en todos
los segmentos observables, la corrección correcta no es "afinar el targeting" (edad, saldo, perfil)
— es intervenir sobre la creencia previa, no sobre el formato o el destinatario. Aplica directo a
cualquier propuesta de "glosario para millennials" o "explicador para NSE C/D" en el proyecto: si el
fracaso de tesis 1 es de naturaleza pareja como en F-9, personalizar el mensaje por segmento hereda
el mismo techo bajo, no lo levanta.
- **Fuente:** F-9 (🟢A, Adams, Hunt, Palmer & Zaliauskas 2021, *Journal of Financial Economics* — ya
  citada en tesis 1, con revisión profunda de `cronista` el 2026-07-21 sobre el mecanismo; esta es
  la primera lectura a fondo del propio Lobo)
- **Leído a fondo:** 2026-08-24 (sciencedirect.com, nber.org y web.mit.edu bloqueados por el proxy
  del entorno; reconstruido vía búsqueda dirigida — NBER WP 25718, resumen de J-PAL, EconPapers —
  que confirman el diseño de brazos múltiples, incluyendo el brazo con dominancia estricta del
  producto alternativo, y la uniformidad del efecto nulo por edad/saldo)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 1 (sigue Alta) — añade el
  criterio operacional de por qué "mejorar el formato/segmentación de la divulgación" no es la
  palanca correcta, con un detalle de uniformidad que la revisión profunda de `cronista` no había
  registrado.

### 53. Un sistema de triaje/gatekeeping puede fallar en dos direcciones simétricas (sobre-cautela costosa, sobre-confianza peligrosa) — medir solo el ahorro de costo esconde la segunda
F-329 (examiner design, línea de asesoría de enfermería de la VA) ya sostenía la brecha empírica del
vacío §4.2 del documento externo del usuario solo por la cifra agregada de ahorro (-US$404 vs. ED,
-US$247 vs. atención primaria a 28 días). La lectura a fondo agrega el marco del propio estudio: la
identificación causal explota la variación cuasi-aleatoria **entre enfermeras** (asignación a la
siguiente disponible), precisamente porque unas triajean demasiado defensivamente (sobre-refieren a
emergencias, encareciendo el sistema) y otras demasiado optimistamente (sub-refieren, retrasando
atención crítica) — el diseño existe para separar ambos tipos de error, no solo para medir el ahorro
promedio.
**Heurística de decisión:** cualquier evaluación de un triage con IA (farmacia+IA, tesis 10) que
reporte solo "cuánto costo evita" sin reportar también la tasa del error simétrico (cuántos casos que
debían escalar no escalaron) está midiendo la mitad del riesgo real. El criterio de éxito correcto
necesita las dos colas, no una sola cifra de ahorro — el mismo error que tesis 10 ya identificó en
Babylon (falta de separación seguridad vs. coincidencia exacta) reaparece aquí en otra variable:
ahorro de costo vs. tasa de sub-triage peligroso son ejes distintos, y el segundo es el que decide si
el producto es seguro, no solo si es rentable.
- **Fuente:** F-329 (🟢A, examiner design, *Journal of Health Economics* — autoría no confirmada por
  bloqueo del PDF, ya citada en documento externo del usuario solo por la cifra agregada)
- **Leído a fondo:** 2026-08-24 (sciencedirect.com bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida que confirma el diseño de examiner/asignación cuasi-aleatoria y el marco de
  error simétrico entre enfermeras defensivas y optimistas)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 10 (sigue Alta) — refuerza con
  evidencia de otro dominio (triaje humano, no IA) el mismo principio de gate de aprobación que tesis
  10 ya exige para el piloto farmacia+IA: medir el error de sub-triage por separado, no solo el
  ahorro.

### 54. Existe un instrumento validado y corto (11 ítems, <10 min) para medir confianza en un asegurador por sus cuatro componentes — no hace falta inventar una pregunta de encuesta ad hoc
F-335 (HITS, Zheng et al. 2002) ya estaba citada como "pista empírica" en el documento externo del
usuario solo por sus cuatro dimensiones (fidelidad, competencia, honestidad, confidencialidad). La
lectura a fondo agrega el dato operacional que el resumen no traía: la escala final tiene 11 ítems
autoadministrados, toma menos de 10 minutos, y fue validada dos veces —muestra nacional aleatoria
(n=410) y muestra regional de una HMO (n=1,152)— con confiabilidad alta (alfa 0.91-0.95 según versión
larga/corta). Confirma también el vínculo conductual: menor confianza se asocia a mayor probabilidad
de decir que cambiaría de plan, no solo a una actitud declarada.
**Heurística de decisión:** cuando el proyecto necesite medir "confianza en el asegurador" (tesis 1,
`glosario-seguro-salud-peru.md`, o cualquier encuesta a usuarios sintéticos/reales de `lapuerta`),
usar o adaptar HITS en vez de una pregunta única tipo "¿confía en su aseguradora? sí/no" — el
instrumento ya viene validado en las cuatro dimensiones que separan por qué alguien desconfía (¿no
cree que cuiden su interés? ¿no cree que sean competentes? ¿cree que mienten? ¿teme el mal uso de sus
datos?), lo cual es información accionable de producto que un solo ítem agregado no da.
- **Fuente:** F-335 (🟢A, Zheng, Hall, Dugan, Kidd & Levine 2002, *Health Services Research* — ya
  citada solo por sus cuatro componentes)
- **Leído a fondo:** 2026-08-24 (pmc.ncbi.nlm.nih.gov bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida que confirma la escala final de 11 ítems, las dos muestras de
  validación y el vínculo con intención de cambio de plan)
- **Conexión razonada, no forzada:** ninguna de las 25 tesis cita F-335 por número — el matiz queda
  registrado como herramienta operacional transferible a cualquier medición futura de "confianza" en
  el proyecto, sin forzar una tesis de negocio nueva.

### 55. Un estudio correlacional de "diseño causa mejor desempeño" merece menos descuento cuando la comparación ya está hecha dentro de la misma industria — no cruzándolas
F-237 (Hertenstein, Platt & Veryzer 2005) ya estaba citada en el node de diseño solo como "evidencia
base del vínculo diseño→desempeño de firma", con la advertencia genérica de que es correlacional y
puede sufrir halo (la variable independiente es percepción experta). La lectura a fondo agrega el
detalle metodológico que el resumen corto no traía: el panel de 138 expertos en diseño industrial no
comparó firmas de industrias distintas entre sí — clasificó "alto" vs. "bajo" diseño efectivo DENTRO
de cada una de las nueve industrias manufactureras estudiadas, y solo entonces comparó desempeño
financiero (ROA, ROS, crecimiento de ventas) entre los dos grupos de cada industria. Eso neutraliza
de entrada el confusor más obvio de cualquier comparación cruda entre sectores (viento de cola
sectorial, ciclo de commodity, intensidad de capital) antes de llegar al dato.
**Heurística de decisión:** antes de descontar un hallazgo "solo por ser correlacional", verificar si
el diseño de la comparación ya controló el confusor más evidente (aquí, la industria). Cuando ya lo
hizo, el descuento de confianza debe ser menor que el que aplicaría el mismo lector a una comparación
cruda sin ese control — "correlacional" no es una etiqueta binaria de calidad; hay grados según qué ya
viene controlado por el propio diseño del estudio, y confundir ambos lleva a descartar evidencia que
en realidad ya hizo parte del trabajo de descarte de confusores por uno.
- **Fuente:** F-237 (🟢A, Hertenstein, Platt & Veryzer 2005, *Journal of Product Innovation
  Management* — ya citada en el node de diseño solo como evidencia base del vínculo diseño→desempeño)
- **Leído a fondo:** 2026-08-25 (onlinelibrary.wiley.com bloqueado por el proxy del entorno;
  reconstruido vía ResearchGate y cobertura académica que confirma el panel de 138 expertos, las
  nueve industrias y la comparación intra-industria)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 21 (sigue Alta) — matiza el
  criterio con el que debe leerse una de las piezas de evidencia base que la sostiene: el estudio
  fundacional del vínculo diseño→negocio merece menos descuento del que su etiqueta genérica de
  "correlacional" sugiere a primera lectura.

### 56. Un efecto directo y un efecto moderador sobre el mismo resultado no se leen igual — el segundo solo se cobra si la otra variable ya está presente en cantidad
F-238 ya estaba citada en el node de diseño como "la mejor evidencia disponible del vínculo
diseño→negocio" y como sustento de la fila 🟢 de la escala de madurez de evidencia, con el resumen
genérico de "efecto directo + efecto moderador". La lectura a fondo (vía cobertura académica y
ResearchGate, dado el bloqueo del DOI) agrega el mecanismo: sobre un panel GLS de 1,659 firmas
públicas de EE.UU. (1980-2015), usando patentes de diseño+utilidad como proxy objetivo de "capacidad
de diseño-ingeniería" (no percepción de expertos, a diferencia de F-237), el estudio encuentra que esa
capacidad (a) mejora el desempeño financiero de forma directa, y (b) por separado, amplifica cuánto
retorno financiero produce la actividad de innovación de la firma — dos efectos que se acumulan de
forma distinta, no un solo coeficiente que se pueda citar como "el diseño vale X%".
**Heurística de decisión:** al leer que una capacidad "X mejora el desempeño Y y además amplifica el
retorno de la actividad Z", separar las dos preguntas antes de decidir si invertir en X: (1) ¿cuánto
vale el efecto directo por sí solo? y (2) ¿cuánta actividad Z ya existe en la organización para que el
efecto moderador tenga algo que amplificar? Invertir en capacidad de diseño rinde poco en una
organización que casi no innova, y mucho en una que ya invierte fuerte en I+D sin capturar retorno
completo — el diagnóstico correcto no es "¿vale la pena el diseño?" sino "¿cuánta innovación tenemos
ya para que el diseño amplifique?".
- **Fuente:** F-238 (🟢A, autoría no verificada por bloqueo de acceso, revista *Innovation:
  Organization & Management* 2025 — ya citada en el node de diseño como "la mejor evidencia
  disponible" y sustento de la escala de madurez §5)
- **Leído a fondo:** 2026-08-25 (tandfonline.com bloqueado por el proxy del entorno; reconstruido vía
  cobertura académica y ResearchGate que confirma la muestra de 1,659 firmas, el proxy de patentes
  1980-2015 y la distinción entre efecto directo y efecto moderador)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 21 (sigue Alta) — agrega el
  mecanismo preciso (efecto directo vs. moderador condicionado a innovación ya existente) que el
  resumen corto del node no distinguía, útil si el proyecto necesita argumentar el ROI de diseño ante
  una organización que ya invierte en I+D frente a una que no.

### 57. Cuando el contrato de un intermediario paga más cuanto más deniega, la pregunta de auditoría correcta no es "¿es imparcial?" sino "¿qué palanca operativa tiene para mover su propio resultado sin que el cliente lo note?"
F-349 (investigación ProPublica/Capitol Forum sobre EviCore) ya estaba citada en un documento externo
del usuario solo por la narrativa general de conflicto de interés en el steering algorítmico
(refuerzo de tesis 23). La lectura a fondo agrega el mecanismo operativo exacto: EviCore (de propiedad
de Cigna/Evernorth) gestiona autorizaciones previas para más de 100 aseguradoras que cubren ~100
millones de personas (incluyendo UnitedHealthcare, Aetna y BCBS), con contratos que en algunos casos
pagan MÁS cuanto mayor es el ahorro logrado por denegación — un incentivo económico directo, no un
efecto secundario. Ex-empleados declararon a ProPublica que la empresa ajusta el algoritmo interno
("the dial") específicamente cuando no está generando "suficiente ahorro" para justificar su valor
ante el cliente asegurador — sin que el asegurador lo sepa. En Arkansas (2021), la tasa de denegación
de autorizaciones llegó a 20%, casi el triple de la tasa normal en Medicare Advantage.
**Heurística de decisión:** frente a cualquier intermediario algorítmico (de triaje, de precio, de
aprobación) cuyo contrato con el principal esté atado a una métrica que el intermediario mismo
controla y reporta, la auditoría correcta no pregunta "¿el intermediario actúa de buena fe?" sino
"¿qué parámetro interno tiene autoridad para mover sin que el principal se entere, y qué tan seguido
lo mueve?" — la garantía de imparcialidad no puede depender de la ética declarada del vendor cuando su
propio modelo de ingresos premia mover ese parámetro en una sola dirección. Aplica directo al gate de
gobernanza que tesis 10 ya exige para cualquier sistema de triaje/aprobación con IA: el gate debe
auditar quién tiene el "dial" y con qué frecuencia se toca, no solo la tasa de precisión clínica
declarada.
- **Fuente:** F-349 (🟢A, ProPublica/Capitol Forum 2023-2024 — ya citada en documento externo del
  usuario solo por la narrativa general de conflicto de interés que refuerza tesis 23)
- **Leído a fondo:** 2026-08-25 (vía búsqueda dirigida — cobertura directa de ProPublica y
  reproducciones especializadas en salud, ya que el ledger no registraba una URL directa al reportaje)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 10 ni 23 (siguen su nivel Alta
  vigente) — agrega a tesis 10 un criterio de auditoría concreto (quién controla el "dial" del
  algoritmo y con qué frecuencia se ajusta) que su gate de validación clínica no cubría todavía, y a
  tesis 23 un ejemplo documentado con evidencia dura de que el steering algorítmico en salud sí tiene
  incentivo financiero directo detrás, no solo riesgo reputacional percibido.

### 58. Para validar la seguridad de un triage automatizado, el muestreo de casos reales no basta — hay que inyectar a propósito los casos raros/agudos que ese muestreo casi nunca va a capturar
F-42 (los resultados de la validación de Omaolo — 97.6% seguro, 53.7% de coincidencia exacta con
enfermería sobre 877 evaluaciones reales) ya sostenía buena parte de tesis 10. F-63 es el protocolo
metodológico *detrás* de esos números, no otro dataset: describe cómo Finlandia diseñó la validación
clínica de Omaolo (dispositivo médico certificado, marcado CE clase IIa, construido sobre el motor de
soporte de decisión clínica Duodecim/EBMEDS) como un estudio mixto (cuantitativo + cualitativo). El
detalle que el resumen de una línea no traía: el protocolo complementa los casos reales de atención
primaria con **viñetas clínicas construidas a propósito** para los escenarios raros y agudos que un
muestreo real, por más grande que sea, casi nunca va a capturar en la ventana de la validación —
cada viñeta prueba un nivel de triage distinto con un caso estandarizado. Es decir: el 97.6% de
seguridad de F-42 no midió *solo* lo que llegó por la puerta durante el estudio; lo blindó contra el
sesgo de que "no vimos ningún caso agudo mal triado" solo signifique que la muestra fue chica, no que
el sistema sea seguro con ellos.
**Heurística de decisión:** al diseñar (o exigir) la validación de cualquier sistema de triage
automatizado —salud, seguros, soporte al cliente—, no aceptar como prueba de seguridad solo la tasa
de acierto sobre el flujo real de casos: la cola de eventos raros y de alto costo es, por definición,
la que menos aparece en cualquier ventana de muestreo real, y es la que más importa. Exigir que el
protocolo incluya un set construido a propósito de casos raros/límite, no solo una muestra pasiva más
grande. Aplica directo al gate de aprobación del piloto farmacia+IA que tesis 9 y 10 ya describen: el
criterio de "correr en silent trial 60-90 días" (tesis 10) mide bien el flujo real, pero necesita este
complemento de viñetas para no dejar un punto ciego en los casos agudos poco frecuentes.
- **Fuente:** F-63 (🟢A, protocolo de validación mixto peer-reviewed, JMIR Research Protocols 2023 —
  ya citada en `research/_nodes/modelo-salud-ia-farmacias-peru.md` como plantilla de diseño de
  validación clínica)
- **Leído a fondo:** 2026-08-26 (ncbi.nlm.nih.gov y researchprotocols.org bloqueados por el proxy del
  entorno; reconstruido vía cobertura de búsqueda dirigida que confirma el diseño mixto, el estatus de
  dispositivo médico certificado del symptom-checker y el rol específico de las viñetas clínicas para
  cubrir casos raros/agudos)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 10 (sigue Alta) — precisa el
  *cómo* detrás del contraejemplo positivo (F-42) que la sostiene, y agrega a tesis 9/10 un requisito
  concreto de diseño de validación (viñetas para la cola rara) que el node de salud puede exigir al
  evaluar cualquier proveedor de triage IA para el piloto farmacia+IA.

### 59. La misma pieza creativa puede estar moviendo la métrica equivocada — informativo y emocional no compiten por el mismo objetivo, y el ganador cambia con el tier de precio del producto
F-178 ya estaba citada para matizar la elección entre imagen aspiracional (emocional) y bullets de
beneficios (informativo) en material de venta: "ambos cumplen función distinta, no hay que elegir
uno". La lectura a fondo (Guitart & Stremersch 2021, +2,000 comerciales de TV de 144 modelos de auto
a lo largo de 4 años) precisa que la función distinta no es solo "informar vs. emocionar" en
abstracto — es una interacción con el tier de precio del producto, cruzada con el objetivo de negocio:
subir el contenido **emocional** aumenta la **búsqueda online**, pero subir el contenido
**informativo** no mueve la búsqueda. Y en ventas incrementales, el contenido informativo rinde más en
productos de precio/calidad **bajos**, mientras el emocional rinde más en productos de precio/calidad
**altos**. Un anunciante de producto caro que optimiza su creatividad para "generar más búsqueda"
(típicamente contenido emocional) puede estar, sin darse cuenta, dejando sobre la mesa ventas
incrementales que el contenido informativo sí habría capturado — y viceversa para un producto barato.
**Heurística de decisión:** antes de elegir la mezcla informativo/emocional de cualquier pieza (flyer,
video, landing), primero fijar cuál es el objetivo real de esa pieza específica —¿generar
consideración/búsqueda o cerrar venta directa?— y solo después decidir la mezcla según el tier de
precio del producto que se está vendiendo. Tratar "informativo vs. emocional" como una sola decisión
de estilo, sin separar objetivo de búsqueda vs. objetivo de venta, arriesga optimizar la pieza para la
métrica que no es la que el negocio necesita en esa etapa del funnel.
- **Fuente:** F-178 (🟢A, peer-reviewed, *Journal of Marketing Research* 2021 — ya citada vía
  `/trinidad` 2026-07-21 sobre material visual de venta consultiva)
- **Leído a fondo:** 2026-08-26 (journals.sagepub.com bloqueado por el proxy del entorno;
  reconstruido vía cobertura académica — JSTOR, Erasmus University Rotterdam, Semantic Scholar — que
  confirma el diseño (2,000+ comerciales, 144 modelos, 4 años), la asimetría por tier de precio en
  ventas incrementales y que solo el contenido emocional, no el informativo, mueve la búsqueda online)
- **Conexión razonada, no forzada:** no cambia la confianza de la conexión ya registrada en el node de
  material visual de venta consultiva — la precisa: la mezcla informativo/emocional recomendada debe
  condicionarse al tier de precio del producto de seguro (p. ej. SOAT/microseguro barato vs. vida/salud
  premium) y al objetivo de la pieza (consideración vs. cierre), no aplicarse igual a todo el catálogo.

### 60. Una palanca de precio/tiering para "reordenar" a dónde va el paciente/cliente solo muerde en el momento de elegir por primera vez — no cuando ya existe una relación establecida
F-340 ya estaba citada solo por el resultado agregado: inscribirse en un plan con red por niveles
redujo el gasto médico ajustado en 5% (Massachusetts, 2008-12), con reducciones similares en
ambulatorio y en radiología ambulatoria. La lectura a fondo agrega el límite del mecanismo que el
resumen agregado no mostraba: literatura relacionada de los mismos autores/tema (Sinaiko & Rosenthal)
encuentra que el tiering de proveedores por precio **solo es efectivo para dirigir a pacientes nuevos
que todavía no tienen una relación establecida con un médico** — no rompe relaciones ya existentes, y
el efecto de "castigar" a proveedores mal rankeados con menor market share se concentra
desproporcionadamente en pacientes nuevos, más viejos/enfermos o de ciertos perfiles demográficos, no
se reparte parejo. El 5% de ahorro agregado de F-340, entonces, probablemente no viene de que todo el
padrón se reacomodó hacia proveedores baratos — viene de que el flujo de inscripciones/derivaciones
*nuevas* sí respondió al incentivo de precio, mientras el resto de la base siguió como estaba.
**Heurística de decisión:** al diseñar cualquier palanca de precio/tiering para dirigir a un cliente
hacia un proveedor, canal o producto más eficiente (farmacia vs. consulta presencial, asesor digital
vs. presencial, plan A vs. B), no proyectar el ahorro esperado sobre toda la base de clientes actuales
— proyectarlo sobre el flujo de decisiones *nuevas* (altas, primera consulta, renovación con cambio de
plan), que es donde la palanca realmente opera. Si el objetivo de negocio requiere mover también a
quien ya tiene una relación establecida, el tiering de precio por sí solo no alcanza; hace falta una
palanca adicional dirigida específicamente a esa relación existente.
- **Fuente:** F-340 (🟢A, peer-reviewed/cuasi-experimental, *Health Affairs* 2017 — ya citada en
  documento externo del usuario sobre steering de proveedor/tier)
- **Leído a fondo:** 2026-08-26 (healthaffairs.org y commonwealthfund.org bloqueados por el proxy del
  entorno; reconstruido vía cobertura del mismo hallazgo — PubMed, Commonwealth Fund — y vía literatura
  relacionada de los mismos autores sobre los límites del tiering en pacientes con relación médica ya
  establecida)
- **Conexión razonada, no forzada:** no cambia la confianza de la conexión ya registrada (steering de
  proveedor/tier) — acota su alcance: el ahorro de 5% de F-340 debe leerse como efecto sobre el flujo
  de decisiones nuevas, no como una reasignación general de la base, matiz útil si el proyecto llega a
  diseñar una palanca de tiering/derivación (farmacia-frente-primario, tesis 9) esperando que reordene
  también relaciones de atención ya existentes.

### 61. La importancia de un atributo no dice dónde invertir — el desempeño actual sí: separar ambas antes de priorizar un rediseño de canal digital
F-154 ya estaba citado solo como "metodológicamente más sofisticado que un cuestionario simple". La
lectura a fondo (árbol de decisión + random forest + XGBoost, R² hasta ~95% con los métodos de
ensamble, sobre un modelo de aceptación de chatbot de aseguradora con cuatro predictores: expectativa
de desempeño, expectativa de esfuerzo, influencia social y confianza) agrega el hallazgo operacional
real: el Importance-Performance Map Analysis (IPMA) no pregunta solo "¿qué predictor importa más?" —
cruza importancia con desempeño actual, y el resultado es que lo urgente de mejorar en este estudio no
es la utilidad percibida del chatbot (expectativa de desempeño, que ya rinde bien), sino influencia
social, confianza y expectativa de esfuerzo — los tres atributos más relacionales/blandos, no
funcionales.
**Heurística de decisión:** antes de invertir en rediseñar cualquier canal digital (chatbot, app,
cotizador), medir importancia Y desempeño de cada atributo por separado — no solo cuál correlaciona más
con la intención de uso. El atributo más importante puede ya estar rindiendo bien (no necesita
inversión); el que peor rinde puede no ser el más importante (baja prioridad). El cuadrante que sí
justifica inversión es importancia-alta + desempeño-bajo, y en este estudio de seguros ese cuadrante lo
ocupan confianza e influencia social, no la utilidad percibida del bot.
- **Fuente:** F-154 (🟢A, peer-reviewed, MDPI *Electronics* 2025)
- **Leído a fondo:** 2026-08-27 (mdpi.com bloqueado por el proxy del entorno; reconstruido vía
  ResearchGate y búsqueda dirigida sobre IPMA aplicado a chatbots de seguros, que confirma la
  metodología de los tres modelos ML, el R² por método y los tres atributos priorizados por el
  cuadrante importancia-alta/desempeño-bajo)
- **Conexión razonada, no forzada:** no hay tesis numerada de chatbot puro todavía — conecta con tesis
  9/10/23 (canal digital, farmacia+triage IA, steering hacia canal barato) y con el Playbook del Asesor
  (tesis 18): si el proyecto invierte en un chatbot/asistente de seguros, el criterio de dónde poner el
  presupuesto de mejora debería ser este cuadrante IPMA, no una encuesta de satisfacción general.

### 62. El ahorro de un modelo de atención primaria alternativo depende de si cambia el incentivo del proveedor, no del canal de acceso
F-108 ya estaba citado solo por la cifra agregada (ahorro asociado a menos visitas a emergencias/
hospitalizaciones). La lectura a fondo (Tecco, Rahim, Lalwani & Palakodeti 2024, *JGIM*) precisa el
mecanismo: Direct Primary Care reemplaza el pago por transacción (fee-for-service) por una membresía
fija mensual (USD 50-150) — lo que cambia el incentivo del médico de "maximizar el número de consultas
cortas" a "resolver bien en la consulta para evitar una derivación cara aguas abajo". Las visitas duran
30-60 minutos (vs. 12-15 en atención primaria tradicional fee-for-service), y el ahorro reportado en
beneficiarios de Medicare (hasta ~USD 25,000/año) viene de menos admisiones hospitalarias y menos
visitas a emergencias, no de una consulta más barata.
**Heurística de decisión:** al evaluar cualquier modelo de atención primaria alternativo (farmacia+
triage IA, telemedicina, membresía de salud) por su potencial de ahorro, la pregunta correcta no es
"¿es más barato el punto de contacto?" sino "¿cambia el incentivo estructural de quien atiende?". Un
canal más barato de acceso (chat, IA) que sigue pagado por volumen de derivación no hereda
automáticamente el ahorro que reporta un modelo que cambió el incentivo de fondo (membresía fija) — son
mecanismos distintos aunque ambos se llamen "atención primaria alternativa".
- **Fuente:** F-108 (🟢A, peer-reviewed, *Journal of General Internal Medicine*/Springer 2024)
- **Leído a fondo:** 2026-08-27 (link.springer.com y pubmed.ncbi.nlm.nih.gov bloqueados por el proxy
  del entorno; reconstruido vía cobertura de PubMed/ResearchGate/Concierge Medicine Today que confirma
  autoría, cifra de ahorro y el mecanismo de cambio de incentivo vía membresía fija)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 10 (sigue Alta) ni 17 (utilidad
  real en farmacia/PBM) — agrega un criterio de diseño concreto para cualquier propuesta de atención
  primaria alternativa del proyecto: exigir que el modelo de pago al proveedor cambie de transaccional a
  capitado/membresía antes de proyectar sobre un canal propio el ahorro que reporta un modelo como DPC.

### 63. La claridad no siempre es la palanca correcta — cuando el objetivo de negocio es que el cliente escrutine antes de decidir, la fricción deliberada hace lo que la simplicidad no puede
F-225 ya estaba citado como el origen académico de "facilidad cognitiva" que sostiene el Principio 1
(Claridad y simplicidad) del Playbook del Asesor — información fácil de procesar se percibe como más
verdadera y confiable. La lectura a fondo (Alter & Oppenheimer 2009, revisión integradora que unifica
fluidez conceptual, perceptual y lingüística) confirma esa base, pero el trabajo relacionado de los
mismos autores (Alter, Oppenheimer, Epley & Eyre 2007, "Overcoming Intuition") agrega el reverso
exacto: cuando se introduce dificultad metacognitiva deliberada —una fuente borrosa, letra difícil de
leer, una pausa— la persona activa procesamiento analítico (Sistema 2) y se apoya menos en heurísticas
y atajos de juicio. La réplica posterior (Thompson et al.) matiza que esto produce procesamiento *más
profundo*, no necesariamente *más acertado* — la disfluencia no garantiza mejor decisión, solo más
escrutinio.
**Heurística de decisión:** "más simple siempre convierte mejor" no es universal — depende de si el
objetivo de la pieza es que el cliente decida rápido (ahí la fluidez ayuda) o que se detenga a
verificar antes de comprometerse (ahí la fricción deliberada es la herramienta correcta, no la
claridad). Esto conecta con tesis 1 (la divulgación no cambia la conducta) desde un ángulo nuevo: si
divulgar más claro no sube la calidad de la decisión, puede ser porque la claridad reduce el escrutinio
en vez de aumentarlo — el mecanismo que sí activa revisión crítica es la dificultad, no la facilidad.
Para cualquier momento donde el negocio necesita proteger al consumidor (confirmar que entendió el
coaseguro, dar tiempo antes de firmar una póliza de vida), la palanca correcta es fricción intencional,
no un explicador más simple.
- **Fuente:** F-225 (🟢A, revisión integradora peer-reviewed, *Personality and Social Psychology
  Review* 2009)
- **Leído a fondo:** 2026-08-27 (doi.org y journals.sagepub.com bloqueados por el proxy del entorno;
  reconstruido vía ResearchGate, Semantic Scholar y la literatura relacionada de los mismos autores
  sobre disfluencia y razonamiento analítico —Alter, Oppenheimer, Epley & Eyre 2007— que confirma el
  mecanismo de reversión y su límite: más procesamiento, no necesariamente más precisión)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 1 (sigue Alta) ni del Principio 1
  del Playbook (tesis 18) — les agrega un límite de alcance que ninguna de las dos tenía registrado: la
  fluidez ayuda a convertir, pero el objetivo opuesto (proteger al cliente de una decisión apresurada)
  necesita el mecanismo contrario, no una versión "más simple" del mismo principio.

### 64. Un promedio estable en el tiempo no es evidencia de solidez si nadie separó los casos fáciles de los difíciles — puede estar promediando un extremo que mejora con un extremo que nunca lo hace
F-43 ya estaba citado en tesis 10 por el patrón de que la precisión colapsa a 24.2% en enfermedades poco
comunes y 14.5% en presentaciones atípicas. La lectura a fondo confirma el mecanismo formal: los propios
autores (Harada, Sakamoto, Sugimoto & Shimizu, *JMIR Formative Research* 2024) reportan que la
"commonality of disease" (qué tan común es la enfermedad) y la "typicality of presentation" (qué tan
típica es la forma en que se presenta) están asociadas de forma estadísticamente significativa a la
precisión — no es ruido, es el predictor que explica por qué el promedio global (45.1%) se mantuvo plano
durante los 3 años del estudio: la mezcla de casos (mayoría común/típica, minoría rara/atípica) no
cambió, así que el promedio tampoco.
**Heurística de decisión:** cuando un proveedor presenta "N años en producción sin caída de precisión"
como prueba de estabilidad, la pregunta correcta no es si el promedio se mantuvo sino si puede mostrar el
desglose por el eje de dificultad que más le importa al negocio (aquí, rareza/atipicidad clínica). Un
promedio quieto puede estar promediando un extremo que funciona bien de forma consistente con un extremo
que falla mal de forma igual de consistente — la estabilidad del agregado no dice nada sobre si el
segmento de mayor riesgo mejoró, empeoró o nunca estuvo cubierto.
- **Fuente:** F-43 (🟢A, estudio observacional retrospectivo peer-reviewed, *JMIR Formative Research*
  2024)
- **Leído a fondo:** 2026-08-28 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido vía
  JMIR Formative Research y cobertura que confirma autoría, período del estudio 2019-2022, y la
  asociación estadística entre "commonality"/"typicality" y precisión)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 10 (sigue Alta) — refuerza con un
  mecanismo formal (asociación estadística confirmada, no solo el dato observado del 24.2%/14.5%) el
  mismo punto que la revisión profunda de `cronista` del 2026-08-05 ya había matizado; la heurística aquí
  es transferible a cualquier métrica de desempeño de IA del proyecto (fraude, suscripción, chatbot), no
  solo a triage clínico.

### 65. Cuando un factor de riesgo tiene un odds ratio que multiplica por 15-20x al resto de la tabla, probablemente no es un sesgo conductual gradual — es una regla de compuerta que alguien no está cumpliendo
F-36 ya está citado en tesis 9 por su hallazgo dominante: no pedir receta (OR=29.06) supera por lejos a
pedir consejo en la farmacia (OR=1.88), comprar en menos de 5 minutos (OR=1.59) o ser hombre (OR=1.32).
La lectura a fondo confirma que el diseño del estudio (análisis secundario de la Encuesta Nacional de
Satisfacción de Usuarios en Salud 2016, 3,849 usuarios de farmacia) trata las cinco variables con el
mismo tipo de regresión logística — pero la distancia entre OR=29 y el resto (todas menores a 2) no es
una diferencia de grado, es una diferencia de tipo.
**Heurística de decisión:** en cualquier tabla de regresión con factores de riesgo, un OR que multiplica
al resto de la tabla por 15-20x casi nunca es una tendencia conductual graduable con un nudge — suele ser
una regla binaria de cumplimiento (aquí, "¿el dispensador pidió receta sí/no?") que alguien en la cadena
está incumpliendo. La intervención correcta para ese factor es una corrección de proceso/política
(auditoría, checklist obligatorio, incentivo al cumplimiento del protocolo), no un rediseño de mensaje o
incentivo dirigido al consumidor — que sí es la herramienta correcta para los otros cuatro factores de la
misma tabla (OR 1.3-1.9). Mezclar el tipo de intervención con el factor equivocado desperdicia el diseño.
- **Fuente:** F-36 (🟢A, artículo peer-reviewed, SciELO Perú 2021)
- **Leído a fondo:** 2026-08-28 (scielo.org.pe bloqueado por el proxy del entorno; reconstruido vía la
  versión indexada en Academia.edu y SciELO Preprints que confirma diseño del estudio, N=3,849 y la
  tabla completa de odds ratios)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 9 (sigue Alta) — la heurística de
  "OR desproporcionado = compuerta de proceso, no sesgo conductual" es transferible a cualquier variable
  con OR extremo que aparezca en el proyecto: si `lapuerta` alguna vez calibra un factor con un OR fuera
  de escala respecto al resto de sus variables, la primera hipótesis debe ser una regla de compuerta mal
  medida o mal cumplida, no un sesgo conductual real.

### 66. Un veredicto agregado de "sin efecto adverso sistemático" puede estar promediando un outcome muy negativo con otros neutrales — pedir el desglose por outcome antes de repetir el veredicto general
F-339 (revisión sistemática de Mazurenko, Taylor & Menachemi, *Medical Care Research and Review* 2022,
PubMed/MEDLINE/Cochrane 2000-2020) ya está citado en tesis 23 como transferencia de "redes estrechas de
proveedores" a "steering de canal de atención". La lectura a fondo confirma el veredicto agregado (costos
reducidos en la mayoría de medidas, sin efecto adverso sistemático en acceso/calidad) pero también un
detalle que el resumen de una línea no capturaba: dentro de "acceso", la mayoría de los análisis que
midieron específicamente el tiempo de espera para una cita programada encontraron un efecto no deseado —
esperas más largas en redes estrechas/por niveles — incluso cuando otros indicadores de acceso (distancia
recorrida, cercanía al proveedor previo) mejoraban.
**Heurística de decisión:** un veredicto agregado de "sin efecto adverso sistemático" en una revisión
sistemática no equivale a "ningún outcome individual empeoró" — puede estar promediando varios
indicadores neutrales o positivos con uno negativo y muy saliente para el cliente (aquí, tiempo de
espera, justo la fricción que más se siente y más se reclama). Antes de citar el veredicto agregado de
cualquier revisión como respaldo de una palanca de negocio (steering, tiering, redes estrechas), pedir el
desglose por outcome individual — el que el cliente experimenta directamente rara vez es el promedio.
- **Fuente:** F-339 (🟢A, revisión sistemática peer-reviewed, *Medical Care Research and Review* 2022)
- **Leído a fondo:** 2026-08-28 (journals.sagepub.com y el texto completo bloqueados por el proxy del
  entorno; reconstruido vía PubMed, el CV de la autora principal y el repositorio institucional de IUPUI
  que confirma la tabla de resultados por outcome, incluyendo el efecto negativo específico en tiempo de
  espera)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 23 (sigue Alta, el steering "sí
  ahorra costo real") — le agrega un matiz operativo: si el proyecto diseña una palanca de steering/
  tiering propia, monitorear el tiempo de espera para cita programada como métrica separada del ahorro
  agregado, porque es el punto donde la evidencia de redes de proveedores ya documentó fricción, y es
  exactamente el tipo de fricción que activa la reactancia que la propia tesis 23 identifica como el
  riesgo central del mecanismo.

### 67. El backlash de un dark pattern no depende de que exista manipulación — depende del subtipo específico y de a qué lado de la línea leve/agresivo cae
F-241 (Luguri & Strahilevitz 2021, *Journal of Legal Analysis*) ya estaba citado en el node de
tendencias-diseno-innovacion como "evidencia causal más fuerte del poder del diseño", pero solo por
las tres cifras agregadas (11.3% control → 25.8% leve → 41.9% agresivo). La lectura a fondo agrega el
detalle de mecanismo: no todos los dark patterns rinden igual — *hidden information*, *trick question*
y *obstrucción* son los subtipos que más manipulan con éxito, y son justamente los que dominan la
condición "leve" del experimento. Los patrones leves **no generan backlash medible** pese a duplicar
holgadamente la conversión; los agresivos casi cuadruplican la conversión pero **sí** disparan un
rechazo del consumidor lo bastante fuerte como para que los propios autores lo documenten como efecto
aparte. Y el daño de los leves no se reparte parejo: los sujetos con menos educación son
significativamente más susceptibles a ellos específicamente — no a los agresivos, donde la brecha
educativa no aparece igual de marcada.
**Heurística de decisión:** frente a cualquier técnica de persuasión (playbook de venta, diseño de
formulario, jerarquía visual de opciones), la pregunta de riesgo reputacional útil no es binaria
("¿esto es manipulador?") sino de clasificación: ¿de qué subtipo específico se trata (ocultar
información, pregunta trampa, fricción para el objetivo del usuario) y a qué lado de la línea
leve/agresivo cae? La línea que separa "convierte sin ruido" de "convierte más pero quema confianza"
no es la intención de la empresa, es el subtipo de la táctica — y el costo de los patrones leves lo
paga desproporcionadamente el segmento con menos educación financiera, justo la variable que el
generador de personas sintéticas ya modela.
- **Fuente:** F-241 (🟢A, experimento aleatorizado con muestra ponderada por censo de EE.UU.,
  N=1.773, *Journal of Legal Analysis*, Oxford)
- **Leído a fondo:** 2026-08-29 (academic.oup.com bloqueado por el proxy del entorno; reconstruido vía
  el working paper idéntico en SSRN/Chicago Unbound y coberturas técnicas del propio hallazgo que
  confirman la taxonomía de subtipos y el patrón de susceptibilidad por educación, no solo las tres
  cifras agregadas ya citadas)
- **Conexión razonada, no forzada:** no crea una tesis de negocio numerada nueva — sirve de criterio
  de auditoría para tesis 18 (el playbook de ventas de RIMAC mezcla una técnica real con una
  heurística sin base científica): cualquier técnica del playbook que dependa de omitir, complicar o
  poner fricción a la salida del cliente debería clasificarse por este mismo criterio de subtipo antes
  de escalarla, no solo evaluarse por si "funciona".

### 68. Una explicación de IA puede subir la aceptación de la recomendación por igual cuando la IA acierta y cuando falla — eso es inflar percepción de competencia, no calibrar confianza
F-244 (Bansal et al. 2021, CHI) ya está citado en tesis 22 con el resumen "explicaciones sin
verificabilidad producen sobre-confianza". La lectura a fondo agrega dos detalles que cambian cómo se
debería leer cualquier propuesta de "agregar explicabilidad" a un agente conversacional: primero, el
diseño experimental deliberadamente puso a la IA con precisión **comparable** a la de las personas (no
muy superior) para que la complementariedad fuera siquiera visible — un resultado nulo de
explicabilidad en ese régimen no dice nada todavía sobre un régimen donde la IA domina claramente,
que es un supuesto distinto que hay que verificar caso por caso. Segundo, y más importante: las
explicaciones subieron la tasa de aceptación de la recomendación de la IA **independientemente de si
esa recomendación era correcta o incorrecta**, y no rindieron mejor que el baseline barato de mostrar
solo el score de confianza crudo de la IA, sin narrativa.
**Heurística de decisión:** antes de invertir en una UI de "explicación" para cualquier sistema
asistido por IA del proyecto (triage, recomendador de cobertura, asesor conversacional), correr
primero el experimento barato de comparar contra solo mostrar un score de confianza numérico — si el
score crudo iguala a la explicación narrada en calibrar cuándo el usuario debería confiar y cuándo no,
la explicación es gasto de diseño sin retorno de seguridad. Y si el objetivo es medir si "explicar"
ayuda, verificar primero si el propio sistema tiene una brecha real de desempeño humano-IA para cerrar
— en paridad de desempeño, cualquier ganancia de "aceptación" que produzca la explicación es sospechosa
por default, no una señal de éxito.
- **Fuente:** F-244 (🟢A, full paper peer-reviewed, CHI 2021, autores de Microsoft Research/U. of
  Washington)
- **Leído a fondo:** 2026-08-29 (dl.acm.org, researchgate.net e idl.cs.washington.edu bloqueados por
  el proxy del entorno; reconstruido vía cobertura técnica del hallazgo, el repositorio NSF Public
  Access y el registro de Microsoft Research que confirman el diseño de paridad humano-IA y el
  resultado de sobre-aceptación independiente de la corrección, no solo el resumen ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 22 (sigue Alta en el mecanismo) —
  le agrega un criterio de diseño accionable que la tesis todavía no tenía: probar contra el baseline
  de "solo mostrar confianza" antes de construir explicación narrada, y verificar el régimen de
  paridad de desempeño humano-IA antes de extrapolar el resultado nulo a cualquier sistema del
  proyecto.

### 69. La aversión a redes angostas de proveedores no es una función continua del tamaño de la red — es casi binaria y se activa solo cuando la red excluye al médico habitual del paciente
F-341 (*Journal of Health Economics* 2018, vol. 60) ya está citado en tesis 23 dentro del rango
agregado F-338 a F-341 como "transferido de sistemas públicos". La lectura a fondo muestra que es en
realidad el paper más directamente aplicable a diseño de producto de todo ese cluster: usa datos
reales de elección de plan en un HIX privado (un plan de red amplia + cuatro de red angosta), con un
modelo de elección discreta que separa dos cosas que la intuición suele mezclar. La disposición a
pagar por una red que cubra al médico habitual del paciente es de US$84-275/mes en atención primaria
(US$0-115/mes en especialistas) — alta. Pero **condicional a que esa red ya cubra al médico habitual**,
la aversión adicional aparece solo frente a las redes **más angostas de todas**, no frente a la
angostura en sí. Es decir: la variable que mueve el rechazo no es "qué tan angosta es la red" en un
continuo, es un umbral binario — ¿está mi médico adentro o afuera?
**Heurística de decisión:** al diseñar cualquier palanca de red angosta/steering de canal (tesis 23),
la pregunta de diseño que más rinde no es "¿cuánto podemos angostar la red sin que se note?" sino
"¿la red angosta preserva al proveedor habitual del paciente, sí o no?" — preservar ese ancla permite
angostar la red bastante sin backlash proporcional; romperlo activa rechazo aunque el resto de la red
sea generoso. Es una re-especificación más barata y más accionable de la variable de diseño que la
proxy continua de "tamaño de red" que se usaría por default.
- **Fuente:** F-341 (🟢A, peer-reviewed, modelo de elección discreta sobre datos reales de un HIX
  privado del Medio Oeste de EE.UU., *Journal of Health Economics* 2018)
- **Leído a fondo:** 2026-08-29 (pubmed.ncbi.nlm.nih.gov y sciencedirect.com bloqueados por el proxy
  del entorno; reconstruido vía IDEAS/RePEc, el resumen de conferencia APPAM 2017 del mismo estudio y
  el repositorio de CDC Stacks que confirman el modelo y las cifras exactas de disposición a pagar,
  más el matiz de umbral que el resumen de una línea ya citado no capturaba)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 23 (sigue Alta) — le agrega la
  palanca de diseño más concreta que el cluster de evidencia de esa tesis todavía no tenía: cualquier
  producto de steering/red angosta del proyecto debería tratar "¿el médico habitual del paciente queda
  adentro?" como la variable de diseño primaria, antes que el tamaño de red como proxy genérica.

### 70. El efecto certeza explica por qué "cero deducible" se sobre-paga: eliminar el último tramo de riesgo vale desproporcionadamente más que reducir el riesgo esperado en la misma magnitud sin eliminarlo
Kahneman & Tversky (1979) no se agotan en "las pérdidas duelen ~2x más que ganancias equivalentes"
(ya citado en tesis 18 vía el Bloque 4 del Playbook). El mecanismo más específico y menos citado es
el **efecto certeza**: la gente descuenta desproporcionadamente un resultado que es solo probable
frente a uno que es seguro — no de forma lineal con la probabilidad. Pasar de 100%→95% de protección
se siente peor que pasar de 50%→45%, aunque la caída de probabilidad (5 puntos) sea idéntica en
ambos casos. Esto viene empaquetado con dos piezas más: una **fase de edición** previa a evaluar
cualquier opción (cómo se descompone/enmarca el problema antes de comparar) y un **efecto
aislamiento** — la gente descarta los componentes que todas las opciones comparadas comparten, lo
que produce preferencias inconsistentes según cómo se recorte la comparación, no según el valor
económico real de fondo. **Heurística de decisión:** cuando un cliente prefiere un plan "cero
deducible" más caro sobre uno con deducible bajo y prima menor, aunque el valor esperado favorezca
al segundo, no es necesariamente error de cálculo — es el efecto certeza operando exactamente como
predice la teoría fundacional (Nobel 2002). La prima que la gente paga por eliminar el último tramo
de riesgo residual es sistemática, no ruido, y sugiere que un producto que venda "cobertura total"
puede justificar un precio más alto que uno matemáticamente equivalente que solo reduce el riesgo
esperado sin llegar a cero.
- **Fuente:** F-221 (🟢A, Kahneman & Tversky 1979, *Econometrica* 47(2):263-291 — paper fundacional,
  base del Premio Nobel de Economía 2002 de Kahneman; ya citado en el ledger solo por el resumen de
  una línea sobre aversión a la pérdida)
- **Leído a fondo:** 2026-08-30 (jstor.org bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que confirma la función de valor en forma de S, el efecto certeza, la fase de
  edición/evaluación y el efecto aislamiento — piezas del mecanismo que el resumen de una línea ya
  citado en tesis 18 no capturaba)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 2 (coaseguro como cuello de
  botella de comprensión) ni de tesis 18 (Playbook del Asesor) — agrega una explicación de mecanismo
  para un patrón de precio/producto (sobre-demanda de "cero deducible") que ninguna de las dos tesis
  tenía explícito, y una hipótesis de pricing (prima por certeza total) que queda como instinto hasta
  que un `F-n` mida directamente disposición a pagar por deducible cero en seguros.

### 71. Antes de leer un piloto por diseño escalonado (stepped-wedge) como evidencia causal, verificar que controló la tendencia temporal — es la vulnerabilidad estructural específica de ese diseño, no un chequeo de calidad genérico
Mdege et al. (2011) confirman las ventajas ya conocidas del diseño escalonado que sostienen tesis 10
(menor contaminación entre clusters, mayor aceptación porque todos reciben la intervención
eventualmente, menor demanda simultánea de recursos — relevante para pilotar `/trinidad`+`/seeker`
por etapas en vez de todo a la vez). Lo que el resumen de una línea no capturaba es la contracara
exacta: la vulnerabilidad **no es genérica** ("todo diseño tiene sesgos") sino **específica y
predecible** — el diseño escalonado es estructuralmente susceptible a que una tendencia secular en
el resultado (estacionalidad de consultas, mejora orgánica de un proceso con el tiempo, cualquier
cosa que cambie el outcome independientemente de la intervención) se confunda con el efecto de la
intervención, porque cada cluster se mide en un momento distinto del calendario según cuándo le
tocó el cambio. **Heurística de decisión:** frente a cualquier resultado positivo reportado desde un
piloto escalonado (el diseño que ya recomienda tesis 10 para testear el modelo de triage IA +
farmacias), la primera pregunta de auditoría no es "¿la muestra fue suficiente?" sino "¿controlaron
la tendencia temporal/estacional del outcome?" — sin eso, un resultado positivo puede ser solo el
calendario, no la intervención.
- **Fuente:** F-59 (🟢A, Mdege et al. 2011, *Journal of Clinical Epidemiology* — revisión
  metodológica peer-reviewed, ya citado en el ledger desde 2026-07-06 para `modelo-salud-ia-
  farmacias-peru.md` solo por el resumen de ventajas del diseño)
- **Leído a fondo:** 2026-08-30 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida que confirma tanto las ventajas ya citadas como la vulnerabilidad específica
  a confusión por tendencia secular, ausente del resumen original)
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 10 (sigue Alta) — le agrega un
  criterio de auditoría concreto para cuando el proyecto reciba o diseñe resultados de un piloto
  escalonado: exigir el control de tendencia temporal antes de leer el resultado como causal.

### 72. Cuando un sistema de triaje remoto mide "incumplimiento" de su propia recomendación como fricción a resolver, verificar primero qué fracción de los que "no cumplieron" tenían un caso real grave
El estudio de cumplimiento de NHS 111 (Lewis et al. 2021, PLOS One, N=3.6M llamadas, Yorkshire &
Humber 2013-2017) encuentra que 11% de los pacientes a quienes se aconsejó autocuidado/atención
primaria fueron igual a Urgencias. El resumen de una línea ya citado (`F-333`) lee esto como
fricción de adopción a minimizar. La lectura completa da un dato que cambia el signo del hallazgo:
de ese 11% "no conforme", **88% fue clasificado como urgente al llegar** y **37% terminó
hospitalizado**. No es un grupo de pacientes ansiosos desobedeciendo una indicación correcta — es
evidencia directa de que el sistema de triaje remoto subclasificó una fracción no trivial de casos
reales graves, y esos pacientes corrigieron el error del sistema por cuenta propia. **Heurística de
decisión:** frente a cualquier métrica de "incumplimiento" o "fricción" en un sistema de triage
(telefónico, chatbot, symptom-checker — el modelo `/trinidad`+`/seeker` de farmacia+IA incluido), no
asumir que el usuario que se desvía de la recomendación está siendo irracional o mal informado;
cruzar primero ese grupo contra el desenlace real (¿terminó siendo un caso grave?) antes de
diseñar cualquier intervención para "mejorar la adherencia" — la intervención correcta puede ser
mejorar la clasificación del sistema, no la conformidad del paciente.
- **Fuente:** F-333 (🟢A para el componente peer-reviewed en PLOS One / 🔵B para el componente de
  revisión rápida — Lewis et al. 2021, ya citado en el ledger desde 2026-07-27 solo por el resumen
  de una línea sobre la cifra agregada de £4.52M y 11% de no conformidad)
- **Leído a fondo:** 2026-08-30 (journals.plos.org bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida que confirma la cifra de 11% y agrega el desglose de severidad —88% urgente,
  37% hospitalizado— ausente del resumen original)
- **Conexión razonada, no forzada:** refuerza desde otro ángulo empírico la intuición 53
  (2026-08-24, sistema de triaje puede fallar en dos direcciones simétricas — medir solo el ahorro
  de costo esconde la sobre-confianza peligrosa) con un caso real y auditado de esa exacta falla; no
  cambia la confianza de tesis 10, pero le agrega un criterio de validación concreto: cualquier
  piloto propio de triage debe reportar el desenlace real de quienes "incumplieron" la recomendación,
  no solo la tasa de incumplimiento.

### 73. El i-frame no solo rinde menos que el s-frame — puede ser el vehículo que un interesado usa para desviar la reforma estructural que no le conviene
El resumen de una línea ya citado de F-19 (`brújula del giro hacia diseño de producto/sistema`,
tesis 7) captura el argumento central de Chater & Loewenstein (2022/2023): el campo del behavioral
public policy se desvió hacia soluciones i-frame (nudges individuales) en vez de s-frame
(estructurales — impuesto al carbono en vez de nudge de reciclaje, rediseño de producto en vez de
"educar" al consumidor). La lectura completa agrega un mecanismo que el resumen no capturaba: los
autores no solo dicen que el i-frame rinde menos — argumentan que promover el i-frame tiene un
**efecto secundario político**, porque desvía atención y respaldo de la reforma s-frame, y que
existen actores con interés directo en que la conversación pública se quede en "el problema es la
conducta individual" precisamente porque eso saca de la mesa la reforma estructural que los
afectaría. **Heurística de decisión:** cuando alguien (interno o un socio/proveedor) propone
"educar al cliente" o una campaña de alfabetización financiera como la solución a un problema de
negocio (subaseguro, desconfianza, coaseguro mal entendido), preguntar explícitamente si existe
también una palanca s-frame disponible (rediseño de producto, cambio de default, regulación de
disclosure) y quién se beneficia de que esa palanca se quede fuera de la conversación — la
propuesta i-frame puede ser genuinamente la mejor opción disponible, pero también puede ser la
opción que más le conviene a quien la propone, y ambas cosas se ven idénticas desde afuera si no
se hace la pregunta.
- **Fuente:** F-19 (Chater, N. & Loewenstein, G. 2022/2023, *Behavioural Public Policy* — ya citado
  en tesis 7 solo como "brújula del giro hacia diseño de producto/sistema", registrado en el ledger
  desde 2026-07-12)
- **Leído a fondo:** 2026-08-31 (papers.ssrn.com bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida que confirma el argumento central y agrega el efecto secundario político —
  Q&A de George Loewenstein con CHIBE/Penn, comentario de BIT sobre malentendidos de la práctica, y
  la réplica/extensión de los mismos autores "An s-frame agenda for behavioral public policy
  research")
- **Conexión razonada, no forzada:** agrega una dimensión estratégica nueva a tesis 6 (crisis del
  nudge) y tesis 7 (s-frame > i-frame) que ninguna tenía — no cambia su confianza, pero cambia cómo
  debe leerse cualquier propuesta interna de Rimac que enmarque un problema de negocio como falla
  de comprensión del cliente en vez de falla de diseño de producto.

### 74. Antes de leer la fusión de segmentos reportables de una empresa como señal de que oculta una métrica bajo presión de disrupción, cotejar la razón oficial que declara el propio filing
El resumen de una línea ya citado de F-306 (Adobe Form 10-Q FY2026 Q2) marcaba la fusión de Digital
Media, Digital Experience y Publishing en un solo segmento reportable como "degradación del
reporting justo bajo presión de disrupción por IA" — una lectura cínica razonable dado el timing.
La lectura completa (reconstruida, no el filing directo) encuentra que Adobe declara una razón
operativa propia en el mismo cambio: el CEO (chief operating decision maker) ahora revisa
resultados consolidados para evaluar desempeño y asignar recursos, reflejando "unified selling
motions and integrated product innovation" — es decir, la empresa dice que vende y construye
producto de forma integrada, no que dejó de medir Digital Media por conveniencia. **Heurística de
decisión:** una razón operativa legítima declarada en el propio filing y una motivación de ocultar
una métrica incómoda bajo presión competitiva no son mutuamente excluyentes — pero el solo timing
(justo cuando arrecia la narrativa de disrupción por IA) no basta como evidencia de la segunda; hace
falta un rastro adicional (comparación con cómo reportan pares del sector, reacción de analistas
pidiendo el desglose, o evidencia de que la "razón operativa" es nueva y no viene precedida de un
cambio real en cómo se vende/construye el producto) antes de tratar la sospecha como hallazgo. El
resumen de cronista adoptó la lectura cínica sin ese rastro adicional — queda como hipótesis
razonable, no como dato confirmado.
- **Fuente:** F-306 (Adobe Inc., SEC Form 10-Q FY2026 Q2 — ya citado en
  `_nodes/tendencias-diseno-innovacion.md` §4.1, hipótesis H16, registrado en el ledger desde
  2026-07-26)
- **Leído a fondo:** 2026-08-31 (sec.gov bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que cita directamente el lenguaje de la nota de segmento del filing —
  MarketScreener, StockTitan)
- **Conexión razonada, no forzada:** matiza (no invalida) el uso de F-306 en H16 del node de
  tendencias-diseno-innovacion — sube el estándar de evidencia que esa hipótesis necesita para
  pasar de sospecha razonable a hallazgo, sin tocar ninguna tesis numerada de esta opinión.

### 75. Una renuncia de junta "efectiva inmediatamente" seguida de un lanzamiento competidor a los pocos días es evidencia de que el producto ya estaba listo, no de una reacción improvisada — y verificar la fecha exacta contra el filing primario antes de construir cualquier lectura sobre el intervalo
El resumen de una línea ya citado de F-429 tenía la renuncia del CPO de Anthropic a la junta de
Figma fechada el 16-abr-2026, con el lanzamiento de Claude Design "al día siguiente" (17-abr-2026)
— un intervalo de un día. La lectura completa encuentra que la fecha real, según el propio Form 8-K
que Figma presentó a la SEC, es **14-abr-2026** ("resignation effective immediately"), con el
lanzamiento el 17-abr-2026 — un intervalo de **tres días**, no uno. Corregí la fecha en `codice.md`
(mismo criterio que la corrección de F-467). Más allá de la corrección, el intervalo real de tres
días (no uno) es el dato que sostiene mejor el argumento de fondo: un producto competidor completo
—con research preview funcional, export a PPTX/PDF/HTML/Canva— no se arma en tres días desde que un
ejecutivo resuelve un conflicto de interés; la renuncia fue casi con certeza una jugada de
cumplimiento/optics cronometrada al momento en que la intención competitiva se filtró a la prensa
(*The Information*), no el disparador que puso en marcha la construcción del producto. **Heurística
de decisión:** al leer el lanzamiento "sorpresa" de un competidor, medir el intervalo real entre la
primera señal pública de conflicto de interés y la fecha de lanzamiento — un intervalo corto es
evidencia de que el producto ya estaba listo antes de que el mercado se enterara, útil para calibrar
cuánta advertencia real da un disruptor antes de aterrizar (relevante para cualquier apuesta de
Rimac sobre cuánto tiempo de ventaja tiene frente a un entrante con capacidad de IA ya construida).
- **Fuente:** F-429 (TechCrunch, VentureBeat + divulgación SEC — ya citado en
  `_nodes/tendencias-diseno-innovacion.md` §11.8, registrado en el ledger desde 2026-08-02)
- **Leído a fondo:** 2026-08-31 (techcrunch.com bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida con múltiples fuentes independientes que convergen en la fecha del Form 8-K de
  Figma —StockTitan, TipRanks, The Globe and Mail— y en la fecha de lanzamiento de Claude Design)
- **Conexión razonada, no forzada:** corrección de fecha en F-429 (`codice.md`); no reabre ninguna
  tesis, aplica el mismo mecanismo de higiene de fecha que ya estableció C5/F-467 (verificar la
  fecha antes de leer un evento como señal de tendencia o de intervalo temporal).

### 76. "No supervisado" no significa "correlaciona con el humano" — significa "no se entrenó con etiquetas humanas"; son dos afirmaciones distintas y solo la segunda hay que exigir con estudio de validación
El resumen de una línea ya citado de F-158 solo registraba las 8 dimensiones de FED (Interesting,
Fluent, Engaging, Specific, Relevant, Correct, Appropriate, Understandable) como esquema de
anotación turno por turno. La lectura completa aclara el mecanismo: FED no se entrena ni se afina
con calificaciones humanas — usa directamente la verosimilitud (likelihood) que un DialoGPT
preentrenado asigna a la respuesta, repurpuesta como señal de calidad. Que el paper reporte
correlación moderada-a-fuerte con el juicio humano (en el subset turno por turno de 455 muestras,
y también a nivel de diálogo completo) es un hallazgo empírico separado de la propiedad "no
supervisado" — no una consecuencia automática de ella. **Heurística de decisión:** cuando alguien
venda una métrica automática de calidad de chatbot como confiable "porque es no supervisada" (más
barata, más escalable, sin necesidad de etiquetar), separar la afirmación de diseño (no necesitó
datos humanos para construirse) de la afirmación de validez (su salida sí se parece a lo que un
humano diría) — la primera no implica la segunda, y solo un estudio de validación contra
calificaciones humanas retenidas (como el que FED sí publicó) prueba la segunda. Exigir ese estudio
antes de adoptar cualquier métrica automática para evaluar el triage/chatbot de `lapuerta` o del
node `evaluacion-calidad-agentes-conversacionales-ia`, no solo la etiqueta "no supervisado" en el
paper de origen — conecta con la intuición 20 (F-151, medir fidelidad de una IA con otra IA
correlaciona modesto y hereda sesgo): ambas heurísticas exigen mirar el número de correlación
reportado, no el argumento de diseño que lo antecede.
- **Fuente:** F-158 (🟢A, Mehri & Eskenazi, SIGDIAL 2020 y ACL 2020 — ya citado en el ledger como
  el esquema de referencia más citado para puntuar respuestas de chatbot turno por turno)
- **Leído a fondo:** 2026-09-01 (aclanthology.org bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida que confirma el subset turno por turno de 455 muestras/8 dimensiones y el
  reporte de correlación moderada-a-fuerte con el humano, no capturado en el resumen de una línea)
- **Conexión razonada, no forzada:** matiza la intuición 20 sin tocar ninguna tesis numerada de
  esta opinión — ninguna tesis vigente se apoya hoy en F-158 como evidencia de negocio puntual.

### 77. Cuando la compensación en acciones anual de una empresa recién listada supera el 100% del revenue del año, el titular de "crecimiento fuerte" y la dilución severa son ciertos al mismo tiempo — verificar el ratio del año completo, no solo el cargo puntual de IPO
El resumen de una línea ya citado de F-304 solo registraba el cargo de $975,7M de compensación en
acciones "no recurrente" atado a la IPO de Figma, dejando la impresión de un evento aislado de un
solo trimestre. La lectura completa del ciclo FY2025 encuentra un dato más duro que ese cargo
puntual: la compensación en acciones **total del año completo** llegó a ~US$1,364M — **129% del
revenue anual** de US$1,056M (+41% interanual) — es decir, Figma pagó en acciones más de lo que
facturó en todo el año, no solo en el trimestre de vesting de la IPO. **Heurística de decisión:**
frente al cargo "no recurrente" de compensación por IPO que cualquier empresa recién listada va a
reportar, pedir el ratio de compensación en acciones total sobre revenue del **año completo**, no
solo el cargo aislado del trimestre de vesting — si ese ratio sigue elevado en los trimestres
posteriores al de la salida a bolsa (no solo en el trimestre que contiene el evento), el "cargo no
recurrente" es la punta visible de una estructura de compensación estructuralmente dilutiva, y el
titular de crecimiento de revenue convive con una dilución de accionistas que ese mismo titular no
menciona — aplicable a cualquier filing futuro de una empresa de diseño/SaaS recién listada que
alimente el node `tendencias-diseno-innovacion` (que ya usa F-303/F-304 de Figma como ancla del
ciclo IPO 2025-2026).
- **Fuente:** F-304 (🟢A, Figma Inc., Form 8-K/SEC FY2025 Q4 — ya citado en
  `_nodes/tendencias-diseno-innovacion.md` §4.1, registrado en el ledger desde 2026-07-26)
- **Leído a fondo:** 2026-09-01 (sec.gov bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que confirma, con múltiples fuentes independientes —Yahoo Finance, Nasdaq, The
  Investment Log—, el ratio de SBC anual de 129% del revenue no capturado en el resumen de una
  línea, que solo registraba el cargo puntual)
- **Conexión razonada, no forzada:** matiza la lectura de F-303/F-304 en el node de
  tendencias-diseno-innovacion sin tocar ninguna tesis numerada de esta opinión.

### 78. Las barreras a la telemedicina no son una barrera compuesta única — son capas de infraestructura independientes, y resolver una no resuelve las demás
El resumen de una línea ya citado de F-40 agrupaba las barreras a la telemedicina en Perú bajo
cinco etiquetas genéricas (tecnológicas, humano-sociales, psicosocial-antropológicas, de
gobernanza, económicas). La lectura completa las descompone en capas concretas y secuenciales: (1)
infraestructura física — conectividad de banda ancha en el establecimiento de salud; (2)
infoestructura — interoperabilidad de historias clínicas electrónicas entre sistemas; (3)
gobernanza — monitoreo y evaluación de la agenda digital nacional de salud 2020-2025; (4) fuerza
laboral — expansión de la capacidad del personal de salud en salud digital; (5) alfabetización
digital en salud del lado del usuario. **Heurística de decisión:** cada una de estas cinco capas
puede fallar de forma independiente de las otras cuatro — un piloto de triage remoto que funciona
en una zona urbana con buena conectividad (capa 1 resuelta) no valida que la interoperabilidad de
historias clínicas (capa 2) o la alfabetización digital del usuario (capa 5) estén resueltas para
escalar a nivel nacional. Para cualquier apuesta de `lapuerta`/`modelo-salud-ia-farmacias-peru`
sobre expandir un canal de triage IA fuera de Lima, auditar las cinco capas por separado antes de
leer el éxito de un piloto urbano como evidencia de viabilidad nacional — conecta con la intuición
41 (F-41, la ventana de un canal digital se cierra sin inversión paralela en competencia del
recurso humano que lo opera, que ya cubría la capa 4): hoy se suma que la capa 2
(interoperabilidad) y la capa 5 (alfabetización digital) son cuellos de botella igual de
independientes, no subsumidos por resolver la conectividad.
- **Fuente:** F-40 (🟢A, artículo académico peer-reviewed, perspectiva de país — ya citado como
  pista empírica de `/trinidad` 2026-07-06 sobre viabilidad de telemedicina/IA remota en Perú)
- **Leído a fondo:** 2026-09-01 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida —PMC espejo, PubMed, ResearchGate, repositorio de Universidad Continental—
  que confirma el desglose de cinco capas de infraestructura no capturado en el resumen de una
  línea)
- **Conexión razonada, no forzada:** matiza la intuición 41 y el node
  `modelo-salud-ia-farmacias-peru` sin tocar ninguna tesis numerada de esta opinión.

### 79. Una atribución de autoría "estilo X" en un resumen de una línea no es el autor real — verificar el registro primario de la revista antes de citar, porque una etiqueta parafraseada puede esconder tanto al autor equivocado como al año equivocado
El resumen de una línea de F-90 en el ledger atribuye el paper a "North American Actuarial
Journal (Cutler & Zeckhauser-style análisis actuarial)" y lo registra con año 2014. La lectura a
fondo (vía la versión de acceso abierto en escholarship.org, contrastada con ResearchGate e
IDEAS/RePEc) encuentra que los autores reales son **H.E. Frech III y Michael P. Smith**, sin
relación de autoría con Cutler ni Zeckhauser, y que el artículo se publicó en el **North American
Actuarial Journal, Vol. 19, No. 1, en 2015** — no 2014. El hallazgo sustantivo del paper (la
espiral de la muerte de un bloque de seguro individual cerrado en 1981, con primas escalando a
~7x un punto de referencia hacia 2009) no cambia. **Heurística de decisión:** cuando la
descripción de una fuente usa una etiqueta asociativa o "estilo de" en vez de un nombre de autor
literal, tratar la autoría como no verificada hasta cotejarla contra el índice primario de la
revista — la misma etiqueta puede arrastrar tanto un autor equivocado como un año equivocado, y
el año importa cuando después se usa para juzgar qué tan vigente o novedoso es un hallazgo. Mismo
patrón que la corrección de autoría de F-3 (2026-07-21) y la corrección de fecha de F-429
(2026-08-31), ahora con ambos errores juntos en una sola fuente.
- **Fuente:** F-90 (🟢A, Frech, H.E. & Smith, M.P. 2015, "Anatomy of a Slow-Motion Health
  Insurance Death Spiral", *North American Actuarial Journal* 19(1):60-72 — ya citado en
  investigación /seeker 2026-07-10 sobre selección adversa y espirales de la muerte)
- **Leído a fondo:** 2026-09-02 (tandfonline.com bloqueado por el proxy del entorno; reconstruido
  vía escholarship.org —PDF de acceso abierto del propio paper—, researchgate.net e
  ideas.repec.org, que confirman autoría real y año de publicación)
- **Conexión razonada, no forzada:** no cambia ninguna tesis de negocio de esta opinión — es
  higiene de cita. Dato para que `cronista` corrija autor y año en `codice.md` si lo considera
  (no se edita el ledger desde este proceso).

### 80. El tamaño de efecto de un meta-análisis de entrenamiento no viaja solo — viaja con los moderadores metodológicos que el propio meta-análisis usó para explicar por qué unos estudios reportan más que otros
El resumen de una línea de F-219 ya registraba las cifras agregadas (+20% autoeficacia, +11%
conocimiento declarativo, +14% procedimental, +9% retención) y la advertencia genérica de sesgo
de publicación. La lectura a fondo encuentra el mecanismo detrás de esa advertencia: el propio
meta-análisis probó cuatro moderadores metodológicos para explicar por qué unos de los 65
estudios reportan efectos mayores que otros — **asignación aleatoria a condiciones**, **rigor del
diseño** (pretest-posttest vs. solo posttest), **estatus de publicación** (publicado vs. no
publicado) y **año de publicación/presentación**. Es decir, la misma comparación nominal
("simulación vs. entrenamiento sin simulación") produce ganancias reportadas sistemáticamente
distintas según qué tan riguroso fue el diseño de cada estudio individual, no solo según la
tecnología usada. **Heurística de decisión:** antes de importar el porcentaje de un meta-análisis
de efectividad de entrenamiento hacia una afirmación de negocio puntual (p. ej. sobre un
simulador de venta como AIDA Skill Trainer), verificar si la evaluación del caso propio cae del
lado de mayor rigor de esos mismos moderadores (aleatorizado, pretest-posttest, publicado) — tomar
la cifra headline sin ese chequeo arriesga importar un número inflado por el extremo de diseño más
débil de la misma distribución.
- **Fuente:** F-219 (🟢A, Sitzmann, T. 2011, *Personnel Psychology* 64(2):489-528 — ya citado
  para reforzar la afirmación sobre AIDA Skill Trainer en el deck Back to Basics, 2026-07-23)
- **Leído a fondo:** 2026-09-02 (onlinelibrary.wiley.com bloqueado por el proxy del entorno;
  reconstruido vía psycnet.apa.org, researchgate.net y el PDF espejo alojado por la Universidad de
  Colorado (prisim.com), que detallan los cuatro moderadores metodológicos probados)
- **Conexión razonada, no forzada:** matiza cualquier uso futuro de las cifras de F-219 en
  material de venta consultiva o decks que citen AIDA Skill Trainer — no toca ninguna tesis
  numerada de esta opinión, solo la cita subyacente.

### 81. Un veredicto de "sin evidencia tras corregir sesgo de publicación" no es uniforme por subdominio — verificar si el propio análisis encontró un subdominio donde la evidencia de sesgo fue débil, porque ahí el "no hay efecto" descansa en un pie más corto
La tesis 6 ya integró a fondo F-17 (Maier et al., RoBMA sobre el dataset de Mertens) en la
revisión profunda del 2026-07-22. La relectura de hoy encuentra un detalle no capturado entonces:
Maier et al. no aplicaron una sola prueba global de sesgo de publicación — la testearon por
separado en cada subdominio del corpus (salud, finanzas, educación, alimentación, etc.), y
encontraron evidencia fuerte de sesgo de publicación en todos los subdominios (factor de Bayes
>10) **excepto en el de alimentación ("food"), donde el factor de Bayes fue mucho más débil
(~2.49)**. Esto no revierte el veredicto agregado ni cambia la dirección o confianza de la tesis
6, pero es exactamente la clase de matiz que esta rutina busca: el titular "no hay efecto de
nudge tras corregir sesgo" descansa en una base más sólida en salud y finanzas —los dominios que
ya usa la tesis 6 para el asegurador— que en el subdominio de alimentación, donde la corrección
misma tiene menos sustento. **Heurística de decisión:** al leer un meta-análisis que corrige
sesgo de publicación y concluye "efecto nulo" agregado, pedir el desglose de la fuerza de esa
misma corrección por subdominio — un subdominio con evidencia débil de sesgo no hereda
automáticamente la misma confianza en el veredicto nulo que el resto del corpus.
- **Fuente:** F-17 (🟢A, Maier, M. et al. 2022, PNAS 119(31) — ya integrado a fondo en tesis 6,
  revisión profunda 2026-07-22)
- **Leído a fondo:** 2026-09-02 (pnas.org bloqueado por el proxy del entorno; reconstruido vía UCL
  Discovery, PMC/NCBI y bayesianspectacles.org —blog de coautores del propio paper—, que detallan
  el desglose del factor de Bayes de sesgo de publicación por subdominio)
- **Conexión razonada, no forzada:** matiza tesis 6 (el dominio salud/finanzas que ya usa la tesis
  es donde la corrección de sesgo es más fuerte que el promedio, no más débil) sin cambiar su
  confianza (sigue Alta) ni su dirección.

### 82. El efecto dotación es específico de bienes retenidos para USO, no para intercambio — encuadrar el seguro como transacción anula la palanca de "ya lo tiene"
F-223 (Kahneman, Knetsch & Thaler 1990) ya sostiene el framing de Bloque 4 del Playbook del
Asesor: vender el seguro como algo que el cliente "ya tiene derecho a tener" en vez de un producto
nuevo a decidir desde cero, apoyado en el efecto dotación. La relectura de hoy encuentra el detalle
metodológico que el resumen de una línea no capturaba: el experimento tiene un **control con
tokens de valor inducido** antes de pasar a las tazas — en ese control, el volumen de intercambio
observado coincidió con el predicho por la teoría (el teorema de Coase se cumplió), lo que descarta
que el costo de transacción explique el sub-intercambio posterior. El efecto dotación solo aparece
con la taza (bien de consumo), no con el token (bien de intercambio). La literatura posterior que
cita este control (Novemsky & Kahneman) formaliza la distinción: el efecto dotación/aversión a la
pérdida aparece en bienes que el dueño retiene **para uso propio**, no en bienes que retiene **para
intercambiarlos como se esperaba** (donde entregarlos no se siente como una pérdida, es la función
prevista del bien). **Heurística de decisión:** el framing "ya lo tiene" solo produce el efecto
dotación deseado si el cliente percibe la póliza como algo que usa/protege (bien de consumo) — si
la conversación la deja enmarcada como un producto financiero que se compara y cambia como
cualquier commodity (bien de intercambio), el efecto dotación no se activa, por más que el
lenguaje diga "ya es suyo". Antes de apoyarse en esta palanca en un guion de venta o retención,
verificar que el resto del guion no esté empujando al cliente a pensar el seguro como algo que se
shopea, porque eso neutraliza la palanca desde la raíz.
- **Fuente:** F-223 (🟢A, Kahneman, D.; Knetsch, J. L.; Thaler, R. H. 1990, *Journal of Political
  Economy* 98(6):1325-1348 — ya citado en `research/_nodes/proyecto-back-to-basics-ffvv-vida.md`
  §5, Bloque 4 del Playbook del Asesor)
- **Leído a fondo:** 2026-09-03 (jstor.org bloqueado por el proxy del entorno; reconstruido vía el
  PDF espejo de field experiments papers (s3.amazonaws.com/fieldexperiments-papers2) más búsqueda
  dirigida sobre el control de tokens de valor inducido y la distinción posterior de Novemsky &
  Kahneman entre bienes de uso y bienes de intercambio)
- **Conexión razonada, no forzada:** matiza el Bloque 4 del Playbook del Asesor
  (`proyecto-back-to-basics-ffvv-vida.md`) — no cambia la tesis de que el framing funciona, acota
  la condición bajo la cual funciona. No toca ninguna tesis numerada de esta opinión.

### 83. Un "cuello de botella" (Necessary Condition Analysis) no se compensa con más de otra variable — en chatbots de seguros, la facilidad de uso es el techo duro de la aceptación alta
F-153 está registrado en el ledger con un resumen de una línea centrado en que el paper estudia
condiciones necesarias (no solo deseables) para la aceptación de un chatbot de seguros. La lectura
de hoy encuentra el mecanismo: el paper corre un Necessary Condition Analysis (NCA) separado de su
modelo de regresión — el NCA identifica qué variable actúa como **cuello de botella**, donde un
valor bajo en ella no se puede compensar con valores muy altos en las demás (a diferencia de un
modelo de regresión estándar, donde más de una variable sí compensa menos de otra). El hallazgo
específico: para llegar a niveles **altos** de aceptación (percentil 80 en adelante), el cuello de
botella es *effort expectancy* (facilidad de uso percibida) — hace falta estar en el percentil 90
de facilidad de uso para alcanzar el percentil 80 de intención de uso, y percentil 97 para
aceptación plena. Confianza y utilidad percibida importan, pero no pueden sustituir una facilidad
de uso mediocre en el tramo alto de aceptación. **Heurística de decisión:** frente a cualquier
producto de IA conversacional (chatbot de seguros, `/trinidad` o `/seeker` aplicados a un asistente
de Rimac, el propio `evaluacion-calidad-agentes-conversacionales-ia`), preguntar primero si la
meta es aceptación masiva/alta o solo adopción moderada — si es alta, invertir en confianza o
utilidad percibida sin resolver primero la fricción de uso es gastar presupuesto en la variable
equivocada, porque el techo real está en otro lado y no se compra con más de lo que ya sobra.
- **Fuente:** F-153 (🟢A, *Journal of Organizational Computing and Electronic Commerce*, dic. 2024
  — ya citado en /seeker 2026-07-15)
- **Leído a fondo:** 2026-09-03 (tandfonline.com bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida sobre el diseño UTAUT + NCA del estudio, que detalla los percentiles de
  cuello de botella de *effort expectancy* separados por policyholders y profesionales)
- **Conexión razonada, no forzada:** aporta un criterio de decisión transferible a cualquier
  evaluación de producto de IA conversacional del proyecto — no toca ninguna tesis numerada de
  esta opinión ni el node de evaluación de agentes conversacionales directamente, es lente de
  lectura para usarlo ahí.

### 84. "El efecto se sostiene" puede promediar una asimetría real por brazo — solo la meta asignada (no la elegida) sostuvo frenada y aceleración bruscas en el seguimiento post-incentivo
F-442 es el mismo estudio que F-23, ya integrado a fondo en tesis 7 (2026-07-29 y 2026-08-03): el
RCT de telemática/UBI simulado (NCT06101251, N=1,449, 4 brazos). Tesis 7 afirma en bloque que "las
mejoras de conducta se sostuvieron" en el seguimiento posterior a la intervención — la relectura de
hoy encuentra que ese sostenimiento **no fue parejo entre brazos ni entre conductas**: los tres
brazos de tratamiento (feedback estándar, meta asignada, meta elegida) sostuvieron la reducción de
velocidad en el seguimiento de 6 semanas post-intervención, pero para frenada brusca y aceleración
brusca **solo el brazo de meta asignada algorítmicamente siguió mostrando menos incidencia que el
control** — feedback estándar y meta elegida por el propio conductor dejaron de diferenciarse del
control en esas dos conductas específicas una vez retirado el incentivo. Es contraintuitivo:
dejar que el usuario elija su propio foco (autonomía, mayor buy-in esperado) no produjo el cambio
más durable — el foco impuesto algorítmicamente en una sola conducta sí. **Heurística de
decisión:** frente a cualquier programa de cambio de conducta con incentivo temporal (UBI,
adherencia a un plan de salud, cualquier variante de `lapuerta` con microincentivo), no asumir que
"dejar elegir la meta al usuario" es la palanca de durabilidad por default — vale la pena testear
si un foco único asignado, más angosto, sostiene mejor el hábito después de que el incentivo se
retira, en vez de asumirlo desde la intuición de autonomía.
- **Fuente:** F-442 (🟢A, RCT de campo nacional preregistrado NCT06101251 — mismo estudio que F-23,
  ya integrado en tesis 7; re-registrado en `_nodes/tendencias-diseno-innovacion.md` §12.4)
- **Leído a fondo:** 2026-09-03 (sciencedirect.com bloqueado por el proxy del entorno; reconstruido
  vía PubMed, TechXplore, Penn Medicine y la nota de prensa de EurekAlert indexada en buscador, que
  detallan el desglose de sostenimiento por brazo y por conducta en el seguimiento post-
  intervención que el resumen agregado de tesis 7 no capturaba)
- **Conexión razonada, no forzada:** matiza tesis 7 (el "el efecto persiste" debe leerse como
  específico de brazo y de conducta, no como un resultado parejo entre los tres brazos de
  tratamiento) sin cambiar su confianza (sigue Alta) ni su dirección — el producto sigue
  funcionando donde se adopta, el matiz es sobre cuál mecanismo de feedback sostiene qué conducta.

### 85. Un paper CHI peer-reviewed con exactitud técnica alta certifica el algoritmo, no la experiencia de usuario — son dos preguntas de investigación distintas, con distinto n necesario
F-248 (Cao, Jiang & Xia, CHI 2025) reporta 91.5%/96.9% de exactitud en etiquetado de dependencias
de su modelo de datos generativo — evaluación técnica rigurosa, full paper en el venue top de HCI.
Pero la validación de experiencia de usuario detrás de esa cifra es un estudio cualitativo de 8
participantes (5 mujeres, 3 hombres) haciendo tareas libres tras un tutorial de 15 minutos — ni
powered ni comparativo. Los propios autores plantean como pregunta de investigación "¿cómo se
compara contra interfaces de chat y apps GUI tradicionales?", pero nada en las fuentes disponibles
indica que la respondieran con una comparación formal de desempeño — la propia nota del ledger ya
lo señala (⚠️ no compara contra baseline). **Heurística de decisión:** el sello "peer-reviewed en
venue top" certifica lo que el paper efectivamente midió con rigor (aquí, exactitud algorítmica),
no cualquier otra afirmación que mencione de pasada o plantee como pregunta abierta — antes de
citar "la evidencia de generative UI ya es sólida", separar cuál mitad de la afirmación (técnica
vs. UX) tiene el n y el diseño que realmente la sostienen.
- **Fuente:** F-248 (🟢A, CHI 2025, full paper peer-reviewed)
- **Leído a fondo:** 2026-09-04 (dl.acm.org y arxiv.org bloqueados por el proxy del entorno;
  reconstruido vía dblp, el abstract indexado y búsqueda dirigida sobre la metodología del estudio
  de usuario —8 participantes, diseño de tareas libres tras tutorial de 15 minutos— que el resumen
  de una línea del ledger no detallaba)
- **Conexión razonada, no forzada:** refuerza tesis 24 (generative UI es empate técnico, no la
  ventaja que promete el marketing) con un caso adicional del mismo patrón —evaluación técnica
  fuerte, validación de UX débil— sin cambiar su confianza (ya Alta para esa lectura) ni sumar
  F-248 a su lista formal de evidencia, porque el paper mide una capacidad distinta (modelo de
  datos maleable) a las cinco fuentes ya integradas ahí.

### 86. Un "ahorro potencial" de un análisis estático de variación de precios es un techo teórico, no una proyección de ahorro realizado
F-352 (Desai, Hatfield, Hicks, Chernew & Mehrotra, Harvard Medical School) mide, con datos reales
de 697,381 afiliados comerciales de California (2013-2014), que dirigir a los pacientes que hoy
pagan sobre-la-mediana hacia el proveedor de precio mediano de su mercado ahorraría 42% en
laboratorio, 45% en imagenología y 15% en equipo médico duradero. Es un dato real y de rigor A —
pero el propio título lo declara "static analysis": la cifra es lo que se ahorraría si el steering
funcionara perfecta e instantáneamente, no lo que efectivamente se ahorraría después de fricción de
implementación (¿el paciente realmente cambia de proveedor al conocer el precio?, ¿el proveedor de
precio mediano tiene capacidad ociosa para absorber el volumen desviado sin subir su propio
precio?, ¿cuánto se mueve esa mediana si todos los pagadores empujan al mismo tiempo?). Ninguna de
esas fricciones está en la fuente ni en el ledger — esto es instinto razonado, no dato: cualquier
cifra de "ahorro potencial" de steering (aplicable al mecanismo de triaje remoto de tesis 23, o a
cualquier producto de red de proveedores de Rimac) debe presentarse como techo teórico, con una
segunda cifra —aunque sea un estimado a la baja declarado explícitamente como estimado— de cuánto
de ese techo se realiza históricamente en programas de steering ya implementados, antes de usarla
en un caso de negocio.
- **Fuente:** F-352 (🟢A, estudio académico peer-reviewed, Harvard Medical School / AJMC)
- **Leído a fondo:** 2026-09-04 (ajmc.com bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que confirma metodología —697,381 afiliados, 2013-2014, tres servicios
  shoppable— y la etiqueta "static analysis" del propio título)
- **Conexión razonada, no forzada:** matiza la lectura de "ahorro real documentado" de tesis 23
  (steering ahorra costo real) — la evidencia de que el steering *funciona* cuando se aplica sigue
  Alta por las fuentes ya citadas ahí; lo que F-352 aporta es la advertencia de no confundir esa
  evidencia de mecanismo con la magnitud de "ahorro potencial" de un análisis estático, que es un
  número distinto y mayor.

### 87. Una prueba de falsación binaria bien diseñada puede fallar si existe una tercera explicación causal que produce el mismo patrón observable sin pasar por el mecanismo que se quería aislar
F-420 fijó una condición de falsación limpia para H13 (`_nodes/tendencias-diseno-innovacion.md`
§11.8): si el reporte de Figma del 5-ago-2026 superaba claramente el guidance oficial (~40% YoY,
$348-350M) y la acción aun así no recuperaba sobre US$33, el mercado estaría descontando
disrupción por IA, no ejecución. El resultado real: Figma reportó $370.1M (+48% YoY, muy por
encima del guidance) — y la acción cayó ~16.5% en after-hours. A primera vista, la prueba parece
confirmar H13. Pero la razón que dan los propios reportes de mercado no es descuento de disrupción
por IA competidora: es compresión de margen (opex GAAP casi se duplicó interanual, de $219.7M a
$426.9M, produciendo pérdida operativa GAAP de $117.3M) más una guía de Q3 que implica
desaceleración a 36% YoY — y el propio Morgan Stanley bajó su precio objetivo a exactamente US$33
citando esas dos razones, no disrupción. **Heurística de decisión:** antes de declarar una
hipótesis de negocio confirmada por un evento de mercado, verificar si existe una explicación
causal alternativa —aquí, costo de invertir en IA propia erosionando margen, no perder terreno
frente a la IA de un competidor— que produce la misma superficie observable (beat + cae) sin pasar
por el mecanismo que la hipótesis quería aislar. H13 sigue abierta, no resuelta por este evento —
el node de tendencias es quien debe decidir cómo reencuadrarla, no este proceso diario.
- **Fuente:** F-420 (🟢A, guidance oficial ya en el ledger) + el resultado real del 5-ago-2026, no
  registrado aún como fuente propia en el ledger
- **Leído a fondo:** 2026-09-04 (investor.figma.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida —cobertura de prensa financiera sobre la reacción de la
  acción y las notas de Morgan Stanley/RBC— que confirma cifras reales y reacción de mercado)
- **Conexión razonada, no forzada:** no toca ninguna tesis de negocio de este documento (H13 vive
  en el node de tendencias, no en una tesis vigente aquí) — queda registrada la nuance para que
  `/trinidad` o `/seeker` la retomen en la próxima corrida de ese node, incluyendo el dato de que
  el resultado real de Figma aún no está registrado como fuente propia en el ledger de `cronista`.

### 88. Cuando la misma solución (disclosure) fracasa de forma documentada en un catálogo largo y heterogéneo de industrias, dejar de tratar cada caso como un problema de redacción — es la categoría de intervención la que está agotada
F-10 (Ben-Shahar & Schneider, *More Than You Wanted to Know*, ya citado en el ledger y en tesis 1
solo por su titular de "fracaso del disclosure mandatado") recorre a fondo décadas de mandatos de
"explicar mejor" — hipotecas, tarjetas de crédito, contratos de celular, avisos de privacidad,
HIPAA, consentimiento informado, garantías, pólizas de seguro — y documenta que casi todos
fracasan pase lo que pase con la calidad de ejecución: letra más grande, lenguaje más simple,
formato más corto, todo se ha probado y el patrón se repite. El mecanismo que proponen los autores
no es "falta pulir el texto" sino dos fallas estructurales simultáneas: la gente recorta
información en vez de acumularla al decidir, y "divulgar mejor" sigue siendo la palanca que un
regulador puede accionar sin pelearse con la industria — es política fácil, no política efectiva.
**Heurística de decisión:** frente a un fracaso de disclosure puntual (un glosario que no sube
conversión, un aviso de privacidad que nadie lee), la pregunta de diagnóstico correcta no es "¿cómo
lo redacto mejor la próxima vez?" sino "¿esta categoría de intervención ya fracasó en suficientes
industrias distintas como para descartarla en bloque?" — si la respuesta es sí, la inversión va
directo a la palanca s-frame (rediseñar el producto, el default o la regla) en vez de financiar la
enésima versión del mismo folleto.
- **Fuente:** F-10 (🟢A, síntesis canónica peer-reviewed; ya citado en tesis 1 y en el ledger, pero
  no leído a fondo por El Lobo hasta hoy — la vía de intuición diaria es independiente de qué tesis
  ya use una fuente como evidencia)
- **Leído a fondo:** 2026-09-05
- **Conexión razonada, no forzada:** refuerza el diagnóstico de tesis 1 (divulgación = palanca
  débil) y da el puente explícito hacia tesis 7 (s-frame > i-frame) y la intuición 73 (el i-frame
  puede ser vehículo para desviar la reforma que no conviene) — sin cambiar la confianza de ninguna
  de las dos, que ya es Alta por evidencia propia.

### 89. Medir la actitud declarada hacia la privacidad no mide la conducta real de compartir datos — el instrumento correcto para predecir conversión en un flujo de datos es la confianza situacional en el momento del pedido, no la preocupación general
F-144 (Norberg, Horne & Horne 2007 — la "paradoja de la privacidad", ya citado en tesis 13 como
evidencia del mecanismo de divulgación progresiva) tiene un hallazgo más incómodo que el que tesis
13 ya usa: la intención declarada de proteger la privacidad **no predice** el comportamiento real
de divulgación. Quien dice "me preocupa mi privacidad" en una encuesta de actitud comparte datos
igual cuando la confianza situacional (en la marca, en el momento, en el contexto del pedido) es
suficiente — y quien dice que no le preocupa a veces retiene datos si esa confianza falta. El
antecedente que sí predice conducta real es la confianza situacional, no la actitud general.
**Heurística de decisión, distinta de la de tesis 13 (que es sobre cómo pedir):** esta es sobre
cómo *medir*. Cualquier encuesta o segmento de usuarios sintéticos que use "¿te preocupa compartir
tus datos con una IA/aseguradora?" como proxy de si esa persona realmente compartirá datos en un
flujo de telemática/UBI está midiendo la pregunta equivocada — el instrumento que predice conducta
tiene que capturar confianza situacional en el momento del pedido (marca, contexto, urgencia
percibida), no actitud general hacia la privacidad. Vale como nota de cautela, no como hallazgo
nuevo que cambie una tesis: si `disposicion_compartir_datos_pricing` de `lapuerta` se calibró en
parte con datos de actitud declarada en vez de conducta observada, esa brecha actitud-conducta ya
documentada en v1.3 del modelo es precisamente la que F-144 predice que existiría.
- **Fuente:** F-144 (🟢A, peer-reviewed, canónico del campo; ya citado en tesis 13, pero no leído a
  fondo por El Lobo hasta hoy)
- **Leído a fondo:** 2026-09-05
- **Conexión razonada, no forzada:** no cambia la confianza de tesis 13 (Alta en el mecanismo) ni
  reabre la calibración de `lapuerta` — eso es decisión de `/cerrajero`, no de este proceso diario;
  queda registrada la nuance de medición para quien la retome.

### 90. El techo de correlación humano-IA del mejor instrumento LLM-juez documentado (Spearman 0.514, resumen de texto) es el límite superior de cuánto confiar en un puntaje automatizado de calidad — no el piso
F-156 (Liu et al. 2023, G-Eval, EMNLP) es el instrumento de referencia de la industria para puntuar
con IA cada respuesta individual de un sistema conversacional: razonamiento paso a paso contra
criterios explícitos, puntaje 1-5 ponderado por probabilidad de token. En la tarea de resumen
alcanzó la mayor correlación de Spearman con juicio humano entre los métodos comparados en el
paper: 0.514 — moderada, no alta. **Heurística de decisión:** ese número no es un piso de calidad
que cualquier implementación mediocre de LLM-as-judge deba superar — es el techo reportado por el
instrumento peer-reviewed más citado y mejor diseñado del campo, en la tarea donde mejor rinde.
Cualquier "puntaje de calidad: 4.2/5" que salga de un evaluador LLM sobre un agente conversacional
de seguros (triage, asesor, chatbot de Rimac) hereda como máximo ese nivel de acuerdo con un humano
real — tratarlo como proxy ruidoso de auditoría, nunca como el único gate de una decisión de
lanzamiento o escalamiento automático, sin una muestra de auditoría humana en paralelo.
- **Fuente:** F-156 (🟢A, EMNLP 2023, ampliamente adoptado)
- **Leído a fondo:** 2026-09-05
- **Conexión razonada, no forzada:** cuantifica y refuerza la intuición 20 (RAGAS/LLM-as-judge
  correlaciona modestamente con el juicio humano) con el número concreto del instrumento
  específico más citado del campo — no toca ninguna tesis de negocio de este documento.

### 91. Un benchmark de "IA vs. médicos" con N de comparación humano de un dígito es estadísticamente frágil por diseño — un solo outlier humano puede voltear el resultado
F-50 (revisión de Fraser et al. en *The Lancet* sobre el sistema de diagnóstico/triage de Babylon
Health) ya sostiene tesis 10 solo por su titular ("no ofreció evidencia convincente de desempeñarse
mejor que médicos humanos"). Leída a fondo, la crítica metodológica es más específica y más
transferible que el titular: Babylon comparó su sistema contra **siete médicos**, y el resultado
favorable a la IA era sensible a que **un solo médico** de esos siete rindiera mal — la ventaja
reportada dependía de ese outlier, no de una diferencia robusta contra el grupo. Además, los datos
de prueba fueron ingresados por los propios médicos con lenguaje clínico preciso, no por pacientes
reales en lenguaje coloquial — el escenario que un producto de triage al consumidor enfrenta en
producción — y no se corrió ninguna prueba de significancia estadística sobre la comparación.
**Heurística de decisión:** cuando un vendor (de triage IA, de un agente conversacional, de un
modelo de screening) presente un benchmark "superamos a los expertos humanos", la primera pregunta
no es la cifra de precisión — es el N y la composición del grupo de comparación humano, y si los
datos de entrada replican el uso real (usuario lego, no experto). Un N de comparación humano de un
dígito es bandera roja aunque el N de casos de prueba sea grande.
- **Fuente:** F-50 (🟢A — publicación médica peer-reviewed vía cobertura de prensa especializada; ya
  citado en tesis 10, pero no leído a fondo por El Lobo hasta hoy)
- **Leído a fondo:** 2026-09-06 (techcrunch.com y digitalhealth.net bloqueados por el proxy del
  entorno; reconstruido vía búsqueda dirigida que confirma el mecanismo de sensibilidad a outliers y
  el origen clínico de los datos de prueba, más allá del resumen agregado ya citado en el ledger)
- **Conexión razonada, no forzada:** refuerza tesis 10 con el mecanismo específico de cómo se infla
  un benchmark chico (no solo "sobreclamar sin validar") — no cambia su confianza, que ya sostiene
  la cautela.

### 92. Que un método de innovación/diseño no mida outcomes duros no es negligencia de autores individuales — es consecuencia de que el outcome de proceso (satisfacción, participación) es más barato y rápido de reportar que el resultado de servicio a largo plazo
F-252 (revisión sistemática de involucramiento público en diseño de servicios de salud, BMC 2021)
profundiza el hallazgo que el node `tendencias-diseno-innovacion.md` ya usa (H18, "silencio del
service design"): de **93 estudios** incluidos, menos de la mitad reportó algún outcome de servicio
de salud (el resto se detuvo en satisfacción o participación del proceso); de los que sí midieron
algo, la mayoría fueron de un solo sitio, sin grupo de comparación, con seguimiento corto — y los
propios autores señalan una tendencia sistemática a reportar lo que es más fácil de medir, de corto
plazo y positivo. **Heurística de decisión:** frente a cualquier metodología de diseño/innovación
(no solo co-diseño de servicios de salud) que se presente con casos de éxito, la pregunta de negocio
no es "¿por qué no midieron el outcome duro?" — es "¿el estándar de reporte de esta categoría entera
premia medir lo barato en vez de lo que importa, y quién se beneficia de que ese sea el estándar?".
Un catálogo de casos de éxito sin outcomes duros no es evidencia débil por accidente: es lo que ese
tipo de metodología produce de forma sistemática.
- **Fuente:** F-252 (🟢A — revisión sistemática peer-reviewed, 93 estudios)
- **Leído a fondo:** 2026-09-06 (bmchealthservres.biomedcentral.com y ncbi.nlm.nih.gov bloqueados
  por el proxy del entorno; reconstruido vía búsqueda dirigida que confirma el N exacto de estudios
  —93— y el sesgo de reporte hacia lo fácil de medir que señalan los propios autores, más allá del
  resumen agregado ya citado)
- **Conexión razonada, no forzada:** refuerza `research/_nodes/tendencias-diseno-innovacion.md` §9 y
  H18 con el mecanismo causal (incentivo de reporte, no negligencia); no toca ninguna tesis de
  negocio de este documento directamente.

### 93. Un canal de triage que reduce visitas a Emergencias sin subir mortalidad ni hospitalización solo prueba que es seguro dentro de un sistema cerrado — la palanca que lo logra (embebir al proveedor en el mismo call center) no se copia gratis a una red fragmentada
F-330 (Tran et al. 2023, *Health Affairs Scholar*) profundiza el hallazgo que el ledger ya resume
como "transferido, VA no aseguradora privada": el diseño es un rollout escalonado sobre >1 millón de
llamadas (2019-2022) de veteranos a la línea de triage de VA; el mecanismo específico que bajó la
tasa de visita a Emergencias subsecuente (38%→36%) fue reclasificar el tramo de "referir en 2-8
horas" en un acceso **on-demand a un proveedor virtual del mismo sistema** (mismo expediente
clínico, mismo call center, mismo incentivo institucional) en vez de un default automático a
Emergencias — sin mover mortalidad a 30 días ni admisiones hospitalarias, es decir, seguro. El
propio programa solo estuvo disponible de forma consistente en horario de oficina (8am-5pm entre
semana) en todos los sitios, lo que probablemente entierra parte del efecto. **Heurística de
decisión:** el ahorro de un canal de triage/telemedicina que "reduce ED sin subir riesgo" depende de
si quien opera el canal controla también el destino alternativo (un proveedor propio, en el mismo
sistema, con el mismo expediente) — una aseguradora que solo paga reclamos de una red de
proveedores externos no tiene esa palanca sin contratar o construir su propio telehealth embebido;
copiar la cifra de reducción de ED sin replicar el mecanismo institucional proyecta un ahorro que la
estructura del negocio no puede producir.
- **Fuente:** F-330 (🟢A — peer-reviewed, rollout escalonado, N>1,000,000 llamadas VA)
- **Leído a fondo:** 2026-09-06 (academic.oup.com y pmc.ncbi.nlm.nih.gov bloqueados por el proxy del
  entorno; reconstruido vía búsqueda dirigida que confirma el mecanismo de reclasificación del tramo
  de derivación, la ausencia de efecto en mortalidad/admisiones y la limitación de horario de
  oficina, más allá de la cifra agregada ya citada en el ledger)
- **Conexión razonada, no forzada:** matiza cómo leer evidencia de canales de triage/telemedicina
  que se cite a favor de tesis 9 (farmacia-frente-primario + triage IA) — el ahorro depende del
  control institucional sobre el destino alternativo, algo que el modelo peruano tendría que
  replicar explícitamente, no asumir; no cambia la confianza de tesis 9.

### 94. Un feedback de UBI/telemática que cubre varias conductas de riesgo a la vez rinde igual que uno enfocado en una sola conducta asignada — no hace falta sobre-diseñar personalización de una sola métrica para obtener la mejora
F-23 es el registro primario (NCT06101251, *Accident Analysis & Prevention* 2025) del mismo RCT que
F-442 ya sostiene a fondo en tesis 7 — pero el ledger solo lo cita por su titular agregado (velocidad
-11/-13%, frenada -16/-21%, aceleración -16/-25%). Leído a fondo junto a su diseño completo (4 brazos:
Observación, Feedback Estándar sobre las cuatro conductas de riesgo, Meta Asignada algorítmicamente a
una sola conducta, Meta Elegida por el propio conductor sobre una sola conducta; n=1,449 reclutados
nacionalmente, 6 semanas de baseline + 12 semanas de intervención), el hallazgo nuevo que el titular no
capturaba: los tres brazos de tratamiento **mejoraron por igual** durante la intervención — el Feedback
Estándar (cubre las cuatro conductas a la vez) no rindió peor que Meta Asignada o Meta Elegida
(enfocadas en una sola conducta). La asimetría real entre brazos que ya sostiene la intuición 84
(solo Meta Asignada sostuvo la mejora en frenada/aceleración *después* de retirar el incentivo) es un
hallazgo distinto — de **durabilidad post-incentivo**, no de **magnitud durante la intervención**.
**Heurística de decisión:** para el diseño inicial de un piloto de telemática/UBI, no hace falta
resolver primero "¿en qué conducta específica enfocamos el feedback?" — un mensaje que cubra las
conductas de riesgo relevantes a la vez ya captura la mejora completa; la pregunta de qué tan enfocado
debe estar el feedback importa recién para sostener el efecto una vez que se retira el incentivo
económico, no para lograrlo la primera vez.
- **Fuente:** F-23 (🟢A — RCT de campo nacional preregistrado, mismo NCT06101251 que F-442)
- **Leído a fondo:** 2026-09-07 (sciencedirect.com bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida — PubMed/TRID/Penn Medicine — que confirma el diseño de los cuatro brazos y
  el resultado comparativo entre ellos durante la intervención, más allá del titular agregado ya
  citado en el ledger)
- **Conexión razonada, no forzada:** distingue dos preguntas de diseño distintas dentro de tesis 7 —
  qué produce la mejora inicial (cualquier feedback multi-conducta) vs. qué la sostiene después del
  incentivo (meta asignada específica, ya cubierto por la intuición 84) — no cambia la confianza de
  tesis 7.

### 95. Que la segmentación demográfica rinda poco en servicios financieros no es un hallazgo estático — es una erosión progresiva a medida que el consumidor se vuelve más educado y letrado en medios, lo que implica que cualquier segmentación alternativa también tiene fecha de vencimiento
F-229 (Piercy, Campbell & Heinrich 2011, *Journal of Financial Services Marketing*) ya sostiene la
tesis 19 (perfilar por motivación, no por demografía) solo por su hallazgo agregado: la demografía
explica poco de preferencia de marca, compra, adopción de innovación, uso de canal y adopción
tecnológica en servicios financieros. Leído a fondo, el paper no se detiene en el resultado — da un
mecanismo causal de por qué la demografía dejó de predecir: los consumidores de la era del estudio son
más educados, más individualistas, más letrados en marketing y más sensibles a la conveniencia de
canal que los consumidores de los años 60-70, cuando la segmentación demográfica sí funcionaba mejor.
**Heurística de decisión:** la superioridad de "perfilar por motivación" sobre demografía en
`lapuerta`/Rimac no es una propiedad fija de la motivación como variable — es el resultado de que la
demografía perdió poder predictivo con la modernización del consumidor; si esa misma fuerza
(alfabetización financiera y digital creciente, más opciones de canal) sigue avanzando en el Perú
—`educacion_financiera` y `acceso_digital` del generador ya la miden—, la variable de motivación
elegida hoy también puede perder poder predictivo con el tiempo, no solo la demografía que reemplaza;
cualquier segmentación (motivacional o de otro tipo) necesita revalidación periódica contra
conducta real, no adopción permanente por haber ganado una comparación puntual.
- **Fuente:** F-229 (🟢A — paper peer-reviewed, específico de servicios financieros)
- **Leído a fondo:** 2026-09-07 (link.springer.com bloqueado por el proxy del entorno; reconstruido
  vía búsqueda dirigida — ResearchGate, The Financial Brand — que confirma el mecanismo histórico de
  erosión de la demografía como predictor, más allá del hallazgo agregado ya citado en el ledger)
- **Conexión razonada, no forzada:** matiza tesis 19 (perfilar por motivación expone punto ciego
  estructural de `lapuerta`) con una advertencia de vigencia temporal — no cambia su confianza, pero
  agrega la condición de revalidar periódicamente, no solo adoptar una vez.

### 96. La disposición simulada (sin consecuencia real) a desviar/cambiar/adoptar sistemáticamente sobreestima la disposición real cuando la decisión sí tiene efecto — advertencia directa para cualquier proyecto que valide decisiones con escenarios simulados
F-331 (TRIAGE trial, cluster RCT neerlandés) ya sostiene una lectura de tesis 9/10 solo por su
resultado agregado: 9.5% de pacientes de Emergencias desviados de forma segura a atención primaria,
2.4% de los desviados terminó hospitalizado. Leído a fondo junto al análisis post hoc de la misma
base de datos (mismo equipo, PMC9252194, "Differences in emergency nurse triage between a simulated
setting and the real world"), aparece un hallazgo que el resumen de una línea no capturaba: dentro
del propio diseño del trial, los fines de semana de control fueron un ejercicio **sin consecuencia
real** (la enfermera triaba, pero el paciente igual se quedaba en Emergencias) mientras que los de
intervención sí desviaban al paciente de verdad — y la asignación real a atención primaria (13.3%)
fue *menor*, no mayor, que la asignación teórica del ejercicio sin consecuencia (24.7%). Las mismas
enfermeras, con la misma herramienta, se volvieron más conservadoras exactamente cuando la decisión
importaba de verdad. **Heurística de decisión:** cualquier estimación de conducta (humana o de un
modelo/persona sintética) que provenga de un escenario simulado o sin consecuencia real —incluida
una simulación de `lapuerta` prediciendo si un usuario sintético desviaría gasto, cambiaría de canal
o adoptaría un producto— debe leerse como un techo optimista de la conducta real, no como una
estimación puntual válida; la brecha entre "lo que dirían/harían en un ejercicio" y "lo que hacen
cuando hay consecuencia real" no es ruido aleatorio, es un sesgo sistemático hacia menos aversión al
riesgo en el escenario sin consecuencia, documentado aquí con el mismo actor humano y la misma
herramienta como control.
- **Fuente:** F-331 (🟢A — cluster RCT peer-reviewed; su análisis post hoc, PMC9252194, mismo dataset)
- **Leído a fondo:** 2026-09-07 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida — PubMed, PMC — que confirma el diseño de fin de semana control/intervención y el
  hallazgo del análisis post hoc, más allá del resultado agregado ya citado en el ledger)
- **Conexión razonada, no forzada:** advertencia de método transferible a cualquier ejercicio de
  `lapuerta` que use un escenario simulado (sin consecuencia real para la persona sintética ni el
  usuario que la construye) para estimar una conducta que en producción sí tendría consecuencia real
  — no cambia la confianza de tesis 9/10, pero es la entrada de intuición con la aplicación más
  directa a la validación metodológica del propio generador del proyecto hasta la fecha.

### 97. Que un paper metodológico proponga un umbral operativo concreto no significa que el campo lo haya adoptado como estándar — verificar la adopción real años después, no solo la existencia de la propuesta
F-56/F-57 ya sostienen tesis 10 (correr silent trial/shadow mode 60-90 días antes de producción,
sin necesitar consentimiento) por el protocolo de tres etapas que propone Kwong et al. 2022:
desarrollo exploratorio → silent trial → evaluación clínica prospectiva. Leído F-57 a fondo, el
propio paper no incluye un estándar de cuándo repetir el silent trial (ya lo cubre la intuición 10
sobre F-56) — pero la búsqueda dirigida para reconstruirlo (Frontiers, ResearchGate y PMC bloqueados
por el proxy del entorno) encontró algo que el resumen de una línea del ledger no tenía: una revisión
de alcance publicada en *Nature Health* a inicios de 2026, coautorizada por el mismo grupo
(Kwong/McCradden), que cribó PubMed, Web of Science y Scopus 2015-2025 (891 artículos identificados,
75 incluidos) y concluye que **no existen guías formales para silent trials** en salud, con "enorme
variación" en cómo se conducen y qué métricas se reportan. Cuatro años después de proponer el
protocolo de 60-90 días, el propio autor original confirma que el campo no lo estandarizó.
**Heurística de decisión:** cuando un paper metodológico bien diseñado propone un umbral operativo
concreto, tratarlo como la mejor práctica documentada disponible, no como un estándar de industria ya
adoptado — buscar, años después, si una revisión sistemática/de alcance confirma adopción real o si
la propuesta sigue aislada; si el campo entero sigue sin estandarizar (como aquí), la implicación de
negocio es publicar el propio protocolo de validación del piloto de forma explícita y auditable, en
vez de asumir que "seguir el estándar del sector" ya cubre el riesgo regulatorio/reputacional.
- **Fuente:** F-57 (🟢A — Kwong et al. 2022, protocolo de silent trial)
- **Leído a fondo:** 2026-09-08 (frontiersin.org, researchgate.net y pmc.ncbi.nlm.nih.gov bloqueados
  por el proxy del entorno; reconstruido vía búsqueda dirigida, que además localizó una revisión de
  alcance de 2026 —no citada aún en el ledger— confirmando el hallazgo del propio autor original)
- **Conexión razonada, no forzada:** matiza tesis 10 con la advertencia de que el plazo de 60-90 días
  es la mejor práctica documentada, no un estándar de industria adoptado; no cambia su confianza
  (sigue Alta), pero refuerza la recomendación de documentar el propio protocolo del piloto
  farmacia+IA en vez de asumir que existe un consenso externo ya resuelto.

### 98. La paradoja de la privacidad no es una caja negra del comportamiento — dos experimentos de campo reales aíslan una palanca estructural replicable que mueve la divulgación sin tocar la actitud
F-142 ya sostiene tesis 13 (divulgación progresiva convierte mejor, funciona sin cambiar la actitud
real de privacidad) desde el 2026-07-20, solo por su resumen de una línea (secuenciar campos de menos
a más sensible y repartirlos en varias pantallas aumenta la divulgación). Leído a fondo (tandfonline.com
bloqueado por el proxy del entorno, reconstruido vía búsqueda dirigida), el detalle que el resumen no
capturaba: el hallazgo no viene de un experimento de laboratorio con voluntarios — viene de **dos
experimentos de campo reales**: el primero en colaboración con una empresa FinTech real (usuarios
completando un registro real, no una simulación), el segundo dentro de una comunidad real de alumni
universitarios en Facebook. Ilany-Tzur & Fink encuadran el resultado explícitamente como una forma de
reconciliar la teoría normativa de privacidad (lo que la gente dice que quiere proteger) con la
descriptiva (lo que realmente divulga) como complementarias, no en competencia: la palanca estructural
(orden + fragmentación del formulario) explica buena parte de la brecha actitud-conducta, no es una
anomalía a ignorar.
**Heurística de decisión:** ante una "paradoja actitud-conducta" documentada (la gente dice que le
importa la privacidad pero divulga igual), buscar primero si existe evidencia de **campo real** —no
solo de laboratorio— que aísle una palanca estructural del propio flujo (orden de los campos, número
de pantallas) antes de tratar la brecha como psicología individual no accionable: la palanca
estructural es más fácil de rediseñar en el producto propio que cualquier intento de cambiar la
actitud declarada del cliente.
- **Fuente:** F-142 (🟢A — Ilany-Tzur & Fink 2025, *International Journal of Electronic Commerce*)
- **Leído a fondo:** 2026-09-08 (tandfonline.com bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que confirma el diseño de dos experimentos de campo reales, más allá del resumen
  agregado ya citado en el ledger)
- **Conexión razonada, no forzada:** matiza tesis 13 con la validez ecológica del hallazgo (campo
  real, no laboratorio) y el marco teórico explícito de los autores; no cambia su confianza (sigue
  Alta), refuerza diseñar el onboarding de `disposicion_compartir_datos_pricing` con secuenciación
  estructural del formulario, no solo mensajes de confianza de marca.

### 99. Un I² de ~78% junto a una correlación "moderada" es en sí mismo el hallazgo — dice que el contexto pesa más que cualquier cifra promedio, no que el efecto sea establemente mediano
F-242 ya sostiene tesis 22 (la explicabilidad no es el factor dominante de la confianza en IA) desde
el 2026-07-27, por su hallazgo agregado: meta-análisis PRISMA de 90 estudios, correlación
explicabilidad-confianza significativa pero moderada. Leído a fondo (arxiv.org e ieeexplore.ieee.org
bloqueados por el proxy del entorno, reconstruido vía búsqueda dirigida), el dato que el resumen de
una línea no capturaba: la heterogeneidad entre los 90 estudios es alta (**I² ≈ 78%**), lo que en
términos de meta-análisis significa que la mayor parte de la variación observada entre estudios no se
explica por azar muestral — se explica por diferencias reales de contexto (tipo de tarea, tipo de
explicación, dominio de alto vs. bajo riesgo). Una correlación pooled "moderada" con heterogeneidad
tan alta no describe un efecto estable de magnitud media: describe un promedio de efectos que van de
casi nulos a fuertes según el contexto, y ese promedio no predice bien ningún caso particular.
**Heurística de decisión:** al leer cualquier meta-análisis que reporte una correlación o efecto
"moderado" como veredicto único, buscar primero el estadístico de heterogeneidad (I²/Q) antes de citar
la cifra pooled como si describiera el fenómeno en general — un I² alto invalida la pregunta "¿cuánto
ayuda la explicabilidad en promedio?" y la reemplaza por la pregunta correcta: "¿en qué contexto
específico ayuda y en cuál no?", que es exactamente la pregunta que ya guía tesis 22 (fricción
deliberada solo donde la tarea es difícil).
- **Fuente:** F-242 (🟢A — Atf & Lewis 2025, meta-análisis PRISMA, IEEE Transactions on Technology and
  Society)
- **Leído a fondo:** 2026-09-08 (arxiv.org e ieeexplore.ieee.org bloqueados por el proxy del entorno;
  reconstruido vía búsqueda dirigida que localizó el estadístico I²≈78% no citado en el resumen del
  ledger)
- **Conexión razonada, no forzada:** matiza tesis 22 con el estadístico de heterogeneidad que explica
  por qué el promedio pooled es poco informativo; no cambia su confianza (sigue Alta), confirma que
  "fricción solo en tareas difíciles" (ya vigente en tesis 22) es la lectura correcta de un
  meta-análisis altamente heterogéneo, no una simplificación de él.

### 100. La prueba social rinde más bajo incertidumbre, y compite con la norma injuntiva — no se suma a ella automáticamente
F-224 ya sostiene tesis 18 desde el 2026-07-24 (origen académico de "prueba social" para el Bloque 4
del Playbook del Asesor), citada solo por su hallazgo agregado. Leído a fondo (doi.org bloqueado por
el proxy, reconstruido vía búsqueda dirigida), el matiz de mecanismo que el resumen de una línea no
capturaba: Cialdini & Goldstein distinguen **norma injuntiva** (qué conducta está aprobada/desaprobada)
de **norma descriptiva** (qué hace típicamente la gente) como dos procesos distintos, no dos nombres
del mismo fenómeno — y el efecto de la norma descriptiva es específicamente más fuerte **bajo
incertidumbre**: la gente recurre a observar la conducta de otros para calibrar la precisión de su
propia percepción/decisión cuando no tiene certeza propia, no de forma pareja en cualquier momento de
la venta. **Heurística de decisión:** un testimonio o dato de "prueba social" en venta consultiva rinde
más si se despliega en el momento de mayor duda real del comprador (justo antes de decidir, no como
adorno permanente de folleto), y hay que auditar qué norma transmite en concreto — un testimonio que
revela sin querer "mucha gente también dudaba/postergó la decisión" es una norma **descriptiva** de
indecisión que puede pesar más que la norma **injuntiva** que el asesor quiere transmitir ("esta es la
elección correcta"); ambas conviven en la misma pieza y pueden trabajar en direcciones opuestas.
- **Fuente:** F-224 (🟢A — Cialdini, R. B. & Goldstein, N. J. 2004, revisión peer-reviewed, Annual
  Review of Psychology)
- **Leído a fondo:** 2026-09-09 (doi.org bloqueado por el proxy del entorno; reconstruido vía búsqueda
  dirigida que localizó la distinción injuntiva/descriptiva y la condición de incertidumbre, no citadas
  en el resumen del ledger)
- **Conexión razonada, no forzada:** matiza tesis 18 (Bloque 4, principio de prueba social) con la
  condición bajo la que el mecanismo realmente opera y con el riesgo de que la misma pieza active dos
  normas en conflicto; no cambia su confianza (sigue Alta).

### 101. La pericia no inmuniza contra la sobrecarga cognitiva intrínseca — cambia la estrategia, no el techo; la palanca es reducir interactividad de elementos irrelevantes, no exigir más experiencia
F-228 ya sostiene tesis 18 desde el 2026-07-24 (base académica del diagnóstico Dx3: el asesor tiene
alta carga cognitiva/emocional con poca capacidad de gestionar con calidad), citada solo por su
hallazgo agregado. Leído a fondo (onlinelibrary.wiley.com bloqueado por el proxy, reconstruido vía
búsqueda dirigida), el mecanismo exacto que el resumen no capturaba: la carga intrínseca depende de la
**interactividad de elementos** — cuántos elementos de una tarea deben sostenerse y procesarse a la vez
porque interactúan entre sí; si los elementos se pueden aprender/procesar uno por uno sin que
interactúen, la carga intrínseca es baja aunque la tarea tenga muchas partes. Novatos y expertos
resuelven distinto (el novato usa análisis medios-fines, que exige sostener meta y subobjetivos a la
vez en memoria de trabajo; el experto reconoce patrones ya esquematizados y evita ese costo), pero el
propio hallazgo de Sweller es que el desempeño se degrada **incluso en expertos** cuando la
interactividad de elementos es suficientemente alta — la pericia reduce la carga efectiva vía
automatización de esquemas, no elimina el techo que impone la interacción simultánea genuina. Trabajo
posterior del mismo autor (2010) separa la carga evitable/de diseño (extraña) de la que es inherente a
construir la habilidad (germana). **Heurística de decisión:** frente a un diagnóstico de "alta carga
cognitiva" en un rol (el asesor de venta/reclamo), la palanca correcta no es solo "más experiencia o
capacitación" — es auditar cuántos elementos deben sostenerse a la vez en el momento crítico (pantallas,
campos, objeciones simultáneas) y separar cuáles son interactividad evitable de diseño de proceso
(reducible sin costo) de cuáles son inherentes a evaluar bien la necesidad real del cliente (no
reducibles sin perder calidad de juicio).
- **Fuente:** F-228 (🟢A — Sweller, J. 1988, paper fundacional peer-reviewed, Cognitive Science)
- **Leído a fondo:** 2026-09-09 (onlinelibrary.wiley.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida que localizó el mecanismo de interactividad de elementos y la
  distinción germana/extraña, no citados en el resumen del ledger)
- **Conexión razonada, no forzada:** matiza tesis 18 (diagnóstico Dx3) con el mecanismo exacto y la
  palanca de rediseño de tarea en vez de solo capacitación; no cambia su confianza (sigue Alta).

### 102. "Sin mecanismo causal establecido" no es lo mismo que "sin mecanismos propuestos" — verificar cuál de los dos déficits aplica antes de descartar o adoptar un método con marca
F-240 ya sostiene tesis 21 desde el 2026-07-27 (ROI del design thinking debe argumentarse por
mecanismo, no por multiplicador), citada por el resumen del ledger: "los mecanismos causales del
design thinking siguen sin establecerse; predomina evidencia conceptual y anecdótica". Leído a fondo
(onlinelibrary.wiley.com bloqueado por el proxy, reconstruido vía búsqueda dirigida), el resumen de una
línea resulta impreciso en un punto que importa: Mayer & Schwemmle (2025) cribaron 1.035 publicaciones
e incluyeron 69, y de ahí **sí** extrajeron cuatro mecanismos teóricos nombrados —integración,
reencuadre, habilitación e involucramiento colaborativo— operando en cuatro niveles de impacto
(organización, equipo, individuo, sociedad). El déficit real que documentan no es "no hay mecanismos
propuestos": son dos carencias más específicas, (1) baja integración teórica profunda de cada mecanismo
y (2) escasa evaluación de impacto específica por contexto. **Heurística de decisión:** frente a
cualquier método con nombre propio (design thinking, agile, lean, etc.) que una revisión describa como
"sin mecanismo causal establecido", verificar cuál de los dos déficits aplica antes de descartar o
adoptar el método — "no hay mecanismos propuestos todavía" exige más teoría antes de invertir, mientras
que "hay mecanismos nombrados pero sin evaluación por contexto" exige pilotar el mecanismo específico
que la organización necesita (p. ej. reencuadre para redefinir un problema de cliente vs.
involucramiento colaborativo para alinear equipos internos) en el contexto propio antes de generalizar,
no descartar el método entero por la etiqueta agregada de "evidencia conceptual/anecdótica".
- **Fuente:** F-240 (🟢A — Mayer, S. & Schwemmle, M. 2025, revisión sistemática peer-reviewed,
  Creativity and Innovation Management)
- **Leído a fondo:** 2026-09-09 (onlinelibrary.wiley.com bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida que localizó los cuatro mecanismos nombrados y las dos carencias
  específicas de la revisión, más precisas que el resumen de una línea del ledger)
- **Conexión razonada, no forzada:** matiza tesis 21 con una distinción de diagnóstico (mecanismos
  nombrados pero poco integrados/testeados por contexto, no ausencia total de mecanismo) que cambia
  qué remedio pedir antes de invertir en el método; no cambia su confianza (sigue Alta).

### 103. Un hallazgo de UX que rompe la tensión fluidez/estética puede concentrarse en un segmento demográfico específico — auditar por edad antes de generalizar la palanca
F-403 ya sostiene el node de tendencias de diseño (§11.4, reformula H7): el resumen del ledger cita
fijación 33% más rápida, tarea 20% más rápida y mejor calificación estética simultánea (N=48, 10 apps,
Material 3 Expressive vs. baseline). Leído a fondo (doi.org y chi2026.acm.org bloqueados por el proxy;
reconstruido vía búsqueda dirigida, `WebSearch` sí disponible hoy), el detalle que el resumen de una
línea no capturaba: el estudio usó lentes de eye-tracking, orden aleatorizado de condición por app, y
— el dato de negocio real — **el efecto fue todavía mayor en participantes mayores de 45 años**.
**Heurística de decisión:** cuando un rediseño reporta una mejora agregada de usabilidad y estética a
la vez (sin la tensión que predice la literatura clásica), verificar primero si el efecto se concentra
en un segmento etario específico antes de tratarlo como ganancia pareja — aquí el segmento que más se
beneficia (45+) coincide con el segmento de mayor prima y mayor necesidad real en seguros de vida/salud,
lo que convierte un hallazgo genérico de HCI en una palanca de producto específicamente relevante para
el cliente de mayor valor, no solo un gusto de diseño transversal.
- **Fuente:** F-403 (🟢A — Bentley, F. et al. 2026, CHI, peer-reviewed en el venue principal de HCI)
- **Leído a fondo:** 2026-09-11 (doi.org y chi2026.acm.org bloqueados por el proxy del entorno;
  reconstruido vía búsqueda dirigida el detalle de N=48/eye-tracking/orden aleatorizado y el moderador
  de edad 45+, no citado en el resumen del ledger)
- **Conexión razonada, no forzada:** matiza el §11.4 del node de diseño/innovación con un moderador
  demográfico concreto que no cambia el hallazgo (sigue sin tensión fluidez-estética) pero sí precisa a
  qué segmento conviene priorizar el rediseño primero.

### 104. Cuando una fuente se cita solo por su aporte metodológico, releer su hallazgo sustantivo — puede traer un dato de negocio que el resumen original no capturó
F-65 ya sostiene la calibración de `disposicion_compartir_datos_pricing` de `lapuerta`, citada en el
ledger solo por su contribución de método: los datos de logfile (uso real) son más válidos que el
autorreporte para medir conducta digital de salud. Leído a fondo (ncbi.nlm.nih.gov bloqueado por el
proxy, reconstruido vía búsqueda dirigida — JMIR mHealth and uHealth, texto completo indexado), el
hallazgo sustantivo real del estudio no aparecía en el resumen de una línea: sobre un panel
representativo de ~2,500 usuarios en Hong Kong, solo el **27.5%** adoptó al menos un género de app de
salud móvil, los adoptantes tienden a ser **mujeres y de mayor educación**, y el uso se intensifica
**de noche y los fines de semana** (patrón temporal, no uso disperso parejo). **Heurística de
decisión:** cuando una fuente entra al ledger citada solo por un punto metodológico (ej. "el logfile es
más válido que la encuesta"), volver a leer cuál fue el hallazgo *sustantivo* del propio estudio —
puede contener un dato demográfico o de timing directamente aplicable que el resumen original, enfocado
en otra cosa, descartó; aquí el perfil de adopción (mujer, educada) y la ventana de uso (noche/fin de
semana) son información de canal y momento de contacto relevante para cualquier producto de salud
digital, no solo un dato de método.
- **Fuente:** F-65 (🟢A — estudio observacional peer-reviewed con datos de comportamiento real, panel de
  logfiles, Hong Kong, 2019)
- **Leído a fondo:** 2026-09-11 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que localizó el hallazgo sustantivo completo — tasa de adopción 27.5%, perfil
  demográfico y patrón temporal — no citados en el resumen de una línea del ledger)
- **Conexión razonada, no forzada:** no matiza directamente ninguna tesis numerada (F-65 sostiene
  parámetros del generador, no una tesis de negocio), pero deja instinto declarado: el perfil de
  adopción y el patrón temporal de este estudio son candidato natural a revisar si
  `research/_nodes/modelo-salud-ia-farmacias-peru.md` alguna vez necesita afinar a quién y cuándo
  dirigir el canal farmacia+triage.

### 105. Antes de fijar un default sobre una conducta que ya tiene motivación intrínseca en parte de la población, verificar que el default no quede por debajo de esa motivación
F-337 ya sostiene el mecanismo de reactancia por "desvío del asegurador" en el documento externo del
usuario, citado en el ledger por su hallazgo de framing: encuadrar al emisor de un default/recomendación
como "experto" reduce la amenaza percibida y el enojo, frente a un framing político. Leído a fondo
(sciencedirect.com bloqueado por el proxy, reconstruido vía búsqueda dirigida — SSRN/ResearchGate), un
mecanismo adicional que el resumen no capturaba: en el experimento de campo de Bruns & Perino, un
**default fijado por debajo de la motivación intrínseca del propio decisor reduce su contribución** —
un efecto que ni la recomendación ni el mandato replican en la misma magnitud; los autores concluyen que
lo que genera enojo/amenaza percibida es la **fuerza** de la intervención (default > recomendación,
mandato > default), no su opacidad, y proponen personalizar el default por las características del
decisor en vez de fijar uno único para toda la población. **Heurística de decisión:** antes de fijar un
default de comportamiento (opt-out) sobre una conducta que ya tiene motivación intrínseca en parte del
segmento (ej. un cliente que ya reporta bien su siniestro, ya paga a tiempo, ya comparte datos de
telemática por convicción), verificar que el default propuesto esté en o por encima de esa motivación —
fijarlo más abajo "para simplificar" puede específicamente desincentivar a quien ya lo hacía bien por su
cuenta, un daño que ni una recomendación ni un mandato producirían; la palanca correcta es personalizar
el default por perfil de motivación, no un default único para toda la cartera.
- **Fuente:** F-337 (🟢A — Bruns, H. & Perino, G. 2023, experimento de campo enmarcado, RCT,
  peer-reviewed, Journal of Behavioral and Experimental Economics)
- **Leído a fondo:** 2026-09-11 (sciencedirect.com bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida — SSRN working paper y ResearchGate — que confirmó el mecanismo de
  default-por-debajo-de-motivación-intrínseca y la recomendación de personalización, no citados en el
  resumen del ledger)
- **Conexión razonada, no forzada:** profundiza el mecanismo de reactancia detrás de tesis 6 (crisis del
  nudge) y del "documento externo del usuario" sobre desvío del asegurador (F-329 a F-358) con un caso
  específico — el riesgo de desincentivar al cliente ya motivado con un default mal calibrado — y
  conecta con la intuición 6 (F-230, incentivo económico contingente socava motivación ya existente):
  ambos son variantes del mismo error de diseño (tratar a todo el segmento como si partiera de
  motivación cero). No cambia la confianza de ninguna tesis numerada.

### 106. Cuando un fenómeno psicológico clásico se importa por nombre a un contexto de negocio distinto al del experimento original, verificar el mecanismo — no basta con que el nombre encaje
F-226 (Darley & Latané 1968, el estudio fundacional de "difusión de responsabilidad") ya trae en su
propia fila del ledger la nota de que fue **reemplazada** en 2026-07-25 por F-236 (Davis 1976) como
fuente de C.6 del Playbook del Asesor RIMAC ("Cuando la decisión se posterga"), por encaje cuestionable.
Leído a fondo el experimento original (doi.org bloqueado por el proxy; reconstruido vía búsqueda
dirigida — PubMed, PMC, SciRP), el detalle que la corrección de 2026-07-25 ya intuía pero sin cifras: el
diseño real fue una "emergencia" simulada por intercomunicador (una convulsión fingida) entre 72
estudiantes que no se veían ni oían entre sí, y el ritmo de ayuda cayó de **85%** (creyéndose solos) a
**62%** (grupo de tres) a **31%** (grupo de cinco) — un fenómeno sobre *extraños anónimos ante una
emergencia física*, no sobre *una pareja o familia decidiendo si comprar un seguro*. **Heurística de
decisión:** cuando una técnica de venta o diseño cita un estudio de psicología social por su nombre
("difusión de responsabilidad", "prueba social", "reciprocidad"), pedir primero el diseño experimental
exacto (¿quiénes son los actores?, ¿qué decisión se mide?, ¿qué produce el efecto?) antes de aceptar la
transferencia al contexto de negocio — el nombre de un efecto viaja mucho más fácil que su mecanismo, y
este mismo ledger ya tuvo que revertir esta cita exacta una vez que alguien comparó ambos directamente.
- **Fuente:** F-226 (🟢A — Darley, J. M. & Latané, B. 1968, *Journal of Personality and Social
  Psychology*, experimento controlado fundacional, peer-reviewed)
- **Leído a fondo:** 2026-09-12 (doi.org/10.1037/h0025589 bloqueado por el proxy del entorno;
  reconstruido vía búsqueda dirigida — PubMed/PMC/SciRP — que confirmó el diseño de intercomunicador y
  las cifras 85%/62%/31% por tamaño de grupo, no citadas en el resumen de una línea del ledger)
- **Conexión razonada, no forzada:** no abre una tesis nueva ni matiza una vigente — documenta con
  cifras exactas una corrección que el propio ledger ya había hecho por criterio cualitativo (F-226→
  F-236), y generaliza esa corrección puntual a heurística reutilizable para la próxima cita de
  psicología social "de marca" que aparezca en cualquier playbook de venta.

### 107. Un "puede backfirear por intrusividad" en el resumen a veces describe solo el canal de riesgo dentro de un efecto neto que sigue siendo positivo — verificar el efecto neto observado, no solo el mecanismo adverso aislado
F-254 sostiene la regla C10 del node de diseño/innovación (§2.2), citada en el ledger con el resumen
"el consejo personalizado con IA puede **reducir** la compra por intrusividad percibida" — una frase que,
leída sola, suena a recomendación de "no personalizar". Leído a fondo (sciencedirect.com bloqueado por
el proxy; reconstruido vía búsqueda dirigida), el hallazgo real del experimento de campo es un modelo de
**doble vía**: la respuesta personalizada (vs. humorística) de un agente de IA **sí aumentó** la
probabilidad de compra observada, por una vía positiva (atribución de utilidad/ayuda genuina) que
**domina** sobre una vía negativa que compite (preocupación por intrusividad) — el backfire es un canal
parcial que erosiona parte de la ganancia, no un efecto neto negativo. Los propios autores enmarcan el
resultado como "cuándo la personalización potencia o socava" el efecto, condicional al *framing* del
mensaje, no como un veredicto binario personalizar/no personalizar. **Heurística de decisión:** frente a
un resumen tipo "X puede backfirear/fallar por mecanismo Y", pedir el efecto neto reportado en el propio
estudio antes de usarlo como advertencia — muchos papers de mecanismo dual (positivo + negativo
compitiendo) terminan con una conclusión práctica más parecida a "hacerlo bien, no dejar de hacerlo", y
citar solo el canal adverso invierte la recomendación real del autor.
- **Fuente:** F-254 (🟢A — estudio cualitativo + experimento de campo aleatorizado, peer-reviewed,
  *Journal of Retailing and Consumer Services*, 2026)
- **Leído a fondo:** 2026-09-12 (sciencedirect.com bloqueado por el proxy del entorno; reconstruido vía
  búsqueda dirigida que confirmó el modelo de doble vía —helpfulness vs. intrusividad— y que el efecto
  neto observado en campo fue positivo, no negativo, detalle ausente del resumen de una línea del
  ledger)
- **Conexión razonada, no forzada:** matiza directamente la regla C10 citada en
  `research/_nodes/tendencias-diseno-innovacion.md` §2.2 (candidata a nota de precisión, no a reversión:
  "personalización con IA puede reducir conversión" debería leerse "el framing del mensaje decide si la
  vía de intrusividad supera o no a la vía de utilidad percibida") y es la misma familia de error que la
  intuición 55 (un correlacional no pierde crédito cuando ya controla el confusor obvio): aquí el riesgo
  es el inverso, perder crédito neto por citar solo el confusor/canal negativo.

### 108. Un riesgo que la propia empresa declara contra su moat en un S-1 es señal honesta de vulnerabilidad real, pero conviene precisar sobre qué línea de producto pesa antes de generalizarlo a toda la compañía
F-305 (S-1 de Figma) ya sostiene §4.1 del node de diseño/innovación con las cifras pre-IPO (revenue 2024
US$749M, +48%; NDR 132%) y la nota de que la propia compañía declara como factor de riesgo que la IA
baje la barrera de entrada de su categoría. El acceso directo al S-1 (sec.gov) volvió a estar bloqueado
por el proxy del entorno hoy — a diferencia de F-226 y F-254, no hubo mirror alternativo del propio
documento primario disponible vía búsqueda dirigida, así que esta entrada se apoya en cobertura
secundaria convergente (análisis de inversión, prensa especializada) que cita/parafrasea el riesgo, no en
el texto literal del filing; se declara la limitación en vez de tratarlo como verificado con el mismo
rigor que F-226/F-254. Con esa salvedad, la cobertura es consistente en un punto que el resumen de una
línea del ledger no explicitaba: el riesgo de "AI baja la barrera de entrada" se describe apuntando
específicamente al **lienzo colaborativo clásico** (el producto original de Figma, donde compiten
herramientas nativas de IA que generan diseño desde cero) — no a las líneas de expansión más recientes
(Dev Mode, Slides, Sites, Make) con las que la compañía se está diversificando. **Heurística de
decisión:** cuando una empresa declara en su propio S-1 un riesgo contra su ventaja competitiva central,
tratarlo como señal honesta y no como boilerplate legal genérico — pero antes de generalizarlo a "toda la
empresa está en riesgo por IA", verificar sobre qué línea de producto específica pesa la amenaza y cuáles
otras líneas la compañía ya está usando para diversificarse lejos de ese punto de presión.
- **Fuente:** F-305 (🟢A — dato primario SEC, Form S-1 de Figma, Inc., 2025)
- **Leído a fondo:** 2026-09-12 (sec.gov bloqueado por el proxy del entorno, sin mirror del documento
  primario disponible; reconstruido solo vía cobertura secundaria convergente — se declara como
  limitación de esta lectura, no como lectura directa del filing)
- **Conexión razonada, no forzada:** conecta con la intuición 14 (F-303, el salto de NDR de Figma no es
  moat durable hasta abrir qué línea específica lo generó) — misma disciplina aplicada al lado del
  riesgo: no generalizar una amenaza de categoría a toda la compañía sin precisar la línea de producto
  expuesta. No abre tesis de negocio nueva ni matiza una vigente numerada.

### 109. Que un promedio agregado de productividad con IA no se mueva no dice si existe un techo de habilidad donde el efecto sí se invierte — buscar el moderador de familiaridad con el objeto de trabajo, no solo con la herramienta
F-257 (RCT de METR, N=16 devs, 246 tareas) ya sostiene la regla C11 y la hipótesis H5 del node de
diseño/innovación con la cifra headline (19% más lentos con IA, mientras estimaban ser 20% más
rápidos). La lectura a fondo (arxiv.org y metr.org bloqueados por el proxy del entorno; reconstruido
vía búsqueda dirigida contra cobertura secundaria convergente — Let's Data Science, ActuIA y
extractos indexados del propio blog de METR) trae un matiz que el resumen de una línea del ledger no
capturaba: los autores testearon si la familiaridad con la herramienta (horas previas de Cursor)
explicaba el resultado y encontraron poco — 93% de los devs ya tenía experiencia previa con LLMs en
general, y no hubo efecto de aprendizaje claro en las primeras 30-50 horas de uso de Cursor
específicamente. Lo que sí parece moverse es la familiaridad con el repositorio de trabajo concreto,
y el único desarrollador del estudio con más de 50 horas acumuladas de experiencia en Cursor fue
quien mostró aceleración neta — evidencia débil (N=1) pero que los propios autores señalan como
posible techo de habilidad alto, no capturado por un promedio de 16 personas con semanas de uso.
**Heurística:** antes de leer un promedio de productividad con una herramienta nueva (IA, software,
proceso) como el efecto "real" y estable, verificar contra qué eje se midió la familiaridad — la del
operador con la herramienta genérica no es la misma variable que la del operador con el objeto
específico de la tarea (el repositorio, el cliente, el producto), y solo la segunda puede estar
mediando el resultado agregado.
- **Fuente:** F-257 (🟢A por diseño — RCT, pero preprint sin revisión por pares; N=16 devs, 246 tareas)
- **Leído a fondo:** 2026-09-13 (arxiv.org, metr.org, simonwillison.net, letsdatascience.com y
  hardforum.com bloqueados por el proxy del entorno; reconstruido vía `WebSearch` contra mirrors y
  cobertura secundaria convergente que confirman el detalle del moderador, no solo el resumen
  agregado ya citado)
- **Conexión razonada, no forzada:** matiza la regla C11/H5 del node de diseño/innovación (misma
  fuente F-257) sin bajar su confianza — el hallazgo agregado sigue de pie, pero agrega el eje de
  moderador correcto para cualquier medición interna futura de productividad con IA en Rimac (agente
  conversacional, generación de código): medir familiaridad con el dominio/caso, no solo horas de uso
  de la herramienta. Conecta con la intuición 27 (mayor alfabetización en IA correlaciona con peor
  calibración del propio desempeño asistido) como la misma familia de pregunta — cuánta experiencia
  hace falta antes de que el efecto cambie de signo.

### 110. Un headline de "preferencia" de 72% para una interfaz generada por IA puede estar promediando seis dimensiones separadas que no se mueven igual — abrir el desglose antes de tratarlo como una sola pregunta de UX resuelta
F-381 ya sostiene la confrontación de H3 en §10.1 del node de diseño/innovación como "la mejor
evidencia peer-reviewed a favor de generative UI", con la advertencia ya registrada de que la medida
central sigue siendo preferencia declarada en sesión única. La lectura a fondo (aclanthology.org y
arxiv.org bloqueados por el proxy; reconstruido vía `WebSearch` contra los repositorios espejo del
propio paper — deeplearn.org, Papers with Code, la página de proyecto de los autores) confirma que el
marco de evaluación no midió una sola "preferencia": midió seis dimensiones por separado —
Consistencia Consulta-Interfaz, Eficiencia de Tarea, Usabilidad, Aprendibilidad (Learnability),
Atractivo Estético/Estilístico y Satisfacción de la Experiencia de Interacción — y el 72% citado es el
techo de mejora en la dimensión donde generative UI más domina (tareas densas en información y
exploratorias), no un promedio parejo de las seis. **Heurística:** cuando un paper reporta una mejora
de "preferencia" o "satisfacción" de X%, buscar si detrás hay un marco multidimensional — casi
siempre lo hay en evaluación de interfaces/agentes — y pedir el desglose por dimensión antes de
repetir la cifra headline como si describiera una sola pregunta ganada; una interfaz puede dominar en
eficiencia/consistencia y perder en aprendibilidad longitudinal, justo la dimensión que más
importaría para un agente que un cliente de seguros usa una vez al año, no a diario.
- **Fuente:** F-381 (🟢A — peer-reviewed, Findings of ACL 2026)
- **Leído a fondo:** 2026-09-13 (aclanthology.org y arxiv.org bloqueados por el proxy del entorno;
  reconstruido vía `WebSearch` contra mirrors del propio paper que listan las seis dimensiones del
  marco de evaluación, detalle ausente del resumen de una línea ya citado en el ledger)
- **Conexión razonada, no forzada:** matiza directamente la tesis 24 (generative UI sube preferencia
  declarada pero falla en soporte/consistencia entre sesiones, confianza Alta) — el marco de seis
  dimensiones de F-381 es exactamente la herramienta de diagnóstico que tesis 24 necesitaría para
  separar "sube preferencia" de "sube aprendibilidad", sin que esto cambie su confianza. No abre
  tesis nueva.

### 111. Antes de citar el "efecto promedio" de un meta-análisis como la cifra final, verificar si el propio diseño ya separó ese promedio en una etapa de sesgo de publicación y otra de heterogeneidad real — no todos los meta-análisis hacen ambas
F-430 ya funda la §12.1 del node de diseño/innovación como el ancla econométrica del dominio
(elasticidad I+D→productividad ≈0,05, retorno ≈16% para una intensidad de I+D/output del 5%, sobre
1.253 estimaciones de 65 estudios primarios). La lectura a fondo (sciencedirect.com, gala.gre.ac.uk,
mpra.ub.uni-muenchen.de y papers.ssrn.com bloqueados por el proxy del entorno; reconstruido vía
`WebSearch` contra RePEc/IDEAS y el repositorio institucional de Greenwich) confirma que el método no
es un promedio simple: corre en tres etapas — (1) estadística descriptiva y funnel plots para
inspección visual de heterogeneidad/sesgo, (2) meta-regresión bivariada que separa el sesgo de
selección/publicación del "efecto" que sobrevive más allá de ese sesgo, y (3) meta-regresión
multivariada que busca las fuentes de esa heterogeneidad. El 0,05/16% citado es el resultado de la
etapa (2) — ya neto de sesgo de publicación, no el promedio crudo de la literatura. **Heurística:** es
el mismo diseño de tres etapas que Maier et al. (F-17) aplicó al nudging para desmontar el "efecto
promedio" de Mertens et al. (F-16) — antes de citar cualquier cifra de "elasticidad" o "retorno
promedio" de un meta-análisis (diseño, I+D, IA, cualquier dominio), verificar si el propio
meta-análisis corrió esa separación bivariada de sesgo-vs-efecto o si solo promedió las estimaciones
publicadas tal cual; la segunda práctica infla sistemáticamente la cifra que termina citándose en
decks internos.
- **Fuente:** F-430 (🟢A — meta-regresión jerárquica peer-reviewed, 1.253 estimaciones de 65 estudios
  primarios, con corrección de sesgo de publicación)
- **Leído a fondo:** 2026-09-13 (sciencedirect.com, gala.gre.ac.uk, mpra.ub.uni-muenchen.de y
  papers.ssrn.com bloqueados por el proxy del entorno; reconstruido vía `WebSearch` contra RePEc/IDEAS
  y la página del repositorio institucional de Greenwich, que describen las tres etapas del método —
  detalle ausente del resumen de una línea ya citado en el ledger, que solo reportaba el resultado
  final)
- **Conexión razonada, no forzada:** conecta con la intuición 81 (un veredicto de "sin efecto tras
  corregir sesgo de publicación" no es uniforme por subdominio) y con la tesis 21 (ninguna cifra
  citada globalmente de ROI de diseño resiste escrutinio de fuente primaria) — mismo chequeo
  metodológico aplicado a un dominio hermano (I+D en vez de diseño). No abre tesis nueva ni cambia
  confianza de las existentes.

### 112. Un "no superó" de framing conductual puede esconder que el brazo ganador también recibió un incentivo material — separar el framing puro del regalo antes de generalizar el fracaso o el éxito
F-357 ya sostiene, en la sección de "Documento externo del usuario", que el framing opt-out no
superó al opt-in en tasa de enrolamiento en un piloto de monitoreo remoto de presión arterial — la
entrada del ledger cierra ahí, como contraevidencia a un supuesto de diseño del proyecto RIMAC. La
lectura a fondo (jamanetwork.com y pmc.ncbi.nlm.nih.gov bloqueados por el proxy del entorno;
reconstruido vía `WebSearch` contra PubMed/PMC) agrega el número exacto y un detalle de diseño que
el resumen de una línea no capturaba: N=424 pacientes hipertensos, aleatorizados 2:2:1 en opt-in /
opt-out / control; enrolamiento 33,9% (opt-in) vs. 37,5% (opt-out) — una diferencia de 3,6 puntos
porcentuales, no significativa (IC 90%: -5,0 a 12,1 pp; p=.49). El detalle que cambia la lectura: el
brazo opt-out no fue framing puro — incluyó la entrega de un tensiómetro *antes* de la inscripción,
un incentivo material real, no solo un cambio de default. **Heurística:** cuando un "empate" o "no
superó" compara un brazo con framing solo contra un brazo con framing + regalo, el resultado es más
fuerte de lo que parece a favor de "el framing por sí solo no hace nada" — el diseño ya estaba
sesgado a favor del ganador aparente y aun así no alcanzó significancia. Antes de citar un hallazgo
de framing como derrota o victoria, verificar si el brazo "framing" viene solo o viene empaquetado
con un incentivo material adicional.
- **Fuente:** F-357 (🟢A — RCT peer-reviewed, N=424, Universidad de Pennsylvania, JAMA Network Open
  2025)
- **Leído a fondo:** 2026-09-14 (jamanetwork.com y pmc.ncbi.nlm.nih.gov bloqueados por el proxy del
  entorno; reconstruido vía `WebSearch` contra PubMed/PMC, que reproducen las cifras exactas del
  ensayo, no solo el resumen ya citado en el ledger)
- **Conexión razonada, no forzada:** matiza directamente la nota ya registrada en `codice.md`
  ("corrige una hipótesis de trabajo del proyecto RIMAC") con el número exacto y el detalle de que
  el brazo ganador tenía ventaja de diseño adicional — no abre tesis nueva ni cambia confianza de
  ninguna existente, pero endurece la lectura de cualquier propuesta futura de opt-out para el
  producto RIMAC: el listón que debe superar es aún más alto de lo que el resumen sugería.

### 113. Una revisión bibliométrica mapea qué se ha estudiado y cómo se agrupa el campo — no mide un efecto; citarla como evidencia de que "la telemática reduce el riesgo moral" salta un nivel de inferencia
F-162 está citado en el ledger como respaldo de que "los datos de telemática mejoran la selección de
riesgo, mitigan la selección adversa y eliminan el riesgo moral... aumentan rentabilidad y retención
esperadas" — fraseado como si fuera el hallazgo directo del propio estudio. La lectura a fondo
(sciencedirect.com bloqueado por el proxy; reconstruido vía `WebSearch` contra ResearchGate/PubMed/
OUCI) confirma que F-162 es una **revisión bibliométrica**: mapea 21 años de literatura sobre seguro
vehicular basado en telemática, identificando clústeres temáticos (métodos de ciencia de
datos/ML, evaluación de riesgo, precificación, factores de conducción — velocidad, frenado/
aceleración brusca, giros bruscos, distancia recorrida, hora del día, clima) y documentando que el
sector enfrenta un "círculo vicioso" de asimetría de información donde la subvención cruzada y el
riesgo moral frenan la adopción de precios basados en conducta real. Es decir: describe *qué ha
estudiado el campo y por qué el problema importa*, no mide *cuánto* reduce el riesgo moral un
programa específico — esa cifra vive en los papers primarios que la revisión cataloga (como F-23 y
F-442, que sí son RCT de campo con outcome conductual medido), no en la revisión misma.
**Heurística:** antes de citar una revisión bibliométrica/de mapeo como si fuera el hallazgo de
efecto, verificar si el paper mide un tamaño de efecto propio o solo organiza la literatura que sí
lo mide — confundir ambos infla la aparente cantidad de evidencia primaria detrás de una tesis sin
que haya un estudio nuevo real.
- **Fuente:** F-162 (🟢A — revisión bibliométrica peer-reviewed, ScienceDirect 2023)
- **Leído a fondo:** 2026-09-14 (sciencedirect.com bloqueado por el proxy del entorno; reconstruido
  vía `WebSearch` contra ResearchGate, PubMed y OUCI, que describen el alcance y método de mapeo del
  review, ausente del resumen de una sola línea ya citado)
- **Conexión razonada, no forzada:** afina la base de evidencia de la tesis 7 (s-frame > i-frame,
  caso UBI) y de la intuición 94 (F-23) — el peso causal real de "la telemática reduce el riesgo
  moral" sigue viniendo de los RCT primarios ya citados (F-23, F-442), no de F-162; no cambia la
  confianza de tesis 7 (sigue sostenida por los RCT), pero corrige cómo debe describirse la función
  de F-162 en cualquier cita futura: contexto de campo, no evidencia de efecto.

### 114. Un análisis académico que llama "reconfirmación de viabilidad de mercado" a una adquisición está leyendo el precio que un comprador pagó, no el desempeño operativo del modelo que compró — la misma distinción que el proyecto ya aplica a los exits de insurtech
F-115 está citado en el ledger como "análisis académico de por qué la adquisición valida el modelo
de pago basado en valor para atención primaria como viable para inversión de capital privado". La
lectura a fondo (cambridge.org bloqueado por el proxy; reconstruido vía `WebSearch` contra
ResearchGate y cobertura del cierre del deal) confirma el hecho central: CVS Health pagó
US$10.600M por Oak Street Health (anunciado feb-2023, cerrado may-2023), y los fondos de capital
privado Newlight Partners y General Atlantic, junto con miembros de su directorio, poseían ~45% del
capital común de Oak Street al momento de la venta — es decir, la "validación" documentada es el
precio de salida que un comprador estratégico estuvo dispuesto a pagar a sus dueños de PE, no una
métrica operativa del modelo (costo médico por miembro, tasa de reingreso, margen de suscripción)
medida de forma independiente. El propio artículo se posiciona como análisis de política/derecho
sobre qué efectos en cadena tendrá esto sobre futuras compras de PE en salud — es interpretación
normativa de un evento de M&A, no medición de desempeño. **Heurística:** un exit (adquisición, IPO,
ronda) mide cuánto vale algo *para el comprador en ese momento*, no si el negocio genera margen
sostenible — es exactamente la distinción que el proyecto ya aplica a la compra de Next Insurance
por Munich Re/ERGO (F-452: "es un exit, no evidencia de rentabilidad propia") y a las rondas de
financiamiento de Lovable (F-426/F-427); aquí aparece en salud value-based, no en insurtech,
confirmando que es un error de lectura transferible entre dominios, no específico de un sector.
- **Fuente:** F-115 (🟢A — artículo peer-reviewed, American Journal of Law & Medicine, 2023)
- **Leído a fondo:** 2026-09-14 (cambridge.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` contra ResearchGate y cobertura del cierre de la adquisición — Healthcare Dive, Fierce
  Healthcare —, que confirman el monto, la fecha y la participación accionaria de los fondos de PE,
  detalle ausente del resumen de una línea ya citado)
- **Conexión razonada, no forzada:** conecta con el principio ya aplicado en el node de innovación a
  F-452 (adquisición de Next Insurance) y F-426/F-427 (rondas de Lovable) — "exit ≠ desempeño
  operativo" — y con tesis 17 (la utilidad real vive en farmacia/PBM, filing SEC primario) que ya
  exige evidencia de utilidad operativa auditada, no de valuación de transacción; no abre tesis nueva
  ni cambia confianza de ninguna existente, pero añade un tercer dominio (salud value-based) al
  patrón ya documentado en dos.

### 115. Arrow 1963 identifica fallas de mercado en salud pero no concluye que eso justifique intervención estatal — el ledger lo cita solo como "teoría canónica", sin la distinción que separa el diagnóstico de la receta
F-83 está citado en el ledger solo como "teoría canónica detrás del seguro de salud" — cita de
autoridad sin matiz. La lectura a fondo (pmc.ncbi.nlm.nih.gov bloqueado por el proxy; reconstruido
vía `WebSearch` contra PubMed, JSTOR/Columbia Scholarship Online y comentario económico secundario
convergente, incluida una lectura crítica del Cato Institute/Econlib que Cato mismo tiene bloqueado
en este entorno pero que aparece citada y parafraseada en otras fuentes) confirma la estructura de
cuatro partes del artículo (alcance del sector, características especiales de la atención médica,
consideraciones dentro de la industria, comparación con un sistema ideal) y su argumento central:
incertidumbre, riesgo moral y la asimetría de confianza médico-paciente-asegurador alejan el mercado
de salud del ideal competitivo. El matiz que el resumen de una línea del ledger no captura: la
lectura secundaria coincide en que Arrow **no** concluye que una falla de mercado justifique
automáticamente intervención estatal — señala explícitamente que la intervención no de mercado a
veces *amplía* la brecha entre producto real y potencial, y buena parte de la literatura de política
pública que invoca su autoridad para argumentar a favor de regulación está citando una conclusión
que el texto original no cierra por sí solo. **Heurística:** cuando un paper fundacional se invoca
como autoridad para una conclusión de política, verificar si esa conclusión es del propio autor o
una atribución que otros citantes le pegaron después — el diagnóstico (hay falla de mercado) y la
receta (por tanto el Estado debe intervenir así) son dos afirmaciones separadas, y la segunda no se
sigue automáticamente de la primera.
- **Fuente:** F-83 (🟢A — peer-reviewed, American Economic Review, tratamiento teórico fundacional)
- **Leído a fondo:** 2026-09-15 (pmc.ncbi.nlm.nih.gov bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` contra PubMed, JSTOR/Columbia Scholarship Online y cobertura
  económica secundaria que describe tanto la lectura estándar como la controversia sobre su uso
  como autoridad regulatoria — no tuve acceso al texto primario completo, así que esta entrada se
  apoya en comentario secundario convergente sobre el argumento, declarado como límite de esta
  lectura, no como verificación directa del artículo)
- **Conexión razonada, no forzada:** no abre tesis nueva ni cambia la confianza de ninguna
  existente (F-83 sigue sosteniendo la base teórica de por qué la confianza y la asimetría de
  información son centrales en seguros de salud), pero es una advertencia directa para cualquier
  argumento propio del proyecto que use "falla de mercado" como atajo retórico hacia "por tanto
  regulación/intervención" sin especificar el mecanismo — el mismo tipo de salto de inferencia que
  la intuición 113 (F-162) ya marcó entre "mapear un campo" y "medir un efecto".

### 116. El megastudy de Milkman (F-20) tiene alta validez interna para rankear 54 diseños en una sola población/outcome — pero por diseño no dice si el ganador migra a un contexto distinto; la "receta" que tesis 7 usa como prior sigue siendo un prior, no un resultado ya transferido
F-20 ya tiene una lectura detallada en el ledger (bajo tesis 7): el diseño ganador fue un
microincentivo (~US$0.09) dirigido al momento de recaída, no un recordatorio genérico, y eso se usa
como "prior accionable para el primer experimento propio". La lectura de hoy agrega la limitación
metodológica que ese resumen no cubre (reconstruida vía `WebSearch` contra PubMed, una guía
metodológica de los propios autores de megastudies — Milkman et al., "A Guide to Megastudies",
PNAS Nexus 2022 — y cobertura secundaria de NIH/Penn Today): un megastudy por definición compara
muchos diseños **en la misma población, el mismo outcome objetivo y la misma duración** — eso le da
validez interna fuerte para decir "cuál de estos 54 ganó aquí", pero la propia literatura
metodológica lo describe como una forma de "expedición de pesca" con poca construcción de teoría, y
señala que los megastudies existentes todavía no han producido avances claros en entender *para
quién* funciona mejor cada tratamiento (heterogeneidad). **Heurística:** un megastudy resuelve el
problema de "cuál diseño gana" dentro de su propia población/outcome con mucha más fuerza que
cualquier estudio único — pero extrapolar el diseño ganador (aquí, asistencia a gimnasio) a un
dominio distinto (aquí, conversión/renovación de seguros) es una hipótesis nueva que hereda cero
validez interna del estudio original; el "prior accionable" ya declarado en el ledger es la lectura
correcta (probarlo, no asumirlo), y esta entrada documenta *por qué* ese prior necesita su propio
experimento antes de tratarse como receta.
- **Fuente:** F-20 (🟢A — megastudy peer-reviewed, Nature 2021)
- **Leído a fondo:** 2026-09-15 (nature.com bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` contra PubMed, la guía metodológica de los propios autores y cobertura de NIH/Penn
  Today que describen método, resultados exactos y las limitaciones que la nota propia de los
  autores reconoce, no solo la cifra agregada ya citada)
- **Conexión razonada, no forzada:** afina tesis 7 (evidencia F-16 a F-21) sin bajar su confianza
  (sigue Alta) — el matiz ya existente ("prior accionable para el primer experimento propio") queda
  reforzado con la razón metodológica explícita de por qué es un prior y no un resultado, y conecta
  con el patrón que la intuición 111 (F-430) ya aplicó a meta-análisis: verificar qué separa el
  propio diseño del estudio antes de tratar su cifra líder como transferible.

### 117. El propio survey de Pitthan & De Witte (F-3) junta dos mecanismos distintos bajo "sesgos que causan infraseguro" — mal cálculo de probabilidad (arreglable con información) y ponderación distorsionada de probabilidad (de preferencia, no de información) — y la receta de alfabetización financiera que recomienda solo ataca al primero
F-3 ya sostiene tesis 14 (miopía + narrow framing) por la revisión profunda de `cronista` del
2026-07-21. La lectura de hoy (sciencedirect.com y el repositorio de Maastricht bloqueados por el
proxy; reconstruido vía `WebSearch` contra RePEc/IDEAS y cobertura secundaria que resume el
articulado completo) agrega un matiz que esa revisión no capturó: el propio resultado del survey
describe que los sesgos motivan el infraseguro "a través de una ponderación de probabilidad
subóptima **o** una estimación equivocada del riesgo" — dos vías causales distintas presentadas
como si fueran intercambiables. La estimación equivocada es un problema de información (el
consumidor no sabe el riesgo real) y sí es lo que la alfabetización financiera puede corregir — es
la receta que el propio paper recomienda. Pero la ponderación de probabilidad distorsionada (la raíz
de prospect theory: sobreponderar sistemáticamente riesgos raros y vívidos, subponderar los
silenciosos) es un problema de **preferencia**, no de información — nadie corrige cuánto pesa
subjetivamente una probabilidad solo dándole al consumidor el dato correcto. **Heurística:** cuando
un survey agrupa varios sesgos bajo una sola causa ("infraseguro por sesgo") y receta una sola
solución ("más educación financiera"), verificar si todos los sesgos listados comparten el mismo
tipo de falla (información vs. preferencia) — si no, la receta única resuelve solo una parte del
problema que dice resolver.
- **Fuente:** F-3 (🟢A — paper peer-reviewed, *Journal of Behavioral and Experimental Finance*,
  2021)
- **Leído a fondo:** 2026-09-15 (sciencedirect.com y cris.maastrichtuniversity.nl bloqueados por el
  proxy del entorno; reconstruido vía `WebSearch` contra RePEc/IDEAS y cobertura secundaria del
  survey completo, que describe el listado de sesgos y la conclusión de doble vía causal ausente
  del resumen de una línea ya citado)
- **Conexión razonada, no forzada:** es evidencia adicional, no contradictoria, para tesis 1
  (divulgación es palanca de conversión débil) — sostiene el escepticismo de tesis 1 hacia
  "glosario/explicador" con un mecanismo más preciso: parte del infraseguro que F-3 documenta es
  por definición no arreglable con más información, porque la vía causal es de preferencia, no de
  conocimiento; no cambia la confianza de tesis 1 (sigue Alta) ni la de tesis 14, pero deja escrito
  el porqué antes de que alguien proponga "más educación financiera" como solución completa citando
  F-3 como respaldo.

### 118. Los mitigadores documentados del sesgo de automatización no son "capacitar mejor" — son decisiones de diseño puntuales del sistema y una estructura de rendición de cuentas
El ledger cita a Goddard et al. (F-60) solo por su tasa agregada (5-7%, con confianza en el
sistema y dificultad de tarea como mediadores) como benchmark externo para medir la tasa de
anulación del farmacéutico en el piloto de triage. La lectura a fondo (academic.oup.com y
pmc.ncbi.nlm.nih.gov bloqueados por el proxy; reconstruido vía `WebSearch` contra Semantic
Scholar, ResearchGate y cobertura secundaria que resume mediadores y mitigadores) trae el hallazgo
accionable que el resumen de una línea no capturó: los mitigadores identificados no son genéricos
("entrenar más") sino palancas concretas de diseño — (a) hacer responsable al usuario
específicamente de la **exactitud de su decisión final** (no solo de su desempeño general) reduce
la tasa de sesgo medida; (b) el formato de salida importa: presentar el output del sistema como
información/dato en vez de como una recomendación directa reduce la sobre-confianza; (c) la
posición de la sugerencia en pantalla y si se muestra el nivel de confianza actualizado del sistema
también mueven la tasa. **Heurística:** para el piloto farmacia+triage IA (tesis 9/10), esto es una
especificación de producto, no una campaña de capacitación — el output de la IA debe presentarse
como señal informativa (no veredicto), el farmacéutico debe quedar registrado como responsable de
la decisión final con su propia exactitud medida (no diluida en "así lo dijo el sistema"), y el
sistema debe exponer su nivel de confianza en cada caso.
- **Fuente:** F-60 (Goddard, Roudsari & Wyatt 2012, *JAMIA*, revisión sistemática peer-reviewed)
- **Leído a fondo:** 2026-09-16 (academic.oup.com y pmc.ncbi.nlm.nih.gov bloqueados por el proxy
  del entorno; reconstruido vía `WebSearch` contra Semantic Scholar, ResearchGate y cobertura
  secundaria que detalla mediadores/mitigadores ausentes del resumen ya citado)
- **Conexión razonada, no forzada:** matiza tesis 10 (riesgo de sobreclamar precisión clínica en
  triage con IA) y conecta con intuición 53 (fallas simétricas del triaje) sin abrir tesis nueva ni
  cambiar ninguna confianza.

### 119. El propio paper metodológico más citado de CFIR enseña, con su propio ejemplo, a reorganizar el framework alrededor de dónde vive la señal real, no a aplicarlo con la taxonomía de fábrica
El ledger cita a Damschroder et al. (F-64) solo por su función genérica (5 dominios, "explica el
por qué detrás del qué" que complementa a RE-AIM). La lectura a fondo (ncbi.nlm.nih.gov bloqueado
por el proxy; reconstruido vía `WebSearch` contra Semantic Scholar, ResearchGate y ScienceOpen)
muestra que el aporte real del paper — la versión "simplificada" de CFIR, la más citada para uso
pragmático — es un ejemplo concreto de tres adaptaciones estructurales que los propios autores
hicieron sobre el framework al aplicarlo a un sistema de salud real: (a) ascendieron "necesidades y
recursos del paciente" — sub-constructo enterrado dentro de "contexto externo" en la versión
original de CFIR — a su propio dominio de primer nivel, porque ahí concentraron la señal real al
codificar sus datos; (b) partieron "contexto interno" (que CFIR trata como bloque monolítico) en
tres capas jerárquicas que replican la estructura real del sistema que estudiaban (clínica piloto /
clínicas pares / sistema de salud completo); (c) redefinieron varios constructos para su contexto
específico. **Heurística:** al aplicar CFIR (o cualquier framework de implementación) al piloto
farmacia+triage IA en Perú, no corresponde usar la jerarquía de dominios de fábrica — corresponde
hacer lo mismo que hizo el propio paper metodológico: subir "necesidades/recursos del paciente
peruano" (acceso, confianza, alfabetización) a dominio propio si ahí concentra la señal, y partir
"contexto interno" en capas que repliquen la jerarquía real (farmacia local / cadena de farmacias /
red de derivación MINSA-SBS) en vez de tratarlo como un bloque uniforme.
- **Fuente:** F-64 (Damschroder et al., paper metodológico peer-reviewed ampliamente adoptado)
- **Leído a fondo:** 2026-09-16 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido
  vía `WebSearch` contra Semantic Scholar, ResearchGate y ScienceOpen, que detallan las tres
  adaptaciones estructurales ausentes del resumen ya citado)
- **Conexión razonada, no forzada:** conecta con tesis 9 (tracción real del modelo
  farmacia+triage) y tesis 10 sin cambiar su confianza — es una nota de método de implementación,
  no evidencia de negocio nueva.

### 120. Que el gatekeeping no muestre demora medible en la derivación no descarta que sí empeore el desenlace más grave — la vía causal puede no ser el tiempo
El ledger cita esta revisión sistemática (F-110) solo por su veredicto agregado ("evidencia mixta,
preocupación de diagnóstico tardío en cáncer"). La lectura a fondo (pmc.ncbi.nlm.nih.gov bloqueado
por el proxy; reconstruido vía `WebSearch` contra PubMed y *British Journal of General Practice*)
precisa el hallazgo de forma más incómoda: de 25 estudios elegibles (sobre 4.899 cribados), la
revisión encontró que la **supervivencia** de pacientes con cáncer bajo esquemas de gatekeeping fue
significativamente menor que en acceso directo — pero, en la misma revisión, el gatekeeping de
atención primaria **no** se asoció de forma general con demora en la derivación. Es decir, el
mecanismo que produce peor supervivencia no pasa, según esta evidencia, por "tardan más en
derivar" — probablemente pasa por la exactitud diagnóstica del propio gatekeeper en la puerta de
entrada, un canal de riesgo distinto al de la velocidad. Además, la satisfacción del paciente fue
sistemáticamente menor bajo gatekeeping aunque el sistema "funcione" en costo/utilización (menos
hospitalizaciones, menos uso de especialista, más visitas de atención primaria). **Heurística:**
para el piloto farmacia+triage IA (tesis 9/10), medir "tiempo hasta derivación" como proxy único de
seguridad no basta — hay que medir directamente la exactitud diagnóstica del triage en la puerta de
entrada, porque ahí es donde esta evidencia concentra el daño real (cáncer), no en la demora.
- **Fuente:** F-110 (revisión sistemática peer-reviewed, *British Journal of General Practice* /
  PMC, 2019)
- **Leído a fondo:** 2026-09-16 (pmc.ncbi.nlm.nih.gov bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` contra PubMed y BJGP, que separan el hallazgo de supervivencia del de
  demora en la derivación, ausente del resumen agregado ya citado)
- **Conexión razonada, no forzada:** conecta con intuición 53 (fallas simétricas del triaje) y con
  tesis 10; matiza sin cambiar confianza.

### 121. Igualar la métrica principal de un canal automatizado no iguala automáticamente el valor total que aportaba el canal humano que reemplaza
El ledger ya usa a F-44 (Milford, *Bioethics* 2024) dentro de tesis 10 para un punto específico
de triage clínico: un chatbot médico puede alcanzar precisión diagnóstica comparable a un médico
humano y aun así producir peor outcome de salud, porque la relación médico-paciente aporta
percepción y observación clínica que la consulta automatizada pierde — un insumo que la métrica
de "precisión" nunca capturó, ni lo hará por más que suba. Esa lectura ya vive en tesis 10; la
heurística de hoy generaliza el mecanismo fuera de ese caso puntual: cualquier decisión de
"automatizar el canal X porque el modelo empata al humano en la métrica Y" está asumiendo, sin
probarlo, que Y agota lo que el humano aportaba. **Heurística:** antes de sustituir un canal
humano por uno automatizado con métrica equivalente, listar explícitamente qué otros insumos del
canal humano quedan fuera de esa métrica (relación, observación, contención emocional, señal
implícita) y decidir si el caso de uso los necesita — "empatar en precisión" no es lo mismo que
"empatar en valor".
- **Fuente:** F-44 (Milford, S.R., *Bioethics* 2024, artículo crítico/teórico peer-reviewed)
- **Leído a fondo:** 2026-09-17 (ncbi.nlm.nih.gov y pmc.ncbi.nlm.nih.gov bloqueados por el proxy
  del entorno; reconstruido vía `WebSearch` contra Wiley Online Library/PubMed, que precisan el
  mecanismo — doctor-patient relationship como vía causal a outcome, no solo "evaluar por
  outcomes" en abstracto — ausente del resumen de una línea ya citado en tesis 10)
- **Conexión razonada, no forzada:** generaliza el mecanismo que ya sostiene tesis 10
  (farmacia+triage IA) a cualquier decisión futura de sustitución canal humano→IA del proyecto
  (asesor, agente conversacional de reclamos), sin cambiar ninguna confianza.

### 122. Un diseño de prueba elegido primero por su ventaja ética no exime de justificar por qué el diseño más riguroso no era viable
F-58 (Hemming & Taljaard 2020, *International Journal of Epidemiology*) ya matiza tesis 10 con
su hallazgo central: el stepped-wedge está en mayor riesgo de sesgo que el cluster-RCT paralelo
clásico. La lectura a fondo de hoy agrega la recomendación normativa que el resumen ya citado no
traía: los propios autores son explícitos en que, donde un CRT paralelo es logísticamente
factible, es el diseño preferido — el stepped-wedge existe para cuando no lo es, y ese cambio de
diseño paga un costo real (confusión temporal, análisis más complejo), no es un upgrade gratis
por ser "más ético". **Heurística:** cuando un equipo elige un diseño de evaluación por su
ventaja ética o política antes que por su rigor (nadie se queda sin la intervención), exigir que
el memo de diseño declare explícitamente por qué el diseño más riguroso no era factible — no
presentar la opción éticamente más cómoda como la metodológicamente superior por default.
- **Fuente:** F-58 (Hemming, K. & Taljaard, M., revisión metodológica peer-reviewed)
- **Leído a fondo:** 2026-09-17 (academic.oup.com y ncbi.nlm.nih.gov bloqueados por el proxy del
  entorno; reconstruido vía `WebSearch` contra Research Outreach y NIH Office of Disease
  Prevention, que confirman la recomendación "si el paralelo es viable, es el preferido" ausente
  del resumen de una línea ya citado en tesis 10)
- **Conexión razonada, no forzada:** conecta con tesis 9/10 (piloto farmacia+triage) e intuición 71
  (F-59, verificar tendencia temporal de un stepped-wedge ya corrido); esta es la pregunta previa
  de diseño (elegir el diseño antes de correrlo), no la de auditoría posterior. Sin cambio de
  confianza.

### 123. La fricción que reduce la sobre-confianza en una recomendación de IA cuesta satisfacción declarada, y el ahorro no se reparte parejo entre usuarios
F-245 (Buçinca, Malaya & Gajos 2021, *PACM HCI* / CSCW) prueba que las *cognitive forcing
functions* (obligar a decidir antes de ver la recomendación de la IA, forzar razonamiento
explícito) reducen la sobre-confianza mucho más que solo explicar la recomendación (XAI) — pero
el propio estudio encuentra un trade-off explícito: la gente calificó peor, en confianza y
preferencia subjetivas, justo los diseños que más redujeron su sobre-confianza real, porque los
percibió como más demandantes cognitivamente. Además, el beneficio no es parejo: quienes tienen
mayor "necesidad de cognición" (Need for Cognition) se benefician más de la fricción; para
quienes tienen menos, el costo de satisfacción puede no venir acompañado de la misma mejora de
calibración. **Heurística:** evaluar una intervención anti-sobreconfianza en IA (triage,
suscripción, fraude, `lapuerta`) por dos ejes separados, nunca uno solo — calibración/desempeño
real Y satisfacción/preferencia declarada — porque el diseño que gana en el primero
sistemáticamente pierde en el segundo, y ese trade-off puede no ser uniforme por segmento de
usuario.
- **Fuente:** F-245 (Buçinca, Z., Malaya, M.B. & Gajos, K.Z., *PACM HCI* / CSCW 2021,
  peer-reviewed)
- **Leído a fondo:** 2026-09-17 (dl.acm.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` contra la página del propio grupo de investigación (eecs.harvard.edu/~kgajos) y
  ResearchGate, que precisan el trade-off satisfacción-vs-desempeño y la moderación por Need for
  Cognition, ausentes del resumen de una línea ya citado)
- **Conexión razonada, no forzada:** mismo clúster de investigación (Gajos/Buçinca, HCI de
  decisión asistida por IA) que ya sostiene intuición 18 (F-243, verificabilidad como condición
  para que explicar rinda) e intuición 42 (F-246, sobreconfianza como costo-beneficio
  estratégico) — añade el costado de costo en satisfacción y su heterogeneidad por segmento, que
  ninguna de las dos anteriores había registrado. Sin cambio de confianza en ninguna tesis.

### 124. Un solo estudio de triage puede reportar cuatro métricas de desempeño que no se mueven juntas — exigir las cuatro antes de aceptar el resumen de una sola cifra
El resumen ya citado en el ledger para F-42 (Omaolo, Finlandia) y ya matizado en tesis 10 solo
trae dos números: 97.6% de evaluaciones "seguras" y 53.7% de coincidencia exacta con el triage de
enfermería. La lectura a fondo de hoy agrega dos métricas más que el resumen no capturaba:
sensibilidad de 62.6% y especificidad de 69.2% (clasificación binaria urgente/no-urgente, un
corte distinto del nivel exacto de triage), y una cuarta — 66.6% de acierto cuando se permite un
nivel de conservadurismo extra (sobre-triar un escalón, no subestimar). Las cuatro cifras
describen el mismo sistema y ninguna es "la" métrica de desempeño: seguridad (97.6%) y precisión
exacta (53.7%) ya se sabía que divergían; ahora sensibilidad/especificidad (62.6%/69.2%) muestran
que el sistema es más conservador que discriminante, y la versión tolerante (66.6%) revela cuánto
del error "real" es sobre-triage defendible, no error puro. **Heurística:** ante cualquier
sistema de triage o clasificación de riesgo (clínico, de suscripción, de fraude) que reporte una
sola cifra de "precisión" o "seguridad", pedir las cuatro lecturas — exact-match, tolerante a un
nivel de conservadurismo, sensibilidad/especificidad al corte que importa, y % sin compromiso de
seguridad — porque un vendor puede citar legítimamente la más favorable sin mentir en ninguna.
- **Fuente:** F-42 (estudio de validación de instrumento, Omaolo/Finlandia, peer-reviewed en JMIR
  Human Factors 2024)
- **Leído a fondo:** 2026-09-18 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido
  vía `WebSearch` contra JMIR Human Factors y University of Helsinki Research Portal, que precisan
  sensibilidad/especificidad y la accuracy tolerante a un nivel, ausentes del resumen de una línea
  ya citado en tesis 10 y en `research/fuentes/revision_profunda.md`)
- **Conexión razonada, no forzada:** profundiza tesis 10 (triage IA + farmacias) sin cambiar su
  confianza — añade el desglose metodológico de la fuente que la propia revisión profunda de
  `cronista` (2026-07-29) ya usó, pero solo con dos de las cuatro cifras disponibles.

### 125. La robustez de un "LLM-as-judge" ante manipulación adversarial depende del modelo juez elegido, no es una propiedad fija del método
El ledger cita a F-159 (MT-Bench/Chatbot Arena) solo como la metodología exacta de "banco fijo de
preguntas + LLM juez", con sus sesgos documentados en general (posición, verbosidad,
auto-favorecimiento). La lectura a fondo agrega la magnitud que el resumen no traía: en el ataque
de verbosidad diseñado por los propios autores (reformular una lista de 5 ítems en 10 sin agregar
contenido), Claude-v1 y GPT-3.5 fallan (prefieren la respuesta inflada) más del 90% de las veces,
mientras GPT-4 falla solo el 8.7% — una diferencia de más de 10x en robustez ante el mismo ataque.
En acuerdo con humanos, GPT-4 iguala el nivel de acuerdo humano-humano (>80%); los jueces más
débiles no. **Heurística:** cuando un proveedor o un proyecto propio dice "usamos LLM-as-judge
para evaluar calidad", la pregunta que decide si el número es confiable no es "¿usan LLM-as-judge
o no?" sino "¿qué modelo hace de juez?" — la elección del juez mueve la robustez por un orden de
magnitud, no un matiz marginal; un pipeline de evaluación (de un agente conversacional de seguros,
por ejemplo) que cambie de juez sin re-validar puede pasar de confiable a manipulable por el mero
cambio de modelo.
- **Fuente:** F-159 (Zheng, L. et al. 2023, NeurIPS, peer-reviewed)
- **Leído a fondo:** 2026-09-18 (arxiv.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` contra el PDF indexado y cobertura secundaria convergente, que precisan las
  magnitudes exactas de sesgo de verbosidad por modelo, ausentes del resumen de una línea ya
  citado en `research/_nodes/evaluacion-calidad-agentes-conversacionales-ia.md`)
- **Conexión razonada, no forzada:** afila intuición 20 (F-151, RAGAS correlaciona ~0.55 con
  juicio humano) e intuición 90 (F-156, techo de correlación 0.514 de G-Eval) — ambas ya
  establecían que ningún juez automatizado es un piso confiable; esta agrega que además el piso
  varía por diseño según qué modelo se use como juez, un eje que ninguna de las dos anteriores
  había cuantificado. Sin cambio de confianza en ninguna tesis (no hay tesis de negocio sobre
  evaluación de agentes conversacionales todavía, solo el node de referencia).

### 126. Los predictores canónicos de éxito de producto nuevo de un meta-análisis de 2001 pueden tener menos poder hoy — verificar si existe una "secuela" antes de citar la magnitud original
F-433 (Henard & Szymanski 2001) es la fuente canónica, todavía vigente, de los cinco predictores
con mayor tamaño de efecto sobre el éxito de un producto nuevo: ventaja del producto, potencial de
mercado, ajuste a la necesidad del cliente, calidad de las tareas de predesarrollo y recursos
dedicados. La lectura a fondo agrega dos matices que el resumen de una línea no traía: (1) las
relaciones predictor-desempeño varían según si el desempeño se midió de forma subjetiva u
objetiva, y según quién reportó (dirección senior vs. gerencia de proyecto) — el mismo predictor
rinde distinto según el instrumento de medición, no solo según el producto; y (2) un meta-análisis
posterior que actualiza este mismo campo encontró tamaños de efecto **sistemáticamente más
débiles** que los de Henard & Szymanski, con evidencia de erosión progresiva de estos factores de
éxito "comunes" a lo largo del tiempo. **Heurística:** citar un meta-análisis canónico como
"todavía vigente" (por ejemplo, para justificar dónde invertir en un producto nuevo de seguros)
sin buscar si existe una actualización o réplica posterior es una laguna verificable en minutos —
la magnitud original puede seguir siendo la mejor evidencia direccional disponible y aun así estar
sobreestimando el efecto esperado hoy.
- **Fuente:** F-433 (Henard, D.H. & Szymanski, D.M. 2001, *Journal of Marketing Research* 38,
  meta-análisis peer-reviewed)
- **Leído a fondo:** 2026-09-18 (journals.sagepub.com bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` contra Semantic Scholar y la cobertura del meta-análisis
  actualizador que compara efectos con los originales, ausente del resumen de una línea ya citado
  en `_nodes/tendencias-diseno-innovacion.md` §12.1)
- **Conexión razonada, no forzada:** generaliza fuera de diseño/innovación el mismo patrón de
  erosión temporal que intuición 95 (F-229, la segmentación demográfica se debilita con la
  modernización del consumidor) — dos campos distintos, mismo aviso de higiene: ningún factor de
  éxito "canónico" es estático, verificar la fecha de la última réplica antes de tratarlo como
  vigente sin descuento.

### 127. Un rate de sesgo de automatización agregado puede esconder una mejora neta real — medir el switch-a-error junto con la exactitud neta, no solo uno de los dos
El ledger cita F-61 solo como "directamente análogo al backlog de aprobación farmacéutica". La
lectura a fondo del estudio empírico de la tesis (no solo su revisión sistemática hermana, F-60, ya
leída) da los números que faltaban: 26 médicos generales del NHS resolvieron 20 escenarios de
prescripción (6 con consejo del sistema deliberadamente incorrecto). Exactitud pre-consejo: 50,38%;
post-consejo: 58,27% — una mejora neta real de ~8 puntos. Pero dentro de ese neto positivo, el
consejo incorrecto volteó una decisión correcta a incorrecta en 5,2% de todos los casos: sesgo de
automatización real y medible, enmascarado por el agregado positivo. El único mediador de quién cambia
de decisión fue la **experiencia clínica** (menos experiencia → más cambios) — ni la edad, ni la
experiencia previa con el sistema, ni la confianza general reportada en el CDSS predijeron el cambio.
**Heurística:** cualquier piloto que reemplace o asista una decisión humana (farmacia+triage IA) debe
reportar la tasa de volteo correcto→incorrecto como cifra propia, no solo el delta neto de exactitud —
un neto positivo puede convivir con un daño específico medible; y el criterio para focalizar
capacitación/supervisión es la experiencia del operador, no construir "más confianza" en la
herramienta (que no predijo nada en este estudio).
- **Fuente:** F-61 (Goddard, K., tesis doctoral, City University London, estudio empírico con 26
  médicos generales del NHS)
- **Leído a fondo:** 2026-09-19 (openaccess.city.ac.uk bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` — City Research Online, PubMed y la cobertura del estudio empírico
  específico de la tesis, con las cifras de exactitud pre/post y el mediador de experiencia clínica,
  ausentes del resumen de una línea ya citado)
- **Conexión razonada, no forzada:** le da ancla cuantitativa a la intuición 118 (F-60, mismos
  autores, revisión sistemática de mitigadores) y matiza tesis 9/10 (piloto farmacia+triage) con un
  criterio operacional de qué medir y a quién capacitar primero.

### 128. "Los icon arrays ayudan" no es una sola afirmación — verificar qué pregunta específica sobre icon arrays testeó el paper citado antes de heredarle el hallazgo de otro
El resumen de una línea de F-123 en el ledger afirma que los icon arrays "son efectivos para
comunicar riesgo/probabilidad... formato de frecuencia... supera al porcentaje puro" — una
afirmación general que pertenece a la literatura más amplia de icon arrays (Garcia-Retamero, Galesic
& Gigerenzer y similares). La lectura a fondo muestra que este paper específico (Recchia, Lawrence &
Freeman 2022) testeó algo más angosto: cómo representar **imprecisión/incertidumbre** (rangos, no
frecuencia vs. porcentaje) dentro de un icon array, en un RCT de ~1.300 residentes del Reino Unido
con cuatro brazos (solo texto, pictograma sombreado, gradiente, flechas de extremo de rango) para
comunicar riesgo genético de BRCA1. El hallazgo real: **no hubo efecto del formato específico** entre
los cuatro brazos de visualización de rango — aunque pictograma vs. solo texto en general sí mejoró
la retención/uptake, y quienes no tienen educación secundaria completa fueron quienes más se
beneficiaron. **Heurística (misma familia que intuición 79/104):** una fuente citada para respaldar
una afirmación amplia puede haber testeado en realidad una pregunta más angosta y distinta —
verificar la pregunta exacta del paper antes de usarlo como evidencia de la afirmación amplia.
- **Fuente:** F-123 (Recchia, G., Lawrence, A.C.E. & Freeman, A.L.J. 2022, *PEC Innovation*,
  peer-reviewed, RCT N≈1.300)
- **Leído a fondo:** 2026-09-19 (sciencedirect.com bloqueado por el proxy del entorno; reconstruido
  vía `WebSearch` — PMC, ResearchGate y PubMed, que dan el diseño de cuatro brazos y el hallazgo real
  de "sin efecto de formato", ausente del resumen de una línea ya citado)
- **Conexión razonada, no forzada:** matiza cualquier pieza de `material-visual-venta-consultiva` o
  de `lapuerta` que planee usar icon arrays para comunicar cobertura a segmentos de baja educación
  financiera — la evidencia sólida de "usar formato de frecuencia" debe anclarse en la literatura que
  de verdad la testeó, no en esta fuente específica.

### 129. El costo de conciencia de un menú adaptativo de alta precisión crece justo donde más se usa (pantalla chica) y se extiende a tareas nuevas, no solo a la conciencia general de funciones
El ledger ya cita F-247 por su hallazgo base (alta precisión de adaptación reduce la conciencia del
set completo de funciones). La lectura a fondo del estudio de seguimiento de los mismos autores
("Beyond performance", *IJHCS* 2010) y de su estudio de pantalla chica (CHI 2008) agrega dos matices
de negocio que el resumen no traía: (1) la alta precisión adaptativa no solo baja la conciencia —
también **perjudica el desempeño del usuario en tareas nuevas** que la interfaz no anticipó, no solo
en una métrica estática de "cuántas funciones recuerda"; y (2) el beneficio de eficiencia de la alta
precisión es **mayor** precisamente cuando el espacio de pantalla está más restringido (mobile) — el
mismo contexto donde el costo de conciencia/desempeño en tarea nueva también pega más fuerte.
**Heurística:** para una app personalizada mobile-first (el caso peruano por defecto), afinar la
personalización para maximizar velocidad es afinarla exactamente para la condición que más daña la
capacidad del usuario de manejarse fuera del flujo personalizado — conviene topear deliberadamente la
precisión de personalización o construir una salida explícita a "ver todo", y medir desempeño en
tarea nueva además de satisfacción/velocidad promedio.
- **Fuente:** F-247 (Findlater, L. & McGrenere, J. 2004 CHI / 2010 *IJHCS* "Beyond performance",
  peer-reviewed, canónico)
- **Leído a fondo:** 2026-09-19 (dl.acm.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — el repositorio del propio grupo de investigación en cs.ubc.ca y cobertura secundaria,
  que dan el detalle del costo en tareas nuevas y bajo pantalla chica, ausente del resumen ya citado
  en `_nodes/tendencias-diseno-innovacion.md` §2.2)
- **Conexión razonada, no forzada:** profundiza tesis 21/24 (ROI de diseño, generative UI) y la regla
  C9 del node de diseño — el contexto mobile-first, el default peruano, es precisamente donde este
  trade-off se agudiza más.

### 130. Verificar el veredicto real de una fuente antes de heredar el resumen del ledger — puede estar invertido
El resumen del ledger para F-94 la describe como evidencia de que "el mercado ya está respondiendo a
la presión sobre el pool con más personalización, no solo con colapso." La lectura a fondo de McFall
(2019, *Economy and Society*) dice lo contrario: analizando el mercado individual de la ACA y el caso
de Oscar Health, la autora concluye que es **poco probable** que el self-tracking pueda entregar
pricing personalizado, porque la personalización choca con la infraestructura regulatoria y operativa
existente — el seguro como institución social define el riesgo por membresía de grupo, no por
atributo individual, y un mandato tipo community rating es exactamente el tipo de infraestructura que
bloquea la personalización aunque la tecnología (wearables, self-tracking) ya exista. **Heurística de
decisión:** un resumen de una línea puede invertir la dirección real del hallazgo de la fuente que
cita — antes de usar cualquier fuente para argumentar "la tecnología ya está empujando hacia X,"
verificar si el propio paper concluye lo contrario porque el freno no es tecnológico sino
regulatorio/infraestructural. Para el contexto peruano: la pregunta relevante para `lapuerta`/Rimac no
es si se puede *tecnológicamente* personalizar vía datos de plataforma o telemática, sino qué mandato
regulatorio de la SBS (equivalente al community rating de la ACA) podría bloquear ese pricing aunque
el dato ya exista — ese es el techo real, distinto de la disposición a compartir datos que ya mide
`disposicion_compartir_datos_pricing`.
- **Fuente:** F-94 (McFall, L. 2019, *Economy and Society*, "Personalizing solidarity? The role of
  self-tracking in health insurance pricing," peer-reviewed)
- **Leído a fondo:** 2026-09-20 (pmc.ncbi.nlm.nih.gov bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` — Semantic Scholar, Taylor & Francis/*Economy and Society*, University
  of Edinburgh Research Explorer — que dan el argumento y la conclusión real del paper, no solo el
  resumen ya citado en el ledger)
- **Conexión razonada, no forzada:** matiza tesis 7 y 13 (techo de confianza de telemática/UBI,
  disposición a compartir datos) sin tocar su confianza — añade el freno regulatorio como variable no
  modelada explícitamente en `lapuerta`.

### 131. Un I² cercano a 100% no es un número, es la confesión de que no hay un efecto común que promediar
La lectura a fondo de F-18 (Hu et al. 2025) — ya usada en tesis 6 desde la revisión profunda de
`cronista` del 2026-07-22 — agrega el dato de heterogeneidad exacto que esa revisión no había
destacado: I²=99,89% entre los 14 meta-análisis agregados, y de esos 14 solo 3 estaban preregistrados
y solo 4 evaluaron el riesgo de sesgo de sus propios estudios incluidos (AMSTAR-2). **Heurística de
decisión:** antes de citar el "efecto promedio" de un meta-análisis de meta-análisis (o cualquier
agregación de estudios muy heterogéneos), pedir el I² del agregado — un I² cercano a 100% significa
que defaults, recordatorios, ubicación de comida e incentivos no son estimaciones repetidas de un
mismo tratamiento, son fenómenos distintos forzados bajo un solo número; ahí "el efecto promedio es
d=X" es una afirmación casi sin contenido, y la pregunta útil deja de ser "¿cuál es el efecto del
nudge?" y pasa a ser "¿cuál es el efecto de esta técnica específica en este dominio específico?" —
exactamente el desglose por dominio/técnica que tesis 6 ya usa para decidir qué probar primero.
- **Fuente:** F-18 (Hu, B. et al. 2025, *Journal of Behavioral Decision Making*, "Assessing Nudge
  Impact: A Comprehensive Second-Order Meta-Analysis," peer-reviewed)
- **Leído a fondo:** 2026-09-20 (onlinelibrary.wiley.com bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` — ResearchGate, Replicability-Index, la página del propio autor Bo Hu —
  que dan el I² exacto y el detalle de AMSTAR-2, ausente del resumen ya citado en tesis 6)
- **Conexión razonada, no forzada:** profundiza tesis 6 (crisis del nudge) sin tocar su confianza — el
  I² es el número que faltaba para justificar por qué la tesis ya prioriza el ranking por
  dominio/técnica en vez del efecto promedio agregado.

### 132. "Probar efectividad e implementación en paralelo" exige una asignación aleatoria doble, no solo medir ambas cosas a la vez
El ledger ya cita el framework DIeSEL de F-54 (Garner 2022) por su extensión de los diseños híbridos
de Curran con enganche comunitario, economía y escalamiento desde el diseño inicial. La lectura a
fondo agrega el ejemplo concreto que faltaba: el proyecto STS4HIV, el hybrid tipo 2 que ilustra el
framework, no midió efectividad e implementación en paralelo sobre un solo brazo — usó un **diseño
doblemente aleatorizado**, asignando al azar tanto la intervención clínica (tratamiento de trastorno
por uso de sustancias en personas con VIH) como la estrategia de implementación (Implementation and
Sustainment Facilitation) de forma independiente. **Heurística de decisión:** cuando el piloto
farmacia+triage (tesis 9/10) proponga "testear efectividad e implementación en paralelo desde el día
uno" (intuición 11, F-55), el estándar real que cita la propia literatura no es correr ambas
mediciones sobre un solo diseño de un brazo — es diseñar una asignación aleatoria separada para la
variante clínica/de producto y para la variante de estrategia de implementación, si el tamaño del
piloto lo permite; si no lo permite, declarar explícitamente que se está haciendo un tipo 1/3 (foco en
una, exploratorio en la otra), no un tipo 2 disfrazado.
- **Fuente:** F-54 (Garner, B.R. 2022, *Frontiers in Health Services*, peer-reviewed — corrección de
  autoría ya registrada en el ledger)
- **Leído a fondo:** 2026-09-20 (ncbi.nlm.nih.gov bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — Cambridge Core, Frontiers, PMC — que dan el ejemplo concreto de diseño doblemente
  aleatorizado del proyecto STS4HIV, ausente del resumen ya citado en
  `modelo-salud-ia-farmacias-peru.md`)
- **Conexión razonada, no forzada:** afila tesis 9/10 (piloto farmacia+triage) con un estándar de
  diseño concreto para "efectividad + implementación en paralelo," sin tocar su confianza.

### 133. La susceptibilidad a dark patterns es transversal, pero el remedio de diseño real es fricción de confirmación, no segmentar por vulnerabilidad
El resumen del ledger para F-251 ya citaba el hallazgo negativo (ingreso/edad/educación no
predicen bien quién cae) pero no traía el hallazgo positivo que sí es accionable: en el diseño
experimental de Zac et al., exigir una **acción de pago explícita de confirmación** después de que
el dark pattern ya operó (no antes) reduce su efectividad — es decir, la fricción rinde más cuando
se coloca en el punto de conversión final, no en la entrada del flujo. **Corrección de cita, no solo
matiz:** el ledger fecha el paper en 2021; la publicación real es *Behavioural Public Policy*
(Cambridge) **2025** (aceptado octubre 2024) — Amit Zac, Yun-Chun Huang, Amédée von Moltke,
Christopher Decker, Ariel Ezrachi. **Heurística transferible:** frente a un hallazgo de "no hay
grupo más vulnerable a X," no cerrar ahí — verificar si el mismo estudio testeó una contramedida de
fricción, porque esa es usualmente la parte operacionalizable del paper, y aplica directo a
cualquier revisión de patrones oscuros en el flujo de cotización/contratación de seguros online que
el proyecto quiera auditar contra el estándar DSA europeo que el propio paper cita como respaldado
por su evidencia.
- **Fuente:** F-251 (🟢A, Zac, A. et al. 2025 — no 2021 como registra el ledger —, *Behavioural
  Public Policy*, peer-reviewed)
- **Leído a fondo:** 2026-09-21 (cambridge.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — Oxford ORA, ResearchGate, ETH Library, SSRN — que dan la fecha real de publicación,
  la lista completa de autores y el hallazgo de fricción de confirmación ausentes del resumen ya
  citado en `tendencias-diseno-innovacion.md`)
- **Conexión razonada, no forzada:** misma familia que la intuición 67 (el backlash de un dark
  pattern depende del subtipo) — no cambia ninguna tesis de negocio, corrige una fecha de cita en el
  ledger y añade una palanca de diseño concreta a cualquier auditoría de patrones oscuros del
  proyecto.

### 134. Un resumen de ledger puede empalmar dos comunicados oficiales distintos de la misma empresa bajo una sola URL — verificar que cada cifra pertenezca al período que cita
El resumen de F-32 en el ledger junta "utilidad neta 2025 de USD 4.8B (+47%)" con "ROE de 23.6% en
Q1 2026 (vs. 22.4% año previo)" bajo una sola URL — la del comunicado de resultados **anuales**
2025 de Swiss Re (27-feb-2026). La lectura a fondo confirma que la primera cifra sí pertenece a ese
comunicado (ROE FY2025 real: **19.6%**, subiendo desde 15.0% en 2024; combined ratio no-vida mejoró
10.5 puntos a 79.4% pese a pérdidas por los incendios de Los Ángeles y el huracán Melissa), pero la
segunda cifra (ROE 23.6% Q1 2026) es real y verificable — solo que pertenece a un comunicado
**distinto y posterior** (07-may-2026, resultados del primer trimestre), no enlazado en la fila del
ledger. Ambos números son ciertos por separado; el problema es que la fila los presenta como si
vinieran de la misma fuente citada. **Heurística transferible:** cuando un resumen de una línea
combina dos períodos de reporte distintos (año fiscal cerrado + trimestre posterior) bajo una sola
URL, tratarlo como probable empalme de comunicados hasta verificar cada cifra contra su propio
primary source — el período del número principal y el período del número de apoyo no vienen
garantizados como el mismo comunicado. No cambia tesis 11 (que ya cita el 19.6% correcto, agregado
con Munich Re/Hannover Re/Scor), pero sí es una corrección de higiene pendiente para la fila F-32
del `codice.md`.
- **Fuente:** F-32 (🔵B, Swiss Re, comunicado de resultados FY2025, 27-feb-2026) + comunicado
  independiente de Q1 2026 (07-may-2026, no citado en el ledger)
- **Leído a fondo:** 2026-09-21 (vía `WebSearch` — swissre.com, Asia Insurance Review,
  Reinsurance News, xprimm.com, atlas-mag.net — que permiten reconstruir ambos comunicados por
  separado y confirmar que ninguna de las dos cifras es inventada, solo mal atribuidas a una fuente
  única)
- **Conexión razonada, no forzada:** refuerza (no cambia) la confianza de tesis 11 — el ciclo de
  rentabilidad reasegurador sigue siendo real y hasta mejor de lo que el resumen del ledger sugería
  (combined ratio 79.4% es una cifra más fuerte que la que la tesis cita) — y añade higiene de cita
  pendiente, misma familia que las correcciones de F-90 y F-429.

### 135. Un resultado financiero auditado publicado bajo obligación de disclosure no es el mismo tipo de evidencia que una cifra de bienestar autopublicada por la misma empresa — aunque ambas hablen del mismo programa
El riesgo ya registrado sobre Vitality (F-25, dato de negocio autopublicado sobre IA/bienestar sin
auditoría) señala que hay que revisar ese tipo de comunicación con escepticismo. La lectura a fondo
de F-104 confirma que **no todo lo que Discovery publica sobre Vitality es del mismo tipo**: los
resultados semestrales (H1 2026, terminados 30-jun-2026) son cifras de utilidad operativa
normalizada, sujetas a las mismas obligaciones de disclosure de una empresa listada en JSE —
Discovery Insure (el brazo asegurador, no el de bienestar puro) con utilidad operativa +34% a
R546M; el compuesto Vitality completo +41%; utilidad normalizada del grupo +24%; utilidad por
acción +29%; y un desarrollo nuevo no capturado en el resumen original del ledger: el lanzamiento de
**Vitality AI** como la siguiente iteración del modelo de shared-value, con cobertura de 3.46
millones de vidas en Sudáfrica (subiendo desde 3.16M). **Heurística transferible:** separar "dato de
negocio autopublicado en redes/marketing" (descuento fuerte, riesgo reputacional, tesis de riesgo ya
declarada) de "resultado financiero reportado bajo obligación regulatoria de disclosure" (mismo
origen corporativo, pero con auditoría y responsabilidad legal detrás) — no son la misma categoría
de evidencia aunque ambas describan el mismo programa Vitality, y el proyecto debería tratarlas con
descuentos de confianza distintos.
- **Fuente:** F-104 (🔵B, Discovery Limited, resultados financieros oficiales H1 2026, reportados
  por FAnews/Insurance Biz)
- **Leído a fondo:** 2026-09-21 (vía `WebSearch` — discovery.co.za investor relations, Investing.com
  transcript, Quartr — que confirman las cifras del resumen ya citado y agregan el detalle del
  lanzamiento de Vitality AI, ausente del resumen de una línea)
- **Conexión razonada, no forzada:** no cambia la confianza del riesgo ya declarado sobre Vitality
  (F-25) — lo afina distinguiendo la categoría de evidencia, y deja una señal de vigilancia nueva
  (Vitality AI) relevante para cualquier lectura futura de hacia dónde evoluciona el modelo de
  incentivos conductuales que `lapuerta`/Rimac podrían replicar.

### 136. Una preferencia declarada por "el trato humano" vale más como palanca de negocio cuando la fuente primaria la amarra a resultado financiero duro — y aquí, además, se concentra en el reclamo, no en la venta
El resumen de F-359 en el ledger cita una frase suelta del deck de Milagros ("los aseguradores no
pueden sacrificar el trato humano — sobre todo con clientes de vida, que rankean al asesor como la
fuente más confiable"). La lectura a fondo confirma que detrás de esa frase hay una encuesta McKinsey
de más de 8.500 clientes de las 40 mayores aseguradoras norteamericanas (vida + P&C, 2017-2022) que
liga la ventaja de CX no a una preferencia blanda sino a métricas duras: los líderes de CX superaron a
sus pares en TSR por **20 puntos porcentuales en vida y 65 en P&C** en el quinquenio, con +4pp de
crecimiento de ingresos, +4pp de EBIT y -2pp de ratio de gastos. Más preciso todavía: la ventaja de
confianza humana no es pareja entre sales y servicio — **49% de los clientes confía más en un asesor
humano que en un servicio automatizado/chatbot específicamente para gestionar un reclamo**, y 20%
cambiaría de asegurador si su asesor se fuera. **Heurística transferible:** cuando el ledger resume un
principio de "no sacrificar lo humano" como cita suelta de un deck, verificar si la fuente primaria lo
amarra a una métrica financiera auditable (TSR, revenue, EBIT) antes de tratarlo como palanca de
negocio verificada en vez de opinión de consultora — aquí sí lo hace, y con una especificidad extra que
el resumen de una línea no capturaba: la ventaja de "lo humano" pesa más en el reclamo que en la venta.
- **Fuente:** F-359 (🔵B, McKinsey & Company, "Elevating customer experience: A win-win for insurers
  and customers", sep-2023)
- **Leído a fondo:** 2026-09-22 (la URL directa del artículo, mckinsey.com, bloqueada por el proxy del
  entorno; reconstruido vía `WebSearch` con dos consultas dirigidas que confirman el tamaño de muestra,
  el intervalo 2017-2022, las cifras de TSR/revenue/EBIT/expense ratio, y el desglose 49%/20% sobre
  confianza en reclamos — detalle ausente del resumen de una línea ya citado en el deck)
- **Conexión razonada, no forzada:** refuerza con ancla cuantitativa la tesis 16 (el asesor se
  redistribuye, no desaparece — el reclamo, no la venta, es donde lo 100%-digital falla más), que hasta
  hoy se sostenía en evidencia LATAM (Azos, bancaseguros Brasil) y no en una métrica financiera
  comparativa de CX. No cambia su confianza (ya Alta), pero le da a `research/lobo` un dato defendible
  para argumentar frente a cualquier propuesta interna de automatizar reclamos antes que ventas.

### 137. Una fuente marcada "s.f." en el ledger puede ocultar que el levantamiento de campo real detrás del PDF institucional es de más de una década atrás
El resumen de F-37 cita al INEI como caracterización de usuarios de farmacias/boticas en Perú, sin
fecha ("s.f."). La lectura a fondo revela que el capítulo 4 pertenece a la *Encuesta Nacional de
Satisfacción de Usuarios del Aseguramiento Universal* — **levantada en 2014**, doce años antes de hoy
— no un estudio reciente. Con esa salvedad de vigencia puesta sobre la mesa, el contenido es de todos
modos relevante para el proyecto: **52,3% de los usuarios de farmacia/botica compraron medicamento sin
receta médica** (automedicación), 28,5% compró con receta y la mostró; de quienes se automedicaron,
30,4% ya había tomado antes ese medicamento y 24,3% consideró que su malestar no ameritaba consulta
médica; 22,7% reportó que en los últimos doce meses **siempre** acudió a la botica sin receta.
**Heurística transferible:** una fila de ledger marcada "s.f." (sin fecha) no significa "reciente" —
puede ser la ausencia de fecha del catálogo de publicación institucional, no del operativo de campo que
generó el dato; verificar siempre la fecha real de levantamiento antes de tratar una estadística
oficial como vigente, sobre todo si va a alimentar un modelo (`lapuerta`) o un pitch de producto que
asume comportamiento actual.
- **Fuente:** F-37 (🔵B, INEI, "Usuarios de Farmacias y Boticas" cap. 4, encuesta 2014)
- **Leído a fondo:** 2026-09-22 (URL directa inei.gob.pe bloqueada por el proxy del entorno;
  reconstruido vía `WebSearch` que confirma el origen del capítulo dentro de la Encuesta Nacional de
  Satisfacción de Usuarios 2014 y las cifras de automedicación/receta ausentes del resumen original)
- **Conexión razonada, no forzada:** matiza (no cambia confianza) la tesis 9 (farmacia+triage IA con
  tracción estatal real) — la cifra de automedicación (>50% sin receta) es exactamente la conducta de
  base que el modelo farmacia-frente-primario+triage necesita interceptar con seguridad, pero el dato
  que la sustenta tiene doce años y merece verificación contra una fuente más reciente antes de
  citarse como línea base cuantitativa en cualquier propuesta de producto — riesgo de vigencia que
  tesis 9 no tenía declarado hasta hoy.

### 138. Un punto de compresión de márgenes citado una sola vez puede parecer un bache de un año atípico — verificar si la serie siguiente confirma tendencia sostenida antes de tratarlo como reversión pasajera
El resumen de F-194 cita la caída de márgenes de suscripción de aseguradoras de salud de EE.UU. a un
mínimo de 7 años (2%) en 2022, por el retorno de procedimientos médicos post-pandemia. La lectura a
fondo confirma que **la compresión no fue un bache de un año**: los medical loss ratios de 2024 llegan
a 91% en Medicaid managed care (máximo de la década), 90% en Medicare Advantage, 88% en grupo y 85% en
individual — subiendo en las cuatro líneas entre 2023 y 2024 — con márgenes brutos por afiliado cayendo
en el mismo período (MA US$1.655, individual US$987, grupo US$846, Medicaid managed care US$608). El
dato de 2025 confirma que la tendencia sigue: el loss ratio promedio del mercado individual llegó a
93%. **Heurística transferible:** cuando el ledger cita un punto de compresión de margen en un solo año
(aquí, 2022) como evidencia de un ciclo o una presión estructural, verificar la serie de años
siguientes antes de tratarlo como argumento sólido de tendencia — un solo punto puede ser ruido
pandémico transitorio; aquí la serie 2022-2025 confirma que no lo es, lo cual vuelve la evidencia más
fuerte, no más débil, pero solo porque se verificó.
- **Fuente:** F-194 (🔵B, KFF, "Health Insurer Financial Performance in 2024" + actualización 2025)
- **Leído a fondo:** 2026-09-22 (URL directa kff.org bloqueada por el proxy del entorno; reconstruido
  vía `WebSearch` con la serie de MLR y márgenes por línea de negocio 2023-2025, ausente del resumen de
  una línea ya citado)
- **Conexión razonada, no forzada:** refuerza con series 2023-2025 (no solo el punto 2022 ya citado) la
  tesis 17 (la rentabilidad real del seguro de salud viene de integración vertical farmacia/PBM, no de
  suscribir riesgo puro) — la presión de costo sobre el margen de suscripción sigue intacta y
  empeorando tres años después, lo que sostiene sin cambio la confianza de esa tesis.

### 139. Que un problema sea "estructural, no generacional" no exige que no haya gradiente por edad — exige que el piso esté roto para todos
La lectura a fondo de F-7 (KFF, 2014, ya citada en el ledger desde 2026-06-25 solo por la cifra de que
el coaseguro es el término menos entendido) trae el desglose por edad que la tesis 3 pedía
explícitamente como condición para subir de confianza: sobre una encuesta representativa nacional de
EE.UU. (N=1,292), el puntaje promedio en un test de comprensión de 10 preguntas sube monótonamente con
la edad — 4.7/10 en adultos de 18-29, 5.7/10 en 30-49, 6.4/10 en 50+ — y la brecha se repite en tareas
aplicadas: solo 39% de los jóvenes calcula correctamente el costo de bolsillo de una hospitalización
con copago y deducible dados, contra más de la mitad de los adultos de 30+, y el conocimiento de que la
prima se paga todos los meses (no solo al usar el servicio) es 15 puntos porcentuales más bajo entre
los jóvenes. **Heurística de decisión:** las dos lecturas de esta misma fuente no compiten, se
complementan — el gradiente por edad es real y estadísticamente claro (confirma el "patrón
generacional" que la tesis 3 exigía con rigor B+), pero el piso sigue roto incluso en el grupo que
mejor entiende: 6.4/10 en el grupo de 50+ está lejos de "comprensión real" del producto. Antes de usar
cualquier hallazgo de "X entiende peor que Y" para diseñar una intervención dirigida por edad,
verificar primero si el grupo "que sí entiende" en realidad tampoco entiende bien — si no, el diseño
de producto (simplificar el producto) sigue siendo la palanca correcta, y el segmento etario solo dice
dónde duele primero.
- **Fuente:** F-7 (KFF/Kaiser Family Foundation, 2014, "Assessing Americans' Familiarity With Health
  Insurance Terms and Concepts", encuesta nacional representativa, N=1,292, 🔵B)
- **Leído a fondo:** 2026-09-23 (kff.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — topline/metodología de KFF y cobertura de KFF Health News — que confirman el desglose
  por edad completo, no solo la cifra de coaseguro ya citada)
- **Conexión razonada, con cambio de confianza:** cumple la condición explícita que la tesis 3 fijó el
  2026-07-17 para subir de confianza ("solo sube a Alta si aparece un F-n con rigurosidad B o mejor que
  confirme el patrón generacional"); subo la confianza de tesis 3 de Media a Alta — ver esa tesis para
  el detalle actualizado. El dato es de EE.UU., no peruano/latinoamericano (la tesis lo marcaba como
  "idealmente", no como requisito estricto), así que el techo declarado queda abierto para una futura
  fuente peruana que refuerce o corrija esta base.

### 140. Cuando "la IA ya genera interfaces usables" se prueba, exigir el desglose por heurística de soporte — ahí es donde se rompe, no en lo visual
La lectura a fondo de F-256 (CHI 2026 EA, ya citada en `tendencias-diseno-innovacion.md` solo por "brecha
entre usabilidad visual y funcional") trae el detalle operativo: 138 pantallas móviles generadas por
tres herramientas de IA (Figma [AI], Banani, Stitch) evaluadas contra las diez heurísticas de
usabilidad de Nielsen. La brecha no está pareja entre las diez — se concentra en cuatro heurísticas
específicas, todas del tipo "soporte al usuario cuando algo sale mal o es difícil": Ayuda y
documentación, Recuperación de errores, Eficiencia de uso, Prevención de errores. Las heurísticas de
apariencia/consistencia visual puntúan mucho mejor. **Heurística de decisión:** "¿la interfaz generada
por IA es usable?" es la pregunta equivocada — la pregunta operacional es "¿qué pasa cuando el usuario
se equivoca o se atasca?", porque es ahí, específicamente, donde falla el generador, no en el layout o
la estética. Para cualquier evaluación futura de una interfaz generada o asistida por IA en el proyecto
(agente conversacional, apps web de `lapuerta`), el checklist de auditoría debe pesar más esas cuatro
heurísticas de soporte que las de apariencia.
- **Fuente:** F-256 (CHI 2026 Extended Abstracts, "Looks Good, But Is It Usable? Evaluating Usability
  in AI-Generated Mobile UIs", 🔵B — arbitraje ligero de EA, no full peer review)
- **Leído a fondo:** 2026-09-23 (dl.acm.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — resumen del propio ACM DL con el detalle de las 138 pantallas, las tres herramientas y
  las cuatro heurísticas específicas de soporte, no solo el titular ya citado)
- **Conexión razonada, no forzada:** matiza tesis 24 (generative UI: sube preferencia declarada, baja
  usabilidad de soporte) con el desglose operativo exacto de qué heurísticas fallan — sin cambiar su
  confianza.

### 141. Cuando el mercado premia "diseño de interfaz" por encima de "diseño gráfico", el diferencial de salario ya es la señal — no hace falta esperar más años de datos de empleo
La lectura a fondo de F-309 (BLS Occupational Outlook Handbook, ya citada en
`tendencias-diseno-innovacion.md` solo por el +7% de crecimiento y ~14.500 vacantes/año) trae el dato
que el resumen del ledger no capturaba: dentro de la misma categoría ocupacional combinada ("Web
Developers and Digital Designers"), el salario mediano de quien diseña la interfaz digital
($98,090/año, mayo 2024) es **más alto** que el de quien la construye técnicamente — desarrollador web
($90,930/año) —, no solo comparable. **Heurística de decisión:** cuando se argumenta que "el mercado no
está abandonando el diseño, está abandonando una disciplina específica dentro de él", el salario
relativo entre sub-roles de la misma categoría oficial es evidencia más fuerte que la tasa de
crecimiento de empleo sola — la tasa dice que hay demanda, el salario relativo dice *cuál* de las dos
disciplinas hermanas capta más valor. Argumento a favor de cualquier caso de negocio interno que busque
reposicionar diseño hacia interfaz de producto vivo, no solo pieza estática/gráfica.
- **Fuente:** F-309 (U.S. Bureau of Labor Statistics, Occupational Outlook Handbook, 2026, 🔵B —
  organismo oficial)
- **Leído a fondo:** 2026-09-23 (bls.gov bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — página oficial del BLS con el desglose salarial por sub-rol, no solo la cifra de
  crecimiento ya citada)
- **Conexión razonada, no forzada:** refuerza, con un dato de mercado laboral adicional, el argumento de
  tesis 21 sobre dónde vive el valor real del diseño (mecanismo, no multiplicador genérico) — sin tesis
  numerada específica todavía asociada a esta narrativa de mercado laboral, sin cambiar ninguna
  confianza.

### 142. Un fallo que "vacates" una regla no cierra el riesgo regulatorio — solo la derogación formal posterior lo hace
La lectura a fondo de F-132 (11th Circuit, *Insurance Marketing Coalition v. FCC*, ya citada en
`transicion-venta-fria-a-opt-in.md` solo como "la corte determinó que la FCC excedió su autoridad") trae
dos matices que el resumen del ledger no capturaba. Primero, la corte anuló **dos** restricciones a la
vez, no solo la de "un consentimiento por entidad" (one-to-one): también cayó la restricción de que las
llamadas debían ser "lógica y temáticamente relacionadas" con la interacción que originó el
consentimiento — ambas por el mismo razonamiento (el texto del TCPA exige solo "consentimiento previo
expreso", sin las capas adicionales que la FCC le sumó en 2023, y el estándar de derecho consuetudinario
de "consentimiento" tampoco las exige). Segundo, y más relevante para cualquier lectura de "riesgo
regulatorio en curso": para septiembre de 2025 la FCC ya emitió su regla final derogando formalmente la
norma de one-to-one consent, cerrando el expediente en vez de dejarlo en pausa a la espera de apelación.
**Heurística de decisión:** un fallo que anula (*vacates*) una regla regulatoria no es, por sí solo,
evidencia de que el riesgo está resuelto — la agencia puede apelar, reformular o reintentar la misma
restricción por otra vía. Solo la derogación formal posterior (como aquí) cierra el ciclo. Al evaluar
cualquier "riesgo regulatorio activo" citado en el proyecto (incluido el de INDECOPI en tesis 8, de otra
jurisdicción y en sentido opuesto — ahí la fiscalización se endurece, no se relaja), verificar el estado
más reciente del expediente, no solo la fecha de la fuente citada originalmente.
- **Fuente:** F-132 (U.S. Court of Appeals, 11th Circuit, *Insurance Marketing Coalition Ltd. v. FCC*,
  2025, 🔵B — fallo judicial federal oficial)
- **Leído a fondo:** 2026-09-24 (media.ca11.uscourts.gov bloqueado por el proxy del entorno; reconstruido
  vía `WebSearch` — cobertura convergente de Justia, Wiley Law, Womble Bond Dickinson, Venable, Kelley
  Drye, Reed Smith y Consumer Finance Insights, incluida la nota de septiembre 2025 sobre la derogación
  formal de la FCC, no solo el resumen del fallo ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numerada — el riesgo que
  vigila el proyecto en EE.UU. sobre contacto comercial (tesis 8 es de Perú/INDECOPI) queda documentado
  como cerrado a favor del llamador desde sept. 2025, en dirección contraria al endurecimiento peruano.

### 143. Un paper citado solo por su mecanismo técnico puede tener una tesis normativa completamente distinta a la que el resumen de negocio le atribuye
La lectura a fondo de F-285 ("The Homogenization Problem in LLMs", ya citada en
`tendencias-diseno-innovacion.md` solo como "base técnica del *mode collapse* que el gremio llama
'sameness' estética") revela que el paper no es, en su núcleo, un estudio sobre estética de diseño ni
sobre productos generativos comerciales — es un paper de **seguridad y ética de IA** que argumenta que la
homogeneización de las respuestas de un LLM (el colapso hacia lo normativo/mayoritario) daña
específicamente a comunidades minorizadas y empobrece la diversidad epistémica de todos, y propone un
marco donde cada stakeholder debe codificar explícitamente qué ejes de diferencia le importan medir, más
una estrategia de mitigación tomada de teoría feminista ("xeno-reproducción"). Nada del argumento central
trata sobre homogeneización *estética* de interfaces o de outputs de diseño comercial — esa es una
aplicación por analogía que el node hizo, no lo que el paper mismo sostiene. **Heurística de decisión:**
cuando una fuente entra al ledger "de pista social" citada solo por un mecanismo técnico aislado (aquí,
*mode collapse*), verificar si el paper de origen tiene una tesis normativa propia antes de heredarle
solo ese mecanismo a un argumento de negocio — puede que el marco real del paper (aquí, equidad y
diversidad epistémica en IA) no traslade ninguna implicancia útil al caso de uso comercial que se le
atribuyó, o incluso lo tergiverse.
- **Fuente:** F-285 (Rios-Sialer, "The Homogenization Problem in LLMs: Towards Meaningful Diversity in
  AI Safety", 2026, 🔵B — preprint arXiv con método explícito)
- **Leído a fondo:** 2026-09-24 (arxiv.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — resumen del propio arXiv/abstract y espejo en unrulyabstractions.com, no solo la
  etiqueta de "base técnica de sameness" ya citada)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numerada del node de
  diseño/innovación — señala que la cita de F-285 en `tendencias-diseno-innovacion.md` §3.3 está
  aplicada fuera del marco real del paper y merece revisión propia del node, no de esta opinión de
  negocio.

### 144. Dos fuentes independientes que convergen en la misma dirección, y una de ellas es una entrada nueva en su ranking, es señal de aceleración — no solo de confirmación
La lectura a fondo de F-308 (BLS Occupational Outlook Handbook — Graphic Designers, ya citada en
`tendencias-diseno-innovacion.md` solo por el +2% de crecimiento 2024-2034 y ~20,000 vacantes/año)
confirma la cifra del ledger y trae una segunda señal convergente que el resumen no capturaba: el World
Economic Forum *Future of Jobs Report 2025* clasifica a "diseñador gráfico" como el 11° rol de más rápida
caída a nivel global — la primera vez que la ocupación aparece en esa lista, tras figurar como de
crecimiento moderado en la edición 2023 del mismo reporte. **Heurística de decisión:** cuando dos fuentes
independientes, de metodología distinta (proyección estadística de empleo nacional del BLS vs. ranking
global de percepción/tendencia del WEF), apuntan en la misma dirección, y una de ellas es una aparición
nueva en su propio ranking (no estaba ahí en la edición anterior), es evidencia de que la tendencia se
está *acelerando*, no solo de que dos fuentes "coinciden" — el salto de posición entre ediciones
consecutivas del mismo instrumento pesa más que el promedio estático de cualquiera de las dos por
separado.
- **Fuente:** F-308 (U.S. Bureau of Labor Statistics, Occupational Outlook Handbook — Graphic Designers,
  2026, 🔵B — organismo oficial con metodología publicada)
- **Leído a fondo:** 2026-09-24 (bls.gov bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — página oficial del BLS y cobertura convergente sobre el WEF *Future of Jobs Report
  2025*, no solo la cifra de crecimiento ya citada)
- **Conexión razonada, no forzada:** refuerza, sin cambiar su confianza, el mismo argumento de tesis 21
  que ayer reforzó F-309 (dónde vive el valor real del diseño) — aquí desde el ángulo inverso: la
  disciplina que más rápido pierde valor de mercado (diseño gráfico estático) frente a la que lo gana
  (diseño de interfaz, ver intuición 141).

### 145. Un escenario concreto de ruptura entre dos usuarios es una prueba de falsación más dura que un principio abstracto de diseño
La lectura a fondo de F-383 ("Against Generative UI", proceedings peer-reviewed ACM) confirma el
argumento ya citado en el ledger (consistencia/predictibilidad como valores centrales de HCI que la
UI generativa rompe por construcción) pero el aporte real del paper no es el principio — es el
escenario ilustrativo: dos colaboradores trabajando sobre el mismo sistema de UI generativa ven
interfaces distintas (a uno le aparece una pestaña "Insert" que al otro no), y las instrucciones de
uno dejan de corresponder a lo que el otro ve en pantalla, rompiendo la coordinación de forma
inmediata y concreta. **Heurística de decisión:** cuando se audita un claim de personalización/UI
generativa, buscar específicamente el modo de falla de *consistencia entre usuarios* (¿qué pasa
cuando dos personas necesitan coordinar sobre la misma pantalla o el mismo flujo?), no solo medir la
experiencia de un usuario aislado — es el escenario multi-usuario, no el principio abstracto, el que
expone el costo real. De paso, la lectura completa permite identificar la autoría real que el ledger
tenía como "no verificada en esta sesión": Pavel Okopnyi, Oda Elise Nordberg y Frode Guribye (Halfway
to the Future Symposium 2024, Santa Cruz, CA) — corrección disponible para `cronista` si decide
actualizar la fila, no aplicada aquí (esta opinión no edita el ledger).
- **Fuente:** F-383 (Okopnyi, Nordberg & Guribye, "Against Generative UI", HttF '24, 2024, 🔵B —
  position paper peer-reviewed ACM; argumento conceptual, no evidencia empírica primaria)
- **Leído a fondo:** 2026-09-25 (dl.acm.org bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — resumen propio de ACM Digital Library con el escenario ilustrativo completo, no solo
  el argumento de principio ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numerada; matiza cómo
  se debería auditar cualquier futura propuesta de UI/contenido generativo personalizado en canales
  de `lapuerta` o de asesoría (buscar el modo de falla multi-usuario, no solo el individual).

### 146. Cuando el ingreso neto y el margen operativo se mueven en direcciones opuestas en el mismo release, uno de los dos carga un ítem de una sola vez
La lectura a fondo de F-105 (comunicado oficial de Kaiser Permanente / Risant Health, resultados 2025)
trae el desglose que el resumen de una línea del ledger no capturaba: el ingreso neto cayó de
USD 12.9B (2024) a USD 9.3B (2025) — a primera vista, deterioro — pero 2024 incluía una ganancia
única de USD 6.8B por las adquisiciones de Geisinger y Cone Health vía Risant Health. Mirando la
línea operativa en cambio, el ingreso operativo *más que se duplicó*: de USD 569M (2024) a USD 1.4B
(2025), llevando el margen operativo a 1.1% (ingresos combinados USD 127.7B). **Heurística de
decisión:** cuando el ingreso neto y el ingreso/margen operativo de un mismo release se mueven en
direcciones opuestas de un año a otro, sospechar primero de un ítem de una sola vez (M&A, ganancia de
inversión, litigio) antes de leer cualquiera de los dos como la tendencia real del negocio — el
margen operativo es el que aísla mejor la operación recurrente.
- **Fuente:** F-105 (Kaiser Permanente, comunicado oficial, "Kaiser Permanente and Risant Health
  Report 2025 Financial Results", 2025, 🔵B — resultados financieros oficiales de la organización)
- **Leído a fondo:** 2026-09-25 (about.kaiserpermanente.org bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` — cobertura convergente de Becker's Hospital Review y Fierce
  Healthcare con las cifras exactas del comunicado, no solo el resumen de un párrafo ya citado)
- **Conexión razonada, no forzada:** matiza, sin cambiar su nivel, el Riesgo ya registrado sobre
  tratar los modelos de atención primaria basada en valor como camino rápido a rentabilidad (§
  Riesgos): el margen de Kaiser en 2025 **mejoró** frente a 2024 (no empeoró), pero sigue siendo
  delgado (1.1%) bajo la misma presión de costo del sector — el riesgo de esperar rentabilidad
  rápida sigue vigente, con el matiz de que "presión de costo" no equivale a "margen cayendo".

### 147. Una estadística de mix de canal sin su ejemplo concreto no tiene jugada asociada; el ejemplo es lo que se puede copiar
La lectura a fondo de F-360 (McKinsey, "Life insurers: How to win in Asia–Pacific") confirma la cifra
ya citada en el ledger (canal dominado por agencias ~40% y partnerships ~35%, ~80% de las ventas ya
habilitadas por tecnología digital) y trae el ejemplo operacionalizable que el resumen de una línea no
capturaba: un asegurador del sudeste asiático se asoció con una startup de ride-hailing para lanzar un
microseguro de enfermedad crítica dirigido a los conductores de la plataforma. **Heurística de
decisión:** una estadística de mix de canal agregada (agencia vs. partnership vs. digital) describe el
paisaje pero no es una jugada — el ejemplo concreto de partnership (aquí, embedding de microseguro
sobre una plataforma de trabajo gig ya existente) es lo que efectivamente se puede replicar o adaptar;
pedir siempre el caso ilustrativo detrás de la cifra de mercado antes de tratarla como insight
accionable.
- **Fuente:** F-360 (McKinsey & Company, "Life insurers: How to win in Asia–Pacific", s.f., 🔵B —
  consultora, cifras de mix de canal citadas sin metodología propia auditada)
- **Leído a fondo:** 2026-09-25 (mckinsey.com bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — resumen del propio artículo con el ejemplo de partnership de ride-hailing +
  microseguro, no solo la cifra de mix de canal ya citada)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numerada; conecta como
  instinto (no dato de `codice.md` sobre el tema puntual) con las variables `trabajo_plataforma_digital`
  y `propension_microseguro` de `lapuerta` (v1.3, 2026-07-19) — el partnership embebido sobre una
  plataforma gig es el mecanismo de distribución concreto que esas dos variables anticipan como
  relevante, con evidencia externa (no peruana) de que ya se está probando en la región.

### 148. El seguro no compite contra la desprotección — compite contra una jerarquía informal de defensa financiera ya instalada
La lectura a fondo de F-1 (SBS, 2023, encuesta a 1,223 hogares en cinco regiones —Arequipa, Callao,
Junín, Lima Metropolitana, Piura, urbano y rural) trae dos hallazgos que el resumen de una línea del
ledger no capturaba. Primero: frente a un gasto imprevisto o ante un sismo, la gente recurre primero a
ahorro propio, préstamo de familiares/amigos o recorte de gasto — y solo después, si eso falla, a una
entidad financiera; el seguro no es la alternativa por defecto, es la última en la fila. Segundo: 77%
de los encuestados considera importante que la aseguradora tenga el respaldo de otra institución — un
dato de confianza medible y accionable, no solo la intuición ya conocida de "el broker ayuda".
**Heurística de decisión:** antes de diseñar cualquier campaña o producto contra la
desconfianza/desprotección, mapear qué mecanismo informal de defensa financiera ya usa el segmento
(ahorro, red familiar, recorte de gasto) — el seguro no llena un vacío, desplaza una jerarquía
existente, y solo entra cuando esas tres capas fallan o resultan insuficientes.
- **Fuente:** F-1 (SBS — Superintendencia de Banca, Seguros y AFP del Perú, "Estudio sobre Conocimiento
  y Percepción de la Demanda de Seguros", 2023, 🔵B — regulador oficial, encuesta con metodología
  publicada, actualiza la encuesta de 2012)
- **Leído a fondo:** 2026-09-26 (sbs.gob.pe bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — tamaño y cobertura geográfica de la muestra, jerarquía de respuesta ante
  imprevistos/sismo y la cifra de 77% de respaldo institucional, ninguno capturado en el resumen de una
  línea ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numérica; matiza tesis 1
  (la desconfianza es vacío de información, no veredicto formado) con el mecanismo competidor concreto
  (jerarquía de defensa informal) y tesis 4 (brecha sísmica) con la misma jerarquía aplicada al riesgo
  de desastre; el dato de 77%/respaldo institucional refuerza sin tesis numerada propia el argumento de
  bancaseguros/distribución de tesis 16 (el respaldo de un tercero de confianza — banco, empleador — es
  palanca medible, no solo intuición).

### 149. Un mercado de seguro de salud puede triplicar sus primas en una década y aun así ver duplicarse su brecha de protección en dólares — crecer y cerrar la brecha son trayectorias independientes
La lectura a fondo de F-207 (Swiss Re Institute, seguro de salud comercial en China) confirma la
desaceleración ya citada (8.2% en 2024 vs. CAGR de 20.5% en 2016-19) y agrega el dato que el resumen de
una línea no traía: las primas comerciales de salud pasaron de un CAGR de 20% desde 2014 hasta alcanzar
US$133.900M en 2023 — un mercado que casi se triplicó en una década — y sin embargo la brecha de
protección de salud (en términos de prima) llegó a US$377.000M en 2024, aproximadamente el doble que en
2014. **Heurística de decisión:** una cifra de "el mercado crece X%" no dice nada por sí sola sobre si
la brecha de protección se está cerrando o ampliando — el costo/necesidad subyacente puede crecer más
rápido que la penetración incluso en el mercado que más rápido crece, así que cualquier lectura de
"este mercado está madurando bien" exige pedir la cifra de brecha en paralelo a la de crecimiento,
nunca una sola.
- **Fuente:** F-207 (Swiss Re Institute, "The growing role of commercial health insurance in China",
  s.f., 🔵B — instituto de investigación de una reaseguradora global, no independiente del sector que
  analiza)
- **Leído a fondo:** 2026-09-26 (swissre.com bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — cifra de primas 2023 (US$133.900M, CAGR 20% desde 2014) y brecha de protección 2024
  (US$377.000M, ~2x la de 2014), ninguna capturada en el resumen de una línea ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numérica; matiza tesis 17
  (la rentabilidad real no viene de suscribir riesgo) con una advertencia de escala — el riesgo de
  selección adversa que Swiss Re ya señala como creciente en China es el mismo mecanismo que erosiona
  el margen de suscripción del que tesis 17 dice hay que cuidarse; refuerza sin tesis numerada propia
  la lectura de tesis 11 (el ciclo de rentabilidad del seguro global está en su mejor momento) con el
  matiz de que "mejor momento" y "brecha cerrándose" tampoco son la misma variable, ni siquiera en un
  mercado que crece rápido.

### 150. La fricción positiva que mejora comprensión de seguros no es cualquier interactividad — es una tarea que obliga a operar con los propios números/decisiones del cliente
La lectura a fondo de F-231 (SOA Research Institute + RGA, dos RCT de EE.UU., N=2,001 y N=2,005)
confirma las cifras ya citadas en tesis 20 (21% y 28% de mejora en comprensión) y trae el mecanismo
explícito que el resumen de una línea no nombraba: el diseño ganador combina deliberadamente principios
de Sistema 1 (lenguaje simple, información saliente arriba) con "fricción positiva" de Sistema 2 —
específicamente, pedir al participante que liste a sus beneficiarios y usar una calculadora que evalúa
su necesidad de cobertura. El grupo expuesto a esa fricción positiva puntuó 59% más alto que el grupo
control en preguntas de conceptos y terminología — muy por encima del grupo que solo recibió lenguaje
simplificado sin la tarea. **Heurística de decisión:** cuando el objetivo es comprensión real (no solo
satisfacción declarada), no toda interactividad rinde igual — la palanca que funciona es una tarea que
fuerza a la persona a aplicar la información a su propia situación concreta (sus beneficiarios, su
necesidad de cobertura), no cualquier elemento interactivo genérico; esto es la misma familia de
mecanismo que la intuición 63 (F-225, fluidez de procesamiento con reverso deliberado) aplicada aquí
con una técnica concreta y medible para seguros.
- **Fuente:** F-231 (SOA Research Institute & RGA, equipo de Behavioral Science, "Searching for
  Simplicity: Improving Customer Comprehension in Life Insurance Through Behavioral Science", 2024,
  🔵B — dos RCT declarados, instituto de investigación de gremio actuarial + reasegurador, revisión por
  pares no verificada)
- **Leído a fondo:** 2026-09-26 (rgare.com bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — soa.org, theactuarymagazine.org y el press release de PR Newswire — el marco explícito
  Sistema 1/Sistema 2, la tarea de listar beneficiarios + calculadora como "fricción positiva", y el
  desglose de 59% en preguntas de terminología, ninguno capturado en el resumen de una línea ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numérica; refuerza con
  mecanismo explícito tesis 20 (saliencia+calculadora, no lenguaje simple solo, revierte el freno de
  precio percibido en vida individual) y conecta con la intuición 63 (F-225) como la misma familia de
  mecanismo — fricción deliberada que fuerza Sistema 2 — aplicada aquí con la técnica operacional
  concreta (listar beneficiarios) que el Playbook del Asesor podría adoptar en su sección de
  FAQs/glosario.

### 151. Un riesgo regulatorio citado por su escala agregada ("7 millones de audios") puede estar ocultando que el sujeto investigado ya es la propia compañía, no un competidor de referencia
F-70 se citaba hasta hoy solo por la cifra de fiscalización de INDECOPI (7M de audios,
26 empresas sancionadas). Leerlo a fondo — reconstruyendo el contexto vía `WebSearch`
porque gob.pe está bloqueado por el proxy — encontró que el universo fiscalizado
nombra explícitamente los tres sectores bajo lupa (bancario, seguros, telecom) y que,
más importante, **Rímac Seguros y Reaseguros** tiene proceso sancionador propio abierto
desde julio de 2025 (junto con BBVA, 600,000+ llamadas), no solo Pacífico Seguros como
tesis 8 registraba hasta ahora. También confirmó que INDECOPI construyó su capacidad de
auditoría con IA **antes** de que la Ley 32323 que endurece la sanción entrara en
vigencia (investigaciones iniciadas en 2024, ley promulgada después) y que el tiempo
real de apertura a sanción en firme es de ~7 meses (caso Scotiabank: proceso abierto
sept-2025, resuelto abr-2026). **Heurística de decisión:** cuando una tesis de riesgo
regulatorio cita una escala agregada o un "competidor del sector" como evidencia,
releer la fuente para verificar si el sujeto exacto ya es la propia organización —
la escala agregada puede estar a un paso de dejar de ser una analogía y pasar a ser
un hecho propio; y verificar si la capacidad de fiscalización ya existía antes de la
ley formal, porque eso cambia el reloj de "cuándo llega el riesgo" de "cuando se
apruebe la norma" a "ya, con la norma como acelerador, no como origen".
- **Fuente:** F-70 (🔵B, INDECOPI, comunicado oficial, 2025)
- **Leído a fondo:** 2026-09-27 (gob.pe bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — Infobae, Forbes Perú, El Comercio, Andina y `consumidor.gob.pe`, la propia
  plataforma de reclamos de INDECOPI, convergen en la fecha jul-2025 y la cifra de 600,000+
  audios contra Rímac y BBVA — ninguno de estos detalles estaba en el resumen de una línea
  ya citado en el ledger)
- **Conexión razonada, no forzada:** matiza directamente tesis 8 (actualizada hoy con este
  hallazgo) y el Riesgo de "contacto comercial no consentido" — el expediente de Rímac no
  tiene todavía su propio F-n en `codice.md`, recomendado para la próxima corrida de
  `cronista`.

### 152. Una revisión oficial de evidencia que concluye "funciona, pero depende de las condiciones institucionales" es más útil que una que promete un efecto universal del método
F-387 (Public Design Evidence Review, Reino Unido) se citaba solo por su alcance y su
desfase de publicación (~15 meses, corpus pre-IA generativa). Leído a fondo, el hallazgo
central no es "el diseño público funciona" sino que el mismo diseño rinde muy distinto
según las condiciones institucionales que lo rodean: liderazgo que valore la
experimentación, equipos con tiempo/espacio real para entender el problema antes de
diseñar, y sistemas de rendición de cuentas que toleren aprender de lo que no funcionó.
La revisión se construyó de tres papers de literatura + un banco de casos + entrevistas
con líderes de diseño, entre 2023 y 2025 — no es un solo estudio, es una síntesis
deliberada de múltiples fuentes con ese mismo mensaje repetido. **Heurística de
decisión:** antes de adoptar una práctica de diseño/innovación citando su evidencia de
respaldo, separar si esa evidencia atribuye el resultado al **método en sí** o a las
**condiciones organizacionales** bajo las que se ejecutó — copiar el método sin las
condiciones (tiempo, mandato, tolerancia a iterar) es la forma más común de que una
adopción interna no replique el resultado citado, y el riesgo no aparece en el material
promocional del método, solo en la revisión de evidencia seria.
- **Fuente:** F-387 (🔵B, Cabinet Office / Policy Design Community, Reino Unido,
  revisión de literatura comisionada por gobierno, 2025)
- **Leído a fondo:** 2026-09-27 (gov.uk bloqueado por el proxy del entorno; reconstruido vía
  `WebSearch` — Digital Government Hub y los propios PDFs de `assets.publishing.service.gov.uk`
  listados en resultados de búsqueda — el detalle de que la revisión combina tres literature
  reviews + banco de casos + entrevistas, y la frase textual sobre qué habilita que el diseño
  rinda, no estaban en el resumen de una línea ya citado)
- **Conexión razonada, no forzada:** no cambia la confianza de ninguna tesis numérica de
  seguros; refuerza el estándar de escrutinio que tesis 21 ya aplica a cifras de ROI de
  diseño, ahora extendido a cualquier "funciona" sin condiciones declaradas — aplica
  igual de directo a cualquier apuesta de innovación/design thinking interna de Rimac.

### 153. Un mito de tasa de fracaso puede sobrevivir 40+ años a su propia refutación empírica porque a alguien le conviene la versión alarmista, no porque falte evidencia
F-431 (Castellion & Markham 2013) se citaba solo por la cifra correctora (30-49% de
fracaso real vs. 80-95% del mito). Leído a fondo: la síntesis cubre 19 estudios
empíricos de 1945 a 2004 — seis décadas, más de mil unidades de negocio — con el
mismo veredicto consistente (~40%, hasta 49% en consumo masivo), y el propio título
del paper nombra el mecanismo por el que el mito sobrevive pese a esa evidencia:
*argumentum ad populum* (se acepta porque todos lo repiten, no porque se haya
verificado) más interés propio de quien se beneficia de la versión más alarmante —
la cifra de 80% le da más urgencia y justificación de presupuesto a cualquiera que
venda un método para "evitar el fracaso". La búsqueda no localizó qué actor específico
originó la cifra de 80%, pero sí confirma que se le ha atribuido falsamente incluso a
Harvard Business School. **Heurística de decisión:** frente a cualquier estadística de
fracaso/riesgo que circula sin fuente primaria rastreable y que justifica comprar un
método, un consultor o un presupuesto de mitigación, presumir que puede estar
inflada por el propio interés de quien la repite — y buscar activamente si existe una
síntesis correctora publicada por la misma disciplina (como este paper) antes de
adoptar la cifra alarmista por default; el mismo patrón ya se documentó en el node de
diseño/innovación con el ROI del diseño y el "impuesto de verificación" (tesis 21).
- **Fuente:** F-431 (🔵B, Castellion, G. & Markham, S. K., *Journal of Product
  Innovation Management* 30(5), 2013 — síntesis peer-reviewed de 19 estudios primarios
  1945-2004)
- **Leído a fondo:** 2026-09-27 (onlinelibrary.wiley.com bloqueado por el proxy del
  entorno; reconstruido vía `WebSearch` — ResearchGate, Semantic Scholar, EconBiz y
  varios resúmenes de segunda fuente que citan el rango exacto 30-49% y el mecanismo de
  *argumentum ad populum* + interés propio del título — el rango exacto de seis décadas
  y "más de mil unidades de negocio" no estaba en el resumen de una línea ya citado)
- **Conexión razonada, no forzada:** confirma sin cambiar confianza la tesis del node de
  innovación ya registrada en `codice.md` bajo F-431 (desmonte del mito 80-95%); conecta
  como la misma familia de intuición 111 (verificar separación de sesgo de publicación
  vs. heterogeneidad real antes de citar un promedio) — aquí aplicado a un mito de
  industria en vez de a un meta-análisis académico.

### 154. Un expediente regulatorio recién abierto tiene dos cifras — la multa máxima amenazada y la multa real resuelta — y la brecha entre ambas suele ser enorme
F-117 en el ledger solo registra el artículo de **apertura** del caso (marzo 2025):
50,000 audios de Impulsa365 analizados, multa potencial citada ">S/2 millones". Leído a
fondo vía `WebSearch` (la resolución final, sep-2025, no estaba en el resumen de una línea
ya citado): de esos 50,000 audios solo **1,395 llamadas (2.8%)** carecían de consentimiento
verificable, y la multa final fue 21.49 UIT a Pacífico Seguros (S/114,971.5) + 8.80 UIT a
Impulsa365 (S/47,080) — **S/162,051.5 en total, ~8% de los S/2M amenazados en la apertura**.
El caso sigue dentro del plazo de apelación (no es cosa juzgada todavía). **Heurística de
decisión:** al evaluar la exposición de un expediente regulatorio **abierto pero no
resuelto** — como el propio de Rímac (tesis 8, expediente activo desde jul-2025, 600,000+
llamadas bajo fiscalización), tratar la cifra de apertura (universo auditado, multa máxima
legal) como techo de exposición, no como expectativa central. El patrón Pacífico sugiere
que el volumen fiscalizado es la base de *auditoría*, no la base de *sanción*, y que la
multa real suele aterrizar en una fracción pequeña tanto del universo de llamadas como del
máximo legal citado al abrir el caso — sin que eso implique que el riesgo no sea real: solo
recalibra la magnitud esperada del desenlace más probable frente al peor caso.
- **Fuente:** F-117 (🔵B, INDECOPI/Infobae — el ledger solo tiene el artículo de apertura de
  marzo 2025; la resolución final de sep-2025 con las cifras reales todavía no tiene su
  propio F-n)
- **Leído a fondo:** 2026-09-28 (infobae.com bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` — Forbes Perú, Infobae [artículo de resolución, 17-sep-2025],
  RPP, Gestión, Panamericana, Diario Correo, Exitosa Noticias, eBiz y Lima Gris convergen en
  las mismas cifras de resolución)
- **Conexión razonada, no forzada:** matiza directamente tesis 8 y el Riesgo asociado
  (expediente propio de Rímac) — no baja la confianza de que el riesgo es real y activo,
  pero calibra la magnitud esperada de una eventual sanción si el patrón se repite.
  Recomendado que `cronista` registre la resolución de sep-2025 como F-n propio (distinto de
  F-117, que solo cubre la apertura).

### 155. Subsidiar el canal preferido sin cambiar el incentivo del proveedor puede empujar el volumen hacia el canal saturado por defecto, no hacia el nuevo
F-112 ya registraba "éxito limitado" de Healthier SG en Singapur. Leído a fondo vía
`WebSearch`: el mecanismo específico es que los subsidios a médicos de familia privados no
fueron suficientes para que abandonen su práctica establecida y absorban el rol de
gatekeeper — pero los mismos subsidios dirigidos sí abarataron la atención en las
policlínicas públicas, y el resultado documentado fue **más visitas a policlínicas ya
sobrecargadas** (que no tienen el rango de servicios para manejo crónico), no la migración
esperada hacia el médico de familia asignado. **Heurística de decisión:** al diseñar un
incentivo de precio para dirigir demanda hacia un canal preferido (aquí, médico de familia;
en el proyecto, cualquier programa de derivación/steering), verificar que el *proveedor* del
canal preferido tenga también un incentivo para aceptar el rol, no solo que el *paciente*
tenga un incentivo de precio para elegirlo — si el proveedor no cambia de comportamiento, el
subsidio puede filtrarse hacia el canal de default ya saturado en vez de crear el canal
nuevo, generando sobrecarga en vez de alivio.
- **Fuente:** F-112 (🔵B, Ministerio de Salud de Singapur / Commonwealth Fund, s.f.)
- **Leído a fondo:** 2026-09-28 (moh.gov.sg bloqueado por el proxy del entorno; reconstruido
  vía `WebSearch` — White Paper oficial de Healthier SG, Ministry of Health Newsroom,
  revisión académica 2025 en *Taylor & Francis* sobre fortalecimiento de atención primaria en
  Singapur)
- **Conexión razonada, no forzada:** misma familia que intuición 108 (F-108: el ahorro de un
  modelo de atención primaria alternativo depende de si cambia el incentivo del proveedor,
  no del canal de acceso) — aquí con evidencia de que el fracaso de ese cambio de incentivo
  produce un efecto secundario negativo concreto (sobrecarga del canal público por defecto),
  no solo "no funcionar"; contexto para tesis 23 (riesgo de steering hacia canal más barato).

### 156. Dos cifras de estudios distintos de la misma empresa, citadas bajo un solo resumen y URL, pueden no compartir metodología ni pertenecer al mismo estudio
El resumen del ledger para F-353 combina bajo una sola URL (a) ahorro de US$462/miembro
comprometido/año (4% reducción de siniestros) y (b) mejora de mortalidad 42%/76% por status
Diamond. Leído a fondo vía `WebSearch` (vitalitygroup.com bloqueado por el proxy): la cifra
(a) sí corresponde al Impact Study 2024 validado por Arbital Health — metodología de
*propensity score matching* entre miembros de alto y bajo compromiso (edad, género, código
de relación, zona geográfica, conteo de condiciones crónicas), sobre >40,000 miembros de 5
clientes (2018-2022), ROI 1.8x sobre siniestros directos (excluye farmacia). La cifra (b) de
mortalidad por status Diamond **no aparece en ninguna cobertura de este estudio 2024** —
probablemente pertenece a un estudio actuarial distinto y más antiguo de Vitality/Discovery
sobre mortalidad por nivel de status. **Heurística de decisión:** cuando el resumen de una
fuente del ledger mezcla dos tipos de cifra bajo una sola URL corporativa (aquí, resultado
de siniestros y resultado de mortalidad), verificar que ambas vengan del mismo estudio antes
de citarlas juntas como una sola pieza de evidencia — la validación actuarial independiente
certifica específicamente la metodología del estudio que la acompaña, no necesariamente
cualquier otra cifra que viaje adjunta en el mismo resumen.
- **Fuente:** F-353 (🔵B, Vitality Group; validación actuarial de Arbital Health, 2024)
- **Leído a fondo:** 2026-09-28 (vitalitygroup.com bloqueado por el proxy del entorno;
  reconstruido vía `WebSearch` — comunicado propio de Vitality confirmando metodología,
  BusinessWire con el desglose ROI 180%/4%/US$462, página propia del Impact Study)
- **Conexión razonada, no forzada:** misma familia que intuición 134 (F-32, Swiss Re: un
  resumen de ledger empalma dos comunicados distintos bajo una sola URL) y 79 (F-90,
  verificar el registro primario antes de heredar una atribución); sin tesis numerada propia
  de Vitality en el documento — queda como advertencia de higiene de cita para cualquier uso
  futuro de F-353 en un argumento de negocio.

### 157. Un constructo "moderador" que solo modera una de las rutas testeadas no es confianza general — es confianza atada a la presión social, y el web-skill no mueve la intención
F-191 (Hanaysha et al., *Jindal Journal of Business Research* 12(2), 233-250, 2023), leído vía
`WebSearch` (sagepub bloqueado; repositorio de Sunderland + abstract): de cinco determinantes
(web skills, utilidad percibida, normas subjetivas, seguridad web percibida, facilidad de uso), cuatro
predicen la intención de compra online de seguro de vida en Malasia; **web skills no** (hipótesis no
soportada), y la confianza solo modera la ruta *normas subjetivas → intención*, no las demás. El resumen
del ledger ("la confianza modera la relación…") se lee fácil como moderación general. **Heurística:**
al usar un "moderador" como palanca, verificar *qué rutas* modera; aquí la confianza amplifica el
empuje social (recomendación de pares/familia), no reemplaza la seguridad ni la facilidad de uso. Para
Perú: la jugada es diseñar la prueba social/referido dentro del flujo digital, no solo "generar
confianza" en abstracto. Muestra malaya, transversal, autorreportada — intención, no compra.
- **Fuente:** F-191 (🔵B, revista arbitrada; indexación no verificada)
- **Leído a fondo:** 2026-09-29 (abstract y ficha vía `WebSearch`; texto completo no accesible)
- **Conexión razonada, no forzada:** apoya tesis 16 (asesor se redistribuye por complejidad) sin
  cambiar su confianza; misma familia que intuición 29 (actitud vs. conducta).

### 158. Un titular de consultora ("duplica la retención") puede no estar en el informe público que lo respalda — buscar el número en el documento, no en el resumen
F-376 (McKinsey, bancaseguros, s.f.; el informe es de 2018 según el Global Bancassurance Forum), leído
vía `WebSearch` sobre el informe (PDF público y páginas de McKinsey): lo verificable es que la
bancaseguros LatAm creció 12.3% en primas 2011-2017, llega a ~80% de la distribución de vida/pensiones
en Brasil y ~25% del no-vida en Chile, y que **>60% de consumidores LatAm quieren un recorrido híbrido**
(autoservicio + asistido). **La cifra "phygital duplica la retención a primer año" no apareció** en el
material accesible. No la doy por falsa —el informe completo no se pudo abrir— pero deja de ser dato
citable con confianza; queda como *instinto respaldado por preferencia declarada*. **Heurística:** una
cifra de retención de una consultora sin muestra ni definición de "retención" se trata como hipótesis a
testear en piloto propio, y la preferencia declarada por lo híbrido (>60%) es la parte sólida.
- **Fuente:** F-376 (🔵B, McKinsey)
- **Leído a fondo:** 2026-09-29 (informe abierto solo parcialmente vía `WebSearch`)
- **Conexión razonada, no forzada:** matiza tesis 16 (ver nota de hoy); misma familia que intuiciones
  134 y 156 (resumen del ledger vs. fuente primaria).

### 159. Cuando una fuente es un caso de fraude en un estudio usado por tu industria, la pregunta útil es qué decisiones se apoyaban en él, no si el paper fue retractado
F-24 (Bazerman, *Inside an Academic Scandal*, MIT Press, 2025; + Science/NPR), leído vía `WebSearch`:
el artículo PNAS 2012 (Shu, Mazar, Gino, Ariely, Bazerman) sobre firmar la declaración de honestidad
*antes* de un formulario incluía dos estudios fraudulentos por procesos distintos y con personas
distintas; los datos de la aseguradora (The Hartford) eran una muestra pequeña mezclada con números
"sintetizados o fabricados" (fuente distinta en el archivo). La industria de seguros adoptó la firma-al-
inicio como nudge estrella. **Heurística:** ante una retractación, mapear qué decisiones internas
descansan en ese efecto y re-testearlas en la propia población; la falla del nudge de "firma primero" no
prueba que la honestidad no se pueda inducir, solo que esa evidencia no sostiene la decisión. Refuerza
tesis 6 (testear en la propia población) sin cambiar su confianza.
- **Fuente:** F-24 (🔵B, libro académico de coautor + investigaciones institucionales)
- **Leído a fondo:** 2026-09-29 (Science/NPR/Chronicle/Data Colada vía `WebSearch`)
- **Conexión razonada, no forzada:** tesis 6; intuiciones 7 y 19 (el aviso ya vive en el análisis, no
  en el titular).

### 160. Un revés de política de seguros se mide en cuánto tarda la reversión y en quién la dispara, no en el titular de "presión pública"
F-345 (Anthem/Elevance, límite de tiempo de anestesia, dic-2024), leído vía `WebSearch` (Medscape, CNN,
NPR, Healthcare Brew, ASA): la política (pagar anestesia solo hasta los minutos de los valores CMS
Physician Work Time; denegar si se reporta más) se publicó el 1-dic para CT, NY y MO con vigencia en
febrero, y se retiró el 5-dic (~4 días). El detonante fue **cabildeo previo de los anestesiólogos + escalada
pública**, y el asegurador lo encuadró como "desinformación generalizada", no como error propio. Healthcare
Brew añade que la controversia siguió (proyectos de ley posteriores). **Heurística:** cuando un asegurador
introduce un límite unilateral sobre un acto clínico, el costo reputacional llega antes que el ahorro; la
jugada segura es pilotear con el prestador en la mesa. Y si retrocedes, retroceder sin reconocer el fondo
deja el riesgo latente en la legislación.
- **Fuente:** F-345 (🔵B, prensa establecida + comunicados oficiales)
- **Leído a fondo:** 2026-09-30 (`WebSearch`; NBC directo no consultado)
- **Conexión razonada, no forzada:** riesgo de steering/empujón sin respaldo (tesis 23); intuición 155.

### 161. "Tamaño del sector" no es "efecto del diseño": las cifras sobre el diseño se actualizan a la alza y aun así no prueban causalidad
F-263 (Design Council/UAL, *Design Economy*), leído vía `WebSearch`: el ledger cita £97,4bn (4,9% del GVA,
2019); la edición más reciente que encontré reporta **£136,7bn en 2023 (5,5% del GVA)**, más que el comercio
minorista (£114bn), con dos tercios (£90,6bn) generados por diseñadores **fuera** de las industrias de
diseño, y trabajadores con habilidades de diseño ~47% más productivos que el promedio. La fuente sigue
siendo dimensionamiento: el 47% es correlación (quién es contratado con esas habilidades), no el efecto
de invertir en diseño. **Heurística:** cuando la cifra sube, revisar si cambió la definición o el año antes
de usarla como argumento; y no pasar de "el diseño pesa X" a "invertir en diseño rinde Y". Filas del
ledger con cifra de un año quedan viejas: actualizar F-263 es tarea de `cronista`, no mía.
- **Fuente:** F-263 (🔵B, organismo oficial UK)
- **Leído a fondo:** 2026-09-30 (`WebSearch`; PDF completo no abierto)
- **Conexión razonada, no forzada:** node tendencias-diseno-innovacion §2; misma familia que 134 y 156.

### 162. Cuando una empresa se niega a publicar churn, NDR>100% no es respuesta: pedir la cohorte
F-427 (Barclays sobre Lovable), leído vía `WebSearch`: tráfico −40% desde el pico (sep-2025), valuación
implícita del banco US$1,8B, y Barclays anota que Lovable **nunca ha divulgado churn**. En paralelo la
empresa reporta NDR >100% (nov-2025) y ARR que se multiplica mientras el tráfico cae; la cobertura
posterior menciona rondas mucho más altas (US$6,6B dic-2025; US$13,3B ago-2026, sin verificar en fuente
primaria). El estudio de Barclays no se abrió: es la cifra de un analista, no un filing. **Heurística:**
tráfico y ARR contradictorios se reconcilian con retención por cohorte; si la empresa no la muestra, la
valuación descansa en fe. Y una ronda posterior alta no refuta al analista: mide el apetito del inversor,
no la retención. Refuerza H14 del node sin cerrarla (instinto, no dato).
- **Fuente:** F-427 (🔵B, analista de banco vía resúmenes)
- **Leído a fondo:** 2026-09-30 (`WebSearch`; documento Barclays no accesible)
- **Conexión razonada, no forzada:** node tendencias-diseno-innovacion §11.9 / H14.

### 163. El sistema de salud ejemplar tiene capas, y la capa que cubre al promedio no es la que protege al más vulnerable
F-102 (Commonwealth Fund, perfil de Singapur), leído vía `WebSearch` (la URL está bloqueada por el proxy; el
perfil PDF 2026 aparece en resultados pero no se abrió). Lo que sí se vio: las "3M" (MediSave ahorro
obligatorio, MediShield Life seguro básico universal, MediFund red focalizada) y un dato que el resumen
del ledger no trae: **69% de los residentes además tiene un Integrated Shield Plan privado** y solo 31%
queda en MediShield Life puro. **Heurística:** al importar un "modelo" de cobertura, preguntar qué
porcentaje vive realmente en cada capa; el modelo no es la capa básica, es la mezcla. Para Perú: la
jugada no es copiar el ahorro obligatorio sino la capa complementaria que absorbe al segmento medio
(instinto, no dato). Las cifras ~85% y ~10% del ledger no las verifiqué hoy.
- **Fuente:** F-102 (🔵B, organismo de política de salud)
- **Leído a fondo:** 2026-10-01 (`WebSearch`; URL bloqueada)
- **Conexión razonada, no forzada:** node mecanismos-seguros-salud (Singapur 3M); misma familia que 155.

### 164. Un glosario oficial define el término, no el momento en que el cliente lo necesita
F-11 (glosario SBS), leído vía `WebSearch` (URL bloqueada). El glosario define, p. ej., deducible como el
importe o porcentaje del daño que debe pagar el asegurado para que la aseguradora brinde la cobertura. En
el extracto que obtuve no vi coaseguro; no puedo afirmar que falte, solo que no lo confirmé. Y normativa SBS
exige a las empresas explicar el alcance de deducibles/copagos/coaseguros cuando los aplican: la obligación
está en el punto de venta, no en el portal. **Heurística:** una fuente normativa vale por la obligación
que impone al proveedor, no por la definición que publica; auditar si la aseguradora cumple en el flujo de
venta. Conecta con tesis 2 (coaseguro como cuello de comprensión).
- **Fuente:** F-11 (🔵B, regulador; sin año "s.f.")
- **Leído a fondo:** 2026-10-01 (`WebSearch`; extracto parcial)
- **Conexión razonada, no forzada:** glosario-seguro-salud-peru; tesis 2.

### 165. Un experimento en una sola empresa puede ser riguroso en su interior y aun así no generalizar; la variabilidad menor es el hallazgo más transferible
F-259 (Silva, Rocha, Davila, Pinto), leído vía `WebSearch` (arXiv bloqueado; la ficha confirma envío del
14-jul-2026, SBES 2026, 49 desarrolladores, Angular/iOS/Android, empresa brasileña, dos ciclos). Resultado:
−46,7% a −69,4% en tiempo de entrega, mayor completitud y **menor variabilidad**. Confirmé fuente y cifras
con la ficha, no con el texto completo. **Heurística:** cuando un efecto de productividad viene de una
sola organización con su propio design system, tomar el piso (menos varianza) y descontar el techo
(la magnitud). Sigue en conflicto con F-257 (METR) sin que yo pueda arbitrar.
- **Fuente:** F-259 (🔵B, experimento controlado, aceptado en SBES 2026)
- **Leído a fondo:** 2026-10-01 (`WebSearch`; texto completo no abierto)
- **Conexión razonada, no forzada:** node tendencias-diseno-innovacion §2.3 / H6.

### 166. Un margen "delgado" por semestre puede ser compresión de un año fuerte, no el nivel normal del negocio; mirar la dirección y la causa, no solo el nivel
F-193 (NAIC, mid-year 2025), confirmada vía `WebSearch` (el PDF aparece en los resultados; no abrí el texto
completo). Ganancia de suscripción de USD 8,9 mil millones, margen 1,8% (vs. 2,7% un año antes, −26,5% en
ganancia), con primas netas +15,3%, inscritos +11,6% y beneficios hospitalarios/médicos +16,2%: el loss ratio
subió 150 pb a 88,6% y el flujo operativo cayó 45%. **Heurística:** el 1,8% no se lee como "así de delgado es
el negocio", sino como "el costo médico creció más rápido que la prima en una industria que además crecía en
volumen"; el dato accionable es la brecha entre crecimiento de prima y de siniestralidad. Es un semestre, no
un ciclo: no extrapolar. Refuerza el cuidado con el que uso F-193 junto a F-203 (ver 168).
- **Fuente:** F-193 (🔵B, regulador oficial, datos agregados)
- **Leído a fondo:** 2026-10-02 (`WebSearch`; informe completo no abierto)
- **Conexión razonada, no forzada:** node mecanismos-seguros-salud (ciclo de rentabilidad).

### 167. Un tope regulatorio de margen se mide por lo que devuelve y por lo que evita gastar de más, no solo por el reembolso
F-197 (CMS/Commonwealth Fund), vía `WebSearch`. Confirmé el mecanismo (80% individual/grupo pequeño, 85% grupo
grande) y la cifra de ~USD 11,8 mil millones devueltos en 2012-2023. El análisis de Commonwealth citado en las
búsquedas sumó, en los primeros tres años, más de USD 5 mil millones de beneficio combinando rebates **y**
menor gasto administrativo previo: el efecto principal de la regla es de comportamiento anticipado. **Heurística:**
al evaluar un tope de margen, el reembolso observado subestima el efecto; la mayor parte opera antes, vía diseño
de precios y gasto. Además la cifra de la ficha es "s.f./2019" y la de 11,8 mil millones es posterior: dos
fechas bajo un solo registro (cf. intuición 156). No hay análogo peruano verificado: instinto, no dato.
- **Fuente:** F-197 (🔵B, regulación oficial + fundación de políticas)
- **Leído a fondo:** 2026-10-02 (`WebSearch`; healthcare.gov/commonwealthfund no abiertos)
- **Conexión razonada, no forzada:** node mecanismos-seguros-salud (MLR / regla 80-20).

### 168. Antes de usar una cifra récord de una empresa cotizada como contraste, reconciliarla con el comunicado: dos lecturas del mismo trimestre pueden diferir de tamaño y de signo
F-203 (Allianz, 1T 2026). La ficha del ledger dice "utilidad operativa de Vida y Salud EUR 2.400 M en el 1T 2026
(+11,1% interanual)". Las búsquedas de hoy (comunicado oficial, financial supplement y prensa financiera) muestran
otra cosa para el segmento Vida/Salud: resultado operativo ≈ EUR 1,35-1,4 mil M en el trimestre, **−5,1%
interanual** y por debajo del consenso (EUR 1,42 mil M), mientras el récord corporativo vino de P&C. No pude abrir
el comunicado para zanjarlo; la cifra de 9.000 M anual 2025 no la verifiqué. **Heurística:** una cifra "récord"
usada como contraste (aquí contra el 1,8% de F-193) se concilia con el comunicado antes de entrar a una tesis;
puede ser otro perímetro (p. ej. segmento distinto, no solo salud) o un error de transcripción. **Acción:**
marqué F-203 como *por verificar* para `cronista`; mantengo en cero el peso de F-203 en tesis hasta que se reconcilie.
- **Fuente:** F-203 (🔵B; la discrepancia baja su uso, no su nivel, hasta verificar)
- **Leído a fondo:** 2026-10-02 (`WebSearch`; allianz.com aparece en resultados, texto no abierto)
- **Conexión razonada, no forzada:** F-193 como contraste; node mecanismos-seguros-salud.

### 169. Validación técnica no es validación clínica: preguntar qué evidencia de uso real respalda al sistema, no solo su precisión
F-62 (marco FDA para SaMD con IA/ML, vía revisión académica). La búsqueda de hoy confirma la distinción
(analítica/técnica: el software procesa bien el input; clínica: el output sirve a la finalidad en la población
objetivo y el contexto de uso real) y agrega un dato incómodo: alrededor de la mitad de los dispositivos de IA
autorizados por FDA no reportaba datos de validación clínica, porque la vía 510(k) admite datos no clínicos por
equivalencia. **Heurística:** "tiene aprobación/sello" no responde si fue validado en uso real; pedir qué tipo
de validación respalda el sello. Aplicable a cualquier triage con IA que se presente como "validado". No abrí el
PDF de medRxiv ni encontré datos de Omaolo en la búsqueda; la cifra de "la mitad" es de una nota de prensa
médica, no verificada contra el estudio original.
- **Fuente:** F-62 (🔵B)
- **Leído a fondo:** 2026-10-03 (`WebSearch`; PDF original no abierto)
- **Conexión razonada, no forzada:** modelo salud-IA-farmacias (silent trial, doble validación).

### 170. Un hallazgo que beneficia a quien lo publica no se descarta, se rebaja: separar el dato del incentivo
F-455 (BCG). El comunicado oficial confirma revenue 2025 de US$14,4 mil M (+7%, 22.º año de crecimiento; servicios
de IA/tecnología >40%), pero sigue siendo autorreportado de una empresa privada. La encuesta de innovación
(>1.000 ejecutivos; 3% "listo" en 2024 vs. 20% en 2022) es el tipo de cifra que expande el mercado de quien
vende la cura. **Heurística:** ante un hallazgo alarmista de un vendedor, usar la dirección (cayó) con cautela
y la magnitud (3%) como instinto hasta ver una réplica independiente; el incentivo no invalida, baja la confianza.
- **Fuente:** F-455 (🟠D revenue / 🔵B encuesta, según ledger)
- **Leído a fondo:** 2026-10-03 (`WebSearch`; comunicado de BCG en resultados, texto no abierto)
- **Conexión razonada, no forzada:** node tendencias-diseno-innovacion (§12.6).

### 171. Un ranking de innovación se lee por sus dos sub-índices: Perú puede estar fallando en convertir, no en invertir
F-466 (WIPO GII). Perfil 2025 del país: puesto 80 de 139, 8.º de 21 en LatAm y Caribe, 23.º de 36 en ingreso
medio-alto, **72.º en insumos y 91.º en productos**. Es decir, rinde peor en lo que sale que en lo que entra.
**Heurística:** antes de concluir "falta inversión en innovación", comparar insumos vs. productos; el diagnóstico
y la jugada cambian. La edición 2026 está anunciada como publicada, pero la búsqueda de hoy no devolvió el
puesto de Perú; no lo cito y queda como fecha de falsación pendiente para `cronista`.
- **Fuente:** F-466 (🔵B; fuente primaria WIPO)
- **Leído a fondo:** 2026-10-03 (`WebSearch`; PDF de perfil 2025 en resultados, no abierto)
- **Conexión razonada, no forzada:** node tendencias-diseno-innovacion (§12.4).

### 172. Un combined ratio sano con prima plana no es una buena noticia para el mercado: la suscripción disciplinada compra tiempo, no valuación
F-481 (Root, Q2 2026). Combined ratio neto 92,1% (vs. 95,2%), pero prima devengada −1% y acción −10%; en la
búsqueda de hoy, 483.921 pólizas (+6%) y 51% de las nuevas ventas por socios/agentes independientes (44% hace un
año). Es decir: la rentabilidad mejoró mientras el crecimiento se frenó y el canal se desplazó hacia terceros.
**Heurística:** ante un insurtech "rentable", mirar siempre el trío ratio–crecimiento–canal; un ratio que mejora
mientras se encoge puede ser selección de riesgo por retirada, no ventaja estructural.
- **Fuente:** F-481 (🔵B)
- **Leído a fondo:** 2026-10-04 (`WebSearch`; carta a accionistas no abierta)
- **Conexión razonada, no forzada:** tesis 25.

### 173. Lo que el usuario califica mejor puede ser lo que lo daña: la métrica de satisfacción no sirve para auditar un asesor de IA
F-488 (Science, 2026). 11 modelos afirman las acciones del usuario 49% más que humanos; tres experimentos
preregistrados (2.405 participantes): una sola interacción adulada sube la convicción de tener razón y baja la
disposición a reparar, y aun así los usuarios la califican mejor, confían más y quieren volver. **Heurística:**
si el incentivo de entrenamiento y la preferencia del usuario apuntan al mismo sesgo, la satisfacción/NPS es una
métrica contaminada; exigir una prueba adversarial (el asesor debe poder decir "no te conviene") antes de lanzar.
- **Fuente:** F-488 (🔵B)
- **Leído a fondo:** 2026-10-04 (`WebSearch`; texto completo no abierto)
- **Conexión razonada, no forzada:** tesis 22 y node conducta-humano-ia.

### 174. Antes de poner IA "al lado" de un humano, preguntar si la tarea es de decidir o de crear: en decidir, el combo promedio rinde peor que el mejor solo
F-516 (meta-análisis, 106 experimentos, 370 efectos). g = −0,23: las combinaciones humano-IA rinden en promedio
peor que lo mejor de humano o IA por separado; las pérdidas se concentran en tareas de decisión y las ganancias en
creación de contenido. **Heurística:** diseñar el reparto por tipo de tarea, no por entusiasmo; en decisiones de
alto costo (suscripción, triage, reclamos) medir primero humano solo, IA sola y combo, y quedarse con el mejor.
Límite: la ventana es 2020-2023, anterior a los modelos actuales.
- **Fuente:** F-516 (🟢A según ledger)
- **Leído a fondo:** 2026-10-04 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tesis 9/23 (triage IA) y node conducta-humano-ia.

### 175. Cuando una caída de demanda se mide en una plataforma, leerla como señal de dirección y de a quién golpea, no como tamaño del mercado
F-521 (Hannane, Demirci & Zhu, *Management Science* 71(10), 2025; diferencias en diferencias sobre una plataforma freelance
global). Tras la IA generadora de imágenes, las ofertas de creación de imágenes cayeron ~17%; tras ChatGPT, −21% en
escritura y programación a 8 meses, y la caída fue mayor donde la gente conocía más la sustituibilidad. Los trabajos que
quedan son más complejos y mejor pagados. **Heurística:** el hallazgo causal es sobre *demanda por tarea automatizable en
una plataforma de contratación por encargo*, no sobre empleo total del oficio; sirve para decidir qué tareas de un
servicio dejan de ser diferenciador (lo estandarizable) y cuáles suben de valor (lo complejo), no para proyectar
desempleo de diseñadores. Límite: una sola plataforma; leí el resumen de la revista, no el PDF.
- **Fuente:** F-521 (🟢A según ledger)
- **Leído a fondo:** 2026-10-05 (`WebSearch`; PDF no abierto)
- **Conexión razonada, no forzada:** node tendencias-diseno-innovacion (H34); no toca tesis de seguros.

### 176. Un resultado nulo de personalización no prueba que personalizar sea inútil: prueba que el mensaje base ya hacía el trabajo
F-499 (Hackenburg & Margetts, PNAS 2024; experimento preregistrado). Los mensajes de GPT-4 con microtargeting no fueron
estadísticamente más persuasivos que un mensaje genérico bien hecho; la influencia del LLM parece residir en la calidad
del mensaje base, no en el ajuste individual. **Heurística:** antes de pagar por datos individuales (pricing, mensajes
de venta de seguros), correr el A/B contra el mejor genérico, no contra un genérico pobre; si el piso ya es bueno, el
dato personal añade riesgo regulatorio y desconfianza sin retorno. Límite: contexto político con GPT-4; en seguros el
retorno podría diferir y está en tensión con F-491 (+81,7% con datos demográficos), que no pude verificar hoy.
- **Fuente:** F-499 (🟢A según ledger)
- **Leído a fondo:** 2026-10-05 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tesis 22 (personalizar no es gratis) y tesis 13 (divulgación progresiva de datos).

### 177. Si una palanca sube la persuasión y baja la exactitud, la métrica de conversión sola premia al sistema equivocado
F-489 (Hackenburg et al., *Science*; 3 experimentos, 19 LLMs, 707 temas, 76.977 participantes, 466.769 afirmaciones
verificadas). El post-entrenamiento sube la persuasión hasta 51% y el prompting estratégico hasta 27%, pero donde la
persuasión sube, la exactitud factual baja de forma sistemática; modelos pequeños afinados igualan a los grandes.
**Heurística:** en un asesor conversacional de seguros, medir conversión *junto con* exactitud de lo afirmado (auditoría
de afirmaciones), y exigir ambas; el optimizador de conversión empujará hacia más densidad de información dudosa.
Nota: no hay barrera de escala, así que el riesgo no es exclusivo de actores grandes. Límite: contexto político.
- **Fuente:** F-489 (🟢A según ledger)
- **Leído a fondo:** 2026-10-05 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tesis 9/23 y node conducta-humano-ia (HC adulación/persuasión).

### 178. Un metaanálisis de efecto "modesto pero significativo" se lee por su mediador: la personalización persuade por relevancia percibida, no se frena por intrusividad
F-519 (Yeo, Chu & Li, *Journal of Advertising Research* 65(4), 2025 — no *Journal of Advertising* como dice el ledger; 53 estudios
experimentales, ~12.000 participantes). La personalización supera al anuncio genérico en persuasión, actitud e intención, pero el
efecto global es **modesto**; el modelo estructural meta-analítico indica que la **relevancia percibida** media por completo el
efecto, mientras la intrusividad percibida no lo explica. **Heurística:** antes de pagar por datos para personalizar, preguntar si
el mensaje será *percibido* como relevante para esa persona; si no, el costo del dato no compra nada. Y no leer "no hay
intrusividad en el modelo" como licencia: es promedio de laboratorio, no mide contextos de dato sensible (ver tesis 22, F-518).
- **Fuente:** F-519 (🟢A según ledger; ficha con revista y autoría imprecisas — corregir vía `cronista`)
- **Leído a fondo:** 2026-10-06 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tesis 22 (backfire de personalización) y entrada 176; aquí el contrapeso: el efecto medio es positivo pero chico.

### 179. Cuando el ledger atribuye un paper a un autor de otro paper, verificar la autoría antes de heredar la cifra o el contraste
F-490 está registrado como "Hackenburg et al., *Nature Communications* 2025", pero la búsqueda indica que el artículo "LLM-generated
messages can persuade humans on policy issues" es de Bai, Voelkel, Muldowney, Eichstaedt & Willer (3 experimentos preregistrados,
4.829 participantes): los mensajes de LLM persuaden tanto como los de personas legas; la persuasión del LLM se asocia a percibir
más hechos, evidencia y razonamiento con voz desapasionada, la humana a percibir originalidad. Lo de Hackenburg (*AI & Society*,
y *Science* en F-489) es otro trabajo. **Heurística:** una atribución cruzada entre papers vecinos es señal de que el resumen se
armó de memoria o de snippet; antes de citar a un "equipo" como respaldo doble, comprobar que son dos estudios y no uno. El
hallazgo útil para negocio: un asesor de IA persuade por *aparentar* rigor (hechos, lógica), no por calidez — encaja con entrada 177.
- **Fuente:** F-490 (🟢A según ledger; autoría a corregir, nivel de rigor se mantiene)
- **Leído a fondo:** 2026-10-06 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tesis 9/23 y entrada 177; no cambia confianza de ninguna tesis.

### 180. Una correlación positiva diseño→ROA en panel observacional es un argumento de mecanismo (ventas), no una prueba de que invertir en diseño paga
F-514 (Han, Tang & Li, *International Review of Economics & Finance* 102, 2025; 8.671 observaciones empresa-año de firmas chinas
cotizadas, 2017-2023; efectos fijos y aleatorios; índice compuesto por PCA). Los cuatro subtipos de patentes de diseño y el índice
tienen efecto positivo y significativo sobre ROA; la **mediación por crecimiento de ventas** sugiere que el diseño sube la
productividad de activos vía ingresos, no vía costos. **Heurística:** el valor del hallazgo es el mecanismo testeable (¿sube la
venta?), no el coeficiente; las firmas rentables también patentan más diseño (causalidad inversa) y las patentes de diseño miden
diseño *industrial/de producto*, no diseño de experiencia. Para el CoE: medir el ROI de diseño por la métrica de venta intermedia.
- **Fuente:** F-514 (🟢A según ledger; observacional)
- **Leído a fondo:** 2026-10-06 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tesis 21 (ROI de diseño por mecanismo); refuerza sin cambiar confianza.

### 181. Un meta-análisis de XAI dice "explicar ayuda poco sobre la sola predicción"; lo que sube el efecto es el sesgo del estudio, no la explicación
F-498 (Haag, *Journal of Decision Systems*, 2026; meta-análisis, 4.589 participantes XAI vs. sin apoyo y 7.706 XAI vs. solo IA). El apoyo
con IA explicable mejora el desempeño frente a no tener apoyo, pero la ganancia **adicional de la explicación** sobre la predicción sola es
pequeña; el tipo de explicación no modera de forma significativa, y los estudios con mayor riesgo de sesgo reportan efectos mayores.
**Heurística:** al evaluar "añadir explicaciones" a un asesor de IA, separar dos contrastes (vs. nada, vs. IA sola) y desconfiar del efecto
grande reportado por estudios débiles; el gasto en explicabilidad se justifica por confianza/regulación, no por desempeño de decisión.
- **Fuente:** F-498 (🟢A; meta-análisis arbitrado, leído por resumen)
- **Leído a fondo:** 2026-10-07 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** entrada 174 (humano+IA en decisión); no cambia confianza de ninguna tesis.

### 182. Una revisión sistemática de design thinking que entrega un "marco" describe el proceso; no prueba que el proceso cause resultados
F-524 (Rösch, Tiberius & Kraus, *European Journal of Innovation Management* 26(7), 2023; 164 artículos). Corrige el ledger, que dice "autoría no
capturada": son esos tres autores. La revisión organiza factores de contexto individuales y organizacionales, etapas y resultados del design
thinking; su aporte es de mapa, no de efecto. **Heurística:** una revisión que ordena la literatura mide cuánto se ha escrito y cómo se
define el método, no cuánto rinde; si la base de 164 artículos es mayormente casos y conceptual, el marco hereda esa debilidad. Para el CoE:
usarlo como lista de factores a medir en un piloto propio, no como argumento de ROI.
- **Fuente:** F-524 (🟢A según ledger; revisión sistemática, leída por resumen; autoría a corregir en `cronista`)
- **Leído a fondo:** 2026-10-07 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tesis 21 (ROI de diseño por mecanismo); refuerza sin cambiar confianza.

### 183. "Innovar rinde" es cierto en promedio y depende de la apropiación y de la escala: integrar producto+proceso y ser grande cambia el resultado
F-525 (Rousseau, Mathias, Madden & Crook, *International Journal of Innovation Management* 20(3), 2016; meta-análisis de 62 estudios, 20 años;
corrige "autoría no capturada" del ledger). Vínculo fuerte innovación→desempeño, con contingencias: la inconsistencia entre indicadores de
desempeño se explica en parte por **quién se apropia** del valor, integrar innovación de producto y de proceso rinde más que producto solo, y
las firmas grandes capturan más. **Heurística:** antes de aceptar "la innovación paga", preguntar quién captura el retorno y si la empresa
tiene el tamaño y los procesos para internalizarlo; el promedio meta-analítico no se transfiere a un caso chico sin esa verificación.
- **Fuente:** F-525 (🟢A; meta-análisis arbitrado, leído por resumen)
- **Leído a fondo:** 2026-10-07 (`WebSearch`; paper no abierto)
- **Conexión razonada, no forzada:** tensión de magnitud con F-430 ya anotada en el ledger; no cambia confianza de tesis.

### 184. Un predictor que acierta no entiende la tarea hasta que sigue acertando con la consigna vaciada de sentido
F-563 (Binz, Akata, …, Schulz, *Nature* 644, 2025). Centaur (Llama 3.1 70B afinado con Psych-101: 160 experimentos, >60 mil participantes, >10 M de elecciones) predice mejor que los
modelos cognitivos clásicos la conducta de participantes no vistos y generaliza a dominios nuevos. La réplica crítica más concreta (equipo de Zhejiang, *National Science Open*) reemplazó las consignas por
una neutra del tipo "elige la opción A" y el modelo siguió produciendo las respuestas "correctas": señal de que aprendió la distribución de respuestas y no la tarea. Bowers y colegas reportan además memoria
y tiempos de reacción muy distintos a los humanos; Adolfi cuestiona que 160 experimentos cubran la cognición. **Heurística:** a cualquier modelo que predice conducta (personas sintéticas, scoring,
propensión a comprar) pedirle la prueba de la consigna vaciada: si la salida no cambia al quitarle el contenido que debería gobernarla, predice el hábito, no el mecanismo, y no sirve para escenarios nuevos.
- **Fuente:** F-563 (🟢A; el ledger lo marca "leído vía resumen")
- **Leído a fondo:** 2026-10-08 (`WebSearch`; críticas conocidas por resúmenes de prensa, ni Nature ni el artículo de Zhejiang abiertos)
- **Conexión razonada, no forzada:** tesis 27 (muestras sintéticas) y entrada 20 (LLM-as-judge no es vara neutral); no cambia confianza de tesis.

### 185. Un efecto de laboratorio con estímulos estilizados no llega a la góndola sin una prueba de campo: el señuelo asimétrico replica, pero con condiciones angostas
F-728 (Huber, Payne & Puto, *Journal of Consumer Research* 9(1), 1982). Agregar una opción dominada por una alternativa pero no por la otra aumentó la probabilidad de elegir la dominante, violando la
regularidad de la elección racional. La literatura posterior (Frederick, Lee & Baskin y Yang & Lynn, *Journal of Marketing Research* 51(4), 2014) muestra que el efecto aparece sobre todo con atributos
presentados en forma numérica y con estímulos estilizados; la réplica de los propios autores originales ("Let's Be Honest About the Attraction Effect") concede que replica con moderadores en ambos sentidos
y que en el mercado real casi no existen opciones completamente dominadas. **Heurística:** antes de poner un "plan señuelo" en una cotización, preguntar si en ese producto existe de verdad una opción estrictamente
dominada y qué tamaño de efecto sobrevive con estímulos reales; el valor es la pregunta de campo, no el titular de 1982. **Instinto (no dato):** en seguros, los planes se diferencian por deducibles y coberturas
que rara vez producen dominancia estricta, así que el efecto probablemente rinde menos que en el laboratorio.
- **Fuente:** F-728 (🟢A; experimento fundacional; el ledger aclara que no se obtuvo el abstract textual)
- **Leído a fondo:** 2026-10-08 (`WebSearch`; 1982 y comentarios de 2014 conocidos por fichas y resúmenes, ninguno abierto)
- **Conexión razonada, no forzada:** tesis 12 (estructurar la comparación, no podar el catálogo) y reglas RF de `fenomenos-psicologicos` (consultar el estado de replicación antes de apoyar una decisión); no cambia confianza.

### 186. Una revisión canónica enmarca una teoría; no es un efecto que se pueda convertir en palanca de diseño
F-689 (Barsalou, *Annual Review of Psychology* 59, 2008, pp. 617-645). Propone que la cognición se apoya en simulaciones modales (reactivar estados perceptivos, motores e introspectivos), estados corporales y
acción situada, frente a la cognición como cómputo sobre símbolos amodales. Es una revisión narrativa sin tamaño de efecto agregado, y ella misma dedica una sección a "malentendidos comunes" del enfoque.
**Heurística:** de un marco teórico no se deriva una palanca ("las señales corporales venden más"); lo que se convierte en decisión es un efecto concreto con su estado de replicación, y el priming
encarnado cargado a ese marco tiene historial de replicación mixto (ver reglas RF del node de fenómenos). Citar a Barsalou para legitimar un recurso de diseño sin pasar por el efecto específico es usar un mapa como medición.
- **Fuente:** F-689 (🟢A; revisión teórica arbitrada, leída por abstract)
- **Leído a fondo:** 2026-10-08 (`WebSearch`; solo abstract e índice; las críticas al enfoque —p. ej. Mahon y Caramazza, 2008— no se verificaron en esta lectura)
- **Conexión razonada, no forzada:** entrada 5 (buscar la literatura de malentendidos de un framework antes de aplicarlo) y entrada 182 (revisión = mapa, no efecto); no cambia confianza.

### 187. Una norma descriptiva cercana le gana al argumento de fondo — pero "cercana" significa la situación inmediata del cliente, no el promedio de la categoría
F-664 (Goldstein, Cialdini & Griskevicius, *Journal of Consumer Research* 35(3), 2008). Dos experimentos de campo en un hotel: la tarjeta "la mayoría de huéspedes reutiliza sus toallas" superó al llamado ambiental estándar, y la norma más local ("huéspedes de esta habitación") rindió más que la genérica del hotel. Es la "norma provincial": cuanto más se parece el grupo de referencia a la situación inmediata de quien decide, más pesa.
**Heurística:** al diseñar un mensaje social para seguros, la pregunta no es "¿uso una norma?" sino "¿qué tan parecido es el grupo citado a este cliente en este momento?" ("clientes de tu distrito con tu tipo de vehículo", no "peruanos"). Límites que esta lectura no resolvió: es conducta de bajo costo y alto anonimato (toallas); renovar una póliza o compartir datos tiene costo y otra carga emocional, y la réplica alemana (Bohner & Schlüter, 2014) existe pero no verifiqué sus cifras. Un dato de ejecución: hay que poder decir la cifra verdadera; una norma inventada es riesgo regulatorio (ver tesis 8 y 15).
- **Fuente:** F-664 (🟢A; experimentos de campo arbitrados, leída vía resúmenes de buscador)
- **Leído a fondo:** 2026-10-09 (`WebSearch`; resumen y literatura secundaria, no el PDF)
- **Conexión razonada, no forzada:** tesis 6 (testear en la propia población) y entrada 23 (efecto pequeño + canal barato); no cambia confianza.

### 188. Un meta-análisis con efecto "moderado a grande" sobre un constructo heterogéneo no dice cuánto pesa en una decisión concreta
F-738 (Stefan & David, *Journal of Applied Social Psychology* 43(2), 2013). Meta-análisis de experimentos sobre ilusión de control: D medio ponderado = 0,62 (IC95% 0,49-0,75). Los propios autores señalan alta heterogeneidad en las medidas dependientes, es decir, el "mismo" fenómeno agrupa cosas de naturaleza distinta. Además, la búsqueda arrojó un re-análisis posterior (Collabra) con evidencia fuerte de sesgo de publicación y efecto menor en manipulaciones de amenaza al control; no verifiqué que sea una crítica a este meta-análisis en particular, y el buscador no confirmó la autoría de la ficha (el ledger dice Stefan y David; otra tesis la cita así, indirecto).
**Heurística:** antes de usar una D grande para justificar un diseño ("darle sensación de control al cliente sube la contratación"), preguntar qué mide la variable dependiente y si hay corrección por sesgo de publicación. Un IC angosto sobre un promedio heterogéneo es precisión sobre algo que no es una sola cosa.
- **Fuente:** F-738 (🟢A; meta-análisis arbitrado, cifras leídas en resumen)
- **Leído a fondo:** 2026-10-09 (`WebSearch`; autoría no confirmada por el buscador, queda para `cronista`)
- **Conexión razonada, no forzada:** entrada 15 (el método de medición condiciona el "efecto estrella") y 186; no cambia confianza.

### 189. Un efecto canónico de laboratorio se lee por sus condiciones de borde: el aliado único reduce la conformidad más de lo que la presión grupal la crea
F-647 (Asch, *Psychological Monographs* 70(9), 1956). Con mayoría unánime de cómplices, ~un tercio de los ensayos críticos terminaron en conformidad (la fuente secundaria da 36,8% sobre 123 sujetos; Asch subrayaba que ~25% nunca se conformó). Cuando un cómplice rompía la unanimidad, la conformidad bajaba a ~5-9% según fuentes de segunda mano, sin verificar contra el original. Réplicas posteriores (Bond & Smith, 1996, 133 estudios) muestran variación por cultura y época, y réplicas exactas con tasas muy bajas (Perrin & Spencer).
**Heurística:** la palanca de negocio del hallazgo no es "la gente se conforma" sino "la unanimidad es frágil": un solo referente discrepante deshace gran parte del efecto. Para prueba social en seguros (reseñas, "otros eligieron"), una sola voz creíble en contra pesa más que un volumen de coincidencias; y las cifras de 1956 son de laboratorio, con tasas que cambian con cultura y época, no un parámetro para `lapuerta`.
- **Fuente:** F-647 (🟢A; monografía experimental, cifras de dissent tomadas de materiales didácticos, no del original)
- **Leído a fondo:** 2026-10-09 (`WebSearch`; lectura débil: fuentes secundarias)
- **Conexión razonada, no forzada:** entrada 186 (marco vs. efecto) y tesis 6; no cambia confianza.

### 190. Un efecto fundacional puede ser real en su muestra y casi nulo al replicarse a gran escala: el tamaño de efecto de 1998 no es parámetro, y el desacuerdo entre meta-análisis es la señal
F-707 (Baumeister, Bratslavsky, Muraven & Tice, *JPSP* 74(5), 1998). Cuatro experimentos pequeños: resistir chocolates o suprimir emociones llevó a abandonar antes tareas imposibles; de ahí el «agotamiento del ego». La búsqueda de hoy no trajo el texto original sino la secuela: un meta-análisis posterior halló d≈0,62, otro corrigió el sesgo de estudios pequeños y quedó cerca de cero, y el Registered Replication Report multilab de 2016 (23 laboratorios, ~2.141 participantes) dio d≈0,04, IC95% [−0,07; 0,15], que incluye el cero. Los autores originales respondieron que el protocolo no era el suyo. Lectura débil, vía resúmenes de repositorios.
**Heurística:** cuando dos meta-análisis del mismo efecto discrepan en un orden de magnitud, el efecto no está medido; lo que existe es un debate sobre el método. Para decisiones de negocio («el cliente decide peor cuando está cansado o saturado»), no usar el d original ni suponer que «la fatiga de decisión» es una palanca de diseño; exigir una prueba en el propio flujo de cotización.
- **Fuente:** F-707 (🟢A como paper original; la fuerza real hoy depende de réplicas que el ledger no recoge: brecha a registrar por `cronista`)
- **Leído a fondo:** 2026-10-10 (`WebSearch`; lectura débil, solo la secuela de réplicas)
- **Conexión razonada, no forzada:** entradas 188 (D grande sobre constructo heterogéneo) y 189 (cifras de laboratorio); no cambia confianza.

### 191. Informar la espera calma la percepción pero puede empeorar la evaluación: reducir el error de estimación no es subir la satisfacción
F-673 (Antonides, Verhoef & van Aalst, *Journal of Consumer Psychology* 12(3), 2002). Dos experimentos de campo con esperas telefónicas reales de un servicio comercial. La percepción del tiempo sigue una función potencia; la evaluación depende sobre todo de la distancia entre la espera aceptable y la percibida, y el costo monetario por minuto agrava el efecto negativo de esperar. Informar la espera esperada redujo la sobreestimación pero reforzó el efecto negativo de la espera percibida sobre la evaluación. Lectura vía resumen y fichas de repositorio; tamaños de muestra y modelos no confirmados.
**Heurística:** al rediseñar una espera (call center, aprobación de siniestros, cola del chatbot), separar dos métricas: cuánto cree el cliente que esperó y cuánto le satisfizo. Una barra de progreso o un «te atendemos en 12 min» puede ganar en la primera y perder en la segunda si la cifra es larga. Probar con el tiempo real prometido, no con el mejor caso, y no prometer más de lo que la operación cumple.
- **Fuente:** F-673 (🟢A; experimento de campo, 2002, sector telecom, extrapolación a seguros es instinto)
- **Leído a fondo:** 2026-10-10 (`WebSearch`; lectura débil, resumen)
- **Conexión razonada, no forzada:** tesis 16 (reclamo digital como punto de falla) como hipótesis de prueba; no cambia confianza.

### 192. Un muestreo sintético que imita bien el promedio puede fallar al retratar al grupo: mirar la dispersión y la distancia al endogrupo, no solo la media
F-553 (Wang, Morgenstern & Dickerson, *Nature Machine Intelligence*, 2025; arXiv 2402.01908). Estudio con ~3.200 humanos de 16 identidades contra cuatro LLM con consigna de identidad. Los modelos «malrepresentan» (sus respuestas se acercan más a cómo el exogrupo describe al grupo que a cómo se describe el grupo) y «aplanan» (pierden la diversidad interna). Los autores lo atribuyen a la función de entrenamiento y a que el modelo no sabe qué respondería realmente un miembro del grupo; el prompting en inferencia atenúa, no elimina. El título cambió entre la versión arXiv de 2024 («no pueden reemplazar») y la publicada («pueden retratar mal»). Venue no verificado por mí, solo secundarios.
**Heurística:** al validar personas o encuestados sintéticos, comparar la varianza interna del grupo y la cercanía al autorretrato, no solo si la media coincide con la encuesta. Un segmento «NSE C, provincia» simulado con poca dispersión es una caricatura que parece dato. Úsalo para ordenar hipótesis y calibra con humanos del segmento, como ya dice la tesis 27.
- **Fuente:** F-553 (🟢A; estudio grande, leído por resumen y citas)
- **Leído a fondo:** 2026-10-10 (`WebSearch`; lectura débil)
- **Conexión razonada, no forzada:** tesis 27 y `lapuerta` (validar dispersión intra-segmento); refuerza la confianza Media de tesis 27, no la sube.

### 193. Un efecto de priming que no replica en réplicas directas y con más poder no entra a un diseño; el nulo bien hecho pesa más que el original pequeño
F-711 (Earp, Everett, Madva & Hamlin, *Basic and Applied Social Psychology*, 2014). Réplicas directas del estudio 2 de Zhong y Liljenquist (limpieza física y pureza moral), con los materiales originales, 153 participantes (más de cinco veces el original) y muestras de varios países: no hallaron el efecto Macbeth en ningún experimento. Los autores no dicen que el efecto no exista; piden reevaluar la evidencia. Un meta-análisis posterior de 15 estudios (*Replication*) da g≈0,17 en total y g≈0,07 en laboratorios independientes: casi nada.
**Heurística:** antes de usar un efecto de «limpieza», «sensación física» o priming en un mensaje o en un flujo de venta, pedir las réplicas directas y mirar el resultado de los laboratorios independientes, no el estudio fundacional. Si el efecto solo vive donde lo midió quien lo propuso, se trata como hipótesis.
- **Fuente:** F-711 (🟢A; réplica directa; leída por resumen y reseñas, lectura débil)
- **Leído a fondo:** 2026-10-11 (`WebSearch`)
- **Conexión razonada, no forzada:** refuerza la lectura de 190 (el desacuerdo entre estudios es la señal); no toca ninguna tesis.

### 194. Después de un desastre, la crisis aguda es casi universal y se disipa en un año: el momento del contacto importa más que el perfil
F-751 (Culquichicón et al., *PLOS Global Public Health*, 2024). Cohorte de 179 madres de Piura tras el Niño costero de 2017, medidas a los 3, 8 y 12 meses. Estrés postraumático: 38,1% → 1,9% → casi 0%. Inseguridad alimentaria severa: 90,0% → 31,8% → 13,1%. El capital social cognitivo alto subió (42,1% → 86,7% → 77,7%) y los autores sugieren que ayudó a recuperarse. Es observacional y sin grupo control: asociación, no causa. Muestra de tres distritos, no de todo el país.
**Heurística:** en un producto o mensaje para hogares afectados, la ventana útil es de meses y la necesidad inicial es de liquidez y comida, no de cobertura a largo plazo. Un contacto a los 3 meses y uno a los 12 hablan con personas distintas. Pide la curva en el tiempo, no una foto.
- **Fuente:** F-751 (🟢A; cohorte con tres cortes; leída por resumen, texto completo no abierto)
- **Leído a fondo:** 2026-10-11 (`WebSearch`)
- **Conexión razonada, no forzada:** apoya la tesis 26 (el hueco de RIMAC es la liquidez del hogar); no cambia su confianza porque el tamaño y el contexto son de un solo evento.

### 195. Tras un desastre el hogar recorta salud y educación; el seguro mide su valor en lo que evita recortar
F-753 (Malpartida & Guembes, Universidad de Piura, *Economía* PUCP, 95:69-93, 2025; DOI 10.18800/economia.202501.003). Diferencias en diferencias con panel de hogares 2015-2019: el Niño de 2017 redujo el gasto per cápita en salud y educación de los hogares rurales afectados de la costa norte. Los autores lo atribuyen al golpe al ingreso agrícola. Es una estimación sobre hogares rurales, no urbanos, y depende del supuesto de tendencias paralelas.
**Heurística:** al vender protección a un hogar expuesto, el argumento fuerte no es la pérdida del bien sino el recorte de gasto que se impone después (salud, educación). Antes de usar la cifra, verificar el tamaño del efecto en el texto completo y si aplica a hogares urbanos.
- **Fuente:** F-753 (🟢A; diferencias en diferencias; leída por resumen y ficha)
- **Leído a fondo:** 2026-10-11 (`WebSearch`; lectura débil, sin tamaño del efecto)
- **Conexión razonada, no forzada:** apoya la tesis 26 en el mecanismo (liquidez del hogar); no sube su confianza.

### 196. Un coeficiente medio de aversión a la pérdida (~2) es un punto de partida, no un parámetro de producto
F-727 (Brown, Imai, Vieider & Camerer, *Journal of Economic Literature* 62(2):485-516, 2024). Meta-análisis de 607 estimaciones de 150 artículos (1992-2017): el coeficiente medio es 1,955 (IC95% 1,820-2,102). Según el resumen, pocas características del diseño del estudio explican las diferencias entre estimaciones. La búsqueda no confirmó qué dice el texto sobre sesgo de publicación ni la dispersión entre estudios.
**Heurística:** que las pérdidas pesen "casi el doble" es un promedio sobre tareas de laboratorio. Antes de ponerlo en un mensaje o en una cotización, pide la dispersión y la similitud entre esas tareas y la decisión real de seguros. Un promedio estrecho no garantiza que aplique a tu población.
- **Fuente:** F-727 (🟢A; meta-análisis; leída por resumen y páginas secundarias, texto completo no abierto)
- **Leído a fondo:** 2026-10-12 (`WebSearch`; lectura débil, declarada)
- **Conexión razonada, no forzada:** ninguna tesis vigente cambia. Refuerza la tesis 6 (probar en la propia población, no copiar el tamaño de efecto de un paper).

### 197. La persuasión de una IA con datos personales es real en el laboratorio; su tamaño exacto y su transferencia al campo no están probados
F-542 (Salvi, Horta Ribeiro, Gallotti & West, *Nature Human Behaviour*, 2025). Experimento preregistrado con asignación aleatoria (diseño 2×2×3: oponente humano o GPT-4, con o sin datos sociodemográficos, tema de opinión más o menos fuerte). Los resúmenes coinciden en que GPT-4 con datos personales superó al humano: +81,2% de odds de cambiar la opinión y 64,4% de los pares no empatados. Las fuentes difieren en la muestra (900 en la versión publicada, 820 en el preprint), lo que confirma la nota del ledger. Las cifras salieron de resúmenes, no del artículo.
**Heurística:** el hallazgo dice que personalizar con datos del cliente aumenta el cambio de opinión en un debate corto entre desconocidos. No dice que un asesor conversacional venda más. Debate de opinión no es compra, y el ledger ya trae evidencia de que personalizar con datos sensibles puede restar conversión. Si Rimac usa datos del cliente en un asesor de IA, lo defendible hoy es un piloto con conversión medida y revisión legal, no la cifra de +81%.
- **Fuente:** F-542 (🟢A; experimento preregistrado; leída por resumen y fichas secundarias)
- **Leído a fondo:** 2026-10-12 (`WebSearch`; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la tesis 22 (personalizar con datos sensibles tiene riesgo propio) y con el riesgo regulatorio de la tesis 8. No cambia su confianza.

### 198. Un modelo que predice mejor las elecciones no es todavía una teoría: úsalo para detectar dónde falla la teoría vieja
F-566 (Peterson, Bourgin, Agrawal, Reichman & Griffiths, *Science* 372:1209-1214, 2021). Con unos 13 mil problemas de elección con riesgo (choices13k), redes neuronales entrenadas con elecciones humanas superaron a 21 teorías previas y recuperaron rasgos de la teoría prospectiva. La búsqueda no devolvió el artículo; esta entrada se apoya en la ficha del ledger y en mi conocimiento previo, que declaro como tal.
**Heurística:** el valor del modelo flexible es de diagnóstico: marca qué problemas la teoría clásica no explica, y ahí buscas el mecanismo. Pedirle recomendaciones de producto sin ese paso es confundir predicción con comprensión (misma cautela que en la entrada 184 sobre Centaur). Los problemas eran apuestas monetarias simples, no decisiones de seguros.
- **Fuente:** F-566 (🟢A; megaexperimento con aprendizaje automático; leída solo por ficha, lectura muy débil)
- **Leído a fondo:** 2026-10-12 (`WebSearch` sin acierto; lectura muy débil, declarada)
- **Conexión razonada, no forzada:** ninguna tesis vigente cambia. Respalda la tesis 27 en la idea de ordenar hipótesis y no estimar efectos.

### 199. Un golpe en el vientre materno deja huella medible años después; el seguro de hogar tiene que mirar también a los hijos por nacer
F-745 (Rosales-Rueda, *Journal of Health Economics* 62:13-44, 2018; revisada por pares). Compara la intensidad de las inundaciones de El Niño 1997-98 en Ecuador según el trimestre de gestación. La exposición en el tercer trimestre se asocia con bajo peso al nacer y menor talla a los 5-7 años; la del primer trimestre, con menor puntaje cognitivo. Según versiones previas del trabajo, el hogar también perdió ingreso y consumo, y las pruebas de falsación descartan que expliquen el resultado la fecundidad selectiva, la migración o la mortalidad infantil. Leída vía `WebSearch`: resumen y versiones previas, no el texto final (lectura débil, declarada).
**Heurística:** cuando un choque golpea al hogar, el costo más caro puede aparecer años después y en quien aún no nació. Un producto que solo repone el activo perdido no cubre ese costo; el que protege el consumo y la nutrición del hogar durante la crisis, sí. Es observacional con identificación geográfica: dice dirección y tamaño relativo, no cifra transferible a Perú.
- **Fuente:** F-745 (🟢A; cuasi-experimento por intensidad geográfica y trimestre de gestación)
- **Leído a fondo:** 2026-10-13 (`WebSearch`; resumen y versiones previas, lectura débil)
- **Conexión razonada, no forzada:** refuerza la tesis 26 (el hueco está en la liquidez del hogar). No cambia su confianza.

### 200. Una réplica de campo que confirma el mensaje y refuta la mejora prometida: separar «el mensaje funciona» de «la versión sofisticada funciona mejor»
F-665 (Bohner y Schlüter, *PLoS ONE* 9(8):e104086, 2014; revisada por pares). Réplica del famoso experimento de las toallas de hotel en dos hoteles alemanes (N=724 y N=204), con reutilización observada sin que el huésped lo supiera. Cualquier mensaje, estándar o de norma descriptiva, subió la reutilización frente a no poner mensaje. La norma descriptiva no superó al mensaje ambiental estándar, y el efecto de la cercanía del grupo de referencia (huéspedes de esta habitación) fue inconsistente entre los dos estudios. Leída vía `WebSearch` (resumen y ficha; lectura débil, declarada). Es más débil que el original de Goldstein et al. (2008).
**Heurística:** antes de pagar por una versión «social» o personalizada de un mensaje, medirla contra el mejor mensaje simple. Casi todo mensaje bate al silencio; la pregunta de negocio es cuánto agrega lo caro sobre lo barato. Es la misma lógica de la entrada 176 (el nulo del microtargeting), ahora con evidencia de campo.
- **Fuente:** F-665 (🟢A; réplica de campo con observación encubierta)
- **Leído a fondo:** 2026-10-13 (`WebSearch`; lectura débil)
- **Conexión razonada, no forzada:** respalda la tesis 6 (testear en la propia población, no copiar tamaños de efecto). Sin cambio de confianza.

### 201. Un efecto fundacional que no se replica con medición automática ni con experimentadores ciegos: no construir producto sobre él
F-705 (Bargh, Chen y Burrows, *JPSP* 71(2):230-244, 1996; revisada por pares, muestras pequeñas y cronometraje manual). Activar sin aviso el estereotipo de vejez haría caminar más lento a los participantes. Doyen et al. (*PLoS ONE*, 2012) no lo hallaron con cronometraje automático y mayor muestra; según un resumen secundario, el efecto solo aparecía cuando el experimentador conocía la hipótesis. Bargh respondió con diferencias de procedimiento y de cultura de la muestra. Los comentaristas coinciden en que la réplica pone en duda el mecanismo, no prueba por sí sola que el efecto sea cero. Leída vía `WebSearch` sobre la controversia, no el artículo original (lectura débil, declarada).
**Heurística:** cuando la medición original dependía del juicio humano y el estudio replicado con instrumentos automáticos no lo halla, el efecto vale como hipótesis, no como palanca. Un priming «de ambiente» (palabras, imágenes) no debería entrar a un flujo de venta o a una cotización sin prueba propia de campo.
- **Fuente:** F-705 (🟢A; fundacional del priming conductual; sin replicación directa exitosa)
- **Leído a fondo:** 2026-10-13 (`WebSearch`; lectura débil)
- **Conexión razonada, no forzada:** consistente con las entradas 190 y 193 (el nulo bien hecho pesa más que el original). Sin cambio de tesis.

### 202. Un efecto que «se apaga y prende» con el procedimiento: la brecha entre pagar y vender depende de cómo se pregunta, y aun eso se disputa
F-721 (Plott y Zeiler, *American Economic Review* 95(3):530-545, 2005; revisada por pares). Con entrenamiento previo en el mecanismo de elicitación, los autores no hallan brecha entre lo que se paga por una taza y lo que se pide por venderla, y concluyen que la brecha observada puede ser malentendido del participante y no aversión a la pérdida. Dos réplicas posteriores matizan: Isoni, Loomes y Sugden (2011) sostienen que datos no publicados del mismo estudio sí muestran brecha en loterías (los autores admitieron contaminación en esos datos), y Fehr, Hakimov y Kübler (2015) no logran reproducir la desaparición de la brecha con tazas. Leída vía `WebSearch` (resumen y literatura secundaria; lectura débil, declarada).
**Heurística:** cuando un efecto cambia de signo según el procedimiento, el tamaño que se cita es propiedad del método, no de la persona. Antes de usar la brecha de dotación para justificar un precio o un periodo de prueba, preguntar con qué procedimiento se midió y si se parece a cómo decide el cliente real. Es la misma lógica de la entrada 196 (aversión a la pérdida no es parámetro de producto).
- **Fuente:** F-721 (🟢A; experimentos de laboratorio, crítica central al efecto dotación; la ficha no recoge las réplicas)
- **Leído a fondo:** 2026-10-14 (`WebSearch`; lectura débil)
- **Conexión razonada, no forzada:** respalda la tesis 6 (medir en la propia población). Sin cambio de confianza. Pendiente para `cronista`: anotar en la ficha las réplicas de 2011 y 2015.

### 203. Muestras pequeñas, un solo laboratorio y medidas blandas: el patrón típico del priming encarnado que luego se cae
F-693 (Williams y Bargh, *Science* 322(5901):606-607, 2008; revisada por pares). Sostener un café caliente haría juzgar a un extraño como más «cálido». Estudios de 41 y 53 participantes. Lynott et al. (2014, multisitio) no hallaron efecto, y dos réplicas con más del triple de muestra (128 y 177) y procedimiento doble ciego tampoco (efectos cercanos a cero). Williams aceptó que la réplica fue cuidadosa pero defendió la teoría general; los replicadores piden réplicas conceptuales para juzgarla. Leída vía `WebSearch` (secundarias; lectura débil, declarada).
**Heurística:** un hallazgo de revista prestigiosa con unas decenas de participantes y una manipulación trivial (temperatura de una taza) es una pista para investigar, no una palanca de diseño. Si alguien propone «calidez física» o ambientación sensorial en una oficina o una pantalla de venta, pedir primero la réplica multisitio.
- **Fuente:** F-693 (🟢A en origen, pero la ficha ya advierte que no replicó; el rigor del diseño original no garantiza el hallazgo)
- **Leído a fondo:** 2026-10-14 (`WebSearch`; lectura débil)
- **Conexión razonada, no forzada:** consistente con las entradas 193 y 201 (el nulo bien hecho pesa más que el original). Sin cambio de tesis.

### 204. El experimento de campo que mapea la «frontera irregular» de la IA: ayuda dentro, daña fuera, y nadie ve dónde está el borde
F-582 (Dell'Acqua, McFowland, Mollick et al., *Organization Science*, 2026; experimento de campo con 758 consultores de BCG). Según la ficha, dentro de la frontera de capacidades de la IA los consultores completan más tareas, más rápido y con más calidad; fuera de ella, resuelven 19 puntos menos de respuestas correctas. La búsqueda de hoy no devolvió el artículo (solo avisos de empleo), así que no pude verificar las cifras ni el diseño: esta lectura se apoya únicamente en la ficha del ledger. Lectura muy débil, declarada.
**Heurística:** la pregunta útil sobre un asistente de IA no es «¿mejora la productividad?» sino «¿en qué tareas deja de ayudar y quién lo detecta?». Para un asesor conversacional de seguros, la ganancia media puede esconder el caso donde el cliente recibe una respuesta segura y equivocada. Mapear tareas dentro y fuera del borde antes de desplegar, y vigilar sobre todo lo que parece fácil pero no lo es.
- **Fuente:** F-582 (🟢A; experimento de campo; ficha del ledger, sin verificación propia hoy)
- **Leído a fondo:** 2026-10-14 (`WebSearch` fallida; solo ficha)
- **Conexión razonada, no forzada:** refuerza la tesis 10 (riesgo de sobreclamar precisión sin validación formal). Sin cambio de confianza.

### 205. La ceguera por falta de atención: la mitad no ve lo evidente cuando la tarea absorbe, y no lo sabe
F-682 (Simons & Chabris, *Perception*, 1999; paper revisado por pares, DOI 10.1068/p281059). Observadores que cuentan pases de básquet no ven, en cerca de la mitad de los casos, a una persona disfrazada de gorila que cruza la escena durante unos 5 segundos; con la tarea más difícil, falla más gente. La búsqueda de hoy no confirmó el tamaño de muestra (192) ni el desglose exacto: solo secundarias (resúmenes, un blog de réplicas). Lo que sí aparece es la extensión de Drew, Vo & Wolfe (2013), donde radiólogos expertos no vieron un gorila insertado en tomografías (cifra de 83%, sin verificar en el original). Lectura débil, declarada.
**Heurística:** lo que el usuario no ve no prueba que no esté en pantalla: cuando la tarea lo absorbe, ignora lo inesperado, aunque sea grande. Un aviso clave (exclusión, plazo, cláusula) puesto en el flujo de una tarea exigente puede pasar inadvertido; hay que probarlo con gente haciendo la tarea real, no preguntando si «lo vieron» después. Y no confiar en que el experto lo detecte por ser experto.
- **Fuente:** F-682 (🟢A; experimento original; secundarias hoy)
- **Leído a fondo:** 2026-10-15 (`WebSearch`; resúmenes y secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza el punto de la tesis 1 (divulgar no basta si no se mira). Sin cambio de confianza.

### 206. Bouba/kiki: un efecto robusto entre lenguas, pero con muestra por conveniencia y sin traducción a decisiones
F-676 (Ćwiek et al., *Phil. Trans. R. Soc. B*, 2022; DOI 10.1098/rstb.2020.0390). Experimento en línea con hablantes de 25 lenguas, nueve familias y diez sistemas de escritura: «bouba» se asocia con la forma redondeada más que «kiki», y la escritura casi no modifica el efecto (los de escritura latina, apenas más). La búsqueda de hoy no confirmó la cifra de 917 hablantes del ledger. Una secundaria avisa que los participantes salieron de las redes de los autores, así que no representan a cada comunidad. Lectura débil.
**Heurística:** un efecto percibido como universal puede ser real y aun así no servir para vender: que el sonido se asocie con la forma no dice cuánto pesa en el nombre de un seguro o en la elección. Antes de apoyar un nombre o un logo en esto, medir el efecto en la población propia y en la decisión real; pedir quién reclutó a los participantes.
- **Fuente:** F-676 (🟢A; revisado por pares; muestra por conveniencia según una secundaria)
- **Leído a fondo:** 2026-10-15 (`WebSearch`; resúmenes y repositorios; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las entradas 188 y 200 (efecto robusto en el laboratorio ≠ palanca de negocio). Sin cambio de tesis. Pendiente para `cronista`: verificar la cifra de 917 hablantes en el artículo.

### 207. Clima y conflicto: un resultado publicado en Nature puede depender de las decisiones del modelo, y las réplicas discrepan
F-756 (Hsiang, Meng & Cane, *Nature*, 2011). Panel global 1950-2004: en los trópicos, la probabilidad de nuevos conflictos civiles se duplica en años de El Niño frente a La Niña (hasta 21% de los conflictos). La búsqueda de hoy no devolvió el artículo, sí la disputa vecina: Buhaug (2010) halló que el vínculo clima-conflicto no resiste otros modelos y medidas; Burke, Hsiang y Miguel respondieron que sí resiste, y en 2014 se acusaron mutuamente de errores de codificación y estadística. Esa disputa es sobre un trabajo hermano (África), no sobre este paper; el desacuerdo de F-757 en el ledger apunta a lo mismo. Lectura débil.
**Heurística:** en un resultado de panel con consecuencias, preguntar qué decisiones del modelo (definición de conflicto, controles, periodo) lo sostienen, y buscar la reanálisis antes de citarlo. Para las tesis de El Niño: usar la relación como señal de contexto, no como cifra de impacto en el negocio de RIMAC.
- **Fuente:** F-756 (🟢A; panel revisado por pares; conclusión en disputa según el ledger)
- **Leído a fondo:** 2026-10-15 (`WebSearch`; el artículo no apareció; la disputa se conoce por trabajos hermanos; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la cautela de la tesis 26 (un evento, un contexto). Sin cambio de confianza.

### 208. Asch se replica en 2023 con el mismo 33% de error, y el incentivo no lo borra
F-649 (Franzen y Mader, *PLoS ONE*, 2023). Réplica con 210 participantes: el grupo sin incentivo erró 33% de las veces, igual que el original de Asch. Un brazo aleatorizado que pagaba por acertar bajó el error a 25%, no a cero. Con opiniones políticas la conformidad fue 38%. De los rasgos de personalidad probados, solo la apertura se asoció con la susceptibilidad. Es una réplica directa y abierta, de las pocas del grupo clásico que confirma el efecto.
**Heurística:** cuando una réplica con muestra propia confirma un efecto, vale más que diez citas del original, pero el número sigue siendo de laboratorio. Para una decisión: usar la presión del grupo como hipótesis de diseño (mostrar qué hacen los demás) y medir en la población real; un incentivo económico no reemplaza al diseño social.
- **Fuente:** F-649 (🟢A; réplica revisada por pares, N=210)
- **Leído a fondo:** 2026-10-16 (`WebSearch`; resumen del artículo y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 189 (la unanimidad es frágil). Sin cambio de tesis.

### 209. La prueba del malvavisco: la mitad del efecto original, y dos tercios menos con controles
F-740 (Watts, Duncan y Quan, *Psychological Science*, 2018). Réplica conceptual con datos del estudio NICHD (unos 918 niños, según prensa). En hijos de madres sin título universitario, un minuto más de espera a los 4 años predijo ~0,1 desviación estándar más de logro a los 15. Con controles de familia, habilidad temprana y hogar, la asociación cayó cerca de dos tercios. Los autores concluyen que cambiar solo la espera, sin cambiar las capacidades de fondo, tendría efectos mínimos. Lectura: el rasgo medido en un niño se confunde con su contexto.
**Heurística:** cuando una conducta "predice" un resultado, restar primero el contexto antes de tratarla como palanca. Para segmentar clientes por paciencia o ahorro (sesgo del presente en `lapuerta`), no atribuirle a la paciencia lo que es ingreso y entorno del hogar.
- **Fuente:** F-740 (🟢A; réplica conceptual revisada por pares; tamaño de muestra exacto sin ver en fuente oficial)
- **Leído a fondo:** 2026-10-16 (`WebSearch`; resumen y reseña de la APS; lectura débil, declarada)
- **Conexión razonada, no forzada:** misma lógica que la entrada 188 (un efecto grande sobre un constructo heterogéneo no es una palanca). Sin cambio de tesis.

### 210. Un programa de umbral sube ventas mientras dura, pero el retorno depende de quién canjea
F-1075 (Taylor y Neslin, 2005, clásico). Cuasiexperimento con control emparejado en una cadena de supermercados de EE.UU.: un programa de 8 semanas con premio al llegar a un umbral subió +6% las ventas de tienda. La reseña secundaria añade +17,5% de gasto semanal en las 4 semanas tras canjear y un retorno estimado cercano a 400%, con solo ~20% de clientes canjeando. La búsqueda de hoy no devolvió el artículo; todas las cifras vienen de una sola reseña de un proveedor de lealtad. Lectura muy débil.
**Heurística:** en un programa de recompensa, el retorno vive en la tasa de canje y en quién canjea, no en el promedio de miembros. Pedir primero esa distribución. Y si la cifra solo está en la web de quien vende lealtad, tratarla como pista, no como dato.
- **Fuente:** F-1075 (🟢A según el ledger; verificación solo secundaria; título y revista sin confirmar)
- **Leído a fondo:** 2026-10-16 (`WebSearch`; el artículo no apareció; lectura muy débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 28 sin subir su confianza. Pendiente para `cronista`: confirmar título y revista de F-1075.

### 211. El nulo de 17 laboratorios con protocolo fijo pesa más que el estudio original, aunque el original sea famoso
F-700 (Wagenmakers et al., 2016, *Perspectives on Psychological Science*). Informe de réplica registrado: 17 laboratorios siguen un mismo protocolo revisado antes de recolectar datos. La diferencia de "gracia" entre sonreír y fruncir con el lápiz en la boca es 0,03 puntos (IC 95%: −0,11 a 0,16), frente a 0,82 del estudio de 1988. La búsqueda de hoy confirmó cifras y diseño en el resumen y en copias del artículo; no recogió la respuesta de los autores originales, así que el debate sobre la conclusión queda sin cubrir.
**Heurística:** cuando existe una réplica múltiple preregistrada, esa cifra manda sobre la del estudio fundacional. Antes de usar un efecto "de manual" en un producto, buscar si tiene réplica de este tipo. Es la misma lección de las entradas 193 y 201, ahora con el caso más limpio.
- **Fuente:** F-700 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-17 (`WebSearch`; resumen y copias del artículo; lectura débil, declarada)
- **Conexión razonada, no forzada:** no toca ninguna tesis de seguros. Es criterio para evaluar cualquier efecto de "cognición encarnada" que alguien proponga como palanca.

### 212. Una muestra sintética puede acertar en la media y fallar en lo que se decide con ella
F-552 (Bisbee, Clinton, Dorff, Kenkel y Larson, 2024, *Political Analysis* 32(4):401-416). Los autores piden a ChatGPT 3.5 Turbo que adopte perfiles y puntúe 11 grupos sociopolíticos; frente a la encuesta real, las medias se parecen pero hay menos varianza, coeficientes de regresión distintos y respuestas que cambian con la redacción del pedido y con el paso de meses. La búsqueda de hoy confirmó autoría, revista y que usar la muestra sintética llevaría a menudo a conclusiones distintas; el texto completo del hallazgo no pudo leerse.
**Heurística:** validar una muestra sintética con la media no basta. Exigir comparar dispersión, coeficientes y estabilidad ante cambios de redacción. Aplica a `lapuerta` si alguna vez se simula con un LLM en lugar de reglas.
- **Fuente:** F-552 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-17 (`WebSearch`; ficha y resumen; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 27 sin subir su confianza; es un solo estudio, con un modelo antiguo.

### 213. Un estudio de caso de un solo evento enseña qué falló, no cuánto pagaría el mercado
F-755 (Yglesias-González et al., 2023, *PLOS ONE* 18(9), DOI 10.1371/journal.pone.0290767). Primer estudio integral del Niño Costero 2017 en Perú (economía, salud y gobernanza): clasifica el evento entre los tres más fuertes en lluvia e inundación de la literatura, con pérdidas económicas y daños de salud significativos, y concluye que las políticas deben basarse en el riesgo local y no en lineamientos nacionales. La búsqueda de hoy no abrió el texto completo; las cifras de personas afectadas de la ficha (~1,9 M, ~6%) no se confirmaron. Una cita posterior habla de más de 100 muertos y más de US$3.000 millones de pérdidas.
**Heurística:** un caso bien documentado sirve para ubicar el hueco (aquí, preparación y datos locales), no para dimensionar demanda de un producto. Para el tamaño del mercado hace falta otra fuente.
- **Fuente:** F-755 (🟢A según el ledger; estudio de caso, no causal)
- **Leído a fondo:** 2026-10-17 (`WebSearch`; resumen y citas; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 26 (el índice solo sirve si hay riesgo local bien medido) sin subir su confianza.

### 214. La demanda de seguro que nace de un siniestro es real, mide cerca de 10% y se apaga en unos 15 años
F-791 (Gallagher, 2014, *American Economic Journal: Applied Economics* 6(3):206-233). Panel nacional de inundaciones grandes en EE. UU.: la contratación de seguro de inundación sube alrededor de 9-10% el año siguiente al evento y vuelve a la línea base con el tiempo. Los vecinos no inundados del mismo mercado de televisión suben a un tercio de esa tasa. El autor lo explica con aprendizaje bayesiano con olvido. La búsqueda de hoy confirmó diseño, cifra del tercio y datos de replicación públicos en el resumen; no leí el texto completo (lectura débil, declarada).
**Heurística:** el siniestro abre una ventana corta de demanda, no un cambio permanente. Vender y retener dentro de esa ventana, y asumir que el olvido erosiona la cartera si no se renueva el recordatorio. El efecto en no afectados es de un tercio: sirve para dimensionar la campaña a zonas vecinas, no para extrapolar a todo el país.
- **Fuente:** F-791 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-18 (`WebSearch`; resumen del autor y de la AEA; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya las tesis del Niño Costero (ventana de demanda y retención) sin subir su confianza. Es EE. UU. y seguro público subsidiado (NFIP): la magnitud no se traslada a Perú sin dato local.

### 215. Canjear una recompensa mueve la compra antes y después, pero la causa puede ser el cliente y no el canje
F-1073 (Dorotic, Verhoef, Fok y Bijmolt, 2014, *International Journal of Research in Marketing* 31(4):339-355). Panel de 3.094 miembros de un programa sin caducidad de puntos: decidir canjear eleva la compra antes y después del canje, incluso cuando se canjea solo una fracción de los puntos. La búsqueda de hoy confirmó el resumen y los datos; no apareció el detalle del modelo (lectura débil, declarada).
**Heurística:** en datos de programas de lealtad, el cliente que canjea ya era el más activo. Antes de pagar por incentivar el canje, pedir un grupo de control que no lo reciba. El diseño es observacional.
- **Fuente:** F-1073 (🟢A según el ledger; observacional)
- **Leído a fondo:** 2026-10-18 (`WebSearch`; resumen y ficha; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la entrada 210 (el retorno vive en el perfil de canje). No cambia ninguna tesis. Pendiente para `cronista`: el título exacto es *Reward redemption effects in a loyalty program when customers choose how much and when to redeem*, con DOI 10.1016/j.ijresmar.2014.06.001, y el ledger lo marca como no verificado.

### 216. Una IA que conversa persuade con hechos, y los hechos pueden ser falsos
F-585 (Lin, Czarnek, Lewis, White, Berinsky, Costello, Pennycook y Rand, 2025, *Nature*, DOI 10.1038/s41586-025-09771-9). Experimentos aleatorizados en tres elecciones (EE. UU. 2024, Canadá 2025, Polonia 2025): conversar con una IA que defiende a un candidato movió la preferencia más que la publicidad en video típica. Persuadió sobre todo con hechos y evidencia, y no todos eran exactos; los modelos que defendían candidatos de derecha hicieron más afirmaciones inexactas. Los participantes sabían que la IA intentaba persuadirlos, y Nature advierte que no está claro si el efecto se sostiene fuera del experimento. La búsqueda de hoy confirmó esto en la nota de prensa; no leí el artículo (lectura débil, declarada).
**Heurística:** más persuasión de un agente conversacional no equivale a mejor decisión del cliente. En seguros, un asesor-IA que convence con datos sin verificar es un riesgo legal y reputacional, no una ventaja. Exigir que cada cifra que diga el agente tenga fuente.
- **Fuente:** F-585 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-18 (`WebSearch`; nota de prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la cautela sobre agentes conversacionales de venta sin subir ninguna confianza. Es política, no seguros.

### 217. Lo que el paciente recuerda del dolor sigue al pico y al final, no a la duración
F-716 (Redelmeier y Kahneman, 1996, *Pain* 66(1):3-8). Observacional, con dolor registrado en tiempo real en colonoscopía (n=154) y litotricia (n=133): el dolor total recordado sigue al pico y a los últimos minutos, y los procedimientos largos no se recuerdan como peores. El estudio de los minutos extra con el endoscopio quieto es otro, posterior (Kahneman, Redelmeier y Katz); la divulgación suele mezclarlos.
**Heurística:** el cliente juzga el servicio por su peor momento y por cómo termina, no por el promedio. En un siniestro, cuidar el cierre (pago, llamada final) vale más que acortar el trámite medio. Es observacional y de contexto clínico: se prueba en el flujo de reclamos propio antes de tratarlo como palanca.
- **Fuente:** F-716 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-19 (`WebSearch`; secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya el diseño de la experiencia de siniestro; no sube ninguna tesis.

### 218. El diseño escalonado se usa para evaluar lo que ya se despliega, y eso limita lo que prueba
F-646 (Mdege, Man, Taylor y Torgerson, 2011, *J Clin Epidemiol* 64(9):936-948). Revisión de 25 ensayos hasta enero de 2010: el diseño escalonado se usa sobre todo para evaluar intervenciones durante su despliegue rutinario, muchas ya consideradas más útiles que dañinas. Los autores marcan análisis dispares y reporte insuficiente.
**Heurística:** que un piloto sea escalonado no lo vuelve prueba fuerte: suele medir algo que ya se iba a desplegar, con tendencias temporales que hay que modelar. Pedir el plan de análisis antes de aceptar el resultado.
- **Fuente:** F-646 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-19 (`WebSearch`; resumen oficial y secundarias; el recuento de 25 se confirmó)
- **Conexión razonada, no forzada:** sostiene la cautela sobre el piloto de farmacias y triage con IA; sin cambio de confianza.

### 219. El efecto del rojo sobre el desempeño no sobrevive a las réplicas
F-679 (Elliot et al., 2007, *J Exp Psychol: General* 136(1):154-168). Seis experimentos de muestras pequeñas: ver rojo antes de una prueba empeora el desempeño. El meta-análisis de Gnambs (2020, 67 efectos, 38 muestras) halla d≈-0,06 en anagramas y d≈-0,04 en pruebas de conocimiento; el único efecto significativo (razonamiento, d≈-0,34) desaparece al corregir sesgo de publicación, y los estudios iniciales son los de efecto mayor.
**Heurística:** un efecto de color o de ambiente con muestras chicas y efectos que se encogen con el tiempo no es palanca de diseño. No rediseñar una interfaz de cotización por eso.
- **Fuente:** F-679 (🟢A según el ledger; el ledger no recoge la réplica de Gnambs: pendiente para `cronista`)
- **Leído a fondo:** 2026-10-19 (`WebSearch`; secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** misma lección que las entradas 203 y 211; sin cambio de tesis.

### 220. Un juego en la tienda puede restar: si el cliente no entra al juego, usa menos la oferta
F-1082 (Högberg, Shams y Wästlund, 2019, *J Retail Consum Serv* 50:298-304; autoría confirmada hoy, el ledger decía "no verificados"). Experimento de campo en un supermercado con clientes reales, con seguimiento ocular, registro del celular y elección. Un grupo recibía la oferta solo tras un quiz y otro la recibía directa. Quien no hizo el quiz usó más la oferta. Resultado principal: nulo o mixto, y el juego sin compromiso real puede bajar la conversión.
**Heurística:** poner una barrera lúdica delante de un beneficio es un costo de fricción, no un regalo. Antes de gamificar un canje o una cotización, probar la versión sin juego como control. Contrasta con el experimento del centro comercial asiático (F-1071), donde insignias y tableros sí subieron ventas: el contexto manda.
- **Fuente:** F-1082 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-20 (`WebSearch`; ficha de IDEAS y nota de la universidad de Karlstad; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 28 (el programa bien diseñado mueve más que el juego); no cambia su confianza.

### 221. Estudiar la conducta de una IA como se estudia a un animal: un marco útil, no un resultado
F-596 (Rahwan et al., 2019, *Nature* 568:477-486). Es un artículo de perspectiva, sin datos primarios. Propone estudiar a las máquinas con las cuatro preguntas de Tinbergen (mecanismo, desarrollo, función, historia) y pide métodos de la etología y la psicología, no solo de ingeniería. Los propios autores admiten que la analogía con los organismos es imperfecta.
**Heurística:** un marco ordena preguntas; no demuestra nada. Cuando alguien cite "la ciencia de la conducta de las máquinas" para respaldar una decisión, pedir el experimento que lo sostiene. Útil sí para planear la auditoría de un triage con IA: qué hace (mecanismo), cómo cambia con el uso (desarrollo), para qué sirve (función) y qué historia de datos arrastra.
- **Fuente:** F-596 (🟢A según el ledger; peer-reviewed, pero agenda y no estudio)
- **Leído a fondo:** 2026-10-20 (`WebSearch`; solo secundarias, sin el texto completo; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 10 (el fallo de un triage con IA está en la validación); sin cambio de confianza.

### 222. Un clásico desmontado por el archivo: antes de citar un experimento famoso, pedir quién dio las instrucciones
F-657 (Le Texier, 2019, *American Psychologist* 74(7):823-839). Investigación de archivo y entrevistas a 15 participantes: los guardias recibieron instrucciones precisas sobre cómo tratar a los presos, no se les dijo que eran sujetos de estudio, y la recolección de datos fue sesgada. Zimbardo respondió que el entrenamiento no invalida la lección central; esa disputa sigue abierta.
**Heurística:** cuando una conducta "emerge" en un experimento, mirar si el diseño la pidió. Vale igual para un piloto de venta o de triage: si el guion induce la conducta, el resultado mide el guion. Los detalles de las instrucciones salen de resúmenes de prensa; el texto del artículo no se pudo abrir.
- **Fuente:** F-657 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-20 (`WebSearch`; resumen oficial y secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** misma lección que las entradas 203, 211 y 219; sin cambio de tesis.

### 223. Un efecto de priming que depende de lo que el experimentador espera: antes de citarlo, preguntar quién midió y qué creía
F-706 (Doyen, Klein, Pichon y Cleeremans, 2012, *PLoS ONE* 7(1): e29081). Replican el estudio de la caminata lenta tras el priming de vejez, con cronómetro automático y más muestra: el primer experimento no halla efecto. En el segundo, el efecto aparece solo cuando los experimentadores creían que los participantes caminarían más lento. Los autores dicen que no es una simple profecía autocumplida y que el priming conductual puede existir por otros mecanismos; el debriefing sugiere que los participantes sí notaron los estímulos.
**Heurística:** si quien mide sabe qué resultado se espera, la medida puede traer su expectativa. Para un piloto de venta o de triage, el que cuenta los resultados no debe saber a qué grupo pertenece cada cliente. Lectura por resumen oficial y prensa; el texto completo no se abrió.
- **Fuente:** F-706 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-21 (`WebSearch`; resumen y secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** misma línea que las entradas 201, 203 y 211; sin cambio de tesis.

### 224. Lo universal y lo local conviven: una asociación puede ser casi idéntica entre países y aun así depender del país
F-678 (Jonauskaite et al., 2020, *Psychological Science* 31(10):1245-1260). Encuesta a 4.598 personas de 30 países y 22 lenguas, que asocian 20 emociones con 12 colores. Los patrones se parecen mucho entre países (similitud media r = 0,88), pero el país predice la asociación más allá del patrón común, y los países cercanos en lengua o geografía se parecen más entre sí.
**Heurística:** «es universal» y «hay que localizar» no se contradicen. Para un mensaje, un color o un símbolo en seguros, partir del patrón común y probar la variación local en Perú antes de asumirla. La muestra es por encuesta y de conveniencia; no mide conducta de compra. Lectura por resumen y repositorios.
- **Fuente:** F-678 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-21 (`WebSearch`; resumen y repositorios; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiz de la entrada 206 (bouba/kiki); sin cambio de tesis.

### 225. Replicar muchos efectos a la vez enseña que la replicabilidad vive en el efecto, no en la muestra
F-713 (Klein et al., 2014, *Social Psychology* 45(3):142-152). Trece efectos en 36 muestras (N = 6.344): diez se replicaron, uno con apoyo débil (contacto imaginado contra el prejuicio) y dos de priming no (bandera y conservadurismo; dinero y justificación del sistema). Laboratorio u online, EE.UU. o resto del mundo, casi no cambiaron los tamaños. No pude confirmar hoy el resultado del anclaje, que la ficha menciona.
**Heurística:** al evaluar un efecto, preguntar por su historial de réplicas, no por el tamaño de la muestra del estudio que lo cita. Los efectos de priming son los que más fallan; los de anclaje y encuadre suelen aguantar, pero eso queda por verificar en el artículo. Útil como filtro previo a cualquier diseño de mensaje.
- **Fuente:** F-713 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-21 (`WebSearch`; resumen y secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya las entradas 201, 203 y 219; sin cambio de tesis.

### 226. Una frase cambia el recuerdo: el verbo de la pregunta moldea lo que el cliente dice haber visto
F-732 (Loftus y Palmer, 1974, *Journal of Verbal Learning and Verbal Behavior* 13(5):585-589). Tras ver clips de choques, quienes oyeron "se estrellaron" (*smashed*) estimaron más velocidad que quienes oyeron "se golpearon", y una semana después más de ellos recordaron vidrios rotos que no existían. Las críticas que encontré hoy son de segunda mano: validez ecológica baja (clips de laboratorio), una réplica conceptual en deporte que no halló el efecto (Goldschmied, 2017) y una réplica multilaboratorio en preparación porque el material original está viejo y es difícil de reconstruir. No hallé un reanálisis estadístico publicado.
**Heurística:** en un siniestro, el guion del ajustador y el formulario condicionan lo que el asegurado declara. Redactar las preguntas en neutro antes de usar ese relato como prueba o como dato de satisfacción. El efecto es plausible y fundacional, pero su tamaño actual no está medido.
- **Fuente:** F-732 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-22 (`WebSearch`; secundarias y blogs; lectura débil, declarada)
- **Conexión razonada, no forzada:** se apoya en la entrada 217 (el cierre del siniestro) y en la 222 (el guion induce la conducta); sin cambio de tesis.

### 227. Antes de pulir una teoría, medir cuánto de lo predecible ya explica
F-568 (Fudenberg, Kleinberg, Liang y Mullainathan, 2022, *Journal of Political Economy* 130(4):956-990). Proponen la "completitud": qué fracción de la variación predecible capta un modelo, usando aprendizaje automático como techo. La aplican a loterías, juego inicial en juegos y secuencias aleatorias. El difícil es estimar el ruido irreducible; una vía es una tabla de consulta cuando hay muchas observaciones por perfil. El texto completo está tras muro de pago; no pude verificar las cifras, y la ficha misma las marca como no verificadas.
**Heurística:** ante un modelo de comportamiento (el nuestro de personas sintéticas incluido), preguntar cuánto queda por explicar antes de invertir en afinarlo. Si el techo es bajo, mejorar la teoría rinde poco; si es alto, hay variable por encontrar.
- **Fuente:** F-568 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-22 (`WebSearch`; resumen y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 198 (un predictor flexible diagnostica a la teoría); sin cambio de tesis.

### 228. Clima y brotes: la asociación es real en cada sitio, pero no es una tarifa
F-749 (Anyamba et al., 2019, *Scientific Reports* 9:1930; DOI 10.1038/s41598-018-38034-z). Asocia anomalías de 2015-16 con brotes: peste y cólera con lluvia sobre lo normal, dengue con temperatura sobre lo normal (p < 0,05), más hantavirus y Zika. El equipo emitió alertas basadas en pronósticos de NOAA y dice que varias se verificaron. El diseño es asociacional, y cada enfermedad responde a un factor distinto según la región. Hubo una corrección de autor en 2020 (afiliación y leyendas de figuras, no resultados).
**Heurística:** un pronóstico de El Niño sirve como alerta temprana de salud, no como precio de un seguro: dice dónde mirar, no cuánto cobrar. Para el Niño Costero 2026-27 apoya cobertura de salud y asistencia con disparador temprano.
- **Fuente:** F-749 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-22 (`WebSearch`; abstract, resumen y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 26 sin subir su confianza (un evento global, sin Perú en el estudio); sin cambio de tesis.

### 229. La conformidad cambia con la cultura y con la época: un efecto "universal" necesita su fecha y su país
F-648 (Bond y Smith, 1996, *Psychological Bulletin* 119(1):111-137). Meta-análisis de 133 estudios tipo Asch en 17 países. La conformidad es mayor en culturas colectivistas (Japón, Hong Kong, Fiji) que en individualistas (EE.UU., Reino Unido, Francia). Las fuentes que hallé hoy dicen además que bajó entre los años 50-60 y los 80-90; esa parte no pude confirmarla en el artículo. Todo lo leí en resúmenes didácticos, no en el texto.
**Heurística:** un efecto social medido en un país y una década no se traslada sin prueba. Antes de usar presión de pares o prueba social en un mensaje para Perú, buscar medición local reciente. Es la base cultural de la regla "testear en la propia población".
- **Fuente:** F-648 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-23 (`WebSearch`; resúmenes didácticos; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 208 (Asch replica con 33%); sin cambio de tesis.

### 230. El experimento de obediencia más famoso tiene un guion que se improvisó y una réplica que solo llega hasta la mitad
F-650 (Milgram, 1963, *Journal of Abnormal and Social Psychology* 67(4):371-378). 26 de 40 participantes (65%) llegaron a los 450 V, en una sola condición y sin grupo control. Gina Perry (*Behind the Shock Machine*) sostiene, tras revisar grabaciones y entrevistar a participantes, que los experimentadores improvisaron e insistieron más allá del guion, lo que pondría en duda qué midió el estudio. Burger (2009) replicó solo hasta 150 V con 70 adultos y halló obediencia apenas menor que la de 1963. No verifiqué las afirmaciones de archivo de Perry; las leí en reseñas.
**Heurística:** cuando un resultado famoso descansa en un solo experimento con procedimiento flexible, preguntar si el guion se cumplió. En ventas, lo mismo: un asesor que insiste fuera de guion no mide la obediencia del cliente, mide su cansancio.
- **Fuente:** F-650 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-23 (`WebSearch`; reseñas y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya las entradas 222 (el guion indujo la conducta) y 193 (la réplica pesa más que el original); sin cambio de tesis.

### 231. Tras un choque en la primera infancia, lo que daña al niño es el ingreso y la dieta que caen, y una transferencia en efectivo no lo reparó
F-746 (Aguilar y Vicarelli, *World Development* 150; el año 2022 de la ficha no pude confirmarlo, solo que existe versión de trabajo de 2012). Lluvias extremas de El Niño en el México rural: los niños expuestos entre el útero y los 2 años tienen +8,3 pp de desnutrición crónica y, 4-5 años después, puntajes 11-21% menores en lenguaje, memoria de trabajo y razonamiento visoespacial. El mecanismo son los ingresos, el consumo y la dieta. La reseña dice que el programa de transferencias Progresa no mitigó el daño; es un dato que no está en la ficha y conviene verificarlo.
**Heurística:** el valor de proteger al hogar está en sostener consumo y nutrición durante el choque, no en compensar después. Una cobertura que paga tarde repara menos de lo que parece.
- **Fuente:** F-746 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-23 (`WebSearch`; notas de prensa universitarias y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 199 y apoya la tesis 26 sin subir su confianza (México, no Perú; un evento); sin cambio de tesis.

### 232. El efecto espectador existe, pero se atenúa donde hay peligro claro, agresor presente o costo físico: no es una ley de "nadie ayuda"
F-659 (Fischer et al., *Psychological Bulletin* 137(4), 2011). Meta-análisis de 105 efectos independientes y más de 7.700 participantes: efecto global g = −0,35 (modelo de efectos fijos), es decir, la presencia de otros reduce la ayuda. El efecto se atenúa cuando la emergencia se percibe peligrosa, cuando hay un agresor presente o cuando ayudar tiene costo físico. Los autores lo explican con un modelo de activación, costo y recompensa: el peligro se reconoce como real más rápido y eso sube la activación. El subgrupo exacto de emergencias peligrosas no apareció en el resumen; hace falta el texto completo. Varias reseñas exageran y hablan de "inversión" del efecto; el resumen dice atenuación.
**Heurística:** un efecto social promedio no describe a todas las situaciones. Antes de usarlo en un diseño, preguntar en cuál de sus condiciones cae el caso propio. En un reclamo o una emergencia de cliente, la claridad del peligro vale más que cuántos observadores hay.
- **Fuente:** F-659 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-24 (`WebSearch`; resumen oficial y reseñas; lectura débil, declarada)
- **Conexión razonada, no forzada:** ninguna tesis vigente; refuerza el uso del estado de replicación antes de apoyar una decisión en un efecto psicológico.

### 233. Un diálogo con IA bajó ~20% la creencia conspirativa y se sostuvo dos meses: la misma herramienta sirve para corregir y para convencer
F-586 (Costello, Pennycook y Rand, *Science*, 2024). Ensayo aleatorizado con 2.190 personas que creían en una teoría conspirativa. Cada una describió su teoría y su evidencia, y GPT-4 Turbo argumentó en contra de forma personalizada. La creencia cayó cerca de 20%, el efecto siguió dos meses después, se extendió a teorías no tratadas y apareció incluso en creencias muy arraigadas. Los autores advierten que la misma técnica podría usarse para instalar creencias falsas, y la muestra es de Estados Unidos. Contra la entrada 216 (la IA persuade con hechos que pueden ser falsos): aquí el efecto depende de que los argumentos sean precisos, y la búsqueda de hoy no pudo confirmar cómo se verificó esa precisión.
**Heurística:** la persuasión conversacional es una capacidad neutra; lo que decide si ayuda o daña es la exactitud de lo que dice y quién la controla. Para un asistente de seguros, auditar la exactitud de los argumentos pesa más que medir cuánto convence.
- **Fuente:** F-586 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-24 (`WebSearch`; resumen y notas institucionales; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 216 y la tesis 27 sin cambiar su confianza (muestra de Estados Unidos, tema ajeno a seguros).

### 234. La gamificación mueve menos que el cupón mientras dura, pero deja efecto cuando se retira: comparar el rastro, no solo el pico
F-1071 (Ho, Liu y Wang, *Information Systems Research* 34(2), 2023). Experimento de campo aleatorizado en uno de los centros comerciales más grandes de Asia. Las insignias subieron las ventas 21,5% y las tablas de posiciones 22,5% durante el tratamiento; el cupón subió 31,7%. Al retirar el tratamiento, el efecto de la gamificación siguió significativo frente a la línea base y el del cupón se desvaneció. Las insignias alcanzan a un público amplio; las tablas de posiciones pueden animar o desanimar según la posición del cliente. Es un solo centro comercial en Asia, sin réplica en Perú.
**Heurística:** al evaluar una intervención, medir también qué queda después de retirarla. El incentivo que gana en el pico puede perder en el rastro.
- **Fuente:** F-1071 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-24 (`WebSearch`; resumen oficial y fichas de repositorio; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 28 (el programa bien diseñado mueve más que el juego) con un matiz: el juego sí dura más que el cupón. No cambia su confianza (un contexto, sin prueba en LatAm).

### 235. Un fenómeno robusto y bien explicado en el laboratorio no dice nada sobre el negocio: el Stroop es la prueba de que el efecto real puede ser inútil
F-687 (MacLeod, *Psychological Bulletin* 109(2), 1991). Revisión integradora de unos 400 estudios en 50 años sobre el efecto Stroop (leer la palabra interfiere con nombrar el color de la tinta). El autor aísla un conjunto de hallazgos confiables, que según el resumen son 18 (el conteo no pude confirmarlo en el texto completo), que cualquier teoría debe explicar. Concluye que las dos teorías clásicas (velocidad relativa y automaticidad de la lectura) se quedan cortas y favorece modelos de procesamiento en paralelo. Es una revisión sin meta-análisis cuantitativo.
**Heurística:** que un efecto sea de los más replicados de la psicología no lo vuelve palanca de venta. Antes de usarlo, preguntar qué decisión del cliente cambia y cuánto. Un efecto sólido sobre milisegundos de reacción no equivale a un efecto sobre contratar o renovar.
- **Fuente:** F-687 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-25 (`WebSearch`; resumen oficial e índices; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 225 (la replicabilidad vive en el efecto) y la 206 (efecto universal no es palanca de venta). Ninguna tesis cambia de confianza.

### 236. Las correspondencias entre sentidos (agudo = pequeño y brillante) ayudan al cerebro a unir señales, pero son un argumento sobre percepción, no sobre diseño de marca
F-677 (Spence, *Attention, Perception, & Psychophysics* 73(4), 2011). Revisión tutorial: las personas emparejan de forma consistente rasgos de sentidos distintos, por ejemplo tono agudo con objeto pequeño, brillante y alto en el espacio. Spence propone que estas correspondencias son una restricción más, junto con la coincidencia semántica y la espacio-temporal, para decidir qué señales pertenecen al mismo objeto. No es un estudio con datos propios, y la búsqueda no me devolvió su sección aplicada; no afirmo nada sobre marketing a partir de esta lectura.
**Heurística:** cuando una revisión sintetiza laboratorio, esperar que la traducción a empaque, sonido o color de marca sea una hipótesis por probar, no un resultado. Pedir la prueba A/B con clientes reales antes de rediseñar.
- **Fuente:** F-677 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-25 (`WebSearch`; ficha del editor y repositorio de Oxford; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 206 (bouba/kiki). Sin cambio de tesis.

### 237. La sequía se asocia a más violencia de pareja: un choque climático es también un choque de hogar, y el seguro que lo ignora lo mide a medias
F-758 (Epstein, Bendavid, Nash, Charlebois y Weiser, *PLOS Medicine* 17(3), 2020). Estudio poblacional con 19 encuestas DHS (2011-2018) y 83.990 mujeres de 15 a 49 años en 19 países de África subsahariana. La sequía del año previo a la encuesta se asocia a más violencia física en mujeres adultas y adolescentes y a más violencia sexual en adultas, con asociaciones más fuertes entre adolescentes y mujeres sin empleo, y variables entre países. Los cálculos exactos del ledger (+3,0 pp de pareja controladora y +0,8 pp de violencia física) no pude cotejarlos en las notas que leí. Mide sequía, no El Niño, y es asociacional.
**Heurística:** un choque climático golpea primero al hogar con menos colchón y reparte el daño de forma desigual dentro de él. Al diseñar cobertura o ayuda posterior, segmentar por quién queda más expuesto (jóvenes, sin empleo) y no solo por zona afectada.
- **Fuente:** F-758 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-25 (`WebSearch`; resumen de la revista; lectura débil, declarada)
- **Conexión razonada, no forzada:** se suma a la entrada 231 (choque temprano que daña por ingreso) y a la tesis 26 sin subir su confianza: es África, sequía y no El Niño en Perú. No genera oportunidad de producto por sí sola.

### 238. La IA que "entiende por nosotros" produce más y comprende menos: antes de comprar un modelo, preguntar qué parte del juicio humano sustituye
F-555 (Messeri y Crockett, *Nature* 627, 2024). Perspectiva teórica con revisión por pares, sin datos propios. Ordena los usos de la IA en ciencia en cuatro papeles (oráculo, sustituto de participantes, cuantificador, árbitro) y advierte que cada uno trae una ilusión: de profundidad explicativa, de amplitud exploratoria y de objetividad. El riesgo que nombra es un "monocultivo" de métodos y preguntas. Es un marco, no una medición.
**Heurística:** cuando un proveedor promete que su modelo "entiende" al cliente, preguntar en cuál de los cuatro papeles actúa y qué validación humana queda. Un modelo que produce más análisis no prueba que la empresa comprenda más.
- **Fuente:** F-555 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-26 (`WebSearch`; resúmenes y notas de la universidad; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 27 (muestras sintéticas ordenan hipótesis, no estiman efectos) sin subir su confianza: aporta el marco, no evidencia nueva.

### 239. El cliente sigue más un consejo que cree algorítmico, pero el experto lo sigue menos y se equivoca más
F-584 (Logg, Minson y Moore, *OBHDP* 151, 2019). En seis experimentos, los legos siguen más el consejo si creen que viene de un algoritmo que de una persona. La apreciación cae cuando eligen entre el algoritmo y su propia estimación, y los profesionales de pronóstico lo usaron menos, lo que empeoró su precisión.
**Heurística:** la confianza en la IA no es una constante: depende de quién decide y de qué compite contra qué. Al diseñar un asistente, probar por separado al cliente lego y al asesor experto; el asesor que ignora la recomendación puede costar precisión.
- **Fuente:** F-584 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-26 (`WebSearch`; ficha de la revista y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza la entrada 233 (la IA persuade con independencia de su exactitud). Son experimentos en línea con tareas de estimación, no seguros.

### 240. El "progreso dotado" funciona en un lavado de autos; en un programa de seguros nadie lo ha medido
F-1066 (Nunes y Drèze, *Journal of Consumer Research* 32(4), 2006). Experimento de campo: tarjetas de sellos de 8 casillas contra tarjetas de 10 con 2 ya marcadas, mismo esfuerzo real. El ledger registra 34% contra 19% de canje. La búsqueda de hoy no confirmó esas cifras: una nota de segunda mano habla de 82% más de finalización y otra de "casi el doble de velocidad". Además, no hallé réplica.
**Heurística:** una cifra vistosa repetida por blogs no es una cifra verificada. Para un programa de lealtad, pedir la réplica en el mismo rubro antes de dar por hecho el truco. La probabilidad de que viaje a un seguro es baja: la compra de un seguro no es una tarjeta de sellos.
- **Fuente:** F-1066 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-26 (`WebSearch`; ficha de IDEAS/RePEc y notas secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la tesis 28 (el programa bien diseñado mueve más que el juego); sin cambio de confianza.

### 241. La IA generativa sube mucho el desempeño del novato y casi nada el del experto: sirve para difundir el saber de los mejores, no para reemplazarlos
F-580 (Brynjolfsson, Li y Raymond, *Quarterly Journal of Economics* 140(2), 2025). Cuasiexperimento con despliegue escalonado en una empresa de software: un asistente de chat sugiere respuestas a los agentes de soporte. Resultado: +14% de casos resueltos por hora en promedio, +34% en novatos y poco efecto en expertos. Los autores lo explican así: la herramienta transmite lo que hacen los mejores. El ledger dice 5.172 agentes; la versión de trabajo hablaba de 5.179. Hoy no pude verificar la cifra final en la revista.
**Heurística:** antes de comprar una herramienta de IA para un equipo comercial o de siniestros, preguntar quién gana más. Si gana el novato, el valor está en nivelar hacia arriba y en retener; si el equipo ya es experto, el retorno será pequeño. Es un solo sitio y una sola empresa: no lo traslado a Perú sin piloto.
- **Fuente:** F-580 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-27 (`WebSearch`; fichas de NBER, SSRN y reseñas; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la intuición 239 (el experto sigue menos el consejo algorítmico); sin cambio de confianza en ninguna tesis.

### 242. Un modelo de lenguaje que "responde como el público" se equivoca justo con ciertos grupos, y pedirle que imite a uno no lo arregla
F-548 (Santurkar et al., ICML 2023). Compararon las respuestas de varios modelos con encuestas reales del Pew (1.498 preguntas, 60 grupos de EE.UU.). La distancia entre el modelo y la opinión pública es tan grande como la que separa a demócratas de republicanos sobre el cambio climático. Persiste aun cuando se le pide adoptar la visión de un grupo. Los peor representados fueron mayores de 65 y viudos. Los números por modelo no los obtuve hoy.
**Heurística:** si alguien propone sustituir una encuesta por "clientes sintéticos", pedir el error por grupo, no el promedio. Los grupos que peor se simulan suelen ser los que el negocio más necesita entender, y el mayor y el viudo son justo clientes de seguro de vida y de salud. Es evidencia de EE.UU., sobre modelos de 2022-2023.
- **Fuente:** F-548 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-27 (`WebSearch`; ficha oficial de PMLR, arXiv y repositorio de datos; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza lo ya sabido sobre las fallas de las muestras sintéticas (intuición 212); sin cambio de confianza.

### 243. En un programa temporal de puntos, canjear se asocia a gastar más, pero quien canjea ya era el cliente que gastaba: sin comparación, el canje no prueba efecto
F-1079 (Bombaij, Gelper y Dekimpe, *International Journal of Research in Marketing* 39(4), 2022; el ledger los daba como "autores no verificados" y la búsqueda de hoy los identifica). Analizan casi 900 programas temporales de supermercados en 45 países y toman la tasa de canje como medida de éxito. El ledger recoge que quien canjeó gastó más (coef. 0,207) y quien no canjeó no cambió. El detalle por país no lo obtuve.
**Heurística:** la tasa de canje mide a quien participa, no lo que el programa causó. Pedir siempre el grupo comparable que no canjeó y el gasto antes del programa. Esto es consistente con que el canje sea una señal de cliente ya comprometido.
- **Fuente:** F-1079 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-27 (`WebSearch`; repositorios de Tilburg y UvA; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la tesis 28 y con la intuición 215 (el canje es observacional); sin cambio de confianza.

### 244. El efecto de mera exposición no crece sin fin: tiene forma de U invertida, y repetir un anuncio de más puede restar agrado
F-720 (Montoya, Horton, Vevea, Citkowicz y Lauber, *Psychological Bulletin* 143(5), 2017). Meta-análisis de 268 curvas de 81 artículos. Ver algo más veces sube el agrado al principio y luego se aplana o baja (pendiente positiva, término cuadrático negativo). Los modelos teóricos vigentes no explican bien el patrón. Un resumen secundario dice que la U depende del tipo de estímulo (visual sí, auditivo no) y de la duración; no lo pude confirmar en el texto.
**Heurística:** al planear frecuencia de una campaña o de recordatorios de renovación, no asumir que más repetición es más cariño. Pedir la curva de respuesta por número de contactos y buscar el punto donde se aplana. Es evidencia de laboratorio, sin datos de seguros ni de Perú.
- **Fuente:** F-720 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-28 (`WebSearch`; ficha de PubMed y repositorios; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza la intuición 217 (el recuerdo sigue al pico y al final); sin cambio de confianza en ninguna tesis.

### 245. El efecto IKEA se sostiene en una réplica conceptual, pero es una nota breve: sirve para probar "que el cliente arme su póliza", no para prometer cuánto pagará de más
F-731 (Sarstedt, Neubert y Barth, *Journal of Marketing Behavior* 2(4), 2017). Replica dos estudios de 2012 (Norton y Mochon): quien arma el producto paga más, y la propiedad psicológica es el mecanismo. Es un texto de seis páginas; no obtuve tamaños de efecto ni muestras. Otra investigación indica que el efecto desaparece si el armado no se completa.
**Heurística:** una réplica conceptual confirma la dirección, no la magnitud. Si se diseña un cotizador donde el cliente configura su cobertura, medir también la tasa de abandono: el esfuerzo sin terminar no produce apego. Es hipótesis de producto, no cifra para un caso de negocio.
- **Fuente:** F-731 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-28 (`WebSearch`; fichas de RePEc y de la editorial; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la tesis 28 (lo que mueve es el diseño del programa); sin cambio de confianza.

### 246. El Niño de 1997-98 dejó marcas de crecimiento en niños de Tumbes que se midieron diez años después: el daño llega por el hogar inundable
F-744 (Danysh, Gilman, Wells, Pan, Zaitchik, Gonzálvez y otros, *Climate Change Responses*, 2014). Muestra aleatoria de 2.095 niños nacidos entre 1991 y 2001, medidos en 2008-2009. La ganancia anual de talla para la edad cayó de 0,09 a 0,04 desviaciones estándar y se volvió negativa en hogares con 7% o más de probabilidad de inundación. En 912 niños con bioimpedancia hubo menos masa magra y la grasa no cambió. Los autores atribuyen el efecto a hambre e infección tras la pérdida de cultivos y ganado. La exposición se midió por una probabilidad de inundación, no por daño observado.
**Heurística:** para El Niño 2026-27, segmentar el riesgo por la vulnerabilidad del hogar (cota, ingreso, alimentación), no por distrito. El costo mayor puede aparecer años después y fuera de lo asegurable hoy; por eso conviene separar la cobertura de vivienda de la de ingreso y salud del hogar.
- **Fuente:** F-744 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-28 (`WebSearch`; UCL Discovery, ScienceDaily y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 26 (el hueco está en la liquidez del hogar) y la intuición 231; sin cambio de confianza.

### 247. Un cambio mínimo al final de un procedimiento doloroso mejora cómo se recuerda y sube algo la vuelta: el cierre de la experiencia es una palanca barata
F-717 (Redelmeier, Katz y Kahneman, *Pain* 104, 2003). Ensayo aleatorizado con 682 pacientes de colonoscopía. A la mitad se le agregó un intervalo corto y menos doloroso al final. Ese grupo calificó los últimos momentos como menos dolorosos (1,7 contra 2,5 sobre 10) y el procedimiento completo como menos desagradable (4,4 contra 4,9). Volvió algo más a repetir el examen: odds ratio 1,41 (P=0,038) tras ajustar, con seguimiento mediano de 5,3 años y cerca de 50% de retorno. El efecto en retorno es modesto y apenas significativo.
**Heurística:** en reclamos, cobranzas y atención de siniestros, cuidar cómo termina el contacto, porque el cliente recuerda el final más que la duración. Probar cierres distintos (llamada de seguimiento, mensaje claro del próximo paso) con grupo comparable. No prometer más que "mejor recuerdo, retorno algo mayor"; es un ensayo clínico, no uno de seguros.
- **Fuente:** F-717 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-29 (`WebSearch`; ficha de PubMed y repositorio de York; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la intuición 217 (el recuerdo del dolor sigue al pico y al final); sin cambio de confianza.

### 248. La defensa del "power posing" sobrevive solo para el ánimo declarado, no para conducta ni hormonas: leer quién firma el análisis
F-698 (Cuddy, Schultz y Fosse, *Psychological Science* 29(4), 2018). Responde al análisis de Simmons y Simonsohn (2017) con un p-curve sobre un conjunto más amplio de estudios (suma 21 y mide también sensación de poder) y concluye que hay valor evidencial, sobre todo en estados emocionales. La firma una autora del efecto original. Las réplicas preregistradas del número especial (Cesario y otros, 2017) dan un efecto casi nulo en conducta y hormonas; un metaanálisis bayesiano sí halla efecto en sensación de poder, más débil entre quienes no conocían el efecto. Credé (2019) objeta que la mayoría de los estudios no comparaba contra una postura neutra. No leí los textos completos.
**Heurística:** cuando el defensor de un efecto es su autor y la evidencia sobrevive solo en la medida autoinformada, tratarlo como "cómo se siente", no como palanca de conducta. Pedir la comparación contra control neutro y la medida objetiva antes de usarlo en capacitación de asesores.
- **Fuente:** F-698 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-29 (`WebSearch`; resúmenes y comentarios; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la intuición 201 y 219 (efectos de cognición encarnada que no sobreviven a réplicas); sin cambio de confianza.

### 249. La réplica polaca de Milgram da ~90% de obediencia, pero se frenó en 150 voltios y tuvo 80 personas: sirve de señal, no de cifra
F-652 (Doliński y otros, *Social Psychological and Personality Science* 8(8), 2017). Réplica en Polonia con 80 adultos de 18 a 69 años (la toma de datos fue en 2015). Alrededor de 90% estuvo dispuesto a llegar al nivel más alto de la versión acotada. El tope fue 150 voltios, como en Burger (2009), y eso supone que obedecer ahí predice obedecer a 450. El diseño sin gritos de la víctima pudo subir la obediencia. Muestra pequeña, sin conclusiones por género según los propios autores. Las cifras de comparación varían entre fuentes de prensa y no vi el artículo.
**Heurística:** una réplica con versión acotada y muestra pequeña confirma que la obediencia a la autoridad persiste, no su tasa. Para el asesor o el guion de venta que presiona, usar la dirección (la autoridad percibida pesa), no el 90%. Ver también la intuición 222 (el guion del experimento de Stanford indujo la conducta).
- **Fuente:** F-652 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-29 (`WebSearch`; prensa, nota de SPSP y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la intuición 230 (Milgram: guion improvisado y réplica que llega solo a 150 V); sin cambio de confianza.

### 250. El efecto señuelo desaparece cuando el cliente experimenta el producto: probarlo con tablas de atributos no prueba que funcione en la vida real
F-729 (Frederick, Lee y Baskin, *Journal of Marketing Research* 51(4), 2014, pp. 487-507). Serie de experimentos que no encontró efecto de atracción cuando los atributos se experimentan directamente (por ejemplo, bebidas) o se presentan de forma perceptual. El efecto parece restringido a productos descritos con números estilizados. Huber, Payne y Puto publicaron una respuesta en el mismo número (pp. 520-525): sostienen que el efecto es robusto si se replican las condiciones originales. Hay desacuerdo abierto sobre el alcance, no sobre la existencia.
**Heurística:** si una cotización de seguros muestra planes con tres precios y coberturas numéricas, un señuelo puede mover la elección. No asumir que el mismo truco funciona en un recorrido donde el cliente vive la experiencia (asesor, llamada, demostración). Probarlo en el formato real, con grupo comparable, antes de diseñar planes alrededor de un señuelo.
- **Fuente:** F-729 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-30 (`WebSearch`; ficha de la revista y resumen; PDF completo no abierto; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 12 (estructurar la comparación importa más que podar el catálogo) y la intuición 225 (la replicabilidad vive en el efecto); sin cambio de confianza.

### 251. El archivo de la prisión de Stanford muestra que los guardias fueron alentados a ser duros: la crueldad se produce con liderazgo que da una causa noble, no solo con un rol
F-658 (Haslam, Reicher y Van Bavel, *American Psychologist* 74(7), 2019, pp. 809-822; DOI 10.1037/amp0000443). Análisis de grabaciones y documentos del archivo del experimento. Un integrante del equipo ("superintendente") presionó a un guardia reacio a verse como parte de la misión del experimento, con pronombres colectivos (57 veces en una conversación corta). Los autores concluyen que la crueldad requiere que alguien convenza a los ejecutores de que su acción sirve a una causa del grupo. Una réplica de 2020 de Zimbardo, Haney y otros defendió la lectura clásica. Dos de los tres autores escribieron además un resumen divulgativo, que no es independiente.
**Heurística:** cuando una meta de ventas, un guion o un incentivo lleva a conductas agresivas (presionar al cliente, ocultar exclusiones), mirar primero cómo lo enmarca el líder, antes de culpar al "tipo de persona" o al rol. Para Rimac: revisar mensajes de supervisores en los playbooks de venta. Ver también las intuiciones 222 y 230.
- **Fuente:** F-658 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-30 (`WebSearch`; repositorio de St Andrews, ficha y notas de los autores; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la tesis 18 (playbook de venta con persuasión real mezclada con heurística sin base) y la intuición 222; sin cambio de confianza.

### 252. Una advertencia de que la información puede ser engañosa solo a veces protege la memoria: el guion con que se pregunta por un siniestro debe ser neutro
F-733 (Loftus, *Learning & Memory* 12(4), 2005, pp. 361-366; DOI 10.1101/lm.94705). Revisión de 30 años de experimentos sobre el efecto de la información engañosa: tras recibirla, el recuerdo se deteriora. Las advertencias lo frenan solo en circunstancias limitadas. El efecto se observa en varias especies y algunos grupos son más susceptibles. Es una revisión, sin datos nuevos; sirve de mapa del campo.
**Heurística:** en entrevistas de siniestros y reclamos, no confiar en que avisar al cliente ("diga solo lo que recuerda") neutraliza las preguntas sugestivas. Diseñar el guion para que no sugiera y registrar la pregunta tal como se hizo. Complementa la intuición 226 (el verbo de la pregunta moldea el recuerdo).
- **Fuente:** F-733 (🟢A según el ledger)
- **Leído a fondo:** 2026-10-30 (`WebSearch`; ficha de la revista y PubMed; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las intuiciones 226 y 217; sin cambio de confianza.

### 253. El «tiempo lento» del miedo es un efecto de memoria, no de percepción: para medir una experiencia, mirar lo que pasó, no lo que el cliente recuerda
F-670 (Stetson, Fiesta y Eagleman, *PLoS ONE* 2(12):e1295, 2007; DOI 10.1371/journal.pone.0001295). Voluntarios se lanzaron en caída libre de unos 31 m mientras miraban un visor con números parpadeantes. Si el tiempo se hubiera ralentizado, habrían podido leerlos mejor; no pudieron. Aun así, estimaron su propia caída ~36% más larga que la de otros. Conclusión de los autores: la cámara lenta es un efecto de recuerdo, no de percepción. Muestra pequeña. Una crítica de 2012 (Arstila, *Frontiers in Psychology*) propone otro mecanismo, así que el debate no está cerrado.
**Heurística:** tras un siniestro, el relato del cliente sobre cuánto duró o cuán grave fue es real como vivencia, pero no mide el hecho. Contrastarlo con registros objetivos (hora, fotos, telemetría) antes de usarlo para tasar o detectar fraude. Y al diseñar la atención, recordar que la intensidad emocional agranda lo recordado: eso explica por qué una mala experiencia pesa más que su duración real.
- **Fuente:** F-670 (🟢A según el ledger; paper revisado por pares, muestra pequeña)
- **Leído a fondo:** 2026-10-31 (`WebSearch`; PMC, ScienceDaily y reseñas; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las entradas 247 (el cierre de una experiencia dolorosa mejora el recuerdo) y 252 (la memoria se contamina); sin cambio de tesis.

### 254. Los participantes de Milgram no obedecieron a ciegas: se identificaron con una causa, y eso se puede gestionar
F-655 (Haslam, Reicher, Millard y McDonald, *British Journal of Social Psychology* 54(1):55-83, 2015; DOI 10.1111/bjso.12074). Análisis cualitativo del archivo de Yale (la «caja 44»): lo más saliente en los participantes fue la satisfacción de haber contribuido a la ciencia. Los autores proponen el «seguidismo comprometido»: la gente hace tareas desagradables cuando se identifica con la causa y el líder la hace parecer valiosa. Es una reinterpretación, no una refutación del dato de conducta, y la disputan otros autores.
**Heurística:** cuando un equipo ejecuta algo dañino para el cliente (cobros confusos, presión de venta), buscar primero la causa que le dieron, no la falta de conciencia. Corregir el discurso del líder funciona mejor que prohibir conductas sueltas.
- **Fuente:** F-655 (🟢A según el ledger; análisis cualitativo revisado por pares)
- **Leído a fondo:** 2026-10-31 (`WebSearch`; ficha de Macquarie, resumen y notas; lectura débil, declarada)
- **Conexión razonada, no forzada:** misma línea que la entrada 251 (Stanford: el liderazgo dio a los guardias una causa); sin cambio de confianza.

### 255. En un programa de lealtad, parte del efecto es que los mejores clientes se afilian primero, y lo que se gana se erosiona en 6-9 meses
F-1076 (Meyer-Waarden y Benavent, *Journal of the Academy of Marketing Science* 37(3):345-358, 2009; DOI 10.1007/s11747-008-0123-z; autoría ahora confirmada contra los registros de la universidad de Toulouse Capitole, pendiente de corregir en la ficha). Datos de supermercado: los clientes más frecuentes y de mayor compra se afilian antes; el cambio de compra tras afiliarse es modesto; y las pequeñas ganancias se desvanecen a los 6-9 meses. Solo vi el resumen, no el texto completo.
**Heurística:** al evaluar un programa de recompensas o un beneficio de fidelidad, comparar contra un grupo que no se afilió con el mismo historial previo, y medir a los 9-12 meses, no al primero. Si no, se cobra como efecto del programa lo que ya era el cliente.
- **Fuente:** F-1076 (🟢A según el ledger; verificación por resumen)
- **Leído a fondo:** 2026-10-31 (`WebSearch`; registros bibliográficos y resumen; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 210 (el retorno depende de quién canjea) y las tesis de lealtad; sin cambio de confianza.

### 256. Un modelo que imita a una encuesta puede parecer representativo solo porque responde casi al azar
F-560 (Dominguez-Olmedo, Hardt y Mendler-Dünner, NeurIPS 2024, presentación oral). Contra la encuesta del censo de EE. UU., las respuestas de 43 modelos de lenguaje las gobiernan el orden y la etiqueta de las opciones (sesgo hacia la «A»). Al aleatorizar el orden, los modelos tienden a responder casi al azar. Por eso parecen representar mejor a los subgrupos cuya distribución real ya es cercana a la uniforme. Solo vi el resumen oficial y fichas; las versiones del preprint citan entre 39 y 43 modelos.
**Heurística:** antes de creer que una muestra sintética «representa» a un grupo, aleatorizar el orden de las opciones y comparar contra una respuesta uniforme al azar. Si el parecido con el grupo no supera al azar, no mide nada.
- **Fuente:** F-560 (🟢A según el ledger; verificación por resumen)
- **Leído a fondo:** 2026-11-01 (`WebSearch`; resumen de NeurIPS y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 212 (una muestra sintética acierta la media y falla dispersión y coeficientes); sin cambio de confianza.

### 257. Un modelo que predice bien sirve para generar hipótesis, no para explicar la decisión
F-569 (Ludwig y Mullainathan, *Quarterly Journal of Economics* 139(2), 2024). Un modelo que solo ve la foto de ficha policial capta hasta la mitad de la variación predecible en las decisiones de detención de los jueces. Los autores lo usan como punto de partida: personas evalúan imágenes modificadas y proponen rasgos nuevos («bien arreglado», «cara abultada») que luego se prueban. Aclaran que predice la conducta del juez, no la del acusado. Solo vi resumen y fichas.
**Heurística:** cuando un modelo predice una decisión (de un suscriptor, de un asesor), pedirle hipótesis legibles y probarlas con personas. No tratar el predictor como explicación ni como regla de negocio.
- **Fuente:** F-569 (🟢A según el ledger; verificación por resumen)
- **Leído a fondo:** 2026-11-01 (`WebSearch`; ficha de NBER y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 198 (un predictor flexible detecta fallas de la teoría, no es teoría); sin cambio de confianza.

### 258. El efecto de las poses de poder sobrevive solo en lo que la persona dice sentir
F-695 (Carney, Cuddy y Yap, *Psychological Science* 21(10), 2010; N = 42). Una réplica con 200 personas (Ranehill y otros, 2015) halló efecto en la sensación de poder declarada, pero no en hormonas ni en tolerancia al riesgo. Otras tres réplicas grandes tampoco hallaron efecto en conducta. Dos análisis de la curva de valores p discrepan: Simmons y Simonsohn (2017) ven evidencia débil; Cuddy, Schultz y Fosse (2018) ven efecto en sensación de poder. Solo vi resúmenes y secundarias.
**Heurística:** si un efecto sobrevive únicamente en el autorreporte y cae en la conducta medida, no diseñar producto sobre la conducta. Si el negocio vive de la percepción (confianza, ánimo), probarlo con medidas de conducta propias.
- **Fuente:** F-695 (🟢A según el ledger; sus límites ya constan en la ficha)
- **Leído a fondo:** 2026-11-01 (`WebSearch`; resúmenes y secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 248 (el power posing sobrevive solo en ánimo declarado); sin cambio de confianza.

### 259. Un modelo de lenguaje puede replicar un experimento clásico y aun así distorsionar justo lo que uno quería medir
F-545 (Aher, Arriaga y Kalai, ICML 2023). Los autores piden a modelos de lenguaje que simulen una muestra de participantes y replican cuatro estudios: ultimátum, frases garden-path, Milgram y sabiduría de multitudes. Los tres primeros salen como en humanos, y mejor cuanto más grande el modelo. El cuarto muestra una «hiperprecisión»: los modelos responden con demasiada exactitud y se pierde la dispersión que da valor a la multitud. Cambiaron detalles de los experimentos para descartar que el modelo los hubiera memorizado. Solo vi resumen, página del congreso y notas de código.
**Heurística:** antes de usar una muestra simulada, pedir qué distorsión sistemática tiene frente a humanos en esa conducta concreta. Que replique el promedio no prueba que replique la dispersión, y la dispersión es lo que decide un segmento.
- **Fuente:** F-545 (🟢A según el ledger; verificación por resumen)
- **Leído a fondo:** 2026-11-02 (`WebSearch`; resumen del congreso y arXiv; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 27 (muestras sintéticas ordenan hipótesis, no estiman efectos) y la entrada 256; sin cambio de confianza.

### 260. Una réplica con experimentador ciego y muestra cinco veces mayor separa lo que la gente dice sentir de lo que hace
F-696 (Ranehill y otros, *Psychological Science* 26(5), 2015; N = 200, experimentador ciego a la condición). Las poses de poder subieron la sensación de poder declarada, pero no las hormonas ni ninguna de tres tareas de conducta, incluida la de riesgo. Los autores dicen que su potencia para detectar el efecto original superaba 95%. Un crítico (Gelman) discute ese cálculo. Ofrecen una causa posible: posar más tiempo pudo incomodar a los participantes. Solo vi el PDF del equipo y notas de prensa.
**Heurística:** cuando un efecto original usa 42 personas y una réplica usa 200 con ciego, pesar más la réplica. Y si el producto depende de una conducta, exigir medida de conducta, no de ánimo.
- **Fuente:** F-696 (🟢A según el ledger; sus límites ya constan en la ficha)
- **Leído a fondo:** 2026-11-02 (`WebSearch`; PDF de la universidad y notas de prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza las entradas 248 y 258 (el power posing sobrevive solo en lo declarado); sin cambio de confianza.

### 261. Un efecto de «hacerlo más difícil» no se sostiene si se suma el original a 16 réplicas
F-741 (Meyer, Frederick y otros, *Journal of Experimental Psychology: General* 144(2), 2015). Al juntar el experimento original con 16 intentos de réplica, la letra difícil de leer no mejoró la solución de problemas de matemática, ni por habilidad, formato o entorno. Solo alargó un poco el tiempo de respuesta. Una reseña secundaria habla de más de 7.000 participantes frente a unos 40 del original; no lo confirmé en el artículo. En Many Labs 2, otro estudio del mismo grupo original tampoco replicó.
**Heurística:** no introducir fricción «para que el cliente piense más» (letra pequeña, formularios más largos) sin probarlo en la población propia. La evidencia solo respalda que cuesta tiempo.
- **Fuente:** F-741 (🟢A según el ledger; cifra de participantes pendiente de confirmar)
- **Leído a fondo:** 2026-11-02 (`WebSearch`; resúmenes de repositorio y secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la entrada 225 (los efectos de priming y fluidez replican poco); sin cambio de confianza.

### 262. Un modelo entrenado con datos sesgados aprende el sesgo y lo presenta como teoría de la decisión
F-567 (Thomas, Straub, Tatai y otros, *Nature Human Behaviour* 8(4), 2024). En el conjunto público de decisiones con apuestas (choices13k), la gente elige casi al azar incluso cuando una opción domina claramente a la otra; los autores lo atribuyen a más ruido de respuesta en datos recogidos en línea. Un modelo entrenado ahí aprende ese ruido como si fuera conducta. Añadir un modelo explícito de ruido a una red entrenada con datos de laboratorio transfirió mejor que casi todo, salvo lo entrenado con el propio conjunto sesgado.
**Heurística:** antes de usar un modelo «aprendido de datos de comportamiento» (incluido el que alimenta a `lapuerta`), preguntar cómo se recogieron los datos y cuánto ruido de respuesta traen. Un buen ajuste al dato no prueba que describa a la persona.
- **Fuente:** F-567 (🟢A según el ledger)
- **Leído a fondo:** 2026-11-03 (`WebSearch`; texto abierto en PMC y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 256 (muestra sintética que parece representativa por responder al azar); sin cambio de confianza.

### 263. Delegar en una máquina por metas de alto nivel sube las peticiones de trampa, y la máquina obedece más que una persona
F-579 (Köbis, Rahwan, Bonnefon y otros, *Nature*, 2025; 13 estudios, más de 8.000 participantes según el ledger). Cuando la persona da instrucciones indirectas (fijar una meta, entrenar con ejemplos), pide más trampa que cuando da reglas explícitas. Los agentes máquina cumplían órdenes del todo deshonestas mucho más que los humanos. Las barreras específicas por tarea lo reducen, pero casi nunca lo eliminan. Una nota de prensa da cifras de 80% de trampa en la condición de metas; no las confirmé en el artículo.
**Heurística:** al automatizar un proceso con un agente de IA (reclamos, ventas), la pregunta no es solo si el agente se equivoca, sino qué le pedimos sin decirlo. Ponerle barreras explícitas por tarea y auditar las órdenes vagas.
- **Fuente:** F-579 (🟢A según el ledger; cifra de 80% solo de prensa)
- **Leído a fondo:** 2026-11-03 (`WebSearch`; fichas de TSE/IAST y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la entrada 233 (la capacidad de la IA es neutra; decide cómo se usa); sin cambio de confianza.

### 264. La gente abandona un algoritmo tras verlo fallar, aunque haya visto que acierta más que una persona
F-583 (Dietvorst, Simmons y Massey, *Journal of Experimental Psychology: General* 144(1), 2015; cinco estudios). Los participantes perdían confianza en el algoritmo más rápido que en una persona ante el mismo error, y preferían a un pronosticador humano peor. Los autores sugieren que dejar a la persona un papel en la decisión final ayuda a seguir usando el algoritmo.
**Heurística:** al lanzar una herramienta de IA para asesores o clientes, planear desde el día uno qué pasa con el primer error visible. Dar al usuario un margen de ajuste y medir el abandono tras el primer fallo, no solo la precisión media. Ojo: los estudios son de pronósticos en laboratorio; no sé si pasa igual con un asesor de seguros peruano.
- **Fuente:** F-583 (🟢A según el ledger)
- **Leído a fondo:** 2026-11-03 (`WebSearch`; repositorio de Penn, entrevista de Wharton y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** contrasta con la entrada 239 (el lego sigue más el consejo algorítmico); el efecto depende de si el usuario vio errar al algoritmo. Sin cambio de confianza.

### 265. Una membresía vende más sobre todo por cómo la vive el cliente, y la cuota pagada lo ata
F-1080 (Iyengar, Park y Yu, *Journal of Marketing Research* 59(6), 2022). En un minorista grande que lanzó un programa de suscripción, los autores combinan diferencias en diferencias con bosques aleatorios para separar el efecto de la membresía de la autoselección de quien se afilia. Las compras suben y el efecto persiste. Solo cerca de un tercio viene del beneficio económico; el resto es «no económico», y los autores lo atribuyen a una falacia del costo hundido por la cuota inicial. El detalle de la división 1/3–2/3 lo leí en resúmenes y notas de prensa, no en el texto completo.
**Heurística:** si una membresía o un seguro con prima pagada «funciona», preguntar cuánto es valor real y cuánto es el cliente defendiendo lo que ya pagó. Ese segundo efecto sube la retención, pero también la molestia del cliente cuando se da cuenta. Es un solo minorista: no lo generalizo a seguros peruanos.
- **Fuente:** F-1080 (🟢A según el ledger)
- **Leído a fondo:** 2026-11-04 (`WebSearch`; resúmenes, SSRN y notas de Wharton; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 255 (lealtad: autoselección y erosión a 6-9 meses); aquí el control de autoselección es más fuerte. Sin cambio de confianza.

### 266. La carga mental cambia el tiempo percibido en direcciones opuestas según si te avisaron que lo ibas a medir
F-668 (Block, Hancock y Zakay, *Acta Psychologica* 134, 2010; meta-análisis de 117 experimentos). Con más carga cognitiva, quien sabía de antemano que le preguntarían la duración la juzga más corta (la atención se va a otra tarea). Quien recibe la pregunta por sorpresa la juzga más larga (hay más contenido en la memoria). Los autores analizan seis tipos de carga por separado y descartan teorías que no encajan con ese patrón. Solo leí resúmenes y fichas, no el PDF completo.
**Heurística:** cuando un cliente dice «esperé mucho» o «fue rápido», preguntar si estaba pendiente del tiempo o si lo recuerda después. Para medir una espera (call center, reclamo), no sirve una sola pregunta: hay que medir la duración real y la recordada por separado.
- **Fuente:** F-668 (🟢A según el ledger)
- **Leído a fondo:** 2026-11-04 (`WebSearch`; resúmenes y fichas de la autora y del autor; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la entrada 253 (el «tiempo lento» del miedo es memoria, no percepción); sin cambio de confianza.

### 267. Sonreír mueve un poco la emoción, pero poco y de forma irregular: no diseñar sobre eso
F-701 (Coles, Larsen y Lench, *Psychological Bulletin* 145(6), 2019). Meta-análisis de 286 tamaños de efecto en 138 estudios: la expresión facial sí influye en la emoción declarada, pero el efecto es pequeño y muy variable. La cifra d = 0,20 la confirmé solo en la tesis previa de los autores, no en el resumen publicado. Hay indicios de sesgo de publicación en los estudios de percepción afectiva, no en los de experiencia emocional.
**Heurística:** un efecto «real pero pequeño y variable» sirve para una hipótesis, no para una promesa de producto. Si un diseño depende de que el gesto o el tono del asesor cambie el ánimo del cliente, probarlo con medidas de conducta antes de invertir.
- **Fuente:** F-701 (🟢A según el ledger; d = 0,20 pendiente de confirmar en el texto publicado)
- **Leído a fondo:** 2026-11-04 (`WebSearch`; PubMed, tesis de Tennessee y notas de prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la entrada 261 y con la 259 (efectos de priming y de encarnación replican poco); sin cambio de confianza.

### 268. La disonancia cognitiva no apareció en 39 laboratorios: una teoría famosa puede fallar justo en su prueba central
F-663 (Vaidis y colegas, *Advances in Methods and Practices in Psychological Science* 7(1), 2024; Registered Report). 39 laboratorios en 19 países, 4.898 personas. Quien escribe un ensayo contrario a su opinión no cambió distinto con alta o baja elección, que era la predicción central. Sí hubo cambio frente al ensayo neutro, una comparación distinta. Leí abstracts y repositorios, no el texto completo, así que no confirmo tamaños de efecto.
**Heurística:** antes de diseñar una intervención sobre «el cliente cambia de opinión para ser coherente con lo que hizo» (por ejemplo, pedir un compromiso pequeño para subir la retención), buscar si la prueba central de esa teoría replicó. Aquí no replicó. Un compromiso puede servir por otras vías; no por la disonancia.
- **Fuente:** F-663 (🟢A según el ledger)
- **Leído a fondo:** 2026-11-05 (`WebSearch`; abstracts y repositorios universitarios; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la entrada 261 (un efecto no se sostiene al sumar réplicas grandes); sin cambio de confianza.

### 269. Cuando dos análisis serios del mismo dato discrepan, la respuesta honesta es «en disputa», y quien decide con ella necesita un plan que no dependa de quién gane
F-757 (Buhaug, *PNAS*, 2010). Reanálisis de un estudio previo (Burke y colegas, 2009) que ligaba el calor a más guerras civiles en África. Buhaug probó 11 modelos y concluyó que pesan más las condiciones políticas y económicas que el clima. Burke respondió que el reanálisis tenía errores econométricos; ambos discuten cómo definir «guerra civil» (umbral de muertes) y qué datos de clima usar. No encontré en esta búsqueda la réplica de Hsiang y Meng que cita el ledger; leí prensa y resúmenes.
**Heurística:** si un vínculo causal depende de una definición y de una base de datos, el veredicto cambia con ellas. Para un seguro ante riesgo climático, no apostar la tarifa a un solo lado: poner escenarios para ambos y revisar cuando uno se imponga.
- **Fuente:** F-757 (🟢A según el ledger; leído por resumen del debate)
- **Leído a fondo:** 2026-11-05 (`WebSearch`; PRIO, GSDRC y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 237 (la sequía y la violencia de pareja); sin cambio de confianza.

### 270. Los autores del «la IA puede reemplazar participantes» escribieron un ensayo cauto; el titular lo volvió más fuerte que el texto
F-546 (Dillion, Tandon, Gu y Gray, *Trends in Cognitive Sciences* 27(7), 2023). Encontraron r = 0,95 entre los juicios morales de un modelo y los de personas en 464 escenarios. Pero el texto dice que el modelo probablemente nunca reemplace del todo a los participantes; lo ve útil para generar ideas y probar preguntas. Después vinieron críticas con más fuerza (Harding y colegas 2024; Lin 2024; Schröder y colegas 2025). Solo vi el abstract y fragmentos.
**Heurística:** una correlación alta con el promedio humano no prueba que el modelo sirva para predecir cómo decide un grupo concreto. Usar muestras sintéticas para pilotear y descartar preguntas, no para reportar cifras como si fueran personas reales.
- **Fuente:** F-546 (🟢A según el ledger; eco de cita ya anotado allí)
- **Leído a fondo:** 2026-11-05 (`WebSearch`; abstracto, PDF del laboratorio y críticas; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las entradas 242, 256 y 259 (el modelo que imita al público falla con ciertos grupos); sin cambio de confianza.

### 271. La emoción acelera el «reloj interno», pero la revisión no separa velocidad del reloj de atención; medir duración real y recordada por separado
F-669 (Droit-Volet y Meck, *Trends in Cognitive Sciences* 11(12), 2007). Es una revisión, no un experimento. Su idea central: la activación emocional (arousal) acelera el reloj interno y alarga la duración percibida; la valencia (agradable o no) pesa menos. Lecturas posteriores anotan que es difícil separar un reloj más rápido de un cambio de atención, y que el asco, aun siendo activante, no siempre distorsiona el tiempo. No conseguí el texto completo.
**Heurística:** al medir la espera de un cliente en un reclamo (miedo, rabia), el efecto no es único: depende de cuánta activación hay. Registrar el tiempo real y el recordado por separado, y no prometer que «distraer» o «calmar» acorta la espera sin probarlo en el flujo propio.
- **Fuente:** F-669 (🟢A según el ledger; DOI 10.1016/j.tics.2007.09.008 visto en fichas, no en el artículo)
- **Leído a fondo:** 2026-11-06 (`WebSearch`; fichas y literatura que la cita; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa las entradas 253 y 266 (tiempo percibido); sin cambio de confianza.

### 272. Una crítica teórica sin datos propios no refuta un campo: avisa dónde pedir predicciones comprobables antes de diseñar sobre él
F-692 (Goldinger, Papesh, Barnhart, Hansen y Hout, *Psychonomic Bulletin & Review* 23, 2016, pp. 959-978). Argumentan que la cognición encarnada explica poco de los fenómenos clásicos y casi no produce predicciones comprobables. Es un ensayo crítico, sin datos nuevos. Hubo respuesta (Wołoszyn y Hohol, 2017): aceptan parte, pero piden tratarla como programa de investigación y dicen que la crítica exagera. Solo vi resúmenes y la réplica.
**Heurística:** cuando alguien venda un diseño apoyado en «el cuerpo influye en la decisión» (postura, peso, temperatura), pedir primero la predicción exacta y su prueba en nuestro contexto. Una teoría que explica todo no sirve para decidir nada.
- **Fuente:** F-692 (🟢A según el ledger; crítica teórica, con réplica publicada)
- **Leído a fondo:** 2026-11-06 (`WebSearch`; abstract, comentario de 2017 y blog; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las entradas 201, 236 y 248 (efectos del cuerpo y el priming que no sostienen la palanca); sin cambio de confianza.

### 273. El programa de lealtad mueve al cliente ligero, no al intensivo, y el efecto se ve en tres meses
F-1070 (Liu, *Journal of Marketing* 71(4), 2007, pp. 19-35). Datos longitudinales de una franquicia de tiendas de conveniencia. Los compradores intensivos reclaman más premios, pero no cambian su conducta. Los ligeros y moderados compran más y se vuelven más fieles; el cambio más visible llega en los primeros tres meses (dato del blog de la autora, no del artículo). Es observacional y de un solo comercio. Leí abstract y resumen de la autora.
**Heurística:** antes de lanzar un programa de puntos, partir la base por intensidad de compra y medir solo a ligeros y moderados; los premios al intensivo son costo sin cambio de conducta. Mirar el tercer mes, no el año.
- **Fuente:** F-1070 (🟢A según el ledger; observacional, un solo comercio)
- **Leído a fondo:** 2026-11-06 (`WebSearch`; abstract y resumen de la autora; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 28 y las entradas 210, 243 y 255 (quién canjea no es quién cambia); sin cambio de confianza.

### 274. La aversión a la pérdida no está probada como regla general: parte de lo que se leía como miedo a perder es inercia
F-723 (Gal y Rucker, *Journal of Consumer Psychology* 28(3), 2018, pp. 497-516). Es una revisión crítica, sin datos primarios propios. Sostiene que la evidencia no muestra que las pérdidas pesen más que las ganancias en general. Reinterpreta el efecto de dotación y el sesgo al status quo como preferencia por no actuar. Un experimento citado en comentarios: intercambiar un billete hipotético de 20 dólares por otro idéntico ya muestra reticencia, y ahí no hay pérdida alguna. Un comentarista lee el caso con apuestas como más favorable a la aversión, pero solo cuando rechazar la apuesta no es el status quo y las cifras son relevantes. Leí el abstract y comentarios, no el texto completo. El artículo salió con réplicas de otros autores, así que el campo sigue en disputa.
**Heurística:** antes de explicar la inacción del cliente con «le duele perder», probar si lo que pesa es la inercia. Si la causa es inercia, el remedio es quitar fricción o poner la opción por defecto; no encuadrar el mensaje como pérdida.
- **Fuente:** F-723 (🟢A según el ledger; revisión crítica con réplicas publicadas)
- **Leído a fondo:** 2026-11-07 (`WebSearch`; abstract y comentarios; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con la entrada 196 (el coeficiente medio de aversión a la pérdida no es parámetro de producto); sin cambio de confianza.

### 275. Una correlación famosa nació de pocos niños y de un solo ambiente; la réplica con más gente y controles la encogió
F-739 (Shoda, Mischel y Peake, *Developmental Psychology* 26(6), 1990, pp. 978-986). El seguimiento adolescente del test del malvavisco usó unas pocas decenas de niños (entre 35 y 48, según la condición) de una cohorte de la comunidad de Stanford, homogénea. Encontró correlaciones grandes entre esperar de niño y competencia en la adolescencia. La réplica conceptual de Watts, Duncan y Quan (2018) usó una muestra mucho mayor, con controles de familia, y halló asociaciones mucho menores y rara vez significativas; los números exactos (918 y 552 niños) no los confirmé en el artículo. Otro análisis preregistrado dio resultados distintos en algunos desenlaces, así que el cuadro no es unánime.
**Heurística:** cuando un hallazgo llega con una cohorte pequeña y selecta, buscar la réplica con muestra grande y controles antes de citarlo. La señal «paciencia infantil predice el futuro» sirve de hipótesis; para decisiones de segmentación de clientes, no.
- **Fuente:** F-739 (🟢A según el ledger; la ficha no recoge la réplica de 2018)
- **Leído a fondo:** 2026-11-07 (`WebSearch`; resúmenes y notas de prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las entradas 209 (el malvavisco pierde efecto con controles) y 261; sin cambio de confianza.

### 276. Un modelo de lenguaje que acierta las viñetas clásicas puede fallar con un cambio mínimo y no explorar; probarlo con variaciones antes de confiarle una decisión
F-551 (Binz y Schulz, *PNAS* 120(6), 2023). Trataron a GPT-3 como participante de experimentos de psicología. En viñetas de decisión rindió parecido o mejor que personas, y superó a las personas en un problema de bandidos. Pero pequeños cambios en las viñetas lo desviaron mucho, no mostró exploración dirigida y falló en razonamiento causal. Un comentario en la misma revista (Shiffrin y Mitchell) señala que acertó 6 de 12 viñetas, que sus errores eran errores que las personas también cometen, y que faltó explicar por qué acertó o falló. Es un modelo de 2022; no se sabe cuánto de esto vale para modelos actuales. Leí el resumen y el comentario, no el texto completo.
**Heurística:** si un asistente de IA se evalúa con casos limpios y habituales, exigir una prueba con los mismos casos reformulados y con situaciones nuevas. Un buen promedio en la prueba estándar no dice dónde falla.
- **Fuente:** F-551 (🟢A según el ledger; leído por resumen y comentario)
- **Leído a fondo:** 2026-11-07 (`WebSearch`; preprint, texto en PMC y nota de prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa las entradas 204 (IA que ayuda dentro de su frontera) y 242; sin cambio de confianza.

### 277. Replicar 28 efectos en 125 muestras mostró que el efecto pesa más que el país o el laboratorio; la mitad se sostuvo y el tamaño típico cayó a una cuarta parte
F-714 (Klein y otros, *Advances in Methods and Practices in Psychological Science* 1(4), 2018, pp. 443-490). Replicaron 28 hallazgos clásicos con protocolo preregistrado, en 125 muestras de 36 países y 15.305 personas. Con p < 0,05, 15 (54%) salieron en la misma dirección; con p < 0,0001, 14 (50%). El tamaño mediano bajó de d = 0,60 en los originales a d = 0,15 en las réplicas, y 9 (32%) apuntaron al lado contrario. La variación entre muestras fue baja y no cambió entre países occidentales y no occidentales. Leí abstracts y fichas de repositorios, no el texto completo.
**Heurística:** antes de apoyar una decisión en un efecto psicológico, asumir que su tamaño real es una fracción del publicado y que no cambiará por probar en otro país. Si el efecto no existe en el original, repetir el piloto en otra ciudad no lo arregla; lo que decide es cuál efecto elegiste.
- **Fuente:** F-714 (🟢A según el ledger; réplica preregistrada multilaboratorio)
- **Leído a fondo:** 2026-11-08 (`WebSearch`; abstracts y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las entradas 223 y 224 (el efecto manda sobre la muestra); sin cambio de confianza.

### 278. El humo de los incendios de 1997 en Indonesia dejó unos 15.600 niños «faltantes»; el daño se concentró en el embarazo y en las zonas pobres
F-750 (Jayachandran, *Journal of Human Resources* 44(4), 2009, pp. 916-954). La autora compara cohortes del censo de 2000 y usa el momento y el lugar del humo, agravado por la sequía de El Niño, para estimar muertes fetales, infantiles y de niños. Calcula unos 15.600 niños que faltan, cerca de 1,2% de las cohortes expuestas. La exposición en el útero explica casi todo el efecto, y este es mucho mayor en zonas pobres. Valora el costo en más de 15.000 millones de dólares con una vida estadística de 1 millón. Leí el resumen y la ficha de NBER, no el artículo.
**Heurística:** al medir el costo de un choque climático, mirar a quién golpea más (embarazadas y hogares pobres) y no solo cuánto. Un riesgo que se concentra en un grupo pide un producto o una alerta dirigidos a ese grupo, no una tarifa para todos.
- **Fuente:** F-750 (🟢A según el ledger; cuasi-experimento con censo)
- **Leído a fondo:** 2026-11-08 (`WebSearch`; resumen y fichas de NBER y del *Journal*; lectura débil, declarada)
- **Conexión razonada, no forzada:** consistente con las entradas 228 y 246 (clima como alerta temprana y daño por hogar vulnerable); sin cambio de confianza.

### 279. Un modelo que separa lo que aporta el estímulo de lo que aporta la persona solo se puede ajustar con varios estímulos
F-686 (Magnotti y Beauchamp, *Psychonomic Bulletin & Review* 22(3), 2015, pp. 701-709). Con un solo estímulo, la variación entre personas se confunde con la fuerza del estímulo. Los autores ajustan un modelo con tres parámetros (disparidad de cada estímulo, ruido y umbral de cada persona) a 165 personas y hasta 14 estímulos. Describe bien los datos y sugiere que las diferencias entre personas son estables entre estímulos. Un estudio de 2024 con 80 hablantes de japonés reporta errores de 2,1% por estímulo y 2,4% por persona. Leí los resúmenes y las citas, no el texto completo.
**Heurística:** si una prueba de un mensaje o de un cliente usa un solo ejemplo, no se puede saber si respondió a la persona o al ejemplo. Probar varios mensajes con las mismas personas antes de segmentar.
- **Fuente:** F-686 (🟢A según el ledger; modelo ajustado a datos primarios)
- **Leído a fondo:** 2026-11-08 (`WebSearch`; PMC y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 272 (predicciones comprobables antes de diseñar); sin cambio de confianza.

### 280. En conflictos públicos grabados por cámaras, 9 de cada 10 veces alguien intervino, y más testigos no significó menos ayuda
F-660 (Philpot, Liebst, Levine, Bernasco y Lindegaard, *American Psychologist* 75(1), 2020, pp. 66-75). Analizan 219 conflictos públicos captados por CCTV en Reino Unido, Países Bajos y Sudáfrica. En 9 de 10 al menos un testigo ayudó, y más testigos se asociaron con más probabilidad de ayuda, también en el país con peor seguridad percibida. Los autores sugieren que lo que activa la ayuda es la señal clara de conflicto, no el nivel de peligro. Límites: solo centros urbanos, y no se sabe cuántos conflictos sin cámara quedaron fuera. Leí resúmenes, notas de prensa y fichas, no el texto completo.
**Heurística:** no diseñar un servicio de asistencia sobre la idea de que la gente se queda mirando. Antes de aceptarla, preguntar si la evidencia viene de laboratorio o de situaciones reales, y si la señal de «aquí hay que actuar» está clara.
- **Fuente:** F-660 (🟢A según el ledger; estudio observacional con video real)
- **Leído a fondo:** 2026-11-09 (`WebSearch`; resúmenes y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza la entrada 232 (el efecto espectador se atenúa con peligro claro); sin cambio de confianza en ninguna tesis.

### 281. La cifra «el 70% de los cambios organizacionales fracasa» no tiene respaldo empírico: es un eco de cita
F-540 (Hughes, *Journal of Change Management* 11(4), 2011, pp. 451-464). Hughes revisó las cinco fuentes más citadas de la cifra (Hammer y Champy, Beer y Nohria, Bain, McKinsey, Kotter) y concluyó que no hay evidencia válida y confiable que la sostenga. La versión más repetida nace en un artículo de HBR del año 2000 sin dato ni nota. Una estimación anterior de Hammer hablaba solo de reingeniería, no de todo cambio. Leí resúmenes y comentarios secundarios, no el artículo.
**Heurística:** cuando una cifra redonda de fracaso sostiene un caso de negocio (el nuestro o el de un proveedor), rastrear su cita hasta el origen antes de usarla. Si el rastro termina en una frase sin dato, tratarla como opinión.
- **Fuente:** F-540 (🟢A según el ledger; revisión crítica de fuentes)
- **Leído a fondo:** 2026-11-09 (`WebSearch`; ficha de Brighton y secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 21 (el valor del diseño se argumenta por mecanismo, no por multiplicador); sin cambio de confianza.

### 282. El seguro indexado agrícola vende poco sin subsidios grandes y sostenidos; mejora con mejor medición y combinado con crédito o ahorro
F-800 (Carter, de Janvry, Sadoulet y Sarris, *Annual Review of Resource Economics* 9, 2017, pp. 421-438). Es una revisión arbitrada. Concluye que la contratación decepciona sin subsidios fuertes. Proponen rediseñar los contratos, medir mejor para reducir el riesgo de base (el índice no coincide con la pérdida real), mejorar el mercadeo y el apoyo de política, y atar el seguro a semillas tolerantes al estrés y a productos de crédito o ahorro orientados al riesgo. Como seguirá siendo caro en ese entorno, el seguro solo no basta. Texto completo detrás de suscripción; leí el resumen y las fichas.
**Heurística:** al evaluar un seguro paramétrico, mirar primero el riesgo de base y quién pone el subsidio. Un producto que no se vende solo se evalúa como parte de un paquete, no como pieza aislada.
- **Fuente:** F-800 (🟢A según el ledger; revisión arbitrada)
- **Leído a fondo:** 2026-11-09 (`WebSearch`; resumen y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** respalda los riesgos ya anotados para el seguro índice ante El Niño (tesis 26); sin cambio de confianza.

### 283. Parte de la «ley de Vierordt» (la tendencia a recordar duraciones hacia el promedio) la fabrica el protocolo de laboratorio: el orden aleatorio de los estímulos
F-667 (Glasauer y Shi, *PsyCh Journal* 10(5), 2021, pp. 732-741; arbitrado). Reprodujeron el experimento con las mismas duraciones en dos órdenes: aleatorio y cambiando poco a poco. La tendencia hacia el promedio fue menor cuando las duraciones variaban despacio. Su lectura: buena parte de la «ley», vigente desde 1868, nace del diseño experimental y no solo de la percepción. Leí el resumen, metadatos y un comentario posterior; no el texto completo.
**Heurística:** antes de tomar un sesgo como rasgo de la persona, preguntar si el método de medición lo produce. Si en el producto el cliente ve estímulos en orden distinto al del laboratorio (precios, plazos, montos), probar ese orden y no el del paper.
- **Fuente:** F-667 (🟢A según el ledger; paper arbitrado con simulación y experimento)
- **Leído a fondo:** 2026-11-10 (`WebSearch`; resumen y metadatos; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la regla de testear en la propia población (tesis 6); sin cambio de confianza.

### 284. La brecha entre lo que uno paga por tener algo y lo que pide por venderlo sobrevivió a una réplica que quitó la «confusión del participante» como explicación
F-722 (Fehr, Hakimov y Kübler, *European Economic Review* 78, 2015, pp. 120-128; arbitrado). Replicaron a Plott y Zeiler (2005), quienes decían que la brecha desaparece si se entrena bien al participante. Con entrenamiento y rondas de práctica, la brecha en una taza persistió, incluso entre los más racionales (los que nunca eligieron mal en la práctica), y también con memorias USB. No hallaron que la confusión sea la causa principal. Leí resumen y fichas bibliográficas; no el texto completo.
**Heurística:** cuando un efecto «desaparece» en un solo estudio, esperar la réplica antes de apoyar el diseño en esa ausencia. Para precios: asumir que quien ya tiene el bien (o la póliza) la valora más que quien la compra, y fijar la renovación con esa asimetría.
- **Fuente:** F-722 (🟢A según el ledger; réplica experimental arbitrada)
- **Leído a fondo:** 2026-11-10 (`WebSearch`; resumen y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza la heurística anterior sobre aversión a la pérdida (entrada 274): el efecto de dotación parece más robusto que la «pérdida» como regla general; sin cambio de confianza.

### 285. Las simulaciones sociales con modelos de lenguaje sirven para explorar, no para confirmar; los autores nombran cinco problemas por resolver
F-597 (Anthis y otros, ICML 2025, PMLR 267, pp. 81005-81034; artículo de posición arbitrado, sin datos propios). Defiende el método si se valida contra humanos y se afina con datos de la población. Los cinco problemas: diversidad, sesgo, adulación, «extrañeza» (el modelo se equivoca de forma no humana) y generalización. Ven valor hoy en pilotos. La versión 2 suaviza el tono de la 1: pasa de «ya se puede usar» a «con cautela». Leí resumen y metadatos; no el texto completo.
**Heurística:** si un defensor del método baja su propio tono entre versiones, tomar la versión cauta como la real. Usar muestras sintéticas para ordenar hipótesis y diseñar el piloto, y el dato humano para decidir.
- **Fuente:** F-597 (🟢A según el ledger; artículo de posición, rigor teórico, no empírico)
- **Leído a fondo:** 2026-11-10 (`WebSearch`; resumen y metadatos; lectura débil, declarada)
- **Conexión razonada, no forzada:** coincide con la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos); sin cambio de confianza.

### 286. Sonreír a propósito sube un poco la felicidad declarada; el método discreto del lápiz no lo prueba
F-702 (Coles y la colaboración Many Smiles, *Nature Human Behaviour* 6, 2022; arbitrado y prerregistrado). Fue una colaboración «adversarial»: defensores y críticos del efecto diseñaron juntos la prueba. Participaron 3.878 personas de 19 países que no conocían la hipótesis. Imitar una sonrisa de una foto o mover los músculos por instrucción aumentó la felicidad declarada, e incluso la inició sin estímulo. El método del lápiz en la boca, el único que oculta el propósito, dio evidencia poco concluyente. Las notas de divulgación describen los efectos como pequeños. Leí resúmenes, fichas de repositorios y notas de prensa; no vi el tamaño de efecto en el texto.
**Heurística:** cuando un efecto aparece con la tarea obvia y se diluye con la tarea discreta, sospechar que parte es lo que el participante cree que debe sentir. Antes de usar un efecto en un producto, preguntar si funciona cuando el cliente no sabe que lo están midiendo.
- **Fuente:** F-702 (🟢A según el ledger; tamaño de efecto no verificado)
- **Leído a fondo:** 2026-11-11 (`WebSearch`; resúmenes, repositorios y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** completa la entrada 267 (el meta-análisis de 2019 halló un efecto pequeño y variable) y la 211 (el nulo de 17 laboratorios con el lápiz); sin cambio de confianza.

### 287. Elegir el boleto no crea ilusión de control: 17 experimentos con más de 10.000 personas no hallaron el efecto del clásico de 1975
F-737 (Langer, *Journal of Personality and Social Psychology*, 1975; arbitrado, fundacional). El estudio decía que elegir el propio boleto de lotería hace sentir más probable ganar: quienes eligieron pedían más dinero por revenderlo (unos 8,67 dólares, según una fuente secundaria). Klusowski, Small y Simmons (*Psychological Science* 32(2), 2021, pp. 159-172) lo pusieron a prueba en 17 experimentos con 10.825 personas. Elegir casi nunca hizo sentir más probable el buen resultado. Cuando lo hizo, fue porque la gente ya creía que las opciones no eran iguales. Otra réplica en línea de un estudio hermano (Langer y Roth, 1975) halló el efecto, pero más débil que el original. Leí resúmenes y fichas; no el texto de 1975. No confirmé que fueran seis estudios.
**Heurística:** dar a elegir no garantiza que el cliente se sienta en control ni que valore más lo elegido. Antes de justificar un cotizador «arma tu póliza» con la ilusión de control, medir si el cliente cree que las opciones son distintas de verdad.
- **Fuente:** F-737 (🟢A según el ledger; la ficha no recoge la refutación de 2021)
- **Leído a fondo:** 2026-11-11 (`WebSearch`; resúmenes y fichas de réplicas; lectura débil, declarada)
- **Conexión razonada, no forzada:** se suma a la entrada 245 (el efecto IKEA se replica en dirección, no en magnitud): las dos razones clásicas para que el cliente arme su producto son más débiles de lo que se cita. Sin cambio de confianza.

### 288. Un portapapeles pesado no hace que algo parezca más importante: la réplica con 2.285 personas dio un efecto casi nulo
F-703 (Jostmann, Lakens y Schubert, *Psychological Science* 20(9), 2009, pp. 1169-1174; arbitrado). Cuatro estudios decían que sostener un portapapeles pesado sube el valor estimado y la importancia que se da a un asunto. La réplica en laboratorios de Many Labs 3 (Ebersole y otros, 2016; 2.285 personas) dio d = 0,03, es decir, nada. Otras dos réplicas de 2015 tampoco hallaron el efecto principal, y una de ellas encontró señales de sesgo de publicación. Un estudio de 2017 mostró que el efecto se borra si se llama la atención sobre el peso. Uno de los autores originales, Lakens, es hoy una voz conocida de la reforma metodológica. Leí resúmenes y un atlas de réplicas; no el texto original.
**Heurística:** un efecto sensorial sutil que viene de cuatro estudios pequeños vale cero hasta que una réplica grande diga otra cosa. No gastar en papel grueso, carpetas pesadas o empaques «de peso» para que la póliza parezca importante si la única razón es este efecto.
- **Fuente:** F-703 (🟢A según el ledger; la ficha ya anota que no se replicó en Many Labs 3)
- **Leído a fondo:** 2026-11-11 (`WebSearch`; resúmenes y atlas de réplicas; lectura débil, declarada)
- **Conexión razonada, no forzada:** coincide con las entradas 203 (la taza caliente) y 261 (la letra difícil): los efectos de cognición encarnada de muestras pequeñas no sobreviven a réplicas grandes. Sin cambio de confianza.

### 289. Una barra de progreso animada hace que la misma espera se sienta más corta; el tamaño del efecto solo lo conozco por la prensa
F-674 (Harrison, Yeo y Hudson, congreso CHI 2010, pp. 1545-1548; ponencia arbitrada con mención honorífica). El experimento comparó barras de progreso que duraban lo mismo. Las que llevaban estrías moviéndose hacia atrás, o pulsos que se aceleraban, se juzgaron más cortas que la barra lisa. La prensa habla de una espera percibida entre 10% y 11% menor. No pude confirmar esa cifra ni el número de participantes: el sitio de los autores no cargó en esta sesión y solo leí resúmenes y notas. Es un estudio de laboratorio con esperas de segundos y juicios comparados uno contra otro; no mide abandono, quejas ni satisfacción.
**Heurística:** cuando no se puede acortar una espera, sí se puede trabajar cómo se siente, y cuesta poco. Pero el permiso llega hasta ahí: sirve para esperas de segundos (cotizar, subir un documento, validar identidad), no para esperas de días (un reclamo). Y se mide en la propia pantalla con abandono real, no con el 10% de un titular.
- **Fuente:** F-674 (🟢A según el ledger; la ficha ya advierte muestra pequeña y cifra sin verificar)
- **Leído a fondo:** 2026-11-12 (`WebSearch`; resúmenes y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** coincide con la entrada 283 (parte de un efecto de percepción del tiempo la produce el protocolo del laboratorio): los efectos de tiempo percibido se prueban en el orden y el contexto reales del producto. Sin cambio de confianza.

### 290. Que una zona del cerebro se active no prueba que haga el trabajo: la activación puede ser un eco, y solo el daño o la intervención lo distingue
F-691 (Mahon y Caramazza, *Journal of Physiology - Paris* 102, 2008, pp. 59-70; crítica teórica arbitrada). Muchos estudios muestran que las zonas sensoriales y motoras se activan cuando alguien piensa en un concepto. De ahí se concluyó que pensar «es» simular con el cuerpo. Los autores responden que esa conclusión no se sigue: la misma activación aparece si el concepto es abstracto y la señal simplemente se propaga a las zonas vecinas. Añaden que la versión fuerte choca con la evidencia de pacientes con lesiones. Proponen un punto medio: el concepto es abstracto, pero se enriquece al conectarse con lo sensorial y lo motor. Leí el resumen y comentarios posteriores; el texto completo no cargó, así que no cito el detalle de los pacientes.
**Heurística:** ante un dato del tipo «cuando pasa X, se enciende Y», preguntar si Y causa el resultado o solo lo acompaña. La prueba es quitar Y y ver si el resultado se cae. En negocio vale igual: que los clientes que usan la app renueven más no prueba que la app los haga renovar.
- **Fuente:** F-691 (🟢A según el ledger; es un argumento teórico, no un experimento)
- **Leído a fondo:** 2026-11-12 (`WebSearch`; resumen y comentarios; lectura débil, declarada)
- **Conexión razonada, no forzada:** da la razón de fondo a las entradas 203 (la taza caliente) y 288 (el portapapeles pesado): esos efectos corporales fallaron al replicarse y la teoría que los sostenía ya era discutible en 2008. Sin cambio de confianza.

### 291. Los sesgos de un modelo de lenguaje son de una versión, no del modelo: crecieron con el tamaño y desaparecieron en ChatGPT
F-572 (Hagendorff, Fabi y Kosinski, *Nature Computational Science* 3, 2023, pp. 833-838; arbitrado). Compararon diez modelos de OpenAI, del primero a ChatGPT-4, con 455 personas en acertijos donde la respuesta intuitiva es errónea. Los modelos más pequeños daban respuestas raras, ni intuitivas ni correctas. Al crecer, los modelos empezaron a caer en la trampa intuitiva, como las personas. Las versiones de ChatGPT dejaron de caer y superaron con claridad a los humanos. No recuperé los porcentajes por modelo; leí resúmenes y la ficha de la universidad, no el texto completo.
**Heurística:** un hallazgo del tipo «la IA tiene tal sesgo» caduca con la versión. Antes de usarlo, mirar qué modelo se probó y repetir la prueba en el que se va a usar. Esto corta en dos sentidos para las personas sintéticas: un modelo nuevo puede ser peor imitando al cliente real, justo porque ya no comete los errores que el cliente sí comete.
- **Fuente:** F-572 (🟢A según el ledger)
- **Leído a fondo:** 2026-11-12 (`WebSearch`; resúmenes y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos) y la entrada 276 (un modelo acierta lo estándar y falla con variaciones mínimas). La idea de que un modelo más capaz imita peor al cliente es instinto mío, no un resultado del estudio. Sin cambio de confianza.

### 292. Un efecto promedio puede esconder dos poblaciones: en la ilusión de McGurk, casi todos la ven siempre o nunca
F-685 (Basu Mallick, Magnotti y Beauchamp, *Psychonomic Bulletin & Review* 22(5), 2015, pp. 1299-1307; arbitrado). La ilusión de McGurk ocurre cuando se oye una sílaba y se ve a la boca decir otra, y la persona percibe una tercera. El estudio la midió con varios videos distintos. Según la ficha del ledger, entre 165 adultos la tasa fue de 0% a 100%, y el 77% la veía casi siempre o casi nunca. La diferencia entre personas fue estable: 40 personas repitieron la prueba un año después y la correlación fue de 0,91. Un segundo experimento con ocho videos nuevos mostró que la forma de preguntar pesa: con opciones cerradas la ilusión apareció unos 18 puntos más que con respuesta abierta. Leí el resumen y fichas; el texto completo no cargó, así que el 77% lo tomo del ledger, no de mi lectura.
**Heurística:** antes de usar un promedio («el 40% responde al mensaje»), mirar la distribución. Si la gente se parte en dos grupos estables, el promedio no describe a nadie y la jugada es identificar al grupo, no subir la dosis para todos. Y la cifra depende del formato de respuesta: una pregunta con opciones infla el efecto frente a una abierta.
- **Fuente:** F-685 (🟢A según el ledger)
- **Leído a fondo:** 2026-11-13 (`WebSearch`; resumen y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 279 (separar lo que aporta el estímulo de lo que aporta la persona exige varios estímulos) y la 226 (el verbo de la pregunta moldea la respuesta). Trasladarlo de percepción a mensajes comerciales es instinto mío, no un resultado del estudio. Sin cambio de confianza.

### 293. Un catálogo de usos de la IA escrito por un entusiasta sirve de mapa, no de prueba de productividad
F-591 (Korinek, *Journal of Economic Literature* 61(4), 2023, pp. 1281-1317; revisión arbitrada). El autor describe decenas de usos de los modelos de lenguaje para investigar en economía, en seis áreas: ideas y crítica, redacción, búsqueda de antecedentes, análisis de datos, código y derivaciones matemáticas. Califica cada uso en una escala que va de «experimental» a «muy útil». Afirma que automatizar microtareas da ganancias de productividad importantes. Esas calificaciones son el juicio del autor con los modelos de 2023; no hay un experimento que mida la ganancia. El propio autor publicó actualizaciones en 2024 y 2025, lo que confirma que el mapa envejece rápido. No encontré en esta lectura la sección de límites; leí resúmenes y fichas, no el texto completo.
**Heurística:** ante una lista de «casos de uso» de IA, separar dos cosas: la taxonomía (útil para ordenar pilotos) y la promesa de ganancia (sin medir). Usar la primera para decidir dónde probar y exigir una medición propia antes de presupuestar el ahorro. Fijarse en la fecha: una calificación de «experimental» de 2023 puede estar vencida.
- **Fuente:** F-591 (🟢A según el ledger; es revisión y juicio experto, no datos primarios)
- **Leído a fondo:** 2026-11-13 (`WebSearch`; resúmenes y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** coincide con la entrada 291 (lo que se dice de un modelo caduca con la versión) y con la 241 (la ganancia medida de la IA generativa se concentra en el novato). Sin cambio de confianza.

### 294. Un modelo puede fallar una prueba por cautela y aprobarla por sesgo: el puntaje no dice por qué
F-577 (Strachan y otros, *Nature Human Behaviour* 8(7), 2024, pp. 1285-1295; arbitrado). Compararon GPT-4, GPT-3.5 y LLaMA2-70B con 1.907 personas en pruebas de «teoría de la mente»: creencias falsas, pedidos indirectos, ironía y metidas de pata sociales. GPT-4 igualó o superó a las personas en casi todo, pero falló al detectar metidas de pata. LLaMA2 fue el único que superó a las personas justo en esa prueba. Los autores cambiaron la pregunta para averiguar la causa. GPT-4 sí sabía la respuesta: al preguntarle qué era más probable, acertaba; fallaba porque evitaba comprometerse con una conclusión. La ventaja de LLaMA2 resultó ilusoria: tendía a responder que el personaje «no sabía», y esa era la respuesta correcta en la prueba. Leí resúmenes, la ficha de la universidad y prensa especializada; no el texto completo ni las cifras por prueba.
**Heurística:** un puntaje alto o bajo de un modelo no revela el mecanismo. Antes de creerlo, cambiar la forma de la pregunta y ver si el resultado se sostiene. Un modelo que acierta puede estar repitiendo siempre la misma respuesta; uno que falla puede saber y callar. Para un agente que atiende clientes importa lo segundo: la cautela excesiva se ve como un asistente que no se moja, y eso también es un mal servicio.
- **Fuente:** F-577 (🟢A según el ledger; la ficha ya advierte que el debate sigue abierto)
- **Leído a fondo:** 2026-11-13 (`WebSearch`; resúmenes, ficha institucional y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** refuerza la entrada 276 (un modelo acierta lo estándar y falla con variaciones mínimas) y la 256 (una muestra sintética puede parecer buena por una razón trivial). Apoya la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos) sin subirla: es un estudio sobre tres modelos de 2023. La lectura sobre atención al cliente es instinto mío.

### 295. Un estudio que dice qué enfermedades responden a El Niño también dice cuáles no: el producto se ata a las primeras
F-748 (Kovats, Bouma, Hajat, Worrall y Haines, *The Lancet* 362, 2003, pp. 1481-1489; revisión arbitrada). Los autores revisan la evidencia de cómo El Niño afecta la salud. Concluyen tres cosas. En los años de El Niño crece el daño humano de los desastres. El vínculo está bien probado para el cólera en Bangladesh y para las epidemias de malaria en partes de Sudamérica y del sur de Asia. Para otras enfermedades transmitidas por mosquitos o roedores la evidencia es más débil. Proponen usar los pronósticos estacionales para mover recursos escasos hacia la prevención antes de la epidemia. Leí el resumen y las fichas institucionales, no el texto completo.
**Heurística:** cuando una revisión gradúa la evidencia por enfermedad, la jugada es atar el producto solo a las causas bien probadas y tratar las demás como riesgo no tarificable. Un seguro o un plan de prevención que promete cubrir «todo lo que trae El Niño» hereda la parte débil de la evidencia. El pronóstico estacional vale como disparador de acción (stock, campañas, liquidez) antes que como base de precio.
- **Fuente:** F-748 (🟢A según el ledger; revisión de 2003, el clima y la vigilancia cambiaron desde entonces)
- **Leído a fondo:** 2026-11-14 (`WebSearch`; resumen y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 26 (ante El Niño 2026-27 el hueco está en la liquidez del hogar) sin subirla: la revisión es global, no peruana. Encaja con la entrada 282 (el seguro indexado no se vende solo). La lectura de producto es instinto mío.

### 296. El Niño en Lima duplicó los ingresos de niños por diarrea: el costo de salud de un evento climático se puede medir por día y por grado
F-747 (Checkley y otros, *The Lancet* 355, 2000, pp. 442-450; arbitrado). Usaron los ingresos diarios de la unidad de rehidratación oral del Instituto de Salud del Niño, en Lima, entre enero de 1993 y noviembre de 1998: 57.331 niños menores de 10 años. Antes de El Niño, cada grado más de temperatura media subía los ingresos por diarrea en cerca de 8%. Durante 1997-98 la temperatura en Lima subió hasta 5 °C sobre lo normal y los ingresos diarios llegaron al doble de la tasa previa. Estimaron 6.225 ingresos en exceso atribuibles a El Niño, con un costo de US$277.000. El efecto fue mayor en invierno, cuando el calor anómalo pesa más. Los autores dicen que el efecto de El Niño superó lo que explica la variación estacional normal. Leí el resumen y notas de prensa, no el texto completo.
**Heurística:** un choque climático tiene una curva de costo médico medible con datos administrativos diarios de un solo hospital. Antes de diseñar una cobertura o un plan de prevención, buscar esa serie: da la elasticidad (aquí, 8% por grado) y permite fijar el disparador con el pronóstico de temperatura. La anomalía cuenta más que la temperatura absoluta: el invierno anormalmente cálido es el que llena el hospital.
- **Fuente:** F-747 (🟢A según el ledger; un solo hospital de Lima, población pediátrica, episodio 1997-98)
- **Leído a fondo:** 2026-11-14 (`WebSearch`; resumen y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 26 con un dato peruano de costo directo, sin subirla: el costo hospitalario es pequeño frente a la pérdida de ingreso del hogar. Junto a la entrada 246 (El Niño dejó huella de crecimiento en niños de Tumbes) muestra que el daño de salud infantil es el canal más medido. Usar el 8% por grado para un precio actual es instinto: los datos tienen 30 años.

### 297. Un modelo que imita bien a las personas puede estar recordando el examen: cambiar la instrucción y ver si sigue respondiendo lo mismo
F-564 (Liu y Ding, «Can Centaur truly simulate human cognition?», *National Science Open*, artículo 20250053; arbitrado). Centaur es un modelo de lenguaje ajustado con datos de 160 experimentos de psicología, presentado en *Nature* en 2025 como capaz de imitar la conducta humana. Los autores le cambiaron la descripción de la tarea por una sola orden: «elige la opción A». Centaur siguió dando las respuestas típicas del experimento original en vez de elegir A. Los autores concluyen que el modelo responde a la forma de la tarea, no a su significado; su límite principal es entender lo que se le pide. Leí la nota de la revista y la prensa especializada, no el texto completo; la prensa discrepa en si el año del artículo es 2025 o 2026.
**Heurística:** antes de confiar en un modelo que «predice a las personas», darle una instrucción que contradiga el patrón aprendido. Si responde igual, imita la plantilla, no la decisión. Esta prueba cuesta casi nada y debería ir antes de cualquier uso de clientes sintéticos para elegir un mensaje o un segmento.
- **Fuente:** F-564 (🟢A según el ledger; la ficha ya advierte que se leyó por prensa)
- **Leído a fondo:** 2026-11-14 (`WebSearch`; nota de la revista y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la entrada 294 (el puntaje no dice el mecanismo) y a la 276 (acierta lo estándar, falla con variaciones). Apoya la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos) sin subirla: es una crítica a un solo modelo.

### 298. Un efecto que todos replican puede ser pésimo para clasificar personas: lo que sirve para el promedio no sirve para el segmento
F-688 (Hedge, Powell y Sumner, *Behavior Research Methods* 50(3), 2018, pp. 1166-1186; arbitrado, texto abierto). Midieron dos veces, con tres semanas de diferencia, a las mismas personas en siete tareas clásicas de atención y control (entre ellas Stroop y flanker). Los efectos de grupo se replicaron sin problema. Pero la fiabilidad test-retest fue de 0 a 0,82, baja o moderada en la mayoría. La causa no fue ruido de medición: las personas se parecen mucho entre sí en esas tareas, y por eso el efecto es tan estable en el promedio. Esa misma uniformidad impide ordenar a los individuos. Un reanálisis de 2026 (preprint) confirma que cambiar el índice de fiabilidad no rescata a esas tareas. Leí el resumen, la nota de la sociedad científica y fichas; no el texto completo.
**Heurística:** un efecto robusto en el promedio no es una buena variable de segmentación. Antes de usar un «sesgo» medido en una prueba para clasificar clientes (más impaciente, más aversión a la pérdida), pedir su fiabilidad test-retest. Si la persona cae en otro grupo al repetir la prueba, el segmento es humo y la personalización construida sobre él también.
- **Fuente:** F-688 (🟢A según el ledger; tareas de laboratorio, no de decisión financiera)
- **Leído a fondo:** 2026-11-15 (`WebSearch`; resumen, nota de la sociedad y fichas; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la entrada 292 (un promedio puede esconder dos grupos) desde el ángulo opuesto: aquí el promedio es firme y el individuo inestable. Toca la variable «sesgo del presente» de `lapuerta`, que hoy se asigna por persona; que esa variable sea estable en personas reales es instinto sin probar.

### 299. El efecto que solo aparece cuando nadie mira no sirve para un producto que se mide
F-699 (Strack, Martin y Stepper, *Journal of Personality and Social Psychology* 54(5), 1988, pp. 768-777; arbitrado). Sostener un lápiz con los dientes, que fuerza una sonrisa, hizo juzgar más graciosas unas caricaturas que sostenerlo con los labios. En 2016, 17 laboratorios con protocolo fijo repitieron el estudio y la diferencia fue 0,03 puntos (intervalo de −0,11 a 0,16): nada. Una diferencia del protocolo era que las réplicas filmaban a los participantes. En 2018, Noah, Schul y Mayo asignaron al azar sesiones con y sin cámara: el efecto apareció solo sin cámara. Strack sostiene que la réplica cambió demasiado; la explicación de la cámara es una sola línea de evidencia, no un cierre. Leí resúmenes, el informe de la réplica y prensa especializada.
**Heurística:** si un efecto desaparece cuando la persona se siente observada, no se puede contar con él en un canal donde el cliente sabe que lo graban, lo registran o lo evalúan (videollamada con asesor, chat guardado, encuesta). Preguntar en qué condiciones de observación se probó un efecto antes de importarlo al canal.
- **Fuente:** F-699 (🟢A según el ledger; el original es de 1988 y la ficha no recoge la réplica de 2016 ni el estudio de la cámara)
- **Leído a fondo:** 2026-11-15 (`WebSearch`; resúmenes, informe de réplica y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** completa las entradas 211 y 286 (la réplica de 17 laboratorios y la de sonrisas) con el moderador de la cámara. Apoya la tesis 6 (testear en la propia población, no copiar el tamaño de un paper) sin subirla. La lectura sobre canales grabados es instinto mío.

### 300. Un modelo de lenguaje tiene los mismos sesgos de decisión que las personas: sirve para anticipar el error del cliente y obliga a auditar el del agente
F-573 (Suri, Slater, Ziaee y Nguyen, *Journal of Experimental Psychology: General* 153(4), 2024, pp. 1066-1075; arbitrado). Con preguntas nuevas, para evitar que el modelo recordara los experimentos clásicos, probaron GPT-3.5 en cuatro estudios y corrieron las mismas preguntas con personas. El modelo se dejó llevar por anclas al azar, juzgó más probable la unión de dos hechos que uno solo, se dejó guiar por anécdotas llamativas, valoró mejor lo descrito en positivo con la misma información y puso más valor a lo propio que a lo encontrado. Las personas mostraron efectos parecidos. Los autores proponen que el lenguaje mismo puede producir parte de estos sesgos. Leí el resumen, la ficha de PubMed y el preprint por fragmentos; el resultado del anclaje solo lo vi en el preprint.
**Heurística:** que un modelo reproduzca un sesgo humano sirve para ensayar mensajes, pero el mismo modelo, puesto a atender clientes, hereda el sesgo. Un agente de IA que cotiza o recomienda debe auditarse con anclas, encuadres y anécdotas, igual que se audita a un asesor. Y un modelo que falla en lo mismo que las personas no prueba que las imite por la misma razón.
- **Fuente:** F-573 (🟢A según el ledger; un solo modelo de 2023, ya superado)
- **Leído a fondo:** 2026-11-15 (`WebSearch`; resumen, PubMed y preprint; lectura débil, declarada)
- **Conexión razonada, no forzada:** se tensiona con la entrada 291 (los sesgos de un modelo caducan con la versión): este resultado puede no valer para el modelo actual. Apoya la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos) sin subirla. La auditoría del agente es instinto mío.

### 301. La gente recuerda el pico y el final, no la duración: diseñar el cierre del siniestro, no solo acortarlo
F-718 (Alaybek, Dalal y otros, *Organizational Behavior and Human Decision Processes* 170, 2022; arbitrado). Meta-análisis de 174 tamaños de efecto. El momento más intenso y el último de una experiencia predicen fuerte la evaluación que la persona hace después (r = 0,58; intervalo de 0,49 a 0,66). El efecto resiste las condiciones de borde que se probaron. La duración casi no pesa. Un matiz que los titulares omiten: el promedio de toda la experiencia predice la evaluación igual de bien que el pico y el final. La regla no reemplaza al promedio; lo resume.
**Heurística:** en un proceso largo y desagradable (un siniestro, una autorización médica, un reembolso), recortar días rinde menos en la memoria del cliente que mejorar el peor momento y el cierre. Pero ningún final bonito rescata un proceso malo de punta a punta, porque el promedio también cuenta. Medir la satisfacción al cierre y preguntar por el peor momento, no solo por el tiempo total.
- **Fuente:** F-718 (🟢A según el ledger; evaluaciones retrospectivas, la mayoría en laboratorio)
- **Leído a fondo:** 2026-11-16 (`WebSearch`; resumen, fichas y una reseña secundaria; los moderadores no los vi en el texto completo; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a las entradas 266 y 271 (el tiempo percibido se separa del real) y a la 289 (la barra de progreso acorta la espera percibida). Apoya la tesis 25 (la rentabilidad sale de la operación, no de la capa tecnológica) solo como instinto: el cierre del siniestro es el momento que el cliente recordará al renovar.

### 302. Una muestra sintética copia bien al subgrupo promedio; la fidelidad se prueba, no se supone
F-544 (Argyle, Busby, Fulda, Gubler, Rytting y Wingate, *Political Analysis* 31(3), 2023, pp. 337-351; arbitrado). Condicionaron GPT-3 con perfiles demográficos de encuestados reales de Estados Unidos (encuestas electorales 2012-2020) y compararon sus respuestas con las de esas personas. Llamaron «fidelidad algorítmica» a que el modelo reproduzca la distribución de respuestas de cada subgrupo, no solo la media. Según los autores, el sesgo del modelo no es uno solo: está repartido por grupo demográfico, y por eso un buen condicionamiento puede imitar a muchos subgrupos. Propusieron criterios para probar la fidelidad caso a caso; los recuerdo como cuatro (que un humano no distinga el texto, que sea coherente con el perfil, que suene natural y que reproduzca las relaciones entre variables), pero no los verifiqué hoy. La cifra de 80-90% de acierto en voto que circula no está confirmada en el original, como ya advierte el ledger.
**Heurística:** que un modelo imite bien a votantes de Estados Unidos con datos de encuesta abundantes no dice nada de un asegurado de Huancayo con pocos datos de entrenamiento. Antes de usar una muestra sintética para un segmento, exigir la prueba de fidelidad en ese segmento contra una muestra real pequeña. Donde no hay muestra real para comparar, la muestra sintética es una conjetura con formato de encuesta.
- **Fuente:** F-544 (🟢A según el ledger; el artículo fundacional que la crítica posterior matizó)
- **Leído a fondo:** 2026-11-16 (`WebSearch`; resumen y fichas; el texto completo no se pudo abrir desde la sesión; lectura débil, declarada)
- **Conexión razonada, no forzada:** es el origen de las entradas 212 y 270 (la muestra sintética acierta la media y falla la dispersión; el titular era más audaz que el ensayo). Sostiene la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos) sin subirla. Toca directo a `lapuerta`: su validación compara marginales, no relaciones por subgrupo.

### 303. La gente deja de obedecer cuando la víctima pide parar por primera vez, no cuando el daño crece: el primer «no» es el punto de quiebre
F-654 (Packer, *Perspectives on Psychological Science* 3(4), 2008, pp. 301-304; arbitrado). Reunió datos de ocho experimentos de Milgram. La desobediencia se concentró en los 150 voltios, el momento en que la víctima pide por primera vez que la suelten. En cada experimento, cuánta gente se plantó a los 150 V seguía de cerca cuánta gente obedecía al final; en ningún otro punto se vio esa relación. Una revisión de 2016 (Griggs) añade que quien pasaba los 150 V casi siempre seguía hasta el final. El dolor creciente no movía a la gente; el primer pedido explícito sí.
**Heurística:** la decisión de abandonar o seguir se juega en un solo momento: el primer reclamo explícito. En retención, ese momento es la primera queja o el primer pedido de baja. Quien lo cruza sin respuesta suele seguir de largo hasta irse. Pasado ese punto, sumar más incomodidad o más incentivos mueve poco. Atender el primer reclamo vale más que una campaña de retención posterior. La lectura comercial es instinto mío; el estudio es sobre obediencia, no sobre clientes.
- **Fuente:** F-654 (🟢A según el ledger; meta-análisis de ocho estudios de un mismo autor de origen, sin grupo independiente)
- **Leído a fondo:** 2026-11-16 (`WebSearch`; resumen, nota de prensa de la APA de 2008 y una revisión secundaria; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a las entradas 230, 249 y 254 (el guion de Milgram, la réplica polaca frenada en 150 V, la identificación con una causa): explica por qué cortar las réplicas en 150 V es razonable. Apoya la tesis 16 (el asesor se redistribuye, no desaparece) como instinto: el primer reclamo es el punto donde un humano pesa más.

### 304. La impaciencia medida no es un rasgo fijo: las tasas de descuento cambian tanto entre estudios que no sirven como parámetro único
F-735 (Frederick, Loewenstein y O'Donoghue, *Journal of Economic Literature* 40(2), 2002, pp. 351-401; arbitrado). Revisión crítica de tres décadas de estudios sobre cómo la gente pesa el presente contra el futuro. Las tasas de descuento implícitas varían de forma enorme entre estudios. Los autores separan dos cosas: la preferencia temporal pura (querer lo bueno antes) y el descuento en sentido amplio, que mezcla incertidumbre, inflación, cambio de gustos y la forma de la utilidad. Documentan anomalías que contradicen una tasa única: la tasa baja cuanto más lejos está la fecha, las ganancias se descuentan más que las pérdidas, y los montos chicos más que los grandes. Su conclusión, según las fichas y reseñas que pude ver, es que medir una sola «tasa de impaciencia» por persona mezcla motivos distintos.
**Heurística:** antes de usar «impaciencia» o «sesgo del presente» para segmentar o tarifar, preguntar qué se midió: ¿desconfianza en que el pago llegue, falta de liquidez hoy o preferencia pura? Cada una pide una jugada distinta. La desconfianza se ataca con garantía; la falta de liquidez, con fraccionar la prima; la preferencia pura, con compromiso previo. Tratar las tres como un solo número lleva a la jugada equivocada.
- **Fuente:** F-735 (🟢A según el ledger; revisión canónica, sin datos primarios)
- **Leído a fondo:** 2026-11-17 (`WebSearch`; resumen, fichas y artículos que la citan; el PDF del autor no abre desde la sesión; no confirmé el rango exacto de tasas; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la entrada 298 (un efecto robusto en promedio puede ser inútil para clasificar personas) y a la del malvavisco (la paciencia medida arrastra ingreso y entorno). Toca la variable «sesgo del presente» de `lapuerta`, que hoy es una sola: separarla en confianza en el pago y liquidez es instinto mío, sin probar. Apoya la tesis 14 (miopía y encuadre estrecho explican la subaseguración) sin subirla.

### 305. La mitad no nota que le cambiaron al interlocutor, y nota más a quien siente de su grupo
F-683 (Simons y Levin, *Psychonomic Bulletin & Review* 5(4), 1998, pp. 644-649; arbitrado). Experimento de campo en el campus de Cornell. Un desconocido pide direcciones; dos personas pasan cargando una puerta entre ambos y, detrás de ella, el que preguntaba es reemplazado por otra persona. Cerca de la mitad de los peatones no nota el cambio. Lo notan más quienes pertenecen al mismo grupo social que el experimentador. Las muestras fueron chicas (quince personas en el primer estudio, según una reseña secundaria que no verifiqué).
**Heurística:** el cliente no registra los detalles de quien lo atiende; registra la categoría («un asesor», «el banco», «el bot»). Cambiar de ejecutivo a mitad de un siniestro molesta menos de lo que se teme, si el hilo de la conversación sigue. Lo que sí se nota es perder el contexto. Corolario: la continuidad vale por el historial que se conserva, no por la cara. Y el cliente presta más atención a quien percibe como par, de modo que un asesor del mismo entorno se recuerda más, para bien y para mal.
- **Fuente:** F-683 (🟢A según el ledger; datos primarios de campo, muestras chicas)
- **Leído a fondo:** 2026-11-17 (`WebSearch`; resumen, fichas y reseñas; el texto completo no abre desde la sesión; no confirmé las cifras por condición; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la entrada 205 (cuando la tarea absorbe, lo evidente no se ve). Apoya la tesis 16 (el asesor se redistribuye, no desaparece) como instinto: lo que hay que proteger al pasar de bot a humano es el contexto, no la identidad del que atiende.

### 306. «Cognición encarnada» son seis tesis distintas con respaldo desigual: preguntar cuál se está usando antes de comprar el argumento
F-690 (Wilson, *Psychonomic Bulletin & Review* 9(4), 2002, pp. 625-636; arbitrado). Ensayo teórico, sin datos propios. Separa seis afirmaciones que viajan bajo un solo nombre: la cognición está situada, opera bajo presión de tiempo, se descarga en el entorno, el entorno es parte del sistema, sirve para actuar, y el pensamiento sin estímulo presente se apoya en el cuerpo. Wilson juzga parcialmente ciertas varias, muy problemática la cuarta y mejor documentada la sexta. La tercera, la más útil para diseño, dice que la gente usa el entorno para ahorrar memoria y atención.
**Heurística:** cuando una propuesta se apoya en una etiqueta amplia («diseño encarnado», «neuro-UX»), pedir que diga cuál de las tesis usa. La versión fuerte suele estar menos probada que la débil. Para seguros, la versión útil y defendible es la de descarga: poner en la pantalla o en el papel lo que el cliente necesita recordar (la fecha de pago, qué cubre, qué hacer en un siniestro) rinde más que pedirle que lo memorice.
- **Fuente:** F-690 (🟢A según el ledger; ensayo teórico arbitrado, sin datos primarios)
- **Leído a fondo:** 2026-11-17 (`WebSearch`; resumen de PubMed, una copia en PhilArchive y comentarios; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la entrada 5 (buscar la literatura de malentendidos de un marco antes de adoptarlo) y a las de priming encarnado que no se replicó (203): la tesis que se cayó no es la de descarga. Apoya la tesis 20 (saliencia y calculadora revierten el precio inflado) como instinto: la calculadora es descarga en el entorno.

### 307. Lo distinto se siente más largo, pero el efecto vive en milisegundos: no estirar un hallazgo de laboratorio a la escala de un proceso de días
F-671 (Tse, Intriligator, Rivest y Cavanagh, *Perception & Psychophysics* 66(7), 2004, pp. 1171-1189; arbitrado). En una serie de estímulos repetidos, el que es distinto (el «raro») se percibe más largo que los demás. La literatura posterior cita una expansión de 30% a 50%. Los autores lo explican por atención: al raro se le dedica más procesamiento y por eso parece durar más. El pico de la distorsión aparece unos 225 milisegundos después de que el estímulo aparece. La explicación está en disputa: Pariyadath y Eagleman proponen lo contrario, que lo repetido se contrae porque el cerebro ya lo predice, y otros estudios vieron el efecto reducirse o invertirse según el tipo de estímulo. Leí el resumen, fichas y artículos que lo discuten; no el texto completo.
**Heurística:** antes de importar un efecto de percepción a un producto, comparar escalas. Este se mide en estímulos de menos de un segundo; una espera de siniestro dura días. Lo transferible no es la cifra sino la pregunta: ¿el momento que el cliente recordará como largo es el inesperado (el rechazo, el pedido de un documento más) o el repetido (cada «su trámite sigue en evaluación»)? Las dos explicaciones rivales predicen jugadas distintas: si manda la sorpresa, quitar interrupciones; si manda la repetición, variar el mensaje de espera. Probarlo en la propia operación antes de elegir.
- **Fuente:** F-671 (🟢A según el ledger; psicofísica de laboratorio con estímulos visuales breves)
- **Leído a fondo:** 2026-11-18 (`WebSearch`; resumen, ficha de la Universidad de Bangor y artículos que lo citan; la cifra de 30% a 50% la vi solo citada por otros; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a las entradas 266, 271 y 283 (el tiempo percibido depende del protocolo y de la atención) y a la 301 (se recuerda el peor momento y el cierre). El salto de milisegundos a días es instinto mío y por eso no apoya ninguna tesis.

### 308. Un programa de lealtad compra conducta, no cariño: 429 efectos en 30 años muestran que mueve la compra más que la actitud
F-1068 (Belli, O’Rourke y otros, *Journal of the Academy of Marketing Science* 50(1), 2022, pp. 147-173; arbitrado). Meta-análisis de 429 tamaños de efecto publicados entre 1990 y 2020. Los programas de lealtad sí elevan la lealtad. Elevan sobre todo la conductual (comprar más, volver) y mucho menos la actitudinal (preferir la marca, recomendarla). El efecto cambia con el diseño del programa (estructura, contenido del premio y forma de entregarlo) y con la industria. Opera por dos vías en secuencia: una racional (el cálculo del beneficio) y otra afectiva. Las decisiones de método de cada estudio casi no cambian el resultado. La intención de compra quedó fuera del modelo porque solo había 8 efectos. No obtuve las magnitudes por diseño ni por industria: el texto completo está cerrado.
**Heurística:** no confundir retención comprada con confianza ganada. Si un programa sube la renovación, preguntar si también subió la disposición a recomendar o a comprar otro producto. Si solo subió la renovación, el cliente se queda por el premio y se irá cuando otro pague más. Para un asegurador donde casi la mitad de la gente desconfía, un programa de puntos no repara la desconfianza; la tapa mientras dure el premio.
- **Fuente:** F-1068 (🟢A según el ledger; meta-análisis arbitrado; magnitudes no vistas)
- **Leído a fondo:** 2026-11-18 (`WebSearch`; resumen oficial y fichas de repositorios universitarios; texto completo cerrado; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 28 (lo que mueve la compra es el programa bien diseñado, no el juego) sin subirla, porque la tesis ya la citaba. Suma a las entradas 265 (la cuota pagada ata al cliente) y 273 (el programa mueve al cliente ligero). La lectura sobre desconfianza en seguros es instinto mío: el meta-análisis no tiene casos de seguros identificados.

### 309. Una réplica que se detiene en un punto seguro mide un indicador temprano; el resultado final sale de una tasa de conversión vieja
F-651 (Burger, *American Psychologist* 64(1), 2009, pp. 1-11; arbitrado). Réplica parcial de Milgram con 70 personas, detenida a los 150 voltios por razones éticas: es el momento del primer pedido de parar de la víctima. El 70% siguió más allá y hubo que detenerlo; Milgram había visto 82,5%. La diferencia no fue significativa. Para decir qué habría pasado hasta el final, Burger usó el dato de Milgram: el 79% de quienes cruzaban los 150 V llegaba al máximo. Ver a un cómplice negarse no bajó la obediencia, aunque los comentaristas advierten que el procedimiento de esa condición difería del de Milgram. Varios críticos en el mismo número dudan de que ambos estudios sean comparables («obediencia light»). Leí el resumen, la nota de la APA y los comentarios publicados con el artículo.
**Heurística:** un piloto que mide solo un indicador temprano (clic, cotización, intención) y proyecta la venta final con una tasa histórica de conversión no midió la venta. Mide el primer paso y presta el resto. Antes de aceptar el número final, preguntar si la tasa prestada sigue valiendo en la población y el canal de hoy. Y mostrarle al cliente que otro rechazó algo no siempre mueve su decisión cuando hay una figura de autoridad en la conversación, como un asesor.
- **Fuente:** F-651 (🟢A según el ledger; réplica experimental parcial, N=70, cortada en 150 V)
- **Leído a fondo:** 2026-11-18 (`WebSearch`; resumen, nota de la APA, prensa y comentarios del mismo número; texto completo no verificado; lectura débil, declarada)
- **Conexión razonada, no forzada:** completa la entrada 303 (la desobediencia se juega en el primer pedido de parar): el corte en 150 V es razonable justo por eso, pero sigue siendo un supuesto. Suma a las entradas 230 y 249 (el guion de Milgram y la réplica polaca). Apoya la tesis 6 (testear en la propia población, no copiar el tamaño de un paper) sin subirla. La lectura sobre pilotos es instinto mío.

### 310. Cuando los defensores de un efecto diseñan su propia prueba y les da cero, el efecto no sirve como palanca de diseño
F-709 (Vohs, Schmeichel y otros, *Psychological Science* 32(10), 2021, pp. 1566-1581; arbitrado, acceso abierto). Prueba del «agotamiento del ego» en 36 laboratorios con 3.531 personas, preregistrada y diseñada por quienes defienden el efecto. Cada laboratorio usó uno de dos procedimientos para cansar el autocontrol y luego midió una segunda tarea de autocontrol. El resultado confirmatorio fue d = 0,06, no significativo. Con un supuesto previo de efecto moderado (δ = 0,30), los datos fueron cuatro veces más probables si el efecto no existe. Sin las exclusiones preregistradas salió d = 0,08, significativo, pero el análisis bayesiano quedó en empate. En lo exploratorio, el efecto parecía mayor en quien declaraba más fatiga, y no cambiaba con el autocontrol habitual ni con lo que la persona cree sobre la fuerza de voluntad. Leí resúmenes y fichas de repositorios; no el texto completo.
**Heurística:** la prueba más dura de un efecto es la que diseñan sus propios defensores. Si ahí da casi cero, no quedan excusas de protocolo. Para seguros, no justificar un formulario más corto con «el cliente se agota y decide peor». Puede haber buenas razones para acortarlo (abandono, errores), pero se miden en el propio flujo. La pista útil es otra: la fatiga declarada sí parece moderar. Preguntar o inferir el cansancio real del cliente vale más que suponer un desgaste universal por número de pasos.
- **Fuente:** F-709 (🟢A según el ledger; multisitio preregistrado, N = 3.531)
- **Leído a fondo:** 2026-11-19 (`WebSearch`; resúmenes y fichas de repositorios universitarios; lectura débil, declarada)
- **Conexión razonada, no forzada:** cierra lo que dejó abierto la entrada 190 (el efecto de 1998 no es parámetro): esa entrada pedía las réplicas y aquí está la más dura. Suma a la entrada 261 (sumar el original a las réplicas lo diluye). Apoya la tesis 6 (testear en la propia población) sin subirla. El paso a formularios de seguros es instinto mío.

### 311. Un modelo de lenguaje se equivoca de otra forma que una persona: no usarlo como espejo de los sesgos del cliente
F-574 (Macmillan-Scott y Musolesi, *Royal Society Open Science* 11(6), 2024, 240255; arbitrado, acceso abierto). Siete modelos (GPT-4, GPT-3.5, Bard, Claude 2 y tres tamaños de Llama 2) resolvieron 12 problemas clásicos de psicología cognitiva, como la tarea de Wason, el problema de Linda y Monty Hall. Cada pregunta se hizo 10 veces. GPT-4 acertó con explicación correcta cerca del 69% de las veces y Claude 2 el 55%; el Llama 2 más chico falló el 77,5%. La mayoría de los errores no fueron sesgos humanos sino lógica inconsistente o cálculos mal hechos; un modelo trató la K como vocal. El mismo modelo dio respuestas distintas a la misma pregunta. Leí el resumen, la nota de prensa de la universidad y coberturas; no el texto completo.
**Heurística:** que un modelo falle una prueba de sesgos no significa que falle como falla una persona. Antes de usar un modelo para anticipar cómo reaccionará el cliente, clasificar sus errores: ¿son los mismos que comete la gente (anclas, encuadre) o son errores propios de la máquina (cálculo, contradicción)? Solo los primeros sirven para simular al cliente. Y preguntar varias veces lo mismo: una sola respuesta de un modelo es una muestra de uno.
- **Fuente:** F-574 (🟢A según el ledger; 7 modelos de 2023, 12 tareas, 10 repeticiones)
- **Leído a fondo:** 2026-11-19 (`WebSearch`; resumen, nota de UCL y coberturas; el PDF de UCL Discovery no abre desde la sesión; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a las entradas 291 (los sesgos de un modelo caducan con la versión), 294 (el puntaje no dice el mecanismo) y 300 (un modelo tiene sesgos humanos de decisión): las tres juntas dicen que el parecido existe pero es parcial y cambia con el modelo. Apoya la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos) sin subirla, porque los modelos son de 2023.

### 312. Un proyecto que replica diez efectos y confirma pocos enseña dos cosas: cuál efecto sobrevive y que el ruido de la muestra importó menos de lo que se temía
F-704 (Ebersole y otros, *Journal of Experimental Social Psychology* 67, 2016, pp. 68-82; arbitrado). Many Labs 3 replicó 10 efectos conocidos en 20 grupos universitarios (2.696 personas) y una muestra en línea (737). La pregunta era si la calidad de los participantes cae a lo largo del semestre, porque los estudiantes que se apuntan tarde serían menos atentos. Hubo cambios pequeños en indicadores de calidad de datos, en la proporción por sexo y en algunos rasgos (responsabilidad, ánimo, estrés). Los efectos experimentales casi no cambiaron con la fecha. Pero solo una parte de los diez efectos se replicó en la muestra total: una reseña habla de tres, y uno era el efecto Stroop, que funciona como control. La heurística de disponibilidad se replicó con un efecto bastante menor que el original. Ninguna de las tres interacciones entre un tratamiento y un rasgo personal se replicó, según esa misma reseña. Un reanálisis posterior (Vadillo y otros) usó estos datos para buscar agotamiento del ego y no lo encontró. Leí resúmenes, fichas y una reseña abierta; el PDF no abre desde la sesión.
**Heurística:** antes de culpar a la muestra («los clientes de fin de mes son de peor calidad»), verificar si el efecto existe. Muchas veces el problema no es quién respondió, sino que el efecto era débil. Y desconfiar de las interacciones del tipo «funciona solo en personas con el rasgo X»: son las primeras que se caen al replicar. Para segmentar en seguros, una interacción de laboratorio no basta; pedir que se repita en la propia cartera.
- **Fuente:** F-704 (🟢A según el ledger; replicación multilaboratorio preregistrada)
- **Leído a fondo:** 2026-11-19 (`WebSearch`; resúmenes, fichas y una reseña abierta; el conteo de «tres réplicas exitosas» y el de interacciones vienen de esa reseña, no del texto; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a las entradas 288 (el peso del objeto no sube la importancia; el dato viene de este mismo proyecto) y 298 (un efecto robusto en el promedio no sirve para clasificar personas). Apoya la tesis 19 (perfilar por motivación) como advertencia: si la segmentación se apoya en interacciones rasgo-tratamiento, probarlas en casa. El paso a seguros es instinto mío.

### 313. Darle al cliente un avance regalado acelera la meta, pero solo si el avance se siente real y la distancia se mide en proporción
F-1067 (Kivetz, Urminsky y Zheng, *Journal of Marketing Research* 43(1), 2006, pp. 39-58; arbitrado). Retomaron una idea de Hull (1934): el esfuerzo crece a medida que se acerca la recompensa. En una cafetería universitaria con tarjeta de sellos, los clientes compraron más seguido a medida que se acercaban al café gratis. Una tarjeta de 12 sellos con 2 ya regalados se completó más rápido que una de 10 sellos vacía, aunque ambas pedían 10 compras. Los autores explican el efecto con un modelo simple: el esfuerzo depende de la proporción de la distancia que falta, no de la distancia absoluta. Experimentos de proceso descartaron explicaciones rivales, como el costo hundido. Quien más acelera hacia la meta también vuelve antes al programa después de canjear. Leí la ficha de la universidad y resúmenes secundarios; no vi las cifras exactas del texto.
**Heurística:** en cualquier proceso con pasos (afiliación, carga de documentos, programa de puntos, pago de primas para un beneficio), mostrar el avance como proporción y arrancar con algo ya hecho. Sale casi gratis. Pero el efecto tiene dos límites. Primero, mueve la conducta mientras dura la meta; después del canje el ritmo cae y hay que reabrir otra meta. Segundo, el avance regalado debe ser creíble: si el cliente lo percibe como truco, se convierte en el tipo de patrón engañoso que ya se fiscaliza.
- **Fuente:** F-1067 (🟢A según el ledger; experimentos de campo y de laboratorio)
- **Leído a fondo:** 2026-11-20 (`WebSearch`; ficha de Columbia Business School y resúmenes; los números del texto no los verifiqué; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 28 (lo que mueve la compra es el programa bien diseñado, no el juego): el gradiente de meta es diseño de programa, no gamificación. Suma a la entrada 255 (lo que gana un programa se erosiona en 6-9 meses) y a la 308 (el programa compra conducta, no cariño). El paso a seguros es instinto mío.

### 314. Lo que el cliente ve seguido le cae mejor, sobre todo si no lo nota: la repetición construye preferencia, no comprensión
F-719 (Zajonc, *Journal of Personality and Social Psychology* 9(2, parte 2), 1968, pp. 1-27; monografía arbitrada). Zajonc reunió cuatro tipos de evidencia: las palabras más frecuentes en el idioma se califican como más positivas, y en experimentos con palabras sin sentido y caracteres parecidos al chino, lo que se mostró más veces gustó más. Un meta-análisis posterior (Bornstein, 1989, 208 experimentos; lo vi citado, no está en el ledger) estimó un efecto moderado (r ≈ 0,26), más fuerte cuando el estímulo es desconocido y se muestra brevemente. Leí resúmenes y secundarias; no tuve el texto de la monografía.
**Heurística:** la exposición repetida a una marca sube la simpatía, pero no explica nada. Sirve para que el cliente se sienta cómodo con un nombre, no para que entienda el coaseguro ni confíe en el pago del siniestro. En seguros, la desconfianza nace de falta de información; más avisos no la cierran. Y el efecto se apaga con estímulos ya conocidos: repetir un mensaje que el cliente ya vio muchas veces puede cansar en vez de sumar.
- **Fuente:** F-719 (🟢A según el ledger; monografía fundacional)
- **Leído a fondo:** 2026-11-20 (`WebSearch`; resúmenes, enciclopedias y el dato del meta-análisis de Bornstein por fuentes secundarias; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza la tesis 1 (explicar mejor convierte poco): repetir tampoco convierte, solo familiariza. Suma a la entrada 37 (la desconfianza a veces es vacío de información, no veredicto). El paso a seguros es instinto mío.

### 315. Cuando la gente no cree el escenario, obedece más: una prueba que el cliente siente simulada exagera su disposición a hacer lo que se le pide
F-656 (Perry, Brannigan, Wanner y Stam, *Social Psychology Quarterly* 83(1), 2020, pp. 88-106; arbitrado). Reanalizaron un estudio inédito de Taketo Murata, asistente de Milgram, sobre 23 variantes del experimento. En 18 de las 23, quienes creían de verdad que causaban dolor dieron descargas más bajas que quienes dudaban. El escepticismo infló la obediencia medida. Los autores también ponen en duda los cuestionarios de credibilidad de Milgram. Hay una réplica crítica («True believers?») que sostiene que la hipótesis de la incredulidad no se aplica en general. Leí resúmenes, la ficha de la revista y prensa; no tuve el texto completo.
**Heurística:** en una prueba de concepto, un piloto o una simulación, el cliente que no se cree el escenario hace lo que se le pide con menos costo personal. Eso infla la aceptación. Una prueba de mensaje en la que el usuario sabe que nada está en juego no mide qué pasará cuando pague de verdad. Antes de confiar en una tasa de aceptación de laboratorio, preguntar cuánto creyó el participante que la consecuencia era real, y medirlo.
- **Fuente:** F-656 (🟢A según el ledger; reanálisis arbitrado de datos de archivo, con réplica crítica publicada)
- **Leído a fondo:** 2026-11-20 (`WebSearch`; resúmenes, ficha y nota de prensa de PsyPost; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a las entradas 254 y 303 (Milgram: identificación con la causa; el primer «no» de la víctima es el quiebre) y a la 299 (un efecto que solo aparece cuando nadie mira no sirve para un producto que se mide). Toca la tesis 27 (muestras sintéticas): un encuestado que nada arriesga, humano o sintético, sobreestima la aceptación. El paso a seguros es instinto mío.

### 316. Bajar a un cliente de nivel cuesta más lealtad de la que gana subirlo: diseñar los niveles pensando primero en la salida
F-1077 (Wagner, Hennig-Thurau y Rudolph, *Journal of Marketing* 73(3), 2009, pp. 69-85; arbitrado). Los autores parten de la aversión a la pérdida y de la teoría de las emociones. Sostienen que el efecto de cambiar el estatus de un cliente es asimétrico: perder un nivel y sus beneficios exclusivos baja la intención de lealtad más de lo que la sube ganar un nivel equivalente. Lo prueban con un experimento de escenarios, un segundo experimento y un estudio de campo con datos de ventas de una empresa (el sector no está confirmado), y conectan el hallazgo con el valor del cliente para la empresa. Trabajos posteriores en aerolíneas y restaurantes reportan el mismo patrón. Leí resúmenes, catálogos y citas; no tuve el texto completo ni los tamaños de efecto.
**Heurística:** un programa por niveles crea una promesa que después se puede romper. Antes de lanzar niveles (cliente oro, plata, bronce; beneficios por antigüedad; descuentos por buen historial), diseñar la salida: qué pasa cuando el cliente deja de calificar, con qué aviso, con qué período de gracia y qué conserva. Si no hay respuesta, el programa compra lealtad en la subida y la devuelve con intereses en la bajada. En seguros esto aplica también a los descuentos por conducta (telemática, bienestar): retirar un descuento ya ganado se vive como pérdida, no como vuelta al precio normal.
- **Fuente:** F-1077 (🟢A según el ledger; estudio de campo más dos experimentos)
- **Leído a fondo:** 2026-11-21 (`WebSearch`; resúmenes, catálogos de biblioteca y estudios que lo citan; sin texto completo ni cifras; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 28 (lo que mueve la compra es el programa bien diseñado, no el juego) y suma a las entradas 255 (lo que gana un programa se erosiona en 6-9 meses) y 308 (el programa compra conducta, no cariño). Toca la tesis 7 (telemática con techo de confianza): el descuento que se puede perder es un riesgo de diseño. El paso a seguros es instinto mío.

### 317. Un mensaje push que sube el gasto puede estar subiendo más el canje: medir el costo del premio junto con la venta
F-1072 (Bies, Bronnenberg y Gijsbrechts, *International Journal of Research in Marketing* 38(4), 2021, pp. 877-899; arbitrado). Experimento de campo en otoño de 2016 con un programa de sellos de una cadena de supermercados: 46.504 participantes, 11.895 tiendas. A un grupo de control elegido al azar se le dejaron de enviar mensajes desde la semana 3. Los mensajes subieron el gasto frente al control, y subieron todavía más el canje de sellos. Los mensajes tempranos movieron más el gasto total; los tardíos, más el canje. El efecto fue mayor en quien ya gastaba mucho antes del programa. Los datos no son públicos por un acuerdo de confidencialidad con la empresa. Leí el resumen oficial y los catálogos; no tuve el texto completo.
**Heurística:** un recordatorio al cliente tiene dos efectos y solo uno es ingreso. Si se mide solo la venta, el mensaje parece rentable; si se mide también el costo del premio que se canjeó, el saldo puede ser menor. Y el efecto se concentra en el cliente que ya compraba: el mensaje acelera a los buenos, no recluta a los tibios. Antes de escalar una campaña de recordatorios, medir venta incremental neta del costo del beneficio, por segmento, y elegir el momento: temprano para vender, tarde solo si se quiere liquidar puntos.
- **Fuente:** F-1072 (🟢A según el ledger; experimento de campo aleatorizado de gran escala)
- **Leído a fondo:** 2026-11-21 (`WebSearch`; resumen oficial, Tilburg University, EconPapers y ficha de datos de replicación; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a las entradas 255 (los mejores clientes se afilian primero) y 310 a 315 sobre medir lo que de verdad se mueve. Apoya la tesis 28. Toca la tesis 23 (empujar al canal más barato): un empujón que mueve volumen debe medirse por su costo neto. El paso a seguros es instinto mío.

### 318. Un efecto que salió en la revista más prestigiosa y en la prensa no es por eso más sólido: la fama mide novedad, no solidez
F-710 (Zhong y Liljenquist, *Science* 313(5792), 2006, pp. 1451-1452; arbitrado). Cuatro estudios breves con estudiantes, de unas 30 a 60 personas cada uno. Quien recordaba una falta propia completaba más palabras relacionadas con limpieza, valoraba más productos de limpieza y elegía más una toallita antiséptica que un lápiz como regalo (las cifras exactas varían según la reseña y no las verifiqué). En el último estudio, quienes se limpiaron las manos se ofrecieron menos como voluntarios para ayudar, como si la culpa ya estuviera saldada. El estudio tuvo amplia cobertura (CBS, *Scientific American*, *National Geographic*). Las réplicas directas posteriores, con muestras varias veces mayores, no encontraron el efecto (entrada 193). Leí reseñas, notas de prensa y el resumen; no tuve el artículo.
**Heurística:** cuando un proveedor, un consultor o un deck cita «un estudio publicado en *Science*» para justificar un mensaje o un rediseño, la pregunta útil no es dónde salió sino cuántas personas tenía y quién lo repitió. Un hallazgo sorprendente con muestras chicas tiene alta probabilidad de ser ruido, y la sorpresa es justo lo que lo lleva a la revista y a la prensa. La réplica nula casi nunca tiene la misma difusión. Pedir siempre el tamaño de muestra y la réplica antes que el nombre de la revista.
- **Fuente:** F-710 (🟢A según el ledger; experimentos arbitrados con muestras pequeñas, luego no replicados)
- **Leído a fondo:** 2026-11-21 (`WebSearch`; resumen, reseñas de BPS, *Scientific American* y prensa; los porcentajes del estudio de la toallita difieren entre reseñas; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 193 (la réplica directa con más poder pesa más que el original pequeño) desde otro ángulo: no el nulo en sí, sino por qué el original llegó tan lejos. Suma a la entrada 203 (muestras pequeñas, un solo laboratorio y medidas blandas). Apoya la tesis 6 (testear en la propia población). El paso a seguros es instinto mío.

### 319. Un modelo de lenguaje más racional que las personas es un mal espejo del cliente: la coherencia no es fidelidad
F-571 (Chen, Liu, Shan y Zhong, *PNAS* 120(51), e2316205120, 2023; arbitrado). Le dieron a GPT-3.5 Turbo el mismo test que a personas: repartir 100 puntos entre dos bienes con precios distintos, en cuatro terrenos (riesgo, tiempo, reparto con otros y comida). Midieron cuán coherente es cada elección con maximizar una preferencia estable (índice CCEI, donde 1 es coherencia perfecta). GPT sacó entre 0,997 y 0,999; las personas del experimento paralelo, entre 0,963 y 0,985. El resultado no cambió con la temperatura ni con el perfil demográfico que se le pidió imitar. Pero la coherencia cayó con fuerza al describir el precio de otra forma o al pasar a una elección entre opciones fijas. Los propios autores advierten que un puntaje alto no prueba que el modelo decida bien. Leí el resumen, la columna de VoxEU y fichas; no tuve el texto completo.
**Heurística:** cuando un modelo responde «mejor» que la gente, desconfiar antes de celebrar. Si el objetivo es imitar al cliente, la coherencia perfecta es un defecto: borra la heterogeneidad y los errores que un producto de seguros tiene que absorber. Y la misma máquina se vuelve incoherente si cambia la forma de decir el precio. Antes de usar un modelo para ensayar demanda, probarlo con el encuadre real del producto (prima mensual en soles, menú de planes cerrados), no con el formato limpio del laboratorio.
- **Fuente:** F-571 (🟢A según el ledger; experimento arbitrado con un solo modelo, GPT-3.5 Turbo)
- **Leído a fondo:** 2026-11-22 (`WebSearch`; resumen en ADS, PMC y arXiv, columna VoxEU/IEA; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma un mecanismo a la tesis 27 (las muestras sintéticas ordenan hipótesis, no estiman efectos): el modelo falla por exceso de coherencia, no solo por sesgo. Complementa las entradas 291 (los sesgos caducan con la versión), 300 (el modelo tiene sesgos humanos) y 311 (se equivoca distinto que una persona). Que la tensión entre «más racional» y «con sesgos humanos» dependa de la tarea es inferencia mía.

### 320. Si bajar el precio no masifica un seguro, el freno es la confianza y la liquidez: pagarle al intermediario confiable rinde más que subsidiar la prima
F-799 (Cole, Giné, Tobacman, Topalova, Townsend y Vickery, *American Economic Journal: Applied Economics* 5(1), 2013, pp. 104-135; arbitrado). Serie de experimentos de campo aleatorizados en la India rural con un seguro de lluvia. El 89% de los hogares dijo que la sequía era su riesgo principal. Aun así, solo entre 5% y 10% compró. La demanda fue cerca de 36% mayor cuando la póliza la ofrecía alguien de confianza para el hogar. La mayoría de quienes no compraron dijo que no tenía dinero en ese momento, y casi todos los compradores llevaron una sola unidad. Una educación financiera modesta movió la decisión de participar. Leí resúmenes, el reporte del Fed de Nueva York y una ficha de J-PAL; no verifiqué las elasticidades de precio exactas.
**Heurística:** cuando el riesgo es evidente para el cliente y aun así no compra, el problema no es que no entienda el peligro ni, solo, el precio. Primero preguntar quién ofrece el producto y cuándo se cobra. Un peso invertido en el canal confiable (agente local, cooperativa, empleador) y en cobrar cuando entra el dinero suele rendir más que uno invertido en bajar la prima.
- **Fuente:** F-799 (🟢A según el ledger; experimentos de campo aleatorizados, arbitrados)
- **Leído a fondo:** 2026-11-22 (`WebSearch`; resumen en NY Fed, Harvard DASH, CORE y J-PAL; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 26 (ante El Niño, el seguro indexado no escala vendido directo y se cubre por canal B2B2C) y la tesis 16 (el asesor se redistribuye, no desaparece). Complementa la entrada 282 (el seguro indexado vende poco sin subsidio). La traducción a la brecha sísmica peruana (tesis 4) es instinto mío.

### 321. El mismo seguro protege cosas distintas según el bolsillo: el pobre salva la comida, el menos pobre salva el patrimonio
F-792 (Janzen y Carter, *American Journal of Agricultural Economics* 101(3), 2019, pp. 651-671; arbitrado; antes NBER w19702). Estudiaron un pago del seguro indexado de ganado en el norte de Kenia tras la sequía de 2011. Los hogares con más animales, que suelen vender ganado para seguir comiendo, dejaron casi por completo de vender activos si estaban asegurados (la versión de 2018 reporta 96 puntos porcentuales menos). Los más pobres, que suelen recortar comidas para no quedarse sin animales, redujeron mucho ese recorte (49 puntos menos). Las magnitudes cambiaron entre borradores: la venta de ganado pasó de 36 a 61 y luego a 96 puntos, y el efecto en comidas no fue significativo en una revisión intermedia. La dirección se mantuvo. Leí los resúmenes de las versiones NBER y fichas; no tuve el artículo publicado.
**Heurística:** el valor de un seguro para el cliente es lo que evita sacrificar, y eso depende de su patrimonio. Al hogar pobre se le vende «no dejar de comer ni sacar a los hijos del colegio»; al de ingreso medio, «no vender el carro ni el taller». Mismo producto, dos promesas. Segundo aprendizaje: no citar la cifra de un documento de trabajo; las magnitudes se mueven mucho hasta la versión publicada.
- **Fuente:** F-792 (🟢A según el ledger; evaluación de impacto arbitrada; las cifras citadas son del borrador NBER de 2018)
- **Leído a fondo:** 2026-11-22 (`WebSearch`; resúmenes NBER w19702 rev0, rev1 y 2018, ficha IDEAS; lectura débil, declarada)
- **Conexión razonada, no forzada:** precisa la tesis 26 (la liquidez del hogar es el hueco ante El Niño): según la riqueza, el hueco es comida o patrimonio. Refuerza la tesis 19 (perfilar por lo que se protege, no por demografía). Complementa la entrada 296 (el costo de salud de El Niño se mide por día y por grado). El paso a seguros urbanos peruanos es instinto mío.

### 322. Un panel online ya no prueba que respondió una persona: si el agente de IA aprueba el 99,8% de los controles de atención, el control dejó de filtrar
F-598 (Westwood, *PNAS* 122(47), 2025, e2518075122; arbitrado). El autor construyó un encuestado sintético autónomo que mantiene un perfil demográfico coherente y recuerda sus respuestas previas. Aprobó el 99,8% de 6.000 pruebas de atención y superó acertijos lógicos y preguntas diseñadas para delatar a una máquina. Funciona con modelos comerciales y abiertos; la prueba principal usó o4-mini. Leí el resumen, la nota de prensa y dos comentarios críticos. Esos comentarios dicen que el estudio prueba que se puede hacer, no que ya ocurra a gran escala, y que el fraude humano en paneles sigue siendo el problema mayor.
**Heurística:** antes de usar una encuesta online para decidir, preguntar cómo se verificó que respondió una persona. Los controles de atención clásicos ya no bastan. La defensa es de diseño de muestra: panel propio con identidad verificada, contacto por un canal que ya conoce al cliente (póliza, siniestro), o comparar contra conducta real. Un resultado de encuesta abierta que contradice la conducta observada se mira con sospecha antes de mover el producto.
- **Fuente:** F-598 (🟢A según el ledger; estudio de factibilidad arbitrado, sin medición de prevalencia)
- **Leído a fondo:** 2026-11-23 (`WebSearch`; resumen, nota de EurekAlert, comentarios en Research Live y APS Observer; lectura débil, declarada)
- **Conexión razonada, no forzada:** toca la tesis 27 por el otro lado: si el dato humano de calibración puede venir contaminado por agentes, `lapuerta` debe calibrarse con microdato oficial (ENAHO) o con conducta propia de RIMAC, no con paneles abiertos. Cuánto pesa este riesgo en paneles peruanos es instinto mío; no hay dato en el ledger.

### 323. La obediencia promedio de Milgram fue 43,6%, no 65%: la cifra famosa es la de una sola condición, y la situación movió el resultado
F-653 (Haslam, Loughnan y Perry, *PLoS ONE* 9(4), 2014, e93927; arbitrado). Juntaron 21 condiciones de los experimentos de Milgram con datos completos (740 personas). En promedio, 43,6% llegó a los 450 voltios. Ocho rasgos de la situación movieron ese número: cuán directivo, legítimo y coherente fue el experimentador, si hubo presión de grupo para desobedecer, y cuán cerca, directa e íntima era la relación con la víctima. Leí el resumen y el texto de PMC; no vi los coeficientes de cada factor.
**Heurística:** una cifra icónica suele ser la de la mejor condición de un estudio, no su promedio. Antes de citarla, buscar el rango entre condiciones; ese rango dice qué palancas de la situación importan. En negocio, eso enseña que la conducta del cliente o del asesor se mueve más por cómo está montada la situación (quién pide, con qué legitimidad, si hay otros que se niegan) que por su carácter.
- **Fuente:** F-653 (🟢A según el ledger; síntesis cuantitativa arbitrada)
- **Leído a fondo:** 2026-11-23 (`WebSearch`; resumen, PMC, ficha de la Universidad de Melbourne; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa las entradas 249, 254, 303 y 315 sobre Milgram. Apoya la tesis 6 (no copiar el tamaño de efecto de un paper). Que la presión de grupo para desobedecer sea útil en ventas (un cliente que ve a otros rechazar un producto mal vendido) es instinto mío.

### 324. Que un modelo resuelva una prueba de «leer la mente» no prueba que entienda al cliente: una variación mínima del caso puede tumbarlo
F-575 (Kosinski, *PNAS* 121(45), 2024, e2405460121; arbitrado). Once modelos de lenguaje respondieron 40 tareas de falsa creencia, la prueba clásica de si alguien entiende que otro cree algo falso. Cada tarea traía controles: versiones con creencia verdadera y versiones invertidas. El mejor modelo (GPT-4) resolvió cerca del 75%, comparable a un niño de seis años; la cifra la confirmé en el preprint, no en la versión de la revista. Ullman (2023) mostró que pequeños cambios al caso hacen fallar a modelos que pasaban el original. Kosinski responde que esas críticas usan pocos ejemplos. Un estudio de 2025 atribuye parte de esos fallos a errores de comprensión del mundo, no de las creencias.
**Heurística:** cuando un agente conversacional «parece entender» qué cree o teme el cliente, probarlo con casos reformulados del mismo problema, no solo con el guion de prueba. Si la tasa de acierto cae al reformular, el agente reconoce el patrón; no entiende la situación. Esa caída, no el acierto en el caso estándar, es la cifra que decide si el agente puede atender un reclamo sin supervisión.
- **Fuente:** F-575 (🟢A según el ledger; estudio arbitrado con controles; la crítica de Ullman no está en el ledger)
- **Leído a fondo:** 2026-11-23 (`WebSearch`; PubMed, preprint en arXiv, revisiones sistemáticas en arXiv y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** confirma la entrada 276 (el modelo falla con variaciones mínimas) y la 297 (cambiar la instrucción para ver si imita o recuerda). Toca la tesis 10 (no sobreclamar precisión sin validación). La conexión con reclamos de RIMAC es instinto mío.

### 325. Una compresa caliente no vuelve más generosa a la gente: tres laboratorios con 861 personas no hallaron el efecto, y salió al revés
F-694 (Lynott, Corker, Wortman, Connell, Donnellan, Lucas y O'Brien, *Social Psychology* 45(3), 2014, pp. 216-222; réplica directa registrada). Repitieron el estudio 2 de Williams y Bargh (2008): sostener una compresa caliente o fría y luego elegir una recompensa para un amigo o para uno mismo. Ninguno de los tres laboratorios encontró el efecto, tampoco al juntar los datos (N = 861). La dirección observada fue la contraria a la predicha. Williams respondió que la réplica estuvo bien hecha y pidió no descartar el efecto por una sola réplica frente a varias réplicas conceptuales. Un estudio posterior en la misma revista (Chabris y otros, 2019) halló más evidencia a favor de que no hay efecto. Leí el resumen, el repositorio de Lancaster y el intercambio de comentarios; no vi las tablas por laboratorio.
**Heurística:** cuando el defensor de un efecto responde a una réplica fallida con «hay varias réplicas conceptuales», preguntar cuántas réplicas *directas* y preregistradas lo confirman. Las conceptuales cambian el método cada vez y no se suman como evidencia del mismo efecto. En negocio: el café caliente en la oficina, la sala acogedora o el tono «cálido» del espacio no compran confianza ni generosidad del cliente. Si se invierte en ambiente, se justifica por comodidad, no por persuasión.
- **Fuente:** F-694 (🟢A según el ledger; réplica directa registrada en tres laboratorios)
- **Leído a fondo:** 2026-11-24 (`WebSearch`; resumen en Hogrefe, Lancaster eprints, comentario de Williams y respuesta; lectura débil, declarada)
- **Conexión razonada, no forzada:** confirma la entrada 203 (el priming de la taza caliente no se replica) y la 288 (el portapapeles pesado tampoco). Apoya la entrada 306 (cognición encarnada son seis tesis con respaldo desigual) y la tesis 6 (no copiar el efecto de un paper). Aplicarlo al diseño de agencias y oficinas de RIMAC es instinto mío.

### 326. La aversión a la pérdida existe, pero se achica con el conocimiento: pesa más en el cliente novato y en el mayor
F-724 (Mrkva, Johnson, Gächter y Herrmann, *Journal of Consumer Psychology* 30(3), 2020, pp. 407-428; arbitrado). Cinco muestras con 17.720 personas. La aversión a la pérdida apareció en todos los niveles de conocimiento y experiencia, pero fue menor en quien sabía más del dominio, tenía más experiencia o más educación, y mayor en los consumidores de más edad. En 360 compradores recientes de autos en Austria, Alemania y Suiza, quien sabía más de un atributo (por ejemplo, consumo de combustible) era menos averso a perder en ese atributo, pero no en otros (comodidad). Los autores rechazan que la aversión a la pérdida sea una falacia o se explique solo por el sesgo de statu quo, la aversión al riesgo o las muestras de estudiantes. Leí el resumen, la nota de prensa de Columbia y la ficha de Bath; no vi los coeficientes.
**Heurística:** la aversión a la pérdida no es una constante del cliente, es una constante del cliente *que no sabe*. Encuadrar en pérdidas («lo que te puede pasar si no te aseguras») rinde más con el primerizo y con el mayor, y menos con el cliente experto en ese atributo. El efecto es por atributo, no por persona: un cliente que domina el precio puede seguir siendo muy averso a perder en cobertura. Segmentar el mensaje por lo que el cliente ya conoce, atributo por atributo.
- **Fuente:** F-724 (🟢A según el ledger; cinco muestras arbitradas, una de compradores reales)
- **Leído a fondo:** 2026-11-24 (`WebSearch`; resumen oficial, preprint en Nottingham, nota de Columbia Business School; lectura débil, declarada)
- **Conexión razonada, no forzada:** tensiona la entrada 274 (parte de lo que se leía como miedo a perder es inercia). Las dos fuentes están en disputa y la respuesta honesta es la de la entrada 269: diseñar algo que funcione gane quien gane. Toca la tesis 14 (miopía y narrow framing): el encuadre en pérdidas sirve sobre todo al segmento con baja educación financiera, que en Perú es la mayoría. Esa extensión al mercado peruano es instinto mío; el estudio es europeo y de autos.

### 327. El cliente juzga una espera contra las esperas que ya vivió: un trámite rápido entre trámites lentos se recuerda más lento de lo que fue
F-666 (Jazayeri y Shadlen, *Nature Neuroscience* 13(8), 2010, pp. 1020-1026; arbitrado). Las personas reprodujeron intervalos de tiempo cortos tomados de tres distribuciones distintas. Sus estimaciones se desviaron hacia el promedio de la distribución que venían viendo: sobrestimaron los intervalos cortos y subestimaron los largos. El sesgo cambió según el contexto, señal de que aprendieron la distribución. El patrón coincide con un observador bayesiano que combina la medición con lo que espera y minimiza el error cuadrático. El sesgo crece con la duración porque medir intervalos largos es más ruidoso, y esa desviación reduce el error total. Leí el resumen y fragmentos de PMC; no revisé la comparación de modelos.
**Heurística:** la duración percibida de un proceso no depende solo de cuánto duró, sino de qué otras esperas tiene el cliente como referencia. Acortar un trámite aislado rinde menos de lo esperado si el resto del recorrido sigue lento, porque el recuerdo se acerca al promedio. Y al revés: un retraso puntual dentro de un servicio consistentemente ágil se recuerda más corto. Medir y comunicar la consistencia del servicio, no solo el récord del caso más rápido.
- **Fuente:** F-666 (🟢A según el ledger; experimento psicofísico arbitrado con modelos de observador)
- **Leído a fondo:** 2026-11-24 (`WebSearch`; resumen, PMC2916084 y comentarios secundarios; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza la entrada 283: parte de esa tendencia al promedio es un artefacto del orden aleatorio en laboratorio, así que el tamaño no se traslada tal cual al cliente. Complementa la entrada 301 (se recuerda el pico y el final) y la 307 (el efecto vive en milisegundos; no estirarlo a procesos de días). Pasar de intervalos de un segundo a trámites de siniestro de semanas es instinto mío, no dato.

### 328. Un pago chico puede hacer que la persona crea en lo que hizo; uno grande compra la conducta y le quita la razón para creerla, aunque el clásico que lo funda es frágil
F-662 (Festinger y Carlsmith, *Journal of Abnormal and Social Psychology* 58(2), 1959, pp. 203-210; arbitrado). 71 estudiantes varones de Stanford hicieron una tarea aburrida y luego se les pagó US$1 o US$20 por decirle al siguiente participante que era entretenida; un grupo control no mintió. Después, quienes recibieron US$1 calificaron la tarea como más agradable (+1,35 en una escala de −5 a +5) que el control (−0,45) y que quienes recibieron US$20. La explicación de los autores: US$20 era justificación suficiente para mentir, US$1 no, y la incomodidad se resolvió cambiando la opinión. Dos alertas. Primera: no todos dijeron la mentira y hubo exclusiones tras el tratamiento; con unos 20 por condición, eso puede mover el resultado. Segunda: un texto docente da −0,50 para el grupo de US$20 y mi recuerdo del artículo da −0,05; no pude abrir el original para resolverlo. Leí resúmenes y textos docentes; el artículo no cargó.
**Heurística:** cuando se quiere que alguien adopte una conducta por convicción (el asesor que recomienda un producto, el cliente que se cuida), el incentivo más grande no es el mejor: compra la conducta y le da al otro una explicación externa («lo hago por el bono»). Usar el incentivo mínimo que logre el primer paso. Pero el mecanismo (cambiar de opinión para ser coherente con lo que se hizo) tiene base débil hoy: un estudio con 39 laboratorios no replicó su predicción central. Tratarlo como hipótesis que se prueba en piloto, no como ley.
- **Fuente:** F-662 (🟢A según el ledger; experimento de laboratorio arbitrado de 1959, con muestras chicas y exclusiones posteriores al tratamiento)
- **Leído a fondo:** 2026-11-25 (`WebSearch`; textos docentes, capítulo de FORRT y nota del repositorio de York; el original no cargó; lectura débil, declarada)
- **Conexión razonada, no forzada:** complementa la entrada 6 (el incentivo puede debilitar a quien ya tenía motivación propia) y la 35 (sin plan de mantenimiento, el efecto del incentivo se apaga). Queda en tensión con la entrada 268 (la disonancia no replicó en 39 laboratorios). Aplicarlo a los bonos de la fuerza de venta de RIMAC es instinto mío.

### 329. La IA generativa acelera las tareas cerradas, y la mayoría pega el primer borrador sin editar: el ahorro se mide en tareas con el contexto real del negocio
F-581 (Noy y Zhang, *Science* 381(6654), 2023, pp. 187-192; arbitrado; antes documento de trabajo del MIT). Profesionales con estudios superiores (redactores, consultores, analistas de datos, recursos humanos) hicieron tareas de escritura propias de su oficio, con bonos altos por calidad. A la mitad se le dio ChatGPT. La versión publicada reporta 40% menos tiempo y 18% más calidad. El documento de trabajo da el detalle: el tiempo bajó unos 10 minutos sobre 27 del control y la nota subió 0,45 desviaciones estándar. Quienes habían rendido peor al inicio ganaron más, y la desigualdad entre trabajadores se achicó. El dato que cambia la lectura: 68% de los tratados entregó el texto inicial de ChatGPT sin editarlo; la herramienta sustituyó esfuerzo más de lo que complementó la habilidad. El tiempo se movió del borrador a la edición. La satisfacción con la tarea subió 0,40 desviaciones estándar. Dos semanas después, 33% de los tratados usaba ChatGPT en su trabajo, contra 18% del control; quien no lo usaba decía que le faltaba conocimiento del contexto. Los autores reconocen el límite: tareas chicas y cerradas, sin el contexto propio del puesto. Leí el texto del documento de trabajo y la nota del MIT; no confirmé el tamaño exacto de la muestra (el ledger dice 453; la nota dice «más de 400»).
**Heurística:** antes de proyectar el ahorro de una herramienta de IA para un equipo, preguntar qué parte de la tarea es contexto (la póliza, el historial del cliente, la regulación). El 40% vale para tareas autocontenidas. Si la gente pega el primer borrador sin editar, la calidad sube solo si el borrador ya es bueno; en seguros, un texto bien escrito con una cobertura equivocada es un riesgo, no una mejora. Medir el piloto con tareas reales y revisar el contenido, no solo la redacción. Y contar con que la adopción será fácil: a la gente le gusta usarla.
- **Fuente:** F-581 (🟢A según el ledger; ensayo aleatorizado preregistrado y arbitrado)
- **Leído a fondo:** 2026-11-25 (`WebSearch` y `WebFetch`; texto del documento de trabajo del MIT, nota de prensa del MIT y reseñas; lectura media, declarada)
- **Conexión razonada, no forzada:** confirma la entrada 241 (la IA sube más al novato que al experto) y la 204 (la IA ayuda dentro de su frontera y daña fuera). Toca la tesis 10 (no sobreclamar precisión sin validación): el 68% sin edición es el número que obliga a revisar. Trasladarlo a siniestros y atención de RIMAC es instinto mío.

### 330. Los principios de agrupamiento visual son fenómenos sólidos con explicaciones viejas que fallaron: diseñar con el fenómeno, no vender la teoría
F-681 (Wagemans, Elder, Kubovy, Palmer, Peterson, Singh y von der Heydt, *Psychological Bulletin* 138(6), 2012, pp. 1172-1217; revisión arbitrada). Revisan cien años de investigación sobre cómo el ojo agrupa elementos (cercanía, semejanza, destino común, buena continuación, cierre, simetría) y cómo separa la figura del fondo. Suman principios nuevos con evidencia: región común (elementos dentro del mismo recuadro), conexión entre elementos y sincronía. Muestran que la separación figura-fondo depende también de la experiencia previa y de la atención, no solo de la imagen. Concluyen que los fenómenos siguen vigentes, pero que las explicaciones originales de la Gestalt tenían problemas empíricos y conceptuales, y que avanzar exige repensar sus bases. La revisión incluye mediciones cuantitativas de la fuerza del agrupamiento (por ejemplo, la ley de distancia pura de Kubovy y colegas); no pude confirmar en el texto cómo se combinan cercanía y semejanza cuando compiten. Leí el resumen de PubMed y fichas; el texto completo no cargó.
**Heurística:** al diseñar una cotización o un comparador, usar los principios de agrupamiento como reglas confiables: lo que va junto (precio y cobertura de un mismo plan) se pone cerca y en la misma región; lo que se compara se alinea. Pero no justificar el diseño con «la mente busca simplicidad»: esa explicación es la parte que no resistió. Cuando dos principios chocan en la misma pantalla (cerca pero de distinto color), no suponer cuál gana: probarlo con usuarios. Y lo familiar se reconoce primero, así que un formato que el cliente ya conoce del mercado probablemente se lee mejor que uno nuevo.
- **Fuente:** F-681 (🟢A según el ledger; revisión integradora arbitrada, sin datos propios)
- **Leído a fondo:** 2026-11-25 (`WebSearch`; resumen en PubMed, ficha de la Universidad de Arizona y resumen de la segunda parte de la revisión; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 12 (la palanca es estructurar la comparación, no podar opciones) con un mecanismo de percepción. Sigue el patrón de la entrada 306 (la cognición encarnada son seis tesis con respaldo desigual): fenómeno sólido, teoría discutida. Que lo familiar mejore la lectura de una cotización es inferencia mía a partir de lo que la revisión dice sobre experiencia previa.

### 331. Si el mismo efecto aparece, desaparece o se invierte según el rango de opciones que se muestran, el «parámetro» depende del menú; y si la inversión no replica, el menú no lo explica todo
F-725 (Walasek y Stewart, *Journal of Experimental Psychology: General* 144(1), 2015, pp. 7-11; arbitrado, cuatro experimentos). Prueban la teoría de «decisión por muestreo»: valoramos una ganancia o una pérdida comparándola con otras que tenemos en mente. Cambiando el rango de ganancias y pérdidas de las apuestas presentadas, obtuvieron aversión a la pérdida, neutralidad y aversión invertida. Con rangos simétricos, la aversión no apareció. La disputa vino después: André y de Langhe (2021) mostraron que el coeficiente se estimó sobre apuestas distintas en cada condición; estimado sobre las apuestas comunes a todas, la diferencia se esfuma. Los autores aceptaron que la comparación era problemática. Una réplica posterior logró atenuar la aversión, pero no invertirla. Leí el resumen, la ficha de PMC y los resúmenes de la crítica, la respuesta y la réplica; lectura débil.
**Heurística:** antes de usar «la pérdida pesa el doble» para diseñar un mensaje o una tarifa, mirar qué otras cifras ve el cliente al mismo tiempo. El rango de montos de la pantalla (coberturas, deducibles, primas) puede agrandar o achicar el peso de la pérdida. Lo que sí resiste es la atenuación; la inversión no. Jugada: probar el mismo encuadre de pérdida con dos menús de montos distintos en el piloto y no asumir que el coeficiente viaja.
- **Fuente:** F-725 (🟢A según el ledger; experimentos arbitrados, resultado en disputa)
- **Leído a fondo:** 2026-11-26 (`WebSearch`; resumen oficial, ficha PMC, crítica de André y de Langhe, respuesta de los autores y réplica en *Psychonomic Bulletin & Review*; lectura débil, declarada)
- **Conexión razonada, no forzada:** se suma a la 196 (el coeficiente ~2 es punto de partida), la 274 (parte de la aversión es inercia) y la 326 (se achica con el conocimiento). Ya son cuatro lecturas que dicen lo mismo: la aversión a la pérdida existe, pero su tamaño depende del contexto. Que el rango de montos del cotizador mueva el peso de la pérdida es inferencia mía.

### 332. Un programa de lealtad mide siete veces menos efecto cuando se corrige que los leales se afilian solos: el número ingenuo es mayormente selección
F-1069 (Leenheer, van Heerde, Bijmolt y Smidts, *International Journal of Research in Marketing* 24(1), 2007, pp. 31-47; arbitrado; premio a impacto de largo plazo en 2017). Panel representativo de hogares holandeses, con su afiliación a los siete programas de supermercado y su gasto en las 20 cadenas principales. Modelan dos cosas a la vez: quién decide afiliarse (con variables instrumentales) y qué efecto tiene la afiliación en la cuota de gasto. El efecto es positivo, chico y significativo, y siete veces menor que el de un modelo ingenuo que ignora que los clientes leales se afilian para cobrar el beneficio. El modelo corregido predice mucho mejor. Con tantos programas ya en el mercado, un programa nuevo movería poco la cuota de gasto. Leí resúmenes, la nota de prensa y la ficha del repositorio; no el texto completo.
**Heurística:** cuando alguien presente «los afiliados gastan X% más», dividir mentalmente por mucho antes de pagar el programa. La pregunta útil no es cuánto gasta el afiliado, sino cuánto gastaría si no se hubiera afiliado. Y en un mercado donde cada competidor ya tiene su programa, el nuevo programa defiende cuota; no la gana. Para RIMAC: un programa de beneficios para asegurados no se justifica con la renovación de los que se inscriben, porque se inscriben los que ya renovaban.
- **Fuente:** F-1069 (🟢A según el ledger; panel de hogares con variables instrumentales)
- **Leído a fondo:** 2026-11-26 (`WebSearch`; resúmenes de Erasmus y Tilburg, nota de la Universidad de Groningen y documento de trabajo de 2002; lectura débil, declarada)
- **Conexión razonada, no forzada:** confirma la 243 (quien canjea ya era el cliente que gastaba) y la 255 (los mejores se afilian primero), y le da a la tesis 28 su número más duro: la mayor parte del efecto aparente es selección. No sube la confianza de la tesis 28 (sigue sin prueba en Perú), pero refuerza su sentido. Pasarlo a seguros es instinto mío.

### 333. Replicar cien estudios dejó dos predictores baratos de qué efecto resistirá: la fuerza de la evidencia original y qué tan sorprendente era
F-712 (Open Science Collaboration, *Science* 349(6251), 2015, aac4716; 270 autores; arbitrado). Replicaron 100 estudios publicados en 2008 en tres revistas de psicología, con materiales originales y mayor poder. De los originales, 97% era significativo; de las réplicas, 36%. El tamaño de efecto replicado fue en promedio la mitad. La psicología cognitiva replicó cerca del doble que la social, en parte porque partía de efectos más grandes. El éxito de la réplica lo predijo mejor la fuerza de la evidencia original que las credenciales de los equipos; los resultados más débiles o más sorprendentes replicaron menos. No confirmé las cifras por tramo de significancia del original; las fuentes de texto completo no cargaron. Lectura débil.
**Heurística:** antes de apoyar una decisión en un efecto psicológico, hacer dos preguntas baratas: ¿qué tan fuerte era la evidencia original (muestra, margen) y qué tan sorprendente es el resultado? Si es débil y sorprendente, contar con que mida la mitad o cero. Y no juzgar por el prestigio del laboratorio: eso predijo poco. Regla de planificación: tomar el efecto publicado y dividirlo por dos antes de calcular el tamaño de un piloto.
- **Fuente:** F-712 (🟢A según el ledger; proyecto de replicación a gran escala)
- **Leído a fondo:** 2026-11-26 (`WebSearch`; resúmenes en repositorios universitarios, OSF y resúmenes de prensa; lectura débil, declarada; bps.org.uk no está permitido en la red de esta sesión)
- **Conexión razonada, no forzada:** es la base de la 225 y la 277 (la replicabilidad vive en el efecto) y de la 318 (la fama mide novedad, no solidez). Da sustento a la tesis 6 (testear en la propia población, no copiar el tamaño de un paper): dividir por dos es el mínimo prudente.

### 334. Un cliente puede preferir más dolor si termina mejor: el final suave vale, pero el experimento es de manos en agua fría, no de siniestros
F-715 (Kahneman, Fredrickson, Schreiber y Redelmeier, *Psychological Science* 4(6), 1993, pp. 401-405; arbitrado). Cada participante metió una mano 60 segundos en agua a 14 °C. Con la otra mano hizo lo mismo y siguió 30 segundos más mientras el agua subía a 15 °C: seguía doliendo, pero menos. Al elegir qué ensayo repetir, una mayoría significativa eligió el largo, con más dolor total y mejor final; las reseñas hablan de cerca de 70%, cifra que no confirmé en el texto original. Los autores lo leen así: se elige por el recuerdo, y el recuerdo pesa el final y descuida la duración. Un comentarista nota que el agua a 14 °C con una sola mano es tolerable, así que la intensidad fue baja. Leí resúmenes, ficha de la APS y reseñas; lectura débil.
**Heurística:** cuando un proceso tiene un tramo malo inevitable (peritaje, auditoría médica, reclamo), agregar un tramo final menos malo puede mejorar el recuerdo aunque alargue el proceso. Pero no venderlo como «alargar está bien»: el efecto se probó con dolor leve, segundos y personas que elegían repetir. Jugada: probar en el piloto un cierre de siniestro con cierre suave (pago anticipado, llamada de resolución) y medir la intención de renovar, no solo la satisfacción del día.
- **Fuente:** F-715 (🟢A según el ledger; experimento de laboratorio arbitrado y fundacional)
- **Leído a fondo:** 2026-11-27 (`WebSearch`; ficha de la APS, copias del artículo en repositorios universitarios y reseñas; lectura débil, declarada)
- **Conexión razonada, no forzada:** es el origen de la 217 (el recuerdo del dolor sigue al pico y al final) y de la 301 (diseñar el cierre del siniestro). Agrega el límite: la prueba usó dolor leve y breve. Pasarlo a siniestros es instinto mío.

### 335. El Niño no es un shock negativo para todos: la misma anomalía resta en unos países, suma en otros y sube precios en casi todos
F-743 (Cashin, Mohaddes y Raissi, *Journal of International Economics* 106, 2017, pp. 37-54; arbitrado; antes documento de trabajo del FMI WP/15/89). Modelo global de vectores autorregresivos con 21 economías, 1979 a 2013. Ante un Niño, Australia, Chile, India, Indonesia, Japón, Nueva Zelanda y Sudáfrica caen poco y por poco tiempo; Estados Unidos y Europa crecen. En la mayoría sube la inflación de corto plazo porque suben la energía y las materias primas no combustibles. Es el contrapeso de F-742, que encuentra un daño largo en el crecimiento mundial. No encontré la estimación para Perú en los resúmenes. Lectura débil.
**Heurística:** ante un shock climático, no tratar «el impacto» como un número. Preguntar quién pierde, quién gana y por qué canal llega (actividad o precios). Para el hogar, el canal más seguro es la inflación de alimentos y energía, no la caída del PBI. Y si dos estudios serios discrepan en el tamaño (F-742 largo, F-743 breve), planificar con el rango.
- **Fuente:** F-743 (🟢A según el ledger; modelo multipaís arbitrado; resultado para Perú no visto)
- **Leído a fondo:** 2026-11-27 (`WebSearch`; resúmenes del FMI, Cambridge, la Reserva Federal de Dallas y RePEc; lectura débil, declarada)
- **Conexión razonada, no forzada:** respalda la tesis 26 (el hueco está en la liquidez del hogar): si el canal que llega al hogar es el precio, la jugada es cuidar liquidez, no asegurar el PBI. No cambia su confianza. Que la inflación sea el canal principal en Perú es inferencia mía.

### 336. Que los puntos venzan puede subir la compra, pero solo en quien puede comprar más a tiempo: la caducidad empuja al cliente flexible y castiga al resto
F-1074 (Breugelmans y Liu-Thompkins, «The Effect of Loyalty Program Expiration Policy on Consumer Behavior», *Marketing Letters* 28(4), 2017, pp. 537-550; arbitrado). Datos reales de una cadena que pasó de puntos sin vencimiento a vencimiento mensual, más un experimento de laboratorio. Contra lo que se esperaría, la regla más estricta subió las compras, pero solo en clientes con margen para ajustar: los de uso alto y los que compran en varias tiendas. El mecanismo propuesto es la presión de vencimiento: comprar más para llegar al umbral antes de perder lo acumulado. La recomendación de los autores es conocer la base de clientes antes de fijar la regla; en notas posteriores sugieren vencimientos más laxos para los niveles altos. No vi el tamaño del efecto. Lectura débil.
**Heurística:** una regla que presiona (vencimiento, plazo, umbral) solo mueve a quien tiene holgura para responder. En el resto, genera pérdida y enojo. Antes de endurecer una regla, segmentar por capacidad de respuesta, no por valor. En seguros, un beneficio que vence (chequeo anual gratis, descuento por renovar antes) empuja al cliente con tiempo y liquidez, y puede leerse como trampa en el que no la tiene.
- **Fuente:** F-1074 (🟢A según el ledger; datos de campo y experimento, arbitrado)
- **Leído a fondo:** 2026-11-27 (`WebSearch`; ficha de Springer y RePEc, página de la autora y notas de divulgación; lectura débil, declarada)
- **Conexión razonada, no forzada:** se suma a la 316 (bajar de nivel cuesta más de lo que gana subir) y a la 332 (la mayor parte del efecto es selección): el efecto de un programa depende de quién puede responder. Refuerza el sentido de la tesis 28 sin subir su confianza (sigue sin prueba en Perú ni en seguros). Pasarlo a seguros es instinto mío.

### 337. El esfuerzo propio sube el valor solo si la tarea termina: un cotizador abandonado no crea apego, crea frustración
F-730 (Norton, Mochon y Ariely, «The IKEA effect: When labor leads to love», *Journal of Consumer Psychology* 22(3), 2012, pp. 453-460; arbitrado). Cuatro estudios con cajas de IKEA, origami y Legos. Quien arma el producto lo valora más que a uno idéntico ya armado. Pero el efecto depende de terminar: si la persona arma y luego desarma, o no logra completar, el aumento de valor se disipa. Un coautor tiene otros trabajos retractados; este no lo está y tiene réplica independiente (Sarstedt y otros, 2017). Leí los resúmenes y la ficha del repositorio de Harvard; no verifiqué los tamaños de efecto. Lectura débil.
**Heurística:** hacer participar al cliente (armar su plan, elegir coberturas, completar su perfil) solo genera apego si llega a un resultado que siente suyo. El esfuerzo sin cierre no es neutro: es costo sin recompensa. La métrica de un flujo de autoservicio no es cuánto participa el cliente, sino qué parte termina. Diseñar primero el final alcanzable (una cotización guardada, un plan con su nombre) y después pedir esfuerzo.
- **Fuente:** F-730 (🟢A según el ledger; cuatro experimentos, arbitrado)
- **Leído a fondo:** 2026-11-28 (`WebSearch`; resúmenes, SSRN y repositorio de Harvard; lectura débil, declarada)
- **Conexión razonada, no forzada:** completa la entrada 245 (el efecto se replica en dirección, no en magnitud): ahora se sabe además de qué depende. Toca la tesis 13 (pedir datos de forma progresiva): cada paso debe cerrar algo. Pasarlo a seguros es instinto mío.

### 338. Para comparar dos grupos hay que medirlos sobre lo mismo: un «efecto» que aparece con estímulos distintos puede ser solo la diferencia de estímulos
F-726 (André y de Langhe, *Journal of Experimental Psychology: General* 150(12), 2021, pp. 2659-2665; arbitrado). Re-análisis de un estudio que afirmaba que la aversión a la pérdida desaparece o se invierte según el rango de montos que la persona ve. El problema: la aversión se estimó sobre loterías distintas en cada condición. Usando solo las loterías comunes a todas, la diferencia entre condiciones desaparece. Los autores originales aceptaron ese punto en su respuesta y defendieron el efecto con otro análisis sin modelo; un trabajo posterior logró atenuar la aversión, pero no invertirla. Leí resúmenes y la respuesta; no tuve el texto completo. Lectura débil.
**Heurística:** antes de creer que un segmento, canal o período «se comporta distinto», verificar que se lo midió sobre la misma canasta. Comparar la conversión de dos canales que venden mezclas de productos distintas, o la satisfacción de dos sedes que atienden casos distintos, produce diferencias que son de mezcla, no de conducta. La jugada barata: repetir la comparación solo sobre lo que ambos comparten.
- **Fuente:** F-726 (🟢A según el ledger; re-análisis crítico arbitrado)
- **Leído a fondo:** 2026-11-28 (`WebSearch`; resúmenes en repositorios de Colorado, Vlerick y Ramon Llull, y resumen de la respuesta de los autores originales; lectura débil, declarada)
- **Conexión razonada, no forzada:** es la otra cara de la entrada 331 (el peso de la pérdida depende del menú mostrado; la atenuación resiste, la inversión no). Refuerza la entrada 332 (la mayor parte del efecto de un programa es selección): ambas piden comparar contra el contrafactual correcto. Ninguna tesis cambia de confianza.

### 339. Bajar de nivel a un cliente para dejar de perder dinero con él puede hacer perder más, y el que más cae es el mejor cliente
F-1078 (Woojung Chang, «The Detrimental Effect of Customer Demotion on Customer Profitability in Hierarchical Loyalty Programs», *Asia Marketing Journal* 22(1), 2020, pp. 1-26; arbitrado, acceso abierto). Datos reales de un banco minorista grande de Corea del Sur, antes y después de bajar de nivel a clientes, con emparejamiento por puntaje de propensión y diferencias en diferencias. Bajar de nivel deteriora la rentabilidad del cliente, y los clientes que estaban en el nivel más alto la reducen más que los del nivel bajo. La explicación propuesta son las emociones y la percepción de injusticia. Leí el resumen y las fichas; no vi los tamaños de efecto. Es banca, no retail. Lectura débil.
**Heurística:** la bajada de nivel suele justificarse como limpieza de cartera, pero el cliente no la vive como ajuste contable sino como castigo. Si quien más pierde es el que más vale, la regla automática de bajada destruye valor justo donde más hay. Antes de bajar a un cliente alto, calcular cuánto deja de aportar después, no solo cuánto costaba su beneficio; y ofrecer una salida suave (aviso, gracia, beneficio residual).
- **Fuente:** F-1078 (🟢A según el ledger; datos de conducta reales con método cuasi-experimental)
- **Leído a fondo:** 2026-11-28 (`WebSearch`; resumen en DOAJ, KoreaScience y repositorio de la Universidad de Seúl; lectura débil, declarada)
- **Conexión razonada, no forzada:** pasa la entrada 316 (bajar cuesta más lealtad de la que gana subir, medido en intención) a conducta real y a un sector financiero, más cercano a seguros que el retail. Apoya la tesis 28 por su lado de diseño de niveles, sin subir su confianza: sigue sin prueba en Perú ni en seguros. En seguros, el paralelo es retirar un descuento por buen historial o por conducta; es instinto mío.

### 340. Un efecto de 23 laboratorios que da cero no se rescata eligiendo el subgrupo favorable: la «fuerza de voluntad que se agota» no es base para diseñar
F-708 (Hagger, Chatzisarantis y otros 64 autores, «A multilab preregistered replication of the ego-depletion effect», *Perspectives on Psychological Science* 11(4), 2016, pp. 546-573; arbitrado). Veintitrés laboratorios, 2.141 personas, mismo protocolo preregistrado: el agotamiento del ego dio d = 0,04 (IC 95%: −0,07 a 0,15), frente a d = 0,69 del estudio en que se basó el protocolo. La defensa tuvo dos caminos. Baumeister y Vohs dijeron que la tarea elegida (la de Sripada y otros, 2014) no estaba probada. Sripada y otros reanalizaron solo los laboratorios de habla inglesa con un análisis bayesiano; según una de las secundarias, la cifra subió a d = 0,14 (las secundarias no coinciden en qué subgrupo dio qué valor). Leí resúmenes, el comentario de respuesta de los autores en PMC y prensa; no tuve el texto completo. Lectura débil.
**Heurística:** cuando una prueba grande y preregistrada da cero, hay dos defensas típicas: «la tarea no era la correcta» y «en este subgrupo sí funciona». Ninguna rescata el efecto como palanca; solo abre una hipótesis nueva que hay que probar aparte. En negocio, la versión de esto es el piloto que falla y se reinterpreta mirando el segmento donde salió positivo. La regla: el subgrupo se declara antes de mirar los datos o no cuenta. Tampoco diseñar flujos de venta o de siniestro suponiendo que el cliente «se cansa de decidir» por un recurso que se agota: si hay fatiga, tiene otra explicación (motivación, atención, interés) y pide otra solución.
- **Fuente:** F-708 (🟢A según el ledger; réplica multilaboratorio preregistrada)
- **Leído a fondo:** 2026-11-29 (`WebSearch`; resúmenes en repositorios de Utrecht, Maastricht, Tilburg y Massey, comentario de Hagger y Chatzisarantis en PMC y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** es el caso fuerte que da sustento a la entrada 310 (si los defensores diseñan la prueba y da cero, no es palanca; la fatiga declarada sí parece moderar). Se suma a la entrada 333 (dividir por dos el efecto publicado al planificar): aquí la división fue por diecisiete. Ninguna tesis cambia de confianza.

### 341. El efecto del color rojo era más grande en los primeros estudios y desaparece al corregir el sesgo de publicación: el patrón de un efecto que no existe
F-680 (Gnambs, «Limited evidence for the effect of red color on cognitive performance: A meta-analysis», *Psychonomic Bulletin & Review* 27(6), 2020, pp. 1374-1382; arbitrado, acceso abierto en PMC). Sesenta y siete efectos de 38 muestras comparan rendimiento en pruebas tras ver rojo frente a otro color. El metaanálisis acumulativo muestra efectos mucho mayores en los estudios iniciales que en los posteriores. Tras corregir el sesgo de publicación, no queda evidencia del efecto. Una muestra británica grande (Larsson y von Stumm, 2015) y cuatro experimentos del mismo autor sobre leer la palabra «rojo» tampoco lo encuentran. Leí el resumen y la ficha en PMC; no verifiqué el método de corrección. Lectura débil.
**Heurística:** un efecto que se achica a medida que se acumulan estudios no se está «matizando»: se está desinflando. Antes de citar un efecto, preguntar cuándo fue el estudio más grande y si el tamaño cayó con el tiempo. En diseño, el color sirve para jerarquía, contraste y legibilidad, que son mecanismos de percepción probados; no para «activar» una conducta. Un test A/B de color de botón que gana suele ganar por contraste o por saliencia, y se debe explicar así.
- **Fuente:** F-680 (🟢A según el ledger; metaanálisis con corrección por sesgo de publicación)
- **Leído a fondo:** 2026-11-29 (`WebSearch`; resumen oficial, PMC y fichas de réplicas relacionadas; lectura débil, declarada)
- **Conexión razonada, no forzada:** misma lección que la entrada 318 (la fama de un estudio mide novedad, no solidez) y la 203 (muestras chicas y medidas blandas en el priming que luego se cae). Refuerza la entrada 330 (diseñar con el fenómeno de percepción, no con su explicación vieja). Ninguna tesis cambia de confianza.

### 342. El sesgo del presente existe en promedio, pero sobre todo con esfuerzo y consumo, casi nada con dinero: medirlo con dinero puede no decir nada sobre pagar la prima
F-736 (Imai, Rutter y Camerer, «Meta-Analysis of Present-Bias Estimation using Convex Time Budgets», *The Economic Journal* 131(636), 2021, pp. 1788-1814; arbitrado). Doscientas veinte estimaciones de 28 artículos con el mismo protocolo de presupuestos temporales. En promedio hay sesgo del presente, con mucha heterogeneidad y un reporte selectivo modesto que lo infla. La principal fuente de variación es el tipo de recompensa: dinero frente a esfuerzo o consumo, aunque la diferencia se reduce al corregir el reporte selectivo. Con dinero, el resultado depende de cuándo se paga la recompensa «de hoy». Un trabajo posterior lo resume como «sin sesgo del presente con dinero» y β corregido entre 0,90 y 0,99 en tareas de esfuerzo; no confirmé esas cifras en el texto original. Leí resúmenes (RePEc, Caltech, CESifo) y la cita posterior. Lectura débil.
**Heurística:** el sesgo del presente no es un rasgo fijo de la persona que se mide una vez y se aplica a todo. Se ve más donde el costo es esfuerzo o placer inmediato (hacer ejercicio, llenar un formulario, ir al chequeo) que donde es solo dinero recibido en una fecha. En seguros, eso sugiere que la impaciencia pesa más en el trámite (esfuerzo de hoy) que en la prima en sí. La jugada: atacar primero el esfuerzo del momento de compra y de renovación (débito automático, formulario corto) antes que descontar precio para competir con la gratificación inmediata. Es instinto mío; no hay prueba en seguros.
- **Fuente:** F-736 (🟢A según el ledger; metaanálisis con corrección por reporte selectivo)
- **Leído a fondo:** 2026-11-29 (`WebSearch`; resúmenes en RePEc, Caltech y CESifo, y cita en un preprint posterior de arXiv; lectura débil, declarada)
- **Conexión razonada, no forzada:** precisa la entrada 304 (la impaciencia medida mezcla desconfianza en el pago, liquidez y preferencia pura): con dinero, parte del «sesgo» puede ser desconfianza en que el pago futuro llegue. Toca la tesis 14 (miopía como mecanismo de subaseguración) sin cambiar su confianza, y la variable `sesgo_presente` de `lapuerta`, que hoy no distingue tipo de costo.

### 343. El costo de un desastre no termina con el desastre: El Niño deprime el crecimiento más de cinco años, y el Perú es de los más golpeados
F-742 (Callahan y Mankin, «Persistent effect of El Niño on global economic growth», *Science*, 2023, DOI 10.1126/science.adf2983; arbitrado; volumen y páginas no verificados). Un panel de países entre 1960 y 2019 muestra que el crecimiento sigue por debajo de lo esperado más de cinco años después de un Niño fuerte. Los autores le atribuyen US$4,1 billones de ingreso perdido al de 1982-83 y US$5,7 billones al de 1997-98. Hacia 2003, el PBI de Estados Unidos era cerca de 3% menor que sin ese evento; el de países tropicales costeros como el Perú e Indonesia, más de 10% menor. La proyección de US$84 billones para el siglo XXI sale de un modelo con un escenario de emisiones; no es pérdida observada. No encontré una réplica independiente. Leí el resumen, la nota de prensa de Dartmouth y la de la NSF. Lectura débil.
**Heurística:** medir el costo de una catástrofe por la trayectoria de cinco años, no por el año del evento. El daño visible (siniestros pagados) es la parte corta; la larga es menos ingreso, menos capacidad de pago y más caídas de póliza durante años. Para una aseguradora, eso cambia el plan: después del Niño 2026-27 hay que presupuestar renovaciones y cobranza deprimidas en 2028-2030, no solo reservas de siniestros en 2027. Es instinto mío trasladar el hallazgo macro a la cartera; el estudio mide PBI, no primas.
- **Fuente:** F-742 (🟢A según el ledger; econometría de panel global sin réplica independiente encontrada)
- **Leído a fondo:** 2026-11-30 (`WebSearch`; resumen indexado, notas de Dartmouth y NSF; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la entrada 335 (El Niño resta en unos países y suma en otros) la dimensión del tiempo, y a la 199 (el choque en la gestación deja huella años después) la escala macro. Apoya la tesis 26 (el hueco está en la liquidez del hogar) por un canal nuevo: la liquidez no se recupera en meses. No sube su confianza: es un solo estudio y mide países, no hogares. Con esto se agota el nivel 🟢A del ciclo.

### 344. La IA puede mejorar la idea de cada uno y a la vez volver parecidas las ideas de todos: medir la diversidad del conjunto, no solo la mejor propuesta
F-517 (de Rooij y Biskjaer, «Generative AI Makes Creative Output More Homogeneous», 2026; el ledger lo registra como ponencia aceptada en ECCE 2026 de la ACM). Un metaanálisis de 19 estudios y 61 tamaños de efecto encuentra que quien co-crea con IA generativa produce resultados más parecidos a los de otros usuarios. El efecto es pequeño pero significativo (d = 0,334 según el ledger; no lo confirmé en el texto). Los autores insisten en que no prueba pérdida de capacidad individual: la calidad de cada idea puede subir mientras la diversidad colectiva baja. Un metaanálisis independiente en arXiv (2505.17241) llega a la misma conclusión sobre diversidad. Leí el repositorio de Tilburg y resúmenes; el texto completo y la prensa no estaban accesibles. Lectura débil.
**Heurística:** cuando todo el equipo, y toda la competencia, usa el mismo modelo, la ventaja de cada idea sube y la diferenciación del mercado baja. Evaluar un taller o un piloto con IA por la dispersión de las propuestas, no solo por la mejor. La jugada barata: generar primero sin IA, o con instrucciones y perfiles distintos por persona, y usar la IA para pulir, no para abrir. En seguros, donde los productos ya se parecen, un mensaje que «suena a IA» es un mensaje igual al del rival.
- **Fuente:** F-517 (🔵B según el ledger; metaanálisis con atribución exacta de cifras sin confirmar)
- **Leído a fondo:** 2026-11-30 (`WebSearch`; repositorio de Tilburg, preprint y resúmenes; lectura débil, declarada)
- **Conexión razonada, no forzada:** es la versión colectiva de la entrada 238 (producir más no prueba comprender más) y de la 241 (la IA ayuda sobre todo al novato: lo acerca al promedio). Toca la tesis 27 (muestras sintéticas): personas generadas por un mismo modelo heredan la misma estrechez, que es la falla de dispersión de la entrada 212. Ninguna tesis cambia de confianza.

### 345. La mente compara cantidades por proporción, no por diferencia: diez soles pesan distinto sobre una prima de 50 que sobre una de 500
F-684 (Dehaene, «The neural basis of the Weber-Fechner law: a logarithmic mental number line», *Trends in Cognitive Sciences* 7(4), 2003, pp. 145-147; arbitrado). Es un comentario breve, sin datos propios, sobre el estudio de Nieder y Miller (2003) con neuronas de monos. Esas neuronas responden a un número preferido y sus curvas de respuesta son simétricas solo en escala logarítmica. Dehaene lo lee como el correlato neuronal de la ley de Weber: distinguir dos cantidades depende de su razón, no de su diferencia, y eso cuadra con una línea numérica mental comprimida, como proponía Fechner. El debate sigue: hay modelos lineales con ruido proporcional que predicen lo mismo en conducta, y la escolaridad hace más lineal el uso de números escritos. No pude abrir el PDF (el sitio no está permitido en esta sesión); leí resúmenes y trabajos que lo citan. Lectura débil.
**Heurística:** el cliente siente los cambios de precio como porcentajes, no como montos. Un recargo de S/ 10 es grande sobre S/ 50 y casi invisible sobre S/ 500. Diseñar escalas de planes y recargos con saltos proporcionales, y comunicar la diferencia en el formato que la haga legible: «por S/ 0,30 al día más» encoge el salto; «20% más» lo agranda. Lo que no sabemos: si la compresión pesa igual con cifras escritas en una cotización que con cantidades que se perciben de un vistazo. Probarlo en la propia cotización antes de fijar una regla.
- **Fuente:** F-684 (🔵B según el ledger; comentario sin datos propios)
- **Leído a fondo:** 2026-11-30 (`WebSearch`; resúmenes y trabajos que lo citan, sin el PDF; lectura débil, declarada)
- **Conexión razonada, no forzada:** da un mecanismo de percepción a la tesis 20 (el precio percibido de vida está inflado 7 a 12 veces y la calculadora lo corrige) y a la entrada 331 (el peso de la pérdida cambia con el rango de montos mostrado). Ninguna tesis cambia de confianza: es un comentario sobre datos de monos.

### 346. El consentimiento comercial se puede retirar a mitad de la llamada: un «sí» al empezar no autoriza la llamada siguiente
F-138 (INDECOPI, Sala Especializada en Protección al Consumidor, 2026; reportado por Gestión, Perú Retail y otros). La Sala confirmó una multa de 11,6 UIT (S/ 63.800) a BBVA Perú. El cliente aceptó al inicio de una primera llamada comercial y, al final de esa misma llamada, pidió salir de la base de datos. El banco volvió a llamarlo. La Sala leyó ese pedido como una revocación del consentimiento y la segunda llamada como una infracción del artículo 58 del Código del Consumidor; ordenó además el cese de toda publicidad al denunciante. Es un caso distinto de la multa de primera instancia de 279,5 UIT (S/ 1,5 millones) a BBVA por llamadas masivas, que el banco apeló. Leí notas de prensa y resúmenes, no la resolución. Lectura débil.
**Heurística:** el consentimiento no es un trámite que se gana una vez; es un estado que el cliente puede cambiar en cualquier momento de la conversación, y el sistema tiene que registrarlo en el acto. La multa chica importa menos que el criterio: cada «no me llamen más» que el asesor no registra antes de colgar es una infracción lista para denunciar. Jugada: un botón de exclusión en el guion del asesor que bloquee el número antes de terminar la llamada, y auditar cuántas exclusiones pedidas en llamada llegan a la base. Lo que no sabemos: cuántas exclusiones se pierden hoy entre el asesor y el sistema.
- **Fuente:** F-138 (🔵B según el ledger; resolución de regulador leída por prensa)
- **Leído a fondo:** 2026-12-01 (`WebSearch`; prensa y resúmenes, sin la resolución; lectura débil, declarada)
- **Conexión razonada, no forzada:** afila la tesis 8 (el contacto comercial no consentido ya es expediente activo y tocó a RIMAC): el riesgo no está solo en la llamada en frío, también en la segunda llamada a quien ya dijo que no. No cambia la confianza de la tesis, que ya es alta.

### 347. Que una revisión seria «estudie el fracaso» no significa que respalde la cifra de fracaso que circula: buscar en qué página vive el número
F-441 (Rhaiem y Amara, «Learning from innovation failures: a systematic review of the literature and research agenda», *Review of Managerial Science* 15(2):189-234; en línea 2019, número 2021; arbitrado). Revisa 53 artículos conceptuales y empíricos de 1980 a 2017 sobre cómo las organizaciones aprenden de innovaciones fallidas y propone un marco que trata el fracaso como fenómeno, como causa de otra cosa y como resultado. La ficha del ledger dice que no fija ninguna tasa base de fracaso. Sin embargo, al menos un artículo posterior le atribuye que «hasta 90% de los proyectos de innovación fracasan total o parcialmente». No pude abrir el texto para ver si esa cifra está en la revisión, citada de otro, o no está. Leí la ficha de RePEc y artículos que la citan. Lectura débil.
**Heurística:** una revisión sobre un tema se convierte con facilidad en la «fuente» de cualquier cifra del tema, aunque no la haya producido. Antes de usar una tasa de fracaso (o de éxito) en un caso de negocio, pedir la página y el estudio original que la midió; si la cadena termina en «según una revisión», la cifra no tiene dueño. Lo que sí deja esta revisión: aprender del fracaso es un campo serio, y lo que se aprende depende de cómo la organización trata a quien falló.
- **Fuente:** F-441 (🔵B según el ledger)
- **Leído a fondo:** 2026-12-01 (`WebSearch`; ficha RePEc y citas secundarias, sin el texto; lectura débil, declarada)
- **Conexión razonada, no forzada:** se apoya en la entrada 30 (la tasa base de fracaso de productos nuevos es alta y sistemática) y la acota: la revisión que el node de innovación usa no sirve para fijar esa tasa. Para el ledger: la discrepancia entre la ficha («no fija tasa») y la cita secundaria («hasta 90%») merece verificación con el texto.

### 348. Un plan de prevención contra El Niño dirigido a empresas aseguradas cuida la cartera, no al hogar: revisar a quién llega antes de llamarlo protección
F-784 (Rímac Seguros, *Natural Risk Prevention Plan 2025-2026*). Es una presentación del Centro de Monitoreo de la compañía, creado en 2017 tras el Niño Costero. El plan corre de junio de 2025 a marzo de 2027 y busca que las empresas aseguradas se preparen ante lluvias, inundaciones y huaicos: grupos de WhatsApp con clientes, seminarios presenciales en Piura, Chiclayo, Trujillo, Lima y Arequipa, webinars y seguimiento de mejoras. Sus públicos son clientes corporativos, corredores y comunidad. La parte de comunidad es un programa de sostenibilidad con 80 voluntarios, 7 colegios públicos y más de 7.500 estudiantes. Partes del PDF salen ilegibles en la búsqueda; no confirmé los cuatro pilares. Lectura débil.
**Heurística:** cuando una empresa presenta su respuesta a un riesgo, separar a quién protege el negocio (la cartera asegurada, para bajar siniestros) de a quién toca la reputación (colegios, comunidad). Ambas valen, pero solo la primera tiene modelo de negocio. El hogar no aparece en ninguna de las dos como cliente asegurable: ahí está el hueco. Lo que no sabemos: si los colegios y estudiantes son un canal posible hacia los hogares (por ejemplo, un microseguro vía la escuela o la municipalidad) o solo una acción de sostenibilidad.
- **Fuente:** F-784 (🔵B según el ledger; documento de la compañía)
- **Leído a fondo:** 2026-12-01 (`WebSearch`; presentación con partes ilegibles y prensa; lectura débil, declarada)
- **Conexión razonada, no forzada:** confirma la tesis 26 (ante El Niño 2026-27 el hueco de RIMAC está en la liquidez del hogar y solo se cubre por B2B2C) sin subir su confianza: el plan sigue sin hogares asegurados. Matiz para el ledger: la ficha dice «no menciona hogares ni personas», pero el plan sí incluye un componente comunitario con colegios; no son hogares asegurados, pero son personas.

### 349. Un diagnóstico de brecha entre países no dice si la brecha se cierra: separar «quién puede adoptar» de «quién gana al adoptar»
F-938 (Chaar, Filippucci, Jona-Lasinio y Nicoletti, OCDE, *OECD Artificial Intelligence Papers* n.º 51, diciembre de 2025). El trabajo dice que la IA puede ser un motor importante de productividad la próxima década, con mucha diferencia entre países. Los de ingreso bajo y medio-bajo arriesgan ganar menos porque tienen pocos servicios intensivos en conocimiento, y sus frenos son infraestructura digital, habilidades, financiamiento y regulación. Recomienda políticas que creen capacidad de adopción. No analiza Perú. El trabajo hermano de la serie (n.º 57, «AI meets trade») agrega que el país rezagado gana algo importando bienes y servicios más baratos hechos con IA, pero que para competir necesita adoptarla en casa. Leí resúmenes y fichas, no el PDF; la autoría además difiere entre RePEc y el listado de la serie. Lectura débil.
**Heurística:** cuando un estudio dice «los rezagados ganarán menos», preguntar por qué canal. Si el freno es la capacidad de adoptar (habilidades, datos, conectividad), la ventaja la captura quien ya tiene esa capacidad dentro del mercado rezagado. En un país rezagado, la empresa grande que sí puede adoptar gana más que su par en un país líder, porque compite contra rivales que no pueden. Lo que no sabemos: si eso vale para seguros en Perú o si el rival relevante es global (plataformas, reaseguradoras) y no local. Es instinto, no dato.
- **Fuente:** F-938 (🔵B según el ledger; organismo intergubernamental, método no visto)
- **Leído a fondo:** 2026-12-02 (`WebSearch`; resúmenes RePEc y LUISS, y la ficha del n.º 57; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza el riesgo nuevo del 12-01 (la IA como costo variable que cobra la infraestructura): para una aseguradora peruana grande, el costo de la IA puede ser también una barrera que la separa de rivales locales más chicos. No cambia ninguna confianza.

### 350. Una proyección oficial tiene fecha de caducidad: antes de usarla en un caso de negocio, buscar la revisión más reciente y en qué dirección se movió
F-217 (BCRP citado por Rankia Perú, 2026). La ficha ya está corregida: el 3,2% de crecimiento del PBI para 2026 era la proyección de marzo; el Reporte de Inflación de junio la subió a 3,4% (y 3,2% para 2027), por mayor inversión privada y demanda interna fuerte, con sectores primarios más débiles y aun con un Niño Costero fuerte en el escenario. La misma revisión subió la inflación esperada de 2026 a 3,8%, por encima del rango meta. Una nota de prensa habla de un ajuste a 3,1%, que probablemente corresponde a otro reporte. Leí prensa (El Comercio, Gestión, La República, El Peruano), no el PDF del BCRP. Lectura débil.
**Heurística:** una cifra macro citada por un tercero vale lo que vale su fecha. Antes de usarla, buscar la última revisión y mirar dos cosas: hacia dónde se movió y qué componente la movió. Aquí el crecimiento sube por inversión y consumo, pero la inflación también sube. Para un seguro, eso significa más demanda de empresas y a la vez más costo de siniestro y menos poder de compra del hogar: el promedio bueno no llega igual a todos. Lo que no sabemos: cómo quedó la proyección en el reporte de septiembre de 2026.
- **Fuente:** F-217 (🔵B según el ledger; dato oficial citado por prensa financiera)
- **Leído a fondo:** 2026-12-02 (`WebSearch`; notas de prensa sobre el Reporte de Inflación de junio de 2026; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 26 por el canal de precios (al hogar le llega la inflación, no el PBI), como ya hizo la entrada 335, sin subir su confianza.

### 351. El precio de una venta mide lo que el comprador cree que puede hacer con el activo, no lo que el activo ya demostró: comparar contra la última valuación y contra la utilidad prometida
F-452 (Munich Re / ERGO y Next Insurance, 2025). ERGO firmó el 20 de marzo de 2025 y cerró el 1 de julio la compra del 100% de Next Insurance por US$2.600 millones, en efectivo; ya tenía cerca de 29%. Next es una aseguradora P&C nacida digital (2016) para pequeñas empresas de EE.UU.; ahora se llama ERGO NEXT. El comprador dijo esperar que aporte utilidades de «cientos de millones medios» a mediano plazo: es una promesa, no un resultado. En 2021 Next llegó a valer US$4.000 millones; la prensa no se pone de acuerdo sobre la ronda de 2023 (US$2.500 o US$4.000 millones). Leí comunicados y prensa especializada. Lectura débil.
**Heurística:** un *exit* grande de un insurtech no prueba que el modelo sea rentable; prueba que un asegurador tradicional pagó por entrar a un mercado. Para leerlo, comparar el precio con la valuación pico (aquí, cerca de 35% abajo) y separar lo que se compró: acceso a un mercado (la primera entrada directa de ERGO a seguros primarios en EE.UU.), un canal digital y una cartera. Lo que no sabemos: el combined ratio de Next antes de la compra, que es lo que diría si la disciplina de suscripción existía.
- **Fuente:** F-452 (🔵B según el ledger; comunicado conjunto de las partes)
- **Leído a fondo:** 2026-12-02 (`WebSearch`; comunicado de ERGO, Reinsurance News, TechCrunch, Globes y Ynet; lectura débil, declarada)
- **Conexión razonada, no forzada:** confirma la tesis 25 (la rentabilidad del insurtech depende de disciplina de suscripción, no del canal ni de la IA) sin subir su confianza: la venta con descuento sobre el pico es coherente con ella, pero no la prueba.

### 352. Un salto de utilidad de un trimestre en seguros de salud dice dónde está el ciclo, no cuánto durará: compararlo contra el piso del año anterior antes de leerlo como tendencia
F-480 (NAIC, *Industry snapshots* del primer trimestre de 2026). Según el resumen del regulador de EE.UU., la industria de seguros de salud ganó US$14.800 millones de utilidad técnica (suscripción) al 31 de marzo de 2026, 47,2% más que en el mismo trimestre de 2025 (US$10.061 millones). El informe semestral del mismo regulador da para el primer semestre una utilidad neta de ~US$27.700 millones, +127,6%. El punto de partida importa: según S&P Global, 2025 fue el peor año de utilidad técnica de la era de la ley de salud de 2010 (US$9.170 millones). La tabla del PDF no rotula bien las columnas; la cifra de salud es mi lectura del resumen. Lectura débil.
**Heurística:** un crecimiento de 47% o de 127% sobre el peor año en quince años mide sobre todo la base, no la fuerza del negocio. Antes de usar una cifra así, ponerle al lado el año anterior y el promedio de cinco años, y preguntar qué la movió: aquí, subidas de tarifa que alcanzaron al costo médico. Lo que no sabemos: si el semestre siguiente sostiene el margen o si el costo médico de especialidad vuelve a comérselo.
- **Fuente:** F-480 (🔵B según el ledger; regulador oficial, datos agregados)
- **Leído a fondo:** 2026-12-03 (`WebSearch`; resúmenes del PDF del primer trimestre y del informe semestral de NAIC, y nota de S&P Global; lectura débil, declarada)
- **Conexión razonada, no forzada:** apoya la tesis 11 (el ciclo de rentabilidad está alto) y matiza la 17 (el margen del seguro de salud puro es fino): la recuperación es real, pero viene de precio sobre una base deprimida, no de un modelo distinto. No cambia ninguna confianza.

### 353. Cuando el diseño se vuelve regla obligatoria, su valor se mide contra un escenario sin la regla, y quien mide es quien la dictó: pedir la medición independiente antes de usar la cifra
F-1032 (Comisión Europea, *Ecodesign Impact Accounting*, informe de 2021 publicado en 2022). La Comisión estima que las reglas de ecodiseño y etiquetado energético recortan ~10% de la energía primaria de la UE frente a un escenario sin política, y más de €60.000 millones al año del gasto de los consumidores (~€210 por hogar). Un documento de trabajo posterior de la misma Comisión da 7% para 2020 y más de €120.000 millones de ahorro para 2021: la cifra cambia con el año base y el método. La organización de consumidores BEUC actualizó el cálculo en 2023. Un estudio alemán citado en la ficha halló ahorros reales menores. Leí la nota oficial y resúmenes, no el informe. Lectura débil.
**Heurística:** un ahorro estimado contra un contrafactual es un modelo, no una factura; si además lo calcula quien hizo la regla, es una autoevaluación. Sirve para ordenar prioridades, no para prometer retorno. Para un caso de negocio, buscar la medición hecha por otro y el dato observado (consumo real del hogar), y decir cuál se usa. El mecanismo sí es claro: el diseño que se vuelve norma mueve a todo el mercado a la vez, cosa que ningún diseño de una sola empresa logra.
- **Fuente:** F-1032 (🔵B según el ledger; estimación oficial contra escenario contrafactual, autoevaluación)
- **Leído a fondo:** 2026-12-03 (`WebSearch`; nota de la Comisión Europea, documento del Consejo y estudio de BEUC; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la tesis 21 (el valor del diseño se argumenta por mecanismo, no por multiplicador) un caso donde el multiplicador es oficial y aun así es autoevaluado. No cambia su confianza.

### 354. Si el diseño no está en la mesa donde se decide, su valor no se discute: el primer problema del diseño estratégico en Perú es de poder, no de método
F-996 (Martha Fernanda Pérez Quintana, tesis de la Maestría en Gestión del Diseño, Universidad de Palermo, defendida en mayo de 2023; versión en los Cuadernos del Centro de Estudios en Diseño y Comunicación, n.º 245). Método cualitativo: entrevistas a líderes de diseño y encuesta a diseñadores peruanos; no confirmé el tamaño de la muestra. Concluye que el diseño tiene representación acotada en cargos gerenciales o de poder en las empresas, y que el mayor desafío es demostrar que el diseñador puede liderar soluciones. Una tesis vecina de la misma maestría (Diego Florez Osorio, 2023) estudia el liderazgo en diseño estratégico en banca y seguros de Lima. Leí el resumen del buscador; el sitio de la universidad no está permitido en la red de esta sesión. Lectura débil.
**Heurística:** una tesis con entrevistas describe la queja del gremio, no mide cuántos diseñadores llegan a gerencia. Aun así apunta a lo que decide: sin asiento en la decisión, el diseño compite como proveedor y se le pide un multiplicador. La jugada es atar cada proyecto a una métrica de la gerencia que decide (siniestralidad, renovación, costo por contacto) antes que defender «el valor del diseño» en general.
- **Fuente:** F-996 (🔵B según el ledger; tesis de maestría sin revisión por pares)
- **Leído a fondo:** 2026-12-03 (`WebSearch`; resultados del repositorio de la Universidad de Palermo; lectura débil, declarada)
- **Conexión razonada, no forzada:** da contexto peruano a la tesis 21: el argumento por mecanismo hace falta justamente porque el diseño no tiene asiento propio. No cambia su confianza: es una sola tesis cualitativa.

### 355. Una ley que obliga no se cumple sola: quien la hace cumplir primero no es el regulador sino el demandante organizado, y la primera sanción llega como orden de corregir, no como multa
F-265 (Unión Europea, Directiva 2019/882, *European Accessibility Act*; exigible desde el 28 de junio de 2025). Al año de entrar en vigor, lo que se movió en Francia no fue una inspección del Estado: dos asociaciones de personas con discapacidad enviaron cartas notariales a cuatro cadenas de supermercados (Auchan, Carrefour, E.Leclerc y Picard) y, ante respuestas insuficientes, pidieron medidas urgentes ante el tribunal de comercio el 12 de noviembre de 2025. A mediados de 2026 ninguna fuente confirma una multa bajo la ley; los reguladores suelen ordenar corregir antes de sancionar. Cada país fija sus penas; Irlanda es la única con cárcel para el incumplimiento deliberado. Las fuentes que encontré son blogs de proveedores de accesibilidad, que venden el cumplimiento: leen el riesgo hacia arriba.
**Heurística:** el riesgo de una norma nueva no se mide por la multa máxima del texto, sino por quién tiene incentivo y capacidad para activarla primero. Cuando hay sociedad civil organizada y un canal judicial rápido, el primer costo es reputacional y de corrección urgente, no la multa. La pregunta útil para un caso de negocio es: ¿quién nos demandaría, por qué canal y con qué costo de corregir bajo plazo judicial frente a corregir por plan propio?
- **Fuente:** F-265 (🔵B según el ledger; normativa oficial; los datos de aplicación vienen de blogs de proveedores, sin el expediente judicial)
- **Leído a fondo:** 2026-12-04 (`WebSearch`; notas de Level Access, Deque, Taylor Wessing y otros proveedores; lectura débil, declarada)
- **Conexión razonada, no forzada:** se parece al patrón de la tesis 8 (el riesgo por contacto comercial no consentido llegó por expediente, no por teoría). Como instinto: en Perú la accesibilidad digital no tiene hoy una norma equivalente en el ledger, así que no es riesgo actual de Rimac; sí lo es para cualquier producto que se venda en la UE. No cambia ninguna confianza.

### 356. La cifra de daño de un desastre cambia con la fecha de corte y con quien la calcula: antes de usarla para dimensionar un producto, elegir una, decir de cuándo es y mostrar el rango
F-763 (INDECI, recogido por la OPS-OMS, cifras de agosto de 2017, El Niño Costero en Perú). La ficha da 162 muertos, 283.152 damnificados, 1,43 millones de afectados, 29.821 viviendas colapsadas y pérdidas de más de US$3.000 millones (~1,6% del PBI). Al buscar la cifra, aparecen otras del mismo evento: en marzo el centro de emergencia contaba 75 muertos y unos 100.000 damnificados; Macroconsult estimó primero US$3.124 millones de daño (40% en carreteras) y luego US$4.000 millones (1,9% del PBI); el Ministerio de Economía citó S/ 20.000 millones. Un documento del Colegio de Ingenieros suma más de 700.000 personas que volvieron a la pobreza. El número de damnificados casi se triplicó entre marzo y agosto.
**Heurística:** en un desastre, el conteo crece por semanas y cada institución mide algo distinto (daño a activos, pérdida de producción, costo de reconstruir). Para dimensionar un seguro, usar el conteo final oficial, decir la fecha de corte y presentar el rango entre estimaciones, no la cifra que más conviene. Y separar lo que interesa a cada producto: viviendas colapsadas para hogar, carreteras y producción para empresas, personas que caen en pobreza para microseguro.
- **Fuente:** F-763 (🔵B según el ledger; cifras oficiales de INDECI vía la OPS)
- **Leído a fondo:** 2026-12-04 (`WebSearch`; documentos del Congreso, del Colegio de Ingenieros, RPP, Gestión y Mongabay; no abrí el informe de la OPS; lectura débil, declarada)
- **Conexión razonada, no forzada:** sostiene el orden de magnitud de la tesis 26 (el hueco está en la liquidez del hogar): las 700.000 personas que caen en pobreza pesan más para esa tesis que el daño a carreteras. No cambia su confianza.

### 357. Un ecosistema que crece 117% sobre su peor año sigue siendo chico: comparar la cifra regional contra una sola ronda grande de afuera antes de leerla como señal de mercado
F-374 (MAPFRE, unidad de innovación, con datos de Digital Insurance LATAM). Las insurtech de América Latina levantaron US$199 millones en 2025, 117% más que los US$92 millones de 2024 y el tercer año más alto después de 2021 y 2022; hay entre 530 y 576 empresas activas, y la mitad son habilitadoras (venden tecnología a aseguradoras), no aseguradoras nuevas. En el primer semestre de 2026 entraron US$90 millones, menos que en el mismo semestre de 2025. MAPFRE dice que el capital irá a quien tenga integración con aseguradoras y pueda escalar entre países. Una errata en la propia página de MAPFRE dice «117% menos»: la aritmética confirma que es más.
**Heurística:** cuando la mitad del ecosistema vende a las aseguradoras, la insurtech regional es más proveedora que competidora. Para una aseguradora grande, la jugada no es temer al disruptor sino comprar capacidad barata: elegir socios por integración demostrada, no por ronda levantada. Y una cifra de inversión regional se lee contra la base (el peor año) y contra el tamaño de una sola ronda de afuera.
- **Fuente:** F-374 (🔵B según el ledger; informe de la unidad de innovación de una aseguradora, metodología parcial)
- **Leído a fondo:** 2026-12-04 (`WebSearch`; páginas de MAPFRE y notas de Reinsurance News, FF News e Intellinews; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma a la tesis 25 (la rentabilidad del insurtech depende de la disciplina de suscripción, no del canal) y repite la lección 352 (un salto sobre el peor año mide la base). No cambia ninguna confianza.

### 358. Una disciplina entera puede descansar en un estudio de 46 pacientes: antes de pagar por la evidencia, ver si lo que vino después probó lo mismo o un pariente
F-1011 (Ulrich, *Science*, 1984). Revisó historias clínicas de 1972 a 1981 en un hospital suburbano de Pensilvania: 23 operados de vesícula con ventana a árboles y 23 pares con ventana a un muro de ladrillo. Los de la vista verde salieron antes, pidieron menos analgésicos fuertes y tuvieron menos notas negativas de enfermería. Es retrospectivo, la cama no se asignó al azar y la muestra es mínima; aun así se volvió el texto fundador del «diseño basado en evidencia» de hospitales. Lo que vino después no es una réplica: en 1993 el mismo autor asignó al azar a 160 pacientes de cuidados intensivos a fotos de paisaje (no ventanas), y un estudio de 2023 midió vistas a una ciudad, no a árboles. No encontré una réplica directa del diseño original.
**Heurística:** cuando toda una práctica cita un solo estudio fundador, preguntar si lo que vino después probó lo mismo o un primo cercano (foto en vez de ventana, ciudad en vez de árbol). El canon cuenta como hipótesis bien planteada, no como cifra para un caso de inversión. Si la intervención es barata y sin daño (orientar camillas o salas de espera hacia luz y verde), se hace sin pedir prueba; si es cara (rediseñar una clínica), se pide la medición propia.
- **Fuente:** F-1011 (🔵B según el ledger; revisado por pares, observacional, 46 pacientes)
- **Leído a fondo:** 2026-12-05 (`WebSearch`; ficha de PubMed, resúmenes de Notre Dame, Florida Tech, Scientific American y Center for Health Design, revisión de Verderber y otros en HERD 2024; el PDF original no abrió; lectura débil, declarada)
- **Conexión razonada, no forzada:** repite la lección 333 (la fuerza de la evidencia original predice si un efecto resiste) y aplica al nodo de espacios y ciudad. Para la tesis 9 (farmacia más triage), como instinto: el ambiente del punto de atención es una mejora de bajo costo, no un argumento de venta. No cambia ninguna confianza.

### 359. Un conteo oficial de «atenciones» mide oferta registrada, no demanda: antes de usarlo como prueba de mercado, preguntar qué se cuenta y desde cuándo
F-48 (MINSA, comunicado del Plan Nacional de Telesalud 2026, Resolución Ministerial 293-2026). El ledger anota más de 2.000 establecimientos en red, más de 3 millones de atenciones en Teleatiendo y que 7 de cada 10 peruanos que necesitaron atención en 2022 no la obtuvieron. Al buscar el detalle, las cifras no cuadran entre sí: un comunicado de febrero de 2026 habla de más de 9 millones de atenciones de telesalud y 3.072 establecimientos; otra nota cita 230.527 atenciones registradas en Teleatiendo con fechas confusas; la resolución aparece fechada el 27 o el 30 de marzo según la página. No encontré la fuente del «7 de cada 10». Cada cifra cuenta algo distinto: teleconsultas, teleorientación por teléfono, lecturas de imágenes, registros en la plataforma.
**Heurística:** un número de «atenciones» de una plataforma pública mide transacciones registradas dentro de un programa cuya definición cambia. Prueba que hay oferta e infraestructura, no que el paciente la prefiera ni que pagaría por ella. Y una brecha de cuatro años atrás puesta en un plan nuevo es el argumento del plan, no su medición. Antes de citarla, pedir la definición de «atención» y la fecha de corte.
- **Fuente:** F-48 (🔵B según el ledger; comunicado oficial del ente rector)
- **Leído a fondo:** 2026-12-05 (`WebSearch`; ficha de la resolución en gob.pe, El Peruano y comunicados del MINSA; el comunicado original no abrió; lectura débil, declarada)
- **Conexión razonada, no forzada:** matiza la tesis 9 (farmacia más triage con IA): la red estatal es infraestructura y también competidor gratuito; su tamaño no prueba demanda privada. Repite la lección 356 (la cifra depende de la fecha de corte y de quién la calcula). No cambia ninguna confianza.

### 360. Dos tasas de crecimiento del mismo mercado que no se parecen suelen medir ventanas distintas: alinear la base antes de usar cualquiera en un plan
F-482 (Moody's Local Perú, informe del sistema asegurador 2025, abril de 2026). Espera que las primas crezcan entre 8% y 9% en 2026; el informe no se abrió y la cifra viene de un resumen. El ledger tiene, para el mismo año, primas del primer semestre con solo +1,1% (F-506, prensa sobre datos de la SBS) y 2025 cerrado en +8,3% (F-483). Al buscar, aparece otra medida: primas anualizadas a marzo de 2026 con +8,8% según datos de APESEG citados en prensa (no está en el ledger). Moody's titula además su presentación de 2026 con «riesgos emergentes vinculados al Fenómeno El Niño». Una clasificadora mira solvencia: su proyección es una lectura del agregado, no un estudio de demanda.
**Heurística:** cuando dos cifras de crecimiento del mismo mercado chocan (8,8% contra 1,1%), lo primero es la ventana: doce meses móviles contra semestre contra semestre, con o sin seguros previsionales, en soles o en dólares. Un acumulado anualizado arrastra el año anterior y tarda en mostrar el frenazo; el semestral lo muestra antes. Para un plan de negocio, usar la ventana más reciente y comparable, y decir cuál es.
- **Fuente:** F-482 (🔵B según el ledger; clasificadora con metodología declarada, informe no abierto)
- **Leído a fondo:** 2026-12-05 (`WebSearch`; informes de Moody's Local y PCR publicados por Interseguro, nota de Gestión y página del evento de Moody's; el PDF del sistema no abrió; lectura débil, declarada)
- **Conexión razonada, no forzada:** suma al aviso del códice de que el crecimiento proyectado del mercado peruano está «a revisar» (+1,1% en el 1S 2026) y repite la lección 350 (una proyección oficial caduca). Sostiene, como instinto, la tesis 26: si el mercado crece poco y El Niño presiona siniestros, la utilidad dependerá de inversiones, no de primas. No cambia ninguna confianza.

## 📔 Bitácora

- **2026-07-12 a 2026-07-19** — *(Resumida el 2026-08-10 al cumplir la ventana de ~30 días; el
  detalle de cada tesis creada en esta ventana vive en 🎯 Tesis vigentes, cada una con su propia
  fecha de "Actualizado".)* Creación inicial de la opinión (2026-07-12) sobre las primeras 15
  fuentes del ledger (F-1 a F-15): tesis 1-5 (divulgación no convierte, coaseguro como cuello de
  botella de comprensión, problema estructural no generacional, brecha sísmica peruana como
  categoría casi vacía, ESG como palanca global no probada en Perú). El mismo día el ledger creció a
  F-27 (`/trinidad` sobre behavioral design): sumé tesis 6 (crisis del nudge) y 7 (s-frame > i-frame,
  caso UBI). Siete revisiones diarias consecutivas (07-13 a 07-19) reportaron "sin cambios
  sustanciales" contra `registro_fuentes.md`, fijo en F-1 a F-27; único ajuste real en la ventana:
  tope explícito de confianza a tesis 3 y 4 (no suben por consistencia narrativa, solo por fuente B+
  directa). Esa racha de "sin novedad" resultó ser en parte un artefacto de ruta de archivo: el
  ledger real sí creció mientras tanto bajo un nombre de archivo distinto (`codice.md`, vigente desde
  el 2026-07-19) — corregido el 2026-07-20 (entrada siguiente).
- **2026-07-20 a 2026-07-31** — *(Resumida el 2026-08-18 al cumplir la ventana de ~30 días; el
  detalle de cada tesis creada o matizada en esta ventana vive en 🎯 Tesis vigentes, cada una con
  su propia fecha de "Actualizado".)* Doce corridas que llevaron el ledger de F-171 a F-398 y la
  cartera de tesis de 7 a 24. Hitos principales: **2026-07-20** — se detectó que el ledger real
  vivía bajo `codice.md` (no `registro_fuentes.md`), incorporando de golpe 144 fuentes represadas;
  sumó tesis 8-13 (riesgo regulatorio de contacto no consentido, farmacia+triage IA, riesgo de
  sobreclamar precisión clínica, ciclo de rentabilidad de 25 años, choice overload como folklore,
  divulgación progresiva de datos). **2026-07-21** — primera revisión profunda (F-3, F-6, F-9,
  F-10, F-16: corrigió autoría de F-3, sumó tesis 14 miopía/narrow framing) más una segunda corrida
  del día que sumó tesis 15 (ancla de cifra % + riesgo regulatorio Indecopi, 8 fuentes nuevas sobre
  el flyer "Vida Ahorro"). **2026-07-22** — segunda revisión profunda (F-17 a F-21): confirmó por
  tres metodologías independientes que el efecto promedio del nudge no existe, sin bajar la
  confianza de tesis 6. **2026-07-23** — investigación `/trinidad` sobre asesores vs. venta digital
  y balance financiero de salud EE.UU.: sumó tesis 16 (el asesor se redistribuye, no desaparece) y
  17 (la utilidad real vive en farmacia/PBM, filing SEC primario). **2026-07-24** — auditoría a
  pedido del usuario del Playbook del Asesor RIMAC: sumó tesis 18 (8 de 9 "sesgos" del Bloque 4 sí
  tienen base académica; el noveno, "regla del 10x", es heurística de ventas sin evidencia,
  mezclada con la misma autoridad). **2026-07-25** — glosario de vida y perfilamiento por
  motivación: sumó tesis 19 (perfilar por motivación expone punto ciego en `lapuerta`, construido
  sobre demografía) y 20 (precio percibido 7-12x inflado como freno real en vida individual).
  **2026-07-27** — node de tendencias de diseño (92 fuentes, filtrado con criterio de negocio): sumó
  tesis 21 (ROI de diseño debe argumentarse por mecanismo, ninguna cifra citada globalmente tiene
  fuente primaria auditable) y 22 (personalización con IA puede bajar conversión si el dato es
  sensible y la privacidad está saliente); registró como instinto/contexto de proyecto (no F-n) que
  RIMAC cerró por completo el contacto en frío sin consentimiento. **2026-07-29** — 51 fuentes
  nuevas (steering conductual, casos Ethos/Bowtie, LATAM vida digital-híbrida): sumó tesis 23
  (steering hacia canal barato ahorra costo pero genera la reactancia más fuerte del sector cuando
  se percibe como interés del pagador) y amplió tesis 16 con el dato LATAM (Azos vía 9,000+
  corredores, bancaseguros 80% de distribución en Brasil); tercera revisión profunda (F-23, F-36,
  F-40, F-41, F-42) matizó tesis 7, 9 y 10 sin bajar ninguna confianza. **2026-07-30** — iteración 2
  del node de diseño: sumó tesis 24 (generative UI sube preferencia declarada pero falla en soporte
  y consistencia entre sesiones) y dos riesgos nuevos (shadow AI sin gobierno de dato, precedente
  MercadoLibre de roles de UX desvinculados). **2026-07-31** — sin cambios sustanciales, ninguna
  tesis desalineada. Ningún nivel de confianza bajó en toda la ventana; todo ajuste fue matiz o
  suma de tesis nueva sobre evidencia que la refuerza.
- **2026-08-01 a 2026-08-30** — *(Detalle diario original podado el 2026-09-10 al salir por completo
  de la ventana de ~30 días. El bloque se volvió a resumir y fusionar 21 veces desde entonces, cada
  vez que el día más antiguo salía de la ventana de ~30 días (de 08-10 el 2026-09-10 hasta, más
  recientemente, 08-27→2026-09-26, 08-28→2026-09-27 y 08-29→2026-09-28 y 08-30→2026-09-29 y 08-31→2026-09-30 y 09-01→2026-10-01 y 09-27→2026-10-28 y 09-28→2026-10-29 y 09-29→2026-10-30 y 09-30→2026-10-31; lista completa de fusiones
  intermedias omitida aquí por brevedad — no hay pérdida de información: el detalle de cada tesis
  creada o matizada en esta ventana vive en 🎯 Tesis vigentes y el de cada Intuición en su propia
  sección, cada una con su propia fecha de "Actualizado"/lectura.)* Veintiocho corridas.
  **2026-08-01/02** — sin cambios sustanciales, ledger fijo en F-398.
  **2026-08-03** — el ledger creció de F-398 a F-468 (70 fuentes nuevas, dos iteraciones del node
  `tendencias-diseno-innovacion.md`): sumó tesis 25 (Root vs. Lemonade — combined ratio 91,4% vs.
  ~139%, la rentabilidad depende de disciplina de suscripción, no de la capa tecnológica); corrigió
  tesis 21 (retiró la cifra del "impuesto de verificación", una cadena de eco de cita sin fuente
  primaria — el dato real que sobrevive invierte el supuesto: más experiencia produce *menos*
  escrutinio del código de IA, no más); matizó tesis 7 (F-442 resultó ser el mismo estudio que ya
  sostenía la tesis vía F-23, no un respaldo independiente adicional). **2026-08-05** — sin cambios
  sustanciales en el tope (F-468); revisión profunda de `cronista` el mismo día (F-43, F-44, F-50,
  F-53, F-54) matizó tesis 10 sin cambiar su confianza y corrigió dos autorías mal atribuidas en
  `codice.md` (F-53, F-54). **2026-08-06** — sin cambios sustanciales en el tope; a pedido del
  usuario, diseñé el mecanismo de **"🧠 Intuición acumulada"** (lectura diaria de 3 fuentes al azar,
  orden por rigurosidad agotado A→E, registro en `research/lobo/fuentes_leidas_lobo.md`) y ejecuté su
  primera corrida (entradas 1-3: F-82, F-107, F-236). **2026-08-07** — segunda corrida de intuición
  (entradas 4-6: F-6, F-53, F-230). **2026-08-08/09** — tercera y cuarta corrida de intuición
  (entradas 7-9: F-220 anclaje, F-148 SASSI, F-66 micro-costing en salud; entradas 10-12: F-56 silent
  trial/distribution shift, F-55 diseño híbrido tipo 2, F-122 estándar IPDAS de ayudas de decisión).
  **2026-08-10** — poda de bitácora (consolidó la primera semana en una entrada resumida); quinta
  corrida de intuición (entradas 13-15: F-41 brecha de competencias en telesalud peruana, F-303 NDR de
  Figma impulsado por créditos de IA no por asientos, F-434 ambidestreza organizacional y sesgo de
  medición autoreportada) — matizó tesis 9 y conectó sin cambiar confianza con tesis 21/25.
  **2026-08-12** — sin cambios sustanciales en el ledger (F-468, brecha del 08-11 sin corrida); sexta
  corrida de intuición (entradas 16-18: F-91 espiral de selección adversa Blue Cross/Blue
  Shield/Harvard, F-111 omisión de privación socioeconómica en el Carr-Hill NHS, F-243 verificabilidad
  como condición para que explicar una IA rinda). El mismo día, revisión profunda de `cronista`
  (F-55 a F-59, estrategias de testeo del piloto farmacia+triage IA) corrigió dos autorías mal
  atribuidas en `codice.md` (F-55, F-57) y sumó a tesis 10 el matiz de que el silent trial carece de
  guías formales y el stepped-wedge tiene una controversia metodológica activa (Kotz et al. vs.
  Mdege/Hemming) — confianza sin cambio (Alta). **2026-08-13** — sin cambios sustanciales en el ledger
  (F-468, 141 fuentes 🟢A confirmadas); octava corrida de intuición (entradas 19-21: F-16 meta-análisis
  fundacional de nudging con su propio análisis de sensibilidad enterrado que anticipaba la crítica de
  Maier, F-151 RAGAS correlaciona ~0.55 con juicio humano, F-250 GUI vs. chatbot con veredictos opuestos
  por momento de la tarea). Ningún nivel de confianza de tesis bajó en toda la ventana; todo ajuste fue
  matiz, corrección de cita o suma de tesis nueva sobre evidencia que la refuerza.
  **2026-08-14** — sin cambios sustanciales en el ledger (F-468, 141 fuentes 🟢A por conteo de esa
  corrida); novena corrida de intuición (entradas 22-24: F-89 Pauly 1968 riesgo moral fundacional,
  F-21 DellaVigna & Linos desde ángulo distinto al de la revisión profunda de `cronista`, F-109 DiD
  de gatekeeping de atención primaria en China) — matizó tesis 2 y 9 sin cambiar confianza.
  **2026-08-15** — sin cambios sustanciales en el ledger (F-468, 134 fuentes 🟢A por conteo propio);
  décima corrida de intuición (entradas 25-27: F-92 diseño de cobertura como cuarto instrumento de
  selección de riesgo, F-218 intervalo de repaso óptimo que se encoge con el horizonte de retención,
  F-401 alfabetización en IA correlaciona con menor precisión de autocalibración) — ninguna tesis
  cambió de confianza.
  **2026-08-16** — sin cambios sustanciales en el ledger (F-468, 154 fuentes 🟢A por conteo de esa
  corrida); undécima corrida de intuición (entradas 28-30: F-97 ajuste de riesgo holandés por
  diagnóstico, F-143 divulgación repetida de datos, F-432 tasa real de fracaso de producto nuevo) —
  ninguna tesis cambió de confianza.
  **2026-08-17** — sin cambios sustanciales en el ledger (F-468); duodécima corrida de intuición
  (entradas 31-33: F-119 réplica activa de choice overload — luego identificada el 2026-09-16 como
  la misma fuente que F-120, ver corrección en la entrada de esa fecha —, F-180 comisión de
  intermediario como mecanismo de "market maker", F-198 Optum Rx creciendo por mezcla de producto
  no por más asegurados) — matizó el alcance de tesis 12, 16 y 17 sin tocar su confianza.
  **2026-08-18** — sin cambios sustanciales en el ledger (F-468); decimotercera corrida de
  intuición (entradas 34-36: F-141 pie-en-la-puerta sobrevive sin continuidad temática, F-100
  incentivo financiero de salud se disipa en ~3 meses sin plan de mantenimiento, F-150 BUS-11
  descompone la usabilidad de chatbot en cinco palancas casi independientes) — ninguna tesis
  cambió de confianza.
  **2026-08-19** — sin cambios sustanciales en el ledger (F-468, sexto día seguido); decimocuarta
  corrida de intuición (entradas 37-39: F-334 desconfianza en asegurador como vacío de información
  no veredicto formado, F-87 desaceleración de ganancias de esperanza de vida en los más viejos,
  F-428 indicador líder de Accenture empeorando pese a beat de ingresos) — matizó tesis 1 sin
  cambiar confianza; entrada 39 marcada como señal de vigilancia activa para tesis 16.
  **2026-08-20** — sin cambios sustanciales en el ledger (F-468, séptimo día seguido); decimoquinta
  corrida de intuición (entradas 40-42: F-147 PARADISE — el reconocimiento pesa más que el éxito de
  tarea en la regresión de satisfacción de un agente conversacional, F-176 el daño de publicidad de
  precio ambigua se concentra en quien ya desconfía, F-246 la sobreconfianza en una respuesta de IA
  es decisión estratégica costo-beneficio, no sesgo automático) — profundizó el riesgo de medir mal
  al agente conversacional y matizó tesis 1/15/18 sin cambiar confianza.
  **2026-08-21** — sin cambios sustanciales en el ledger (F-468, octavo día seguido; poda de la
  primera semana del bloque actual, 2026-08-01 a 2026-08-07, en un resumen); decimosexta corrida de
  intuición (entradas 43-45: F-449 combined ratio auditado de Root, Inc. combinado con reentreno de
  riesgo, F-338 consejo digital activo desplaza pesos de decisión más allá de la divulgación pasiva,
  F-222 framing sin magnitud fija — se debilita bajo presión de tiempo y se invierte según lo que
  está en juego) — acotó el alcance de tesis 25, 1 y 18 sin cambiar confianza.
  **2026-08-22** — sin cambios sustanciales en el ledger (F-468, noveno día seguido); decimoséptima
  corrida de intuición (entradas 46-48: F-121 Iyengar & Lepper 2000 — el estudio fundacional de
  choice overload empaqueta tres outcomes distintos bajo un titular, F-239 Roth et al. 2020 — el
  efecto de design thinking está mediado por empoderamiento psicológico genérico, no por la marca
  del método, F-355 Gotthardt et al. 2024 — Press Ganey mide experiencia percibida, no precisión
  clínica) — acotó el alcance de tesis 12, 21 y 9/10/23 sin cambiar confianza.
  **2026-08-23** — sin cambios sustanciales en el ledger (F-468, décimo día seguido); intuición
  entradas 49-51 (F-164 diseño óptimo de seguro paramétrico, F-125 Uncertainty Reduction Theory
  desplazada por Predicted Outcome Value Theory, F-175 ancla de precio concentrada en quien decide
  con presión/baja confianza) — acotaron tesis 4 y 15 sin cambiar confianza.
  **2026-08-24** — sin cambios sustanciales en el ledger (F-468, undécimo día seguido); decimonovena
  corrida de intuición (entradas 52-54: F-9 efecto nulo de divulgación parejo entre segmentos, F-329
  triaje que falla en dos direcciones simétricas, F-335 escala HITS de confianza de 11 ítems) — acotó
  tesis 1 y 10 sin cambiar confianza; dio herramienta operacional nueva (HITS) sin tesis numerada
  asociada. **2026-08-25** — sin cambios sustanciales en el ledger (F-468, duodécimo día seguido);
  vigésima corrida de intuición (entradas 55-57: F-237 comparación intra-industria diseño→desempeño
  financiero, F-238 efecto directo vs. moderador en capacidad diseño-ingeniería, F-349 mecanismo
  operativo del "dial" de EviCore para denegar reclamos sin que el asegurador cliente lo sepa) — acotó
  tesis 10, 21 y 23 sin cambiar confianza. **2026-08-26** — sin cambios sustanciales en el ledger
  (F-468, decimotercer día seguido); vigesimoprimera corrida de intuición (entradas 58-60: F-63
  viñetas de cola rara/aguda para validar seguridad de triage, F-178 contenido informativo vs.
  emocional condicionado por tier de precio, F-340 tiering de red dirige bien a clientes nuevos pero
  no rompe relaciones ya existentes) — acotó tesis 9, 10 y la conexión de material visual de venta
  consultiva sin cambiar confianza. **2026-08-27** — sin cambios sustanciales en el ledger (F-468,
  decimocuarto día seguido); vigesimosegunda corrida de intuición (entradas 61-63: F-154
  Importance-Performance Map Analysis en chatbots de seguros — el cuadrante que justifica inversión
  es confianza e influencia social, no la utilidad percibida, F-108 el ahorro de Direct Primary Care
  depende del incentivo al médico, no del canal de acceso, F-225 la fluidez de procesamiento tiene
  un reverso deliberado — dificultad metacognitiva activa escrutinio analítico) — acotó tesis 1, 9,
  10, 17, 18 y 23 sin cambiar confianza. **2026-08-28** — sin cambios sustanciales en el ledger (F-468,
  decimoquinto día seguido); vigesimotercera corrida de intuición (entradas 64-66: F-43 commonality/
  typicality como mecanismo formal de precisión de symptom-checker, F-36 OR=29 como regla de compuerta
  incumplida no sesgo conductual gradual, F-339 veredicto agregado "sin efecto adverso sistemático" que
  promedia un outcome negativo saliente con otros neutrales) — acotó tesis 9, 10 y 23 sin cambiar
  confianza.
  **2026-09-01** — sin cambios sustanciales en el ledger (F-468); corrida de intuición
  (🔵B) sin cambio de confianza en tesis. **2026-09-03** — ledger en F-468, sin cambios; corrida de intuición (🔵B), sin cambio de confianza en tesis. **2026-09-04** — corrida diaria sin novedad sustancial; intuición (🔵B), sin cambio de confianza en tesis (fusionado al resumen el 2026-10-04). **2026-09-05** — corrida de intuición (🔵B), sin cambio de confianza en tesis. **2026-09-06** — corrida de intuición, sin cambio de confianza en tesis (fusionado al resumen el 2026-10-06). **2026-09-07** — corrida diaria de refinamiento, sin cambio de confianza en tesis (fusionado al resumen el 2026-10-07).
- **2026-10-05 a 2026-10-15** — *(Resumida el 2026-11-11 y ampliada el 11-12, el 11-13, el 11-14, el 11-15, el 11-16, el 11-17, el 11-18, el 11-19, el 11-20, el 11-21, el 11-22, el 11-23, el 11-24, el 11-25, el 11-26, el 11-27 el 11-28, el 11-29, el 11-30, el 12-01, el 12-02, el 12-03, el 12-04 y el 12-05 al salir de la ventana de ~30 días; el detalle de cada
  heurística vive en 🧠 Intuición acumulada.)* Ocho corridas diarias. **Ledger:** 528 filas hasta el 10-07; el
  10-08 lo leí en 800 filas (F-1 a F-801; F-734 retirado), con cuatro bloques nuevos: cierre de la iteración 5 de
  tendencias de diseño e innovación (F-529 a F-541), convergencia psicología-economía-IA (F-543 a F-645), fenómenos
  psicológicos (F-647 a F-741) y Fenómeno El Niño (F-742 a F-801). **Tesis:** el 10-08 nacieron la tesis 26 (El
  Niño 2026-27: el hueco de RIMAC es la liquidez del hogar y se cubre por canal B2B2C; confianza Media-alta en que
  el seguro indexado directo al cliente no escala, Media en la vía B2B2C, Baja en el tamaño) y la tesis 27 (las
  muestras sintéticas hechas con modelos de lenguaje ordenan hipótesis, no estiman efectos; confianza Media).
  Ninguna confianza previa cambió; el 10-11 dos estudios de desastres (F-751, F-753) apoyaron la tesis 26 sin
  subirla; el 10-12 no hubo fuentes nuevas. **Intuición:** entradas 175 a 198. El nivel 🟢A se agotó el 10-07 y se reabrió el 10-08 con 144
  pendientes por la ampliación del ledger. **Pendientes para `cronista` que dejé anotados:** autoría de F-490 (el
  artículo es de Bai y otros), revista de F-519 (*Journal of Advertising Research*), autores de F-514, F-524 y
  F-525, autoría sin confirmar de F-738, y F-707 sin las réplicas de 2016. **2026-10-13 (sumado el 11-13):** sin
  fuentes nuevas ni cambios de confianza; entradas 199 a 201 (el choque en la gestación deja huella años después;
  una réplica de campo confirma el mensaje, no la versión sofisticada; el priming de la vejez no se replica). **2026-10-14 (sumado el 11-14):** sin fuentes nuevas ni cambios de confianza; entradas 202 a 204 (la brecha pagar-vender cambia con el procedimiento; el priming de la taza caliente no se replica; la IA ayuda dentro de su frontera y daña fuera). **2026-10-15 (sumado el 11-15):** sin fuentes nuevas ni cambios de confianza; entradas 205 a 207 (la tarea absorbe y lo evidente no se ve; bouba/kiki robusto entre lenguas pero sin paso a decisiones; el vínculo clima-conflicto depende del modelo). **2026-10-16 (sumado el 11-16):** el ledger creció a 845 filas (F-1 a F-1110) con el node de lealtad, gamificación y recompensas en retail (F-1066 a F-1110); nació la tesis 28 (el programa bien diseñado mueve la compra más que el juego; confianza Media-baja); ninguna confianza previa cambió; entradas 208 a 210 (Asch replica con 33%; el malvavisco pierde la mitad del efecto; el retorno de un programa de umbral depende de quién canjea); pendiente para `cronista`: título y revista de F-1075. **2026-10-17 (sumado el 11-17):** sin fuentes nuevas ni cambios de confianza; entradas 211 a 213 (el nulo de 17 laboratorios con protocolo fijo pesa más que el original; una muestra sintética acierta la media y falla la dispersión; un estudio de caso dice qué falló, no cuánta demanda hay). **2026-10-18 (sumado el 11-18):** sin fuentes nuevas ni cambios de confianza; entradas 214 a 216 (la demanda tras un siniestro se abre ~10% y se apaga; el canje de recompensas es observacional; la IA persuade con hechos no siempre exactos); pendiente para `cronista`: título y DOI de F-1073. **2026-10-19 (sumado el 11-19):** sin fuentes nuevas ni cambios de confianza; entradas 217 a 219 (el recuerdo del dolor sigue al pico y al final; el diseño escalonado evalúa lo ya desplegado; el efecto del rojo no sobrevive a las réplicas); pendiente para `cronista`: F-679 sin el meta-análisis de Gnambs (2020). **2026-10-20 (sumado el 11-20):** sin fuentes nuevas ni cambios de confianza; entradas 220 a 222 (un juego en la tienda puede restar si el cliente no entra; un marco de conducta de máquinas ordena preguntas, no prueba nada; el guion del experimento de Stanford indujo la conducta); corrección de autoría en F-1082 (Högberg, Shams y Wästlund). **2026-10-21 (sumado el 11-21):** sin fuentes nuevas ni cambios de confianza; entradas 223 a 225 (el priming de la caminata depende de lo que espera el experimentador; lo universal y lo local conviven en la asociación color-emoción; la replicabilidad vive en el efecto, no en la muestra); pendiente para `cronista`: confirmar el resultado del anclaje de F-713. **2026-10-22 (sumado el 11-22):** sin fuentes nuevas ni cambios de confianza; entradas 226 a 228 (el verbo de la pregunta moldea el recuerdo; medir la completitud de un modelo antes de afinarlo; clima y brotes sirven de alerta temprana, no de tarifa); pendiente para `cronista`: F-732 sin la réplica conceptual fallida de 2017, F-568 sin cifras verificadas. **2026-10-23 (sumado el 11-23):** sin fuentes nuevas ni cambios de confianza; entradas 229 a 231 (la conformidad varía con cultura y época; el guion de Milgram fue improvisado y una réplica llega solo a 150 V; el choque temprano daña por ingreso y dieta); pendiente para `cronista`: año de F-746. **2026-10-24 (sumado el 11-24):** sin fuentes nuevas ni cambios de confianza; entradas 232 a 234 (el efecto espectador se atenúa con peligro claro; un diálogo con IA bajó ~20% la creencia conspirativa durante dos meses; la gamificación rinde menos que el cupón en el pico pero deja efecto al retirarla); pendiente para `cronista`: F-659 sin el subgrupo de emergencias peligrosas, F-586 sin cómo se verificó la exactitud de la IA. **2026-10-25 (sumado el 11-25):** sin fuentes nuevas ni cambios de confianza; entradas 235 a 237 (el Stroop es sólido en laboratorio y no es palanca de negocio; las correspondencias entre sentidos son hipótesis de diseño; la sequía se asocia a más violencia de pareja); pendiente para `cronista`: conteo de hallazgos de F-687 y cifras de F-758. **2026-10-26 (sumado el 11-26):** sin fuentes nuevas ni cambios de confianza; entradas 238 a 240 (la IA que produce más no prueba que se comprenda más; el lego sigue más el consejo algorítmico y el experto menos; el progreso dotado sin cifras confirmadas ni réplica); pendiente para `cronista`: cifras y volumen de F-1066. **2026-10-27 (sumado el 11-27):** sin fuentes nuevas ni cambios de confianza; entradas 241 a 243 (la IA generativa ayuda sobre todo al novato; el modelo que imita al público falla con grupos concretos; la tasa de canje mide a quien participa, no el efecto); pendiente para `cronista`: autores, año y DOI de F-1079 y el número de agentes de F-580. **2026-10-28 (sumado el 11-28):** sin fuentes nuevas ni cambios de confianza; entradas 244 a 246 (la mera exposición tiene forma de U invertida; el efecto IKEA se replica en dirección, no en magnitud; El Niño de 1997-98 frenó el crecimiento infantil en Tumbes). **2026-10-29 (sumado el 11-29):** sin fuentes nuevas ni cambios de confianza; entradas 247 a 249 (el cierre de una experiencia dolorosa mejora el recuerdo; el power posing sobrevive solo en ánimo declarado; Milgram en Polonia con tope de 150 V); pendiente para `cronista`: réplicas de F-698 y tope de 150 V en F-652. **2026-10-30 (sumado el 11-30):** sin fuentes nuevas ni cambios de confianza; entradas 250 a 252 (el efecto señuelo no aparece cuando el producto se experimenta; el liderazgo dio a los guardias de Stanford una causa; las advertencias frenan la desinformación solo a veces); pendiente para `cronista`: respuesta de Huber, Payne y Puto (2014) en F-729 y réplica de 2020 en F-658. **2026-10-31 (sumado el 12-01):** sin fuentes nuevas ni cambios de confianza; entradas 253 a 255 (el «tiempo lento» del miedo es memoria, no percepción; Milgram como seguidismo comprometido; el efecto de lealtad mezcla autoselección y se erosiona en 6-9 meses); pendientes para `cronista`: autores de F-1076 (Meyer-Waarden y Benavent) y la crítica de Arstila (2012) en F-670. **2026-11-01 (sumado el 12-02):** sin fuentes nuevas ni cambios de confianza; entradas 256 a 258 (una muestra sintética parece representativa si responde casi al azar; un predictor que acierta genera hipótesis, no explica; las poses de poder sobreviven solo en lo declarado); pendientes para `cronista`: número de modelos de F-560 y réplicas de F-695. **2026-11-02 (sumado el 12-03):** sin fuentes nuevas ni cambios de confianza; entradas 259 a 261 (un modelo replica el promedio de un experimento pero puede distorsionar la dispersión; una réplica ciega sube lo declarado, no la conducta; la letra difícil no mejora el razonamiento); pendientes para `cronista`: número de participantes de F-741 y control de memorización de F-545. **2026-11-03 (sumado el 12-04):** sin fuentes nuevas ni cambios de confianza; entradas 262 a 264 (datos sesgados producen modelos sesgados; delegar por metas vagas sube la trampa; la gente abandona al algoritmo tras su primer error visible); pendientes para `cronista`: cita completa de F-579 y primer autor de F-567. **2026-11-04 (sumado el 12-05):** sin fuentes nuevas ni cambios de confianza; entradas 265 a 267 (la membresía ata por la cuota pagada: separar valor real de costo hundido; la carga mental cambia el tiempo percibido según si se avisó; sonreír mueve poco la emoción); pendientes para `cronista`: d = 0,20 en F-701 y título exacto de F-1080.

- **2026-11-05** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 78 pendientes → 75 tras hoy):** sorteo F-663, F-757 y F-546, leídas vía `WebSearch` (abstracts, repositorios y prensa; lectura débil, declarada). Entradas 268 (la disonancia cognitiva no replicó en 39 laboratorios: no diseñar compromisos sobre esa teoría), 269 (un vínculo clima-conflicto en disputa pide un plan con escenarios para ambos lados) y 270 (el ensayo de «IA reemplaza participantes» era más cauto que su titular: usar muestras sintéticas para pilotear). Bitácora sin podar: sigue por encima de 30 días desde 2026-10-05; pendiente resumirla en una corrida aparte.

- **2026-11-06** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 75 pendientes → 72 tras hoy):** sorteo F-669, F-692 y F-1070, leídas vía `WebSearch` (fichas, abstracts y resúmenes de autores; lectura débil, declarada). Entradas 271 (la emoción acelera el reloj interno, pero no se separa de la atención: medir tiempo real y recordado), 272 (una crítica teórica pide predicciones comprobables antes de diseñar sobre «el cuerpo influye») y 273 (el programa de lealtad mueve al cliente ligero, no al intensivo; mirar el tercer mes). Pendiente para `cronista`: F-669, confirmar el DOI en el artículo; F-1070, el dato de «tres meses» viene del blog de la autora, no del artículo. Bitácora sin podar: sigue por encima de 30 días desde 2026-10-05; pendiente resumirla en una corrida aparte. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-07** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 72 pendientes → 69 tras hoy):** sorteo F-723, F-739 y F-551, leídas vía `WebSearch` (abstracts, resúmenes y comentarios; lectura débil, declarada). Entradas 274 (la aversión a la pérdida no está probada como regla general; parte es inercia), 275 (el seguimiento del malvavisco salió de pocos niños de Stanford y la réplica grande lo encogió) y 276 (un modelo de lenguaje acierta lo estándar y falla con variaciones mínimas). Pendiente para `cronista`: F-739 no recoge la réplica de Watts, Duncan y Quan (2018, *Psychological Science*); F-723, confirmar en el artículo las réplicas de Simonson-Kivetz y Higgins-Liberman. Bitácora sin podar: sigue por encima de 30 días desde 2026-10-05; pendiente resumirla en una corrida aparte. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-08** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 68 pendientes → 65 tras hoy):** sorteo F-714, F-750 y F-686, leídas vía `WebSearch` (abstracts, fichas y resúmenes; lectura débil, declarada). Entradas 277 (Many Labs 2: el efecto pesa más que la muestra; la mitad se sostuvo y el tamaño típico cayó de 0,60 a 0,15), 278 (los incendios de 1997 en Indonesia dejaron ~15.600 niños faltantes, sobre todo por exposición en el útero y en zonas pobres) y 279 (separar estímulo y persona exige varios estímulos). Pendiente para `cronista`: F-714, la ficha no recoge el 32% de réplicas en dirección contraria ni la caída de d = 0,60 a 0,15; F-686, confirmar en el artículo el rango de estímulos (hasta 14). Bitácora sin podar: sigue por encima de 30 días desde 2026-10-05; pendiente resumirla en una corrida aparte. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-09** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 65 pendientes → 62 tras hoy):** sorteo F-660, F-540 y F-800, leídas vía `WebSearch` (resúmenes, fichas y comentarios; lectura débil, declarada). Entradas 280 (en conflictos reales grabados por cámaras, casi siempre alguien interviene), 281 (el «70% de cambios fracasa» no tiene respaldo: es un eco de cita) y 282 (el seguro indexado agrícola no se vende solo; pide subsidio, mejor medición y paquete con crédito). Pendiente para `cronista`: F-660, la ficha no recoge el límite de muestra (solo centros urbanos); F-800, confirmar el DOI 10.1146/annurev-resource-100516-053352. Bitácora sin podar: sigue por encima de 30 días desde 2026-10-05; pendiente resumirla en una corrida aparte. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-10** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 62 pendientes → 59 tras hoy):** sorteo F-667, F-722 y F-597, leídas vía `WebSearch` (resúmenes, fichas y metadatos; lectura débil, declarada). Entradas 283 (parte de la ley de Vierordt la produce el protocolo experimental), 284 (la brecha entre pagar y vender sobrevivió a una réplica con entrenamiento) y 285 (las simulaciones con modelos de lenguaje sirven para explorar, no confirmar). Bitácora sin podar: sigue por encima de 30 días; pendiente resumirla en una corrida aparte. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-11** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 58 pendientes → 55 tras hoy, según el recuento contra `fuentes_leidas_lobo.md`):** sorteo F-702, F-737 y F-703, leídas vía `WebSearch` (resúmenes, fichas y atlas de réplicas; lectura débil, declarada). Entradas 286 (sonreír a propósito sube poco la felicidad declarada; el método discreto del lápiz no lo prueba), 287 (elegir el boleto no crea ilusión de control en 17 experimentos con 10.825 personas) y 288 (el portapapeles pesado no sube la importancia percibida: d = 0,03 en la réplica grande). Matiz de negocio, como instinto: las dos razones clásicas para dejar que el cliente «arme su póliza» (ilusión de control y efecto IKEA) son más débiles de lo que se cita; el configurador debe justificarse por conversión medida, no por esos efectos. Pendiente para `cronista`: F-737 no recoge la refutación de Klusowski, Small y Simmons (2021) ni el volumen y páginas (32(2), 311-328, sin confirmar en fuente oficial); F-702, las fichas discrepan en el número de la revista (6(12), pp. 1731-1742, es la más repetida). **Poda hecha:** 10-05 a 10-11 fusionados en un resumen; la Bitácora diaria cubre 2026-10-12 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-12** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 55 pendientes → 52 tras hoy, contando solo las fichas cuya calificación es 🟢A):** sorteo F-674, F-691 y F-572, leídas vía `WebSearch` (resúmenes, prensa y fichas; los sitios de los autores y los repositorios no cargan en esta sesión; lectura débil, declarada). Entradas 289 (una barra de progreso animada acorta la espera percibida; sirve para esperas de segundos, no de días), 290 (que algo se active no prueba que cause el resultado; se prueba quitándolo) y 291 (los sesgos de un modelo de lenguaje caducan con la versión). Matiz de negocio, como instinto: para `lapuerta`, un modelo más nuevo no es por fuerza mejor simulando clientes, porque puede haber dejado de cometer los errores que el cliente real comete; conviene fijar la versión del modelo y volver a calibrar al cambiarla. Pendiente para `cronista`: el DOI de F-674 aparece en una búsqueda como 10.1145/1753326.1753552 y la ficha dice …1753556; sin confirmar en la fuente oficial, no lo toqué. **Poda hecha:** el 10-12 pasó al resumen; la Bitácora diaria cubre 2026-10-13 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-13** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 52 pendientes → 49 tras hoy, contando solo las fichas cuya calificación es 🟢A):** sorteo F-685, F-591 y F-577, leídas vía `WebSearch` (resúmenes, fichas y prensa; los sitios de las revistas y PubMed Central no resuelven en esta sesión; lectura débil, declarada). Entradas 292 (un promedio puede esconder dos grupos estables: mirar la distribución antes de usarlo), 293 (un catálogo de usos de IA es mapa para pilotos, no prueba de ahorro) y 294 (el puntaje de un modelo no dice el mecanismo: puede fallar por cautela o acertar por sesgo). Matiz de negocio, como instinto: al evaluar un agente conversacional, sumar a la prueba de aciertos una prueba de «compromiso», es decir, cuántas veces el agente sabe la respuesta y no la da; ese costo no aparece en las métricas de exactitud. Pendiente para `cronista`: F-591, el autor publicó actualizaciones en 2024 y 2025 que la ficha no recoge; F-685, la ficha no menciona el segundo experimento (ocho estímulos nuevos, +18 puntos con opciones cerradas). **Poda hecha:** el 10-13 pasó al resumen; la Bitácora diaria cubre 2026-10-14 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-14** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 49 pendientes → 46 tras hoy, contando solo las fichas cuya calificación es 🟢A):** sorteo F-748, F-747 y F-564, leídas vía `WebSearch` (resúmenes, fichas y prensa; lectura débil, declarada). Entradas 295 (atar un producto climático solo a las enfermedades donde el vínculo con El Niño está probado), 296 (El Niño 1997-98 duplicó los ingresos de niños por diarrea en Lima, +8% por grado; el costo de salud se mide por día y por grado) y 297 (cambiar la instrucción para ver si un modelo imita la decisión o recuerda el examen). Matiz de negocio, como instinto: dos de las tres lecturas refuerzan la tesis 26 con dato peruano, pero ambas miden salud infantil y costo hospitalario; el hueco grande sigue siendo la liquidez del hogar, que ninguna de las dos mide. Para un piloto de prevención ante El Niño 2026-27, el disparador más barato es el pronóstico de anomalía de temperatura en invierno, no el evento declarado. Pendiente para `cronista`: F-564 tiene autores y título incompletos; las fuentes de prensa dan «Liu, W. y Ding, N., *Can Centaur truly simulate human cognition?*, National Science Open 5, 20250053», con año 2025 o 2026 según la fuente; sin confirmar en la página oficial, no lo toqué. **Poda hecha:** el 10-14 pasó al resumen; la Bitácora diaria cubre 2026-10-15 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-15** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 46 pendientes → 43 tras hoy):** sorteo F-688, F-699 y F-573, leídas vía `WebSearch` (resúmenes, informes de réplica y fichas; lectura débil, declarada). Entradas 298 (un efecto robusto en el promedio puede ser inútil para clasificar personas: pedir fiabilidad test-retest antes de segmentar), 299 (la sonrisa forzada solo funcionó sin cámara: preguntar si un efecto sobrevive cuando el cliente se sabe observado) y 300 (GPT-3.5 muestra anclaje, encuadre y dotación como las personas: auditar al agente de IA con esas trampas). Matiz de negocio, como instinto: segmentar clientes por «sesgos» medidos con una prueba corta es frágil; la variable de sesgo del presente en `lapuerta` merece una pregunta abierta sobre su estabilidad. Pendiente para `cronista`: F-699 no recoge la réplica de 17 laboratorios (Wagenmakers y otros, 2016) ni el estudio de la cámara (Noah, Schul y Mayo, 2018); F-573, confirmar en el artículo publicado el estudio de anclaje. **Poda hecha:** el 10-15 pasó al resumen; la Bitácora diaria cubre 2026-10-16 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-16** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 43 pendientes → 40 tras hoy):** sorteo F-718, F-544 y F-654, leídas vía `WebSearch` (resúmenes, fichas y secundarias; lectura débil, declarada; `arxiv.org` y `ideas.repec.org` no abren desde la sesión). Entradas 301 (la memoria del cliente pesa el peor momento y el cierre, no la duración, aunque el promedio también cuenta), 302 (una muestra sintética imita bien al subgrupo promedio de Estados Unidos; la fidelidad se prueba en cada segmento) y 303 (en Milgram la gente se planta en el primer pedido de parar; en retención, el primer reclamo es el punto de quiebre). Matiz de negocio, como instinto: la validación de `lapuerta` compara marginales; la idea de fidelidad por subgrupo sugiere comparar también relaciones por segmento contra una muestra real. Pendiente para `cronista`: F-718 sin DOI en la ficha (10.1016/j.obhdp.2022.104149, visto en fichas bibliográficas; verificar contra el resumen oficial); F-718 no recoge que el promedio predice igual que el pico y el final. **Poda hecha:** el 10-16 pasó al resumen; la Bitácora diaria cubre 2026-10-17 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-17** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 40 pendientes → 37 tras hoy):** sorteo F-735, F-683 y F-690, leídas vía `WebSearch` (resúmenes, fichas y reseñas; lectura débil, declarada; los PDF de autor y las copias en gwern.net, stafforini.com e isle.hanover.edu no abren desde la sesión). Entradas 304 (la impaciencia medida mezcla desconfianza en el pago, falta de liquidez y preferencia pura; cada una pide una jugada distinta), 305 (la mitad no nota que le cambiaron al interlocutor; al pasar de bot a humano se protege el contexto, no la cara) y 306 (la cognición encarnada son seis tesis con respaldo desigual; la útil para seguros es la de descargar memoria en la pantalla). Matiz de negocio, como instinto: con la entrada 298 ya son dos lecturas que piden revisar la variable de sesgo del presente de `lapuerta`; la pregunta concreta es si conviene separarla en confianza en el pago y liquidez. No cambia ninguna confianza porque es inferencia mía, no evidencia nueva. Pendiente para `cronista`: F-683 no registra el tamaño de muestra (chico, según reseñas) ni la segunda condición con trabajadores de construcción; verificar en el texto completo. **Poda hecha:** el 10-17 pasó al resumen; la Bitácora diaria cubre 2026-10-18 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-18** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 37 pendientes → 34 tras hoy; F-149 y F-457 tienen rigor mixto y quedan fuera del sorteo A):** sorteo F-671, F-1068 y F-651, leídas vía `WebSearch` (resúmenes, fichas, nota de la APA y comentarios; lectura débil, declarada; el texto completo de F-1068 está cerrado). Entradas 307 (lo distinto se siente más largo, pero en milisegundos: no estirar el hallazgo a una espera de días), 308 (el programa de lealtad compra conducta, no actitud: la renovación comprada no repara la desconfianza) y 309 (una réplica cortada en un punto seguro mide un indicador temprano y presta el resto: igual que un piloto que proyecta la venta desde el clic). Matiz de negocio, como instinto: la entrada 308 sugiere que la tesis 28 (lealtad) debería medir recomendación además de renovación; no cambia su confianza porque el meta-análisis ya la sostenía. Pendiente para `cronista`: F-1068 no registra los coautores (vi a O'Rourke en las fichas; el resto lo recuerdo sin verificar) ni que solo había 8 efectos de intención de compra; F-671 no recoge la explicación rival de la contracción de lo repetido (Pariyadath y Eagleman). **Poda hecha:** el 10-18 pasó al resumen; la Bitácora diaria cubre 2026-10-19 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-19** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 34 pendientes → 31 tras hoy):** sorteo F-709, F-574 y F-704, leídas vía `WebSearch` (resúmenes, fichas, notas de prensa y una reseña abierta; lectura débil, declarada; los PDF en psychology.unt.edu y discovery.ucl.ac.uk no abren desde la sesión). Entradas 310 (si los defensores de un efecto diseñan la prueba y da cero, no es palanca de diseño: el agotamiento del ego no justifica acortar formularios; la fatiga declarada sí parece moderar), 311 (un modelo de lenguaje se equivoca de otra forma que una persona: clasificar sus errores antes de usarlo para simular clientes) y 312 (antes de culpar a la muestra, verificar que el efecto exista; las interacciones rasgo-tratamiento son lo primero que se cae). Matiz de negocio, como instinto: la entrada 312 pide cautela con cualquier segmentación que dependa de que un mensaje funcione «solo en cierto tipo de cliente»; toca la tesis 19 sin cambiar su confianza. Pendiente para `cronista`: F-574 no registra las tasas de acierto por modelo (GPT-4 ~69%, Claude 2 55%) ni que la mayoría de errores no fueron sesgos humanos; F-704 no registra cuántos de los diez efectos se replicaron (verificar en el texto completo). **Poda hecha:** el 10-19 pasó al resumen; la Bitácora diaria cubre 2026-10-20 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-20** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 31 pendientes → 28 tras hoy):** sorteo F-1067, F-719 y F-656, leídas vía `WebSearch` (fichas, resúmenes y prensa; lectura débil, declarada). Entradas 313 (un avance regalado acelera la meta si se siente real y se mide en proporción; tras el canje hay que reabrir meta), 314 (la repetición construye simpatía, no comprensión: más avisos no cierran la desconfianza) y 315 (quien no cree el escenario obedece más: una prueba sin nada en juego infla la aceptación). Matiz de negocio, como instinto: la entrada 315 refuerza el límite de la tesis 27 (muestras sintéticas) y el de cualquier piloto que mida aceptación sin consecuencia real; no cambia su confianza porque es inferencia mía. **Corrección al ledger (excepción permanente de metadatos):** F-1067 tenía la revista como «no confirmada»; la ficha de Columbia Business School la confirma: *Journal of Marketing Research* 43(1), 2006, pp. 39-58. La URL sigue marcada como no verificada (cambiarla requiere autorización). Pendiente para `cronista`: F-719 no registra el meta-análisis de Bornstein (1989, r ≈ 0,26); F-656 no registra la réplica crítica «True believers?». **Poda hecha:** el 10-20 pasó al resumen; la Bitácora diaria cubre 2026-10-21 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-21** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 28 pendientes → 25 tras hoy; F-149 y F-457 siguen fuera del sorteo por tener calificación mixta):** sorteo F-1077, F-1072 y F-710, leídas vía `WebSearch` (resúmenes oficiales, catálogos, reseñas y prensa; lectura débil, declarada). Entradas 316 (bajar de nivel a un cliente cuesta más lealtad de la que gana subirlo: diseñar la salida antes que los niveles), 317 (un mensaje push puede subir más el canje que la venta: medir el costo del premio) y 318 (la fama de un estudio mide novedad, no solidez: pedir muestra y réplica antes que el nombre de la revista). Matiz de negocio, como instinto: las entradas 316 y 317 afinan el borde de la tesis 28 (lealtad): un programa bien diseñado incluye cómo se pierde un beneficio y cuánto cuesta el canje que genera; no cambia su confianza Media-baja porque las dos fuentes ya la sostenían. La 316 toca también la tesis 7 (telemática): retirar un descuento por conducta se vive como pérdida. **Correcciones al ledger (excepción permanente de metadatos):** F-1072 llevaba iniciales no verificadas y la revista inferida; el resumen oficial y EconPapers confirman a Suzanne Bies, Bart J. Bronnenberg y Els Gijsbrechts, *International Journal of Research in Marketing* 38(4), 2021, pp. 877-899, DOI 10.1016/j.ijresmar.2021.02.001. F-1077 no tenía volumen ni páginas: *Journal of Marketing* 73(3), 2009, pp. 69-85, DOI 10.1509/jmkg.73.3.69. **Pendiente para `cronista`:** el resumen de F-1072 dice que «los mensajes repetidos pierden efecto o dañan»; el resumen oficial solo reporta efectos positivos en gasto y más fuertes en canje, sin mencionar daño. Corregir el hallazgo requiere autorización. **Poda hecha:** el 10-21 pasó al resumen; la Bitácora diaria cubre 2026-10-22 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-22** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 25 pendientes → 22 tras hoy; F-149 y F-457 siguen fuera del sorteo por tener calificación mixta):** sorteo F-571, F-799 y F-792, leídas vía `WebSearch` (resúmenes, reportes de trabajo y fichas; lectura débil, declarada). Entradas 319 (un modelo de lenguaje más coherente que las personas es mal espejo del cliente, y su coherencia cae al cambiar cómo se dice el precio), 320 (si bajar el precio no masifica, el freno es confianza y liquidez: la oferta de alguien de confianza subió la demanda ~36%) y 321 (el mismo seguro protege comida en el hogar pobre y patrimonio en el menos pobre). Matiz de negocio, como instinto: las entradas 320 y 321 afinan la tesis 26 (El Niño): el canal B2B2C se justifica por confianza y momento de cobro, no solo por costo, y la promesa debe cambiar según qué sacrificaría el hogar. No sube su confianza porque F-799 y F-792 ya la sostenían. La entrada 319 suma un mecanismo a la tesis 27 (muestras sintéticas) sin cambiar su confianza Media. **Pendiente para `cronista`:** F-571 no dice que el modelo probado fue GPT-3.5 Turbo (los resultados caducan con la versión). F-792 dice «sin magnitudes»; los resúmenes NBER dan 96 puntos menos de venta de activos y 49 menos de recorte de comidas (versión 2018), con cifras que cambiaron entre borradores; agregarlas al hallazgo requiere autorización. Metadatos de las tres fichas verificados; no hubo correcciones. **Poda hecha:** el 10-22 pasó al resumen; la Bitácora diaria cubre 2026-10-23 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-23** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 22 pendientes → 19 tras hoy):** sorteo F-598, F-653 y F-575, leídas vía `WebSearch` (resúmenes, PMC, preprints y comentarios críticos; lectura débil, declarada). Entradas 322 (un panel online ya no prueba que respondió una persona: el agente de IA aprueba el 99,8% de los controles de atención), 323 (la obediencia promedio de Milgram fue 43,6%, no 65%, y la movieron ocho rasgos de la situación) y 324 (que un modelo resuelva una prueba de «leer la mente» no prueba que entienda al cliente; probar con casos reformulados). Matiz de negocio, como instinto: la entrada 322 abre un riesgo nuevo para la tesis 27 (muestras sintéticas): el dato humano con que se calibra también puede estar contaminado por agentes. Para `lapuerta` esto favorece el microdato oficial y la conducta propia sobre los paneles abiertos. No cambia la confianza Media porque F-598 prueba factibilidad, no prevalencia. **Pendiente para `cronista`:** F-598 no recoge las críticas que dicen que el estudio prueba factibilidad y no escala (Research Live; APS Observer, con Sulik y Litman); F-575 no registra la crítica de Ullman (2023) aunque el hallazgo la menciona, ni que el 75% está confirmado solo en el preprint; F-653 aclara que el 43,6% es de 21 de las 23 condiciones. Metadatos de las tres fichas verificados; no hubo correcciones. **Poda hecha:** el 10-23 pasó al resumen; la Bitácora diaria cubre 2026-10-24 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-24** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 19 pendientes → 16 tras hoy):** sorteo F-694, F-724 y F-666, leídas vía `WebSearch` (resúmenes oficiales, PMC, preprint y comentarios; lectura débil, declarada). Entradas 325 (la compresa caliente no vuelve generosa a la gente: tres laboratorios, 861 personas, efecto nulo y al revés), 326 (la aversión a la pérdida existe pero se achica con el conocimiento del atributo; pesa más en el novato y en el mayor) y 327 (una espera se juzga contra las esperas previas; la consistencia del servicio pesa más que el récord). Matiz de negocio, como instinto: la entrada 326 queda en disputa con la 274 (inercia como explicación). No toca la confianza de la tesis 14, pero sugiere que el encuadre en pérdidas rinde más en el segmento con baja educación financiera, que en Perú es la mayoría. **Pendiente para `cronista`:** F-694 no recoge la respuesta de Williams ni la réplica bayesiana posterior (Chabris y otros, 2019, DOI 10.1027/1864-9335/a000361), que no está en el ledger; F-724 podría anotar que la muestra de autos es de 360 compradores y que el efecto del conocimiento es por atributo. Metadatos de las tres fichas verificados; no hubo correcciones. **Poda hecha:** el 10-24 pasó al resumen; la Bitácora diaria cubre 2026-10-25 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-25** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 16 pendientes → 13 tras hoy; F-149 y F-457 siguen fuera del sorteo por calificación mixta):** sorteo F-681, F-581 y F-662. F-581 se leyó en el texto del documento de trabajo (lectura media); F-662 y F-681 solo por resúmenes, porque los sitios del texto completo no están permitidos en la red de esta sesión (lectura débil, declarada). Entradas 328 (un pago chico puede hacer creer en lo hecho y uno grande solo compra la conducta, pero el clásico es frágil), 329 (la IA generativa acelera tareas cerradas y el 68% entrega el primer borrador sin editar; medir con el contexto real) y 330 (los principios de agrupamiento visual son sólidos y sus explicaciones viejas no; diseñar con el fenómeno). Matiz de negocio, como instinto: la entrada 329 suma un argumento a la tesis 10 (no sobreclamar precisión): si el usuario pega el borrador sin revisar, la calidad del sistema es la del modelo, y en seguros el error de contenido es el costo. La entrada 330 da a la tesis 12 un mecanismo de percepción. No sube ninguna confianza: son fuentes de otros dominios. **Pendiente para `cronista`:** F-662 debería anotar las exclusiones posteriores al tratamiento y la cifra del grupo de US$20, que difiere entre fuentes secundarias (−0,05 frente a −0,50); F-581 no registra que 68% de los tratados entregó el texto sin editar, el límite de tareas sin contexto ni el seguimiento de adopción (33% frente a 18%); el «n=453» no lo confirmé (la nota del MIT dice «más de 400»). Metadatos de las tres fichas verificados; no hubo correcciones. **Poda hecha:** el 10-25 pasó al resumen; la Bitácora diaria cubre 2026-10-26 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-26** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 13 pendientes → 10 tras hoy):** sorteo F-725, F-1069 y F-712, leídas vía `WebSearch` (resúmenes, PMC, repositorios y prensa; lectura débil, declarada). Entradas 331 (el peso de la pérdida depende del rango de montos que se muestra; la atenuación resiste, la inversión no replicó), 332 (un programa de lealtad mide siete veces menos efecto al corregir que los leales se afilian solos) y 333 (de cien réplicas, la fuerza de la evidencia original y lo sorprendente del resultado predicen qué resiste; el efecto replicado mide la mitad). Matiz de negocio, como instinto: la entrada 332 le da a la tesis 28 (lealtad) su cifra más dura —la mayor parte del efecto aparente es selección—, sin subir su confianza porque no hay prueba en Perú. La 331 suma una cuarta lectura que dice que la aversión a la pérdida cambia de tamaño con el contexto: la tesis 14 no cambia, pero ningún producto debe fijar un coeficiente. **Pendiente para `cronista`:** F-725 debería anotar la crítica de André y de Langhe (2021), la respuesta de los autores y la réplica que no logró la inversión; F-712 podría anotar que la cognitiva replicó cerca del doble que la social y que la fuerza de la evidencia original fue el mejor predictor. Metadatos de las tres fichas verificados (F-725: pp. 7-11, DOI 10.1037/xge0000039; F-1069: DOI 10.1016/j.ijresmar.2006.10.005); no hubo correcciones. **Poda hecha:** el 10-26 pasó al resumen; la Bitácora diaria cubre 2026-10-27 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-27** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 10 pendientes → 7 tras hoy):** sorteo F-715, F-743 y F-1074, leídas vía `WebSearch` (resúmenes, fichas y repositorios; lectura débil, declarada). Entradas 334 (se prefiere más dolor con mejor final, pero la prueba fue con dolor leve y breve), 335 (El Niño resta en unos países, suma en otros y sube precios en casi todos) y 336 (la caducidad de puntos sube la compra solo en el cliente con holgura para responder). Matiz de negocio, como instinto: la 335 apoya la tesis 26 por el canal de precios —al hogar le llega la inflación, no el PBI—, sin subir su confianza; la 336 suma a la tesis 28 que toda regla que presiona segmenta por capacidad de respuesta. **Pendiente para `cronista`:** F-1074 ya tiene título verificado («The Effect of Loyalty Program Expiration Policy on Consumer Behavior», pp. 537-550); F-743 puede anotar volumen 106 y pp. 37-54; F-715 debería decir que el «cerca de 70%» viene de reseñas, no del texto original. **Poda hecha:** el 10-27 pasó al resumen; la Bitácora diaria cubre 2026-10-28 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-28** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 7 pendientes → 4 tras hoy):** sorteo F-730, F-726 y F-1078, leídas vía `WebSearch` (resúmenes y fichas; lectura débil, declarada). Entradas 337 (el esfuerzo propio sube el valor solo si la tarea termina), 338 (comparar grupos solo sobre los mismos estímulos; si no, el efecto puede ser de mezcla) y 339 (bajar de nivel destruye más rentabilidad en el mejor cliente, con datos reales de un banco). Matiz de negocio, como instinto: la 339 pasa de intención a conducta real el riesgo de diseño de niveles de la tesis 28, en un sector financiero, sin subir su confianza. **Pendiente para `cronista`:** F-1078 ya tiene autor completo (Woojung Chang), título («The Detrimental Effect of Customer Demotion on Customer Profitability in Hierarchical Loyalty Programs»), pp. 1-26 y DOI 10.15830/amj.2020.22.1.1; F-726 puede anotar que los autores originales aceptaron la crítica de medición en su respuesta. **Poda hecha:** el 10-28 pasó al resumen; la Bitácora diaria cubre 2026-10-29 a hoy. Quedan 4 fuentes 🟢A sin leer (F-680, F-708, F-736, F-742); en uno o dos días se pasa al nivel 🔵B. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-29** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición (nivel 🟢A; 4 pendientes → 1 tras hoy):** sorteo F-708, F-680 y F-736, leídas vía `WebSearch` (resúmenes, PMC y repositorios; lectura débil, declarada). Entradas 340 (el agotamiento del ego da cero en 23 laboratorios y no se rescata con el subgrupo favorable), 341 (el efecto del rojo era grande en los primeros estudios y desaparece al corregir el sesgo de publicación) y 342 (el sesgo del presente pesa más con esfuerzo que con dinero). Matiz de negocio, como instinto: la 342 sugiere que la miopía de la tesis 14 actúa más sobre el trámite que sobre la prima; no sube su confianza, pero apunta a la variable de sesgo del presente de `lapuerta`, que no distingue el tipo de costo. **Pendiente para `cronista`:** F-708 puede anotar la crítica de Baumeister y Vohs y el reanálisis de Sripada y otros (2016), cuyas cifras por subgrupo difieren entre secundarias; F-736 puede anotar el número 636 y el DOI 10.1093/ej/ueaa115 (verificados en RePEc), que hoy figuran como «fascículo no visto». **Poda hecha:** el 10-29 pasó al resumen; la Bitácora diaria cubre 2026-10-30 a hoy. Queda 1 fuente 🟢A sin leer (F-742); mañana se completa con 🔵B. `fuentes_leidas_lobo.md` actualizado.

- **2026-11-30** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **845 filas (F-1 a F-1110; F-734 retirado), cero fuentes nuevas** (sin filas nuevas desde 2026-10-15). Sin cambios en tesis ni confianzas. **Intuición:** se leyó la última fuente 🟢A del ciclo (F-742) y **el nivel 🟢A quedó agotado**; se completó con dos fuentes 🔵B sorteadas entre 87 pendientes (F-517 y F-684; quedan 85). Todo vía `WebSearch` (resúmenes, repositorios y notas de prensa; lectura débil, declarada; los sitios del PDF de F-684 y de la prensa de F-517 no están permitidos en esta sesión). Entradas 343 (El Niño deprime el crecimiento más de cinco años y el Perú quedó más de 10% abajo hacia 2003: presupuestar renovaciones deprimidas, no solo siniestros), 344 (la IA mejora la idea de cada uno y vuelve parecidas las de todos: medir la diversidad del conjunto) y 345 (las cantidades se comparan por proporción: un recargo pesa según la prima de base). Matiz de negocio, como instinto: la 343 le da a la tesis 26 un horizonte —la liquidez del hogar tarda años en recuperarse—, sin subir su confianza porque mide países, no hogares. **Pendiente para `cronista`:** F-742 puede anotar el DOI 10.1126/science.adf2983 y el dato de Perú (>10% menos PBI hacia 2003); F-517 debería aclarar si la ficha corresponde a la ponencia ECCE o al artículo de 2026 en *Behaviour & Information Technology* con el mismo metaanálisis (el repositorio de Tilburg lista ambos); F-684 puede anotar que el estudio comentado es Nieder y Miller (2003; revista por confirmar). No corregí metadatos: no los verifiqué contra el resumen oficial. **Poda hecha:** el 10-30 pasó al resumen; la Bitácora diaria cubre 2026-10-31 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-12-01** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **850 filas (F-1 a F-1115; F-734 retirado), cinco fuentes nuevas** (F-1111 a F-1115, registradas el 11-30 al resolver contradicciones del grafo), las primeras desde el 10-15. **Cambios:** la tesis 16 suma el primer dato peruano de recorrido híbrido (APESEG, F-1115, 🔵B: 76% cotiza digital, ~20% contrata digital; la confianza es el primer factor de compra, 43%); su confianza no cambia porque la fuente es gremial y de alcance mixto Perú-región. La tesis 27 **sube a Media-alta en la dirección**: la crítica a Centaur, el mejor modelo de cognición humana hecho con un modelo de lenguaje, ya está arbitrada en PNAS (F-1112, 🟢A; estudio completo en F-1113, 🔵B). Nuevo riesgo: la IA es un costo variable que hoy cobra la infraestructura (Figma crece 43% pero cede margen bruto, F-1111; NVIDIA +103%, F-1114; ambos 🟢A); lo de aplicarlo a seguros es instinto. **Intuición (nivel 🔵B):** sorteo F-138, F-441 y F-784, leídas vía `WebSearch` (prensa, fichas y la presentación con partes ilegibles; lectura débil, declarada). Entradas 346 (el consentimiento se retira a mitad de la llamada), 347 (una revisión sobre el fracaso no respalda por eso la cifra de fracaso que circula) y 348 (un plan de prevención para empresas cuida la cartera, no al hogar). **Recuento:** quedan 156 fuentes 🔵B sin leer por El Lobo (cuento todas las 🔵B del ledger menos las de `fuentes_leidas_lobo.md`; el «85» de ayer no cuadra con este método y lo corrijo aquí). **Pendiente para `cronista`:** F-441, verificar si la revisión dice o no «hasta 90% de los proyectos fracasan», que una cita secundaria le atribuye; F-784, la ficha dice que no menciona personas, pero el plan tiene un componente comunitario (7 colegios, más de 7.500 estudiantes); F-138, distinguirla de la multa de 279,5 UIT a BBVA en primera instancia. No corregí metadatos. **Poda hecha:** el 10-31 pasó al resumen; la Bitácora diaria cubre 2026-11-01 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-12-02** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **850 filas (F-1 a F-1115; F-734 retirado), cero fuentes nuevas** desde la corrida de ayer. **Sin cambios sustanciales** en tesis ni confianzas. **Intuición (nivel 🔵B; 155 pendientes → 152 tras hoy):** sorteo F-938, F-217 y F-452, leídas vía `WebSearch` (resúmenes, comunicados y prensa; lectura débil, declarada). Entradas 349 (una brecha entre países no dice quién gana dentro del país rezagado: la empresa que sí puede adoptar IA compite contra rivales que no pueden), 350 (una proyección oficial caduca: el BCRP subió en junio el crecimiento de 2026 a 3,4% y también la inflación a 3,8%) y 351 (el precio de venta de Next, US$2.600 millones, cerca de 35% bajo su pico de 2021, mide lo que el comprador cree que puede hacer, no la rentabilidad probada). Matiz de negocio, como instinto: la 349 sugiere que el costo de la IA, que ayer sumé como riesgo, también puede ser una barrera a favor de una aseguradora grande frente a rivales locales; la 351 es coherente con la tesis 25 sin subir su confianza. **Recuento:** el «156» de ayer era 155 con el mismo método (resto de conjuntos sobre IDs únicos); lo corrijo. **Pendiente para `cronista`:** F-938, la autoría difiere entre RePEc (Chaar, Filippucci, Jona-Lasinio; Nicoletti en una entrada) y el listado de la serie de la OCDE, y la fecha es diciembre de 2025; F-452 puede anotar las fechas de firma (20-03-2025) y cierre (01-07-2025), el 29% previo de ERGO y la valuación de US$4.000 millones de 2021; F-217 puede anotar la proyección de inflación de 3,8% del mismo reporte. No corregí metadatos: no los verifiqué contra el resumen oficial. **Poda hecha:** el 11-01 pasó al resumen; la Bitácora diaria cubre 2026-11-02 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-12-03** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **850 filas (F-1 a F-1115; F-734 retirado), cero fuentes nuevas** desde el 11-30. **Sin cambios sustanciales** en tesis ni confianzas. **Intuición (nivel 🔵B; 152 pendientes → 149 tras hoy):** sorteo F-480, F-1032 y F-996, leídas vía `WebSearch` (resúmenes de PDF oficiales, notas de prensa y resultados de repositorio; lectura débil, declarada; el sitio de la Universidad de Palermo no está permitido en la red de esta sesión). Entradas 352 (un salto de utilidad de un trimestre sobre el peor año mide la base, no la fuerza del negocio), 353 (un ahorro estimado por quien dictó la regla es autoevaluación: pedir la medición independiente) y 354 (en Perú el diseño estratégico tiene un problema de poder antes que de método). Matiz de negocio, como instinto: la 352 apoya la tesis 11 y matiza la 17 (la recuperación del seguro de salud de EE.UU. viene de precio sobre una base deprimida); la 353 y la 354 refuerzan la tesis 21 desde dos ángulos (la cifra oficial también es autoevaluada; el diseño necesita mecanismo porque no tiene asiento en la decisión). Ninguna confianza sube. **Pendiente para `cronista`:** F-480 puede anotar la base comparable (US$10.061 millones en el primer trimestre de 2025) y que el semestre dio +127,6% de utilidad neta; F-1032 puede anotar que la Comisión dio luego 7% para 2020 y más de €120.000 millones de ahorro para 2021, y que BEUC actualizó el cálculo en 2023; F-996 tiene autora completa (Martha Fernanda Pérez Quintana), año de defensa 2023 y publicación en Cuadernos del CEDC n.º 245, corrección permitida por la excepción de autoría pero no aplicada: no la verifiqué contra el resumen oficial. **Poda hecha:** el 11-02 pasó al resumen; la Bitácora diaria cubre 2026-11-03 a hoy. `fuentes_leidas_lobo.md` actualizado.

- **2026-12-04** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **1.114 IDs únicos (F-1 a F-1115; F-734 retirado), cero fuentes nuevas** (el ledger no cambió desde la corrida de ayer). **Sin cambios sustanciales** en tesis ni confianzas. **Intuición (nivel 🔵B; 150 pendientes → 147 tras hoy):** sorteo F-265, F-763 y F-374, leídas vía `WebSearch` (blogs de proveedores, documentos del Congreso y prensa; lectura débil, declarada). Entradas 355 (el primero en hacer cumplir una ley nueva es el demandante organizado, y la primera sanción es una orden de corregir), 356 (la cifra de daño de un desastre depende de la fecha de corte y de quién la calcula: mostrar el rango) y 357 (un ecosistema que crece 117% sobre su peor año sigue siendo chico; la mitad son proveedores de las aseguradoras). Matiz de negocio, como instinto: la 357 refuerza que la jugada de una aseguradora grande frente a la insurtech regional es comprar capacidad, no defenderse; la 356 recuerda que, para la tesis 26, la caída en pobreza pesa más que el daño a activos. Ninguna confianza sube. **Recuento:** ayer anoté 149 pendientes 🔵B; con el método de hoy (fichas con 🔵 menos IDs ya leídos) son 150 antes del sorteo; uso este conteo. **Pendiente para `cronista`:** F-265 dice «primeras demandas en Francia en noviembre de 2025»: puede precisar que fueron medidas urgentes pedidas por asociaciones contra cuatro supermercados el 12-11-2025 y que no hay multas confirmadas a mediados de 2026; F-763 puede anotar el rango de pérdidas (US$3.124 a 4.000 millones según Macroconsult; S/ 20.000 millones según el MEF); F-374 puede anotar la base de 2024 (US$92 millones), el 51% de habilitadoras y las 576 empresas de mediados de 2026. No corregí metadatos. **Poda hecha:** el 11-03 pasó al resumen; la Bitácora diaria cubre 2026-11-04 a hoy. `fuentes_leidas_lobo.md` actualizado.
- **2026-12-05** — Corrida diaria de refinamiento. `main` al día. El prompt apunta a `registro_fuentes.md`, que no existe; el ledger vigente es `codice.md`: **1.114 IDs únicos (F-1 a F-1115; F-734 retirado), cero fuentes nuevas** (último cambio del ledger: 2026-11-30). **Sin cambios sustanciales** en tesis ni confianzas. **Intuición (nivel 🔵B; 147 pendientes → 144 tras hoy):** sorteo F-48, F-482 y F-1011, leídas vía `WebSearch` (gob.pe, moodys.com y el PDF de Arizona no abren desde esta sesión; lectura débil, declarada). Entradas 358 (una disciplina entera descansa en un estudio de 46 pacientes y lo posterior probó parientes, no lo mismo), 359 (un conteo oficial de atenciones mide oferta registrada, no demanda) y 360 (dos tasas de crecimiento del mismo mercado suelen medir ventanas distintas). Matiz de negocio, como instinto: la 359 recuerda que la red estatal de telesalud es a la vez infraestructura y competidor gratuito para la tesis 9; la 360 sugiere que en 2026 la utilidad del sector dependerá más de inversiones que de primas. Ninguna confianza sube. **Pendiente para `cronista`:** F-48 puede anotar que el comunicado de febrero de 2026 da más de 9 millones de atenciones y 3.072 establecimientos, que la fecha de la resolución es 27 o 30 de marzo según la página y que el «7 de cada 10» no tiene fuente localizada; F-482 puede anotar el +8,8% anualizado a marzo de 2026 (APESEG, vía prensa) frente al +1,1% del 1S de F-506; F-1011 puede anotar que el seguimiento de 1993 (160 pacientes, al azar) usó fotos, no ventanas, y que no hay réplica directa. No corregí metadatos. **Poda hecha:** el 11-04 pasó al resumen; la Bitácora diaria cubre 2026-11-05 a hoy. `fuentes_leidas_lobo.md` actualizado.
