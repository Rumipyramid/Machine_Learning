# Modelo de cobertura de salud: triage con IA + farmacias + atención humana (Perú)

> Documento de investigación consolidado. Fuente persistente y versionada en el repositorio.
> Desarrollado con `/trinidad` (investigación de 360°) y `/seeker` (estrategias de testeo).
> Fecha de elaboración: 2026-07-06. · Última actualización: 2026-12-28 (lectura completa de F-336, F-345 y F-346); 2026-12-25 (verificadores de síntomas y consulta virtual, F-1386 a F-1388, F-1427 y F-1428).
> Fuentes citadas indexadas en [`research/fuentes/codice.md`](fuentes/codice.md) (F-35 a F-66).

## 0. Propuesta evaluada

> ¿Podemos usar un modelo de cobertura en medicinas que funcione como un frente de atención
> primaria con IA para orientación inicial, que derive algunos casos a un backlog de aprobación
> de entrega de medicinas en farmacias cercanas, y atención humana para emergencias?

Arquitectura del modelo:

```
Usuario ──▶ Triage con IA (orientación primaria)
                  │
        ┌─────────┼──────────────────┐
        ▼         ▼                  ▼
   Caso leve   Caso ambiguo      Caso grave/emergencia
        │      (backlog de           │
        │      aprobación            ▼
        │      humana:          Atención humana
        │      farmacéutico)    inmediata
        ▼         │
   Kit de      ┌───┴───┐
   medicinas   │ aprueba│ deriva
   directo     ▼        ▼
        Delivery en   Atención
        farmacia      humana
        cercana
```

---

## 1. Pregunta base: ¿cómo gestiona su salud el peruano (Lima y provincias)?

### 1.1 La automedicación es la norma, no la excepción

- **68.21%** se automedica con antiinflamatorios, más común en 18-39 años (60.36%), con
  preferencia por marca (66.2%) sobre genérico (16.23%) (Blog USIL/Infobae, 2025 — F-35).
- **3 de cada 10 hogares** compra medicamentos sin receta; algo más frecuente en
  **provincias (36%)** que en Lima (32%); NSE E usa más el botiquín casero (9%) que NSE A/B (4%)
  (Kantar, vía Infobae 2024 — F-39).
- ⚠️ **Tensión entre fuentes**: un tercer dato reporta solo "1 de cada 5" peruanos (Infobae,
  2026 — F-38). Las tres cifras probablemente miden cosas distintas (clase de fármaco
  específica vs. automedicación general vs. nivel hogar/individuo). Tratar como **rango
  20-68%**, no como cifra cerrada.
- Factores asociados a la automedicación no responsable están documentados académicamente
  para población peruana (SciELO, 2021 — F-36, 🟢 peer-reviewed, contexto local directo).
  **[Revisión profunda 2026-07-29]** Estudio transversal, análisis secundario de la Encuesta
  Nacional de Satisfacción de Usuarios en Salud (ENSUSALUD) 2016. El factor de riesgo más
  fuerte por lejos es que **el dispensador no pidió receta** (OR ajustado = 29.06) — muy por
  encima de acudir a la farmacia a pedir consejo (OR=1.88), consumo eventual del medicamento
  comprado (OR=1.93), comprar en menos de 5 minutos (OR=1.59) o ser hombre (OR=1.32).
  Implicación de diseño directa: el modelo de farmacia-frente-primario no solo formaliza una
  conducta existente — tiene que corregir activamente la práctica de dispensar sin preguntar,
  que es la causa dominante documentada, no un detalle de proceso.

### 1.2 La razón NO es principalmente desconfianza médica

Motivos para evitar al médico: ineficiencia del sistema de salud (**59.34%**), falta de
tiempo (**51.48%**), falta de dinero (**15.74%**), desconfianza en médicos (solo **7.21%**,
la menos citada) (F-38). **Implicación de diseño**: el modelo no compite contra la confianza
en el médico — compite contra la lentitud del sistema.

### 1.3 La fuente de orientación ya es informal y social

Familia/vecinos (**70.49%**), recetas previas (**64.26%**) y **opinión del técnico de
farmacia (22.95%)** son las principales fuentes de consejo para automedicarse (F-38). La
farmacia ya funciona como nodo de triage informal, documentado incluso en consultorios
adyacentes a farmacias durante la pandemia (SciELO Salud Pública — peer-reviewed).

### 1.4 El sistema formal falla en acceso, no solo en trato

- 35% no asiste a un centro de salud por demoras; 13% por distancia (más grave en zonas
  rurales) (F-38).
- **7 de cada 10 peruanos** que necesitaron atención médica en 2022 no la obtuvieron (MINSA,
  Plan Nacional de Telesalud 2026 — F-48).
- Telemedicina en Perú tiene barreras documentadas en 5 capas: tecnológicas, humano-sociales,
  psicosocial-antropológicas, de gobernanza y económicas (perspectivas peer-reviewed sobre
  Perú — F-40, F-41). **[Revisión profunda 2026-07-29]** F-40 (MDPI/IJERPH) detalla las
  capas con más precisión: infraestructura de conectividad de alta velocidad en
  establecimientos de salud, "infoestructura" (interoperabilidad de sistemas de información
  con la historia clínica electrónica), monitoreo/evaluación de la agenda nacional de salud
  2020-2025, expansión de la fuerza laboral en salud digital, y alfabetización digital en
  salud del usuario final. F-41 (Rees & Peralta, Oxford Open Digital Health 2024) añade un
  matiz que templa el optimismo de la sección anterior: el marco regulatorio de telesalud
  peruano arrancó en **2005**, y ese desarrollo previo a la pandemia sí permitió el
  escalamiento rápido de 2020 — pero los propios autores registran que los volúmenes de
  teleconsulta **crecieron rápido y luego cayeron**, lo que leen como señal de que se trató
  más de una medida de emergencia pandémica que de un cambio estructural en la mezcla de
  provisión de salud. Su conclusión: Perú tiene hoy una "ventana de oportunidad de corto
  plazo" para consolidar inversión regulatoria, no una tendencia de adopción que sube por sí
  sola.

---

## 2. Reporte `/trinidad` 360° sobre el modelo propuesto

### Resumen ejecutivo

El peruano ya gestiona su salud así, solo que sin estructura: la farmacia ya es el frente de
atención primaria de facto, y **existe un proyecto de ley activo en el Congreso (08488/2024-CR)**
que propone formalizar casi exactamente la mitad "humana" del modelo (Infobae, 2026). Las tres
pistas **convergen** en que la necesidad y la infraestructura ya existen. **Divergen** en que la
evidencia empírica sobre la capa de IA de orientación es floja — precisión real ~45% en un
estudio, no 90%+ (PMC — estudio Japón, 2024) — y el caso de negocio más parecido a este modelo
(Babylon Health) colapsó exactamente por sobreclamar ahí (The Lancet, 2020).

Formato de cada afirmación de esta sección: **Afirmación** → *Evidencia* (dato/cita) →
**Rigurosidad** (1-5) → **Fuente** (Autor, año). La escala 1-5 traduce la rúbrica A-E de
`cronista` (`research/fuentes/codice.md`): **5**=A (peer-reviewed/dato primario),
**4**=B (oficial/regulador), **3**=C (industria/consultora con método propio), **2**=D
(prensa/secundaria sin método propio), **1**=E (opinión sin método verificable).

### 🔬 Pista empírica/teórica

- **68.21% de peruanos se automedica con antiinflamatorios**, más común en 18-39 años
  (60.36%), con preferencia por marca (66.2%) sobre genérico (16.23%).
  *Evidencia:* estudio/encuesta reportado por blog universitario. **Rigurosidad: 2/5.**
  (Blog USIL/Infobae, 2025)
- **La automedicación no responsable en Perú tiene factores asociados documentados
  académicamente** (más allá de la anécdota).
  *Evidencia:* artículo peer-reviewed con metodología explícita, muestra y análisis propios.
  **Rigurosidad: 5/5.** (SciELO Perú, 2021)
- **~1 de cada 5 peruanos recurre a la automedicación**; los motivos dominantes son
  ineficiencia del sistema de salud (59.34%) y falta de tiempo (51.48%), muy por encima de
  la desconfianza médica (7.21%, la razón menos citada). ⚠️ En tensión con el dato anterior
  de 68.21% — probable diferencia de definición (fármaco específico vs. automedicación
  general).
  *Evidencia:* cifra de estudio/encuesta reportada por prensa, sin acceso al método completo.
  **Rigurosidad: 2/5.** (Infobae, 2026)
- **Un symptom-checker de IA en un hospital comunitario japonés tuvo solo 45.1% de precisión
  diagnóstica** en 3 años de uso real, sin mejora en el tiempo.
  **[Revisión profunda 2026-08-05]** El dato interesante no es el 45.1% agregado sino *qué lo
  explica*: en el modelo de regresión logística multivariante de los propios autores, la
  precisión depende casi enteramente de si la enfermedad es **común y de presentación típica**
  — con enfermedades poco comunes la precisión cae a **24.2%** (30/124) y con presentaciones
  atípicas a **14.5%** (12/83). Y el hallazgo central del estudio (3 años de seguimiento
  longitudinal, 2019-2022) es que **no hubo curva de aprendizaje**: la precisión no mejoró con
  más uso real en producción. Implicación directa para el gate de seguridad (§3.0, RQ1/RQ20):
  el symptom-checker falla más justo donde el riesgo clínico es mayor (lo raro/atípico es lo
  que un triage automatizado necesita atrapar, no lo común), y desplegarlo más tiempo sin
  reentrenamiento activo no lo corrige solo.
  *Evidencia:* estudio observacional retrospectivo, peer-reviewed. ⚠️ Validez externa baja
  (un solo hospital). **Rigurosidad: 5/5.** (PMC — estudio Japón, 2024)
- **El symptom-checker finlandés Omaolo logró una validación formal robusta como dispositivo
  médico auditado** (clase IIa, marcado CE) — la diferencia con el caso japonés es la
  rigurosidad de la validación, no la tecnología en sí.
  **[Revisión profunda 2026-07-29]** Sobre 877 evaluaciones reales en atención primaria de
  Finlandia, el symptom-checker fue **seguro en 97.6%** de los casos (856/877; IC95%
  95.6-98.0%) pero solo tuvo **coincidencia exacta con el triage de enfermería en 53.7%**
  (471/877; IC95% 49.2-55.9%). Lectura clave para este modelo: la métrica que evita repetir
  el error de Babylon no es "coincidencia exacta con el humano" (que puede ser modesta,
  ~50-55%, y aun así ser un producto seguro y viable) — es la **tasa de sub-triage
  peligroso**, medida y reportada por separado. El gate de aprobación del piloto (§3.0,
  RQ1/RQ2) debería fijarse en esa métrica de seguridad, no en el % de acierto exacto.
  *Evidencia:* estudio de validación de instrumento + protocolo mixto de validación clínica,
  ambos peer-reviewed. **Rigurosidad: 5/5.** (PMC — estudio Omaolo, 2024; Protocolo Omaolo,
  2023)
- **Medir solo "precisión diagnóstica" es la métrica equivocada para evaluar chatbots
  médicos**; lo que importa es el *outcome* de salud real del paciente.
  **[Revisión profunda 2026-08-05]** El argumento completo de Milford (2024, *Bioethics*) no es
  solo "mide outcomes en vez de precisión" en abstracto: sostiene que la relación
  médico-paciente aporta elementos de **percepción y observación clínica** (lenguaje corporal,
  contexto no verbalizado, juicio situado) que un chatbot **resta** de la consulta incluso
  cuando su precisión diagnóstica es comparable a la de un médico humano (el autor cita
  modelos que aprueban los tres exámenes de licencia médica de EE.UU.). Es decir: un triage con
  precisión alta en papel puede producir peores desenlaces si desplaza esos elementos
  relacionales, no por error de clasificación. Implicación de diseño directa para el flujo
  farmacia+IA: la capa de "atención humana" (farmacéutico, derivación a emergencia) no es solo
  una red de seguridad para los casos que la IA clasifica mal — cumple una función de outcome
  que la precisión del triage, aunque fuera perfecta, no reemplaza.
  *Evidencia:* artículo crítico/teórico peer-reviewed ("Accuracy is inaccurate").
  **Rigurosidad: 5/5.** (PMC — "Accuracy is inaccurate", 2024)
- **La telemedicina peruana enfrenta barreras en 5 capas**: tecnológicas, humano-sociales,
  psicosocial-antropológicas, de gobernanza y económicas.
  *Evidencia:* perspectiva de país peer-reviewed. **Rigurosidad: 5/5.**
  (PMC — perspectiva Perú, 2024)
- **Perú desarrolló telemedicina antes de la pandemia, lo que permitió un escalamiento rápido
  en 2020**; persiste la necesidad urgente de un sistema nacional de telesalud integrado.
  *Evidencia:* artículo peer-reviewed sobre origen e implementación de la telemedicina en
  Perú. **Rigurosidad: 5/5.** (PMC — Telemedicine in Peru, 2024)

| Fuente | Autor, año | Tipo de evidencia | Rigurosidad |
|---|---|---|---|
| Automedicación no responsable, Perú | SciELO Perú, 2021 | Peer-reviewed, Perú específico | 5/5 |
| Symptom checker Finlandia, Omaolo | PMC — estudio Omaolo, 2024 | Validación de instrumento | 5/5 |
| Symptom checker Japón, 45.1% (24.2% en enf. poco comunes, 14.5% en atípicas, sin curva de aprendizaje en 3 años) | PMC — estudio Japón, 2024 | Observacional retrospectivo | 5/5 (⚠️ N=1 hospital) |
| Perspectivas telemedicina Perú | PMC — perspectiva Perú, 2024 | Peer-reviewed, contexto país | 5/5 |
| Automedicación 68% | Blog USIL/Infobae, 2025 | Encuesta vía prensa | 2/5 |
| Automedicación 20% | Infobae, 2026 | Encuesta vía prensa | 2/5 |

### 📱 Pista social/mediática — 🌡️ Circulando

- **Un caso viral de cita de EsSalud asignada para 2026 generó indignación masiva** y
  comentarios de usuarios compartiendo casos similares o peores.
  *Evidencia:* cobertura de prensa de un evento viral en redes sociales.
  **Rigurosidad: 2/5.** (El Popular/La República, 2025)
- **Ocho regiones tienen esperas mayores a 90 días** en especialidades de alta demanda: Lima,
  Arequipa, La Libertad, Piura, Lambayeque, Huánuco, Apurímac y Cusco — el problema abarca
  Lima y provincias, no solo provincias.
  *Evidencia:* informe técnico citado por prensa especializada, sin acceso directo al
  documento. **Rigurosidad: 2/5.** (RPP, 2025)
- **94% de médicos encuestados está preocupado por que sus pacientes usen IA para orientación
  médica** — señal de resistencia del lado del proveedor, no solo del paciente.
  *Evidencia:* encuesta de mayo 2025 citada dentro de una revisión académica, sin acceso
  directo a la encuesta primaria. ⚠️ **Rigurosidad: 3/5** (la revisión que la cita es
  peer-reviewed, pero la encuesta original no fue verificada de forma independiente).
  (encuesta médica, 2025, vía PMC — revisión, 2024)
- ⚠️ **Limitación honesta**: no se encontró discusión específica en foros/RRSS peruanos sobre
  "farmacia vs. médico" — se usó la señal social más cercana disponible (indignación viral
  con EsSalud) como aproximación, no como equivalente exacto de esa conversación específica.

### 📈 Pista de negocio

- **El Proyecto de Ley 08488/2024-CR propone que farmacias privadas se integren como puntos
  de atención primaria**: adhesión voluntaria, farmacéutico licenciado obligatorio,
  medicamentos del stock SIS, el farmacéutico monitorea y deriva (no diagnostica), ~1,000 de
  30,000+ boticas como alcance inicial. **Valida directamente** la mitad
  humana+delivery+derivación del modelo propuesto.
  *Evidencia:* cobertura de prensa de un proyecto de ley oficial en debate (fuente primaria =
  Congreso de la República, no accedida directamente). **Rigurosidad: 2/5.** (Infobae, 2026)
- **El Plan Nacional de Telesalud 2026 (MINSA) conecta más de 2,000 establecimientos**, y la
  plataforma Teleatiendo ya registra más de 3 millones de atenciones remotas.
  *Evidencia:* comunicado oficial del ente rector de salud (Resolución Ministerial
  293-2026/MINSA). **Rigurosidad: 4/5.** (MINSA, 2026)
- **InkaFarma+Mifarma ya operan 2,245 farmacias (18% de las boticas del país) con delivery de
  30-45 minutos**, e ingresos de S/.6,327M en 2022 — no hay que construir la red de
  distribución, hay que integrarse a ella.
  *Evidencia:* prensa especializada que reporta cifras de la propia empresa/grupo.
  **Rigurosidad: 2/5.** (Gestión/Peru Retail, 2024)
- **Babylon Health (triage con IA → derivación, valuación pico ~US$4.2B) colapsó en 2023**
  porque su sistema "no ofreció evidencia convincente de desempeñarse mejor que médicos
  humanos... con posibilidad de desempeño significativamente peor". La causa no fue "la IA
  no sirve" sino sobreclamar desempeño sin validación clínica publicada.
  **[Revisión profunda 2026-08-05]** La carta original de Lancet (Fraser, Coiera & Wong, 2018)
  detalla el defecto metodológico exacto del estudio de Babylon, no solo la conclusión: los
  datos de la prueba de "precisión diagnóstica" fueron **ingresados por médicos actuando como
  pacientes simulados en viñetas artificiales**, no por usuarios legos reales con síntomas
  reales — exactamente el tipo de variabilidad (descripciones vagas, ansiedad, errores de
  tecleo) que un triage de producción enfrenta y que la prueba de Babylon nunca midió. Suma
  muestra pequeña y el hecho de que quienes condujeron el estudio original tenían **interés
  financiero directo en el resultado**. Por separado, la MHRA (regulador británico) había
  recibido en mayo 2018 dos reportes de incidentes de seguridad reales: un caso de síntomas de
  infarto no detectados y otro de trombosis venosa profunda no detectada. Implicación directa
  para el gate de seguridad del piloto (§3.0): cualquier validación de precisión del triage
  farmacia+IA debe testearse con **usuarios legos reales** ingresando sus propios síntomas, no
  con personal clínico simulando pacientes — de lo contrario se repite exactamente el defecto
  que hundió a Babylon, no solo su conclusión superficial de "sobreclamó desempeño".
  *Evidencia:* evaluación publicada en una revista médica peer-reviewed (The Lancet), citada
  por prensa especializada en negocios. **Rigurosidad: 5/5.** (The Lancet, 2020)
- **Ada Health (misma categoría de producto que Babylon) sigue operando**, con foco en
  investigación clínica peer-reviewed y partnerships farmacéuticos (Novartis, Bayer, Pfizer)
  — el diferenciador de supervivencia es el rigor de validación, no la tecnología.
  *Evidencia:* artículo de reseña de industria sin metodología propia. **Rigurosidad: 2/5.**
  (IntuitionLabs, s.f.)
- **El mercado de salud digital de LatAm crece ~20% CAGR** (~USD 12.82B en 2024 → USD 66.4B
  en 2033), pero Brasil/México/Chile lideran la adopción regional — Perú no aparece como
  referente.
  *Evidencia:* informes de firmas de investigación de mercado, metodología propia no
  auditable. **Rigurosidad: 3/5.** (Grand View Research/Market Data Forecast, 2025)

### ⚖️ Síntesis

**Convergencia fuerte**: el modelo no inventa una necesidad ni una arquitectura nueva — formaliza
con IA algo que ya ocurre informalmente, que el regulador ya diseña por su cuenta (PL 08488;
Infobae, 2026) sin la capa de IA, y para lo cual ya existe infraestructura de distribución
(InkaFarma/Mifarma; Gestión/Peru Retail, 2024) y de telemedicina estatal (Teleatiendo; MINSA,
2026).

**Divergencia crítica**: la pieza específicamente nueva —la capa de IA de orientación— es la
menos madura empíricamente (PMC — estudio Japón, 2024) y tiene el precedente de negocio más
cercano fallando por sobreclamar desempeño sin validación (The Lancet, 2020, sobre Babylon).

**Espacios de mejora identificados**:
1. No lanzar la IA sin estudio de validación de triage propio (sesgo conservador hacia
   sobre-derivar) — lección directa del caso Babylon (The Lancet, 2020).
2. Apoyarse en el PL 08488 (IA como apoyo al farmacéutico, no sustituto) (Infobae, 2026).
3. Vender velocidad, no superioridad clínica — la razón real de la automedicación es tiempo
   (51.48%) e ineficiencia (59.34%), no desconfianza (7.21%) (Infobae, 2026).
4. Transparencia sobre qué decide la IA y qué decide el humano, desde el día uno (mismo
   patrón de brecha actitud-conducta encontrado en la investigación de seguros — ver §5).
5. Canal de bajo ancho de banda / asistido para Sierra y Selva, dadas las barreras de
   telemedicina peruana ya documentadas (PMC — perspectiva Perú, 2024).
6. Aliarse con InkaFarma/Mifarma en vez de construir logística propia (Gestión/Peru Retail,
   2024).

---

## 3. Preguntas de investigación para el piloto (framework RE-AIM)

Estructuradas con RE-AIM (Glasgow, Vogt & Boles, 1999), más una capa de **seguridad
clínica** como gate previo y dos capas transversales (regulatorio, negocio).

**[Revisión profunda 2026-08-05 — F-53]** ⚠️ Corrección de cita: la fuente que el ledger tenía
enlazada bajo F-53 no es el paper fundacional de 1999 sino uno posterior — Holtrop et al. 2021,
"Understanding and applying the RE-AIM framework: Clarifications and resources" (mismo
framework, Glasgow es coautor senior de ambos papers). Vale la pena leerlo porque documenta
**13 malentendidos específicos** sobre cómo se aplica mal RE-AIM en la práctica — dos son
directamente relevantes para el diseño de este piloto: (1) tratar las 5 dimensiones como una
lista de verificación secuencial que hay que completar entera, en vez de una aplicación
pragmática donde el peso relativo de cada dimensión depende del objetivo del estudio (para este
piloto, seguridad clínica y adopción del farmacéutico pesan más que alcance poblacional en la
fase 0); y (2) medir Maintenance solo como "el usuario sigue usándolo" (nivel individual) sin la
capa de **institucionalización a nivel de la farmacia/cadena** (¿el flujo sobrevive un cambio de
personal, se vuelve parte del protocolo estándar, o depende de un farmacéutico específico
comprometido?). El paper también documenta la evolución de RE-AIM hacia el **PRISM** (Pragmatic
Robust Implementation and Sustainability Model), que agrega explícitamente el contexto
organizacional/de infraestructura (características de la farmacia aliada, no solo del
usuario) — dimensión que las 25 RQs actuales de este documento no separan de Adoption/
Implementation. No se reestructuran las 25 RQs por esta lectura (fuera del alcance de esta
rutina), pero PRISM queda anotado como candidato a extensión del framework en una revisión
futura del piloto.

### 3.0 Seguridad clínica (gate bloqueante)
1. ¿Cuál es la tasa de **falsos negativos** del triage (casos graves clasificados como leves)?
2. ¿Qué tan **conservador** es el sesgo de derivación (sobre-derivar vs. sub-derivar)?
3. ¿El contenido del **kit** (fármacos, dosis, contraindicaciones) es seguro considerando
   comorbilidades comunes que el triage inicial podría no capturar?
4. ¿Qué tasa de **eventos adversos o reconsulta** ocurre en 7-14 días vs. un grupo de
   comparación con atención tradicional?
5. ¿Cómo se **audita retrospectivamente** cada derivación (comité clínico, muestra semanal)?

### 3.1 Reach (alcance)
6. ¿Qué perfil de usuario usa efectivamente el flujo vs. el universo que lo necesita?
7. ¿Hay brecha sistemática por región (Lima vs. Sierra/Selva, `acceso_digital` bajo)?
8. ¿Qué proporción de la demanda de automedicación real el flujo logra formalizar?

### 3.2 Effectiveness (efectividad)
9. ¿El kit **resuelve** el episodio o solo lo pospone (reconsulta a 30 días)?
10. ¿El tiempo total del flujo es efectivamente más rápido que la alternativa (en horas, no
    cualitativamente)?
11. ¿Mejora algún **desenlace de salud medible**, o solo la percepción de conveniencia?

### 3.3 Adoption (adopción, ambos lados)
12. ¿Qué determina la aceptación real del kit sin ver a un médico (intención vs. conducta)?
13. ¿Qué tasa de **anulación** del farmacéutico sobre la sugerencia de la IA existe?
14. ¿Los usuarios **entienden** qué decide la IA y qué decide el humano?
15. ¿Hay resistencia del lado médico/farmacéutico al flujo?

### 3.4 Implementation (fidelidad de implementación)
16. ¿Cuánto tarda realmente la aprobación del backlog (SLA objetivo vs. real)?
17. ¿Qué tasa de **quiebre de stock** del kit ocurre en las farmacias aliadas?
18. ¿Qué proporción deriva a atención humana de emergencia, y cuál es el tiempo de respuesta?
19. ¿Se registra la **trazabilidad completa** (lote, historia clínica, aprobador) de forma
    consistente en la práctica real?

### 3.5 Maintenance (sostenibilidad)
20. ¿La precisión del triage se degrada o mejora con más uso?
21. ¿El costo por caso resuelto es sostenible al escalar?

### 3.6 Transversal — Regulatorio
22. ¿El flujo encaja dentro del marco del PL 08488 (monitorea/deriva, no diagnostica) o la IA
    excede ese rol legal?
23. ¿Quién es responsable legalmente si la IA clasifica mal un caso?

### 3.7 Transversal — Negocio
24. ¿Cuál es el **costo unitario real** por caso vs. una consulta tradicional evitada?
25. ¿El modelo de partnership con farmacias es económicamente viable a los volúmenes del piloto?

---

## 4. Estrategias de testeo (investigación `/seeker`)

Metodologías de validación con evidencia empírica/teórica de que funcionan, mapeadas contra
las 25 preguntas de investigación para maximizar cobertura con el menor número de estudios.

### E1 — Silent trial / shadow mode (fase 0, obligatoria primero)

Desplegar la IA en paralelo a la operación real sin que sus predicciones influyan en ninguna
decisión; se comparan contra el desenlace real o el juicio humano ciego. Roadmap de 3 etapas:
desarrollo exploratorio → **silent trial** → evaluación clínica prospectiva. Para modelos de
alto riesgo, correr mínimo **60-90 días** (variación estacional + fin de semana vs. entre
semana). No requiere consentimiento porque no influye en la atención (F-56, F-57 — 🟢 scoping
review + paper de framework, peer-reviewed).

**[Revisión profunda 2026-08-12 — F-56, F-57]** Lectura completa (vía búsqueda dirigida — URLs
de nature.com y pmc.ncbi.nlm.nih.gov bloqueadas por el proxy de red del entorno) matiza el
estándar que este documento trata como "el gate correcto". El propio scoping review (2015-2025,
891 artículos cribados, solo 75 cumplieron criterio de inclusión) encuentra que **no existen
guías formales todavía** sobre cómo correr un silent trial, con heterogeneidad fuerte en qué se
mide — algunos trials midieron métricas sin utilidad clínica real. La adopción está además
concentrada en países ricos (EE.UU. 48%, China 19%, Reino Unido 7%) — no hay precedente
documentado en Perú/LatAm que este piloto pueda copiar directamente; hay que diseñar el propio
protocolo desde cero. El caso más agudo que cita el review: un modelo que ya había pasado su
validación inicial colapsó de **AUC 0.90 a AUC 0.50** en un silent trial posterior, no por error
del modelo sino por *distribution shift* real (cambió la distribución de edad, la lateralidad de
la condición y el formato del equipo de captura) — el silent trial no es un casillero que se
marca una vez, es una medición vigente solo mientras la población de despliegue no cambie; si el
piloto cambia de región, mezcla de síntomas/edad o dispositivo tras aprobar su silent trial
inicial, eso es un disparador para **repetirlo**. El caso aplicado del propio paper de framework
(F-57, Kwong et al. 2022, *Frontiers in Digital Health* — autoría corregida en `codice.md`, no
solo "PMC") es un modelo de hidronefrosis obstructiva pediátrica: una sola condición, mucho más
angosto que un kit multi-condición de triage farmacéutico; la duración de 60-90 días fue validada
en ese contexto acotado, no en uno multi-síntoma.

**Resuelve**: RQ1, RQ2, RQ4 (parcial — el desenlace real solo se mide en la etapa 3 del
roadmap), RQ20 (si se repite periódicamente).

### E2 — Diseño híbrido efectividad-implementación tipo 2 (Curran)

Prueba la efectividad clínica y la viabilidad de implementación como **objetivos co-primarios
simultáneos**, en vez de secuenciales — acelera la traducción a la práctica real. Aplicado con
éxito en atención primaria (F-55, terapia breve tipo 2). Revisión metodológica que extiende el
framework (F-54).

**[Revisión profunda 2026-08-05 — F-54]** ⚠️ Corrección de autoría: el paper es de **Bryan R.
Garner** (Ohio State University), no de "Kirchner, J.E. et al." como tenía el ledger, y su
publicación original en Frontiers in Health Services es de 2022. Lo que agrega más allá de los
tipos 1/2/3 de Curran es la extensión **DIeSEL** (Dissemination, Implementation, effectiveness,
Sustainment, Economics, Level-of-scaling): un diseño por fases que arranca con el enganche de
stakeholders comunitarios/organizacionales (aquí: farmacéuticos, cadenas de farmacia aliadas,
posiblemente MINSA dado el PL 08488) y termina ayudándolos a escalar la práctica, incorporando
desde el diseño inicial —no como paso posterior— la relevancia económica (RQ24/RQ25 de este
documento) y el nivel de escalamiento (de un piloto en pocas farmacias a la red completa
InkaFarma/Mifarma). El ejemplo aplicado que usa el propio paper (proyecto STS4HIV, integración
de tratamiento de sustancias en organizaciones de servicio VIH) es la misma lógica de
"formalizar con evidencia un flujo de atención que ya corre de forma informal en una red de
proveedores existente" que aplica este modelo. Si el piloto avanza más allá de una prueba
técnica de precisión de triage, DIeSEL es un candidato más completo que el tipo 2 de Curran
solo, porque no separa la pregunta de sostenibilidad económica (§3.7) del diseño del estudio
—las trata como parte del mismo diseño desde el inicio.

**[Revisión profunda 2026-08-12 — F-55]** ⚠️ Corrección de autoría: el ledger atribuía este paper
(protocolo, no resultados) a "Bauer, M.S. et al."; el autor principal real es **Jeffrey A. Cully**
(*Implementation Science* 2012;7:64) — corregido en `codice.md`. Más importante: el artículo de
2012 solo describe el protocolo; los **resultados reales se publicaron después** (Cully et al.
2017, *J Gen Intern Med*, N=302 veteranos con insuficiencia cardíaca y/o EPOC con síntomas
elevados de depresión/ansiedad, 180 recibieron la terapia). El desenlace: 50% de respuesta
exitosa al tratamiento a los 4 meses vs. 32.8% del grupo control, efecto sostenido a los 8 y 12
meses — pero los propios autores describen la mejora como "modesta aunque persistente", y el
impacto en desenlaces de **salud física** se limitó a corto plazo y solo al subgrupo con EPOC, no
al de insuficiencia cardíaca. Implicación directa para este piloto: un diseño híbrido tipo 2 bien
ejecutado sí puede producir efecto real medible, pero no hay que asumir un resultado uniforme
"funciona/no funciona" en un kit multi-condición — hay que medir por subgrupo/condición desde el
diseño del piloto, porque el propio caso de referencia que este documento cita como ejemplo de
éxito tuvo resultados desiguales entre las dos condiciones que testeó.

**Resuelve**: RQ9, RQ10, RQ11, RQ16, RQ17, RQ18, RQ19.

### E3 — Diseño escalonado (stepped-wedge) por clusters de farmacias/regiones

Rollout secuencial y aleatorizado por cluster (distrito o cadena de farmacia): cada cluster
pasa de control (atención tradicional) a intervención (flujo con kit) en orden aleatorio hasta
que todos lo reciben. Permite inferencia causal sin negar el servicio a nadie permanentemente
— más aceptable en un contexto de servicio público de salud (F-58, F-59). ⚠️ **Riesgo
metodológico a declarar**: el diseño confunde por tiempo (el control siempre se mide antes
cronológicamente); requiere ajuste por tendencia temporal.

**[Revisión profunda 2026-08-12 — F-58, F-59]** Lectura completa (vía búsqueda dirigida — URL de
ncbi.nlm.nih.gov bloqueada por el proxy de red del entorno) matiza el tono de "más aceptable" de
este párrafo. Hemming & Taljaard (2020, *International Journal of Epidemiology*) no presentan el
stepped-wedge como alternativa neutral — afirman explícitamente que el diseño escalonado está **en
mayor riesgo de sesgo** que el cluster-RCT paralelo clásico, y por eso la extensión CONSORT para
stepped-wedge **exige** que los investigadores justifiquen explícitamente por qué eligieron este
diseño en vez del paralelo; no lo trata como opción por defecto. Además, la ventaja
ética/de aceptabilidad que se atribuía a F-59 (Mdege et al. 2011, revisión de 25 estudios, la mayoría
citando razones éticas — ⚠️ *corrección 2026-10-04: la ficha F-59 del ledger es en realidad un resumen de
congreso de Dreischulte et al. 2013, que reporta problemas de retención y de contaminación del diseño; la
revisión de Mdege 2011 quedó registrada aparte como F-646*) no es consenso académico: Kotz et al. (2012, mismo journal —
*Journal of Clinical Epidemiology*) publicaron una crítica formal titulada "Use of the stepped
wedge design cannot be recommended", argumentando que esa ventaja ética percibida (nadie se queda
permanentemente sin la intervención) no es real porque la implementación secuencial también es
posible dentro de un cluster-RCT paralelo clásico — generó una réplica académica activa
(defensores del diseño responden que sigue siendo "eficiente y permite evaluar intervenciones que
de otra forma no se evaluarían"). Implicación para el piloto: elegir stepped-wedge para comparar
el flujo IA vs. atención tradicional por región de farmacias no es una decisión libre de
controversia metodológica — hay que documentar explícitamente por qué se prefiere sobre un
cluster-RCT paralelo (como exige CONSORT), no presentarlo como la opción obviamente superior.

**Resuelve**: RQ6, RQ7 (al escalonar por región, genera comparación Lima vs. provincias de
forma natural), RQ9, RQ10, RQ11.

### E4 — Medición de sesgo de automatización con benchmark externo

Registrar cada vez que el farmacéutico aprueba, modifica o rechaza la sugerencia de la IA, y
comparar contra la tasa base documentada en **soporte de decisión de prescripción**, análogo
directo al backlog farmacéutico: en un experimento con 26 médicos generales, **5,2%** de las
decisiones correctas se cambiaron por incorrectas al seguir el consejo del sistema, con una
mejora neta de precisión de 8% (F-61; tesis doctoral, casos hipotéticos). La revisión
sistemática de la misma autora identifica los mediadores (experiencia, confianza en el sistema,
diseño) pero no da una tasa única (F-60). ⚠️ *Corregido 2026-10-03: este pasaje decía "5.2%-7%
en radiología/patología (F-60)"; el 5,2% es de F-61 y en prescripción, y el 7% no tiene origen
verificado.*

**Resuelve**: RQ13, RQ2 (interpretación con denominador de comparación).

### E5 — Validación dual estilo FDA SaMD (técnica + clínica)

Separar explícitamente validación **técnica** (¿el software procesa datos con precisión y
reproducibilidad?) de validación **clínica** (¿el output es clínicamente significativo en el
contexto real?) — el error común es validar solo la primera (F-62). Usar el protocolo mixto
de validación de Omaolo (dispositivo médico clase IIa, marcado CE) como plantilla concreta
(F-63).

**Resuelve**: RQ1, RQ2, RQ22 (parcial — lógica trasladable aunque el marco peruano sea distinto).

### E6 — Medición conductual (logs) en paralelo al autorreporte

En vez de solo preguntar "¿confiarías en este flujo?", instrumentar el sistema para registrar
uso real (tasa de finalización, abandono, reconsulta) y comparar contra la intención declarada
en encuestas. Los datos de log son más válidos que el autorreporte para conducta real — el
autorreporte está sesgado por deseabilidad social y errores de memoria (F-65). Mismo patrón ya
usado para calibrar `disposicion_compartir_datos_pricing` en `lapuerta`.

**Resuelve**: RQ12, RQ14 (combinado con entrevista cualitativa).

### E7 — Marco CFIR para barreras/facilitadores de implementación

Mientras RE-AIM mide **si** funciona, CFIR explica **por qué** funciona o falla en 5 dominios:
características de la intervención, contexto externo/interno, características de los
individuos, proceso de implementación (F-64). Complementa a RE-AIM — práctica estándar
reciente en salud digital.

**Resuelve**: RQ7 (contexto externo/interno explica la brecha Sierra/Selva), RQ15
(características de los individuos explica resistencia médica), RQ16-RQ19.

### E8 — Micro-costing + estudio de tiempos y movimientos

Descomponer cada paso del flujo (triage IA, revisión farmacéutica, picking, entrega) en
actividades discretas, medir tiempo/recursos por observación directa, valorizar — método
estándar para costear intervenciones nuevas con alta variabilidad entre proveedores (F-66).
⚠️ La literatura reconoce que faltan guías estandarizadas del método — documentar con cuidado
para evitar heterogeneidad metodológica.

**Resuelve**: RQ16 (parcial), RQ24, RQ25.

### E9 — Formulario acotado antes de escalar (recomendación de diseño, no hallazgo de literatura)

Empezar el silent trial y el stepped-wedge con un formulario de kit muy acotado (2-3
condiciones de bajísimo riesgo) antes de expandir — reduce el "blast radius" de cualquier
falla del triage mientras se acumula evidencia real. Implicación práctica de combinar E1+E3+E5,
no una fuente citada aparte.

### Tabla de cobertura (estrategia → preguntas resueltas)

| Estrategia | RQs que resuelve |
|---|---|
| E1 Silent trial | 1, 2, 4 (parcial), 20 |
| E2 Híbrido tipo 2 | 9, 10, 11, 16, 17, 18, 19 |
| E3 Stepped-wedge | 6, 7, 9, 10, 11 |
| E4 Sesgo de automatización | 2, 13 |
| E5 Validación dual FDA-style | 1, 2, 22 (parcial) |
| E6 Logs vs. autorreporte | 12, 14 |
| E7 CFIR | 7, 15, 16, 17, 18, 19 |
| E8 Micro-costing | 16 (parcial), 24, 25 |
| E9 Formulario acotado | reduce riesgo global de E1+E3 |

### Brechas que NO resuelve ninguna estrategia de testeo (honestidad epistemológica)

- **RQ3** (seguridad del kit con comorbilidades): requiere panel de farmacólogos/protocolo de
  contraindicaciones y revisión de comité de ética/DIGEMID — no es un diseño de estudio
  poblacional.
- **RQ21** (sostenibilidad de precisión en el tiempo, a escala completa): excede el alcance de
  un "piloto" — requiere un programa de **vigilancia post-mercado** continuo, distinto de un
  testeo acotado.
- **RQ23** (responsabilidad legal): es un análisis legal/simulacro de casos con asesoría
  jurídica y DIGEMID/MINSA, no una metodología de investigación en salud.

No forzar una metodología de estudio donde lo que se necesita es un mecanismo distinto
(panel clínico, vigilancia continua, consulta legal) — declarar la brecha en vez de simular
cobertura que no existe.

---

## 5. Conexión con el modelo `lapuerta`

Este documento es la segunda vez que aparece el mismo patrón de diseño en esta línea de
investigación: la confianza abstracta en la IA no se traduce en aceptación real sin
transparencia específica sobre su rol. La primera vez apareció al investigar modelos de
seguros rentables (brecha actitud-conducta en telemática/UBI, caso Lemonade) y motivó la
variable `disposicion_compartir_datos_pricing` (v1.3) en
[`research/personas/generador/matriz_usuarios_sinteticos.md`](personas/generador/matriz_usuarios_sinteticos.md).
Aquí reaparece en salud (94% de médicos preocupados por el uso de IA médica por pacientes,
caso Babylon Health). Dos apariciones independientes del mismo principio lo convierten en un
principio de diseño transversal del proyecto, no una coincidencia puntual.

---

## 6. Limitaciones generales

- La cifra de automedicación varía fuertemente entre fuentes (20%-68%); no hay un dato único
  confiable.
- La pista social no encontró discusión específica en foros/RRSS peruanos sobre "farmacia vs.
  médico"; se usó la señal social más cercana disponible.
- Ninguna evidencia de precisión de symptom-checkers citada fue validada en población
  **peruana** específicamente (toda es de Finlandia/Japón/Portugal).
- No se accedió al texto completo del Proyecto de Ley 08488 ni a su estado de trámite más
  allá de marzo 2026 — verificar directamente en el portal del Congreso antes de decisiones
  de producto. **Actualización 2026-10-03 (vía resumen de vLex, F-508):** la Comisión de Salud
  aprobó en diciembre de 2025 un dictamen conjunto con el PL 2522/2021-CR, pendiente de la
  Comisión Permanente; su avance posterior sigue sin verificar (ver
  [[seguros-comportamiento-mundo-peru]] §3.9).
- **Marco de la OCDE (2024, F-946):** su revisión sobre IA responsable en salud pide actuar en cuatro frentes: confianza, capacidades, evaluación y colaboración entre países. No trae cifras ni casos de América Latina; sirve como lista de control para el piloto, no como evidencia de que el modelo funcione.
- Las estrategias de testeo (§4) están validadas en la literatura de salud digital global;
  ninguna fue aplicada específicamente a un flujo idéntico (triage IA + backlog farmacéutico +
  delivery) en Perú — son la mejor práctica disponible, no una garantía de que funcionen
  igual en este contexto.

---

## Telesalud, triage y desvío de pacientes: lo que dice la evidencia (rescate 2026-10-25)

Orientar a un paciente hacia un canal más barato funciona y ahorra, pero casi toda la prueba sólida viene de sistemas públicos, no de aseguradoras privadas. Cuando quien orienta es la aseguradora, la gente sospecha que lo hace para ahorrar, y esa sospecha ya produjo reversiones, demandas y regulación en EE.UU. Para este modelo, la lección es que el triage debe resolver de verdad y no solo derivar; si no, el ahorro se pierde y la confianza cae.

Este material llegó al cerebro desde un documento externo del usuario sobre triage remoto, que no vive en el repositorio. Las tres pistas se presentan por separado porque miden cosas distintas.

### Pista empírica: el triage remoto ahorra, pero casi todo se probó en sistemas públicos

1. **Un triage por enfermera bien hecho baja costos y visitas a urgencias.** Un estudio en el Journal of Health Economics aprovechó que los pacientes de la línea de asesoría de veteranos de EE.UU. (VA) caían casi al azar con una u otra enfermera. Cuando la enfermera recomendaba atención de urgencia menor en vez de emergencia, el costo a 28 días bajaba en US$404; frente a atención primaria, en US$247. Es un estudio revisado por pares, pero no se pudo verificar su autoría ni su año porque la editorial bloqueó el acceso [F-329]. Otro estudio sobre más de un millón de llamadas a la misma red, con despliegue escalonado, encontró que dar acceso inmediato a un médico en la línea bajó del 38% al 36% la proporción de llamantes que luego fue a emergencias (Tran y colegas, 2023, revisado por pares) [F-330].

2. **El desvío puede ser seguro, pero solo para una fracción de casos.** Un ensayo aleatorizado por centros en Amberes, Bélgica, usó triage por enfermera para mandar pacientes de urgencias a una cooperativa de médicos generales contigua. Desvió de forma segura al 9,5% de los pacientes, y solo el 2,4% de los asignados a la cooperativa terminó hospitalizado (Morreel y colegas, 2021, revisado por pares) [F-331].

3. **Que el paciente no siga la indicación no siempre es desobediencia: a veces el triage se equivocó.** Un análisis de 3,6 millones de llamadas a la línea NHS 111 del Reino Unido (2013-2017), cruzadas con visitas a urgencias, halló que el 11% fue a urgencias pese a que le indicaron autocuidado o atención primaria. De ellos, el 88% fue clasificado como urgente y el 37% fue hospitalizado, lo que sugiere muchos casos mal clasificados (Lewis y colegas, 2021, revisado por pares) [F-333]. Para este modelo, eso significa medir el error de derivación, no solo la tasa de obediencia.

4. **Las redes de proveedores más estrechas ahorran, y la gente paga por conservar a su médico.** Una revisión sistemática de 2022 sobre dos décadas de estudios encontró que las redes estrechas o por niveles reducen costos totales en la mayoría de medidas; la evidencia sobre acceso y calidad es más débil, sin daños sistemáticos (Mazurenko y colegas, revisada por pares) [F-339]. Un estudio de elección de planes en EE.UU. (2018) halló que la gente está dispuesta a pagar entre US$84 y US$275 al mes por una red que incluya a su médico de atención primaria habitual. Cubierto eso, solo rechaza las redes más estrechas (Higuera y colegas, revisado por pares) [F-341]. Ambos estudian el desvío entre proveedores, no entre canales como la telesalud o la farmacia, así que se aplican aquí por analogía.

5. **La única medición directa en una aseguradora privada es la más débil.** Un caso de estudio del proveedor Conduit Health Partners reporta que la línea de enfermería de Medical Mutual, en Ohio, desvió al 50% de los llamantes que iban a emergencias en su primer año, y llegó a cerca del 90% con el tiempo. Es justo la decisión que importa aquí (la aseguradora empuja un canal barato y el afiliado acepta), pero lo publica el propio vendedor y no se puede auditar [F-332].

6. **La fricción para contener costos puede producir el efecto contrario.** Una encuesta de la American Medical Association (2024-2025) a pacientes y personal de salud reporta que el 82% abandonó algún tratamiento por trabas de autorización previa. El 42% dice que esas trabas terminan desviando a los pacientes hacia urgencias. La AMA tiene interés declarado contra esas trabas, así que la cifra es una señal de alerta, no una medición neutral [F-342].

### Pista social: la gente desconfía cuando la aseguradora decide por ella

7. **La desconfianza nace de creer que la aseguradora prioriza ahorrar sobre la necesidad del paciente.** Diecisiete entrevistas a afiliados en Países Bajos (van der Hulst y colegas, 2025) encontraron que perciben al asegurador como motivado por el lucro. Además, no conocen su rol regulado, lo que agrava la sospecha. Es un estudio revisado por pares pero cualitativo y pequeño, así que indica el mecanismo, no su tamaño [F-336]. *Lectura completa del 2026-12-28:* las entrevistas fueron en marzo y abril de 2023. Las experiencias que restan confianza son concretas: facturas que no esperaban por el deducible obligatorio, largas esperas al teléfono, atención por chatbot y trámites que exigen identidad digital. Lo que piden es acceso, reparto justo de costos, orientación, transparencia y prevención. Algunos culpan al asegurador de decisiones que toma el regulador, como qué tratamientos se cubren. La muestra no incluye personas con baja alfabetización ni migrantes.

8. **Los desvíos percibidos como abusivos ya se revirtieron bajo presión pública.** En noviembre de 2024, Anthem anunció un límite de tiempo para pagar la anestesia en cirugías, desde febrero de 2025 en Connecticut, Nueva York y Missouri; la sociedad de anestesiólogos se opuso y los gobiernos de Nueva York y Connecticut se movieron para frenarlo. Pasó casi inadvertido hasta que, tras el asesinato del CEO de UnitedHealthcare, la crítica en internet se extendió a esta medida; al día siguiente, el 5 de diciembre, Anthem la retiró alegando "desinformación" (prensa establecida) [F-345]. El mismo patrón ocurrió en 2018: su política de negar cobertura a visitas a emergencias "evitables" (probada en Kentucky en 2015 y extendida a Georgia, Missouri, Indiana, Ohio y New Hampshire) provocó la oposición de los médicos de emergencia, los hospitales y la asociación médica, que advirtieron que asustaba a la gente para no buscar atención. Entre julio y diciembre de 2017 negó más de 12.000 visitas a emergencias en Missouri, Kentucky y Georgia (5,8% del total), y en Kentucky y Georgia 79% de las negativas apeladas se revirtieron, según un informe de la senadora McCaskill con datos de Anthem. Anthem sumó excepciones en enero de 2018 y las negativas bajaron (NPR y Fierce Healthcare, 2018) [F-346]. *Lectura completa del 2026-12-28; antes decía que la anunció en diciembre y que modificó la de emergencias en enero de 2019.*

9. **El rechazo social al "la aseguradora niega para ahorrar" llegó a ser masivo.** Tras el asesinato del CEO de UnitedHealthcare en diciembre de 2024, la publicación de condolencias de la empresa recibió 62.000 reacciones, 57.000 de ellas de risa, según prensa establecida que reportó esas métricas [F-344]. Una investigación de ProPublica y The Capitol Forum (2024), basada en documentos internos, mostró que el proveedor EviCore ofrecía a grandes aseguradoras un ajuste para subir la tasa de denegaciones [F-349]. Periodismo especializado sobre Cigna reportó 300.000 reclamos negados en dos meses, a 1,2 segundos por revisión, con 90% revertidos en apelación, y regulación estatal en respuesta [F-343].

10. **La queja contra la telesalud se concentra en el "te derivo sin resolverte".** Reseñas de usuarios de 98point6 y de Included Health/Doctor On Demand se quejan de pagar para que les digan que vayan a otro lado, o de que no les recetaran y sí lo hicieran en una clínica al día siguiente. Son reseñas reconstruidas de fragmentos de búsqueda, sin acceso al texto completo, y muestran una queja recurrente, no viral [F-347] [F-348]. En cambio, el plan con telesalud como primera puerta de Priority Health reportó una satisfacción de 4,8 sobre 5 entre quienes respondieron, según cifras de la propia aseguradora citadas en prensa [F-350].

### Pista de negocio: el ahorro existe, pero lo decide el pagador

11. **El ahorro potencial de dirigir pacientes a proveedores más baratos es grande.** Un estudio de Harvard sobre casi 700.000 afiliados comerciales de California (Desai y colegas, 2019, revisado por pares, datos de 2013-2014) calculó que mandar a cada paciente a un proveedor de precio mediano ahorraría 42% en laboratorio, 45% en imágenes y 15% en equipo médico duradero [F-352]. Un caso anónimo publicado en un medio afín a vendedores de triage reporta que las visitas a emergencias bajaron de 242 a 192 por cada 1.000 trabajadores, con un costo de triage de unos US$30 frente a US$1.200-1.400 por visita a emergencias. Sirve como orden de magnitud, no es verificable [F-354].

12. **La telesalud bien medida puntúa igual o mejor que la presencial.** Un estudio pediátrico revisado por pares (Gotthardt y colegas, 2024), con la encuesta estandarizada Press Ganey, dio 94,9% a las videoconsultas frente a 92,5% a las presenciales, con mejor nota en acceso [F-355]. Oscar Health reportó en su informe anual a la SEC de 2024 una puntuación de recomendación de 66 y 1,68 millones de miembros (+61% en un año). Esa puntuación es una métrica propia, no auditada [F-351].

13. **Babylon Health no cayó por el rechazo de los pacientes, sino porque su pagador no renovó.** Prensa especializada que cita documentos de quiebra reporta pérdidas de US$212-274 millones en 2022. El golpe final fue que la aseguradora Centene, cerca de la mitad de sus ingresos, no renovó el contrato. La operación británica se vendió por £500.000, frente a una valuación de US$4.200 millones en 2021 [F-358]. Esto completa lo dicho arriba sobre su falla clínica: validar la precisión no basta si quien paga no ve el retorno.

### Qué cambia para este modelo

Lo más firme, con estudios revisados por pares, es que el triage remoto puede bajar costos y visitas a urgencias de forma segura en una parte de los casos [F-329] [F-330] [F-331]. Pero ninguno de esos estudios se hizo en una aseguradora privada ni en Perú. Lo más sensible es la confianza: si el afiliado lee la derivación a farmacia como una forma de ahorrar a su costa, el patrón de EE.UU. sugiere reversiones y presión regulatoria, que en Perú pasaría por INDECOPI, el ente de protección al consumidor [F-336] [F-343] [F-345]. Esto es una deducción por analogía, no un hallazgo local.

La acción concreta es agregar al piloto dos medidas: cuántos derivados terminan igual en urgencias y fueron mal clasificados, como en el estudio de NHS 111 [F-333], y cuántos sienten que el sistema los "rebotó" sin resolverles. La segunda pregunta se puede sumar a las de alcance y efectividad del §3.

### Actualización 2026-12-25: verificadores de síntomas y consulta virtual

*Fuentes F-1386 a F-1388, F-1427 y F-1428, que llegaron al cerebro por retos de El Lobo a sus tesis sobre triaje y
telesalud. Los dos estudios británicos de triaje telefónico (F-1425, F-1426) están en los aportes de El Lobo, abajo.*

- **Los verificadores de síntomas aciertan poco y derivan de más.** Una revisión sistemática de 27 estudios encontró
  que la precisión diagnóstica varía entre sistemas y en general es baja; el triaje por algoritmo es más cauto que el de
  profesionales y casi no hay datos de si los pacientes siguen el consejo (F-1386, BMJ Open). Una auditoría de 23
  verificadores con 45 casos simulados dio consejo de triaje apropiado entre 33% y 78% de las veces, con tendencia a
  mandar a consulta cuando bastaba el autocuidado (F-1388, BMJ, casos simulados).
- **Un servicio digital atrae a los sanos y no carga con los complejos.** La evaluación de Babylon GP at Hand encontró
  pacientes más jóvenes, sanos y acomodados, que consultaban más que lo comparable, con mayores y complejos
  subrepresentados; recomendó cambiar el pago porque el servicio no cargaba con su costo (F-1387, evaluación
  independiente leída por prensa).
- **La consulta virtual ahorra por episodio, pero no siempre en total.** En afiliados de una aseguradora privada de
  EE. UU., el episodio que empezó por atención virtual costó entre 9% y 33% menos en 12 de 16 enfermedades agudas
  comunes (F-1427, observacional con ponderación). En Suecia, con asignación casi aleatoria, quien pasó a consulta en
  línea fue más a urgencias y a consultas presenciales en los primeros 30 días; el ahorro total fue modesto y se
  concentró en pacientes sin urgencias ni hospitalizaciones previas (F-1428, documento de trabajo).

**Qué cambia para este modelo.** Junto con el triaje telefónico británico, que repartió el trabajo sin reducirlo
(F-1425, F-1426), esta evidencia matiza la idea de que un triaje digital ahorra por sí solo. Un triaje que deriva de más
suma consultas, y uno que atrae solo a los sanos parece barato sin serlo. Para el piloto, conviene medir el gasto total
por afiliado a 30 días, no solo el costo de la primera consulta, y comparar quién usa el canal con quién no lo usa.

---

## Actualización 2026-10-25: cuántos peruanos compran medicamentos sin receta

La cifra oficial más usada es de la encuesta nacional de usuarios de salud del INEI (ENSUSALUD 2015): 54,8% compró
medicamentos sin receta, según prensa que la cita [F-1056] (rigor D; un artículo académico reporta 84,8% para la misma
encuesta y la diferencia no está explicada). Eso hace inverosímil el "uno de cada cinco" que circula. Para el modelo de
farmacias, usar el dato del INEI con su año y verificarlo en el informe original antes de presentarlo.

## 🐺 Aportes de El Lobo

> Hallazgos que la rutina diaria de El Lobo agregó al leer una fuente. Cada línea dice el rigor y cómo se leyó; no reemplaza el análisis del nodo. Registro: `research/lobo/aportes_mu.md`.

- **2026-12-24 · F-1425 (A) · leído en resumen oficial:** En un ensayo con 20.990 pacientes de 42 consultorios británicos, el triaje telefónico por enfermera subió 48% los contactos por paciente en 28 días y el costo quedó igual al de la atención habitual (unas £75): poner un triaje delante de una consulta común reparte el trabajo, no lo reduce.
- **2026-12-24 · F-1426 (A) · leído en resumen oficial:** En su primer año, el piloto de la línea de triaje NHS 111, con operadores sin formación clínica y apoyo de enfermeras, no redujo las visitas a urgencias en Inglaterra y las salidas de ambulancia subieron 2,9% frente a las zonas de control.
- **2026-12-24 · F-1318 (B) · leído en resumen oficial:** En una revisión de 37 estudios de triaje en farmacia, el farmacéutico y el médico coincidieron en el problema del paciente entre 70% y 97,6% de las veces cuando había guía o protocolo; sin guía, las preguntas al paciente a menudo no alcanzaban.

## Conexiones

- [[diseno-servicios-politicas-salud|Diseño de servicios, políticas públicas y salud: qué impacto está medido]] — nodo de dominio del diseño (2026-10-25): diseño de servicios de salud aplicado al modelo de farmacias.
- [[diseno-social-participativo|Diseño social, participativo y especulativo: qué impacto está medido]] — nodo de dominio del diseño (2026-10-25): participación de comunidades en salud (inferencia).
- [[fenomeno-el-nino-impacto-personas|Fenómeno El Niño: impacto en la vida de las personas]] — las
  olas de diarrea, dengue y malaria asociadas a El Niño (su §3.2) son picos de demanda de atención
  primaria y farmacia en el norte: caso de estrés para este modelo.
- [[mecanismos-seguros-salud|Mecanismos de seguros de salud]] — este node es el diseño concreto
  para Perú; ese node aporta el marco global de mecanismos (capitación, atención primaria,
  Singapur/NHS) que valida y matiza este diseño (ver su §3 y su síntesis §4).
- [[seguros-comportamiento-mundo-peru|Comportamiento y mercado global de seguros]] — §1.2-1.3 y
  §2 de ese node (confianza, sesgos conductuales) sustentan las decisiones de diseño de este
  documento.
- [[glosario-seguro-salud-peru|Glosario de seguro de salud en Perú]] — vocabulario base para la
  comunicación del flujo con usuarios finales.
- [[tendencias-diseno-innovacion|Tendencias en diseño e innovación: qué tiene impacto real y qué es propuesta]] — comparten la evidencia sobre el sesgo de automatización, la tendencia a aceptar lo que sugiere el sistema (F-60, F-61); ese nodo la usa para juzgar el diseño de interfaces con IA.
- [[palancas-captura-valor-seguros|Palancas de captura de valor en una aseguradora]] — ese nodo usa esta evidencia para estimar cuánto valor mueve cada palanca y cómo medirlo
