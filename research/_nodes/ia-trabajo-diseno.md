# La IA y el trabajo del diseño: qué pasa con el empleo, la productividad y el gremio

> Nodo nacido el 2026-12-31 al partir el índice de diseño ([[tendencias-diseno-innovacion]], antes «Tendencias en diseño e innovación»), el nodo de innovación y las confrontaciones de hipótesis de [[diseno-producto-digital]]. Las secciones conservan su numeración original, así que referencias como «§11.3» siguen valiendo; la tabla de dónde quedó cada sección está en el índice.
> Fecha de elaboración: 2026-07-26 (como secciones del nodo de tendencias) · Última actualización: 2026-12-31 (partición) · Versión: **v1.0 (partición)**
> Pregunta: **¿La IA le está quitando trabajo al diseño, y acelera o frena a quien diseña y programa?**
> Contiene: §2.3, §3, §4.4, §10.3, §10.4, §11.2, §11.3, §11.6, §11.7, §13.3 y §16. Hipótesis H5, H6, H9 a H12, H17 a H19, H21, H26 y H34. Reglas C5, C6, C11, C16, C18 y C21.
> Fuentes en `research/fuentes/codice.md` (consultable con `/codice`). Se sigue enriqueciendo con `/trinidad`: confrontar el tablero (§6) antes que buscar novedad.

## 1. Resumen ejecutivo

**En una frase:** La IA ya redujo la demanda de producción gráfica y cambió cómo trabaja el gremio, pero su efecto sobre la velocidad del trabajo no tiene signo fijo: depende del contexto, y lo que la gente declara exagera lo que se mide.

- 📱 **Social**: el eje dominante del gremio es **IA × identidad profesional**, con dos subtramas 🔥: la ansiedad
  laboral y el rechazo al "AI slop". La ansiedad ya tiene respaldo en datos, aunque acotado a la producción: tras la IA
  que genera imágenes, los avisos de creación de imágenes en una plataforma freelance cayeron ~17% (F-521, 🟢A), y la
  proyección oficial de empleo de diseñadores gráficos asalariados en EE.UU. pasó de +2% a −2% para 2025-2035 (F-1304;
  la edición anterior es F-308). La idea de que la caída se limitaba a las plataformas freelance quedó refutada (H34).
  Bajan las tareas de producción gráfica y suben las de diseño digital, aunque esto último viene de quienes citan el
  cuadro (F-1138, F-1149, evidencia débil); una proyección tampoco prueba que la causa sea la IA. El descuento por
  incentivo aplica a los dos bandos: también quien desmiente el pánico vive de la audiencia (H11 `parcial`). La
  conversación se normalizó: pasó de "¿nos va a reemplazar?" a "así se trabaja ahora".

- ⚔️ **Lo que el nodo no pudo cerrar: si la IA acelera o frena el trabajo.** La idea de que el código maduro frena y
  lo nuevo acelera, según la seniority, quedó refutada (H19): en un ensayo con 96 ingenieros de Google sobre su propio
  código la IA acortó la tarea ~21% (F-1303), METR midió −19% en repositorios maduros (F-257) y luego un intervalo que
  incluye cero (F-474), y la seniority no ordena el efecto (F-407). No hay una regla simple: el signo depende del
  contexto y nadie corrió el experimento que lo aislaría. Ver §11.2 y §6.

## 2. 🔬 Pista empírica/teórica (seeker)

### 2.3 Design systems

- La cifra estrella (**"47% más rápido"**) viene de un estudio con **N=8 desarrolladores de la
  propia agencia que vende design systems**, sin cegamiento y **con efecto de orden no controlado**
  (todos hicieron primero la versión desde cero, así que el aprendizaje de la tarea infla el
  beneficio atribuido al design system) — Sparkbox, 2022 (F-269). Es generador de hipótesis, no
  evidencia de efecto.

- La evidencia más reciente y mejor diseñada es un **preprint sin revisión por pares**: experimento
  controlado en una gran empresa brasileña, **49 desarrolladores profesionales**, 3 stacks, 3
  condiciones; reporta −46,7% a −69,4% de time-to-delivery con IA alineada al design system, y
  **menor variabilidad de desempeño** (F-259). *El hallazgo de reducción de variabilidad es más
  creíble y más interesante que el de velocidad.*

- **Contrapeso**: la industria reporta lo contrario de lo que promociona — la satisfacción con el
  apoyo directivo deja insatisfecho a ~40% de los equipos (zeroheight, 2025 — F-270; la cifra de una caída de 42% a 32% que
  circula solo aparece en un blog de terceros, F-396) y Gartner ubica a los design systems deslizándose al
  valle de la desilusión. **La promesa de eficiencia coexiste con una
  crisis documentada de adopción y mantenimiento.**

### 2.7 🔁 Búsqueda de evidencia A/B nueva (iteración 5d, 2026-10-02)

*Barrido dirigido a H6 y H7 y a las afirmaciones del node apoyadas en material de rigor bajo; lectura vía `WebSearch` de resúmenes. Resultado: **3 fuentes A/B nuevas y 2 de rigor bajo; ninguna hipótesis se movió.***

- **Empleo (contrapeso al "reemplazo").** El índice de exposición de la OIT y el Banco Mundial insiste en que **exposición no es pérdida de empleo** y en el alto potencial de aumento (F-515, 🔵B), en línea con BLS (F-308, F-309) y distinto del tono del discurso gremial (H10/H11).

- **H6 y H7: sin movimiento.** No apareció replicación independiente del efecto de los design systems (F-259 sigue siendo un solo estudio, SBES 2026, N=49) ni un A/B de campo que aísle fluidez de estética. Una revisión sistemática reportada sin título identificable (25 estudios, N=3.025, g≈0,12 de la estética sobre el desempeño) **no se usa**: no se pudo atribuir.

### 2.8 🔁 Iteración 5e (2026-10-03) — lectura nueva de literatura A/B y una corrección

*Barrido de 10 búsquedas dirigidas; lectura vía `WebSearch` de resúmenes (ningún texto completo). 10 fuentes de rigor A/B nuevas (F-516 a F-525).*

**⚠️ Corrección a la tesis social de §1: hay evidencia causal de caída de demanda.** Un estudio de diferencias en diferencias sobre una plataforma freelance halla que, tras el lanzamiento de IA generadora de imágenes, las publicaciones de **creación de imágenes cayeron ~17%** (diseño gráfico −18,5%, modelado 3D −15,6%) respecto de trabajos intensivos en lo manual (F-521, 🟢A; **verificada el 2026-10-03 la versión de revista**, *Management Science* 71(10), 2025, que además reporta −21% en escritura y programación tras ChatGPT). El node afirmaba que la ansiedad del gremio **excedía** la evidencia causal; **esa afirmación debe acotarse**: existe evidencia causal de caída de demanda en tareas de producción de imagen **en una plataforma freelance**, mientras BLS proyecta +2% de empleo de diseñadores gráficos 2024-2034 con mención de que la IA puede reducir la contratación de freelancers (F-308). Las dos cosas son compatibles: *la caída se concentra en tareas de producción freelance, no necesariamente en el empleo del oficio*. → **H34**. La adopción además es heterogénea (233 diseñadores, F-522, 🔵B) y la exposición de la OIT no implica pérdida de empleo (F-515): hay que **segmentar**, no promediar.

**Humano e IA en el trabajo creativo (refuerza C8, C11 y las hipótesis H4/H5).** Las combinaciones humano-IA rinden en promedio **peor que lo mejor de cada parte por separado** (g = −0,23; 106 experimentos), con pérdidas en tareas de **decisión** y ganancias mayores en tareas de **creación** (F-516, 🟢A): para el diseño, la IA ayuda más cuando se crea que cuando se decide. Los indicadores visuales de confianza **empeoran** el acuerdo con salidas incorrectas (F-520, 🔵B): la señal no calibra, la verificabilidad sí (C8). La IA generativa homogeneiza el resultado creativo colectivo de forma pequeña pero significativa (d≈0,33; F-517, 🔵B): base empírica de la *sameness*.

## 3. 📱 Pista social/mediática (gossiper)

**Nivel general:** 🔥 muy alta y sostenida en el eje **IA × identidad profesional del diseñador**.
Casi todo lo demás (estética, herramientas, design systems) se discute como subtrama de ese eje.

*Tabla actualizada en la iteración 3 (2026-08-02); la columna de cambio registra el movimiento.*

| Tendencia | Instalación | Tono dominante | Δ iter. 3 |
|---|---|---|---|
| **IA normalizada como herramienta por defecto (Figma Config 2026)** | 🔥 | **Pragmático, no defensivo**: "así se trabaja ahora" | ⬆️ **eje nuevo** — F-412 |
| Ansiedad IA / empleo / "el fin del UX designer" | 🔥 | Ansioso, pero con **fatiga del propio ciclo**: varias piezas de 2026 ya lo llaman "el truco de engagement más viejo del mundo" | ↔️ caliente, con anticuerpo propio — F-415 |
| "AI slop" / *sameness* estética | 🔥 | Indignado; **reconfirmado como empuje de vendors** (Pinterest+Canva+Adobe decretan la fatiga de la estética que ellos venden) | ↔️ segunda camada — F-411 |
| Confusión del rol / "nadie sabe qué es un diseñador" | 🌡️ | Exasperado, muy validado por experiencia propia | ↔️ |
| Compresión del rol vía IA en mercados emergentes | 🌡️ | **Contencioso** — MercadoLibre **niega** la atribución a IA; se suma Livspace (India, ~1.000 despidos) | ⬇️ de conducta limpia a **caso disputado** — F-419, F-416 |
| Desacople discurso-mercado del propio vendor | 🌡️ | Cínico, incipiente | ⬆️ **nuevo** |
| Anti-design / neo-brutalismo / lo-fi | 🌡️ | Entusiasta, pero **empujado por vendors** | ↔️ |
| Design systems como gobernanza de IA | 🌡️ | Técnico, pragmático, poco dramático | ↔️ |
| Vibe coding para diseñadores | 🌡️ | Ambivalente: FOMO + escepticismo | ↔️ |
| Retorno táctil/analógico (riso, zines, print) | 💬 | Cálido, sin conflicto — **pero con conducta real** | ↔️ |
| Liquid Glass de Apple | 🧊 (fue 🌡️, fue 🔥) | Apagado; sin actividad nueva | ⬇️ ciclo cerrado |
| Service design | 🧊 | Prácticamente ausente | ↔️ (cerrado como `parcial` en iter. 2) |

### 3.1 La ansiedad gremial: no es "reemplazo", es pérdida de definición

El registro dominante **no** es "la IA reemplaza diseñadores" en abstracto. Es más específico y más
amargo: **el rol perdió definición y el mercado de entrada se cerró.**

- El dato ancla del gremio es un empate a tres bandas casi perfecto: **36% dice que el campo mejoró,
  35% que empeoró, 29% sin cambio** — y simultáneamente **89% dice trabajar más rápido** (Figma /
  NewtonX, n=906 — F-280). Esa combinación de *mejora instrumental + malestar existencial* es la
  firma emocional de 2026: **la gente no está peor en su día a día, está peor en su expectativa de
  futuro.** NN/g confirma la división, no el pánico: 47% ve "algún valor" en la IA, 20% no está
  impresionado (F-281).

- La queja mejor validada desde la experiencia personal es sobre **contratación, no reemplazo**: un
  aviso de "Product Designer" pide hoy estrategia, front-end, research y "mentalidad de builder" en
  una persona (F-301). Y hay una ironía perfecta documentada: hiring managers desbordados por
  **portafolios generados con IA que se ven todos iguales** — la IA no les quitó el trabajo a los
  diseñadores, **les rompió el mecanismo de selección**.

- El daño percibido se concentra en **junior**; senior y generalistas estratégicos se recuperan.

- **Estacionalidad, no tendencia**: el ciclo "el diseño ha muerto" es estructuralmente recurrente y
  repica con cada lanzamiento de modelo (el pico de 2026 lo detonó ChatGPT Images 2.0 el 21 de
  abril) — F-296, F-300. **Antes de leer un pico como cambio estructural, verificar contra el
  calendario de releases.**

### 3.2 Liquid Glass: el caso más limpio de backlash exitoso

Cadena rastreada: WWDC 2025 → iOS 26 (sept-2025) → burla masiva por legibilidad y contraste, con
post viral ancla en X (F-289) → Apple ajusta Liquid Glass e introduce el control "Tinted" en iOS 26.1 (F-290, F-291) → iOS 27
(jun-2026) suma **slider de transparencia** (F-292).

⭐ **Hallazgo metodológico que vale para todas las iteraciones: la validación más fuerte de toda
esta investigación no es un comentario, es una conducta corporativa.** Apple envió un control de
transparencia. Eso valida el backlash con más peso que cualquier cantidad de likes.

Contramatiz que se pierde si uno solo cuenta volumen: **hubo backlash contra el backlash**. En X se
dijo que la versión atenuada "se ve mucho más barata"; en Reddit se aplaudió por accesibilidad. **Hay
dos públicos con intereses estéticamente opuestos y ambos se sienten traicionados por la solución de
compromiso.**

### 3.3 AI slop: rebelión genuina, captura corporativa

El vocabulario está totalmente instalado (degradados morados, sans gruesas, blobs, esquinas
redondeadas apiladas, sombras suaves en todo) — la comunidad desarrolló **taxonomía propia**, señal
fuerte de instalación. Cadena: manifiesto **Slopless** de un creador individual (F-286) → newsletters
de diseño (F-287) → **Landor le pone nombre corporativo: "Anti-AI Crafting"** (F-288). Ese salto de
capa es el indicador de instalación más significativo, más que cualquier conteo de menciones.

⚠️ **Dos alertas que deben conservarse:**

- **La cuenta clave tiene incentivo comercial y publica las dos narrativas opuestas** — firma
  "Designers will OWN 2026-2030" y a la vez lidera el movimiento contra el slop; vende cursos.
  Su incentivo está alineado con mantener al gremio en estado de urgencia, **en cualquier dirección**.

- **Las dos grandes narrativas estéticas "anti-IA" de 2026 están promovidas por empresas de
  herramientas de IA y por agencias globales de branding.** Canva vende generación con IA y a la vez
  decreta el año de la imperfección humana (F-295). **Es una tendencia industria-hacia-abajo
  disfrazada de rebelión comunitaria-hacia-arriba.**

### 3.4 Validación genuina vs. mera amplificación

- **Validación** (experiencia propia o conducta observable): Apple enviando el control de
  transparencia; usuarios del foro oficial de Figma criticando Figma Make con especificidad técnica
  (F-293); reviews que fijan el techo real de las herramientas ("Lovable te lleva como máximo al 70%,
  no es production-ready" — F-294); hiring managers reportando el problema de portafolios
  indistinguibles; **inscripciones pagadas** a talleres de riso/zines; adopción medible de design
  tokens (84%, desde 56%) y de shadcn/ui (>75.000 estrellas en GitHub) — F-298.

- **Mera amplificación**: "Designers are cooked" / "UX is dead" con lápidas generadas por IA en
  LinkedIn — volumen enorme, aporte informativo nulo, **cero testimonios de primera mano de despidos
  atribuibles a IA**. Y las listicles de "tendencias 2026" de Wix, Figma, Adobe, Envato: contenido
  de marketing de fabricantes de herramientas, no sentimiento de comunidad (F-279).

- **Churnalism detectado**: el reporte "Imperfect by Design" de Canva es **una sola pieza con al
  menos seis vitrinas** (Businesswire → financialcontent, MSN, campaignbrief, LBBOnline, lotiva…)
  con el mismo texto y las mismas cifras. **Cuenta como 1 pieza de cobertura, no 6.**
  ⚠️ *Advertencia operativa para futuras iteraciones: el término "design trends 2026" está capturado
  por diseño de interiores (1stDibs y similares) y contamina las búsquedas.*

### 3.5 Búsqueda adversarial: el backlash que sí apareció

1. **Contra "la IA se lleva los empleos de diseño" — el desmentido más fuerte.** Sí hay 87.714
   recortes *atribuidos* a IA en 5 meses de 2026 (F-283). Pero **Gallup encontró que 62% de los
   despedidos eran NO usuarios de IA, y solo 1% citó IA o automatización como razón principal**
   (F-282); el economista jefe de Glassdoor señala *scapegoating*: "una empresa puede decir que la
   IA es la razón, pero eso no significa que lo sea". Se reporta además que 55% de esos empleadores
   se arrepintió. **La atribución a IA es narrativa corporativa conveniente, no causalidad
   demostrada.**

2. **Contra el propio movimiento anti-slop.** Un análisis de **25 millones de comentarios** concluye
   que las acusaciones de "AI slop" funcionan crecientemente como **forma emergente de gatekeeping
   social** más que como identificación real de contenido IA — y ese aumento **no** forma parte de un
   alza general de hostilidad online (F-284). Es la contraevidencia más incómoda para el gremio:
   **parte de la indignación estética es defensa de estatus profesional.**

3. **Contra la estética anti-diseño.** Un estudio de usabilidad separó brutalismo disciplinado de
   anti-diseño caótico y encontró que la versión caótica llegó a tasas de éxito de tarea de
   **8-10%** en páginas con mucha información (F-297). **La tendencia que el gremio celebra como
   rebelión destruye la usabilidad cuando se aplica sin disciplina** — y esto circula en el registro
   técnico, casi no en el social.

4. **Contra las figuras de autoridad.** Jakob Nielsen provocó rechazo amplio, sostenido y en
   publicaciones independientes al declarar que la IA "invalidará completamente el proceso manual de
   diseño UX" (F-299).

### 3.6 Hallazgo negativo: el silencio del service design

Se buscó activamente conversación social sobre service design y **prácticamente no existe** (las
búsquedas se contaminan con layoffs de ServiceNow). Lo poco cuantificable: 459 contratos citando
"Service Design" en Inglaterra en 6 meses (1,45% del total) — F-302. **Lectura: silencio social no
equivale a decadencia, pero sí significa que el service design no está participando de la
conversación identitaria del gremio. No hay ansiedad porque no hay tribuna.**

## 4. 📈 Pista de negocio (marketer)

### 4.4 Mercado laboral: la divergencia emisor-vs-oficial

- **BLS** (organismo oficial): diseñadores gráficos **+2% 2024-2034** (más lento que el promedio),
  con mención explícita de que las herramientas de IA pueden reducir la contratación de freelancers
  (F-308). En contraste, web developers y digital designers **+7%** (F-309). **El estancamiento no
  es del "diseño": es del diseño gráfico.**

- **UXPA 2024**: 35% de organizaciones **redujeron** staff de UX — mismo porcentaje que las que lo
  aumentaron (F-313). ⚠️ **No hay edición 2025 ni 2026**: el mejor dato laboral del gremio tiene
  ~2 años. El benchmark de tamaño de equipo de NN/g (ratio 1:5:50) tiene **6 años y es pre-IA
  generativa** (F-312).

- **Las encuestas optimistas las publican empresas que le venden a ese mismo público**: Figma (82%
  de hiring managers dice que la necesidad se mantuvo o aumentó) y Adobe (46% percibe más
  oportunidades) — F-280, F-314. **Conflicto de interés del emisor, declarado.**

## 5. ⚖️ Síntesis: escala de madurez de evidencia

Esta tabla es el **entregable operativo** del node. Cada iteración la actualiza.

| Tendencia | Estado | Base |
|---|---|---|
| **Design systems aceleran el desarrollo** | 🟡 Plausible, mal probado | F-259, F-269, F-270 |
| **Service design tiene base de evidencia institucional** | 🟡 Existe pero es pre-IA y sin outcomes de largo plazo ⬆️ *iter. 2* | **F-387, F-395** |
| **El ciclo identitario del gremio llega desfasado a LatAm** | 🔴 Refutado (llega simultáneo, con conducta corporativa local) ⬆️ *iter. 2* | **F-389, F-391, F-392** |
| **La IA acelera el trabajo de diseño/producto** | ⚔️ **Evidencia en conflicto directo** — ⬆️ *iter. 3: la reconciliación de la iter. 2 se cae, vuelve a estar sin resolver* | F-257 vs. F-259 (ahora peer-reviewed, SBES 2026) |
| **El *impuesto de verificación* explica esa divergencia** | 🟡 **Degradado** *(iter. 3)* — el fenómeno cualitativo tiene respaldo (F-406), la **cifra ancla no tiene fuente primaria** (F-404) y la relación con la seniority no es monótona (F-407) | ~~F-388~~ → F-404, F-406, F-407 |
| **La IA está causando el desempleo de diseñadores** | ⚔️ Atribución declarada ≠ causalidad — ⬆️ *iter. 3: ahora también en español (MercadoLibre niega la atribución)* | F-282 vs. F-283, **F-419** |
| **Mejora percibida > mejora objetiva al usar IA** | 🟢 Documentado (causal, peer-reviewed) **pero de magnitud modesta** ⬆️ *iter. 3* — la brecha existe (~4 pts de auto-estimación sobre ~3 pts de mejora real) y **no llega a los ≥20 pp** que el node predecía | **F-401**, F-402 |

### Divergencias que este node NO resuelve

- **⚔️ Productividad con IA**: METR (RCT, devs expertos, **−19% de velocidad real** mientras estimaban
  ser 20% más rápidos) vs. preprint DS-aware AI (**−46% a −69% de time-to-delivery**). Explicación
  plausible de la diferencia: METR midió tareas en repos maduros que los devs conocían a fondo; el
  otro midió construcción de componentes nuevos con un design system.
  ⬆️ **Iteración 2 — la divergencia deja de ser un misterio y pasa a ser una variable moderadora.**
  La hipótesis que la iteración 1 formuló a mano ahora tiene nombre y cifras: el **impuesto de
  verificación** (*verification tax*) — ~4,3 min por sugerencia para seniors vs. ~1,2 min para
  juniors, que **escala con la madurez del código base y puede exceder el ahorro de generación**
  (F-388). Los dos estudios no se contradicen: **miden puntos opuestos de la misma curva.** ⚠️ El
  mecanismo viene de un preprint sin revisión por pares — es la mejor explicación disponible, no un
  hecho establecido. **Reclasificada de "sin resolver" a "reconciliada por mecanismo, pendiente de
  confirmación independiente"** (ver H19).

- **⚔️ Percepción gremial vs. dato oficial**: Figma/Adobe (encuestas de emisor interesado) reportan
  demanda estable o creciente; BLS proyecta +2% a diez años para diseño gráfico.

- **⚔️ Estética anti-IA**: alta validación social, evidencia de usabilidad negativa (8-10% de éxito
  de tarea en anti-diseño caótico), y promoción por parte de los propios vendors de IA.

## 6. 🧪 Tablero de hipótesis vivas

**Este es el corazón iterativo del node.** Cada corrida debe intentar mover al menos una fila.
Estados: `abierta` · `respaldada` · `refutada` · `parcial` · `cerrada sin veredicto` (no se puede falsar con recursos al alcance; se retira del tablero activo y se reabre solo si aparece la prueba que pide su última columna; añadido el 2026-12-11).

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H5** | En cualquier estudio que mida **a la vez** desempeño objetivo y percibido, la mejora subjetiva **excederá** a la objetiva en ≥20 pp | ⬆️ **`parcial`** *(iter. 3)* — **apareció por fin el estudio del tipo exacto que pedía, y la dirección se confirma pero la magnitud no.** F-401 (*Computers in Human Behavior*, peer-reviewed, Study 1 + réplica, N=452): desempeño objetivo +3 pts, auto-estimación +4 pts → brecha real de ~1 pt, **muy por debajo del umbral de ≥20 pp**. F-402 replica el diseño (objetivo+percibido+EEG) en código. **La hipótesis acierta en el signo y falla en la escala** — y eso le quita buena parte de su valor destructivo | Meta-análisis de estudios que reporten ambas medidas. ⚠️ **Reformular el umbral**: ≥20 pp era una apuesta, no una predicción fundada; el dato dice que la brecha honesta es de un solo dígito |
| **H6** | El efecto de un design system sobre el tiempo de desarrollo será **<20%** (no 47%, no 69%) con contrabalanceo de orden, N≥40 y devs externos a la organización que mantiene el sistema | `cerrada sin veredicto` *(iter. 10, 2026-12-11)* — **cinco barridos (iter. 1, 2, 3, 5 y 10) y ninguna réplica independiente**; el proyecto no puede correr un experimento con 40 desarrolladores externos. Lo que existe son el estudio de ocho personas de la agencia que vende design systems (F-269), un experimento de una sola empresa ya publicado en congreso (F-259) y calculadoras que se citan como resultados (F-397, F-425). Consecuencia práctica: ninguna cifra de ahorro de tiempo por design system entra a una propuesta como dato | Replicación independiente de Sparkbox con diseño corregido |
| **H9** | **Brecha actitud-conducta en diseñadores**: el discurso público es anti-IA/anti-slop pero la adopción declarada es altísima (89% trabaja más rápido) | ⬆️ `parcial` *(iter. 5f, 2026-10-03)* — **el fenómeno general está respaldado, la premisa específica no se midió.** La brecha intención–conducta es un hallazgo de rigor A (F-144, F-143, §2.9: la intención declarada no predice la conducta y la repetición eleva la divulgación sin cambiar la preocupación), y es **estructuralmente el mismo fenómeno que `disposicion_compartir_datos_pricing` en `lapuerta`**. Pero la adopción de IA entre diseñadores es **heterogénea** (233 diseñadores en perfiles latentes, F-522, 🔵B): 'el gremio' no es un sujeto único y una brecha uniforme no puede asumirse. Sigue sin existir una medición que cruce indignación estética con uso | Medir si la indignación estética predice o no comportamiento de uso |
| **H10** | La ansiedad gremial es un fenómeno de **seniority**, no de gremio: el daño está concentrado en juniors pero se enuncia en nombre de "los diseñadores" | ⬆️ **`parcial`** *(iter. 3)* — **primera evidencia segmentada en tres iteraciones**, cualitativa pero en plataforma con identidad corporativa verificada (Blind, F-414): seniors describen el mercado como *"pésimo si eres junior o recién graduado; si eres senior o superior, no es ideal pero está cerca de lo normal"*. Consistente con F-280/F-301, ahora con testimonio por nivel en vez de encuesta agregada | Encuesta segmentada por años de experiencia **con N reportado** — sigue sin existir |
| **H11** | **El doom tiene modelo de negocio**: la proporción de amplificadores del discurso "la IA mata al diseño" con incentivo comercial directo (cursos, bootcamps, portafolios) es alta; si lo es, el volumen social debe descontarse fuertemente | ⬆️ **`parcial`** *(iter. 3)* — auditoría de n≈8 piezas: **~60-70% tiene incentivo comercial identificable** en el formato o el publisher (bootcamp, Substack de pago, YouTube monetizado, agencia de contenido) — proporción aproximada, muestra de conveniencia, declarada como tal. ⭐ **Ampliación que no estaba en la hipótesis: el discurso que *corrige* el pánico también tiene modelo de negocio.** Varias piezas que dicen "dejen de decir que el diseño murió" son newsletters o bootcamps que necesitan tráfico (F-415). **El descuento por incentivo aplica a los dos bandos, no solo al alarmista** | Censo (no muestra) de los principales amplificadores con clasificación de su modelo de ingresos |
| **H12** | El backlash estético es **señalización de estatus profesional**, no preferencia de usuario | `parcial` — respaldada por F-284 (gatekeeping) y F-297 (usabilidad) | Testear si la "autenticidad imperfecta" mejora alguna métrica de usuario |
| **H17** | **Desfase geográfico**: el ciclo identitario del gremio llega a Perú/LatAm desfasado, atenuado, o el mercado local ni siquiera participa de esa conversación | ⬇️ **`refutada`** *(iter. 2)* — **no hay desfase.** Brasil adopta IA **por encima** del mundo anglosajón (94% vs. 89%, N=823 — F-389); MercadoLibre ejecutó la compresión del rol en LatAm con **119 desvinculaciones de UX** integrando diseño y contenido (F-391); el vocabulario anti-slop circula en español en medios masivos (F-390). El ciclo es **simultáneo**, no diferido | Refutada. Ver H20, que es lo que quedó vivo del barrido |
| **H18** | **El silencio del service design** es señal de madurez (absorbido en operaciones), no de irrelevancia | ⬆️ **`parcial`** *(iter. 2)* — **la mitad favorable**: existe base de evidencia institucional (revisión oficial del gobierno británico, F-387), infraestructura viva (SDN, conferencia global, Touchpoint — F-395) y **comunidad activa en Perú desde 2017** (F-394). **La mitad adversa**: una figura interna de la disciplina describe una "**crisis de la práctica**" por no haber sabido demostrar valor (F-393), y **no hay métricas públicas de membresía** para medirlo. *Silencio social ≠ irrelevancia — pero tampoco es prueba de madurez* | Métricas de membresía SDN, o presupuesto/plantilla de service design en organizaciones grandes |

### Hipótesis abiertas en la iteración 2

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H19** | **El impuesto de verificación es la variable moderadora**: el efecto de la IA sobre la velocidad de entrega será **negativo en código base maduro y positivo en construcción nueva**, y el punto de cruce dependerá de la seniority, no de la calidad del modelo | ⬇️ **`refutada`** *(iter. 10, 2026-12-11; antes abierta con alerta desde la iter. 3)* — **ninguna de sus dos predicciones resiste, aunque la prueba es por comparación de estudios, no el experimento que pedía la fila.** (1) En código maduro el signo no es negativo de forma consistente: en un ensayo aleatorio con 96 ingenieros de Google sobre su propio código la IA acortó la tarea ~21%, con intervalo amplio (F-1303), mientras METR midió −19% en repositorios maduros (F-257) y luego un intervalo que incluye cero (F-474). (2) La seniority no ordena el efecto: la aprobación de código de IA sube +14,5 pp con la exposición (F-407). Su cifra ancla ya había caído (F-404; F-388 es síntesis, no experimento). Sobrevive solo el fenómeno de fondo, más tiempo en revisión (F-406), que sigue en H26. ⚠️ No confundir con F-405 | Un experimento que manipule **madurez del código base** como factor y mida seniority como moderador. **Tras 3 iteraciones no existe ninguno**: todo lo disponible es yuxtaposición narrativa post-hoc de estudios distintos |
| **H21** | **Brecha de gobernanza, no de adopción**: en mercados emergentes el problema real no es que los diseñadores no usen IA sino que la usan **sin marco corporativo** — 60% en cuentas personales, 14% con capacitación de la empresa (F-389). Si es así, la intervención de mayor retorno es **gobernanza, no capacitación en herramientas** | `abierta` — **tercera iteración consecutiva en blanco para el dato peruano.** Lo más cercano hallado: EY (70% de grandes empresas peruanas subirá presupuesto de IA, n=250 directivos) mide adopción organizacional, no *shadow AI*; España aporta brecha de confianza 68% empleados vs. 92% ejecutivos, pero en fuerza laboral general (F-417). ⭐ **La ausencia tras tres barridos con términos distintos ya es el hallazgo**: no se puede distinguir "el estudio no existe" de "existe tras un muro que el proxy no cruza" | **Dejar de barrer genéricamente.** Requiere fuente primaria: contacto con una asociación de diseño peruana, o que el propio proyecto corra la encuesta interna en Rimac |

### Hipótesis abiertas en la iteración 3

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H26** | **El escrutinio decae con la exposición, no crece con la seniority**: frente a salidas de IA, lo que predice el nivel de verificación no es la antigüedad del profesional sino **cuántas salidas de IA ya revisó** — y la relación es negativa (habituación), no positiva | ⬆️ `parcial` *(iter. 10, 2026-12-11)* — **la dirección está respaldada; la comparación exacta con la seniority, no.** A favor: la aprobación de código de IA sube +14,5 pp con la exposición acumulada (F-407, 400 revisores, 11.429 revisiones); la revisión clásica de la complacencia con la automatización halla el sesgo en novatos y expertos por igual, y la práctica simple no lo corrige (F-1302, 🟢 A); 44 médicos con 20 horas de formación en IA igual se dejaron llevar por consejos erróneos (F-1183). Falta: F-407 mezcla experiencia y exposición en los mismos deciles, y nadie midió la tasa de detección de errores separando ambas. Consecuencia práctica, ya defendible: el control de calidad sobre trabajo con IA no puede confiar en la antigüedad del revisor | Medir tasa de detección de error contra exposición acumulada, controlando por seniority. Se refuta si la seniority predice mejor que la exposición |

### Hipótesis abiertas desde la iteración 4

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H34** | **La caída causal de demanda por IA se concentra en tareas de producción de imagen en plataformas freelance, no en el empleo de diseñadores en general** | ⬇️ **`refutada`** *(iter. 10, 2026-12-11)* — **se cumplió la condición de la fila: el BLS revisó el signo.** La proyección oficial para diseñadores gráficos asalariados pasó de +2% (2024-2034, F-308) a **−2% (2025-2035)**: 4.200 puestos menos sobre 253.100 (F-1304). La caída ya no se limita a plataformas freelance (F-521, −17% en avisos de creación de imágenes). Lo que sobrevive es la parte de la tarea: bajan las ocupaciones de producción gráfica y suben las de diseño digital (+5% en el mismo cuadro, según quienes lo citan; F-1138, F-1149, evidencia débil). Límite: una proyección no prueba que la causa sea la IA | Estudio con datos de empleo asalariado (no solo plataformas) y por seniority; o proyecciones del BLS 2025-2035 que revisen el signo |

## 7. 🧭 Criterio e intuición acumulada

Reglas de decisión destiladas de la evidencia. **Se usan sin volver a consultar las fuentes.**
Una regla solo asciende aquí cuando sobrevivió al menos a una búsqueda adversarial explícita.

**Sobre cómo leer tendencias**

- **C5 — Distinguir pico de tendencia.** El pánico gremial es **estacional**: repica con cada
  lanzamiento de modelo. Verificar todo pico contra el calendario de releases antes de leerlo como
  cambio estructural.
  *Base de evidencia (iter. 5, trazabilidad):* F-296, F-300.

- **C6 — Contar conducta, no volumen.** La mejor evidencia social de esta investigación no fue un
  hilo viral: fue **Apple enviando un slider de transparencia** y **gente pagando por talleres de
  riso**. Conducta observable > cantidad de likes. Y una nota publicada en seis medios con el mismo
  texto es **una** pieza de cobertura, no seis.
  *Base de evidencia (iter. 5, trazabilidad):* F-291, F-295.

**Sobre diseñar con IA**

- **C11 — Desconfiar de toda métrica de productividad autorreportada.** Existe un RCT donde
  desarrolladores expertos fueron **19% más lentos** con IA creyendo ser 20% más rápidos: una brecha
  percepción-realidad de ~39 puntos. **Cualquier "somos X% más rápidos con IA" sin medición objetiva
  debe leerse como sentimiento, no como dato.**
  *Base de evidencia (iter. 5, trazabilidad):* F-257, F-271.

**Sobre cómo leer la evidencia de una tecnología nueva** *(ascendidas en la iteración 2)*

- **C16 — La curva antes que el signo.** Ante "¿la IA acelera el trabajo?", la respuesta correcta no
  es sí ni no: es *¿en qué punto de la curva está este equipo?* Un piloto que mida el promedio de
  mundos distintos medirá cero y concluirá mal. Diseñar el piloto **segmentando por madurez del
  sistema y por perfil**, no agregando.
  ⚠️ **Corregida en la iteración 3.** La regla sobrevive; **las cifras con que se ilustraba, no**.
  El "4,3 min senior vs. 1,2 junior" no tiene fuente rastreable (F-404) y la relación con la
  seniority resultó **no monótona**: con exposición acumulada el escrutinio *baja*, no sube (F-407,
  H26). Lo que queda firme es el desplazamiento de esfuerzo de generación a verificación (+91% de
  tiempo de revisión, F-406). **Usar la regla para diseñar el piloto; no usar los números para
  prometer su resultado.**

**Sobre geografía y contexto local** *(ascendida en la iteración 2)*

- **C18 — En LatAm, la conducta es local y el marco es importado; usar el primero, descontar el
  segundo.** Se creyó que el ciclo identitario del gremio llegaría desfasado a la región y **no es
  así**: la adopción de IA en Brasil supera a la anglosajona y la compresión del rol de diseño ya se
  ejecutó en la empresa más valiosa de la región. Pero el *relato* que circula en español y
  portugués es traducción, y arrastra sin filtro las cifras de emisores interesados. Regla operativa
  para cualquier entregable regional: **buscar el dato de conducta local** (decisiones corporativas,
  estudios con muestra propia) y **no citar la cifra anglosajona sin su descuento por emisor** (C4).
  ⚠️ *Provisional: ascendida con una sola iteración de respaldo.*
  *Base de evidencia (iter. 5, trazabilidad):* F-389, F-391, F-392.

**Sobre cómo se cita la evidencia** *(ascendidas en la iteración 3)*

- **C21 — La conducta también se disputa: verificar la atribución, no solo el hecho.** C6 dice contar
  conducta, no volumen — y sigue en pie. Pero la iteración 3 muestra su límite: el caso testigo más
  limpio del node (MercadoLibre desvinculando UX "por IA") tiene **desmentido oficial de la propia
  empresa** — "reorganización interna", "menos del 0,09% de la plantilla" (F-419) — mientras
  ex-empleados sostienen lo contrario. **El despido ocurrió** (hecho); **la causa está en disputa**
  (atribución), y es la atribución la que hace el argumento. Es el mismo *scapegoating* que Gallup
  documentó en inglés (F-282), ahora en español. Regla: separar siempre **el evento** de **su
  explicación**, y no dejar que un dato de conducta pase a afirmación fuerza si la causa la declara
  una parte interesada — en cualquiera de las dos direcciones.
  ⚠️ *Provisional: ascendida con una sola iteración de respaldo.*

## 10. 🔁 Iteración 2 (2026-07-29) — confrontación de las hipótesis heredadas

Corrida de `/trinidad` con mandato explícito de **confrontar antes que buscar novedad**. Los cinco
pendientes que dejó la iteración 1 se atacaron uno por uno. Las tres pistas se mantienen separadas.

**Resumen de la corrida en una frase por pista:**

- 🔬 **Empírica**: la evidencia de generative UI **por fin llegó**, y dice exactamente lo que la
  teoría de 2004 predecía — gusta en la primera sesión y falla en todo lo que sostiene el uso
  repetido.

- 📱 **Social**: la hipótesis del desfase latinoamericano **era falsa**, y su refutación vino de
  conducta corporativa, no de conversación.

- 📈 **Negocio**: el ROI del diseño **no se corrigió, se recicló** — cayó el 671% y ocupó su lugar
  un 135% igual de modelado.

### 10.3 📈 Design systems y productividad: una cifra reciclada y un mecanismo que reconcilia

**Lo que no apareció (y se buscó):** ninguna replicación independiente del efecto de un design
system sobre el tiempo de desarrollo. **H6 sigue abierta tras dos iteraciones de búsqueda.**

**Lo que sí apareció:**

- **Quinta cadena de eco de cita.** El "**135% de ROI**" que circula en 2026 no es un estudio: es una
  **calculadora** publicada en 2022 (F-397) que modela US$646.000 → US$1.517.400 de ahorro estimado
  a cinco años, alimentada con cifras autorreportadas por la industria. Nadie ejecutó y midió.
  ⭐ **El patrón importa más que la cifra**: cuando el 671% se desmontó, la industria **no dejó de
  citar cifras — cambió de cifra**. De ahí sale H22 y la regla C17.

- **Dato de supervivencia**, que es más informativo que cualquier ROI: la satisfacción con el buy-in
  deja insatisfecho a ~40% de los equipos (la caída de 42% a 32% solo circula en un blog de terceros; corregido 2026-10-12) y **solo ~40% de los design systems sigue activo pasados 18 meses**
  (F-396). ⚠️ Fuente con interés del emisor directo (vende la herramienta) — lo que hace *más*
  creíble el dato negativo, no menos.

- ⭐ **El hallazgo más valioso de la corrida para el resto del proyecto: el impuesto de
  verificación.** La iteración 1 dejó abierta la divergencia ⚔️ entre METR (−19% de velocidad real
  en devs expertos) y el preprint de IA alineada a design system (−46/−69% de time-to-delivery), y
  aventuró a mano que la diferencia estaba en la madurez del código base. Ahora eso tiene nombre y
  cifras (F-388): **~4,3 minutos de verificación por sugerencia para un senior vs. ~1,2 para un
  junior, escalando con la madurez del código base hasta exceder el ahorro de generación**; juniors
  ganan 30-40% pero con atrofia de habilidad. **Los dos estudios no se contradicen: miden extremos
  opuestos de la misma curva.** ⚠️ Preprint sin revisión por pares — es la mejor explicación
  disponible, no un hecho establecido (H19).

### 10.4 📱 El barrido en español y portugués: H17 refutada, y lo que quedó vale más

La iteración 1 declaró su sesgo anglosajón como limitación crítica y apostó a H17: *el ciclo
identitario del gremio llega a LatAm desfasado, atenuado, o el mercado local ni participa.*
**Es falso en las tres formas.**

- **Adopción: LatAm va por delante, no por detrás.** El estudio brasileño (F-389, Môre + IBPAD,
  **N=823 profesionales**, nov-2025) reporta **94% de adopción de IA** entre diseñadores brasileños
  y 66% de uso diario — **por encima del 89% anglosajón** (F-280). Es, además, **la única evidencia
  local con muestra propia** hallada en toda la corrida.

- **Conducta: la compresión del rol ya se ejecutó en la región.** MercadoLibre —la empresa
  latinoamericana más valiosa en bolsa— desvinculó **119 personas del área de UX** (32 en Argentina)
  en una reestructuración que **integra explícitamente los roles de diseño y contenido** apoyándose
  en IA; los perfiles más golpeados fueron **UX writers y especialistas de contenido** (F-391).
  ⭐ Aplicando C6 (contar conducta, no volumen): esto pesa más que todo el discurso anglosajón sobre
  "el fin del UX designer" junto, porque **es una decisión corporativa fechada y documentada, no una
  queja de LinkedIn**.
  ⚠️ **Corregido en la iteración 3 — leer junto con §11.6 y C21.** MercadoLibre **desmintió
  oficialmente** la atribución a IA: declaró que fue una "reorganización interna para integrar
  Diseño y Contenido" y que representó "menos del 0,09% de su plantilla de más de 125.000
  empleados" (F-419), mientras ex-empleados sostienen que parte de su trabajo era entrenar los
  sistemas que los reemplazaron. **El despido es un hecho; la causa está en disputa.** Deja de ser
  "conducta corporativa limpia" y pasa a ser **caso contestado**, con el mismo descuento por
  *scapegoating* que la iteración 1 aplicó al mercado anglosajón (F-282). **La refutación de H17 se
  sostiene igual**, pero sobre otras patas: el estudio brasileño con muestra propia (F-389) y ahora
  también Livspace en India (F-416). La ironía es que la iteración 1 registró que el daño se concentraba en
  juniors; aquí el rol eliminado es **una especialización entera**.

- **Discurso: existe, y es traducción.** El vocabulario anti-slop, la "fatiga visual post-IA" y el
  neo-brutalismo circulan en medios masivos en español (F-390), y el debate identitario tiene sus
  propios podcasts en español (F-413). Pero el material **cita cifras anglosajonas de emisores interesados**
  —el 89% de Figma reaparece en prensa argentina y en escuelas españolas— **sin el descuento que la
  propia fuente exige** (C4).

⭐ **Lo que quedó vivo es mejor que la hipótesis refutada.** La distinción útil no es *anglosajón vs.
LatAm* sino **conducta local vs. marco importado** (H20): la región **genera datos y decisiones
propias** y **consume interpretación traducida**. Y de ahí sale el hallazgo más accionable para el
proyecto: en Brasil, **60% de los diseñadores usa IA en cuentas personales sin lineamiento
corporativo y solo 14% recibió capacitación de la empresa** (F-389). **El problema no es adopción,
es gobernanza** (H21) — lo cual, en un negocio asegurador donde el dato del cliente es sensible por
definición, no es un detalle de RRHH.

⚠️ **Nota de honestidad sobre este barrido:** el dato duro local es **brasileño y argentino**. Para
**Perú** solo se hallaron portales de empleo y una comunidad de service design (F-394): **no se
encontró ningún estudio peruano con muestra propia** sobre diseñadores e IA. El sesgo geográfico se
redujo, no se eliminó.

### 10.6 Limitaciones de la iteración 2

- ⚠️ **Ninguna de las 19 fuentes nuevas se leyó en texto completo.** El proxy devolvió **403 en
  todos los intentos de lectura directa**: arXiv, ACM Digital Library, MDPI, gov.uk, IBPAD, Xataka.
  Todo el §10 está construido sobre **abstracts y snippets de búsqueda**. Consecuencias concretas:
  no se verificaron tamaños de muestra ni métodos línea por línea; **las cifras del PDER, del estudio
  brasileño y de la revisión sistemática de consistencia deben revalidarse antes de publicarse en un
  entregable**. Es la misma limitación de la iteración 1 y **no mejoró**: asumirla como estructural
  del entorno, no como mala suerte.

- **Autoría no verificada** en 6 de las 19 fuentes nuevas (F-381 a F-386, F-388): citadas por título,
  venue y URL, sin inventar nombres.

- **El barrido hispanohablante no alcanzó a Perú con dato propio** (ver §10.4).

- **H18 quedó sin dato duro**: no hay métricas públicas de membresía ni de presupuesto de service
  design. Se buscaron.

- **La pista social sigue midiéndose por frecuencia y no por validación**: sin acceso a X ni Reddit,
  no se pudieron contar reacciones ni leer hilos de primera mano. La compensación deliberada de esta
  iteración fue **apoyarse en conducta observable** (despidos de MercadoLibre, eventos con fecha de
  Service Design Lima, control de transparencia de Apple en la iteración 1) en vez de en volumen —
  lo cual es más sólido, pero mide otra cosa.

- **H16 (degradación del reporting) no se pudo avanzar** en esta corrida.

## 11. 🔁 Iteración 3 (2026-08-02) — la iteración en que el node se auditó a sí mismo

### 11.2 🔬⚠️ El impuesto de verificación: el node se desmonta a sí mismo

**Este es el hallazgo central de la iteración 3, y es una corrección.**

La iteración 2 cerró celebrando que la divergencia ⚔️ de productividad con IA —METR (−19% de
velocidad real en devs expertos) vs. preprint DS-aware (−46/−69% de time-to-delivery)— por fin tenía
un mecanismo reconciliador con nombre y cifras: el **impuesto de verificación**, ~4,3 min por
sugerencia para seniors vs. ~1,2 para juniors, escalando con la madurez del código base.

**Esa cifra no tiene fuente primaria rastreable.** El rastreo la encuentra repetida casi palabra por
palabra en Sonar, Faros AI, Augment Code, Entrepreneur y mariothomas.com; el punto más profundo
alcanzable es un artículo de **DZone** (F-404) que dice literalmente *"in a recent study of 250
developers across five organizations…"* **sin nombrar autor, institución ni enlazar el estudio**. No
existe paper, preprint ni informe con ese N y esas cifras. Y el preprint que el node citaba como
mecanismo (F-388) resultó ser de **autor único** y de naturaleza **sintética** — un marco teórico
que cita cifras de terceros, **no un experimento propio con muestra declarada**.

⭐ **Por qué importa más que la cifra.** Es la **sexta cadena de eco de cita** del node (§2.5) y la
primera que estaba *adentro*. Las cinco anteriores eran ajenas: el node las cazó aplicando C3 y C17.
Esta entró sin resistencia, y la razón es específica y generalizable: **cerraba una herida abierta**.
Resolvía una contradicción que el node arrastraba desde la iteración 1, y esa condición —no lo
espectacular de la cifra— es lo que bajó la guardia. De ahí sale **C20** y la hipótesis **H24**, que
predice que los próximos errores del node volverán a concentrarse en hallazgos reconciliadores.

**Qué queda en pie y qué se cae.**

| Afirmación | Estado tras la iteración 3 |
|---|---|
| La IA desplaza esfuerzo de generación hacia verificación | ✅ **Se sostiene** — telemetría independiente con N grande: **+98% de PRs y +91% de tiempo de revisión** (F-406) |
| La magnitud es 4,3 min (senior) vs. 1,2 min (junior) | ❌ **Se cae** — sin fuente primaria (F-404) |
| El impuesto crece monótonamente con la seniority | ❌ **Se rompe** — F-407 (400 revisores, 11.429 revisiones): la aprobación **sube +14,5 pp** a través de deciles de exposición; **más experiencia acumulada → menos escrutinio**, no más |
| Existe un experimento que manipule madurez del código base como factor | ❌ **No existe** — todo lo disponible es yuxtaposición narrativa post-hoc de estudios distintos |
⚠️ **Alerta de blindaje.** Existe un preprint riguroso titulado *The Verification Tax: Fundamental
Limits of AI Auditing in the Rare-Error Regime* (F-405), que es un **paper teórico-estadístico sobre
límites de auditoría de calibración de modelos** y **no tiene ninguna relación** con tiempos de
revisión de código. Se registra explícitamente porque una búsqueda futura por "verification tax"
lo devolverá y **podría prestarle su autoridad a una cifra que no la tiene** — que es exactamente el
mecanismo de C19.

De la inversión del signo (más exposición → menos escrutinio) sale **H26**, que si se sostiene
cambia el diseño de cualquier control de calidad sobre trabajo asistido por IA: **el riesgo no está
en el novato que no sabe revisar, sino en el veterano que ya se acostumbró.**

### 11.3 🔬 H5: llegó el estudio que pedía, y la hipótesis acierta el signo pero falla la escala

H5 predecía que en cualquier estudio que midiera **a la vez** desempeño objetivo y percibido, la
mejora subjetiva excedería a la objetiva en **≥20 pp**. Era "la hipótesis de mayor valor
destructivo" del node.

Apareció el estudio del tipo exacto que pedía, y es la mejor fuente nueva de esta iteración:
**F-401** (*Computers in Human Behavior*, vol. 175, peer-reviewed, Study 1 + réplica interna,
**N=452**). Con asistencia de IA, el desempeño objetivo en razonamiento lógico sube **~3 puntos**
sobre la norma poblacional y la auto-estimación sube **~4 puntos**. **La brecha existe y va en la
dirección predicha, pero es de un solo dígito — no de ≥20 pp.** Hallazgo adicional notable: el
efecto Dunning-Kruger **desaparece** con uso de IA — la herramienta nivela el desempeño real sin
corregir la sobreestimación.

**F-402** replica el diseño ideal (objetivo + percibido + fisiológico: rúbrica, NASA-TLX, EEG,
eye-tracking, EDA, HRV) en dominio de código, multisitio: con IA, razón θ/α de EEG más baja y
parpadeo más alto, consistente con **menor compromiso cognitivo al delegar**.

⭐ **Lo honesto es decir que el node se pasó de rosca.** El umbral de ≥20 pp era una apuesta, no una
predicción fundada, y venía de la brecha de ~39 puntos del RCT de METR (C11) — un caso extremo
tratado como si fuera el caso típico. **C11 sigue en pie** (desconfiar del autorreporte de
productividad), pero su magnitud debe leerse como techo, no como norma. H5 pasa a `parcial` con el
umbral marcado para reformulación. Sigue sin existir la medición en el dominio propio: **ningún
estudio mide objetivo y percibido en design systems o madurez de diseño**.

### 11.6 📱 El eje se normaliza — y el caso testigo se disputa

**Lo que cambió en el eje dominante.** La iteración 2 encontró el gremio en modo ansioso-defensivo.
La iteración 3 encuentra el mismo eje 🔥 pero con dos movimientos:

1. **Normalización institucional.** Figma Config 2026 (23-25 jun, +8.000 asistentes) integró la IA
   como *default*, no como amenaza: **Figma Make** (con Claude), **Figma Motion**, 20+ herramientas
   de imagen (F-412). El registro pasó de *"¿nos va a reemplazar?"* a *"así se trabaja ahora"*. Es
   un eje nuevo en la tabla de §3.

2. **Anticuerpo del propio ciclo.** El discurso "el diseño ha muerto" sigue caliente, pero **ya
   genera su propia refutación desde adentro**: múltiples piezas de 2026 lo llaman "el truco de
   engagement más viejo del mundo" y documentan que se repite cada pocos años (F-415). La
   iteración 1 estableció que el ciclo es **estacional** (C5); la iteración 3 muestra que **la
   comunidad lo nombra activamente como manipulación retórica**, no solo que se repita.

**Y la corrección adversarial más importante de la pista social: MercadoLibre desmintió.** La
iteración 2 usó los 119 despidos de UX como **el ejemplo más limpio de C6** ("contar conducta, no
volumen") para refutar H17. La búsqueda adversarial de esta iteración encontró el desmentido
oficial: la empresa declara que fue una "**reorganización interna para integrar Diseño y
Contenido**" y que representó "**menos del 0,09% de su plantilla** de más de 125.000 empleados"
(F-419); ex-empleados sostienen que parte de su trabajo era entrenar los sistemas que los
reemplazaron.

⭐ **El despido es un hecho; la causa está en disputa — y era la causa la que hacía el argumento.**
Es el mismo patrón de *scapegoating* que Gallup documentó en el mercado anglosajón (F-282), ahora en
español y en la dirección opuesta: allá las empresas **atribuían** despidos a la IA para justificarse,
aquí la empresa **niega** la atribución para no cargar con el costo reputacional. En ambos casos la
declaración corporativa está interesada. De ahí sale **C21**.

**La refutación de H17 se sostiene igual**, pero sobre otras patas: el estudio brasileño con muestra
propia (F-389, N=823) y ahora también **Livspace en India** (~1.000 despidos, ~12% de la plantilla,
funciones de diseño incluidas — F-416), que amplía el patrón de compresión del rol a un tercer
mercado emergente. ⚠️ Con una ironía que refuerza H20: **la conducta es india, la cobertura es solo
en inglés.**

### 11.7 📱 Seniority, y el negocio de los dos bandos

**H10 pasa a `parcial`** con la primera evidencia segmentada por seniority en tres iteraciones. No es
cuantitativa, pero viene de una plataforma con **verificación de identidad corporativa** (Blind,
F-414), lo que la hace más creíble que un hilo anónimo: seniors describen el mercado como *"pésimo
si eres junior o recién graduado; si eres senior o superior, no es ideal pero está cerca de lo
normal"*. Consistente con F-280/F-301, ahora con testimonio por nivel en vez de encuesta agregada.
Sigue sin existir la encuesta segmentada por años de experiencia **con N reportado**.

**H11 pasa a `parcial`, y se amplía.** Auditoría de n≈8 piezas del ciclo "UX is dead": **~60-70%
tiene incentivo comercial identificable** en el formato o el publisher — bootcamp, Substack de pago,
YouTube monetizado, agencia de contenido (F-415). Proporción aproximada sobre muestra de
conveniencia, declarada como tal.

⭐ **Lo que no estaba en la hipótesis: el discurso que *corrige* el pánico también tiene modelo de
negocio.** Varias de las piezas que dicen "dejen de decir que el diseño murió" son ellas mismas
newsletters o bootcamps que necesitan tráfico. **El descuento por incentivo (C4) aplica a los dos
bandos, no solo al alarmista** — y eso significa que el volumen del debate identitario, en cualquier
dirección, es una medida pobre del estado real del oficio.

**H9 sigue `abierta`.** No apareció medición nueva específica de diseñadores. Sí un patrón análogo en
población general española que refuerza el mecanismo: **49% rechaza o expresa preocupación** por la
IA a inicios de 2026 mientras **82% ya la usa** para trabajar mejor (F-417). Es analogía de refuerzo,
no confirmación: mide otra población.

**H21 sigue `abierta`, y por tercera vez en blanco.** No existe (o no es alcanzable) un estudio
peruano ni hispanoamericano con muestra propia sobre *shadow AI* en diseño/producto. Lo más cercano:
EY reporta que 70% de grandes empresas peruanas subirá presupuesto de IA (n=250 directivos) — pero
eso mide **adopción organizacional, no uso sin lineamiento**. ⭐ **Recomendación operativa: dejar de
barrer genéricamente.** Tres iteraciones con términos distintos y cero resultados no distinguen "no
existe" de "existe tras un muro que el proxy no cruza". Para moverla hace falta una fuente primaria
distinta: contacto con una asociación de diseño peruana, o que el propio proyecto corra la medición
interna. **Sigue siendo la hipótesis más accionable para el contexto Rimac** — un negocio asegurador
donde el dato del cliente es sensible por definición no puede tener 60% de uso de IA en cuentas
personales sin saberlo.

### 11.10 Limitaciones de la iteración 3

- ⚠️ **Tercera iteración consecutiva sin leer un solo texto completo.** El proxy devolvió **403 en
  todos los intentos** de lectura directa, en las tres pistas: arXiv, ACM DL, ScienceDirect,
  gartner.com, sec.gov, x.com, reddit.com y la mayoría de los sitios hispanohablantes auditados.
  Todo el §11 está construido sobre **abstracts y snippets de búsqueda**. ⭐ **Conclusión operativa
  que la iteración 4 debe asumir: esto es estructural del entorno, no mala suerte.** Deja de tener
  sentido declararlo como limitación cada corrida; hay que **diseñar el barrido asumiéndolo** —
  priorizar hallazgos negativos y rastreos de cadena de cita (que sí funcionan con snippets) sobre
  verificaciones de método que exigen el PDF.

- **Autoría no verificada** en F-399, F-400 y F-404 (DZone no declara autor). Las cifras de F-420,
  F-421 y F-428 se recuperaron **indirectamente vía prensa financiera**, no leyendo el filing:
  **revalidar contra EDGAR antes de publicarlas en un entregable**, igual que en las iteraciones 1
  y 2.

- **No se confirmó contra el programa oficial** que SBES 2026 haya aceptado y publicado el estudio de
  design systems (F-259): la evidencia es un resumen de búsqueda, no el *proceedings*.

- **Muestra de conveniencia en las dos auditorías clave**: H20 (N≈20 piezas, 13 cifras) y H11 (n≈8
  amplificadores) se recogieron por búsqueda, no por muestreo sistemático. El 100% y el ~60-70% son
  válidos **para el corpus auditado**, no generalizables sin sesgo de qué indexa el buscador.

- **No se pudo cerrar el rastreo de la cifra 4,3/1,2 min hasta el fondo absoluto**: sin leer el PDF
  de F-388 y el de DZone en texto completo, no se puede descartar que ambos compartan una fuente
  común más arriba en la cadena. Se reporta el límite alcanzable, no se cierra la pregunta — pero el
  límite alcanzable ya es suficiente para no usar la cifra.

- **H21 sigue sin resolverse por ausencia, no por negación** — tercera vez.

- **La pista social sigue midiéndose por frecuencia y no por validación**: sin acceso a X ni Reddit
  no se pudieron contar reacciones. La compensación deliberada de esta iteración fue apoyarse en
  **conducta observable** (Config 2026, despidos de Livspace, la negativa de Lovable a publicar
  churn) y en **plataformas con identidad verificada** (Blind) en vez de en volumen.

## 13. 🔁 Iteración 5 (2026-10-02) — confrontación de vencimientos

### 13.3 🔬 H19/METR: sigue sin resolverse

METR estima −18% (IC −38% a +9%) en devs que repiten y −4% (IC −15% a +9%) en devs nuevos, y **cambia el diseño del estudio porque el sesgo de selección vuelve difíciles de interpretar los datos** (F-474). Ambos intervalos incluyen el cero: el −19% de 2025 ya no es una cifra que se pueda citar sola. El conflicto con el estudio de design systems (−46% a −69%) queda **abierto**.

### 13.7 Limitaciones de la iteración 5

- Cifras bursátiles y de ARR vienen de resúmenes y de prensa/blogs; el 8-K, el blog de METR y los arXiv no se abrieron íntegros.

- **La pista social es la más débil**: no se leyeron foros de diseñadores ni X/Reddit con volumen; solo un hilo (F-473) y cobertura de prensa.

- H15 quedó sin evidencia nueva y H3/H6 sin movimiento; no se buscó contraevidencia adicional sobre H32 más allá de la prensa.

## Actualización 2026-10-25: las acusaciones de "AI slop" ya son vigilancia de pertenencia

Un análisis de 25 millones de comentarios de Hacker News y Reddit (2023-2026) encontró que las acusaciones peyorativas de
uso de IA crecieron más de diez veces, mientras insultos de control como "troll" no subieron; "slop" es 94% de esas
menciones [F-1059] (preprint, B). Los autores las leen como forma de marcar quién pertenece, no como detección de IA: no
verifican si el contenido acusado era de IA. Para producto: que te acusen de "slop" no prueba que tu contenido sea de IA.

## 16. 💡 Iteración 8 (2026-10-12) — lo que la OCDE sabe de la IA, la productividad y el trabajo

*Origen: pedido del usuario de integrar la serie "OECD Artificial Intelligence Papers". La página de la serie no abre desde el entorno; un agente la catalogó con búsquedas (24 de al menos 62 números vistos) y aquí entran los que tocan innovación y diseño. Todo se leyó por resúmenes. Fuentes F-936 a F-940.*

**En pocas palabras.** La OCDE confirma que la IA generativa sube la productividad por tarea, pero no de forma pareja. Las ganancias medidas son claras en tareas acotadas y menores en el agregado. Además, dependen de que la persona sepa evaluar lo que la IA produce, y los países con menos servicios de conocimiento, como Perú, ganarían menos.

1. **La ganancia existe, pero es por tarea.** Una revisión de experimentos de la OCDE encontró mejoras de entre 5% y más de 25% en atención al cliente, programación y consultoría (F-936; la cifra viene del blog oficial). Ganan más los trabajadores con menos experiencia. Coincide con el experimento de campo con agentes de servicio (F-888) y con el metaanálisis que muestra que la combinación humano-IA rinde mejor en tareas de creación que en decisiones (F-516).

2. **En el agregado, la cifra es modesta.** Un modelo de la OCDE proyecta que la IA sumaría entre 0,2 y 1,3 puntos al crecimiento anual de la productividad en el G7 durante diez años (F-937). Es una proyección con escenarios, no una medición. Sirve para descontar los titulares que prometen saltos de productividad de dos dígitos en toda la economía.

3. **Los países rezagados ganarían menos.** Otro estudio advierte que los países de ingreso bajo y medio-bajo tienen pocos servicios intensivos en conocimiento, que es donde la IA más rinde (F-938). No analiza Perú, pero el mecanismo aplica: la ganancia depende de infraestructura digital, habilidades y financiamiento.

4. **Los trabajadores lo valoran, según su propio reporte.** En encuestas de la OCDE, cuatro de cada cinco trabajadores que usan IA dicen que mejoró su desempeño (F-939). Es autorreporte: mide percepción, no productividad.

5. **"Agente" y "agéntico" no son lo mismo.** La OCDE separa la "IA agéntica" (sistemas que persiguen metas con autonomía) de los "agentes de IA" (programas concretos) (F-940). Es un marco conceptual sin cifras de adopción. Sirve para ordenar la conversación sobre "UX agéntica" (§14.2), que sigue sin evidencia empírica.

**Qué cambia para el nodo.** La idea de que la IA no destruye la demanda de herramientas de diseño sino que les cobra un costo de margen (H32) no se toca: la OCDE no mide empresas de diseño. Lo que sí cambia es el tono para hablar de productividad: la evidencia sostiene ganancias por tarea y condicionadas, no una transformación general.

**Límites.** Todo viene de resúmenes y de un blog oficial. El catálogo de la serie quedó incompleto. Ningún estudio de la serie trata diseño, seguros ni América Latina.

## Conexiones

- [[tendencias-diseno-innovacion|Diseño: mapa de dominios y dónde quedó cada sección]] — índice y criterio común del diseño: alcance, mapa de dominios, bitácora de iteraciones y dónde quedó cada sección.
- [[valor-diseno-innovacion-negocio|Diseño e innovación en el negocio: qué efecto está medido y qué cifras no se sostienen]] — nodo hermano de la misma partición.
- [[interfaces-decision-usuario|Interfaces e IA: qué ayuda al usuario a decidir mejor y qué solo le gusta]] — nodo hermano de la misma partición.
- [[mercado-diseno-innovacion|Empresas de diseño e innovación: quién crece, quién cierra y qué publica]] — nodo hermano de la misma partición.
- [[diseno-producto-digital|Diseño de producto digital: qué cambios suben la conversión y la retención]] — las iteraciones 2, 3 y 5 que confrontan estas hipótesis salieron de allí; allí queda la evidencia de conversión y retención.
- [[modelo-personas-sinteticas|Modelo de personas sintéticas (lapuerta)]] — H9 (brecha
  actitud-conducta en diseñadores) es estructuralmente el mismo fenómeno que la variable
  `disposicion_compartir_datos_pricing` del modelo: desconfianza abstracta declarada ≠ conducta real.
- [[conducta-humano-ia|Conducta humano-IA]] — ese nodo deja fuera las tendencias del oficio de diseño y las remite aquí; comparten la evidencia sobre sobreconfianza y descarga cognitiva con IA.
- [[diseno-servicios-politicas-salud|Diseño de servicios, políticas públicas y salud: qué impacto está medido]] — §10.2 confronta allí la hipótesis H18 (el silencio social del service design) que vive aquí.
