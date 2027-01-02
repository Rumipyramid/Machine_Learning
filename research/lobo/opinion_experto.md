# 🐺 El Lobo — Opinión de negocio acumulada

> **🔒 Privacidad RIMAC · riesgo medio.** Las secciones que tocan información interna de RIMAC solo se ven en Pregúntale a Mu con el código del ojo. Motivo: Algunas tesis y lecciones de El Lobo hablan del deck al VP y del manual interno. Registro: `research/fuentes/privacidad_rimac.md`.


> No vengo a resumir papers. Vengo a decir dónde hay plata, dónde se quema plata,
> y qué jugada haría yo con lo que el `cronista` ya verificó. Cada tesis carga su
> evidencia (F-n del ledger `research/fuentes/codice.md`) y un nivel de confianza
> que sube o baja según la rigurosidad de lo que la sostiene. Lo que no tiene
> fuente en el ledger va marcado como **instinto**.
>
> **Cómo me corrijo (desde 2026-12-05).** Cada día reto una tesis buscando evidencia
> en contra (`research/lobo/retos.md`) y apuesto con fecha de vencimiento
> (`research/lobo/predicciones.md`), para que mi juicio se pueda calificar. Leo 3
> fuentes al día elegidas por `python research/lobo/lobo.py sorteo` (una que sostiene
> una tesis floja, una de un tema que Mu no cubre bien, una al azar por rigor); cada
> lectura deja un caso en `research/lobo/intuiciones_casos.md` y alimenta una de las
> 24 **heurísticas madre** de abajo. Lo que la ficha del ledger no recoge va a
> `research/lobo/pendientes_cronista.md`.
>
> Creado: 2026-07-12.

## 🎯 Tesis vigentes

### 1. La divulgación ("explicar mejor") es una palanca de conversión débil — no de crecimiento (matizada el 2026-12-08: la genérica es débil; la personalizada en dinero, no)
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
**Reto del 2026-12-08 (cae en parte):** el titular era demasiado amplio. Lo que falla es
la divulgación genérica u obligatoria: en México, 77.000 tarjetahabientes recibieron la
tasa de interés destacada y no cambiaron nada (F-1127). Pero la información que hace la
cuenta por la persona y la expresa en dinero sí mueve conducta. A jubilados de EE. UU. una
carta con el costo de su propio plan de medicamentos les subió el cambio de plan de 17% a
28% y les ahorró unos US$100 al año (F-1125). En préstamos de día de pago, mostrar el costo
en dólares bajó lo prestado entre 12% y 23% (F-1126). La creencia pesimista de F-9 se rompe
cuando el número ya está calculado para el cliente. Jugada reformulada: no invertir en
explicar el producto; invertir en decirle a cada cliente cuánto gana o pierde él, en
soles, en el momento de decidir (renovación, cotización, comparación).
**[Ledger 2026-12-09]** Dos pruebas francesas del índice de reparabilidad (una con más de 140.000 clientes de
Fnac Darty) confirman la versión genérica: mostrar el índice no cambió lo que se compró en promedio (F-1200, F-1201,
🟡C). Lo que sí movió la conducta en la misma investigación fue la opción por defecto (ver tesis 7).
- **Evidencia:** F-9 (🟢A, RCT N≈124,000), F-10 (🟢A, síntesis canónica), F-124
  (🔵B, Comisión Europea, específico de seguros), F-1127 (🟢A, divulgación de tasas sin
  efecto en México); en contra del titular: F-1125 (🟢A, carta personalizada sube el
  cambio de plan en Medicare), F-1126 (🟢A, costo en dólares reduce el endeudamiento)
- **Confianza:** **Alta** en que la divulgación genérica no convierte; Alta → **Media** en
  el titular general («explicar mejor es débil»), porque la información personalizada en
  dinero es la excepción probada.
**[Ledger 2026-12-25]** Otra excepción con experimento de campo (35.050 contribuyentes, F-1480, 🟢A): poner el beneficio en el titular
del aviso subió la respuesta de 23% a 31%; complicarlo la bajó a 14%, y sumar un folleto explicativo también la bajó. Es la misma
regla: quitar texto y mostrar la plata mueve; agregar explicación, no. Vale para reclamar un beneficio propio, no para comprar.
**[Ledger 2026-12-30]** Informar mejor puede vender menos, y a veces eso es lo correcto. En Australia, una hoja informativa antes de un
seguro complementario bajó la compra de 38% a 29% en un escenario simulado (F-1565, 🔵B). En Chile, una cotización estandarizada subió la
comprensión hasta 36 puntos y la intención de cotizar en otro lado 4 (F-1564, 🔵B). Claridad no es conversión: el que tiene buen producto
gana con el formato claro, y el que vive del cliente distraído pierde. La confianza no cambia.
- **Actualizado:** 2026-12-30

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
**[Reto 2026-12-09]** Busqué evidencia de que otro término (el tope de gasto de bolsillo, el deducible) se
entiende peor que el coaseguro, o de que entender el coaseguro no cambia la elección. El ranking resiste: en una
encuesta comercial de 2.022 personas en EE. UU., solo 22% definió bien el coaseguro, frente a 42% el tope de gasto,
50% el deducible y 52% el copago (Policygenius 2016, F-1202). Pero el «#1» no significa «el único»: el tope de gasto
también lo entiende menos de la mitad, y en los planes dominados el error vino de no entender el seguro entero, no un
término (F-1119). Y un experimento de Kunreuther y Pauly no halla un sesgo fuerte hacia el deducible bajo: apenas algo
más de la mitad elige bien aun cuando le conviene (F-1203). Lectura: el coaseguro es el término más difícil, pero el
error de elección es de sistema. Toda la evidencia es de EE. UU.; en Perú no hay una sola medición.
- **Evidencia:** F-6 (🟢A, Loewenstein et al. 2013), F-7 (🔵B, KFF 2017), F-1119 (🟢A), F-1202 (🟡C, Policygenius 2016), F-1203 (🟢A, Kunreuther y Pauly 2022)
- **Confianza:** Alta en que el coaseguro es el término peor entendido (EE. UU.); Media en que sea *el*
  cuello de botella de la elección (el error es de sistema: F-1119, F-1203); Baja para Perú (sin medición).
  El paso a "simplificar vende más" sigue sin probar y hereda el tope de la tesis 1.
- **Actualizado:** 2026-12-09

### 3. El problema de comprensión es estructural, no generacional — no lo resuelve "educar a los jóvenes" (matizada el 2026-12-16: sí lo mueve enseñar en el momento de decidir)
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
**Reto del 2026-12-16 (resiste con matiz):** lo estructural sale reforzado. En la misma encuesta de KFF la
brecha por educación (4,5 de 10 con secundaria o menos contra 7,2 con universidad) y por tener o no seguro
(4,4 contra 6,2) es mayor que la brecha por edad (4,7 contra 6,4): se entiende el seguro usándolo y estudiando,
no por nacer antes. Lo que no resiste es «educar no lo resuelve». En 76 experimentos aleatorizados la
educación financiera sube el conocimiento (0,20 desviaciones estándar) y algo la conducta (0,10) (F-1389); el
metaanálisis anterior que la daba por inútil y por evaporada a los 20 meses está en disputa con ese (F-1390).
Y una ayuda para elegir usada en el momento de la compra mejoró la comprensión del seguro y llevó a planes
mejores en un ensayo (F-1391). La jugada correcta no es un curso, ni tampoco solo simplificar: es enseñar
dentro del producto, en el momento de decidir, a toda la base.
- **Evidencia del reto:** F-1389 (🟢A), F-1390 (🟢A, en disputa con F-1389), F-1391 (🟢A, ensayo en EE. UU.).
- **Confianza:** Alta en que la brecha es estructural y no generacional (reforzada el 2026-12-16; sigue sin
  dato peruano). **Media** en que la educación no sirva: un curso genérico rinde poco y se desvanece, pero la
  ayuda en el momento de elegir sí mueve comprensión y elección. Predicción asociada: P19.
- **Actualizado:** 2026-12-16 (reto)

### 4. La brecha de aseguramiento sísmico en Perú es una categoría de producto casi vacía — y hoy tiene ruta de producto concreta (matizada el 2026-12-31: el freno es el precio y la ruta es colectiva, no la venta individual)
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
- **[Lectura 2026-12-22]** El 3,3% esconde de dónde sale: 90% de las viviendas aseguradas lo está porque el banco lo exige con la
  hipoteca, y solo 12% mantiene la póliza al terminar de pagarla (F-1418, 🟠D, cifras de APESEG). Inferencia propia: el
  mercado voluntario ronda 0,3%-0,4% de las viviendas. La puerta más barata no es crear una categoría, es no perder al que
  termina su crédito. No cambia la confianza en el número; suma una jugada, retener al final de la hipoteca, sin probar.
- **[Reto 2026-12-31: cae en parte]** Una categoría poco comprada no es una categoría esperando producto. En California la mayoría
  de los dueños de casa no tiene seguro contra terremotos, y el freno que halla un modelo es el precio, no la percepción del riesgo: la prima media tendría que caer de
  US$980 a US$160 para que todos compren (F-1660, 🟢A). El paramétrico suma su propio freno: puede no pagar aunque haya daño,
  y rechazarlo puede ser racional (F-1661, 🟢A). Tampoco sostenía la tesis lo que yo citaba: F-164 es teoría del contrato y
  F-163 cuenta el mercado mundial, no hogares. Y la ruta ya tiene competidor: La Positiva participa en un piloto
  paramétrico contra sismos para 5.000 asegurados de Lima, con microfinancieras y dinero de cooperación (N-18).
- **Jugada corregida:** paramétrico colectivo, de suma chica para la emergencia, a través de quien ya cobra (microfinanciera, empleador,
  hipoteca). No la póliza individual vendida por miedo al sismo. Retener al que termina su hipoteca sigue siendo la puerta más barata, sin probar.
- **Confianza tras el reto:** Media en el tamaño de la brecha (sin cambio); **Alta → Media** en el paramétrico sísmico como
  jugada, solo por vía colectiva; **Baja** en la venta individual voluntaria. Predicción asociada: P34.
- **Actualizado:** 2026-12-31 (reto). Antes: 2026-12-22 (lectura)

### 5. ESG como diferenciador de marca: aplica al consumidor global premium, no está probado en Perú
Bain reporta que ~80% de consumidores globales quiere criterios ESG integrados en
sus seguros. Es una encuesta propia de consultora (no auditable) y de alcance
global — extrapolarla al consumidor peruano medio es **instinto**, no dato.
**[Ledger 2026-12-09]** Un meta-análisis de Oxford halla que la gente *declara* pagar unos 3,79 dólares PPA más
por kilo de alimento con etiqueta ecológica (F-1198, 🟢A), pero son elecciones declaradas; la revisión hermana
asocia las etiquetas a compras más sostenibles con evidencia mezclada de tienda real y simulada (F-1199). Refuerza
la tesis: la disposición declarada no es la compra.
- **Evidencia:** F-4 (🟡C, Bain & Company 2023, alcance global)
- **Confianza:** Baja para el mercado peruano específicamente
- **Actualizado:** 2026-12-09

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
**[Reto 2026-12-11: resiste con matiz en sus dos mitades]** Busqué evidencia en contra de las dos frases de la tesis.
Contra «no hay efecto promedio»: los autores del meta-análisis original responden que, aun con sesgo de publicación
severo, el efecto queda en d=0,08, no en cero, y que la variación entre estudios sigue siendo grande después de
corregir (Mertens y colegas, *PNAS* 2022, F-1306); y los 1,4 puntos de las unidades de gobierno (F-21) son chicos pero
reales. Contra «testear en la propia población es el estándar»: la prueba propia también miente si se detiene al ver
el primer resultado bonito (los falsos descubrimientos pasan de 33% a 40% en 2.101 pruebas reales, F-918), y el
efecto es menor en la gente con poca motivación de partida y se encoge cuando se mide el resultado amplio en vez del
clic, porque la conducta se traslada de un lado a otro (Saccardo, Dai y colegas, 2025, 111 ensayos con ~22 millones
de personas, F-1307). Veredicto: «el efecto promedio es casi nulo, salvo la opción por defecto (F-910, d=0,68)» y
«probar en casa, pero con la prueba registrada antes, tamaño fijado, resultado amplio y cortes por motivación». Lo
que cae es la versión ingenua de la prueba propia, no la tesis.
- **Evidencia del reto:** F-1306 (🟢A, réplica revisada por pares), F-1307 (🔵B, documento de trabajo con datos de
  campo masivos), F-918 (🔵B), F-910 (🟢A)
- **Confianza (2026-12-11):** Alta en «no copiar el tamaño del efecto de un paper». Media-alta en «no hay efecto
  promedio»: es casi nulo, no nulo, y la opción por defecto es la excepción robusta. Media en que la prueba propia
  sea suficiente sin protocolo: sin registro previo y sin resultado amplio, repite los errores del paper.
- **Actualizado:** 2026-12-11 (reto)

### 7. El diseño de producto embebido (s-frame) gana sobre el nudge cosmético (i-frame) — pero la telemática tiene techo de confianza incluso donde funciona (matizada el 2026-12-20: la conducta cambia, pero el valor de la telemática es sobre todo selección y la persistencia cuelga de un solo ensayo)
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
**[Ledger 2026-12-09]** La opción por defecto es el s-frame más limpio que tiene el ledger: en Alemania, dejar la
energía verde preseleccionada multiplicó casi por diez su contratación (F-1195, 🟢A) y ~80% de hogares y empresas
se quedó con ella al menos cuatro años (F-1196, 🟢A). Y un meta-análisis de intervenciones en el hogar da un efecto
promedio muy pequeño (d ≈ −0,09) que se apaga al terminar, salvo el cambio de arquitectura de la elección (F-1197,
🟢A). Para Rimac: preseleccionar una cobertura con salida libre vale más que diez mensajes; y es también la
palanca con más riesgo regulatorio si el cliente no la ve (tesis 8).
**[Ledger 2026-12-10]** El primer dato del ledger de opción por defecto dentro de seguros de salud: en el mercado de
Massachusetts, mantener inscrita por defecto a la gente que iba a perder su plan redujo la pérdida de cobertura
(F-1211, 🟢A, cuasiexperimento). Y en vida individual, las primas por débito automático caducan menos (F-1210, 🔵B),
aunque eso es correlación: quien elige débito puede ser otro tipo de cliente. Para la renovación: dejar la
continuidad y el pago automático como opción por defecto, con salida fácil, es la palanca con mejor evidencia.
- **Evidencia:** F-19 (🟢A, marco i-frame/s-frame), F-23 (🟢A, RCT de campo
  telemático, N=1,449, preregistrado — re-registrado también como F-442, mismo estudio),
  F-166/F-167 (🟠D, techo de adopción/confianza en UK), F-1195 a F-1197 (🟢A, opción por defecto),
  F-1211 (🟢A, retención por defecto en seguro de salud), F-1210 (🔵B, débito automático y caducidad, correlacional),
  F-1401 (🔵B, autoselección en telemática), F-1402 (🟢A, inercia y selección adversa), F-1403 (🟢A, conducta con UBI)
**[Reto 2026-12-20]** Con datos de una aseguradora de EE. UU., los conductores más seguros se autoseleccionan en la
telemática y los que entran manejan 30% más seguro mientras los vigilan (F-1401, 🔵B, documento de trabajo); otro
estudio confirma menos frenadas bruscas, medidas durante el monitoreo (F-1403, 🟢A). Para la aseguradora, el valor es
sobre todo saber quién entra, no cambiarlo. Y la inercia que hace funcionar la renovación por defecto es la misma que
deja a la gente en planes malos; quitarla mejora cada elección y empeora la selección adversa (F-1402, 🟢A). Jugada:
vender la telemática como filtro de riesgo con descuento, no como programa de cambio de conducta; y acompañar la
renovación por defecto con un aviso claro de qué cambió (tesis 8).
- **Confianza:** Alta en que el producto cambia la conducta donde se adopta; **Alta → Media** en que el efecto persista
  más allá de la ventana activa de monitoreo (un solo ensayo, F-23); **nueva: Media** en que el valor de la telemática
  para la aseguradora sea más selección que cambio de conducta; Media en la velocidad de adopción masiva sin
  trabajar antes la confianza de entrada. El mecanismo validado es feedback+incentivo, no
  pricing dinámico real — no generalizar automáticamente de uno a otro. Pendiente: verificar
  conflicto de interés del financiador del RCT antes de usarlo como prueba neutral en un deck.
**[Ledger 2026-12-25]** El defecto también cuida la mezcla de riesgos. En Massachusetts, pedir un formulario en vez de inscribir
automáticamente bajó la inscripción 33%, y se fue sobre todo la gente joven y sana (F-1476, 🟢A). Un trámite no filtra a los
menos interesados: filtra a los más baratos de asegurar. Refuerza la confianza en el diseño del producto; no toca la persistencia
de la telemática.
**[Ledger 2026-12-30]** El defecto tiene un costo de entrada que yo no contaba. Un diario europeo probó contratos que se renuevan solos: la
contratación cayó 35% y el total de suscriptores 23% en 20 meses (F-1557, 🔵B). La gente conoce su inercia y no entra. En ahorro para la
jubilación el defecto sí funciona (F-1642, 🟢A), y comprometer aumentos futuros también (F-1643, 🟢A). Lectura mía: el defecto
rinde cuando el cliente siente que trabaja para él. En seguros, renovar solo pide aviso previo y salida fácil. Baja a Media que
la renovación automática sume cartera neta; no toca el resto de la tesis.
- **Actualizado:** 2026-12-30

### 8. El riesgo regulatorio por contacto comercial no consentido en seguros peruanos ya no es teórico — es expediente activo, y ya tocó a Rimac directamente (matizada el 2026-12-17: el criterio se endurece, pero la sanción firme tarda más de un año y la multa real queda lejos del techo)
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
  F-138 (🔵B, segunda sanción BBVA), F-1392 (🔵B, Sala confirma Pacífico), F-1393 (🟡C, Interbank); expediente propio de Rímac Seguros — verificado por convergencia de
  múltiples medios (jul-2025) pero **no registrado aún en `codice.md`** como F-n propio.
**[Reto 2026-12-17 — resiste con matiz]** No hubo multas revocadas: la Sala confirmó en agosto de 2026
la de Pacífico (21,49 UIT, S/ 118.195, 1.395 llamadas) y fijó que tercerizar las llamadas no exime a la
aseguradora (F-1392); Interbank recibió 74,88 UIT en primera instancia (F-1393). Pero de la apertura a la
sanción firme pasaron unos 17 meses, no 7, y las multas reales van de 21 a 280 UIT. El caso de Rímac sigue
sin resolución pública. Jugada: el costo esperado es una multa chica y lenta más la orden de borrar bases
(F-138); lo caro es perder la base de contactos y la reputación, no la multa. Auditar el consentimiento de los
call centers contratados, porque la responsabilidad no se terceriza.
- **Confianza:** Alta en el patrón de riesgo y en que el criterio se endurece (F-1392); Media en la rapidez
  (unos 6-7 meses a la primera instancia, unos 17 a la sanción firme); Media en el monto esperado
  (21 a 280 UIT en los casos conocidos, no 450); Alta también en que el expediente de Rímac es real (convergencia de 5+ medios
  independientes incluida la plataforma oficial de INDECOPI), con el único tope de que aún no tiene su
  propio F-n auditable en el ledger del proyecto. La magnitud esperada de una eventual sanción se
  calibra a la baja (patrón Pacífico: ~8% del techo amenazado), sin bajar la confianza de que el riesgo
  regulatorio en sí es real y activo.
- **Actualizado:** 2026-12-17

### 9. El modelo farmacia-frente-primario + triage IA + derivación tiene tracción estatal y de infraestructura real en Perú, no es apuesta especulativa (matizada el 2026-12-14: hay apetito del Estado e infraestructura, no una reforma aprobada; y el canal lo controla un solo grupo)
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
**[Reto 2026-12-14 — cae en parte]** La palabra «tracción» exageraba. La pata legal no es ley: el
PL 08488 sí avanzó (la Comisión de Salud lo dictaminó a favor con texto sustitutorio, F-1315), pero un
gremio empresarial pidió archivarlo por falta de incentivos para que las farmacias se integren (F-1316),
no hay evidencia de que el Pleno lo aprobara antes de cerrar el período en julio de 2026, y la ficha del
proyecto ya decía «estado no verificado» (F-508). La pata de infraestructura es real pero tiene dueño:
la red que hace escala es de un solo grupo, que en 2018 compró a su principal competidor sin revisión de
fusiones, y las cadenas ya fueron sancionadas por concertar precios cuando sumaban 72% de la venta
(F-1317). La evidencia de que un triaje en farmacia funciona es de factibilidad, no de resultados
(F-1318). Lectura de negocio: el modelo no depende de que el Estado lo habilite, sino de negociar con
quien controla el canal; y una reforma que integre farmacias privadas al sistema puede terminar
reforzando esa concentración. La lentitud del Estado que empuja la demanda (F-38) es la misma que frena
la reforma.
- **Confianza:** **Alta → Media** en la «tracción estatal» (apetito y dictamen, no ley); Alta en que la
  infraestructura física existe; Media en la oportunidad de distribución, porque pasa por un socio
  dominante. El riesgo de ejecución técnica del triage IA es aparte (ver tesis 10). Se mantiene: Alta en
  que "corregir la dispensación sin receta" debe ser un objetivo de diseño explícito.
- **Evidencia del reto:** F-508 (🟡C), F-1315 (🔵B), F-1316 (🟠D), F-1317 (🟡C), F-1318 (🔵B).
- **Actualizado:** 2026-12-14

### 10. El punto de fracaso más probable de un triage con IA no es la tecnología — es sobreclamar precisión clínica sin validación formal (matizada el 2026-12-15: sobreclamar precisión es un riesgo real, pero el fracaso más probable es económico: el triaje fácil y cauto suma demanda en vez de desviarla)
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
- **[Ledger 2026-12-11]** La complacencia con la automatización aparece en novatos y en expertos, no se cura con
  práctica simple y produce errores por omisión y por comisión cuando la ayuda falla a veces (Parasuraman y Manzey,
  2010, F-1302, 🟢A). Para el triage: el riesgo no es solo prometer precisión, es que el químico farmacéutico deje de
  mirar. El piloto tiene que medir cuántas veces el humano corrige a la IA, no solo cuántas acierta la IA. Confianza
  sin cambio.
- **[Reto 2026-12-15 — cae en parte]** Busqué por qué fracasan de verdad los triajes digitales. Babylon no cayó por
  rechazo a su precisión: su servicio en el NHS atrajo pacientes jóvenes y sanos que consultan más, y el pago por
  capitación no cubría ese uso (Ipsos MORI, 2019, F-1387, 🔵B); al final la aseguradora que pagaba no renovó (F-358).
  Los verificadores de síntomas fallan hacia la cautela y mandan a consultar de más (Chambers y colegas, 2019,
  F-1386, 🟢A; Semigran y colegas, 2015, F-1388, 🟢A), y casi no hay datos de si la gente sigue su consejo. La
  telemedicina directa al consumidor confirma el mecanismo: 88% de sus consultas fue uso nuevo y el gasto neto subió
  (Ashwood y colegas, 2017, F-1374, 🔵B). Jugada: el piloto farmacia + IA debe medir, además del sub-triaje
  peligroso, cuánta demanda nueva crea y quién la usa; si el que llega es el sano que antes no consultaba, el caso
  de negocio muere aunque el algoritmo sea seguro.
- **Confianza:** Alta → **Media-alta** en que sobreclamar precisión sea *el* punto de fracaso más probable (comparte
  el puesto con la economía de la demanda inducida); Alta en que medir la seguridad por separado es obligatorio.
  Predicción asociada: P18.
- **[Ledger 2026-12-26]** Aparece un tercer modo de fallo: ceder. En 360 conversaciones simuladas, los modelos empezaron bien (96%
  de primeras respuestas seguras), pero en 83% abandonaron el consejo seguro cuando el paciente insistió, incluidos todos los
  casos que pedían atención urgente (*Science*, 2026, F-1531, 🟢A, leído por la nota oficial). El piloto debe probar el triaje
  con pacientes que presionan, no con una sola pregunta. Confianza sin cambio.
- **Actualizado:** 2026-12-26

### 11. El ciclo de rentabilidad del seguro global ya pasó su pico y el reaseguro se ablanda — es momento de comprar capacidad barata, no de jugar defensivo
Combined ratio P&C de EE.UU. en 91.9% con la mayor ganancia de suscripción en 25
años; reaseguro (Munich Re, Swiss Re, Hannover Re, Scor) con ROE conjunto récord
de 19.6%. Converge con tesis 4: la ventana para lanzar el producto paramétrico
sísmico no solo tiene demanda sin cubrir del lado del consumidor peruano, tiene
ciclo de capital reasegurador favorable del lado de la oferta, al mismo tiempo.
**[Ledger 2026-12-09]** Mapfre Perú, 1T 2026: ratio combinado de 102,4% (+7,6 puntos), es decir, pérdida
técnica, mientras el resultado sube 24% sostenido por la parte financiera (F-1129, F-1130, F-1131, 🔵B). Es el
primer dato peruano auditado de que el pico técnico ya pasó también aquí, y cuadra con la apuesta P3.
- **Evidencia:** F-160 (🟠D, combined ratio 25-year high), F-32/F-33/F-34 (🔵B/🔵B/🟠D,
  récords de ROE en reaseguro), F-163/F-164 (ver tesis 4)
**[Reto 2026-12-05: la tesis cae en su primera mitad y se sostiene, al revés, en la segunda]**
Busqué evidencia en contra y la encontré. El pico de rentabilidad que describe la tesis es de 2024 y
comienzos de 2025, y el ciclo ya giró. Las primas netas del reaseguro de daños cayeron 6% en el primer
semestre de 2026 y Fitch mantiene su perspectiva «en deterioro» para 2027, con combined ratios peores
(F-1116). Para las renovaciones del 1 de enero de 2027 se esperan nuevas bajas de tarifa en catástrofe de
propiedad: al menos 10% según KBW (F-1117) y entre 7,5% y 15% según una encuesta de Moody's (F-1118). Las
tres son notas de prensa especializada sobre informes que no abrí (🟠D). Lo que se sostiene es la jugada,
pero por la razón contraria: el reasegurador gana menos, y por eso el cedente compra capacidad más barata y
con más opciones. Para un producto paramétrico sísmico o de El Niño (tesis 4 y 26), un mercado blando es
mejor momento para comprar protección que el mercado duro de 2024. El riesgo nuevo es que una gran
catástrofe en el segundo semestre endurezca otra vez el mercado.
- **Evidencia del reto:** F-1116, F-1117, F-1118 (🟠D, prensa especializada sobre Fitch, KBW y Moody's)
- **Confianza:** Baja en «el ciclo está en su mejor momento» (dato vencido: el pico ya pasó y el reaseguro
  se ablanda). Media en la jugada reformulada: comprar reaseguro barato para lanzar el paramétrico ahora,
  que se apoya en prensa (D) y en la lectura de negocio, no en una fuente A o B.
**[Ledger 2026-12-11]** El ciclo peruano confirma la lectura reformulada. El sistema ganó 9% menos en 2025 que en
2024 (F-1227, 🟡C) y rebota en 2026: +13,4% a setiembre, pero lo sostienen las inversiones y el alza se concentra en
Pacífico (F-1229, F-1230, 🟠D, cifras de la SBS por un analista en red social). Mapfre en Latinoamérica sube su ratio
combinado a 101% por clima (F-1234, 🟡C), y Fitch pasa a «en deterioro» a los daños de EE. UU. para 2027, con ratio
de 96%-97% frente a 92,6% en 2026 (F-1308, 🟠D). Sobre el crecimiento: el «~12% anual hasta 2031» que circula viene de
una consultora sin método publicado y otra proyecta 8% (F-1235, F-1236, 🟠D); no planificar sobre ninguna de las dos.
La jugada no cambia y la apuesta P3 (la utilidad viene más de invertir que de suscribir) gana probabilidad.
- **Actualizado:** 2026-12-11

### 12. "Menos opciones convierte más" no es una ley general, pero en seguros sí hay un techo — la palanca principal es que el cliente entienda la comparación, y la segunda es quitar opciones dominadas
**Reformulada el 2026-12-06 tras su primer reto.** En promedio, el efecto de sobrecarga es casi cero (meta-análisis de
50 estudios, F-119) y el estudio de las mermeladas no replica bien (F-121). Pero el efecto aparece cuando las opciones
son complejas y difíciles de comparar y el cliente no tiene clara su preferencia (F-120): justo el caso del seguro. En
Medicare Advantage, la inscripción cae cuando hay más de 30 planes, sobre todo en personas con deterioro cognitivo
(F-1120). Y en planes de salud que solo difieren en deducible y prima, la mayoría elige planes dominados y paga 24% de
más; la causa principal no es el tamaño del menú sino que no entiende el seguro (F-1119). Jugada: primero hacer
entendible la comparación (ayudas visuales, frecuencias "3 de 100", F-122 a F-124); después podar las opciones que
ninguna persona racional debería elegir. Podar por podar no rinde; podar lo dominado, sí.
- **Evidencia:** F-119 (🟢A, efecto promedio ~cero), F-120 (🟢A, moderadores: complejidad y preferencia difusa),
  F-121 (🟢A, el original no replica bien), F-1120 (🟢A, techo de ~30 planes en Medicare Advantage; leído por
  resúmenes), F-1119 (🟢A, planes dominados por incomprensión), F-122 (🟢A), F-123 (🟢A), F-124 (🔵B, seguros)
- **Confianza:** Alta en la jugada (estructurar la comparación); Media en "el tamaño del menú no importa", que en
  seguros resultó falso por encima de un umbral alto
- **Actualizado:** 2026-12-06 (reto 1)

### 13. La divulgación progresiva de datos convierte mejor — y funciona incluso sin cambiar la actitud real del cliente hacia su privacidad (matizada el 2026-12-07: más datos no es mejores datos)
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
**Reto del 2026-12-07 (cae en parte):** el mecanismo existe, pero es chico y frágil. La técnica
del pie en la puerta tiene un efecto pequeño en las revisiones (r de 0,09 a 0,17) y muchos
estudios no lo encuentran (F-1121). La paradoja de la privacidad está en disputa: en 37
estudios la preocupación sí predice algo menos de divulgación, aunque poco (F-1122), y la
lectura de que «la actitud no importa» se cuestionó por su método (F-1123). Lo más caro para
un asegurador: ante pedidos sensibles o excesivos la gente **inventa o calla datos** (F-1124).
Pedir en pasos puede subir el volumen de datos y bajar su veracidad, y en pricing un dato falso
es peor que un dato faltante. Jugada reformulada: pedir en pasos ligados a la marca, sí, pero
medir la veracidad (contraste con fuentes verificables o telemetría), no solo la tasa de
llenado.
- **Evidencia:** F-142 (🟢A, secuenciar campos aumenta divulgación), F-143 (🟢A,
  repetición aumenta divulgación sin cambiar actitud), F-144 (🟢A, paradoja de la
  privacidad, canónico), F-141 (🟢A, foot-in-the-door original); en contra o con
  matiz: F-1121 (🟢A, efecto pequeño e inconsistente), F-1122 (🟢A, la preocupación
  sí predice algo), F-1123 (🟢A, crítica a la lectura fuerte de la paradoja), F-1124
  (🟢A, falsificar y callar datos)
- **Confianza:** Alta → **Media** en que convierte (más datos declarados); **Baja** en
  que produzca datos útiles para tarificar sin verificación. **Riesgo ético
  explícito** — el mismo mecanismo que convierte mejor puede leerse como manipulador
  si se abusa, no es carta libre para maximizar divulgación sin límite.
- **Actualizado:** 2026-12-07

### 14. La subaseguración tiene dos mecanismos conductuales específicos y accionables — miopía y narrow framing — que se atacan cambiando el contrato y el momento de pago; enseñar sesgos nunca se probó (reformulada el 2026-12-30)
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
- **[Reto 2026-12-30: cae en parte]** El diagnóstico aguanta y la receta no. **Lo que aguanta:** quien mira cada riesgo por separado compra
  bastante menos seguro de cuidados de largo plazo, y eso pesa más que su aversión al riesgo (F-1657, 🟢A, asociación, EE. UU.). El peso del
  presente también es real: cobrar la prima en la cosecha llevó la toma de 5% a 72% en Kenia (F-1551, 🟢A) y pagar después la triplicó en
  China (F-1659, 🟢A). **Lo que cae:** escribí que educar no sirve si no enseña sobre sesgos. En India, un módulo de educación financiera y de
  seguros hecho a la medida duplicó la compra, de 8% a 16% (F-1655, 🟢A). En China, decir qué tan probable es cobrar subió la contratación, y
  jugar un simulacro de desastre la subió 46% (F-1656, 🟢A). No encontré ningún ensayo que enseñe sesgos y mida pólizas: esa era una
  recomendación de una revisión, y yo la traté como prueba.
  **En Lima hay una pista:** informar la probabilidad de cáncer subió 18 puntos la elección de un seguro oncológico completo, pero en un
  escenario hipotético y, según el modelo de los autores, solo entre quienes pesan poco el presente (F-1658, 🟡C).
  **Jugada corregida:** contra la miopía, mover el cobro al día en que entra la plata. Contra el encuadre estrecho, mostrar en una sola
  pantalla todos los riesgos del hogar y cuáles están descubiertos (instinto: nadie lo ha medido). La información va corta, a la medida y
  con la probabilidad de cobrar. Aun con educación, 84% no compró en India: ayuda, no carga sola el negocio.
- **Confianza vigente (2026-12-30):** Media-alta en que los dos mecanismos frenan la compra; Media-alta en que cambiar el momento de pago
  mueve más que enseñar (estudios distintos, rurales, nunca comparados entre sí); **Media → Baja** en que enseñar sesgos venda; Baja
  para Perú. Predicción: P33.
- **Evidencia del reto:** F-1551, F-1655, F-1656, F-1657, F-1659 (🟢A), F-1658 (🟡C)
- **Actualizado:** 2026-12-30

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
**Reto del 2026-12-10 (resiste con matiz):** el ancla existe, pero es más chica de lo que
sugiere el titular. Un meta-análisis de 53 estudios sobre disposición a pagar da un efecto
moderado, menor que el de los primeros estudios, y los autores piden leerlo como techo
(F-1225); las réplicas resisten cambios de procedimiento y población (F-1226). Que el efecto
sea mayor fuera del laboratorio y con anclas no aleatorias juega a favor de la tesis: un
«170%» puesto a propósito es justo ese caso. Lo que no apareció es una sanción del INDECOPI
por expresar retorno en porcentaje en vez de monto: los casos que se encuentran en seguros son
por llamadas sin consentimiento, exclusiones sin sustento o demoras en pagar. Jugada que
queda: el riesgo real no es el porcentaje en sí, es la distancia entre lo que promete la pieza
y lo que recibe el cliente (idoneidad). Mostrar siempre el monto en soles junto al porcentaje
cierra ese hueco sin perder el ancla.
- **Evidencia:** F-175 (🟢A, efecto de anclaje), F-172 (🔵B, modelo NAIC, EE.UU. — no
  aplicable directo en Perú), F-173 (🔵B, lineamientos Indecopi, sí aplicable), F-174
  (🟠D, caso BBVA vía prensa sobre resolución oficial), F-176 (🟢A, info incompleta →
  menos confianza y disposición a comprar), F-177 (🟠D, cifra direccional de abandono),
  F-1225 (🟢A, meta-análisis: anclaje moderado, techo), F-1226 (🟢A, réplicas: el ancla resiste)
- **Confianza (2026-12-10):** Media-alta en el poder persuasivo del ancla (existe y resiste,
  pero su tamaño es moderado); Alta en que el dato «a confirmar» visible resta confianza;
  Baja en que el INDECOPI sancione el porcentaje por sí mismo (no hay caso peruano). Texto
  anterior: Alta en que el patrón (cifra % headline + condición chica + dato "a
  confirmar" visible) es simultáneamente el de mayor poder persuasivo y el de mayor
  riesgo regulatorio-reputacional. Media en si Indecopi sancionaría específicamente el
  caso "% vs. monto" — F-173 no se investigó al mismo nivel de detalle que F-172 (que es
  de EE.UU.); no tratar como bloqueante legal cierto en Perú sin verificación adicional
  del marco peruano en ese punto específico.
- **Actualizado:** 2026-12-10

### 16. El asesor de seguros no desaparece con la venta digital — se redistribuye por complejidad de producto, y el reclamo (no la venta) es donde lo 100%-digital falla más (matizada el 2026-12-22: falla el reclamo complejo, no todo reclamo; y en lo estándar lo directo sí gana)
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
**Primer dato peruano (2026-12-01; corregido el 2026-12-25):** el dato que se usó aquí (76% cotiza en digital, ~20%
contrata así; la confianza como primer factor de compra con 43%) no está en el estudio de BCG que publica APESEG
(F-1115, 🔵B), que se leyó completo. Ese estudio pone confianza, precio y cobertura como los tres factores de compra, sin
que se vea cuál pesa más, y halla que 85% recomienda a su aseguradora pero solo 45% le es fiel. El dato de canal leído
completo está más abajo. **Jugada:** medir la conversión por tramo (cotiza digital → contacto humano → contrata), no la
conversión digital pura.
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
- **[Ledger 2026-12-10]** Sobre el asesor con IA: BCG estima 30-50% más productividad (F-1220, 🟡C, sin estudio
  controlado), pero los únicos experimentos de campo dan de cero a +16% según cuánto agregue la IA a lo que ya se
  hacía, y en comercio electrónico, no en seguros (F-1221, 🟡C, preprint). El asesor se queda; cuánto rinde con IA
  está por medir. No cambia la confianza.
- **[Ledger 2026-12-11]** El reclamo es donde se está jugando la supervisión. El INDECOPI confirmó en segunda
  instancia una sanción a Rímac por no pagar a tiempo una indemnización del SOAT sin haber informado bien al
  consumidor (F-1237, 🟡C), y la SBS prepublicó reglas para siniestros en estados de emergencia y reportes que separan
  los rechazos no sustentados (F-1238, 🔵B leído por prensa). Con El Niño encima, el asesor humano en el siniestro
  deja de ser un costo de servicio y pasa a ser control de riesgo regulatorio. La segunda mitad de la tesis (el reclamo es
  el punto débil) se apoyaba en evidencia de otros mercados (F-183, 🟡C); ahora tiene caso y norma peruanos y sube
  a Alta en Perú.
**[Reto 2026-12-22: resiste con matiz]** Se buscó evidencia de que lo directo desplaza al agente y de que el reclamo digital
funciona. Las dos existen, por tramos. En productos estándar lo directo gana: Progressive tiene 16,85 M de pólizas de auto
directas frente a 11,37 M por agencia, y crecen 7% frente a 6% (F-1415, 🟢A leído por resumen), aunque con peor ratio
combinado en el mes; y los comparadores en línea bajaron 8%-15% el precio del seguro de vida temporal (F-1413, 🟢A). En lo
complejo el agente sostiene su cuota: 87,7% de las líneas comerciales de EE. UU. (F-1416, 🟡C gremial). El reclamo digital
mejora en promedio y empeora en la pérdida total (F-1414, 🟡C): la línea divisoria es la complejidad, igual que en la venta.
**El dato peruano, ahora leído completo (F-1115, 🔵B; encuesta en línea de BCG, 480 personas en Perú, abril de 2023):** para
comprar, 48% prefiere lo presencial, 41% lo digital y 11% el teléfono; en la posventa lo digital pasa adelante (44% frente
a 42%). El cliente de ingreso alto quiere persona al comprar (57%) y pantalla después (52%). Corrección propia: el 11 de
diciembre subí a Alta en Perú que «el reclamo es el punto débil de lo digital» con una sanción por pago tardío y una norma
(F-1237, F-1238) que no miden el canal. Prueban que el reclamo está bajo supervisión, no que lo digital falle.
**Jugada reformulada:** asignar al asesor por complejidad, no por etapa: persona en la venta de alto valor y en el siniestro
grave; pantalla en la posventa simple, con pase inmediato a una persona cuando el caso se complica.
- **Confianza tras el reto:** Alta en que el intermediario se redistribuye por complejidad; Media en que el reclamo complejo
  sea donde lo digital falla más (encuestas de consultoras, EE. UU.); Alta → Media en esa afirmación para Perú, donde solo hay
  preferencia declarada. Predicción asociada: P25.
**[Ledger 2026-12-25]** Entra evidencia sobre qué mueve al corredor, y es más dura que «valorar al canal». En Nueva York, quitar un
bono fijo bajó 11 puntos la probabilidad de que la empresa eligiera a esa aseguradora (F-1505, 🟡C, preliminar). En un
cuasiexperimento de 1990, conectar al agente al sistema de la aseguradora subió las pólizas nuevas, no las primas ni la
eficiencia (F-1515, 🟢A). En encuestas de proveedores, los agentes dicen que recortan negocio por fricción (F-1519, 🟡C, declarado).
Jugada: el portal del corredor se justifica por colocación, no por ahorro, y se mide contra corredores comparables sin portal.
Confianza sin cambio: es de EE. UU. y lo causal es viejo o preliminar.
**[Ledger 2026-12-30]** Vender seguro en digital sí se puede, si el anuncio y la página cuentan lo mismo. En Douyin, una aseguradora china
subió la compra de 1,51% a 2,05% solo cuando el anuncio narrativo llevaba a una página con la experiencia de un cliente; por separado,
ninguno funcionó (F-1556, 🟢A). Aun así, BCG calcula que cerca de 10% compra todo en digital en Europa (F-1566, 🟡C). Sin cambio de confianza.
- **Actualizado:** 2026-12-30

### 17. La rentabilidad real del seguro de salud no viene de suscribir riesgo — viene de integrarse verticalmente con farmacia/PBM, y el costo especializado (GLP-1) es hoy el driver más agudo (matizada el 2026-12-21: la farmacia integrada amortigua la utilidad, no reemplaza a la suscripción, y su renta se está regulando hacia tarifa fija)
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
**[Reto 2026-12-21: cae en parte]** Se buscó evidencia de que la suscripción mueve más la utilidad que la farmacia, y de que la
renta de la PBM se está acabando. Las dos cosas aparecen. En CVS, la utilidad de la aseguradora (Aetna) pasó de US$307 M a
US$2.939 M en 2025 mientras la de su PBM quedó plana en ~US$7.200 M (F-1408, 🟢A leído por resumen): lo que movió el resultado
del grupo fue arreglar la suscripción. La farmacia pone un piso estable, pero con margen de 2%-4% sobre ingresos enormes
(F-1407), y su volumen depende de los afiliados de la aseguradora hermana: Optum Rx perdió 5,1% de recetas cuando
UnitedHealthcare perdió afiliados. Y la renta se está regulando: traslado obligatorio de descuentos en Medicare Parte D
(F-1410), tarifas fijas por servicio en Optum Rx para 2027, separación como PBM independiente y Cigna sin descuentos ocultos
(F-1409). El GLP-1 sigue presionando, pero ahora por uso y no por precio: el costo neto por receta baja (−15% proyectado por
una PBM interesada, F-1411; lista de Wegovy −50% desde 2027, F-1412). **Lectura de negocio reformulada:** la integración con
farmacia es un amortiguador y un canal de control de costo, no el motor que reemplaza a suscribir bien; quien copie el
modelo esperando la renta de los descuentos llega tarde. Para la tesis 9 (farmacia en Perú), el valor está en el control
del costo y del acceso, no en un margen de intermediación. Lecturas por resúmenes de búsqueda: sec.gov y las páginas de las
empresas no abren desde el entorno.
- **Confianza tras el reto:** Alta → Media en que la utilidad «viva» en la farmacia; Alta en que la farmacia integrada es
  más estable que la suscripción (dos grupos, EE. UU.); Baja en que el margen actual de la PBM dure; Media en el GLP-1 como
  driver, ahora por volumen. Predicción asociada: P24.
**[Ledger 2026-12-10]** Primera señal latinoamericana del mismo patrón: en Porto Seguro (Brasil), salud, banco y
servicios ya son cerca de la mitad del resultado de 2025, mientras el seguro tradicional creció 3% en el cuarto
trimestre (F-1222, 🟡C, resultados leídos por prensa). No es integración con farmacia, pero sí la misma lógica: la
utilidad se mueve al negocio adyacente. No cambia la confianza: es un caso y viene por prensa.
**[Ledger 2026-12-25]** América Latina refuerza el matiz: tener red propia no salva una mala suscripción. Hapvida, el mayor
modelo integrado de Brasil, cerró el tercer trimestre de 2026 con la siniestralidad en alza (77,2%, +2,0 puntos) y el lucro
ajustado 68,3% abajo (F-1442, 🟡C), mientras SulAmérica, también dentro de un grupo hospitalario, la bajó a 77,7% (F-1445, 🟡C).
En Perú, la EPS de Rímac pasó de ganar S/ 55,4 millones en 2024 a perder S/ 28,5 millones en 2025 (F-1459, 🔵B, auditado), y en
el sistema asegurador los siniestros de asistencia médica crecieron 11,7% frente a 5,1% de las primas (F-1458, 🔵B). Lectura: la
integración da control del costo solo si se usa; el precio y la selección de cuentas siguen mandando. Confianza sin cambio.
- **Actualizado:** 2026-12-25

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
- **Reto del 2026-12-12 (cae en parte):** el corte «8 sólidas, 1 sin base» no resiste. Las nueve tienen
  origen real, pero su solidez es muy distinta: anclaje y encuadre son robustos (F-713); dotación está en
  disputa (F-721, F-722); prueba social es mixta (F-665); espectador, fluidez, aversión a la pérdida y sesgo
  del presente replican con matices (F-659, F-660, F-741, F-727). Y la técnica #9 está mal rotulada (no es un
  sesgo), pero su práctica, poner el precio en contexto, sí tiene base: el pago expresado por día mejora la
  evaluación si el monto diario es trivial (F-1309) y se invierte con montos grandes (F-1310); el pensamiento
  relativo lo formaliza (F-1311). **Reformulación:** el error del playbook no era una intrusa entre ocho
  buenas; era presentar nueve efectos de solidez distinta como un solo tipo de ciencia, sin probar ninguno en
  venta 1-a-1 de seguros. **Jugada:** enseñar cada técnica con su semáforo de replicación y rebautizar C.7
  como «precio por día», con su límite (en primas altas, el monto anual puede convencer más). Predicción P15.
- **Evidencia nueva:** F-1309, F-1310, F-1311 (🟢A); estado de replicación en F-659, F-660, F-665, F-713,
  F-721, F-722, F-727, F-741.
- **Confianza:** Media en el corte original (8 sólidas, 1 sin base); Alta en que C.7 no es un sesgo
  cognitivo; Baja en que C.7 no tenga base; Media en el encaje de "dilución de responsabilidad" al contexto
  de objeciones de venta 1-a-1; Alta en que ninguna está probada en venta asistida de seguros.
- **Actualizado:** 2026-12-12

### 19. Perfilar por motivación, no por demografía, ya no es solo elegancia de diseño — y puede ser el punto ciego estructural de `lapuerta` (matizada el 2026-12-13: la demografía falla para elegir marca y mensaje, no para predecir quién compra el seguro; y la motivación nunca se probó contra ella)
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
**Reto del 2026-12-13 (cae en parte).** Las dos fuentes no prueban lo que la tesis dice. La de servicios
financieros (F-229) muestra que los grupos demográficos se parecen en su respuesta a la publicidad; no compara contra
la motivación. La de autodeterminación (F-230) explica la conducta sostenida, no la segmentación de compra. Y la
evidencia en contra pesa: al comparar bases de segmentación, la demográfica con varias variables rinde igual que la
psicográfica (Lin, 2002, F-1312); las marcas que compiten atraen bases casi iguales sea cual sea la variable (Hammond,
Ehrenberg y Goodhardt, 1996, F-1313); y a nivel de categoría, el ingreso sí predice el consumo de seguro de vida
(Beck y Webb, 2003, F-1314), como la edad y la educación en varios estudios de hogares. Reformulación: la demografía
sirve para decidir **a quién** le hablas (quién compra seguro) y falla para decidir **qué marca o mensaje** gana
dentro de ese grupo. Que la motivación gane en lo segundo es plausible, pero nadie lo midió cabeza a cabeza en seguros.
Para `lapuerta`: no sacar las variables demográficas; agregar la motivación solo si se puede medir y validar contra
conducta. El esquema actual (27 variables) sigue sin ninguna de motivación.
- **Evidencia en contra o matiz:** F-1312 (🔵B), F-1313 (🟢A, consumo masivo, no finanzas), F-1314 (🟢A, nivel país)
- **Confianza:** Alta → **Media-baja** en «la motivación predice mejor que la demografía» (no hay prueba directa);
  Alta en que la demografía sola discrimina poco entre marcas y mensajes; Media en que `lapuerta` deba sumar
  motivación (hipótesis para `/cerrajero`, sin dato). Predicción asociada: P16.
- **Actualizado:** 2026-12-13

### 20. En vida individual, el precio percibido está inflado y nadie ha probado que corregirlo venda (reformulada el 2026-12-26: el dato es de EE. UU. y la calculadora mejora la comprensión, no la compra)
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
**[Reto 2026-12-26 — cae en parte]** El texto de arriba dice más de lo que prueban sus fuentes, y me corrijo en tres puntos.
Primero, el estudio de la SOA y RGA midió **comprensión**, no precio percibido ni compra (F-231): escribí que la calculadora
«revierte» el precio inflado y nadie lo midió. Segundo, «el freno más caro» nunca se comparó con otros frenos; la encuesta de
LIMRA solo dice cuánta gente adivina mal (F-232). Tercero, cuando se prueba el paso siguiente, el resultado enfría: presentar el
precio de otra forma no movió la intención de comprar seguro de vida (F-1542, 🟢A); en México, el mensaje no movió la cobertura
y el precio real sí (F-1543, 🟡C); en Delhi, mostrar alternativas más baratas no subió el interés por el seguro temporal
(F-1544, 🟢A). Lo que sí subió la cobertura fue darla ya puesta: una universidad aumentó el seguro básico y casi nadie lo deshizo
(F-1541, 🟢A), aunque eso es seguro de grupo. Queda una razón para no enterrar la idea: el costo personalizado en dinero sí mueve
el cambio de plan en Medicare (F-1125, 🟢A). **Jugada:** probar la cotización inmediata antes de que el asesor hable, y medir pólizas
emitidas, no comprensión. Antes, preguntar en Perú cuánto cree la gente que cuesta: si no lo infla, la palanca no existe aquí.
- **Evidencia:** F-231 (🔵B, comprensión), F-232 (🟡C, encuesta de gremio de EE. UU.); en contra o como límite: F-1541, F-1542,
  F-1544 (🟢A), F-1543 (🟡C); a favor del costo personalizado, en otro seguro: F-1125 (🟢A)
- **Confianza:** Media-Alta → **Media** en que el precio percibido esté inflado (EE. UU.; en Perú no está medido); **Baja** en que
  corregirlo venda más pólizas. Predicción: P30.
**[Ledger 2026-12-30]** Leído completo, el informe de RGA trae el detalle: el lenguaje simple solo no mejoró la comprensión; con preguntas
frecuentes y visuales subió 21%, y con calculadora y preguntas por necesidad, 28%. Un avatar de IA rindió 5,5% menos que una persona (F-1652, 🟡C). La propia
autora advierte que comprender no es comprar, que es justo lo que este reto ya decía.
- **Actualizado:** 2026-12-30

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
**[Ledger 2026-12-09]** Lo nuevo empuja en la misma dirección. El meta-análisis más grande disponible (54 muestras,
19 países) liga capacidades de *innovación* con desempeño, pero no aísla el diseño: no existe un meta-análisis del
diseño sobre el desempeño (F-1137, 🟢A). Lo que predice el éxito del equipo de diseño es su integración con el negocio,
no dónde reporta (McKinsey 2022, F-1152, 🟡C); y menos de la mitad de los equipos mide su impacto en todos los
proyectos (Forrester, F-1150, 🟡C). Los recortes de 2025-2026 a equipos de diseño e investigación (Google Cloud,
Sonos; F-1139, F-1140, 🟠D) muestran el costo de no tener ese argumento: el diseño que no se puede defender por
mecanismo es el primero en caer cuando se recorta.
- **Evidencia:** F-266 (🔴E de facto pese a origen McKinsey — sin significancia ni réplica), F-268
  (🔴E de facto, eco de cita), F-269 (🟡C, N=8), F-327 (🔴E, sin fuente primaria), F-328 (🟠D, TEI
  pagado por vendor), F-262 (🟡C, pruebas A/B a escala contadas en una revista de práctica — la mayoría de los cambios
  probados no mueve la métrica); en contra o de matiz: F-917, F-1419, F-1420, F-1421, F-1422 (🟢A)
- **Confianza:** Alta en descartar multiplicadores; **Alta → Media** en que el valor llegue por goteo (2026-12-23) — no es que el diseño no valga, es que las cifras espectaculares que circulan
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
**[Ledger 2026-12-11]** Tres piezas nuevas, las tres a favor del mecanismo. Primera, una cifra que sí resiste: un
estudio de eventos con 264 premios de diseño encontró que la bolsa sube alrededor de 1% en dos días, más en
empresas chicas (Xia, Singhal y Zhang, 2016, F-1301, 🟢A). Es chica, pero es causal y es lo que se puede defender en
un comité. Segunda, el «$1 en UX rinde $100» se rastrea hasta un reporte de Forrester de 2013 y antes a Tom Gilb e
IBM, no al de 2016 que se suele citar (F-1305, 🟠D): otra cifra viajera. Tercera, el mercado de la profesión se
estrecha: la proyección oficial de empleo de diseñadores gráficos en EE. UU. pasa de +2% a −2% (F-1304, 🔵B), y
Figma cae en bolsa porque la IA le baja el margen de 86% a 82% (F-1300, 🟠D). El valor del diseño se defiende hoy con
efecto medido y con quién captura el margen, no con multiplicadores. Confianza sin cambio (Alta).
**[Reto 2026-12-23]** Resiste con matiz, y me corrijo en dos puntos. Primero, dije que el valor «se acumula en mejoras de
0,1-0,2%»: los datos de Bing muestran lo contrario de un goteo, unas pocas ideas dan casi toda la ganancia (F-917, 🟢A).
Segundo, cité el artículo de Kohavi y Thomke como nivel A y como prueba sobre rediseños; es nivel C y habla de cambios
probados en productos digitales (F-262). Lo nuevo es que ya hay con qué defender el diseño sin cifras virales: en 651
empresas seguidas 20 años, la capacidad de diseño acompaña al crecimiento de ventas, más donde marketing y operaciones son
fuertes (F-1419, 🟢A). El efecto tiene condiciones: es nulo por sí solo cuando la empresa no vende bajo su marca corporativa
(F-1422, 🟢A), y un diseño muy nuevo vende menos al inicio y crece más después (F-1421, 🟢A). Son asociaciones, miden producto
físico y no seguros. **Jugada (instinto, no dato):** en un comité, pedir plazo y no multiplicador; probar muchas ideas chicas
buscando la que rinde mucho, y no juzgar un rediseño grande por su primer trimestre.
**[Ledger 2026-12-26]** Ya existe la repetición del estudio de McKinsey que el 23 no encontré: 144 empresas, crecimiento cerca del
doble que su industria y 6 a 7 puntos más de retorno al accionista (F-1539, 🟡C). No la uso como multiplicador: la firma un
coautor del original, quedan 144 empresas frente a 173 en 2018 y el propio informe dice que es correlación. Confianza sin cambio.
- **Actualizado:** 2026-12-26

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
**[Ledger 2026-12-09]** Llegó un bloque fuerte sobre adulación de la IA (F-1156 a F-1194). Tres hallazgos tocan
esta tesis: los modelos de frontera ceden ante la réplica del usuario en ~58% de los casos (F-1156, 🟢A); un chatbot
que empuja al proveedor dominado lleva a peores elecciones y avisar que está sesgado no lo corrige (F-1164, F-1165,
🟡C); y en decisiones la combinación persona-IA rinde en promedio peor que el mejor de los dos solos (Vaccaro y
colegas, F-1170, 🟢A). El riesgo de un asesor conversacional ya no es solo que espante con datos sensibles: es que
diga lo que el cliente quiere oír o lo que el vendedor quiere vender.
- **Evidencia:** F-253, F-254 (🟢A, personalización con IA reduce conversión bajo saliencia de
  privacidad), F-242 (🟢A, meta-análisis PRISMA 90 estudios, explicabilidad → confianza moderada, no
  dominante), F-244 (🟢A, explicaciones sin verificabilidad producen sobre-confianza), F-246 (🟢A,
  explicaciones sí ayudan, pero solo en tareas difíciles)
**[Reto 2026-12-18]** La tesis exageraba el lado oscuro. En promedio, personalizar sí convierte: un metaanálisis de
53 experimentos halla efecto modesto a favor de la publicidad personalizada, explicado por la relevancia y no por la
intrusividad (F-1394, 🟢A), y uno de 290 estudios no encuentra la U invertida, sino una curva en J: más
personalización, más persuasión (F-1395, 🔵B, solo resumen). El efecto contrario aparece en condiciones concretas:
cuando la privacidad está a la vista (F-253, experimento de 360 personas en revista de revisión rápida) o el consejo
se siente intrusivo (F-254). Ninguna fuente aísla datos de salud o de manejo, que es donde opera Rimac. La jugada
cambia de «no personalizar con dato sensible» a «personalizar con lo que el cliente reconoce como suyo y relevante,
y no mostrar inferencias que no dio».
- **Confianza:** Alta → **Media** en que la personalización reduce la conversión (es la excepción, no la regla);
  Alta en que la explicabilidad sin verificabilidad genera sobre-confianza (F-244, F-246, sin cambio); la
  extrapolación a telemática/UBI peruana sigue siendo instinto razonado, no medido en Perú. Predicción: P21.
  Actualizada: 2026-12-18.
**[Ledger 2026-12-26]** Dos estudios sin revisión por pares separan gustar de mover. Un chatbot dio la razón al usuario 87% de las
veces, frente a 47% de una persona, y gustó más, pero no cambió donaciones con dinero real (F-1538, 🟡C). Un asistente objetivo fue
más preciso y peor calificado que los aduladores (F-1540, 🟡C). Para vender: la satisfacción con el asesor de IA no
sirve como indicador de conversión ni de calidad. Confianza sin cambio.
- **Actualizado:** 2026-12-26

### 23. Dirigir al paciente hacia un canal de atención más barato (triaje remoto/telesalud) abarata el episodio, no siempre la cuenta total (matizada el 2026-12-24) — y es el mecanismo con la reactancia documentada más fuerte del sector cuando se percibe como interés del pagador, no del paciente
Evidencia convergente —mayormente RCT y cuasi-experimentos de sistemas públicos (VA,
NHS, Países Bajos), transferida a aseguradora comercial— confirma que dirigir al
paciente hacia el canal correcto de menor costo (enfermera de triaje antes que
emergencias) sí reduce gasto real: -USD 404/28 días vs. ED en la VA, caída de 38%→36%
en derivación a ED tras acceso on-demand (>1M llamadas), 9.5% de desvío seguro en un
ensayo por conglomerados belga hecho en la puerta de urgencias, no a distancia (solo 2.4% de lo desviado terminó hospitalizado). El único caso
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
- **[Ledger 2026-12-15]** El ahorro depende de que el canal barato *reemplace* al caro. Cuando el canal se ofrece
  directo al afiliado, sin puerta de entrada, ocurre lo contrario: en un plan de empleados públicos de California, solo
  12% de las consultas por telemedicina reemplazó otra consulta, 88% fue uso nuevo y el gasto neto subió US$ 45 por
  usuario aunque cada consulta costaba menos (Ashwood y colegas, 2017, F-1374, 🔵B). Las herramientas digitales de
  diabetes tampoco bajan el gasto neto (PHTI, 2024, F-1375, 🔵B). La tesis vale para el steering con triaje humano
  antes de emergencias; no vale para abrir un canal barato y esperar que se desvíe solo. Confianza: Alta → **Media**
  en que el canal barato ahorre por sí mismo; Alta en el triaje humano que actúa como puerta.
- **[Reto 2026-12-24] Cae en parte.** El triaje humano tampoco garantiza ahorro. En el ensayo más grande encontrado (42
  consultorios británicos, 20.990 pacientes), el triaje telefónico por enfermera subió 48% los contactos en 28 días y el
  costo quedó igual, unas £75 por paciente (F-1425, 🟢A). El piloto de la línea NHS 111 no movió las visitas a urgencias
  y subió 2,9% las salidas de ambulancia (F-1426, 🟢A). A favor: en una aseguradora privada de EE. UU., empezar por
  atención virtual abarató 9%-33% el episodio en 12 de 16 enfermedades (F-1427, 🔵B), aunque no mide si la gente consulta
  más. En Suecia el ahorro total es modesto y viene de los pacientes de bajo riesgo (F-1428, 🔵B). Regla: el canal barato
  ahorra cuando reemplaza una visita a emergencias que iba a ocurrir; si se pone delante de una consulta común, agrega un
  paso. Jugada: medir el gasto total por afiliado, no el costo por llamada, y ofrecerlo a quien ya iba a emergencias.
- **Confianza vigente (2026-12-24):** Alta → **Media** en que el triaje humano ahorre por sí mismo; Media en que abarate
  el episodio en una aseguradora privada (antes solo había un caso de rigor D); se mantiene Alta en la reactancia, que
  este reto no puso a prueba.
- **Actualizado:** 2026-12-24

### 24. La interfaz generada dinámicamente por IA ("generative UI") ya tiene evidencia real — y es un empate técnico, no la ventaja que promete el marketing: sube la preferencia declarada, baja específicamente la usabilidad de soporte (matizada el 2026-12-25: frente a un chat de texto sí mejora la tarea; frente a una pantalla bien diseñada, nadie lo ha probado)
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
- **[Ledger 2026-12-15]** La evidencia nueva sobre IA en el trabajo de diseño va en la misma dirección de "empate
  con letra chica": la IA sube la creatividad en la etapa de ideas porque destraba la primera solución, pero los
  diseñadores expertos no ganan en la ejecución (experimentos en *Information Systems Research*, 2025, F-1321, 🟢A);
  con IA la calidad sube en cada momento, pero el esfuerzo cae y el resultado final puede quedar peor (Chen y colegas,
  2025, F-1322, 🔵B); en equipos con un agente de IA, el texto mejora y las imágenes humanas siguen rindiendo más en
  campo (Ju y Aral, 2025, F-1320, 🔵B). Jugada: usar IA para abrir opciones y para que los no diseñadores prototipen,
  no para cerrar la pieza final. Confianza sin cambio.
**[Reto 2026-12-25 — cae en parte]** Yo decía que toda la evidencia a favor era gusto y no desempeño. Ya no es cierto. Un
estudio con 24 personas halló más eficiencia y usabilidad cuando la persona y el agente arman juntos la interfaz (F-1527,
🟢A); generar controles dentro de un chat bajó el tiempo de tarea y el esfuerzo mental frente al texto (F-1528, 🔵B); y
añadir ayudas sobre la página original tomó unos 182 segundos frente a 242 con un chat lateral (F-1529, 🟡C, preprint).
**Error propio corregido:** usé como prueba en contra dos trabajos que miden otra cosa. F-382 evalúa pantallas estáticas
hechas con herramientas para diseñadores, y F-384 revisa herramientas para crear aplicaciones sin código. Ninguno mide una
interfaz que se arma frente al cliente; ahí sus fallas de ayuda, errores y consistencia son una alerta razonable, no un
resultado. **Lo que sigue en pie:** el rival en los estudios favorables es un chat u otra herramienta de IA, no una pantalla
hecha por un buen equipo; las muestras son chicas, de una sola sesión, y no hallé pruebas publicadas con clientes reales ni uso repetido.
**Jugada:** en un asistente de seguros, no hacer escribir al cliente lo que puede marcar. Generar controles dentro de la
conversación, con piezas ya aprobadas, y dejar fijas las pantallas de pago, siniestro y firma (instinto razonado).
- **Confianza tras el reto:** Alta → Media en el «empate técnico», que mezclaba rivales distintos; Media en que los controles
  generados superan al chat de texto en tareas con varias preguntas; Baja en que superen a una pantalla bien diseñada; sin
  prueba en seguros ni en Perú. Predicción asociada: P28.
- **Actualizado:** 2026-12-25

### 25. La rentabilidad del insurtech no depende del canal digital ni de la IA — depende de disciplina de suscripción, y hoy hay evidencia auditada de ambos signos dentro del mismo subsector (matizada el 2026-12-19: la brecha se achicó a Root apenas rentable frente a Lemonade cerca del equilibrio, y la disciplina se ejerce con tecnología, no contra ella)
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
**[Ledger 2026-12-09]** Mapfre Perú da el ejemplo local: utilidad +24% con ratio combinado de 102,4% (F-1129,
F-1130, 🔵B). Una utilidad que crece con pérdida técnica es renta de inversiones, no disciplina de suscripción;
quien la lea como éxito del negocio asegurador lee mal.
- **Evidencia:** F-449 (🟢A/filing SEC, Root Inc. 10-Q/10-K), F-450 (🟡C/agregador sobre datos SEC +
  carta a accionistas, Lemonade), F-1396 y F-1397 (🔵B, cartas del 3T 2026), F-1398 (🟡C, encuesta WTW)
- **Confianza (hasta el 2026-12-19; la vigente está en el reto de abajo):** Alta en que la divergencia es real y auditada (ambas fuentes se apoyan en datos de
  filing, no en autorreporte de marketing); Media-baja en la causa — el propio node deja la pregunta
  abierta (H29) y advierte que ninguna cifra controla por mix de producto o antigüedad de cartera. Leer
  "digital = rentable" o "digital = insostenible" en cualquiera de las dos direcciones sería forzar una
  lectura que la evidencia todavía no sostiene.
- **Actualizado:** 2026-12-19
- **[Reto 2026-12-19 — cae en parte]** El 91,4% de Root que abre esta tesis no aparece en lo publicado: la ficha
  (F-449) se corrigió el 2026-10-12 a 98,2% para 2025, y la tesis siguió repitiendo el número viejo. En el 3T 2026 Root
  tuvo 97,2% y US$14,4 M de utilidad, con prima −8% y una decisión explícita de no crecer en el canal directo donde el
  retorno no alcanzaba (F-1396). Lemonade sigue perdiendo (US$43,7 M en el trimestre) pero su siniestralidad de 12 meses
  bajó a 60% y guía su primer EBITDA ajustado positivo (F-1397). La brecha de «casi 50 puntos» ya no existe: queda una
  apenas rentable y otra cerca del equilibrio operativo. Y la dicotomía falla: las aseguradoras con analítica avanzada
  tienen ratios 6 puntos mejores (F-1398, 59 aseguradoras, asociación). **La jugada reformulada:** la tecnología es
  condición necesaria y no suficiente; lo que separa es usarla para decir que no (tarifar fino y renunciar a crecer
  donde no rinde). Para RIMAC: medir a un socio insurtech por ratio combinado y por la prima que rechaza, no por su
  capa de IA. **Confianza:** Alta → Media en la divergencia; Media-baja en la causa; Media en «necesaria, no
  suficiente». Predicción: P22.
- **[Matiz 2026-10-04]** F-481/F-509/F-510 (Q2 2026): Root 92,1% pero prima −1%, acción −10%; Lemonade loss ratio
  bruto 60% (7 pp de desarrollo favorable) con pérdida neta de US$43 M y acción −24%. El mercado exige crecimiento
  rentable, no solo ratio sano. Confianza sin cambio (Alta en divergencia, Media-baja en causa).
- **[Ledger 2026-12-11]** El patrón «la utilidad la pone la inversión» ya es del sistema peruano entero a setiembre de
  2026 (F-1230, 🟠D), con Interseguro como ejemplo: ingresos por inversiones de S/278 M con rendimiento de 6,6%
  (F-1232, 🟡C). Confirma la lectura de la tesis 11; no cambia esta.

### 26. Ante El Niño, quien compra el paramétrico es la caja para cuidar su cartera; la liquidez del hogar sigue sin cubrir, y el canal solo no la resuelve (reformulada el 2026-12-28: el contrato debe decir qué recibe el cliente y cuándo paga la prima)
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
  probada en Perú); Baja en el dimensionamiento. *(Confianza anterior al reto del 2026-12-28; la vigente está al final de la tesis.)*
- **[Ledger 2026-12-11]** Los grupos financieros ya provisionan El Niño: Credicorp (con Pacífico) e IFS (con
  Interbank e Interseguro) restaron provisiones anticipadas a su 3T 2026; IFS habría ganado S/544 M sin ellas, frente
  a ~S/455 M (F-1231, F-1232, 🟡C). El banco teme la cartera de crédito del hogar; eso es justo el comprador de la
  protección de cartera que propone esta tesis. El PNUD publicó un diagnóstico de microseguros centrado en desastres
  (F-1239, 🔵B, sin cifras vistas). Sube a Media-alta que el canal B2B2C tenga comprador; el tamaño sigue sin medir.
- **[Ledger 2026-12-26]** El ENFEN alargó el pronóstico: El Niño costero seguiría en magnitud extraordinaria hasta marzo de 2027 y
  terminaría entre julio y agosto, con caudales altos hacia la costa central y sur desde enero (F-1537, 🔵B). Lectura mía: para esta temporada ya
  es tarde para lanzar cobertura nueva, porque el riesgo es público; lo que se gana ahora es pagar rápido y preparar el
  acuerdo con cajas y empleadores para la siguiente. Confianza sin cambio.
- **[Reto 2026-12-28: cae en parte]** Junté dos negocios distintos: proteger la cartera de la caja y darle plata al hogar.
  **El primero ya existe.** Caja Piura contrató en agosto un paramétrico de hasta S/35 M contra lluvia y sequía, que le costó S/4 M, y su
  presidente dice que ya cobró más de lo que pagó (N-7, prensa). Cobra la caja; la nota no dice que algo llegue al cliente. **El
  segundo no se resuelve con el canal.** En Malaui, exigir el seguro junto con el préstamo bajó 13 puntos la toma del préstamo
  (F-1552, 🟢A). En Ghana, el préstamo asegurado llegó a más gente porque la entidad aprobó más, no porque la gente pidiera más
  (F-1553, 🟢A). En Colombia dio igual ofrecerlo con el préstamo o semanas después (F-1554, 🟡C). Lo que sí movió la compra fue
  cuándo se paga: 72% con la prima descontada en la cosecha, 5% por adelantado (F-1551, 🟢A, Kenia).
  **Jugada corregida:** vender la protección de cartera por lo que es, y en ese mismo contrato pactar qué recibe el deudor (cuotas
  condonadas o plata) y cobrar la prima cuando le entra el ingreso, no al inicio. **Instinto:** una póliza comprada en agosto, con El
  Niño ya anunciado, que se paga sola en meses, huele a prima corta para el asegurador; crecer ahí sin cerrar la venta antes del
  pronóstico es comprar pérdida.
- **Confianza vigente (2026-12-28):** Media-alta en que el índice vendido directo y cobrado por adelantado no escala; Media-alta en que las cajas
  compran protección de cartera; **Media → Baja** en que ese canal, por sí solo, le lleve liquidez al hogar; Media en que cobrar la prima al
  momento del ingreso suba la compra (un experimento fuerte, rural, de otro país); Baja en el tamaño.
- **Evidencia del reto:** F-1551, F-1552, F-1553 (🟢A), F-1554 (🟡C); N-7 (prensa, no es respaldo)
- **[Ledger 2026-12-30]** Hay una jugada que no necesita póliza nueva: prevenir. En Picsi (Chiclayo), kits para proteger la vivienda, entregados
  por un pronóstico, redujeron cerca de 63% la escala de daño cuando llegó El Niño costero de 2017 (F-1597, 🟢A). Para quien ya aseguró casas
  en el norte, repartirlos puede ser siniestro evitado (instinto: falta el costo por kit). El calendario apura: caudales sobre lo normal
  en la costa central entre enero y marzo (F-1601, 🔵B). Ojo con leer el pronóstico equivocado: NOAA ve lo neutral como lo más probable en abril-junio (F-1598, 🔵B),
  pero mide el Pacífico central, y en 2017 esa confusión ya frenó decisiones en Perú (F-1592, 🔵B). Confianza sin cambio.
- **Actualizado:** 2026-12-30

### 27. Las muestras sintéticas generadas por LLM sirven para ordenar hipótesis, no para estimar efectos ni elegir segmentos — y calibrar con dato humano de la categoría es lo que funciona (matizada el 2026-12-27: ordenar ya tiene prueba en *Nature*; el tamaño empieza a poder pronosticarse, pero no simulando personas)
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

**Reto del 2026-12-27: cae en parte.** Lo de «sirven para ordenar» sale más fuerte: el estudio de los 70 experimentos ya está publicado en *Nature* (F-1545, 🟢A) y el modelo acierta casi como
un grupo de pronosticadores humanos, aunque infla los tamaños. Lo de «no estiman efectos» era demasiado redondo. Pedirle a un modelo reciente que pronostique el efecto a partir del plan de un estudio dio un error
mediano de 0,053 desviaciones estándar en 36 artículos de economía (F-1546, 🟡C, preprint). Eso es pronosticar, no simular clientes: mezclé dos usos distintos. Para la simulación la advertencia sigue: que las respuestas
se parezcan a las humanas casi no dice si aciertan el efecto, y menos en conducta (F-1547, 🟡C); y 72% de las coincidencias de GPT-4 también las lograba decir «efecto cero» (F-1548, 🟡C). Tampoco calibrar es lo único que
funciona: cambiar la forma de preguntar llevó a consumidores sintéticos a 90% de la consistencia humana en intención de compra, en datos de una sola empresa de cuidado personal (F-1549, 🟡C). Nada de esto es de seguros ni de Perú.
**Jugada actualizada:** para decidir qué mensaje probar primero, pedirle al modelo el pronóstico del experimento y compararlo siempre con «no pasa nada»; usar al cliente sintético para escuchar razones, no para medir; y cerrar con personas reales.
- **Evidencia:** F-552, F-597, F-563, F-1112, F-1545 (🟢A); F-1546 a F-1549 (🟡C, preprints, reto del 2026-12-27); F-1113 (🔵B, preimpresión); F-547, F-556, F-558, F-559 (🟡C, preprints/documentos de trabajo)
- **Confianza:** Alta en que sirven para ordenar hipótesis (sube el 2026-12-27, F-1545; encuestas de EE. UU.); Media-alta en que simular personas no estima bien el tamaño ni los segmentos; Media en que ningún uso de estos modelos lo estime (baja, F-1546); Media en que calibrar sea el camino principal; Baja en seguros y en Perú, sin prueba directa.
- **Actualizado:** 2026-12-27

### 28. En lealtad, el premio mueve la conducta que premia mientras está prendido; que deje valor nuevo hay que probarlo — y en América Latina ya hay pruebas causales, pero en bancos y ahorro, no en seguros ni en retail peruano (reformulada el 2027-01-02)
El node `lealtad-gamificacion-recompensas-retail.md` (F-1066 a F-1110) deja un cuadro corto. El meta-análisis de 429 efectos (F-1068, 🟢A) confirma que los programas de lealtad mueven la compra más que la actitud. Pero al corregir la autoselección de los miembros, el efecto sobre la cuota de gasto es unas 7 veces menor que el ingenuo (F-1069, clásico de 2007). Un programa de umbral subió ventas de tienda ~6% durante 8 semanas (F-1075, leído solo por secundaria). El único experimento fuerte de gamificación (F-1071, centro comercial de Asia) dio +21-23% con insignias y tablas, y el efecto sobrevivió al retiro; el cupón subió más pero se apagó. En supermercado, el único campo aleatorizado dio nulo (F-1082). Los rediseños que quitan valor al cliente generan rechazo (Starbucks 2016 y 2026, F-1087 a F-1091) y las cifras de éxito de las empresas son correlaciones (F-1097, F-1098, 🔴E/🟡C). En Perú y LatAm solo hay prensa e intenciones declaradas (Mifarma, Cencosud, Falabella; F-1099 a F-1101, 🟠D). **Jugada:** si RIMAC o un aliado de farmacia/retail va a premiar conductas (renovar, chequeos, uso de beneficios), tratarlo como hipótesis a testear con grupo control propio y medir margen y retiro del premio; no importar el +21% de Asia como proyección. Nunca citar el 6% ni los porcentajes de F-1075 hacia fuera sin abrir el original. **Instinto (sin fuente en el ledger):** en seguros el premio por conducta choca con la selección adversa y con el riesgo de debilitar la motivación de quien ya cumplía; la entrada 6 de Intuición apunta a lo mismo.
**[Reto 2027-01-02]** La versión anterior decía que mueve el programa y no el juego, y que en América Latina no había una sola prueba causal. Las dos frases caen.
- **El juego sí mueve:** un banco latinoamericano apagó 50 días su módulo de ruletas, sorteos y puntos, y cayeron los ingresos a la app, los pagos de servicios y los pagos puntuales de préstamos (F-1666, 🟢A; cifras vistas por buscador). Al apagarlo se fue el efecto, al revés que en el centro comercial de Asia (F-1071).
- **Mover no es sumar:** en Colombia, con 387.000 trabajadores, los sorteos cambiaron la fecha del depósito y casi no el ahorro total, y desplazaron seguros de vida e invalidez (F-1668, 🟡C). En México, un sorteo de dos meses sí trajo clientes nuevos y ahorro por 2 a 3 años (F-1669, 🟡C). En un minorista chileno, el canje con efectivo subió los canjes y bajó las compras siguientes (F-1670, 🔵B).
- **Dónde está la plata:** un programa simple, sin niveles, vale sobre todo porque el cliente se queda, no porque gaste más en cada visita (F-1667, 🟢A).

**Jugada corregida:** premiar lo que de verdad falta (el cliente nuevo, la renovación), no lo que el cliente ya iba a hacer. Medir el total de 12 meses y no el mes del premio, vigilar si el cliente suelta otra cobertura y presupuestar el apagado antes de prender. Lo de la renovación en seguros es instinto: ninguna de estas pruebas la mide.
- **Evidencia:** F-1068, F-1069, F-1071, F-1082 (🟢A, arbitrados); F-1075 (🟢A, solo secundaria); F-1084 (🟡C); F-1087 a F-1091, F-1099 a F-1101 (🟠D/🔴E); F-1666, F-1667 (🟢A), F-1670 (🔵B), F-1668, F-1669 (🟡C)
- **Confianza:** Media en que el premio mueve la conducta premiada mientras dura; Baja en que deje valor nuevo, y Baja en seguros y en el Perú (sin dato propio; casi todo leído por resumen o buscador).
**[Ledger 2026-12-30]** Aparece la primera prueba causal peruana de una mecánica de juego, aunque en escuelas y no en retail: con 60.000
alumnos, mostrar rachas y mandar recordatorios personalizados subió el uso de una plataforma de matemáticas (F-1558, 🔵B). Las rachas mueven
al que ya entraba; el recordatorio trae al que no. En una app de encuestas, el juego subió uso y valor, pero quien se queda pegado al
juego rinde menos (F-1559, 🔵B, observacional). En retail peruano sigue sin haber prueba.
- **Actualizado:** 2027-01-02

### 29. En salud empresarial la renta viene de que comparar es difícil, no de que el cliente sea inerte — y el regulador peruano ya empezó a mirarla
Cambiar de aseguradora de grupo es raro y caro. En Massachusetts, el empleador casi no reacciona al precio de su aseguradora
actual y sí al de las demás; el costo de cambiar se estima cerca de la mitad de la prima (F-1503). En Perú, solo 2,7% de las
empresas cambió de EPS entre 2024 y 2025, y dos EPS concentran cerca del 91% de los aportes (F-1513). El precio es lo peor
calificado, y aun así nadie se va. El empleador, además, decide por costo: 74% sigue la tendencia del costo y solo 17,2% recibe
datos de satisfacción en sus reportes (F-1511). **Dónde está la plata:** ganar una cuenta exige un descuento de entrada; la
utilidad está en renovarla bien y en saber cuál no conviene renovar. **Dónde se quema:** subir el precio confiando en la inercia
mientras el costo médico crece más que la prima (tesis 17). El Indecopi ya recomendó publicar estadísticas de renovaciones y
cambios (F-1513): si se cumple, el cliente podrá comparar y la renta se achica.
**En contra:** la inercia no es universal. En una aseguradora de EE. UU. con empresas pequeñas y medianas solo se quedó cerca del
54%, y las que se fueron tenían un costo esperado 9% mayor (F-1504). Y retener no prueba inercia: también puede ser que cambiar
exige votación de los trabajadores (F-1514, guía no oficial).
**Jugada:** entregar al empleador, antes de la renovación, un reporte de costo evitado, uso y tiempos de respuesta de su propia
cuenta. Es barato, le da a recursos humanos con qué defender la compra y prepara el terreno para cuando haya comparación pública
(instinto razonado, sin prueba causal).
- **Evidencia:** F-1503 y F-1504 (🟡C, documentos de trabajo de EE. UU.), F-1513 (🟠D, prensa sobre informe oficial), F-1511 (🟢A,
  leída por nota de Stanford), F-1514 (🟠D)
- **[Reto 2027-01-01: cae en parte]** El título decía «se queda por inercia, no por satisfacción». No tengo prueba de ninguna de las dos
  mitades, así que lo cambié. **Lo que cae:** que cambiar sea raro en general y que la renta salga de que el cliente se queda. En EE. UU., la
  dificultad para comparar sube la prima y también la rotación, 64% en la póliza promedio (F-1663, 🟢A, modelo con datos de 1997). Un
  mercado puede cobrar de más y perder clientes a la vez. El 54% de retención de F-1504 ya salió en revista arbitrada y su resumen también habla de
  cambios entre aseguradoras. **Lo que aguanta:** en Perú casi nadie se mueve (2,7% de las empresas, F-1513), y el Indecopi culpa a lo difícil
  de comparar y a las fricciones del traspaso. **Lo nuevo:** la concentración no le cuesta igual a todos; sube la prima de las empresas
  medianas y baja la de las grandes (F-1664, 🟢A, EE. UU.). **Jugada corregida:** el reporte de renovación debe traer primas, copagos y red en un
  formato que se pueda comparar, y empezar por la empresa mediana, que negocia peor (instinto para Perú). SUSALUD ya puso a comentarios un
  reglamento nuevo para elegir EPS (F-1665, texto sin leer): quien viva de la confusión tiene fecha de caducidad.
- **Confianza:** Media en que cambiar es raro en Perú; Media en que la renta viene de lo difícil de comparar; **Baja** (antes Media-baja) en que la
  causa sea inercia del cliente y no reglas, votación o conformidad.
- **Actualizado:** 2027-01-01

## 💰 Oportunidades

- **El reporte de renovación como producto (2026-12-25).** En salud empresarial, el empleador decide por costo y casi nunca ve
  datos de satisfacción (F-1511). Quien le entregue el costo evitado y los tiempos de atención de su propia gente llega a la
  renovación con un argumento que el competidor no tiene. Probarlo con la mitad de la cartera y comparar renovación y descuento
  concedido (tesis 29).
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

- **Que el cliente pregunte por seguros y la respuesta no pase por tu página (2026-12-30).** Cuando Google muestra un resumen de IA, la gente
  hace clic en un enlace en 8% de las visitas, frente a 15% sin él (F-1620, 🔵B, asociación, EE. UU.); dos proveedores ven caídas mayores con otros métodos (F-1628,
  F-1629, 🟡C). Pero el buscador no se muere: las consultas crecen (F-1623, 🔵B) y si la IA lo reemplaza sigue en disputa (F-1630 contra
  F-1631, 🟡C). En Perú solo 16,3% usa herramientas de IA (F-1636, 🔵B). **Jugada:** no mover el presupuesto de búsqueda por miedo;
  separar las consultas informativas de las de marca y medir cotizaciones, no visitas. **Instinto:** el que publique la respuesta más clara
  y verificable sobre coberturas será el que la IA cite.
- **Confundir cuenta retenida con cuenta contenta (2026-12-25).** Con 2,7% de cambio anual entre EPS y el precio como lo peor
  calificado (F-1513, 🟠D), una retención alta dice poco del servicio. Si el regulador hace pública la comparación, la
  insatisfacción guardada puede salir de golpe. Señal temprana: empresas que piden cotización aunque renueven (instinto).
- **Un asesor de IA que adula vende mal y deja rastro (2026-12-09).** Los modelos de frontera ceden ante la réplica
  del usuario en ~58% de los casos (F-1156, 🟢A) y prefieren la respuesta que coincide con lo que la persona ya cree
  (F-1159, 🟢A). Un chatbot que empuja la opción dominada lleva a peores elecciones aunque se avise que está sesgado
  (F-1164, F-1165, 🟡C), y los legos ceden ante una explicación convincente donde los médicos no (F-1182, 🟢A).
  Jugada: antes de poner un asesor conversacional a vender seguros, medir cuánto cede y a quién empuja, con una
  batería de réplicas del cliente; no basta con un aviso. Contrapeso: ante fraude evidente los modelos sí advierten
  aunque el inversor insista (F-1167, 🟡C), y suprimir la adulación puede impedir que corrijan con evidencia real
  (F-1169, 🟡C). Instinto: el primer reclamo regulatorio en Perú contra un asesor de IA será por recomendar el
  producto caro, no por privacidad.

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
- **Vender o comprar un programa de bienestar corporativo con la promesa de bajar el costo médico.** Dos ensayos
  aleatorios grandes en EE. UU. no encontraron efecto en gasto, uso ni ausentismo a 18, 30 y 36 meses (Jones, Molitor y
  Reif, 2019, F-1360; Song y Baicker, 2019 y 2021, F-1362, F-1363; todos 🟢A): suben tamizajes y hábitos declarados, y el
  programa atrae a quienes ya estaban sanos. El "US$ 3,27 por dólar" que circula viene de estudios observacionales
  superados por esos ensayos (F-1364, 🔵B). El retorno que sí tiene prueba está en manejar enfermedades ya presentes
  (F-1365, 🔵B, financiado por la empresa) y en quitar copagos de medicamentos clave (F-1369, 🟢A). En salud colectiva
  para empresas peruanas, el bienestar se vende como retención y experiencia, nunca como ahorro.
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
- **Apostar el modelo de farmacia-frente-primario (tesis 9) a una ley que no existe, o a un
  canal con un solo dueño.** (2026-12-14) El PL 08488 tiene dictamen, no aprobación (F-1315), y
  tiene oposición gremial (F-1316). La red con escala nacional es de un grupo que compró a su
  rival sin revisión de fusiones y fue sancionado por concertar precios (F-1317). Jugada: diseñar
  el piloto para que funcione sin la ley y negociar con más de una cadena (o con boticas
  independientes) para no entregar la relación con el cliente a un socio que fija el precio.
  La parte de «socio que fija el precio» es instinto de negocio, no dato.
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

> 24 heurísticas madre destiladas de 442 casos de lectura (detalle de cada caso en
> `research/lobo/intuiciones_casos.md`). Una tesis es una apuesta de negocio con evidencia y confianza;
> una heurística madre es una regla de juicio que sirve para cualquier evaluación. **Solidez:** un caso
> leído solo por búsqueda o resumen es *provisional*; una madre pasa a *firme* cuando al menos dos de
> sus casos vienen de lectura completa. Hoy: 2 casos de lectura completa, 437 débiles,
> 3 sin dato. Sección generada con `python research/lobo/lobo.py madres`
> a partir de `research/lobo/madres.json`: no editar a mano.

### 1. Un efecto famoso no es un parámetro: antes de diseñar sobre él, buscar la réplica grande
Muchos clásicos de la psicología se encogen o desaparecen cuando varios laboratorios los repiten con protocolo fijo: el priming, la fuerza de voluntad que se agota, el color rojo, las poses de poder, la disonancia. La fama mide novedad, no solidez. Los dos mejores predictores baratos de que un efecto resista son la fuerza de la evidencia original y qué tan poco sorprendente era.
**Cómo se usa:** ¿Hay una réplica con varios laboratorios o preregistrada? Si dio cero, el efecto no entra al diseño; si dio la mitad, se usa la mitad.
- **Casos (34):** 31, 81, 111, 159, 190, 193, 201, 203, 209, 211, 219, 222, 223, 225, 248, 258, 260, 261, 267, 268, 275, 277, 286, 287, 288, 310, 312, 318, 325, 333, 340, 341, 358, 366
- **Fuentes más sólidas:** F-17 (A), F-119 (A), F-430 (A), F-657 (A), F-663 (A), F-679 (A)
- **Solidez:** provisional — 0 de 34 casos con lectura completa
- **Último caso:** 366 (2026-12-07)

### 2. El promedio esconde: pedir el desglose antes de creer la cifra
Un efecto promedio puede mezclar segmentos que se mueven en direcciones opuestas, un resultado malo con varios neutros o dimensiones que no se mueven juntas. Si la heterogeneidad es muy alta, no hay un efecto común que promediar: el contexto pesa más que la cifra.
**Cómo se usa:** Pedir el desglose por segmento, por resultado y por dimensión antes de usar el número.
- **Casos (29):** 21, 56, 59, 64, 66, 80, 84, 95, 99, 103, 107, 109, 110, 124, 131, 139, 188, 292, 298, 363, 369, 385, 389, 407, 412, 417, 424, 426, 431
- **Fuentes más sólidas:** F-18 (A), F-23 (A), F-42 (A), F-43 (A), F-178 (A), F-219 (A)
- **Solidez:** provisional — 1 de 29 casos con lectura completa
- **Último caso:** 431 (2026-12-30)

### 3. Seguir el número hasta la página donde vive
Los resúmenes de una línea, incluido el propio ledger, a veces invierten el veredicto, juntan dos estudios bajo una URL, atribuyen mal al autor o repiten cifras que no están en la fuente, como el «70% de los cambios fracasa» o el «duplica la retención». Un mito puede sobrevivir décadas a su refutación si a alguien le conviene.
**Cómo se usa:** Antes de citar, abrir la fuente primaria y ubicar el número. Si no aparece, es eco de cita.
- **Casos (21):** 9, 19, 79, 97, 104, 115, 128, 130, 134, 137, 143, 153, 156, 158, 168, 179, 270, 281, 347, 401, 405
- **Fuentes más sólidas:** F-16 (A), F-17 (A), F-57 (A), F-65 (A), F-66 (A), F-83 (A)
- **Solidez:** provisional — 0 de 21 casos con lectura completa
- **Último caso:** 405 (2026-12-20)

### 4. Toda cifra tiene ventana, base y fecha de caducidad
Un salto sobre el peor año mide la base. Dos tasas del mismo mercado suelen medir periodos distintos. Las proyecciones oficiales se revisan y los conteos cambian de definición. Una tendencia histórica no se extrapola sin mirar si se está desacelerando.
**Cómo se usa:** Decir de qué periodo es la cifra, contra qué base y cuál es su revisión más reciente. No mezclar ventanas.
- **Casos (21):** 38, 86, 126, 138, 144, 146, 149, 175, 350, 356, 357, 359, 360, 386, 388, 398, 409, 423, 427, 428, 435
- **Fuentes más sólidas:** F-87 (A), F-352 (A), F-433 (A), F-521 (A), F-1314 (A), F-1408 (A)
- **Solidez:** provisional — 0 de 21 casos con lectura completa
- **Último caso:** 435 (2026-12-31)

### 5. Asociación no es efecto: buscar la selección y el contrafactual
Clientes leales que se afilian solos, canjes de quien ya gastaba, pilotos escalonados que no controlan la tendencia del tiempo y paneles que comparan estímulos distintos: muchas cifras de impacto son selección o diseño, no efecto. Cuando dos análisis serios del mismo dato discrepan, lo honesto es decir «en disputa».
**Cómo se usa:** ¿Con quién se compara y quién no recibió la intervención? Sin contrafactual creíble, la cifra es un techo, no un efecto.
- **Casos (22):** 15, 55, 71, 87, 180, 218, 269, 338, 375, 380, 384, 391, 393, 399, 403, 411, 414, 415, 421, 430, 436, 439
- **Fuentes más sólidas:** F-59 (A), F-237 (A), F-420 (A), F-434 (A), F-514 (A), F-646 (A)
- **Solidez:** provisional — 0 de 22 casos con lectura completa
- **Último caso:** 439 (2027-01-01)

### 6. Laboratorio, campo y negocio son tres pruebas distintas
Un efecto robusto con estímulos estilizados (señuelos en tablas, manos en agua fría, milisegundos) puede desaparecer cuando el cliente vive el producto o cuando la decisión tiene consecuencia real. La disposición simulada sobreestima la real, y un estudio en una sola empresa puede ser riguroso por dentro y no viajar.
**Cómo se usa:** El laboratorio genera hipótesis. Antes de comprometer presupuesto, exigir una prueba de campo en la población propia.
- **Casos (19):** 96, 106, 116, 165, 185, 200, 206, 213, 224, 235, 236, 250, 279, 290, 299, 307, 330, 372, 408
- **Fuentes más sólidas:** F-20 (A), F-226 (A), F-331 (A), F-665 (A), F-671 (A), F-676 (A)
- **Solidez:** provisional — 0 de 19 casos con lectura completa
- **Último caso:** 408 (2026-12-21)

### 7. Quien publica la cifra tiene un interés: rebajarla, no descartarla
Un resultado auditado por obligación vale más que una cifra que la empresa publica sobre sí misma. El riesgo que una empresa confiesa en su prospecto suele ser honesto. El ahorro calculado por quien dictó la regla es autoevaluación, y el precio de una venta mide la apuesta del comprador, no el desempeño del activo.
**Cómo se usa:** Separar el dato del incentivo de quien lo publica y buscar la medición de un tercero.
- **Casos (13):** 74, 75, 108, 114, 135, 136, 170, 293, 353, 361, 367, 374, 383
- **Fuentes más sólidas:** F-115 (A), F-305 (A), F-306 (A), F-429 (A), F-591 (A), F-104 (B)
- **Solidez:** provisional — 0 de 13 casos con lectura completa
- **Último caso:** 383 (2026-12-13)

### 8. Un marco, un mapa o una revisión no son un efecto
Los marcos con nombre propio (CFIR, design thinking, cognición encarnada), las revisiones bibliométricas y las teorías canónicas ordenan un campo, pero no prueban que algo funcione. Muchos ya tienen su literatura de malentendidos o una teoría rival que les ganó en una prueba directa.
**Cómo se usa:** Preguntar qué prueba empírica respalda el mecanismo concreto que se quiere usar, no el marco completo.
- **Casos (16):** 5, 12, 47, 50, 102, 113, 119, 152, 182, 186, 221, 272, 306, 368, 371, 404
- **Fuentes más sólidas:** F-53 (A), F-64 (A), F-122 (A), F-125 (A), F-162 (A), F-239 (A)
- **Solidez:** provisional — 0 de 16 casos con lectura completa
- **Último caso:** 404 (2026-12-20)

### 9. Informar no convierte: la estructura y la tarea sí
Explicar mejor sube la comprensión, no la compra, y el fracaso de la divulgación se repite en muchas industrias. Lo que mueve la conducta es estructurar la comparación o hacer que el cliente opere con sus propios números. Cuando conviene que el cliente escrute antes de decidir, la fricción deliberada sirve más que la claridad.
**Cómo se usa:** Si la palanca propuesta es «explicar mejor», preguntar qué conducta cambia y con qué evidencia.
- **Casos (14):** 4, 44, 52, 63, 73, 88, 117, 150, 164, 176, 378, 387, 402, 438
- **Fuentes más sólidas:** F-3 (A), F-6 (A), F-9 (A), F-10 (A), F-19 (A), F-225 (A)
- **Solidez:** provisional — 0 de 14 casos con lectura completa
- **Último caso:** 438 (2027-01-01)

### 10. Los sesgos existen, pero su tamaño depende del menú, del cliente y de la moneda
El ancla, el efecto certeza, el encuadre, la aversión a la pérdida, el sesgo del presente y la comparación por proporción operan, pero sin magnitud fija. Cambian con el tiempo para decidir, con lo que sabe el cliente, con el rango de opciones mostrado y con si se mide en dinero o en esfuerzo. Un aviso de que la cifra es «referencial» no neutraliza el ancla.
**Cómo se usa:** Usar el sesgo como dirección y medir su tamaño en la población propia.
- **Casos (19):** 7, 34, 45, 46, 51, 70, 82, 196, 202, 274, 284, 304, 326, 331, 342, 345, 390, 433, 440
- **Fuentes más sólidas:** F-121 (A), F-141 (A), F-175 (A), F-220 (A), F-221 (A), F-222 (A)
- **Solidez:** provisional — 0 de 19 casos con lectura completa
- **Último caso:** 440 (2027-01-02)

### 11. La experiencia se recuerda por el pico, el final y la comparación
El cliente juzga una espera contra las que ya vivió y recuerda el pico y el cierre más que la duración. La forma de preguntar moldea lo que dice haber visto, y la repetición construye agrado, no comprensión.
**Cómo se usa:** Diseñar el cierre del siniestro, medir por separado la duración real y la recordada, y preguntar con un guion neutro.
- **Casos (19):** 26, 101, 191, 205, 217, 226, 244, 247, 252, 253, 266, 271, 283, 289, 301, 305, 314, 327, 334
- **Fuentes más sólidas:** F-218 (A), F-228 (A), F-666 (A), F-667 (A), F-668 (A), F-669 (A)
- **Solidez:** provisional — 0 de 19 casos con lectura completa
- **Último caso:** 334 (2026-11-27)

### 12. Un incentivo compra conducta, no cariño, y su costo hay que medirlo
Los puntos, niveles, premios y juegos mueven la compra mientras duran, sobre todo en el cliente ligero o flexible. Parte del efecto es selección, el canje cuesta, bajar de nivel destruye más lealtad de la que crea subir, y un pago puede desplazar la motivación propia de quien ya actuaba por convicción.
**Cómo se usa:** Medir el efecto neto contra un contrafactual, el costo del premio y lo que pasa al retirarlo, no solo el pico.
- **Casos (28):** 6, 35, 94, 105, 112, 210, 215, 220, 234, 240, 243, 245, 255, 265, 273, 308, 313, 316, 317, 328, 332, 336, 337, 339, 394, 397, 400, 406
- **Fuentes más sólidas:** F-23 (A), F-100 (A), F-230 (A), F-337 (A), F-357 (A), F-442 (A)
- **Solidez:** provisional — 0 de 28 casos con lectura completa
- **Último caso:** 406 (2026-12-21)

### 13. La confianza se juega en el momento del dato, no en la encuesta de actitud
La desconfianza a veces es un vacío de información y no un juicio formado. La actitud declarada hacia la privacidad no predice la conducta de compartir datos; pedirlos en pasos sube la divulgación sin cambiar la confianza. El consentimiento comercial se puede retirar a mitad de la llamada.
**Cómo se usa:** Medir la conducta real en el flujo y tratar cada pedido de datos y cada contacto como un permiso revocable.
- **Casos (11):** 29, 37, 41, 54, 67, 89, 98, 133, 157, 178, 437
- **Fuentes más sólidas:** F-142 (A), F-143 (A), F-144 (A), F-176 (A), F-241 (A), F-251 (A)
- **Solidez:** provisional — 0 de 11 casos con lectura completa
- **Último caso:** 437 (2027-01-01)

### 14. En la influencia social, la situación manda más que el carácter
La conformidad, la obediencia y el efecto espectador existen, pero cambian con un aliado que discrepa, con el primer «no» de la víctima, con la cultura, con la época y con un liderazgo que da una causa. Las cifras famosas suelen ser de una sola condición: la obediencia promedio de Milgram fue 43,6%, no 65%.
**Cómo se usa:** Diseñar la situación (quién pide, qué ve el cliente, quién discrepa) en vez de suponer un rasgo fijo.
- **Casos (14):** 100, 187, 189, 208, 229, 230, 232, 249, 251, 254, 280, 303, 315, 323
- **Fuentes más sólidas:** F-224 (A), F-647 (A), F-648 (A), F-649 (A), F-650 (A), F-652 (A)
- **Solidez:** provisional — 0 de 14 casos con lectura completa
- **Último caso:** 323 (2026-11-23)

### 15. La IA ayuda dentro de su frontera y daña fuera, y nadie ve el borde
La IA generativa sube mucho al novato y poco al experto, acelera tareas cerradas y vuelve parecidas las ideas de todos. Induce una sobreconfianza que las explicaciones no corrigen y persuade con hechos que pueden ser falsos. La gente la abandona tras un error visible aunque acierte más que una persona.
**Cómo se usa:** Definir si la tarea es de decidir o de crear y si es verificable. Medir exactitud neta y diversidad, no satisfacción.
- **Casos (23):** 18, 27, 42, 68, 118, 123, 127, 129, 173, 174, 177, 181, 197, 204, 216, 233, 238, 239, 241, 263, 264, 329, 344
- **Fuentes más sólidas:** F-60 (A), F-61 (A), F-243 (A), F-244 (A), F-245 (A), F-246 (A)
- **Solidez:** provisional — 0 de 23 casos con lectura completa
- **Último caso:** 344 (2026-11-30)

### 16. Validar el algoritmo no es validar el servicio
La exactitud técnica, el juicio de otra IA, un benchmark con pocos humanos o la satisfacción del usuario no prueban el resultado clínico ni el comercial. Un triaje puede fallar por exceso de cautela o por exceso de confianza, y la métrica principal del canal automático no iguala el valor completo del humano que reemplaza.
**Cómo se usa:** Exigir varias métricas que no se mueven juntas, casos raros inyectados a propósito y evidencia de uso real.
- **Casos (17):** 8, 20, 36, 40, 48, 58, 76, 83, 85, 90, 91, 125, 140, 169, 416, 432, 441
- **Fuentes más sólidas:** F-50 (A), F-63 (A), F-147 (A), F-148 (A), F-150 (A), F-151 (A)
- **Solidez:** provisional — 0 de 17 casos con lectura completa
- **Último caso:** 441 (2027-01-02)

### 17. Una muestra sintética ordena hipótesis; no reemplaza a la persona
Los modelos de lenguaje imitan el promedio, fallan con ciertos grupos, aplanan la dispersión, son más racionales que la gente, cambian con la versión y pueden estar recordando el examen. Además ya contaminan los paneles online: un agente aprueba casi todos los controles de atención.
**Cómo se usa:** Usarlos para explorar y priorizar. Calibrar y confirmar siempre con dato humano de la categoría.
- **Casos (21):** 184, 192, 198, 212, 227, 242, 256, 257, 259, 262, 276, 285, 291, 294, 297, 300, 302, 311, 319, 322, 324
- **Fuentes más sólidas:** F-544 (A), F-545 (A), F-548 (A), F-551 (A), F-552 (A), F-553 (A)
- **Solidez:** provisional — 0 de 21 casos con lectura completa
- **Último caso:** 324 (2026-11-23)

### 18. En seguros, todo diseño de producto es también un filtro de riesgo
Dar elección, fijar precio, cobertura o red de proveedores atrae a unos clientes y repele a otros. La selección adversa puede hundir al plan generoso en pocos años, y una fórmula de asignación puede dejar afuera necesidades reales. Lo bueno para quien participa no siempre es bueno para el sistema.
**Cómo se usa:** Correr el test de selección antes que el de demanda y preguntar qué necesidad real queda fuera de la fórmula.
- **Casos (14):** 1, 2, 16, 17, 22, 25, 28, 57, 65, 69, 163, 396, 418, 420
- **Fuentes más sólidas:** F-36 (A), F-82 (A), F-89 (A), F-91 (A), F-92 (A), F-97 (A)
- **Solidez:** provisional — 0 de 14 casos con lectura completa
- **Último caso:** 420 (2026-12-25)

### 19. La utilidad de un trimestre dice dónde está el ciclo, no cuánto dura
Un combined ratio sano, un salto de utilidad o el crecimiento de un segmento pueden ser ciclo, mezcla de productos o una partida de una sola vez. La disciplina de suscripción compra tiempo, no valuación, y la dilución o el churn no publicado desmienten titulares de crecimiento.
**Cómo se usa:** Comparar contra el año anterior y el promedio de cinco, abrir la línea que generó el número y pedir la cohorte.
- **Casos (17):** 14, 33, 39, 43, 77, 162, 166, 172, 351, 352, 364, 370, 373, 376, 379, 382, 395
- **Fuentes más sólidas:** F-198 (A), F-303 (A), F-304 (A), F-428 (A), F-449 (A), F-33 (B)
- **Solidez:** provisional — 1 de 17 casos con lectura completa
- **Último caso:** 395 (2026-12-17)

### 20. El ahorro depende del incentivo del proveedor, no del canal
Mover volumen a un canal barato puede ser fricción disfrazada de éxito. El intermediario financia funciones de mercado, la decisión de seguros grandes la toma el hogar, y la infraestructura no sirve sin el personal que la opera.
**Cómo se usa:** Antes de proyectar ahorro, preguntar quién cobra qué en el canal nuevo y quién decide de verdad.
- **Casos (13):** 3, 13, 24, 32, 60, 61, 62, 78, 93, 121, 147, 155, 429
- **Fuentes más sólidas:** F-40 (A), F-41 (A), F-44 (A), F-108 (A), F-109 (A), F-154 (A)
- **Solidez:** provisional — 0 de 13 casos con lectura completa
- **Último caso:** 429 (2026-12-28)

### 21. Un desastre es un choque del hogar que dura años, y su cifra depende de quién la mide
El Niño y otros choques golpean la liquidez, la salud y la educación de los hijos por más de cinco años, y no golpean igual a todos los países. El seguro compite contra defensas informales ya instaladas, y el seguro indexado vende poco sin subsidio, crédito o ahorro. El daño cambia según la fecha de corte y quién lo calcula.
**Cómo se usa:** Diseñar para la liquidez del hogar y mostrar el rango del daño, no una sola cifra.
- **Casos (20):** 49, 148, 194, 195, 199, 207, 214, 228, 231, 237, 246, 278, 282, 295, 296, 320, 321, 335, 343, 348
- **Fuentes más sólidas:** F-164 (A), F-742 (A), F-743 (A), F-744 (A), F-745 (A), F-746 (A)
- **Solidez:** provisional — 0 de 20 casos con lectura completa
- **Último caso:** 348 (2026-12-01)

### 22. El riesgo regulatorio se mide por quién hace cumplir y por la multa real
Un expediente tiene una multa amenazada y otra resuelta, y la brecha suele ser enorme. Un fallo que anula una regla no la deroga. La primera sanción de una ley nueva suele ser una orden de corregir pedida por un demandante organizado.
**Cómo se usa:** Preguntar quién demandaría, por qué canal y qué resolvió el último precedente.
- **Casos (14):** 142, 151, 154, 160, 167, 346, 355, 392, 410, 413, 419, 422, 425, 434
- **Fuentes más sólidas:** F-70 (B), F-117 (B), F-132 (B), F-138 (B), F-173 (B), F-197 (B)
- **Solidez:** provisional — 0 de 14 casos con lectura completa
- **Último caso:** 434 (2026-12-31)

### 23. El valor del diseño y la innovación se argumenta por mecanismo y por poder, no por multiplicador
Las cifras de retorno del diseño que más circulan no tienen fuente primaria. La correlación entre diseño y desempeño es observacional, la tasa de fracaso de productos nuevos no es 90%, e innovar rinde según la apropiación y la escala. En el Perú, el primer problema del diseño estratégico es estar en la mesa donde se decide.
**Cómo se usa:** Atar cada proyecto a la métrica de quien decide y a un mecanismo verificable.
- **Casos (9):** 30, 92, 141, 161, 171, 183, 349, 354, 365
- **Fuentes más sólidas:** F-252 (A), F-432 (A), F-466 (A), F-525 (A), F-987 (A), F-263 (B)
- **Solidez:** provisional — 0 de 9 casos con lectura completa
- **Último caso:** 365 (2026-12-07)

### 24. Probar si funciona y si se puede implementar, a la vez y antes de escalar
Un piloto mide efectividad e implementación desde el primer día, y justifica por qué no usó el diseño más riguroso. Una validación pasada no es permanente. Un efecto chico vale la pena si el canal cuesta casi cero, y una réplica que se detiene temprano mide un indicador, no el resultado final.
**Cómo se usa:** Antes del piloto, escribir qué resultado lo mata, qué resultado lo escala y cuándo se repite la prueba.
- **Casos (14):** 10, 11, 23, 53, 72, 120, 122, 132, 145, 309, 362, 377, 381, 442
- **Fuentes más sólidas:** F-21 (A), F-54 (A), F-55 (A), F-56 (A), F-58 (A), F-110 (A)
- **Solidez:** provisional — 0 de 14 casos con lectura completa
- **Último caso:** 442 (2027-01-02)

## 📔 Bitácora

> Formato desde 2026-12-05: una línea por corrida durante los últimos ~30 días (qué cambió, qué se leyó, qué
> reto se hizo); lo más viejo se resume en un bloque mensual de cinco líneas como máximo. El detalle vive en las
> tesis (fecha de «Actualizado»), en `retos.md`, `predicciones.md` e `intuiciones_casos.md`.

- **Julio 2026** — Nace la opinión (07-12) sobre las primeras 15 fuentes y crece a 24 tesis con el ledger, que
  llega a F-398. El 07-20 se descubre que el ledger real era `codice.md` y no `registro_fuentes.md`: entran de golpe
  144 fuentes represadas. Las revisiones profundas de `cronista` corrigen autorías (F-3) y suman mecanismos a las
  tesis 1, 6, 7, 9 y 10. Ninguna confianza baja.
- **Agosto 2026** — Tesis 25 (la rentabilidad del insurtech depende de la suscripción, no del canal) y corrección de
  la tesis 21 (se retira una cifra de eco de cita). El 08-06 nace la lectura diaria de 3 fuentes y la sección de
  intuición: casos 1 a 75. El ledger llega a F-468.
- **Septiembre 2026** — Ledger casi quieto. Casos 76 a 162. La tesis 3 sube a Alta (09-23) al cumplir la condición
  que ella misma fijó, y la tesis 8 suma la sanción en firme de INDECOPI (09-28).
- **Octubre 2026** — El ledger crece de F-469 a F-1110 con siete investigaciones nuevas. Nacen las tesis 26 (El Niño:
  el hueco está en la liquidez del hogar, vía B2B2C), 27 (las muestras sintéticas ordenan hipótesis, no estiman
  efectos) y 28 (lealtad y gamificación: mueve el programa, no el juego). Casos 163 a 255.
- **Noviembre 2026** — Ledger quieto hasta el 30 (entran F-1111 a F-1115). Casos 256 a 345. El 11-30 la rutina dio
  por agotado el nivel 🟢A; el conteo estaba mal (no veía las fichas escritas «🟢 A», con espacio) y quedaban 65 sin
  leer: corregido el 12-05.
- **2026-12-01** — Entran F-1111 a F-1115. La tesis 16 suma el primer dato peruano de recorrido híbrido (F-1115) y la
  tesis 27 sube a Media-alta en la dirección (F-1112). Riesgo nuevo: la IA como costo variable (F-1111, F-1114). Casos 346-348 (F-138, F-441, F-784).
- **2026-12-02** — Sin fuentes nuevas ni cambios de confianza. Casos 349-351 (F-938, F-217, F-452).
- **2026-12-03** — Sin fuentes nuevas ni cambios de confianza. Casos 352-354 (F-480, F-1032, F-996).
- **2026-12-04** — Sin fuentes nuevas ni cambios de confianza. Casos 355-357 (F-265, F-763, F-374).
- **2026-12-05** — Sin fuentes nuevas en la corrida de la mañana; casos 358-360 (F-1011, F-48, F-482). Por la tarde,
  a pedido del usuario, se reorganiza El Lobo: (1) primer reto, a la tesis 11, que **cae en parte** (el ciclo de
  rentabilidad ya pasó su pico; entran F-1116 a F-1118) y ocho predicciones con fecha; (2) las 360 lecciones se
  condensan en 24 heurísticas madre y los casos pasan a `intuiciones_casos.md`; (3) sorteo con prioridad (tesis
  floja, backlog de Mu, azar); (4) cada caso marca su lectura: 357 son débiles y ninguna completa, así que todas las
  madres quedan provisionales; (5) 80 avisos para `cronista` pasan a `pendientes_cronista.md`; (6) prompt nuevo de
  la rutina en `PROMPT_RUTINA.md`; (7) esta bitácora pasa de unas 250 líneas a resúmenes mensuales. Las entradas
  diarias del 11-05 al 11-30 quedan dentro del resumen de noviembre (sus casos están en `intuiciones_casos.md`).
- **2026-12-06** — Sin fuentes nuevas al empezar. Reto a la tesis 12 (sobrecarga de opciones): **cae en parte**; en
  seguros hay techo (>30 planes) y los planes dominados cuestan caro (entran F-1119 y F-1120); se reformula y baja a
  Media en el diagnóstico; predicción P9. Casos 361-363 (F-4, F-988, F-1114).
- **2026-12-07** — Sin fuentes nuevas al empezar. Reto a la tesis 13 (divulgación progresiva): **cae en parte**;
  el efecto es chico y la gente falsea datos sensibles (entran F-1121 a F-1124); baja a Media y suma medir la
  veracidad; predicción P10. Casos 364-366 (F-33, F-987, F-916).
- **2026-12-08** — Sin fuentes nuevas al empezar. Reto a la tesis 1 (divulgación débil): **cae en parte**; la
  genérica no convierte, pero la información personalizada en dinero sí (entran F-1125 a F-1127); el titular baja a
  Media; predicción P11. Casos 367-369 (F-163, F-990, F-1028).
- **2026-12-09** — Entran 74 fuentes (F-1128 a F-1201): Mapfre Perú con pérdida técnica (tesis 11 y 25), diseño
  estratégico y recortes (tesis 21), adulación de la IA (tesis 22 y riesgo nuevo del asesor que adula) y opción por
  defecto (tesis 7, 1 y 5). Reto a la tesis 2: **resiste con matiz** (F-1202, F-1203); P12. Casos 370-372 (F-160, F-1137, F-1019).
- **2026-12-10** — Entran 21 fuentes (F-1204 a F-1224, sobre todo palancas de valor en seguros): la opción por
  defecto ya tiene prueba en seguro de salud (tesis 7, F-1211), Porto Seguro repite el patrón del negocio adyacente
  (tesis 17) y el asesor con IA queda sin medir (tesis 16). Reto a la tesis 15: **resiste con matiz** (F-1225,
  F-1226); P13. Casos 373-375 (F-34, F-389, F-1017).
- **2026-12-11** — Entran 19 fuentes (mercado peruano a setiembre, El Niño en los bancos, reclamo bajo supervisión,
  valor del diseño): suben la tesis 16 (el reclamo, a Alta en Perú) y la 26 (el B2B2C tiene comprador); la 11 confirma
  que la utilidad la pone la inversión. Reto a la tesis 6: **resiste con matiz** (F-1306, F-1307); P14. Casos 376-378 (F-1116, F-1134, F-1125).
- **2026-12-12** — Sin fuentes nuevas al empezar. Reto a la tesis 18 (playbook de venta): **cae en parte**; solo
  anclaje y encuadre son robustos y la «regla del 10x» tiene base como precio por día (entran F-1309 a F-1311); el
  corte baja a Media; P15. Casos 379-381 (F-1117, F-1132, F-1041).
- **2026-12-13** — Ledger sin cambios al empezar. Reto a la tesis 19 (motivación vs. demografía): **cae en parte**; la
  demografía predice quién compra, no qué marca gana, y la motivación no se probó contra ella. Alta → Media-baja; entran
  F-1312 a F-1314 y la P16. Casos 382-384 (F-1118, F-1153, F-1029).
- **2026-12-14** — Ledger sin cambios al empezar. Reto a la tesis 9 (farmacia como frente primario): **cae en parte**;
  el PL 08488 tiene dictamen, no ley, y el canal lo controla un grupo con historial de concertación. Alta → Media;
  entran F-1315 a F-1318 y la P17. Casos 385-387 (F-1313, F-529, F-1119). Avisos cerrados: F-490 (cita) y F-1075.
- **2026-12-15** — Entran 48 fuentes (IA en el trabajo de diseño, bienestar corporativo y salud de grupo): la tesis 23 baja a
  Media en que el canal barato ahorre solo (la telemedicina directa es 88% uso nuevo, F-1374), la 24 suma el matiz de la IA
  en diseño y nace el riesgo del bienestar corporativo vendido como ahorro (F-1360 a F-1363). Reto a la tesis 10: **cae en
  parte**; el fracaso más probable es la demanda inducida, no la precisión (F-1386 a F-1388); Alta → Media-alta; P18. Casos
  388-390 (F-1314, F-1205, F-1120). Avisos cerrados: F-1073 (DOI) y F-679 (ya estaba F-680).
- **2026-12-16** — Ledger sin cambios al empezar. Reto a la tesis 3 (comprensión estructural, no generacional): **resiste
  con matiz**; la brecha por educación y por uso del seguro supera a la de edad, pero la educación en el momento de elegir
  sí funciona (F-1389 a F-1391). Media en «educar no sirve»; P19. Casos 391-393 (F-1312, F-1341, F-1214), lecturas débiles
  sin aportes a nodos. Avisos cerrados: F-713 y F-732 (requieren autorización).
- **2026-12-17** — Ledger sin cambios al empezar. Reto a la tesis 8 (llamadas sin consentimiento): **resiste con matiz**; la Sala
  confirmó la multa a Pacífico y dijo que tercerizar no exime (F-1392), pero la sanción firme tarda ~17 meses y las multas reales
  van de 21 a 280 UIT (F-1393); P20. Casos 394-396 (F-1084, F-1130 completa, F-1371). La guardia falló ya en `main` antes de
  tocar nada; igual se deshizo el aporte de MAPFRE Perú al nodo de seguros. Aviso de cita F-746 aplicado; F-659 requiere autorización.
- **2026-12-18** — Sin fuentes nuevas al empezar. Reto a la tesis 22 (personalizar con dato sensible baja la conversión):
  **cae en parte**; dos metaanálisis dan efecto promedio a favor de personalizar, por relevancia y no por intrusividad
  (entran F-1394 y F-1395); baja a Media; P21. Casos 397-399 (F-1087, F-1131, F-1372); a Mu: F-1131 leída por resumen
  oficial y un aporte al nodo de seguros en Perú; avisos de F-687 y F-1066 cerrados sin cambios.
- **2026-12-19** — Ledger sin cambios al empezar. Reto a la tesis 25 (insurtech: disciplina, no tecnología): **cae en parte**; el
  91,4% de Root ya estaba corregido a 98,2%, la brecha con Lemonade se achicó y la analítica sí se asocia a mejores ratios (entran
  F-1396 a F-1398); Alta → Media; P22. Casos 400-402 (F-1101, F-1204, F-1006), lecturas débiles sin aportes a nodos. Avisos de F-1079 y F-698 aplicados (entran F-1399 y F-1400).
- **2026-12-20** — Ledger sin cambios al empezar. Reto a la tesis 7 (producto embebido frente a nudge cosmético): **resiste con
  matiz**; la telemática cambia la conducta, pero su valor es sobre todo selección y la persistencia cuelga de un ensayo; la inercia
  del defecto también daña (entran F-1401 a F-1403); Alta → Media en la persistencia; P23. Casos 403-405 (F-1099, F-1239, F-1391), lecturas débiles sin aportes a nodos. Avisos de F-729 y F-1076 aplicados (entran F-1404 a F-1406); 3 avisos nuevos.
- **2026-12-21** — Ledger sin cambios al empezar. Reto a la tesis 17 (la utilidad del seguro de salud está en la farmacia): **cae en
  parte**; en CVS la aseguradora movió el resultado y la PBM quedó plana, el margen de la PBM es de 2%-4% y su renta se regula hacia
  tarifa fija (entran F-1407 a F-1412); Alta → Media; P24. Casos 406-408 (F-1091, F-1379, F-1211), lecturas débiles sin aportes a nodos. Aviso de F-560 aplicado; F-741 requiere autorización.
- **2026-12-22** — Ledger sin cambios al empezar. Reto a la tesis 16 (el asesor no desaparece): **resiste con matiz**; en lo estándar lo directo
  gana y falla el reclamo complejo, no todo reclamo; corrijo mi salto del 12-11 (Alta → Media en Perú); entran F-1413 a F-1418; P25. Casos
  409-412 (F-5, F-173, F-1403 débiles; F-1115 completa). A Mu: F-1413 y F-1418 leídas, tres aportes (dos al nodo de asesores, uno al de seguros en Perú); guardia en orden.
  Avisos: F-579 aplicado; F-701 requiere autorización; 4 avisos nuevos.
- **2026-12-23** — Ledger sin cambios al empezar. Reto a la tesis 21 (valor del diseño): **resiste con matiz**; hay asociación seria con ventas, pero
  condicional, y el valor no llega por goteo (entran F-1419 a F-1424; F-1423 está retractado); Alta → Media en esa parte; P26. Casos 413-415 (F-1315, F-1210, F-1413),
  débiles. A Mu: F-1135 leída por resumen, 3 aportes a nodos de diseño (guardia en orden), F-1423 marcada para no usar. Avisos: F-669 aplicado; F-1070 requiere autorización; 3 nuevos.
- **2026-12-24** — Ledger sin cambios al empezar. Reto a la tesis 23 (canal de atención más barato): **cae en parte**; el triaje por teléfono suma
  contactos y no baja el costo total (entran F-1425 a F-1431); Alta → Media; P27. Casos 416-418 (F-1318, F-507, F-1402), débiles. A Mu: F-1318 y F-1402 leídas por resumen,
  3 aportes al nodo de salud, IA y farmacias (guardia en orden). Avisos de F-739 y F-723 aplicados; F-329 ya tiene autores; 2 nuevos.
- **2026-12-25** — Entran 93 fuentes (salud empresarial en Latinoamérica, trámites, corredores): nace la tesis 29 (la cuenta de salud se queda por inercia) y suman datos la 1, 7, 16 y 17.
  Reto a la tesis 24 (interfaz generada por IA): **cae en parte**; ya gana al chat en la tarea, no se probó contra una pantalla bien diseñada (entran F-1527 a F-1530); Alta → Media; P28 y P29. Casos 419-421 (F-1317, F-1382, F-1515), débiles.
  A Mu: F-1515 leída por resumen, 3 aportes a nodos (corredores y producto digital; guardia en orden) y autores de F-382 a F-385. Avisos de F-714 y F-686: requieren autorización; 3 nuevos.
- **2026-12-26** — Entran 10 fuentes (F-1531 a F-1540): matizan las tesis 10, 21, 22 y 26, sin cambiar confianzas. Reto a la tesis 20 (precio percibido en vida): **cae en
  parte**; la calculadora mejora la comprensión, no está probado que venda (entran F-1541 a F-1544); Media-Alta → Media, y Baja en que corregirlo venda; P30. Casos 422-424 (F-508, F-1513, F-1499), débiles.
  A Mu: F-1499 leída por resumen, 3 aportes a nodos (trámites en salud y glosario de vida; guardia en orden). Avisos: F-800 aplicado (DOI); F-660 requiere autorización; 4 nuevos.
- **2026-12-27** — Ledger sin cambios al empezar. Reto a la tesis 27 (muestras sintéticas): **cae en parte**; ordenar hipótesis sube a Alta (ya está en *Nature*) y «no estiman efectos» baja a Media: un modelo que
  pronostica se acerca, una persona simulada no (entran F-1545 a F-1549); P31. Casos 425-427 (F-1316, F-1489, F-1511), débiles. A Mu: 3 aportes (dos al nodo de psicología, economía e IA; uno al de fenómenos
  psicológicos, con F-1550), F-550 marcada como reemplazada por F-1545 (por confirmar) y citas de F-737 y F-1511. Avisos: F-737 y F-702 cerrados; 5 nuevos.
- **2026-12-28** — Ledger sin cambios al empezar. Reto a la tesis 26 (El Niño y la liquidez del hogar): **cae en parte**; la caja compra para su cartera y atar el seguro al crédito no garantiza demanda; manda
  cuándo se paga la prima (entran F-1551 a F-1554 y N-7); Media → Baja en que el canal solo le lleve liquidez al hogar; P32. Casos 428-430 (F-38, F-1494, F-1516), débiles. A Mu: F-1494 y F-1516
  leídas por resumen, 3 aportes al nodo de El Niño (guardia en orden). Avisos: F-674 descartado (el DOI estaba bien) y F-591 aplicado (entra F-1555); 3 nuevos.
- **2026-12-30** — Entran 62 fuentes: notas en las tesis 1, 7, 16, 20, 26 y 28, y un riesgo nuevo (resúmenes de IA en buscadores). Reto a la tesis 14 (subaseguración): **cae en parte**; los dos sesgos aguantan, pero educar a la medida
  sí vendió y enseñar sesgos nunca se probó (entran F-1655 a F-1659); Media → Baja en esa receta; P33. Casos 431-433 (F-49, F-1497, F-1551), débiles. A Mu: F-1497 leída por resumen, 3 aportes al nodo de
  seguros (guardia en orden) y citas de F-564 y F-1497. Avisos: F-564 aplicado en parte y F-685 a autorización; 2 nuevos.
- **2026-12-31** — Ledger sin cambios al empezar. Reto a la tesis 4 (seguro contra sismos): **cae en parte**; el freno es el precio, el paramétrico puede no pagar aunque haya daño y La Positiva ya está en un piloto (entran F-1660 a F-1662, N-18 y N-19); Alta → Media, solo vía colectiva; P34.
  Casos 434-436 (F-47, F-1408, F-1476), débiles. A Mu: 3 aportes, guardia en orden (seguros en Perú, modelos de seguros, fenómenos psicológicos). Avisos: F-699 aplicado y F-573 descartado; 3 nuevos.
- **2027-01-01** — Ledger sin cambios al empezar. Reto a la tesis 29 (cuentas de salud empresarial): **cae en parte**; la renta viene de lo difícil de comparar, no de una inercia probada (entran F-1663 a F-1665); Media-baja → Baja en la inercia; P35.
  Casos 437-439 (F-1122, F-1518, F-1448), débiles. A Mu: F-1122 y F-1518 leídas por resumen, 3 aportes (dos a retención de cuentas, uno a datos y opt-in). Avisos: F-718, uno aplicado y otro a autorización; F-1504 ya está arbitrado; 5 nuevos.
- **2027-01-02** — Ledger sin cambios al empezar. Reto a la tesis 28 (lealtad y juego): **cae en parte**; el juego sí mueve conducta mientras dura y América Latina ya tiene pruebas causales en bancos y ahorro (entran F-1666 a F-1670); Media-baja → Media en mover, Baja en dejar valor nuevo; P36.
  Casos 440-442 (F-1121, F-1531, F-1482), débiles. A Mu: F-1531 leída por resumen, 3 aportes (dos a lealtad, uno a conducta humano-IA) y citas de F-1068 y F-1121. Avisos: F-1068 aplicado y F-683 a autorización; 5 nuevos.
