# Transformación de procesos de Salud Colectiva (RIMAC) — primer análisis de dolores del AS IS interno

> **🔒 Privacidad RIMAC · riesgo alto.** Información interna de RIMAC. En Pregúntale a Mu solo se ve con el código del ojo. Motivo: Análisis de dolores construido con entrevistas y sesiones internas de RIMAC: nombres y roles de colaboradores, cuentas de clientes, incidentes y cifras de la operación de salud colectiva. Registro: `research/fuentes/privacidad_rimac.md`.


> **Versión:** v1.1 · **Fecha:** 2026-12-09 · **Clasificación:** conocimiento interno RIMAC; no circular fuera del equipo.
> **Alcance:** el proyecto nació para transformar la **emisión** y hoy abarca los **procesos y operaciones de salud
> colectiva** completos: oferta, configuración, emisión, servicio en vigencia, facturación, cobranza y conciliación, en
> EPS (planes médicos, SCTR Salud) y AMC (regular, oncológico colectivo, FOLA).
> **Evidencia:** 5 entrevistas individuales (11, 17, 18 y 23 de noviembre y 7 de diciembre de 2026), 4 sesiones de
> validación del AS IS (noviembre de 2026), un diagrama AS IS de 2023 y 5 documentos de síntesis del equipo.
> **v1.1 (2026-12-09):** suma la entrevista a [Jefa de la operación con Marsh], jefa de la operación con Marsh. Agrega dos dolores (D11
> comunicación interna, D12 la operación se come la relación), amplía D9 con la tarificación de renovación frente a
> Pacífico y refuerza D3, D5 y D8. Incluye el contraste con el segundo cerebro (§5): evidencia externa y
> regulatoria que explica o pone en duda lo que dicen las entrevistas. Índice y transcripciones en
> `research/_fuentes_internas/rimac-salud-colectiva/00_indice.md`.

## Cómo leer este documento

- **Todo es voz interna.** Hablan gerencias, jefaturas y operadores de RIMAC. Todavía no hablan empresas, brokers,
  asegurados, TI, Postemisión, implants ni el soporte de Cobranza. [Jefa de la operación con Marsh] habla del broker y del cliente, pero desde
  RIMAC.
- **Las cifras son reportes de sesión.** Nadie revisó logs ni expedientes. Algunas cifras no cuadran entre sí (ver §6).
- **Fuerza de la evidencia.** *Fuerte*: lo cuentan tres o más personas de áreas distintas, con casos. *Media*: dos
  personas, o una con caso documentado. *Débil*: una sola voz.
- **Perspectivas.** Cada dolor indica a quién le cuesta: **A** aseguradora, **E** empresa cliente (RR. HH., finanzas,
  colaboradores), **B** broker.
- **Qué agrega este análisis.** El informe «Tres voces» (19-nov) y el anexo del MD madre ya analizaron cada fuente por
  separado. Aquí se cruzan por primera vez las ocho voces con las entrevistas de [Subgerente comercial de Empresas] (23-nov) y [Jefa de la operación con Marsh]
  (7-dic) y con el diagrama de 2023.

## 1. Resumen ejecutivo

**Tesis.** Los dolores no nacen en emisión. Nacen en la venta y en los traspasos, y se pagan en el día 1 de vigencia, en
la primera factura y en la cobranza. RIMAC vende un contrato a medida y lo opera como una fábrica estándar. Lo que el
proceso no captura, lo absorben personas, Excel y escalamientos.

Nueve hallazgos:

1. **La promesa comercial se pierde en el traspaso.** El 2.25%, la validación previa a la factura, la orden de compra, el
   oncológico vendido en paquete y las condiciones de personas clave no tienen un campo donde viajar. Aparecen recién en
   la implementación o en la primera factura. *Fuerte · A, E, B.*
2. **En venta nueva, el día 1 de vigencia falla de forma sistemática.** [Subgerente comercial de Empresas] ganó tres cuentas en noviembre y las tres
   tuvieron problemas de emisión. En una, 310 colaboradores nuevos estuvieron 11 días sin cobertura. En otra, el
   oncológico seguía sin emitirse una semana después. Se enteraron cuando un asegurado estaba en la puerta de la clínica.
   *Fuerte · E, A.*
3. **Nadie es dueño del proceso de punta a punta.** Una solicitud pasa por cinco o seis estaciones. Cada una tiene su
   propio acuerdo de nivel de servicio y nadie ve el estado completo. Un error en un paso se corrige recorriendo cinco
   pasos. Entre Comercial y las áreas de soporte (Legal, Producto, Cobranzas, Reembolsos) no hay acuerdo de nivel de
   servicio: la respuesta depende del cargo de quien pide. *Fuerte · A, B.*
4. **RIMAC entrega documentos que el cliente no puede pagar.** Una factura por cada movimiento, sin compensar altas y
   bajas, y los productos del mismo cliente salen por canales distintos. El cliente programa el pago con el paquete
   completo: una factura de S/ 200 mil quedó retenida por otra de S/ 20 mil. *Fuerte · E, B, A.*
5. **Buena parte de la cartera vencida no es deuda.** Son errores de emisión, facturación o aplicación del pago que
   reaparecen como morosidad. Rehacer una factura reinicia el plazo de 30 días. Una regla de anulación mal especificada
   anuló pólizas en noviembre y obligó a rehabilitarlas a mano. *Fuerte · A, E.*
6. **Los sistemas ponen el techo y el conocimiento está concentrado.** El sistema de configuración falla con cuentas
   complejas. El core tiene un tope de 1,000 cuentas por descarga y rechaza la letra Ñ. Las mejoras quedan estancadas en
   tickets. *Media-fuerte · A.*
7. **Los mismos dolores ya estaban escritos en 2023.** El diagrama AS IS de ese año registra el input variable, la trama
   manual, el workflow que no se puede editar y los endosos que quedan sin facturar. El problema no es la falta de
   diagnóstico, sino la falta de dueño y de medición. *Media · A.*
8. **Las decisiones se ejecutan antes de avisar.** Cambios al programa de crónicos, anulaciones masivas y factores de
   tarificación llegan al equipo comercial después de que el cliente los sufre. [Jefa de la operación con Marsh] le pone «un cero de nota» a la
   comunicación interna. *Media-fuerte · A, E, B.*
9. **La renovación se juega con desventaja y sin tiempo para la relación.** RIMAC sale con ajustes mucho más altos que
   Pacífico y explicó la causa a Comercial meses después de despachar las propuestas. Cuatro cuentas de unos S/ 25
   millones están en riesgo. Mientras tanto, la operación consume el tiempo que antes iba a fidelizar. *Media · A, B.*

**Lo que implica para el To Be.** La consigna del proyecto es automatizar solo lo que agrega valor. Buena parte del
trabajo manual de hoy existe para tapar un defecto previo. Esto incluye copiar PDF, convertir tramas a TXT, cruzar Excel
de cartera y revertir facturas. Ese trabajo se **elimina en el origen**, no se automatiza.

## 2. Los dolores, uno por uno

### D1 · La promesa viaja sin contenedor

- **Qué se reporta.**
  - Configuración recibe un checklist del que, según [Analista de Configuración de planes], «buena parte de la información no es completa».
  - [Jefa comercial de Adquisición de Empresas] descubre el 2.25% y la cobertura especial de un gerente general recién en la implementación.
  - [Gerente de Producto de Salud Colectiva] y [Responsable de Facturación EPS y AMC] describen cuentas que validan la población antes de la factura o piden orden de compra.
  - [Gerente de Pagos y Operaciones Empresa] cuenta un caso: el broker prometió subir la factura al portal del cliente y RIMAC terminó haciéndolo con una
    excepción de Gerencia General.
  - [Subgerente comercial de Empresas] compromete flujos para pacientes crónicos que nadie sabe dibujar.
  - El diagrama de 2023 ya decía que «el input de la información llega de maneras muy variables».
- **Dónde nace / dónde duele.** Nace en la cotización y la adjudicación. Duele en configuración, en la primera
  liquidación (ventana del día 20 al último día hábil), en la cobranza y en la relación con RR. HH.
- **Mecanismo.** No hay un objeto que comercial, operaciones y cobranza lean igual. Quien promete cobra el beneficio,
  porque gana la cuenta. Quien cumple paga el costo: el retrabajo, la excepción o el fin de semana.
- **Evidencia.** Fuerte: 4 entrevistas, sesiones de configuración y facturación, y el diagrama de 2023.

### D2 · El día 1 de vigencia: cinco días, todos a la vez

- **Qué se reporta.**
  - El concurso normativo de venta nueva cierra cinco días antes de la vigencia. Varios cierran el mismo día y los
    clientes confirman entre el 25 y el 28 ([Gerente de Producto de Salud Colectiva]).
  - La trama llega el 30 o el 31 ([Jefa comercial de Adquisición de Empresas]).
  - Emisión estima que tres de cada cinco tramas traen inconvenientes. Los nombres con Ñ se afilian a mano desde una
    migración.
  - El oncológico sale después de la EPS porque son dos razones sociales y se prioriza la EPS ([Gerente de Producto de Salud Colectiva], [Subgerente comercial de Empresas]).
  - [Subgerente comercial de Empresas] da tres casos de noviembre:
    - La EPS de una cuenta grande se emitió a tiempo solo porque ella y un comercial persiguieron la prioridad.
    - Otra cuenta se emitió una semana tarde.
    - Una ampliación de 310 personas se emitió el 11, con vigencia retroactiva al 1. Se cobra desde el 1 aunque no hubo
      cobertura.
- **Dónde nace / dónde duele.** Nace en el calendario normativo, en el broker y en la aseguradora saliente. Duele en el
  colaborador que llega a la clínica y figura «anulado», y en RR. HH., que recibe la queja.
- **Costo oculto.** Pases de atención y cartas de garantía sin sistema, con llamadas a clínicas un sábado.
  - [Subgerente comercial de Empresas] advierte un **riesgo regulatorio**: la demora en sí no se sanciona, pero sí el perjuicio a un paciente que no
    recibió atención.
  - El cliente queda insatisfecho incluso cuando nadie fue a la clínica, porque «el cliente se dio cuenta».
- **Capacidad.** [Subgerente comercial de Empresas] plantea la pregunta que nadie ha medido. Su meta de venta equivale a unos 4,000 usuarios nuevos y
  «con 2,000 no puedo». La capacidad se planifica en soles de prima, pero el trabajo lo consumen los afiliados y los
  trámites.
- **Evidencia.** Fuerte: [Jefa comercial de Adquisición de Empresas], [Gerente de Producto de Salud Colectiva], [Subgerente comercial de Empresas] y la sesión de emisión.

### D3 · Un proceso partido en estaciones, sin dueño ni trazabilidad

- **Qué se reporta.**
  - **[Subgerente comercial de Empresas]:** cinco o seis estaciones crean un plan, cada una con su ANS, y algo que podría tomar dos días toma una
    semana. Desde el workflow solo ve en qué área está la solicitud, no si está detenida, negada o anulada. Para ella,
    «liquidación, facturación y cobranza son tres entes [y] ninguno sabe del otro».
  - **[Analista de Configuración de planes]:** el Workflow Salud solo sirve para EPS. AMC, FOLA, oncológico y las excepciones de EPS entran por un Back
    Office de trámites independientes. El supervisor asigna los trámites a mano desde un Excel.
  - **Cobranza:** Facturación no sabe cuántas facturas llegan al cliente.
  - **[Jefa de la operación con Marsh]:** «las áreas de soporte no dan soporte». Comercial depende de Unidad de Negocio, Producto, Legal,
    Operaciones, Reembolsos y Cobranzas sin acuerdos de nivel de servicio. Con un pago no aplicado y la póliza
    bloqueada, alguien de Comercial tiene que «pararse e ir a buscar» a la persona de Cobranzas. Pide que cada área
    «se haga owner del problema».
- **Mecanismo.** La experiencia del cliente reproduce la estructura interna: dos razones sociales, dos puertas de entrada
  y equipos por etapa. Cada área optimiza su tramo y el resultado para el cliente no tiene dueño. Una cuenta ganada en
  noviembre se rescató gracias a que [Subgerente comercial de Empresas] «atiende teléfonos».
- **Evidencia.** Fuerte: [Subgerente comercial de Empresas], [Gerente de Pagos y Operaciones Empresa], [Jefa de la operación con Marsh], las sesiones de configuración y cobranza, y el diagrama de 2023, donde
  el workflow «no permite involucrar a más de una persona».

### D4 · Documentos que no sirven para pagar

- **Qué se reporta.**
  - Cada endoso genera su propia factura, y un cliente puede recibir cinco o seis al día ([Analista de Cobranza], [Supervisora de Cobranza]).
  - En el mes de renovación no se compensan altas y bajas: sale una factura y una nota de crédito por separado ([Gerente de Pagos y Operaciones Empresa]).
  - La EPS se factura en masa al inicio del mes. FOLA y oncológico van por el canal de Rímac Seguros, con «facturas
    adelantadas» que tardan cuatro o cinco días.
  - Se negoció con un corredor grande un calendario de dos cortes, el que usa el mercado: masiva el día 1 y endosos el
    20 o 25. Hubo que retroceder porque el sistema no lo soportaba.
  - La masiva EPS debería cerrar en 5 días hábiles y hoy toma 6 o 7. El core tiene un tope de 1,000 cuentas por descarga
    y copiar los PDF toma 2.5 a 3 días.
  - El despacho automático lleva meses en un ticket ([Responsable de Facturación EPS y AMC]).
- **Del lado del cliente.** Registra las facturas una por una, deja algunas sin registrar y se atrasa ([Supervisora de Cobranza]). Programa el
  pago cuando tiene el paquete completo: una EPS de S/ 200 mil esperó por una FOLA de S/ 20 mil ([Analista de Cobranza]). Además debe
  subir los documentos a plataformas como el PLAME dentro de plazo ([Jefa de la operación con Marsh]).
- **Evidencia.** Fuerte: las sesiones de facturación y cobranza, [Gerente de Pagos y Operaciones Empresa], [Subgerente comercial de Empresas] y [Gerente de Producto de Salud Colectiva]. El impacto en la caja es
  directo.

### D5 · Cartera que no es deuda

- **Qué se reporta.**
  - [Analista de Cobranza]: «no es que no quiera pagar… hay que ordenar atrás un tema que nace en la emisión o en la facturación». Hay
    liquidaciones que no se facturan en el mes y llegan juntas al mes siguiente, lo que desordena la cobranza.
  - [Responsable de Facturación EPS y AMC]: cinco o seis de cada diez casos que llegan a Facturación son reversiones. Anular una factura toma 4 o 5
    días por la vía regular, más 3 días en Facturación, y el nuevo documento reinicia los 30 días.
  - [Supervisora de Cobranza]: un abono que no concilia vuelve el mes siguiente como deuda. La cartera tiene un día de rezago y no muestra
    saldos a favor, así que hay que verificar cada caso en el core antes de contactar.
  - [Gerente de Pagos y Operaciones Empresa]: la regla nueva de anulación contó los endosos como cuotas impagas. Hubo un fin de semana de rehabilitaciones
    manuales, y después «empezaron a buscar los culpables».
  - [Jefa de la operación con Marsh] cuenta el mismo episodio de fines de noviembre desde Comercial, con otra causa: Cobranzas sumó una
    liquidación impaga de 2021 a dos de 2026 para llegar a las tres que permite el contrato, y anuló una póliza, luego
    dos, tres y cuatro. Su equipo pasó un fin de semana completo dando pases de atención. «No revisaron, no
    coordinaron, no validaron qué impacto tenía.»
  - [Gerente de Producto de Salud Colectiva]: PYME es el segmento con más provisión de cobranza dudosa. El año anterior se hizo un estudio porque «faltaba
    plata en la caja».
- **Mecanismo.** Gestionar la cartera por saldo y antigüedad mezcla deuda real con errores internos. Para la empresa, que
  le cobren por un error de RIMAC o que pierda cobertura por él daña la confianza más que una demora.
- **Evidencia.** Fuerte: Cobranza, Facturación, [Gerente de Pagos y Operaciones Empresa], [Jefa de la operación con Marsh] y [Gerente de Producto de Salud Colectiva]. Las dos versiones de la causa del incidente no
  coinciden (ver §6).

### D6 · El sistema como techo

- **Qué se reporta.**
  - En el sistema de configuración (SAS), las cuentas complejas generan coberturas nulas y errores. Hay que empezar de
    nuevo o esperar a soporte ([Analista de Configuración de planes]).
  - Todo plan se crea copiando otro. El módulo base de coberturas está desactualizado.
  - El core de salud tiene tope de descargas, rechaza la Ñ y se volvió lento tras la migración a la nube.
  - El equipo de TI heredado responde «no se puede» sin explicar por qué ([Gerente de Pagos y Operaciones Empresa]).
  - El workflow no deja corregir los datos del cliente ni el contrato una vez iniciado el trámite (diagrama de 2023).
- **Cuidado.** La lectura sobre TI viene de una sola voz y en caliente, tras el incidente. TI todavía no fue escuchado.
- **Evidencia.** Media-fuerte.

### D7 · Configuración artesanal sobre una base que cambia cada mes

- **Qué se reporta.**
  - Los moldes estándar cambian todos los meses por altas y bajas de prestadores, redes y copagos ([Analista de Configuración de planes]).
  - Una cuenta compleja toma hasta dos días; una simple, de una a cuatro horas.
  - Si se renueva demasiado temprano, la carga de nuevos prestadores deja desfases que terminan en pases y autorizaciones.
  - Lo que se configura mal lo ve la clínica como verdadero y es lo que va a cobrar.
  - En renovación, elegir mal un código de plan mueve a toda una población. La misma persona que la configura hace la
    revisión final (sesión de emisión).
- **Evidencia.** Media: una voz principal por tramo, con [Subgerente comercial de Empresas], que confirma que la parametrización por capas retrasa a
  los equipos.

### D8 · Los héroes tapan el sistema

- **Qué se reporta.**
  - [Jefa comercial de Adquisición de Empresas] consigue prioridad por amistades de su etapa en brokers y escribe temprano porque a las cinco nadie responde.
  - [Subgerente comercial de Empresas] dice que hace falta «un recurso adicional para pedir que se le dé prioridad a un servicio que de por sí debería
    ser fluido».
  - Las PYME directas las gestionan una persona y dos analistas por correo: un descanso médico «reventó todo» ([Gerente de Producto de Salud Colectiva]).
  - El Hub de Soluciones EPS ya corrige la búsqueda del aprobador más favorable, aunque puede volverse el nuevo cuello de
    botella.
  - [Jefa de la operación con Marsh]: «hemos caído en una mala práctica en donde para que algo se agilice yo tengo que intervenir». Si una
    administradora pide algo urgente a Legal, debería recibir la misma prioridad que su jefa. Dos casos:
    - El cuestionario anual de Microsoft (seguridad de la información, datos personales, cumplimiento) cambió este año.
      [Jefa de la operación con Marsh] pidió ayuda a las áreas a inicios de octubre y el 12 de noviembre, su plazo, el documento no estaba.
    - Con BBVA hay reunión cada dos meses: primero de indicadores y luego con el gerente de RR. HH. La presentación
      debe salir el día 2 para una reunión del día 5, y sale el 4 a medianoche. [Jefa de la operación con Marsh]: «como imagen de compañía, sobre
      todo con el BBVA, que es nuestro primo hermano, no debería pasar».
  - Las ausencias por salud en un equipo pequeño se sienten de inmediato en el nivel de servicio ([Jefa de la operación con Marsh]).
- **Mecanismo.** El arreglo resuelve el caso y esconde la causa. El nivel de servicio depende de quién escala.
- **Evidencia.** Fuerte.

### D9 · La renovación se juega con desventaja

- **Qué se reporta.**
  - Se cotiza con un censo recortado, sin los mayores de 50, y el ajuste de edad aparece al renovar. El broker lo usa para
    llevarse la cuenta ([Jefa comercial de Adquisición de Empresas]).
  - Tras dos años de ajustes, el cliente espera 0% o la inflación ([Gerente de Producto de Salud Colectiva]).
  - **[Jefa de la operación con Marsh]:** hasta hace poco RIMAC y Pacífico tarificaban parecido (propuesta de 15 y piso de 10 contra 16 y piso de
    9 u 11). Desde el año pasado, la diferencia es grande:
    - RIMAC propone 40% de ajuste y Pacífico 15%.
    - En Manpower (unos S/ 5 millones de prima), Pacífico ofrece 1% y el piso de RIMAC es 8.5%. El equipo corporativo
      del cliente respondió que con 8.5 no puede renovar.
    - Una cuenta que renovó en 0% tres años seguidos tuvo un caso de alto costo: RIMAC salió con 46% y va en 27%, aún
      lejos de la competencia.
    - Cuatro cuentas, que suman unos S/ 25 millones, están «en la cuerda floja».
    - América Móvil, cuenta grande de otro equipo, se dejó ir este año tras cinco años de pérdidas.
  - **La causa llegó tarde.** RIMAC usa una reserva por siniestros no reportados (IBNR) de 10% y Pacífico de 2%, según
    [Jefa de la operación con Marsh]. Se debe a que RIMAC pasó de auditar una muestra de facturas de clínicas a auditar el 100%, con apoyo de IA.
    Las renovaciones se despacharon en julio y Comercial recibió la explicación hace un mes. El cliente la lee así:
    «estoy pagando las consecuencias de una mala gestión de control del gasto».
- **Mecanismo.** La rentabilidad se defiende con factores de tarificación que el canal no puede explicar a tiempo. El
  buen servicio no compensa la brecha de precio: «esa es parte de la labor de la compañía, no es algo extraordinario».
- **Evidencia.** Media. Las cifras de [Jefa de la operación con Marsh] son de una sola voz y hay que validarlas con Suscripción o Actuarial. Es relevante porque, según [Gerente de Producto de Salud Colectiva], la renovación pesa mucho más que la venta nueva: unos 40
  millones de venta nueva al año frente a una cartera de unos 1,700.

### D10 · No hay onboarding para RR. HH. ni para los colaboradores

- **Qué se reporta.**
  - No existe un proceso estándar de bienvenida.
  - No hay correos de los asegurados para entregarles el plan.
  - Los pacientes crónicos que migran no tienen un flujo definido ([Subgerente comercial de Empresas]).
- **Por qué importa.** Salud colectiva tiene dos usuarios: el decisor (RR. HH., finanzas o gerencia general) y el
  colaborador, que **vota** en la elección de EPS. Según [Subgerente comercial de Empresas], buena parte de ellos tiene entre 40 y 55 años y no se
  autogestiona. Para que vuelvan a votar por RIMAC, la información tiene que ser clara y llegar por varios canales.
  Coincide con la votación que describe [Jefa comercial de Adquisición de Empresas] y con las barreras de salida que plantea [Gerente de Producto de Salud Colectiva]. [Jefa de la operación con Marsh] agrega que las
  implants nacieron como «voceras» de los beneficios de RIMAC en el cliente (crónicos, médico virtual, médico a
  domicilio) y hoy están dedicadas a resolver problemas operativos.
- **Evidencia.** Media: dos voces directas y dos indirectas.

### D11 · Comunicación interna: las decisiones llegan después del cliente

- **Qué se reporta ([Jefa de la operación con Marsh]).**
  - El programa de crónicos (Cuídate) cambió el año pasado para ser más costoeficiente y Comercial no fue avisado.
  - Las anulaciones de fines de noviembre se ejecutaron sin coordinar con Comercial (ver D5).
  - La explicación de los factores de renovación llegó meses después de despachar las propuestas (ver D9).
  - Comercial no sabe quién es quién en el equipo de Salud ni quién hace qué. Llega una doctora nueva al programa de
    crónicos y nadie lo informa.
  - Falta acordar qué se le cuenta al broker: «me conviene decirle esto para que sea mi aliado, o me quedo callado y el
    broker, con la experiencia que tiene, se va a dar cuenta».
- **Mecanismo.** [Jefa de la operación con Marsh] no discute las decisiones, sino que no se comuniquen a tiempo. «Ejecutan algo y luego revienta
  la bomba»: la primera línea se entera por el cliente y paga con disculpas y fines de semana.
- **Dónde nace / dónde duele.** Nace en las áreas que deciden (Producto, Salud, Cobranzas, Suscripción). Duele en
  Comercial, en el broker y en la relación con RR. HH.
- **Evidencia.** Media-fuerte: una voz con tres casos, y el equipo entrevistador dice que el tema «se repite
  constantemente». Se cruza con D5 (incidente de anulaciones) y D9 (factores de renovación).

### D12 · La operación se come la relación

- **Qué se reporta ([Jefa de la operación con Marsh]).**
  - La función del equipo debería ser renovar y fidelizar. Hoy ve sobre todo facturas mal emitidas, configuraciones
    tardías y errores del broker.
  - Como administradora, antes tenía tiempo de presentar siniestralidad, novedades y consumo de beneficios a los
    principales clientes. Con una carga parecida, hoy «el tiempo nos gana».
  - El equipo tiene seis administradoras (una se sumó hace tres meses) y cinco ejecutivas de servicio. Dejó de atender
    a Lockton, las cuentas del Estado y el CAU.
  - La ejecutiva de servicio «ve todo»: no hay especialistas por proceso. El broker sí los tiene: ejecutivos internos y
    entre 100 y 120 implants, a veces dos por cliente (uno de cara al asegurado y otro de back office).
  - RIMAC tiene implants en Repsol, BBVA, Cálidda, Antamina e Intercorp (InRetail). Antamina paga unos S/ 60 millones
    de prima anual, tiene todas sus pólizas en RIMAC (SCTR, Vida Ley, EPS, FOLA) y recién tiene dos personas destacadas
    en la mina desde hace año y medio, como parte de la oferta para retenerla en un concurso. Antes la atendía una sola
    ejecutiva de servicio. Las implants pasaron de Comercial a Salud hace unos dos años. Dependen de la administradora aunque llevan una sola cuenta. [Jefa de la operación con Marsh] pide más
    capacitación, autonomía y empoderamiento.
  - Desde 2021 la misma jefatura lleva fidelización y venta nueva. Se pierden oportunidades de venta porque la
    propuesta no llega a tiempo o se va en idas y vueltas para calibrar el margen.
- **Mecanismo.** Cada defecto de D1 a D5 vuelve a Comercial como trabajo operativo. El tiempo que antes iba a
  demostrar valor, justo lo que hoy podría compensar la brecha de precio de D9, se gasta en apagar incendios.
- **Evidencia.** Media: una voz con detalle de estructura; coincide con D8 ([Subgerente comercial de Empresas], [Jefa comercial de Adquisición de Empresas]) y con la carga de PYME directa
  ([Gerente de Producto de Salud Colectiva]).

## 3. Mapa: dónde nace y dónde se manifiesta

| Dolor | Nace en | Se manifiesta en | A | E | B | Evidencia |
| --- | --- | --- | :-: | :-: | :-: | --- |
| D1 Promesa sin contenedor | Cotización, adjudicación | Configuración, primera factura, cobranza | ● | ● | ● | Fuerte |
| D2 Día 1 de vigencia | Calendario normativo, trama, capacidad | Clínica, RR. HH., pases | ● | ● | ○ | Fuerte |
| D3 Sin dueño ni trazabilidad | Diseño organizacional, dos puertas | Todas las etapas | ● | ○ | ● | Fuerte |
| D4 Documentos no pagables | Reglas de facturación, sistema | Programación de pago del cliente | ● | ● | ● | Fuerte |
| D5 Cartera que no es deuda | Emisión, facturación, aplicación | Cobranza, caja, confianza | ● | ● | ○ | Fuerte |
| D6 Sistema como techo | Sistemas heredados | Configuración, emisión, facturación | ● | ○ | ○ | Media-fuerte |
| D7 Configuración artesanal | Moldes mensuales, SAS | Clínica, renovación | ● | ● | ○ | Media |
| D8 Héroes | Ausencia de señal de prioridad | Servicio por lotería | ● | ● | ● | Fuerte |
| D9 Renovación con desventaja | Metas de venta, censo, factores de tarificación | Fuga de cuentas en renovación | ● | ● | ● | Media |
| D10 Sin onboarding | Fin de la venta | Votación y experiencia del colaborador | ○ | ● | ○ | Media |
| D11 Comunicación interna | Áreas que deciden sin avisar | Comercial, broker, RR. HH. | ● | ● | ● | Media-fuerte |
| D12 La operación se come la relación | Defectos D1-D5, estructura del equipo | Renovación, venta nueva, implants | ● | ○ | ● | Media |

● impacto directo · ○ impacto indirecto o no reportado

## 4. Lectura transversal

1. **Aguas arriba se crea, aguas abajo se paga.** Siete de los doce dolores nacen antes de emisión: en la cotización, en
   la promesa, en el calendario o en el traspaso. Mejorar emisión sola deja intacto el origen. [Gerente de Pagos y Operaciones Empresa] lo resume:
   mejorar la pantalla del broker sin tocar lo de adentro «no es la mascarita».
2. **Se mide la etapa, nadie mide el resultado.** Hoy se cuentan minutos por inclusión, días de masiva y prima. Nadie
   mide los cuatro hitos que vive el cliente:
   - afiliados activos el día 1 con el plan correcto;
   - primera factura utilizable;
   - paquete completo para pagar;
   - pago aplicado.

   El MD madre ya los propone como métricas.
3. **«Apto», «enviado» y «abonado» parecen cierres, pero no lo son.** Un afiliado apto puede seguir sin estar activo. Una
   factura enviada puede no estar registrada para pagar. Un pago abonado puede no estar aplicado. Cada equipo cierra su
   estado y el cliente queda en el hueco entre dos estados.
4. **La capacidad se planifica en soles y se consume en personas.** La meta comercial se fija en prima, pero el trabajo lo
   generan los afiliados, los movimientos y las tramas. Cuentas de prima alta por persona esconden carga operativa.
5. **Persistencia.** Los dolores del diagrama de 2023 siguen en 2026. [Gerente de Producto de Salud Colectiva] recuerda además una reorganización anunciada
   que no se ejecutó. Hay riesgo de escepticismo, y conviene entregar victorias visibles temprano.
6. **La información viaja más lento que las decisiones.** Una regla de anulación, un cambio en el programa de crónicos
   y un factor de tarificación se aplicaron antes de que lo supiera quien da la cara al cliente. Es el mismo patrón de
   D1 en sentido inverso: allí la promesa comercial no llega a Operaciones; aquí la decisión de Operaciones, Salud o
   Suscripción no llega a Comercial.
7. **El trabajo de la primera línea depende del cargo.** Varias voces ([Jefa comercial de Adquisición de Empresas], [Subgerente comercial de Empresas], [Jefa de la operación con Marsh]) cuentan que algo se mueve
   cuando escala una jefatura. Sin acuerdos de servicio internos, la prioridad la fija la jerarquía y no el cliente.

### Relación con las hipótesis del estudio (plan JTBD y desk research)

| Hipótesis | Lectura con la evidencia interna |
| --- | --- |
| H2 · Los dolores se concentran en suscripción, emisión y renovación | **Parcial.** Se concentran en los **traspasos** y se extienden a facturación y cobranza, que el plan trataba como efecto indirecto. |
| H6 · Los movimientos en vigencia generan reprocesos en facturación y cobranza | **Respaldada internamente** (D4, D5). Falta la voz del cliente. |
| H7 · Soluciones paralelas (Excel, correo, WhatsApp) | **Respaldada del lado interno:** Excel de asignación, de cartera y de facturación, correos y Teams. Del lado del cliente aún no hay evidencia. |
| H8 · Poca visibilidad de la empresa en cuentas intermediadas | **Ampliada:** el broker participa en 19 de los 48 pasos del AS IS, incluida la facturación y la cobranza. [Jefa de la operación con Marsh] añade que el cliente también escribe directo a Comercial cuando ya hay relación. |
| H9-H10 · El broker evalúa el esfuerzo operativo y su imagen ante el cliente | **Señales indirectas:** brokers chicos piden integración; un broker grande no pudo ordenar su calendario por el sistema de RIMAC. Según [Jefa de la operación con Marsh], Marsh presiona por precio frente a Pacífico y está mejor organizado por proceso que RIMAC. Hace falta la voz del broker. |
| H12 · Persona natural vs. agencia | Sin evidencia interna nueva. |

## 5. Contraste con el segundo cerebro

Este apartado cruza los dolores con lo que el segundo cerebro ya tiene guardado: el desk research de emisión, el nodo de
palancas de captura de valor, el de mecanismos de seguros de salud y el de rentabilidad. Las fuentes llevan su código
del ledger (`research/fuentes/codice.md`). Casi todas se leyeron por resumen y vienen de otros mercados. **Sirven para
hacer mejores preguntas, no para cerrar conclusiones.**

**Conclusión.** El cerebro no contradice el análisis. Le agrega dos mecanismos peruanos que suben el peso de dos
dolores (las facturas con error y la renovación explicada tarde) y deja en duda una idea de [Jefa de la operación con Marsh]: que el buen servicio
no compensa la brecha de precio.

### 5.1 Lo que agrega claridad

| Dolor | Qué aporta el cerebro | Solidez | Qué cambia en la lectura |
| --- | --- | --- | --- |
| D4 Documentos no pagables | La empresa con EPS descuenta como crédito el 25% de sus aportes a EsSalud, con tope en el monto de la factura de la EPS. La planilla (T-Registro, PLAME) registra la afiliación a EPS de cada trabajador (F-1266) | Orientación oficial de SUNAT (B) y foro contable que cita la Ley 26790 (D); no se leyó la norma | 🧠 Un error de RIMAC en la factura puede costarle crédito tributario al cliente. Explica por qué espera el paquete completo para pagar y por qué [Jefa de la operación con Marsh] menciona el plazo del PLAME. Sube la exactitud de la factura de «reproceso» a «costo para la empresa» |
| D9 Renovación · D11 Comunicación | Las condiciones mínimas aprobadas por la SBS exigen avisar por escrito los cambios de la renovación con 45 días de anticipación y dan al menos 30 días para rechazarlos (F-1264) | Norma aprobada por el regulador (B); no se confirmó que aplique igual a todos los seguros de grupo | 🧠 Si un factor (la reserva de 10%) cambia la propuesta, la explicación a Comercial y al broker debe caber en esa ventana. La explicación tardía deja de ser solo un problema de relación: puede ser de cumplimiento. Validar con Legal |
| D9 Renovación | El costo médico global sube cerca de 10% al año entre 2024 y 2026, y el primer impulsor es la tecnología médica (F-88) | Encuesta de la industria a aseguradoras (sin rigor académico) | La presión de rentabilidad que describe [Jefa de la operación con Marsh] es coherente con el ciclo global; no es solo una decisión interna |
| D9 Renovación | En 2021 Lemonade presumió que su IA analizaba los reclamos y tuvo que retractarse tras acusaciones de discriminación (F-168) | Prensa (D) | 🧠 Al explicar el alza al broker y al cliente, conviene hablar de «pagar solo lo que corresponde» y no de «la IA revisa». Contar la IA como argumento puede volverse en contra |
| D1, D2 Datos del grupo | En el lanzamiento de HealthCare.gov (EE. UU., 2013) ~25% de los archivos de inscripción llegaba con errores y bajó a ~10% (F-1227). El cuello de botella del sector está en los datos del grupo, no en el acto de emitir (desk research) | Dato del regulador citado por prensa (D), antiguo | Da una referencia externa para el «tres de cada cinco tramas con problemas» de Emisión. Las definiciones no son comparables: sirve como orden de magnitud, no como meta |
| D3 Sin trazabilidad | En un caso de siniestros, los mensajes de estado proactivos bajaron 50% las llamadas para preguntar por el estado (F-1213) | Consultora, caso ilustrativo (C) | Apoya la idea de dar visibilidad del estado a Comercial y al broker, como la que pide [Subgerente comercial de Empresas]. Medirlo con línea base propia |
| D5 Cartera que no es deuda | La primera causa de desconfianza en las aseguradoras peruanas es que «no cumplen el servicio ofrecido» (47%) (F-1) | Encuesta de la SBS (B), a jefes de hogar de cinco regiones, no a empresas | 🧠 Anular la póliza de un cliente que sí pagó golpea justo esa causa. La relevancia es cercana: es otro tipo de cliente |
| D11 Comunicación interna | La comunicación interna se asocia a una conducta del personal más orientada al cliente (F-1214) | Revista arbitrada (A), pero correlacional | Respalda la dirección de D11. No hay ningún experimento que mida su efecto en satisfacción o retención |
| D12 La operación se come la relación | Aun la plataforma de beneficios más digital mantiene un equipo humano que empuja planes nuevos, renovaciones y cambios (F-1254). El intermediario persiste por razones estructurales, no por inercia (F-180), y en Perú la confianza sube cuando hay un corredor (F-1) | Avisos de empleo (D); paper canónico (A); encuesta SBS (B) | Digitalizar no elimina el rol de ejecutivas e implants: lo redefine. Invertir en la relación con Marsh tiene respaldo |
| D1, D12 Traslado de trabajo | Varias «eficiencias» de las aseguradoras mueven trabajo al cliente o al broker: la factura autoadministrada deja la conciliación a la empresa, y los portales donde el broker digita trasladan la carga (F-1278) | Mezcla de formularios de aseguradora y boletines (D) | Los errores del broker que menciona [Jefa de la operación con Marsh] pueden ser, en parte, trabajo que RIMAC le trasladó. Vigilarlo en el To Be |

### 5.2 Lo que queda en tensión

- **¿Retiene el servicio o manda el precio?** [Jefa de la operación con Marsh] dice que con 8.5% contra 1% el buen servicio no retiene: «es parte
  de la labor de la compañía». Lo externo apunta a lo contrario: el servicio lento es la primera razón por la que un
  empleador deja a su proveedor de beneficios (F-1206, encuesta de proveedor en EE. UU., leída por descripción, débil),
  y los clientes promotores renuevan unas 3,5 veces más que los detractores (F-1216, consultora, seguros generales).
  Retener por defecto sí tiene prueba causal en un mercado de salud (F-1211, revista arbitrada).
  - **Lectura:** las dos posiciones pueden ser ciertas a la vez. El servicio puede retener cuando la brecha de precio
    es chica y no alcanzar cuando es de siete puntos. Ninguna fuente lo mide para salud colectiva en Perú.

### 5.3 Lo que el cerebro no sabe

- Cómo tarifican la renovación de salud colectiva las aseguradoras peruanas, ni cuál es la práctica del mercado con la
  reserva por siniestros no reportados.
- Si un esquema de autoseguro administrado por una EPS está permitido. El cerebro solo sabe que las EPS responden a
  SUSALUD además de la SBS (F-1267).
- Si los acuerdos de servicio internos o el modelo de implants mejoran la retención. El desk research buscó
  estructuras de equipos de emisión y no encontró evidencia.
- **Camino:** validar las cifras de [Jefa de la operación con Marsh] con Suscripción; confirmar con Legal el plazo de aviso en seguros de grupo y
  el autoseguro; investigar con `/trinidad` la tarificación de renovación en salud colectiva en Latinoamérica.

## 6. Vacíos y cifras a confirmar

- **Voces que faltan:** empresas (RR. HH., cuentas por pagar), brokers por tamaño, asegurados, TI, Postemisión, soporte
  de Cobranza (aplicación y conciliación), PYME directa, implants, Suscripción o Actuarial (factores de renovación) y
  el equipo de Salud (programa de crónicos, gestoras).
- **Transcripciones que faltan:** [Gerente de Producto de Salud Colectiva] parte 1 con hablantes, [Gerente de Producto de Salud Colectiva] parte 2 y la sesión de alineamiento inicial.
- **Datos que faltan:** volumetría y rechazos de tramas por día del mes; porcentaje de afiliados activos el día 1;
  reversiones por causa; tiempo entre abono y aplicación. La dueña de esos datos es [Coordinadora de Emisión y Facturación].
- **Cifras que no cuadran:**
  - [Responsable de Facturación EPS y AMC] dice que la masiva cubre «el 80%». Sus propios números (9,670 masivas de 10,425 cuentas, 755 no masivas)
    darían cerca de 93% masiva y 7% no masiva.
  - [Gerente de Producto de Salud Colectiva] menciona 3 y 30 millones de venta presupuestada para AMC PYME.
  - [Subgerente comercial de Empresas] habla de 7 millones al mes y luego de 15 millones, ambos equivalentes a 4,000 usuarios.
  - Cobranza ubica el fin de la masiva hacia el día 10.
  - **Incidente de anulaciones de noviembre: dos causas.** [Gerente de Pagos y Operaciones Empresa] dice que la regla contó endosos como cuotas impagas.
    [Jefa de la operación con Marsh] dice que Cobranzas sumó una liquidación de 2021 a dos de 2026. Puede ser el mismo incidente con dos
    explicaciones, o dos fallas distintas.
  - **Cifras de renovación de [Jefa de la operación con Marsh]** (IBNR de 10% contra 2%, propuestas de 40% contra 15%, piso de 8.5 contra 1, S/ 25
    millones en riesgo, una cuenta de S/ 60 millones de prima): son de una sola voz. Validarlas con Suscripción.
  - **Tamaño del equipo Marsh:** «seis administradoras» y una más incorporada hace tres meses; no queda claro si son seis
    o siete.
- **Por validar con Legal o Cumplimiento: autoseguro de BBVA.** [Jefa de la operación con Marsh] dice que BBVA se maneja con un esquema de
  autoseguro, que «la ley no permite que una EPS administre un autoseguro», que existe desde hace años y que Pacífico
  tiene el mismo esquema con el BCP: «algo que se sabe pero que nadie lo menciona». Lo propone como caso de estudio
  porque BBVA es un cliente muy exigente que obliga a salir del manejo regular. Es una afirmación de una sola voz
  sobre un tema regulatorio: confirmar el esquema y su base legal antes de usarlo en entregables.

## 7. Próximos pasos sugeridos

1. **Medir los cuatro hitos del cliente** con datos de [Coordinadora de Emisión y Facturación]. Sin ellos, cualquier priorización se apoya en
   testimonios.
2. **Hacer un análisis sin culpables del incidente de anulaciones de noviembre.** Es el mapa más fresco de cómo una
   regla de negocio se traduce mal al sistema, y hoy hay dos versiones de la causa (Operaciones y Comercial).
3. **Rastrear tres casos de punta a punta:**
   - una venta nueva EPS con oncológico (los casos de [Subgerente comercial de Empresas] son candidatos);
   - una renovación con cambio de código de plan;
   - una cuenta que paga EPS junto con FOLA.
4. **Diseñar la ficha de particularidades** (D1) como primera victoria visible. Debe incluir el 2.25%, la validación
   previa, la orden de compra, las personas clave, los beneficios y el paquete multiproducto.
5. **Llevar al campo con clientes y brokers** las preguntas que la voz interna no puede responder:
   - qué vive RR. HH. el día 1;
   - cómo programa el pago cuentas por pagar;
   - cuánto esfuerzo le cuesta al broker cada trámite.
6. **Acompañar renovaciones reales** del equipo Marsh: cuatro de enero y una compleja de febrero (ver el punto 7). Primera sesión con
   [Jefa de la operación con Marsh] el jueves 10 de diciembre a las 3 p. m. en la Torre 2, para recorrer una renovación de enero.
7. **Entrevistar a quienes sugiere [Jefa de la operación con Marsh]:** [Administradora de cuentas sénior, equipo Marsh] (administradora con más experiencia; lleva BBVA y DP World;
   vuelve de vacaciones), [Administradora de cuentas, equipo Marsh] (administradora de Antamina) y [Ejecutiva de servicio, equipo Marsh] (ejecutiva de servicio). [Ejecutiva de servicio sénior, equipo Marsh] es la
   ejecutiva con más experiencia, pero [Jefa de la operación con Marsh] prefiere no sumarla ahora porque pasa por una situación familiar difícil.
   [Jefa de la operación con Marsh] propone como casos Antamina y BBVA, y las renovaciones de enero: DP World (la que más la tiene «entrampada»),
   Pesquera Exalmar, Manpower y Belcorp; y Engie en febrero.
8. **Probar dos arreglos baratos de D11 y D3:** un aviso previo obligatorio a Comercial antes de ejecutar cambios que
   tocan clientes (anulaciones, programas, factores) y acuerdos de servicio internos entre Comercial y las áreas de
   soporte, con la misma prioridad para cualquier cargo.
9. **Revisar con Legal dos hallazgos que trae el segundo cerebro (§5):** si el aviso de 45 días para cambios de
   renovación aplica a los seguros de grupo de RIMAC, y cómo afecta al crédito EPS del cliente una factura con error.

## Conexiones

- [[emision-salud-colectiva-modelo-operativo]] — desk research externo sobre emisión eficiente en salud colectiva: los
  modelos de procesamiento directo, de facturación consolidada y de datos de altas y bajas contrastan con D2, D4 y D5.
- [[mecanismos-seguros-salud]] — presión de costo médico detrás del shock de renovación (D9, §5).
- [[palancas-captura-valor-seguros]] — evidencia sobre renovación, comunicación a la primera línea y mensajes de
  estado (§5).
- [[rentabilidad-modelos-seguros]] — el riesgo reputacional de contar la IA en siniestros (§5).
- [[glosario-seguro-salud-peru]] — EPS, crédito EPS (2.25%), EsSalud y términos de póliza en lenguaje claro.
- [[seguros-comportamiento-mundo-peru]] — confianza del cliente peruano y efecto del broker (D5, D8).
- [[futuro-asesores-seguros-venta-digital]] — el rol del intermediario frente a la automatización (D3, D8, D12).
