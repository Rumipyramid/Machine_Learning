# Diseño e innovación en el negocio: qué efecto está medido y qué cifras no se sostienen

> **🔒 Privacidad RIMAC · riesgo medio.** Las secciones que tocan información interna de RIMAC solo se ven en Pregúntale a Mu con el código del ojo. Motivo: Evidencia externa de diseño e innovación con algunas aplicaciones al proyecto interno de RIMAC (heredado del nodo de tendencias, 2026-12-31). Registro: `research/fuentes/privacidad_rimac.md`.


> Nodo nacido el 2026-12-31 al partir el índice de diseño ([[tendencias-diseno-innovacion]], antes «Tendencias en diseño e innovación»), el nodo de innovación y las confrontaciones de hipótesis de [[diseno-producto-digital]]. Las secciones conservan su numeración original, así que referencias como «§11.3» siguen valiendo; la tabla de dónde quedó cada sección está en el índice.
> Fecha de elaboración: 2026-07-26 (como secciones del nodo de tendencias) · Última actualización: 2026-12-31 (partición) · Versión: **v1.0 (partición)**
> Pregunta: **¿Cuánto valor le dan de verdad el diseño y la innovación a una empresa, y qué cifras famosas no tienen respaldo?**
> Contiene: §2 (diseño y desempeño de la firma, teoría crítica, eco de cita), §4.3, §11.5, §11.9, §12.1-12.3, §12.5 y §13.9. Hipótesis H1, H2, H20, H22 a H25, H27 y H35. Reglas C1 a C4, C7, C17, C19, C20 y C22.
> Fuentes en `research/fuentes/codice.md` (consultable con `/codice`). Se sigue enriqueciendo con `/trinidad`: confrontar el tablero (§6) antes que buscar novedad.

## 1. Resumen ejecutivo

**En una frase:** El diseño y la innovación tienen un efecto real en el negocio, pero pequeño, acumulativo y mediado; las cifras estrella que se citan para venderlos casi siempre terminan en una sola fuente sin método publicado, o en ninguna.

- 🔬 **Empírica**: la afirmación "el diseño produce impacto de negocio tangible" es *probablemente
  cierta pero está mal probada*. La evidencia sólida (econometría de firmas, experimentación online) dice algo mucho
  más modesto que la retórica de la industria: el efecto del diseño es **real, pequeño, acumulativo y mediado**. Las
  cifras estrella (McKinsey +32%/+56%, "$1 → $100") son correlacionales, no auditables y con conflicto de interés. El
  +211% del índice de empresas "centradas en el diseño" es un artefacto de selección, pero el efecto tampoco es cero:
  un estudio de eventos con 264 premios de diseño halla un alza bursátil pequeña, de alrededor de 1% en dos días,
  mayor en empresas chicas (F-1301; H1 `parcial`).

- ⚖️ **Convergencia central de las tres pistas**: *el diseño importa, pero no por las razones ni en la magnitud que la
  industria del diseño afirma.* Lo que resiste escrutinio es el **mecanismo** (reducir fricción, error, retrabajo y
  riesgo regulatorio), no el **multiplicador**. La amenaza de la IA, en cambio, ya no es solo percepción: se ve en la
  demanda de producción gráfica, no en todo el oficio.

- 🪞 **Regla de higiene que este nodo aprendió sobre sí mismo**: sus errores no se concentraron, como se temía, en
  los hallazgos que cerraban una contradicción propia, sino en los que **confirmaban su tesis escéptica**: de lo que se
  cayó después, cuatro errores iban en esa dirección y uno solo era reconciliador (H24 `parcial`). Lo que más hay que
  auditar es lo que confirma lo que el nodo ya cree. Ver C20.

- 💡 **Lo que la apertura del dominio de innovación le hizo a todo lo anterior (iter. 4).** La tesis central **no
  era sobre el diseño**: es sobre **cómo las disciplinas que se venden como motores de valor producen su propia
  evidencia**. En innovación el mecanismo también es real, pequeño y mediado; el multiplicador también es falso; y el
  emisor de la cifra estrella es el mismo (McKinsey, con el mismo tipo de base propietaria no auditable). ⭐ **Pero el
  nodo registra dónde pierde la comparación**: la investigación de innovación **desmintió su propio mito más citado
  con datos de mercado** y **testeó su teoría canónica contra los casos que la fundaron**, dos cosas que la literatura
  del valor del diseño no ha hecho. Y produjo, en seguros, **la única evidencia causal preregistrada de todo el nodo**
  (F-442). *El diseño no tiene el monopolio del rigor ni la innovación el del teatro.* Ver §12.

## 2. 🔬 Pista empírica/teórica (seeker)

**Veredicto:** la evidencia realmente sólida del valor del diseño es más antigua, más modesta y
mucho menos citada que la evidencia que la industria promueve. La frontera de 2026 —generative UI,
agentic UX— es hoy propuesta sin respaldo independiente, y hay 20 años de literatura previa que
predice que fallará en aprendibilidad.

### 2.1 Lo documentado

- **Capacidad de diseño ↔ desempeño de firma: asociación real, medida con datos objetivos.** El
  estudio canónico (Hertenstein, Platt & Veryzer, 2005 — F-237, peer-reviewed, 93 firmas) encuentra
  mejor ROA/ROS/crecimiento en firmas con diseño industrial efectivo. ⚠️ La variable independiente
  es una *percepción experta*, contaminable por halo. La réplica moderna es mucho mejor: panel GLS
  sobre **1.659 firmas públicas estadounidenses, 1980-2015**, con capacidad de diseño
  operacionalizada objetivamente vía inventores presentes a la vez en patentes de diseño y de
  utilidad (F-238, 2025, peer-reviewed) — confirma efecto directo **y** efecto moderador que
  amplifica el retorno de la innovación. **Es la mejor evidencia disponible del vínculo
  diseño→negocio.** Sigue siendo observacional.

- **Design thinking: efecto real pero *mediado*, no directo.** El efecto sobre el desempeño del
  proyecto está **totalmente mediado por empoderamiento psicológico** (Roth et al., 2020 — F-239):
  el design thinking funciona en parte como práctica de motivación de equipo, no como método
  superior de resolución de problemas. La revisión posterior confirma que los mecanismos causales
  siguen sin establecerse (Mayer et al., 2025 — F-240).

- **La mayoría de los cambios de diseño no mejoran las métricas.** El dato más incómodo y mejor
  sostenido del reporte: en Microsoft solo **~1/3** de los experimentos bien diseñados logró mejorar
  su métrica objetivo; en Bing, Google Ads, Netflix y Airbnb las tasas de fracaso reportadas van del
  **85% al 90%** (Kohavi & Thomke, 2017 — F-262). Es evidencia causal (miles de A/B tests
  aleatorizados) y contradice de frente la narrativa de multiplicadores: el valor se **acumula en
  mejoras de 0,1-0,2%**, no llega en un rediseño transformador.

### 2.4 Registro teórico/crítico

No aporta evidencia empírica, pero cambia cómo se lee todo lo anterior:

- **Post-Norman: el propio Norman se auto-refuta parcialmente.** En *Design for a Better World*
  (2023 — F-274) argumenta que el human-centered design es **insuficiente y potencialmente dañino**:
  optimiza el problema inmediato de un individuo mientras ignora efectos sistémicos, y ha servido
  para **monetizar consumidores**. Tesis atribuible a Norman, no consenso.

- **Crítica ontológica/decolonial**: el diseño es constitutivamente *world-making* — no resuelve
  problemas dentro de un mundo dado, fabrica el mundo en el que los problemas aparecen (Escobar,
  2018 — F-275); y reproduce desigualdad estructural salvo que sea liderado por comunidades
  marginadas (Costanza-Chock, 2020 — F-276). ⚠️ **Se buscó específicamente fricción interna entre
  ambos marcos (2024-2026) y no se encontró** — se tratan como complementarios. Esa ausencia de
  contraste es un dato: es un campo teórico con poca fricción interna, lo que debilita su valor
  probatorio.

- **Diseño y capitalismo de plataforma**: el capitalismo depende materialmente del trabajo del
  diseño gráfico, y —el punto más filoso— **las estrategias anticonsumistas (social design,
  speculative design) son sistemáticamente reapropiadas para servir al crecimiento** (Pater, 2021 —
  F-277; Fry, 2020 — F-278).

- **Aplicación del marco a la propia literatura de "valor del diseño"**: la producción de evidencia
  sobre el valor del diseño es **ella misma un producto con función comercial**. No es un argumento
  *ad hominem*: es una hipótesis sobre por qué la industria produce estudios correlacionales con
  cifras grandes y no experimentos con cifras pequeñas. **Los experimentos con cifras pequeñas
  (Kohavi) los produce quien no vende diseño.**

- **Anti-patrones: único punto donde teoría y evidencia convergen.** La crítica teórica ("el diseño
  es instrumento de captura de atención y consentimiento") tiene respaldo experimental duro (F-241)
  y respaldo regulatorio (FTC, CMA, Comisión Europea).

### 2.5 Chequeo de eco de cita — seis cadenas que colapsan en una sola fuente (o en ninguna)

Esto es un hallazgo en sí mismo y debe sobrevivir a todas las iteraciones:

1. **"+32% de crecimiento / +56% de retorno al accionista"** — decenas de altavoces (Fast Company,
   Wallpaper*, AMA, blogs de agencia) → **todos citan McKinsey (2018)**, un único reporte sin
   significancia estadística publicada, sin referencias y sin análisis de sesgo de muestreo (F-266; crítica metodológica en F-273).
   Es **una** pieza de evidencia con ~30 megáfonos.

2. **"$1 invertido en UX devuelve $100"** — la cadena termina en un reporte de Forrester (2016)
   **tras un muro de pago de ~US$1.495**, que prácticamente ningún citante ha leído (F-268). Hay
   indicios fuertes de **conflación de tres claims distintos**, incluida la **curva de costo de
   cambio de Boehm** (corregir un error tarde cuesta ~100x) — que **no es un ROI de inversión en UX
   en absoluto**. El "100x de UX" es, con alta probabilidad, un error de transcripción de una regla
   de ingeniería de software.

3. **"47% más rápido con design system"** → Sparkbox (2022), N=8 (F-269). Una fuente, muchos
   megáfonos.

4. **"671% de ROI de design systems según Forrester"** → **no existe estudio primario rastreable**
   (F-327). Lo que sí existe es un Forrester TEI **comisionado y pagado por InVision** con 475% de
   ROI sobre una organización compuesta de 4 entrevistas (F-328). Registrado explícitamente como 🔴 E
   para que no vuelva a entrar al proyecto por otra vía.

5. **"135% de ROI de un design system"** *(detectada en la iteración 2)* — la cifra que reemplazó al
   671% en la circulación de 2026 **no es un resultado medido: es una calculadora**. Sale de un
   artículo de Smashing Magazine (2022 — F-397) que *modela* US$646.000 invertidos → US$1.517.400 de
   ahorro estimado a 5 años. Y los insumos del modelo son a su vez cifras autorreportadas por la
   industria (Klüver 2019, Ray 2018, Slack 2019). **Es un modelo alimentado con ecos.** Mismo defecto
   estructural que el +35,26% de Baymard (F-311): nadie ejecutó y midió.
   ⚠️ *Corregido en la iteración 3:* el patrón no es que la industria **cambie** de cifra — es que
   **no cambia nada**. El 135% no reemplazó al 671%: los dos siguen circulando, cada uno en su
   nicho, junto al McKinsey de 2018 y al "$1 → $100" de Forrester. Ver §11.5 y H22 reformulada.

6. **"4,3 min de verificación por sugerencia para seniors vs. 1,2 para juniors"** *(detectada en la
   iteración 3 — **y la primera cadena que estaba dentro de este node**)*. Es la cifra ancla del
   **impuesto de verificación** que la iteración 2 adoptó como el mecanismo que reconciliaba la
   divergencia ⚔️ de productividad con IA. Rastreo: la frase se repite casi palabra por palabra en
   Sonar, Faros AI, Augment Code, Entrepreneur y mariothomas.com, y el punto más profundo alcanzable
   es un artículo de **DZone** (F-404) que dice literalmente *"in a recent study of 250 developers
   across five organizations…"* **sin nombrar autor, institución ni enlazar el estudio**. No existe
   paper, preprint ni informe con ese N y esas cifras. El preprint que el node citaba como mecanismo
   (F-388) es de **autor único** y es **síntesis de cifras de terceros, no experimento propio**.
   ⭐ *La regla que sale de aquí (C20) es la más incómoda del node:* **el chequeo de eco de cita hay
   que aplicarlo también hacia adentro, y con más fuerza cuanto más satisfactorio sea el hallazgo.**
   La cifra entró sin resistencia porque *resolvía* una tensión que el node arrastraba desde la
   iteración 1 — exactamente la condición en que baja la guardia.

*Nota simétrica de honestidad: el dato de Kohavi también se repite mucho y proviene esencialmente de
una organización (Microsoft ExP), aunque las cifras análogas de Google/Bing/Netflix/Airbnb vienen de
reportes separados.*

### 2.6 🌉 Puente de evidencia con nodes vecinos y fuentes de rigor A/B no citadas (iteración 5c, 2026-10-02)

*Añadido para trazar con fuentes de rigor A/B afirmaciones que el node sostenía con material C/D/E, y para integrar los huérfanos de cita del propio dominio. Cada fuente se cita **por la función que cumple**, no como decoración; se leyeron las fichas del ledger, no los textos completos.*

**¿Cambia el diseño la conducta a escala? (refuerza C1, C2 y C14)**

- Corregido el sesgo de publicación, el efecto promedio del nudge se debilita (F-16, F-17, F-18, 🟢A); los megastudies son el antídoto metodológico (F-20, 🟢A) y a escala administrativa el efecto cae de ~8,7 pp en la literatura académica a ~1,4 pp (*voltage drop*, F-21, 🟢A): **es la misma lógica de C2** (promesa de acumulación, no de transformación) medida en otro campo.

- El giro de lo individual a lo estructural (*i-frame* vs. *s-frame*, F-19, 🟢A) respalda argumentar el diseño por mecanismo de producto/sistema (C1).

**Tamaño del sector, empleo y evidencia de servicio (no confundir tamaño con efecto)**

- El diseño aporta £97,4 mil M de GVA directo en el Reino Unido (F-263, 🔵B): mide **tamaño**, no efecto causal. Las proyecciones ocupacionales de F-308/F-309 se apoyan en el marco metodológico de F-310 (🔵B).

- Menos de la mitad de los estudios de codiseño de servicios de salud evalúa outcomes (F-252, 🟢A): el diseño de servicio es el subcampo con menos evidencia de efecto (cf. H18).

### 2.7 🔁 Búsqueda de evidencia A/B nueva (iteración 5d, 2026-10-02)

- **Diseño y desempeño de la firma (corrobora §2.1).** Cada subtipo de patente de diseño tiene un efecto positivo y significativo sobre el ROA en 8.671 observaciones empresa-año de firmas chinas (F-514, 🟢A): otra medida y otro país con la misma conclusión que F-237/F-238 —**asociación, no causalidad**.

### 2.8 🔁 Iteración 5e (2026-10-03) — lectura nueva de literatura A/B y una corrección

**Design thinking e innovación.** La revisión sistemática de 164 artículos describe contexto, proceso y resultados del design thinking (F-524, 🟢A). Un metaanálisis de 62 estudios halla un **vínculo fuerte** entre innovación y desempeño con contingencias (F-525, 🟢A): **en tensión de magnitud** con la elasticidad ≈0,05 de F-430, aunque miden constructos distintos (innovación en general vs. I+D); la tesis "real, pequeño y mediado" de la mitad de innovación debe leerse **como tesis sobre I+D, no sobre toda la innovación**.

## 4. 📈 Pista de negocio (marketer)

### 4.3 ROI del diseño: el eslabón más débil

| Cifra | Metodología real | Veredicto |
|---|---|---|
| McKinsey +32 pp / +56 pp (F-266) | 300 empresas, correlacional, **sin significancia publicada, sin citas, sin análisis de sesgo de muestreo**; 8 años sin replicar | 🔴 No usar como afirmación fuerza |
| "671% ROI de Forrester" (F-327) | **No existe estudio primario rastreable** | 🔴 Eco de cita puro |
| DMI Design Value Index +211% (F-267) | Selección **retrospectiva** de empresas ya reconocidas como design-centric | 🔴 Look-ahead bias + sesgo de supervivencia |
| Sparkbox −47% (F-269) | N=8, misma agencia, efecto de orden no controlado | 🟡 Honesta pero no generalizable |
| Baymard +35,26% de conversión (F-311) | **Potencial modelado, no lift medido** — nadie ejecutó las 32 mejoras y midió | 🟡 Se cita como si fuera resultado observado |
⭐ **No se encontró ni un solo caso donde una empresa pública atribuya un lift de conversión a un
rediseño en un documento auditado (10-K/10-Q). Esa ausencia es en sí un hallazgo.**

## 5. ⚖️ Síntesis: escala de madurez de evidencia

Esta tabla es el **entregable operativo** del node. Cada iteración la actualiza.

| Tendencia | Estado | Base |
|---|---|---|
| **Capacidad de diseño ↔ desempeño de firma** | 🟢 Documentado (asociación, no causalidad) | F-237, F-238 |
| **La mayoría de rediseños no mueve la métrica** | 🟢 Documentado (causal, A/B a escala) | F-262 |
| **ROI del diseño 100:1 / MDI +32%/+56% / 671% / 135%** | 🔴 Hype (eco de cita — 5 cadenas) | F-266, F-268, F-327, **F-397** |
| **El corpus hispanohablante de tendencias cita evidencia local** | 🔴 **Refutado** *(iter. 3)* — 13/13 cifras atribuidas son de emisores anglosajones interesados; 15/20 piezas no citan **ninguna** fuente | **F-408, F-409, F-410, F-411**, F-418 |
| **"Gartner dice que el 60% de las tareas de diseño…"** | 🔴 Hype — **autoridad prestada**: no existe reporte de Gartner con esas cifras | **F-408 vs. F-418** |

#### 💡 Dominio de innovación *(abierto en la iteración 4)*

| Tendencia / afirmación | Estado | Base |
|---|---|---|
| **I+D → productividad de la firma** | 🟢 Documentado (asociación, efecto pequeño: elasticidad ≈0,05, retorno ≈16%) | **F-430** |
| **Predictores de éxito de nuevos productos** | 🟢 Documentado (meta-análisis, 24 predictores) | **F-433** |
| **La tasa real de fracaso de productos nuevos es 25-49%, no 80-95%** | 🟢 Documentado (19 estudios + 83.719 SKU reales) | **F-431, F-432** |
| **Ambidestreza organizacional → desempeño** | 🟡 Parcial — mediado/moderado, igual que el design thinking | **F-434** |
| **Open innovation → desempeño (20 años después)** | 🟡 Parcial — sesgo de publicación admitido por su propio autor | **F-435** |
| **Curva en S de difusión (Rogers)** | 🟡 Parcial — sostiene en agregados, falla del lado de la oferta | *(iter. 4)* |
| **Teoría de la innovación disruptiva (Christensen)** | 🔴 Refutada en su propia prueba (9% de 77 casos cumple los 4 elementos) ⚠️ venue no arbitrado | **F-436**, F-437 |
| **"70-20-10" / "2,4x" de McKinsey / "Diez Tipos" / Stage-Gate 63-78%** | 🔴 Hype (eco de cita — 4 cadenas nuevas) | **F-438, F-439, F-440, F-445** |
| **Forbes "Innovation Premium" predice retorno** | 🔴 **Refutado por el propio emisor en su metodología** — y se sigue citando igual | **F-453** |
| **"90% de los innovation labs fracasa" / "80-95% de los productos fracasa"** | 🔴 **Huérfano de cita — sin ninguna fuente primaria localizable** (defecto peor que el eco) | **F-444** |

### Convergencias entre las tres pistas

1. **La retórica de la industria del diseño no resiste a sus propias fuentes.** La pista empírica
   desarma el ROI por metodología; la de negocio lo desarma por trazabilidad (no hay estudio
   primario); la social muestra que el discurso lo sostienen actores con incentivo comercial. **Tres
   caminos independientes, misma conclusión.**

2. **El valor defendible del diseño es el mecanismo, no el multiplicador.** Reducir fricción, error,
   retrabajo y riesgo regulatorio — todo ello medible y auditable — resiste; los multiplicadores no.

3. **La IA cambió el trabajo del diseño antes que su evidencia.** Las tres pistas coinciden en que
   la adopción va muy por delante de la validación: el gremio ya trabaja con IA (89% dice ser más
   rápido), el mercado ya la valoriza (o la castiga), y la literatura todavía no puede decir si
   funciona.

## 6. 🧪 Tablero de hipótesis vivas

**Este es el corazón iterativo del node.** Cada corrida debe intentar mover al menos una fila.
Estados: `abierta` · `respaldada` · `refutada` · `parcial` · `cerrada sin veredicto` (no se puede falsar con recursos al alcance; se retira del tablero activo y se reabre solo si aparece la prueba que pide su última columna; añadido el 2026-12-11).

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H1** | Un índice de empresas "design-centric" definido **ex ante** tendrá exceso de retorno sobre el S&P **indistinguible de cero** (el +211% del DVI es look-ahead bias + supervivencia) | ⬆️ `parcial` *(iter. 10, 2026-12-11)* — **el +211% no se sostiene, pero el efecto tampoco es cero.** Nadie replicó el índice con criterios fijados de antemano y el índice no tiene edición nueva (F-267). La mejor prueba disponible elige a las empresas antes de medir: un estudio de eventos con 264 premios de diseño (1998-2011) halla un alza bursátil pequeña y significativa, de alrededor de 1% en dos días, mayor en empresas chicas (F-1301). Eso respalda la mitad "el +211% es un artefacto de selección" y contradice la mitad "indistinguible de cero" | Replicación prospectiva del DVI con criterios congelados en t₀ |
| **H2** | El reporte de Forrester (2016) **no contiene** la afirmación "$1 → $100" en la forma en que circula | `cerrada sin veredicto` *(iter. 10, 2026-12-11)* — solo la lectura del reporte de pago la resuelve, y el proyecto no lo va a comprar. Lo único nuevo apunta a favor de la hipótesis sin probarla: un documento técnico de un proveedor atribuye el "$1 → $100" a otro reporte de Forrester, de 2013, y no al de 2016 (F-1305); de este último solo es rastreable la cifra de 400% de conversión (F-536). La cifra sigue sin uso en el proyecto (F-268) | Compra y lectura del reporte (~US$1.495) |

### Hipótesis abiertas en la iteración 2

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H20** | **La conducta es local, el discurso es importado**: LatAm/España **generan evidencia y decisiones propias** pero **consumen el marco interpretativo traducido del inglés** — se re-emite el 89% de Figma sin el descuento por interés del emisor que la propia fuente exige. Predicción: **>70%** de las cifras citadas en piezas hispanohablantes de tendencias 2026 serán de emisores anglosajones con interés comercial | ⬆️ **`respaldada`** *(iter. 3)* — **auditoría sistemática: 13/13 cifras atribuidas (100%) provienen de emisores anglosajones con interés comercial directo** (Gartner, Forrester, Baymard, Google, Designer Fund, Adobe, Canva, Pinterest). **Cero** de las ~20 piezas citó un estudio con muestra propia en español o portugués. La predicción de >70% quedó corta. ⚠️ Muestra de conveniencia (N≈20), válida para el corpus auditado, no generalizable sin sesgo de indexación | Repetir la auditoría con muestreo sistemático y N mayor. Se refutaría si una réplica encuentra <70%. ⚔️ **Iter. 5g (adversarial):** se buscó un estudio con muestra propia hispanohablante y no apareció ninguno; el hallazgo más cercano, *State of the Designer 2026*, es de Figma (emisor anglosajón con interés comercial) y encuestó a 906 diseñadores en siete idiomas, con LatAm como una región más. **La hipótesis resistió la prueba, pero la prueba fue una búsqueda por resúmenes, no una réplica con muestreo.** 🔁 **Iter. 5h (2026-10-03): la réplica sistemática no pudo hacerse** — ver el protocolo y el motivo en la fila 5h de la bitácora; solo hay una observación parcial de eco translingüe (F-528, 🟠D) |
| **H22** | **El ROI del diseño se cita por rotación, no por evidencia**: cuando una cifra estrella se desmonta públicamente, la industria **la sustituye por otra** en vez de dejar de citar cifras (671% → 135%) | ⬇️ **`refutada`** *(iter. 5i, 2026-10-03; antes 🔄 Reformulada)* — **la predicción literal no se cumplió**, y eso es una refutación: 'Reformulada' no es un estado del tablero y dejaba la fila fuera de la cuenta. La versión reformulada ("la industria no corrige: acumula") sigue viva como **H35** y como regla C17. Evidencia de la iter. 3, sin cambios: **la predicción literal no se cumplió, y lo que se encontró es peor.** No apareció una cifra nueva: **las cinco ya desmontadas siguen todas vivas y circulando en paralelo**, cada una en su nicho — "$1→$100" descrito en 2026 como "el benchmark estándar" (F-423), McKinsey 2018 (y en un caso **mal fechado como "McKinsey 2026"**), DVI con sus dos cifras históricas conflacionadas (228% y 211%, sin edición nueva desde 2016), y el 135% de la calculadora de 2022 vendido como método vigente (F-425). **Ningún divulgador retiró ninguna cifra tras ser cuestionada.** ⚠️ La rotación 671%→135% fue un evento de *años*: cuatro días entre corridas no dan margen para observarla | **Reformulación para la iter. 4:** el enunciado correcto no es "la industria rota la cifra" sino "**la industria no corrige: acumula**". Se falsa comparando **semestre a semestre** (no corrida a corrida) si alguna cifra desmontada pierde circulación medible |

### Hipótesis abiertas en la iteración 3

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H23** | **Autoridad prestada**: en el contenido de tendencias de diseño, una fracción no trivial de las cifras atribuidas a una autoridad nombrada (Gartner, Forrester, NN/g) **no existe en ningún reporte rastreable de ese emisor**. No es sesgo del emisor: es atribución fabricada o mal transcrita | ⬆️ **`parcial`** *(iter. 5i, 2026-10-03)* — se ejecutó la prueba de la fila con una muestra de 9 cifras atribuidas a Gartner, Forrester, NN/g o IDF en listas de estadísticas UX 2026 (F-535). De las 6 rastreables, **4 no existen como se citan** (Gartner 68%; Gartner '>80% personalización', cuyo análogo real es 30% de apps nuevas; NN/g '+200%'; IDF '+83%', que en realidad es de NN/g, F-534) y **2 sí** (Gartner 40% agentes, F-533; Forrester 400%, F-536). La tasa de no rastreables (4/6) **no es marginal**: la hipótesis resiste. No pasa a `respaldada` porque N es chico y la muestra no es aleatoria (listas de estadísticas, el peor caso). El modo dominante no es la invención pura: es **mala transcripción y mala atribución** de cifras que sí existen en otro emisor o con otro alcance | Tomar N cifras atribuidas a autoridades nombradas e intentar rastrear cada una hasta el reporte primario. Se refuta si la tasa de no-rastreables es marginal |
| **H24** | **El hallazgo satisfactorio no se audita**: los errores de este node se concentrarán en los hallazgos que **resuelven** una tensión que el node ya arrastraba, no en los que la contradicen. Un mecanismo que reconcilia una divergencia entra con menos escrutinio que una cifra que la agrava | ⬆️ `parcial` *(iter. 10, 2026-12-11)* — **la predicción literal falló, pero el sesgo de fondo se confirma con otra forma.** Nació del error de la iter. 2 (el impuesto de verificación, F-404, se adoptó sin rastrear porque cerraba una divergencia). Conteo de lo que se cayó después: solo uno de esos errores era reconciliador; **cuatro confirmaban la tesis escéptica del nodo**: la idea de que las cifras de fracaso suelen no tener fuente (generalizada desde F-444; H27 refutada), el caso de Credicorp que no reportaría su meta (F-460, H30 refutada), la guía de margen de Figma mal transcrita (F-526) y el mecanismo de disrupción de H13 (F-527); uno la contradecía (el desmentido de MercadoLibre). Los errores no se reparten por igual: se concentran en lo que **le gusta al nodo**, reconcilie o agrave. Corrección de la hipótesis: el hallazgo satisfactorio no es el reconciliador, es el que confirma la tesis del nodo | Revisar, en cada iteración, si los hallazgos que se cayeron eran mayoritariamente reconciliadores. Se refuta si los errores se distribuyen por igual entre hallazgos que confirman y que contradicen |
| **H25** | **El corpus hispanohablante de tendencias no cita nada**: más del 70% de las piezas en español/portugués sobre tendencias de diseño **no cita ninguna fuente verificable** — ni local ni anglosajona. El problema no es solo importar el marco: es la ausencia total de aparato de evidencia | ⬆️ **`respaldada`** *(iter. 5f, 2026-10-03; mismo criterio aplicado a H20)* — la predicción (>70%) se cumplió en la auditoría de la iter. 3 con **15/20 (75%)**; **muestra de conveniencia**, válida para el corpus auditado y no generalizable sin una réplica sistemática. Detalle de lo observado: la mayoría afirma tendencias ("el minimalismo sigue ganando fuerza", "la tipografía audaz rompe normas") **sin ninguna cita**. Es distinto en naturaleza de H20 (que describe *qué* se cita cuando se cita) y probablemente más determinante del nivel de la conversación regional | Muestreo sistemático con N mayor. Se refuta si una réplica encuentra que la mayoría de las piezas sí ancla sus afirmaciones |

### Hipótesis abiertas desde la iteración 4

| # | Hipótesis | Estado | Cómo se falsa |
|---|---|---|---|
| **H27** | **El huérfano de cita es el modo dominante de las cifras de *fracaso***, así como el eco de cita lo es de las cifras de *éxito*. Predicción: las cifras que justifican **invertir** en una disciplina colapsan en una fuente única mala pero rastreable; las que justifican **desconfiar** de ella no colapsan en ninguna | ⬇️ **`refutada`** *(iter. 5i, 2026-10-03)* — se aplicó el criterio de la fila a una muestra nueva de 5 cifras de fracaso muy citadas del mismo dominio (innovación y transformación). **Las 5 llegan a un documento identificable**: '70% del cambio fracasa' → Beer & Nohria 2000, sin datos (F-540); '85% de los proyectos de IA' → predicción de Gartner mal transcrita (F-538); '90% de las startups' → premisa del Startup Genome Report (F-541); '<30% de las transformaciones' → encuesta de McKinsey (F-537); '95% de los pilotos de IA generativa' → MIT NANDA (F-539). Tasa de trazabilidad 5/5, la misma que la familia de éxito (5/5): **se cumple la condición de refutación**. Sumando los 3 huérfanos de F-444, el huérfano es **3 de 8 (38%), no el modo dominante**. Lo que sí se observa es que las cifras de fracaso **colapsan en una fuente única mala igual que las de éxito**: el eco de cita no distingue el signo. ⚠️ Muestra elegida por notoriedad, no aleatoria. Con otro criterio de lectura (sumar la muestra original y exigir tasas iguales) quedaría `parcial`; se elige `refutada` porque la muestra nueva es la prueba que la fila pedía y empata | Tomar N cifras de fracaso y N de éxito del mismo dominio e intentar rastrear cada una. Se refuta si ambas familias tienen la misma tasa de trazabilidad |
| **H35** | **El campo no corrige: acumula** *(reformulación de H22, abierta en la iter. 5i)*. Una cifra de ROI de diseño desmontada públicamente **no pierde circulación medible** de un semestre al siguiente: sigue apareciendo en piezas nuevas con la misma atribución | `abierta` *(iter. 5i)* — respaldo de origen en la iter. 3 (las cinco cifras desmontadas siguen vivas, F-423, F-425); C17 ya la usa como regla. Falta la medición semestral que la vuelva falsable | Contar apariciones nuevas de "$1→$100", "DVI 211%/228%" y "135%" en piezas publicadas en 2026-S1 vs. 2026-S2 con la misma consulta. **Se refuta si alguna cifra desmontada cae >50% en circulación** |

## 7. 🧭 Criterio e intuición acumulada

Reglas de decisión destiladas de la evidencia. **Se usan sin volver a consultar las fuentes.**
Una regla solo asciende aquí cuando sobrevivió al menos a una búsqueda adversarial explícita.

**Sobre cómo argumentar el valor del diseño**

- **C1 — Argumentar por mecanismo, nunca por multiplicador.** "Este cambio reduce N pasos, M errores
  y X horas de retrabajo" resiste a un CFO. "El diseño devuelve 100x" no sobrevive a la primera
  pregunta por la metodología. Cualquier deck que use McKinsey +32%/+56%, el "$1 → $100" o el "671%"
  como afirmación fuerza está construido sobre arena y **es vulnerable en la sala**.
  *Base de evidencia (iter. 5, trazabilidad):* F-266, F-268, F-327, F-397.

- **C2 — Prometer acumulación, no transformación.** La distribución real de efectos del diseño es de
  cola larga con moda cero: ~2/3 de los cambios bien diseñados **no** mueven su métrica objetivo. La
  promesa honesta y defendible es *iterar y medir*, no *rediseñar y despegar*.
  *Base de evidencia (iter. 5, trazabilidad):* F-262.

- **C3 — Cuando una cifra sea espectacular, rastrear la fuente primaria antes de usarla.** Las
  cuatro cifras más citadas del valor del diseño colapsan cada una en una única fuente no auditable
  —y una de ellas (671%) en ninguna. La regla operativa: *si no puedo leer el estudio primario, no
  entra a un entregable.*
  *Base de evidencia (iter. 5, trazabilidad):* F-266, F-268, F-327, F-397.

**Sobre cómo leer tendencias**

- **C4 — Descontar por incentivo del emisor, siempre.** Los reportes de tendencias los publican
  quienes venden las herramientas de la tendencia; las encuestas laborales optimistas las publican
  quienes le venden a ese público; el movimiento anti-slop lo lidera quien vende cursos. No los
  descarta — obliga a preguntar **quién gana si creo esto**.
  *Base de evidencia (iter. 5, trazabilidad):* F-295, F-279, F-286.

- **C7 — El hallazgo negativo es un hallazgo.** "No existe ningún caso de rediseño con métricas en
  un documento auditado", "no hay consultora de diseño con crecimiento publicado", "el service design
  no aparece en la conversación": las tres se obtuvieron buscando y no encontrando, y las tres son
  informativas.
  *Base de evidencia (iter. 5, trazabilidad):* F-262.

**Sobre cómo leer la evidencia de una tecnología nueva** *(ascendidas en la iteración 2)*

- **C17 — El campo no corrige: acumula.** *(Reformulada en la iteración 3.)* La iteración 2 creyó que
  cuando una cifra estrella se desmonta, la industria **rota** a otra. Es peor que eso: **no rota,
  suma**. El 671%, el 135%, el McKinsey de 2018 y el "$1→$100" de Forrester siguen los cuatro vivos
  y circulando en paralelo en 2026, cada uno en su nicho, y ninguno de sus divulgadores retiró nada
  tras el cuestionamiento. Consecuencia operativa: **no esperes que una refutación reduzca la
  circulación de una cifra**; la única defensa que funciona es local y previa — **exigir el diseño
  del estudio antes de dejarla entrar**: ¿alguien ejecutó el cambio y midió el resultado, o alguien
  estimó el ahorro?
  *Base de evidencia (iter. 5, trazabilidad):* F-266, F-268, F-327, F-397.

**Sobre cómo se cita la evidencia** *(ascendidas en la iteración 3)*

- **C19 — Antes de descontar al emisor, verificar que el emisor lo haya dicho.** C4 enseña a
  preguntar *quién gana si creo esto*. La iteración 3 encontró un fallo de un orden peor: cifras
  atribuidas a **Gartner que Gartner nunca publicó** — tres en una sola pieza (F-408 vs. F-418).
  Contra el emisor interesado sirve descontar; contra la **autoridad prestada** descontar no alcanza,
  porque no hay nada que descontar. Regla operativa: cuando una cifra viene con el nombre de una
  autoridad pegado y **sin enlace al reporte**, el paso 1 no es evaluarla — es **buscar si existe**.
  Si el emisor citado no la publicó, la cifra no es débil: es inventada.
  ⚠️ *Provisional: ascendida con una sola iteración de respaldo (H23).*

- **C20 — El chequeo de eco de cita se aplica también hacia adentro, y sobre todo cuando el hallazgo
  te conviene.** Este node desmontó cinco cadenas de eco ajenas y luego **adoptó una propia sin
  rastrearla** (el impuesto de verificación, §2.5 n.º 6). No fue descuido: entró sin resistencia
  porque *resolvía* una divergencia que el node arrastraba desde la iteración 1. **La condición de
  riesgo no es el hallazgo espectacular, es el hallazgo que cierra una herida abierta.** Regla:
  cuando un mecanismo reconcilie una contradicción propia, tratarlo con **más** escrutinio que a la
  cifra que vino a reemplazar, no con menos (H24).
  ⚠️ *Provisional: ascendida con una sola iteración de respaldo.*
  *Base de evidencia (iter. 5, trazabilidad):* F-406, F-404, F-407.

**Sobre cómo se fabrica la evidencia en las disciplinas del valor** *(ascendida en la iteración 4)*

- **C22 — Distinguir el eco de cita del huérfano de cita: contra el primero se lee el estudio, contra
  el segundo se exige que exista.** El node desmontó seis cadenas de eco leyendo la fuente única y
  criticando su método. En innovación apareció un defecto distinto y **más resistente**: las tres
  cifras de fracaso del dominio ("90% de los labs", "70-90% del intraemprendimiento *según Harvard*",
  "80-95% de los productos") **no terminan en ninguna fuente** (F-444) — no hay documento defectuoso
  que exhibir, así que no admiten refutación metodológica, solo declaración de inexistencia. Señal de
  alerta operativa: **una cifra atribuida a una institución genérica ("Harvard", "McKinsey") sin
  autor, año ni enlace es un huérfano hasta que se demuestre lo contrario** — y el rastreo debe
  empezar por preguntar *¿existe el documento?* antes que *¿es bueno el método?*
  ⚠️ *Iter. 5i: H27 quedó refutada.* En una muestra nueva, las cifras de fracaso más citadas **sí**
  terminan en un documento (malo). La regla de procedimiento sigue en pie (primero preguntar si el
  documento existe y después si su método es bueno), pero ya no vale la idea de que el fracaso tiende
  al huérfano y el éxito al eco: ambos tienden al eco (F-537 a F-541).
  ⚠️ *Nota que impide leer esto como un ataque a la disciplina:* en innovación el huérfano **convive
  con la evidencia peer-reviewed que lo desmiente** (F-431, F-432) y aun así gana la circulación.
  El defecto no está en la investigación: está en **el canal por el que la industria consume
  evidencia** (H27).
  ⚠️ *Provisional: ascendida con una sola iteración de respaldo.*

## 11. 🔁 Iteración 3 (2026-08-02) — la iteración en que el node se auditó a sí mismo

Corrida de `/trinidad` con el mismo mandato de **confrontar antes que buscar novedad**. Las tres
pistas se mantienen separadas. La corrida terminó siendo, sobre todo, un ejercicio de honestidad
hacia adentro: el mejor hallazgo de la iteración anterior no sobrevivió a la regla que el propio
node aplica a los demás.

**Resumen de la corrida en una frase por pista:**

- 🔬 **Empírica**: el mecanismo que la iteración 2 celebró **no tiene fuente** — y las dos ausencias
  que el node arrastra (longitudinal de generative UI, replicación de design systems) llegaron a su
  tercera confirmación consecutiva.

- 📱 **Social**: la sospecha sobre el corpus hispanohablante era correcta y **se quedó corta** — no
  solo cita lo anglosajón interesado, cita autoridades que no dijeron lo que se les atribuye.

- 📈 **Negocio**: el ROI del diseño **no rota, acumula** — las cinco cifras desmontadas siguen vivas
  en paralelo, ninguna retirada; y H13 llega a su fecha de vencimiento con la condición más limpia
  que ha tenido.

### 11.5 📱 La auditoría hispanohablante: H20 al 100%, y algo peor que el sesgo del emisor

La iteración 2 dejó H20 como su hipótesis más prometedora: *la conducta es local, el marco es
importado*, con la predicción de que **>70%** de las cifras citadas en piezas hispanohablantes de
tendencias 2026 vendrían de emisores anglosajones con interés comercial.

**Auditoría de ~20 piezas en español y portugués. Resultado: 13/13 cifras con atribución (100%)
provienen de emisores anglosajones con interés comercial directo** — Gartner, Forrester, Baymard,
Google, Designer Fund, Adobe, Canva, Pinterest. **Cero** piezas citaron un estudio, encuesta o dato
con muestra propia en español o portugués. **H20 pasa a `respaldada`, con la predicción superada.**

| Cifra citada | Emisor atribuido | Interés comercial | Nota |
|---|---|---|---|
| "+60% de tareas de diseño con IA para 2026" | Gartner | vende investigación | ⚠️ **no rastreable** (F-418) |
| "+80% de productos con IA generativa en la capa de interfaz" | Gartner | ídem | ⚠️ **no rastreable** |
| "68% de empresas con design systems asistidos por IA" | Gartner | ídem | ⚠️ **no rastreable** |
| "$1 en UX devuelve $100" | Forrester | reporte tras paywall | ya desmontada en iter. 1 (F-268) |
| "~70% de abandono de carrito por usabilidad" | Baymard | vende informes por suscripción | — |
| Adopción de IA 54% (2025) → 91% (2026) | Designer Fund (VC) | tesis de inversión | F-410 |
| Claude 78% vs. ChatGPT 65% entre diseñadores | Designer Fund | ídem | F-410 |
| "Cansancio de la perfección IA" como tendencia | Pinterest, Canva, Adobe | venden generación con IA | F-411 |
| "+30% de búsquedas de texturas realistas" | Canva | sobre su propia base | no auditable |
⭐ **Y el hallazgo que no estaba en la hipótesis: tres de esas cifras se atribuyen a un Gartner que
nunca las publicó.** La búsqueda del reporte primario (F-418) encontró predicciones reales de
Gartner con "60%", pero sobre **temas distintos** (abandono de proyectos de IA, equipos de
ingeniería más pequeños, adopción de agentes) — **ninguna sobre tareas de diseño**. Esto es un fallo
de un orden peor que el sesgo del emisor: contra el emisor interesado sirve descontar (C4); contra
la **autoridad prestada** descontar no alcanza, porque no hay nada que descontar. De ahí salen
**C19** y **H23**.

⚠️ **Matiz honesto que corrige el titular hacia abajo.** De las ~20 piezas, **solo 5 anclan sus
afirmaciones a alguna cifra con fuente nombrada**. Las otras **15 (75%) no citan absolutamente
nada** — ni bueno ni malo: afirman tendencias ("el minimalismo sigue ganando fuerza", "la tipografía
audaz rompe normas") sin ningún aparato de evidencia. **El problema del corpus regional no es solo
importar el marco: es que tres cuartas partes no fingen siquiera tener una fuente.** De ahí sale
**H25**, que probablemente determina más el nivel de la conversación regional que H20 misma.

### 11.9 📈 El ROI del diseño no rota: acumula. Y H15 recibe su primer contraejemplo

**H22 predecía que esta iteración encontraría una cifra nueva ocupando el lugar del "ROI del
diseño". No la encontró — y lo que encontró es peor.** Las cinco cifras ya desmontadas **siguen
todas vivas, circulando en paralelo**, cada una en su nicho de contenido, sin corrección alguna:

- **"$1 → $100" de Forrester (2016, tras paywall)**: descrito textualmente en 2026 como **"el
  benchmark estándar para justificar presupuestos de diseño"** (F-423).

- **Nueva capa de conflación**: el "83% de aumento de conversión por 10% de inversión en UX"
  atribuido a Nielsen y el "$1 ahorra $10 en desarrollo y $100 en mantenimiento" atribuido a
  Clare-Marie Karat — **ambas de origen anterior al año 2000**, recirculando sin fecha en contenido
  de 2026 (F-424). **Confirma la sospecha de la iteración 1**: el "100x de UX" conflaciona una regla
  de ingeniería de software con un ROI de inversión en diseño.

- **McKinsey +32/+56 pp (2018)**: sigue siendo la cifra, y en al menos un caso aparece **mal fechada
  como "McKinsey 2026"** — la cadena de eco no se corrige, **empeora en precisión**.

- **DMI Design Value Index**: circulan **228% y 211% mezclados como si fueran el mismo estudio**
  (son ediciones distintas, 2013 y 2016); **no existe edición posterior a 2016**. Diez años citando
  un índice que dejó de publicarse.

- **135% de design systems**: la calculadora de 2022 (F-397) sigue siendo la cifra que un vendor usa
  para "medir el ROI de un design system en 2026" (F-425).

⭐ **Ningún divulgador retiró ninguna cifra tras el cuestionamiento.** Eso reformula H22 y corrige
**C17**: la hipótesis de la *rotación* era demasiado generosa con el campo — suponía que responde a
la refutación cambiando de argumento. **No responde en absoluto: acumula.** (Nota metodológica
honesta: la rotación 671%→135% fue un evento de *años*; cuatro días entre corridas no dan margen
temporal para observar una nueva. La reformulación propone medir **semestre a semestre**.)

**H15 pasa a `parcial` con su primer contraejemplo en tres iteraciones**: **R/GA reporta +30% H2'25
vs. H1'25 y +25% YoY en Q1 2026** (F-422) — el único crecimiento de doble dígito hallado en el
universo de consultoras/agencias de diseño desde que existe el node. ⚠️ Con tres descuentos que lo
dejan **dentro de la cláusula de escape que la propia hipótesis preveía**: es autorreportado (empresa
privada, sin filing auditable), R/GA **nunca fue consultora de diseño puro** (agencia
digital/publicitaria con práctica de diseño), y la propia nota enmarca el giro como **pivote a IA y
consolidación**, no como recuperación del modelo. La predicción central sigue sin refutarse: **tras
tres iteraciones no ha aparecido ninguna consultora de diseño pura con crecimiento auditado**.

**H14 sigue `abierta`, con la evidencia adversarial más fuerte de la corrida.** La ronda de Lovable a
$13,2B **seguía sin cerrar** al 2-ago-2026 (F-426); el ARR autorreportado subió de ~$400M a ~$500M
con 146 empleados. Pero lo más informativo es una **conducta, no una cifra**: preguntada de forma
directa, **Lovable se negó a compartir su tasa de churn y su split mensual/anual** (F-427). No es que
el dato no exista — la empresa decidió no publicarlo. Barclays estima **tráfico −40% desde el pico** y
una valuación implícita de **$1,8B**, entre 3x y 7x por debajo de la narrativa de ronda. La compañía
sostiene NDR >100%, y un analista independiente señala la falla que el node ya anticipó: **NDR >100%
es compatible con churn masivo si los que quedan gastan mucho más.**

## 12. 💡 Iteración 4 (2026-08-02) — apertura del dominio de innovación

Primera corrida sobre la **mitad nueva** del node (§0). Mandato distinto al de las iteraciones 2 y 3:
no confrontar hipótesis existentes, sino **probar si la tesis central del node —construida entera
con evidencia de diseño— se transfiere a un segundo dominio**. Es la prueba más exigente que el node
ha enfrentado, porque si no se transfiere, lo que hay en §1-§11 no es un hallazgo sobre cómo se
fabrica la evidencia en las disciplinas del valor: es un hallazgo sobre el diseño y nada más.

**Resumen de la corrida en una frase por pista:**

- 🔬 **Empírica**: la tesis se transfiere **y se agrava** — en innovación las cifras estrella no
  colapsan en una fuente opaca, **no llegan a ninguna fuente**.

- 📱 **Social**: **no hay crisis gemela** — la del diseño es personal y aguda, la de innovación es
  institucional y crónica, y lleva siete años sin picos.

- 📈 **Negocio**: la crisis **sí se replica, pero le ocurre a otro actor** — no a las consultoras
  (que sobrevivieron fusionándose), sino a la **función interna**: labs y venture corporativo.

⭐ **Veredicto de transferencia: la tesis del node sobrevive el cambio de dominio, con una excepción
que la mejora.** El valor es real, pequeño y mediado en los dos campos; el multiplicador es falso en
los dos; la evidencia la produce quien la vende en los dos. Lo que **no** se transfiere es la
debilidad probatoria: **en un punto decisivo, innovación tiene mejor evidencia que diseño.**

### 12.1 🔬 El mecanismo se transfiere: real, pequeño y mediado

| Afirmación | Nivel | Base |
|---|---|---|
| I+D → productividad de la firma | 🟢 Documentado | **F-430** — meta-regresión peer-reviewed sobre **1.253 estimaciones de 65 estudios**: elasticidad ≈ **0,05**, retorno ≈ **16%**. Los autores subrayan que es **menor y más heterogéneo** que lo que reportaban revisiones previas |
| Predictores de éxito de nuevos productos | 🟢 Documentado | **F-433** — meta-análisis de 24 predictores: ventaja del producto, potencial de mercado, ajuste a la necesidad, calidad del predesarrollo, recursos dedicados |
| Ambidestreza organizacional → desempeño | 🟡 Parcial, sobrevendido | **F-434** — positiva pero **fuertemente moderada** por contexto y método; exploración y explotación **por separado** predicen más que la combinación |
| Open innovation → desempeño, 20 años después | 🟡 Parcial | **F-435** — el propio Chesbrough admite que hay "muchos más estudios de éxitos que de fracasos" |
| Curva en S de difusión (Rogers) | 🟡 Parcial | Sostiene en agregados; falla del lado de la oferta (caso Uber); la mayoría de estudios opera 5 de 6 atributos y omite reinvención |
⭐ **El paralelo es casi literal.** F-430 es a innovación lo que F-238 es a diseño: la mejor
evidencia disponible del vínculo disciplina→desempeño, observacional, positiva y **modesta**. Y
F-434 reproduce el hallazgo más fino del node de diseño: igual que el design thinking funciona
**mediado por empoderamiento psicológico** y no como método superior (F-239), la ambidestreza
funciona por sus componentes y no por la síntesis que le da nombre. **En los dos dominios, el
constructo estrella opera por vías distintas de las que su nombre sugiere.**

### 12.2 🔬 La disciplina se autocorrige — algo que el diseño todavía no hizo

Aquí innovación **supera** a diseño, y conviene decirlo sin adornos.

- **El mito del "80-95% de los productos nuevos fracasan" está refutado por los propios datos del
  campo.** F-431 (peer-reviewed, revisión de **19 estudios empíricos 1945-2004**) sitúa la tasa real
  en **30-49%**, y su título nombra el mecanismo del error: *argumentum ad populum* e interés propio.
  F-432 lo confirma con **83.719 SKU reales** (31 categorías, 2002-2009): **25% de fracaso al año 1,
  ~40% a los dos años**. Y el origen del mito no es un paper: se rastrea a un **comentario de aula**
  de Christensen.

- **La teoría canónica del dominio fue probada contra sus propios casos fundacionales.** F-436
  encuestó a 79 expertos sobre los **77 casos** que Christensen usó para construir la teoría de la
  disrupción: solo el **9%** cumple los cuatro elementos a la vez, y solo el **62%** vio caer al
  incumbente. ⚠️ Con un descuento que hay que declarar: **MIT Sloan Management Review no es una
  revista arbitrada**, es de práctica gerencial — la prueba es fuerte en diseño, débil en venue.
  F-437 (este sí peer-reviewed) es la respuesta del propio campo, y **admite** que la literatura
  posterior rara vez confrontó la teoría en sus términos.

- **La literatura seria sobre fracaso no respalda las cifras de fracaso que circulan.** F-441
  (revisión sistemática de 53 artículos) establece "aprender del fracaso" como subcampo, pero **no
  fija ninguna tasa base**. No las contradice: sencillamente no las dice.

⭐ **Comparación incómoda para el node.** En tres iteraciones, la literatura del valor del diseño
**no produjo nada equivalente**: nadie testeó el design thinking contra sus casos de origen, y la
autocrítica más fuerte la firmó Norman sobre sí mismo (F-274). En innovación, la refutación viene de
**terceros y con datos de mercado**. **La disciplina que más se acusa de "teatro" tiene mejores
anticuerpos internos que la que se acusa de estar mal medida.**

### 12.3 🔬📈 El eco de cita se transfiere — y aparece un defecto peor: el huérfano de cita

Las cinco cadenas de eco de §2.5 tienen gemelas exactas en innovación:

| # | Cifra de innovación | Colapsa en | Gemela en diseño |
|---|---|---|---|
| 1 | **"70-20-10" + "el 70% del retorno viene del 10% transformacional"** | Un artículo de HBR de 2012 escrito por **socios de Monitor Group**, sin N ni muestra publicados; **cero réplicas independientes en 12+ años** (F-438) | "$1 → $100" de Forrester (F-268) |
| 2 | **"2,4x mejor desempeño financiero" con ≥5 de 8 "esenciales"** | Un reporte de **McKinsey** con base propietaria (175-183 empresas), correlacional, **sin significancia publicada** (F-439) | McKinsey +32/+56 pp (F-266) — **mismo emisor, mismo artefacto, otra disciplina** |
| 3 | **"Diez Tipos de Innovación" → mejor desempeño** | Framework propietario "validado" por un estudio interno de "2.000+ innovaciones" **nunca publicado** (F-440) | Modelo de madurez de InVision (F-271) |
| 4 | **"24% de éxito ad hoc vs. 63-78% con Stage-Gate"** | Citada **solo por los dos vendedores del método** (F-445) | "47% más rápido" de Sparkbox (F-269) |
| 5 | **Forbes "Innovation Premium"** | **El propio emisor declara en su metodología que el ranking NO correlaciona con el retorno al inversionista** — y se sigue citando igual (F-453) | Design Value Index del DMI (F-267) |
⭐ **La n.º 5 es la demostración más limpia de C17 fuera del diseño.** En el DVI, el sesgo de
look-ahead lo detectó una auditoría externa. Aquí **no hizo falta auditar nada: el emisor lo publicó
él mismo**, y la cifra siguió circulando sin perder un gramo de autoridad. *El campo no corrige:
acumula* — y ahora está probado en dos dominios.

**Y el hallazgo nuevo, que obliga a extender el vocabulario del node: el huérfano de cita.**

Las tres cifras de **fracaso** que sostienen el discurso de la innovación —"el 90% de los innovation
labs fracasa", "el 70-90% del intraemprendimiento fracasa, según Harvard", "el 80-95% de los
productos nuevos fracasa"— **no colapsan en una fuente única mala: no colapsan en ninguna** (F-444).
Circulan atribuidas genéricamente a "Harvard", "McKinsey" o "Capgemini" **sin enlace a documento
alguno**; el "90% de los labs" se rastrea a un supuesto informe de Capgemini con **año inconsistente
entre fuentes secundarias (2016 vs. 2017)** y sin original localizable.

⭐ **Por qué esto es peor que un eco de cita, y por qué merece regla propia (C22).** Una cadena de
eco termina en una fuente identificable: se puede leer, criticar su método y desactivarla —es lo que
el node hizo cinco veces. **Un huérfano de cita no termina en ninguna parte**, así que no admite
refutación metodológica: solo se lo puede declarar inexistente. Y eso lo hace **más resistente**,
porque no hay un documento defectuoso que exhibir. La defensa cambia: contra el eco, *leé el
estudio*; contra el huérfano, **exigí que exista**.

⚠️ *Nota de simetría, para no ser injustos con la disciplina:* el "80-95%" es huérfano **y está
refutado** por F-431 y F-432. Es decir, en innovación el huérfano convive con la evidencia que lo
desmiente, y aun así gana la circulación. Eso no habla mal de la investigación de innovación —
habla mal del canal por el que la industria consume evidencia, que es exactamente la tesis del node.

### 12.5 🔬 Registro teórico/crítico: el gemelo de Escobar y Pater

F-443 (*The Innovation Delusion*, Vinsel & Russell, 2020) sostiene que el *innovation-speak* es una
**ideología que devalúa sistemáticamente el mantenimiento**, que es donde ocurre la mayor parte del
trabajo que sostiene el valor. No aporta evidencia empírica propia y **no es peer-reviewed** (trade
press) — su función es la misma que la de Escobar y Costanza-Chock en §2.4: no probar, sino cambiar
cómo se lee lo demás.

⭐ **Y el paralelo con Pater (F-277) es el más filoso.** Allí: las estrategias anticonsumistas del
diseño son reapropiadas para servir al crecimiento. Aquí: la crítica al "teatro de la innovación" es
reapropiada por **consultoras de innovación que publican su defensa** (F-462). **En los dos dominios,
la crítica interna se convierte en producto.**

### 12.8 Limitaciones de la iteración 4

- ⚠️ **Cuarta iteración consecutiva sin leer un solo texto completo.** 403 en arXiv, ScienceDirect,
  ResearchGate, hbr.org, mckinsey.com, forbes.com, sec.gov y los cuatro sitios en español. Cifras
  clave sostenidas en snippets: la metodología de McKinsey (F-439), el artículo original de
  Nagji & Tuff (F-438), la declaración de no-correlación de Forbes/HOLT (F-453), el texto completo
  de F-434, y los filings de Root y Lemonade. **Revalidar contra EDGAR y contra el documento
  primario antes de publicar cualquiera de estas cifras en un entregable.**

- **Las 21 reglas de §7 siguen sin probarse una por una en innovación.** Esta corrida confirmó C4,
  C5, C6, C7, C15, C17 y C21 en el dominio nuevo, y abrió C22. **Las demás siguen siendo reglas de
  diseño hasta que se verifiquen** (§0, punto 2).

## 13. 🔁 Iteración 5 (2026-10-02) — confrontación de vencimientos

### 13.9 ⚔️ Addendum 5i (2026-10-03) — confrontar hipótesis abiertas con su propio criterio de refutación

*Objetivo declarado: cerrar la brecha de autocorrección (6%, umbral de N5 = 20%). Para no convertir la
meta en sesgo, la regla de la corrida fue: **solo se confrontan hipótesis cuyo criterio de refutación ya
estaba escrito en la fila, y se registra el resultado sea cual sea.** Lectura vía resúmenes de
`WebSearch`; Wiley, Gestión, hubo-home y replicationindex bloqueados por la red.*

- **H22 → `refutada` (corrección contable, no evidencia nueva).** En la iter. 3 la predicción literal
  (la industria *sustituye* la cifra desmontada por otra) no se cumplió y la fila quedó en
  "🔄 Reformulada", un estado fuera del vocabulario del tablero que la sacaba de la cuenta de refutadas.
  Lo correcto es declararla refutada y abrir la reformulación como hipótesis propia: **H35** ("el campo
  no corrige: acumula"), con una prueba semestral que la vuelva falsable.

- **H30 → `refutada`.** El criterio de la fila era "se refuta si la mayoría reporta". En 5 metas
  públicas de innovación, **las 5 reportan**: Credicorp/BCP cada trimestre (8,1% en el 4T25, meta
  10% hacia 2026; F-529), DSM (meta 20%, reportó 21%; F-530), Croda (NPP 35% en 2024; F-531),
  Henkel (F-532, débil) y 3M (F-454). ⚠️ **El caso testigo peruano estaba mal:** F-460 decía que no
  había verificación pública del avance de BCP, y la hay en sus reportes a la SEC. La meta, además,
  figura como 2026 y no como 2025. ⚠️ **Sesgo de la prueba:** la muestra es de empresas que ya se sabía
  que publican la métrica. Una muestra aleatoria de metas anunciadas en prensa podría dar otro
  resultado, y esa sería la forma de reabrirla.

- **H23 → `parcial` (resiste).** Se rastrearon 9 cifras atribuidas a autoridades en listas de
  estadísticas UX 2026 (F-535). De las 6 rastreables, **4 no existen como se citan** y 2 sí
  (F-533, F-536). El hallazgo más útil es el mecanismo: no domina la invención pura sino la
  **mala atribución de cifras reales**. El "+83% de conversión" es de NN/g (F-534) y circula como
  de la IDF; el "80% de productos con personalización IA" mezcla dos predicciones reales de Gartner.
  Refuerza C19 sin ascenderla todavía (N=6).

- **H27 → `refutada`.** El criterio de la fila era "se refuta si ambas familias tienen la misma tasa
  de trazabilidad". En una muestra nueva de 5 cifras de fracaso muy citadas, **las 5 llegan a un
  documento identificable** (F-537 a F-541), igual que las 5 de éxito. El huérfano queda en 3 de 8
  (38%) contando los de F-444: no es el modo dominante. El hallazgo que queda es más incómodo y más
  general: **las cifras de fracaso colapsan en una fuente única mala igual que las de éxito**. El "70%
  del cambio" es Beer & Nohria sin datos (desmontado por Hughes, F-540). El "85% de la IA" es una
  predicción de sesgo de Gartner leída como medición de fracaso (F-538). El "90% de startups" es la
  premisa, no el hallazgo, del Startup Genome Report (F-541). El eco de cita no distingue el signo.
  ⚠️ **Juicio declarado:** la muestra es por notoriedad, no aleatoria. Si se suma la muestra original
  y se exige igualdad estricta de tasas (62% vs. 100%), quedaría `parcial`.

**Saldo:** 3 refutaciones (H22, H30, H27), 1 hipótesis que resiste (H23) y 1 nueva (H35). La
autocorrección del tablero pasa de 1/17 a **4/20 (20%)**, justo en el umbral de N5. **Advertencia
contra leer esto como logro:** una de las refutaciones es contable (H22) y dos dependen de muestras
no aleatorias (H30, H27). El umbral se cruzó con evidencia real pero delgada. Una réplica con muestra
aleatoria de cualquiera de las dos lo devolvería a 16%, y así debe registrarse si ocurre.

## Conexiones

- [[tendencias-diseno-innovacion|Diseño: mapa de dominios y dónde quedó cada sección]] — índice y criterio común del diseño: alcance, mapa de dominios, bitácora de iteraciones y dónde quedó cada sección.
- [[ia-trabajo-diseno|La IA y el trabajo del diseño: qué pasa con el empleo, la productividad y el gremio]] — nodo hermano de la misma partición.
- [[interfaces-decision-usuario|Interfaces e IA: qué ayuda al usuario a decidir mejor y qué solo le gusta]] — nodo hermano de la misma partición.
- [[mercado-diseno-innovacion|Empresas de diseño e innovación: quién crece, quién cierra y qué publica]] — nodo hermano de la misma partición.
- [[diseno-producto-digital|Diseño de producto digital: qué cambios suben la conversión y la retención]] — las iteraciones 2, 3 y 5 que confrontan estas hipótesis salieron de allí; allí queda la evidencia de conversión y retención.
- [[behavioral-design-estado-disciplina|Behavioral design: estado de la disciplina y del mercado]] —
  node hermano y precedente metodológico directo: allí la crisis del nudge por sesgo de publicación,
  aquí la crisis del ROI del diseño por eco de cita. **El mismo patrón en dos disciplinas vecinas:
  una industria que sobrevendió su efecto promedio y ahora se defiende mejor por mecanismo que por
  multiplicador.**
- [[proyecto-back-to-basics-ffvv-vida|Proyecto Back to Basics — FFVV Vida Individual]] — C1 y C2
  (argumentar por mecanismo, prometer acumulación) aplican a cómo se sustenta el valor del rediseño
  de la experiencia de venta ante el VP.
  ⬆️ *Iteración 2*: **C16 cambia cómo debería diseñarse el Plan Piloto de validación**. Si el
  impuesto de verificación es real (F-388), un piloto que promedie perfiles y niveles de madurez
  medirá cero; hay que **segmentar por seniority del asesor y por madurez del proceso** que se
  interviene. Y **existe una comunidad de service design en Lima desde 2017** (F-394) — interlocutor
  local para el frente de Service Design del proyecto, no hay que construirlo de cero.
  ⚠️ *Iteración 3 — corrección que ese proyecto debe recoger*: **la recomendación de segmentar el
  piloto sigue en pie; las cifras con que se justificaba, no.** El "4,3 min vs. 1,2 min" no tiene
  fuente rastreable (F-404) y la relación con la seniority resultó no monótona (F-407). Si el Plan
  Piloto cita esa cifra en un documento para el VP, **es vulnerable en la sala** — exactamente el
  riesgo que C1 describe. Segmentar sí; prometer la magnitud, no.
- [[behavioral-design-estado-disciplina|Behavioral design: estado de la disciplina y del mercado]] —
  **C20 es transferible directamente a ese node**. Allí la crisis del nudge se documentó como sesgo
  de publicación *ajeno*; aquí este node descubrió que había adoptado sin rastrear un mecanismo
  propio porque le cerraba una contradicción. **La pregunta que C20 obliga a hacerle a cualquier
  node del proyecto: ¿cuál es mi hallazgo más satisfactorio, y lo verifiqué con el mismo rigor con
  que desmonté los ajenos?**
- [[behavioral-design-estado-disciplina|Behavioral design: estado de la disciplina y del mercado]] —
  ⭐ **ahora son tres disciplinas con el mismo patrón, no dos.** Allí la crisis del nudge por sesgo de
  publicación; aquí la del ROI del diseño por eco de cita; y ahora la de la innovación por **eco y
  huérfano de cita**. La convergencia en tres campos vecinos deja de ser anécdota: **es el objeto real
  de este node**. Y C22 le da a ese node una herramienta nueva — revisar si sus cifras de fracaso del
  nudge son ecos rastreables o huérfanos.
- [[modelo-personas-sinteticas|Modelo de personas sintéticas (lapuerta)]] — **C19 (autoridad
  prestada) es un criterio de admisión para la calibración del modelo**, y **C22 le añade el paso
  previo**: ante una cifra atribuida a una institución genérica sin autor, año ni enlace, preguntar
  primero *¿existe el documento?* antes de evaluar el método. El generador se parametriza
  con cifras de terceros; la iteración 3 muestra que en el corpus de tendencias el **100%** de las
  cifras atribuidas venía de emisores interesados y que **tres de ellas se atribuían a una
  institución que nunca las publicó**. Antes de que una cifra externa entre al esquema, verificar
  que **el emisor citado la haya publicado**, no solo que la cifra suene plausible.
- [[lealtad-gamificacion-recompensas-retail|Gamificación, recompensas y lealtad en retail]] — caso de impacto declarado vs. demostrado: las cifras de empresas (Starbucks, Prime) son correlación; la evidencia independiente es modesta.
- [[diseno-estrategico-organizacional|Diseño estratégico y organizacional: qué impacto está medido]] — contrasta el «ROI del diseño» que este nodo desarma con la evidencia sobre el diseño como función de negocio.
