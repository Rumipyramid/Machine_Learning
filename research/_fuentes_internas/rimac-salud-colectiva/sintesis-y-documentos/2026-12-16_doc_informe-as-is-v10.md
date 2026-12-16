---
titulo: "2026-12-16_doc_informe-as-is-v10"
fecha: "2026-12-16"
fecha_confianza: "consta en el documento"
tipo: "Documento de trabajo interno (síntesis)"
tema: "Informe AS IS de salud colectiva, versión 10: el proceso de punta a punta con su flujo de bifurcaciones y diecisiete dolores"
participantes:
  - "Equipo del estudio (autor)"
proyecto: "Transformación de procesos de Salud Colectiva (EPS y AMC) · RIMAC"
clasificacion: "Conocimiento interno RIMAC — no circular fuera del equipo"
---
# Salud colectiva RIMAC: dolores del proceso actual (AS IS)

> **🔒 Privacidad RIMAC · riesgo alto.** Información interna de RIMAC. En Pregúntale a Mu solo se ve con el código del ojo. Motivo: Informe interno del proyecto de salud colectiva de RIMAC: proceso de punta a punta, dolores, cifras de la operación y nombres de clientes y brokers; las personas aparecen solo por su rol. Registro: `research/fuentes/privacidad_rimac.md`.

Informe de investigación interna · versión 10 · 16 de diciembre de 2026 · Material interno RIMAC, no circular.

> **Alcance.** Todo el proceso de salud colectiva: oferta y renovación, configuración, emisión, servicio en vigencia, facturación, cobranza y conciliación. Cubre EPS (planes médicos y SCTR Salud) y AMC (regular, oncológico colectivo y FOLA).
>
> **Evidencia.** Catorce entrevistas a trece personas entre el 11 de noviembre y el 15 de diciembre de 2026: doce de RIMAC (Comercial, Producto, Operaciones, Servicio y tres implants que trabajan en la oficina de un cliente: Cencosud, Repsol y Antapacay) y una del broker Marsh. Cuatro sesiones para validar el AS IS, es decir, el proceso tal como funciona hoy (configuración, emisión, facturación y cobranza), y la sesión de alineamiento inicial. La lista completa está en la sección «Entrevistas y sesiones». El mapa AS IS de 48 pasos, el diagrama de 2023, el plan de investigación y las síntesis del equipo.

## Cómo funciona hoy el proceso

Este es el recorrido de una cuenta de salud colectiva de punta a punta, tal como funciona hoy. Se lee por columnas, de izquierda a derecha, en siete etapas. Cada fila muestra a un actor: arriba, lo que hacen la empresa cliente y el broker; en el medio, lo que el cliente ve de RIMAC; debajo de la línea de visibilidad, el trabajo interno y los sistemas que lo sostienen. Las dos últimas filas dicen dónde aparecen los dolores de este informe y qué tan validado está cada tramo.

Se arma con el mapa AS IS de 48 pasos, validado en cuatro sesiones con Configuración, Emisión, Facturación y Cobranza, y con lo que contaron las catorce entrevistas. Lo que nadie ha descrito todavía está marcado como por validar.

### Las cuatro rutas

- **Venta nueva.** Oferta → Configuración → Emisión → póliza electrónica → primera factura → pago → conciliación. Por el portal de autogestión, una póliza EPS se emite en el día. Por la vía manual, de 15 a 20 días.
- **Renovación.** Propuesta de renovación → negociación → Configuración del plan aceptado → migración de la población → facturación masiva → pago → conciliación. Se negocia por correo y recién al cerrar se usa el Workflow Salud.
- **Movimientos en vigencia.** Pedido de inclusión, exclusión o cambio → Emisión → endoso facturado aparte → pago → conciliación. Corre todos los meses, al ritmo de la planilla del cliente.
- **Excepciones.** Errores de configuración, rechazos de trama, urgencias de cobertura, reclamos, anulación y nueva emisión de facturas, avisos de deuda y rehabilitaciones. Son las vueltas atrás del proceso, y ahí se repiten muchos de los dolores.

### El flujo y sus bifurcaciones

El gráfico de la versión web muestra el mismo recorrido como un flujo, con cuatro carriles (empresa cliente, broker, frente y trastienda de RIMAC), las decisiones que cambian el camino y las vueltas atrás. Estas son las bifurcaciones, una por una:

1. **¿Cuenta nueva o renovación?** Una cuenta nueva pasa por la oferta y la adjudicación. Una renovación empieza en Suscripción, que calcula el ajuste, y en Configuración, que arma la propuesta antes de negociar. *Fuente: Mapa AS IS (A01 a A04, R01, C02); entrevistas comerciales. Validado en parte.*
2. **¿Entra por un broker?** Con broker, él reúne el censo y cotiza con varias aseguradoras, a veces solo con precios. Sin broker, Comercial pide el censo y negocia con quien decide en la empresa. El broker participa en 19 de los 48 pasos del mapa. *Fuente: Mapa AS IS; entrevistas a Comercial y a la jefa de la operación con Marsh. Validado.*
3. **¿El cliente adjudica o renueva?** Si no, la cuenta se va a otra aseguradora, a veces después de un concurso. Si sí, la cuenta nueva sigue a la emisión de la póliza y la renovación vuelve a Configuración con el plan aceptado. *Fuente: Mapa AS IS (A04, R02); entrevistas comerciales. Validado.*
4. **¿Póliza EPS por el portal de autogestión?** Por el portal, la póliza EPS se emite en el día y pasa directo a facturación. Por la vía manual, la cuenta pasa por Configuración y Emisión y toma de 15 a 20 días. *Fuente: Entrevistas comerciales; el tramo del portal está validado en parte. Validado en parte.*
5. **¿Error de configuración o PDF observado?** Configuración corrige y vuelve a revisar. La revisión del PDF es a ojo y no confirma todas las reglas cargadas, así que un error puede pasar. *Fuente: Sesión AS IS de configuración (C05, C06). Validado.*
6. **¿Cuenta nueva o renovación?, en Emisión** La cuenta nueva crea la póliza y carga la trama. La renovación migra a la población que ya estaba al plan nuevo. *Fuente: Sesión AS IS de emisión (E01, E08). Validado.*
7. **¿Faltan datos o hay observados?** Si faltan datos, la trama vuelve al broker o a Comercial. Si hay observados, Emisión los corrige y vuelve a cargar; activa primero a quienes pasaron. *Fuente: Sesión AS IS de emisión (E02 a E05). Validado.*
8. **¿El colaborador quedó activo el día 1?** Si no, se entera en la clínica. La implant o la ejecutiva de servicio pide una urgencia dentro de un cupo diario, y la activación se hace a mano. *Fuente: Mapa AS IS (E06); implants y ejecutivas de servicio. Validado.*
9. **¿La cuenta tiene implant?** Con implant, ella lleva su propio Excel de movimientos y lo envía al broker o al buzón. Sin implant, el broker pide el movimiento por el portal o el buzón. *Fuente: Implants de Cencosud, Repsol y Antapacay; ejecutiva de servicio E1. Validado.*
10. **¿Se resuelve por el canal normal?** Si no, el caso se escala a Producto, Auditoría, Legal o Gestión Oncológica, o se destraba por Teams y grupos de WhatsApp. Este tramo no se ha escuchado de Auditoría ni del Hub. *Fuente: Implants y ejecutivas de servicio; por validar con el Hub y Dirección Médica. Por validar.*
11. **¿El movimiento llega antes del corte?** Si llega a tiempo, entra en la factura del mes. Si llega tarde, se factura después como endoso, y el cliente recibe dos documentos. *Fuente: Mapa AS IS (F08); implant de Cencosud (inclusiones hasta el 20). Validado.*
12. **¿Cuenta de un broker grande (segmento E1)?** En E1, el broker valida cada mes el control de afiliados del 1 al 25 y recién entonces se pide la factura. En E2 esa parte sale en automático. *Fuente: Ejecutiva de servicio E1; ejecutiva comercial E2. Validado.*
13. **¿La factura sirve para pagar?** Si no calza con la planilla, la orden de compra o la ventana del cliente, hay que anularla y volver a emitirla, lo que suma de 4 a 5 días más 3. *Fuente: Sesión AS IS de facturación; implants de Cencosud y Repsol. Validado en parte.*
14. **¿Llegó el paquete completo?** Algunos clientes retienen todo el pago si falta una factura. Cobranza completa el paquete y el pago espera. *Fuente: Sesión AS IS de cobranza (B02). Validado.*
15. **¿Cuadran el importe y la referencia?** Si no cuadran, el abono queda sin aplicar y la factura vuelve a la cartera del mes siguiente, como si fuera deuda. *Fuente: Sesión AS IS de cobranza (B07); el detalle de la conciliación está por validar. Por validar.*
16. **¿Queda deuda?** Si no, la cuenta queda al día y, al año, vuelve a la renovación. Si sí, Cobranza avisa la deuda y una regla automática puede anular la póliza. *Fuente: Mapa AS IS (B07, B08). Validado.*
17. **¿La anulación fue un error?** Si fue un error, hay que rehabilitar la póliza y las afiliaciones, y mientras tanto los colaboradores quedan sin cobertura. Si no, en EPS se puede llegar a resolver el contrato, y RIMAC descuenta al broker la comisión que ya cobró. *Fuente: Gerente de Pagos y Operaciones (incidente de noviembre); equipo fiduciario de Marsh. Validado en parte.*

**Recupero de copagos.** En Repsol y Antapacay, el copago que RIMAC cobra después se arma cada mes entre TI, Suscripción, las implants y el broker, y se descuenta por planilla. No está en el mapa AS IS: lo cuentan dos implants.

### El recorrido por etapa

#### Etapa 1 · Oferta y negociación

*Venta nueva y renovación. Pasos del mapa AS IS: A01 a A04, R01 y R02.*

- **Empresa cliente.** Entrega el censo de su población para cotizar. Decide RR. HH., finanzas o la gerencia general; a veces los trabajadores votan el plan. En la renovación negocia el ajuste de prima y puede llevar la cuenta a concurso.
- **Broker.** Trae la oportunidad o el concurso y reúne el censo. Cotiza con varias aseguradoras, a veces solo con precios y sin las particularidades del cliente. En la renovación lleva la negociación con el cliente.
- **Frente de RIMAC.** Comercial abre la oportunidad: el segmento habla con quien decide en la empresa y el canal, con el broker. Negocia condiciones especiales, como el 2.25%, validaciones previas a la factura u oferta de valor. En la renovación prepara la estrategia y negocia la propuesta; las implants solo asisten a la reunión final.
- **Trastienda de RIMAC.** Producto define los planes estándar y la estrategia de renovación. Suscripción cotiza y calcula el ajuste con la siniestralidad, la reserva IBNR y 15 meses de datos.
- **Sistemas y herramientas.** Correo y Excel para cotizar y negociar. Portal de autogestión, que emite pólizas EPS en el día.
- **Dónde duele.** D1 Promesa que no llega, D9 Renovación en desventaja, D14 Renovación en el correo.
- **Qué tan validado está.** Validado en parte. Los pasos están en el mapa AS IS. Cómo calcula Suscripción el ajuste no se ha escuchado: por validar con Suscripción y Actuarial.

#### Etapa 2 · Configuración del plan

*El plan se arma en el sistema. Pasos del mapa AS IS: C01 a C10.*

- **Empresa cliente.** No participa directamente: recibe la propuesta y el PDF del plan.
- **Broker.** Recibe la propuesta de renovación y el PDF del plan.
- **Frente de RIMAC.** Comercial envía a Configuración lo que el cliente aceptó, con un checklist que a menudo llega incompleto.
- **Trastienda de RIMAC.** Configuración actualiza cada mes los planes base (moldes) por cambios de red, prestadores y copagos. Arma la propuesta de renovación: el pico va del 7 al 21 y el corte de EPS es el 23. Copia una base y la ajusta: de 1 o 2 horas en una cuenta simple a 2 días en una compleja. Revisa el PDF a ojo y registra el plan aceptado con su cliente; Suscripción da el visto bueno para liberarlo.
- **Sistemas y herramientas.** SAS, donde se configuran los planes. Workflow Salud, solo para EPS; Back Office de trámites para AMC, oncológico, FOLA y excepciones. Un agente que compara un PDF con otro, estrenado en noviembre.
- **Dónde duele.** D1 Promesa que no llega, D6 Límites de los sistemas, D7 Configuración sin control.
- **Qué tan validado está.** Validado. Se revisó en la sesión AS IS de configuración.

#### Etapa 3 · Emisión y movimientos

*Afiliar a las personas y mantener la lista al día. Pasos del mapa AS IS: E01 a E10.*

- **Empresa cliente.** RR. HH. envía, a través del broker, la lista de afiliados (trama). Cada mes reporta altas y bajas según su planilla; en Cencosud, las inclusiones entran hasta el 20 para empezar el 1. El colaborador descubre en la clínica si quedó activo el día 1.
- **Broker.** Envía la trama, a veces el 30 o el 31 para una vigencia que empieza el 1. Pide inclusiones, exclusiones y cambios por el portal o por el buzón.
- **Frente de RIMAC.** Las implants llevan su propio Excel de movimientos y lo envían al broker o al buzón. Las ejecutivas de servicio piden urgencias con un cupo diario: 15 trámites para Operaciones y 3 para Cobranza.
- **Trastienda de RIMAC.** En la venta nueva manual se crea el cliente en SAS y se pide un código a verificación de datos. Emisión crea la póliza, convierte la trama a texto, carga el lote, activa a quienes pasan la validación y corrige a mano a los observados. En la renovación se migra a la población al plan nuevo. Postemisión arma y envía la póliza electrónica. Cada inclusión, exclusión o cambio toma minutos de trabajo, sin contar la espera.
- **Sistemas y herramientas.** Rímac Salud, donde quedan las afiliaciones. Una macro que pasa la trama de Excel a texto y no acepta la Ñ. Portal web empresa, portal de corredores y buzón de recepción.
- **Dónde duele.** D2 Día 1 de vigencia, D3 Estaciones sin dueño, D13 Trama sin validar, D15 Dos velocidades.
- **Qué tan validado está.** Validado en parte. Se revisó en la sesión AS IS de emisión. Postemisión no se ha entrevistado: su parte está por validar.

#### Etapa 4 · Servicio en vigencia

*Atenciones, cartas de garantía y reembolsos. Pasos del mapa AS IS: S01 a S03.*

- **Empresa cliente.** Los colaboradores se atienden en clínicas, piden reembolsos y esperan cartas de garantía. RR. HH., Bienestar Social y los sindicatos escalan los casos que no avanzan. En provincia, muchos viajan horas para atenderse.
- **Broker.** Consulta coberturas y pregunta por casos; ya no ve en el portal el diagnóstico de una carta rechazada.
- **Frente de RIMAC.** Las implants explican el plan y persiguen cartas de garantía y reembolsos. Las ejecutivas de servicio atienden la parte médica: EPS, auditoría de SCTR y accidentes. El Hub de Soluciones recibe los casos de EPS, unos 15,000 por correo frente a unos 1,000 por Salesforce.
- **Trastienda de RIMAC.** Auditoría médica revisa cartas y reembolsos; según una implant, responde en 48 horas. Los casos que no se resuelven suben a Producto, Auditoría, Legal o Gestión Oncológica. Cuidafarma envía medicación y Cuídate acompaña a pacientes crónicos.
- **Sistemas y herramientas.** Salesforce para los casos del Hub; app y portal para reembolsos. Teams y grupos de WhatsApp para destrabar casos, fuera de los canales formales.
- **Dónde duele.** D10 Nadie explica el plan, D11 Decisiones antes del aviso, D16 Servicio por insistencia.
- **Qué tan validado está.** Por validar. El mapa AS IS lo describe en tres pasos y deja el plazo de atención por confirmar. Hub, Dirección Médica y auditoría no se han entrevistado: por validar.

#### Etapa 5 · Facturación

*Liquidar la prima y emitir la factura. Pasos del mapa AS IS: F01 a F11.*

- **Empresa cliente.** Recibe la liquidación y la cruza con su planilla. La aprueba en su cadena interna y emite una orden de compra; algunas empresas piden además una hoja de servicio. Tiene una ventana corta para cargar la factura en su sistema: siete días en Cencosud.
- **Broker.** En las cuentas grandes, valida cada mes el control de afiliados y recién entonces pide la liquidación y la factura. En algunas cuentas factura y emite él mismo algunos productos.
- **Frente de RIMAC.** La ejecutiva de servicio envía al broker el control de afiliados con los movimientos del 1 al 25. Las implants piden facturas y las suben al sistema del cliente; en Repsol, una facturadora cambia a mano el vencimiento a siete días.
- **Trastienda de RIMAC.** Facturación define la modalidad de cada cuenta: masiva EPS a inicio de mes, no masiva, especial o primera factura. Corre controles, liquida y factura, y despacha el paquete: la meta es 5 días hábiles y toma 6 o 7. Los endosos se facturan después; AMC, oncológico y FOLA van por otras bandejas. Anular y volver a emitir toma de 4 a 5 días más 3. En Repsol y Antapacay, el copago que RIMAC cobra después (recupero) se arma cada mes entre TI, Suscripción, las implants y el broker.
- **Sistemas y herramientas.** Rímac Salud y CDX para liquidar y facturar, con un tope de 1,000 cuentas por descarga. Excel para cruces y portales de cada cliente.
- **Dónde duele.** D4 Facturas que no sirven para pagar, D5 Cartera que no es deuda, D7 Configuración sin control, D17 Recupero a mano.
- **Qué tan validado está.** Validado en parte. Se revisó en la sesión AS IS de facturación, de la que solo hay resumen. El recupero no está en el mapa: lo cuentan dos implants y está por validar con Facturación y Suscripción.

#### Etapa 6 · Cobranza

*Que el pago llegue. Pasos del mapa AS IS: B01 a B06.*

- **Empresa cliente.** Programa el pago según su propio calendario y a veces paga varios seguros en un solo abono. Algunos clientes retienen todo el pago si falta una factura; si el pago se atrasa, reciben cartas de cobranza.
- **Broker.** Hace seguimiento del pago con su cliente. Marsh confirma por correo que un saldo a favor es real antes de usar el portal.
- **Frente de RIMAC.** Cobranza frente recibe su cartera asignada, revisa el saldo antes de llamar, contacta y negocia. Completa los paquetes a los que les falta una factura. Las implants envían la confirmación de pago del cliente para que se aplique.
- **Trastienda de RIMAC.** Analistas preparan la cartera y la priorizan por monto y antigüedad. Cobranza soporte recibe los abonos.
- **Sistemas y herramientas.** Salesforce para registrar la gestión; CDX y AcselX para saldos y pólizas. Estados de cuenta que se actualizan una vez al día.
- **Dónde duele.** D3 Estaciones sin dueño, D5 Cartera que no es deuda.
- **Qué tan validado está.** Validado. Se revisó en la sesión AS IS de cobranza.

#### Etapa 7 · Conciliación y cierre

*Aplicar el pago y cerrar la deuda. Pasos del mapa AS IS: B07 a B09.*

- **Empresa cliente.** Si queda deuda, recibe un aviso y, en EPS, puede llegar a la resolución del contrato. Si una anulación fue un error, sus colaboradores pueden quedar sin cobertura mientras se corrige.
- **Broker.** Si la póliza se anula por falta de pago, RIMAC le descuenta la comisión que ya cobró, según Marsh.
- **Frente de RIMAC.** Cobranza notifica la deuda y coordina rehabilitar pólizas anuladas por error, como en el incidente de noviembre.
- **Trastienda de RIMAC.** Cobranza soporte cruza importe y referencia, aplica el pago y trata los saldos a favor. Si no cuadra, el abono queda sin aplicar y la factura vuelve a la cartera del mes siguiente.
- **Sistemas y herramientas.** CDX y AcselX; una regla automática de anulación por deuda.
- **Dónde duele.** D5 Cartera que no es deuda.
- **Qué tan validado está.** Por validar. El mapa AS IS describe los pasos, pero cómo se aplica y concilia cada pago no se ha detallado: por validar con Cobranza soporte.

### Lo que cambia el recorrido

- **Dos empresas de RIMAC.** RIMAC EPS vende los planes EPS (y SCTR Salud). RIMAC Seguros vende AMC, el oncológico colectivo y FOLA. Cada una tiene su póliza, su emisión y su factura, aunque el cliente y el broker sean los mismos.
- **Con broker o directo.** Muchas cuentas tienen un broker en el medio, que participa en 19 de los 48 pasos del mapa. Algunos brokers limitan el contacto directo de RIMAC con la empresa.
- **Segmentos de brokers.** En el segmento E1, el de los brokers más grandes, la facturación es manual y el broker valida un control de afiliados cada mes. En E2, el de los brokers nacionales, esa parte sale en automático.
- **Cuentas con implant.** En algunas cuentas grandes, como Cencosud, Repsol y Antapacay, una implant de RIMAC trabaja en la oficina del cliente y concentra movimientos, facturas y casos.
- **Lima y provincia.** En una minera de provincia, los afiliados viajan horas para atenderse y las oficinas de RIMAC no atienden el fin de semana.

**Lo que falta escuchar para completar el recorrido.** Suscripción, Actuarial, TI, Postemisión, el Hub de Soluciones, Dirección Médica y auditoría, el detalle de conciliación de Cobranza soporte, y las empresas cliente en voz propia.

## Cómo leer este informe

- **Por dónde empezar.** La primera sección muestra cómo funciona hoy el proceso, de la venta a la cobranza, y en qué etapa aparece cada dolor. Los términos técnicos y las siglas se explican en «Términos que usa este informe».
- **Quién es quién.** La primera vez que aparece una persona en cada dolor o sección se indica su área entre paréntesis. La tabla «Entrevistas y sesiones» tiene el cargo completo.
- **Cuatro voces desde fuera de las oficinas de RIMAC.** [Responsable del equipo fiduciario de Marsh], del equipo fiduciario de Marsh, habla desde el broker en una entrevista exploratoria del 3 de diciembre. [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol] y [Implant de RIMAC en Antapacay] son implants de RIMAC en las oficinas de Cencosud, de Repsol y de Antapacay: trabajan para RIMAC, pero viven la cuenta desde adentro del cliente y traen, de segunda mano, lo que piden RR. HH., salud laboral, Bienestar Social, los sindicatos y pagos. Es lo más cerca que el estudio ha llegado a la empresa cliente, pero no reemplaza escucharla. Todavía no hablan directamente empresas cliente, asegurados, Suscripción, TI ni Postemisión.
- **Dos miradas sobre Marsh.** [Jefa de la operación con Marsh] es la jefa del segmento Marsh dentro de RIMAC (canal corredores) y habla desde la aseguradora. [Responsable del equipo fiduciario de Marsh] habla desde Marsh. Cuando coinciden, el dolor se ve desde los dos lados de la relación.
- **Fuerza de la evidencia.** *Fuerte*: tres o más personas de áreas distintas, con casos concretos. *Media*: dos personas, o una con un caso documentado. *Débil*: una sola voz.
- **Quién lo menciona.** Cada dolor indica qué personas lo mencionan en noviembre y en diciembre. Que un tema reaparezca en personas que no se conocen entre sí pesa más que la intensidad de una sola entrevista.
- **Perspectivas.** En el resumen, cada punto indica desde qué lado se ve el dolor: A = aseguradora, E = empresa cliente, B = broker. La perspectiva E se infiere desde adentro y desde las implants de Cencosud, Repsol y Antapacay, que la ven de cerca. La B tiene una voz directa (Marsh) y el resto se infiere.
- **Dato, inferencia, hipótesis.** Las cifras son lo que dijeron las personas, sin logs que las respalden. Lo que es interpretación del equipo de investigación está marcado como *inferencia*. Las cifras que no cuadran están en la sección de contradicciones.

## Términos que usa este informe

### Personas y roles

| Término | Qué significa |
| --- | --- |
| Broker o corredor | Empresa que intermedia entre RIMAC y la empresa cliente: cotiza, negocia y hace trámites por el cliente. Marsh es uno de los más grandes. |
| Implant | Persona de RIMAC que trabaja dentro de la oficina de una empresa cliente y atiende su cuenta. |
| Ejecutiva de servicio | Persona de RIMAC que atiende la posventa de los brokers: trámites, urgencias y casos médicos. |
| Administradora de cuenta | Persona de Comercial que lleva la relación con un grupo de clientes. |
| Segmento y canal | Dos equipos de Comercial: el segmento trata con quien decide en la empresa; el canal, con el broker. |
| E1, E2 y PYME | Segmentos de cartera. E1 agrupa a los brokers más grandes; E2, a los brokers nacionales; PYME, a las empresas pequeñas. |
| Facturadora | Persona de Facturación asignada a una cuenta especial. |

### Productos

| Término | Qué significa |
| --- | --- |
| EPS | Entidad Prestadora de Salud. Plan de salud que la empresa contrata para sus trabajadores como alternativa a parte de la atención de EsSalud. Lo vende RIMAC EPS. |
| AMC | Asistencia médica colectiva. Plan de salud complementario que vende RIMAC Seguros. |
| Oncológico colectivo | Cobertura de cáncer para grupos. Solo se vende junto con una EPS. |
| FOLA | Producto de RIMAC Seguros para practicantes (formación laboral). |
| SCTR | Seguro Complementario de Trabajo de Riesgo, obligatorio para actividades de riesgo, como la minería. |
| Vida Ley | Seguro de vida que la ley exige al empleador para sus trabajadores. |
| El 2.25% | El empleador aporta a EsSalud el 9% de la remuneración. Si tiene EPS, una cuarta parte de ese aporte (2.25%) va a la EPS. Muchas empresas piden que se facture aparte. |
| Multiempresa | Póliza que agrupa a varias empresas pequeñas. |

### Pasos y documentos

| Término | Qué significa |
| --- | --- |
| Censo | Datos resumidos de la población (edad y sexo) que se usan para cotizar. |
| Trama | Archivo con la lista nominal de afiliados que envía el broker o la empresa para afiliarlos. |
| Molde | Plan base que Configuración copia y ajusta para armar el plan de cada cliente. |
| Vigencia y día 1 | La vigencia es el periodo en que la póliza está activa. El día 1 es su primer día. |
| Movimiento | Inclusión, exclusión o cambio de plan de un afiliado durante la vigencia. |
| Liquidación | Cálculo de la prima de un periodo. Es la base de la factura. |
| Masiva | Corrida mensual que liquida y factura en lote a la mayoría de cuentas EPS. |
| Endoso | Documento que modifica la póliza o la facturación después de emitida. |
| Nota de crédito | Documento que anula o reduce una factura. |
| Visto bueno | Aprobación por correo de un jefe, del broker o del cliente para hacer algo fuera de la regla. |
| Control de afiliados | Lista mensual de movimientos que el broker valida antes de pedir la factura, en las cuentas manuales. |
| Orden de compra (SOLPED) y hoja de servicio | Documentos internos del cliente que autorizan el pago. Algunas empresas exigen que la factura lleve sus números. |
| PLAME | Planilla electrónica que la empresa declara ante SUNAT. |
| Carta de garantía | Autorización que RIMAC da a una clínica para cubrir una atención. |
| Reembolso | Devolución al afiliado de un gasto que pagó y que el plan cubre. |
| Recupero | Copago que el afiliado no paga en la clínica y que RIMAC cobra después a la empresa, que lo descuenta por planilla. |
| Invisibilidad | Marca para que la clínica deje de ver la cobertura de un afiliado. |
| Ajuste | Aumento de la prima al renovar. |
| Siniestralidad | Parte de la prima que se va en atenciones. |
| IBNR | Reserva para atenciones que ya ocurrieron y que las clínicas todavía no reportan. |
| Data abierta | Meses recientes en los que las clínicas todavía no han enviado toda la información de atenciones. |
| ANS | Acuerdo de nivel de servicio: plazo comprometido para atender un trámite. |
| T-90 y T-60 | 90 y 60 días antes del inicio de la vigencia. |
| AS IS y To Be | AS IS es el proceso tal como funciona hoy; To Be, el proceso que se va a diseñar. |

### Sistemas y canales

| Término | Qué significa |
| --- | --- |
| SAS | Sistema donde se configuran los planes. |
| Rímac Salud | Sistema central de salud: afiliaciones, controles y liquidaciones. |
| AcselX | Sistema central de seguros. |
| CDX | Estado de cuenta y facturas. |
| Salesforce | Sistema donde Cobranza y el Hub registran su gestión. |
| Workflow Salud | Expediente por etapas para los trámites de EPS. |
| Back Office de trámites | Entrada de trámites para todos los productos y las excepciones. |
| Buzón | Correo de un área que recibe trámites. |
| Portal web empresa y portal de corredores | Portales donde la empresa y el broker hacen trámites por su cuenta. |
| Hub de Soluciones | Equipo que atiende en primer nivel los casos de servicio de EPS. |
| Cuídate y Cuidafarma | Cuídate es el programa para pacientes crónicos. Cuidafarma envía medicación a domicilio. |

## Entrevistas y sesiones

Son todas las conversaciones que sostienen este informe. La columna «Material» indica si se leyó la conversación completa o solo un resumen o notas.

| Fecha | Persona (rol) | Rol | Área | Material |
| --- | --- | --- | --- | --- |
| 11 nov | [Gerente de Pagos y Operaciones Empresa] | Gerente de Pagos y Operaciones Empresa | Operaciones, RIMAC | Transcripción |
| 17 nov | [Jefa comercial de Adquisición de Empresas] | Jefa comercial de Adquisición de Empresas | Comercial, RIMAC | Transcripción |
| 18 nov | [Gerente de Producto de Salud Colectiva] | Gerente de Producto de Salud Colectiva | Producto, RIMAC | Transcripción |
| 20 nov | [Gerente de Producto de Salud Colectiva], segunda sesión | Gerente de Producto de Salud Colectiva | Producto, RIMAC | Transcripción |
| 23 nov | [Subgerente comercial de Empresas] | Subgerente comercial, segmento Empresas | Comercial, RIMAC | Transcripción |
| 3 dic | [Responsable del equipo fiduciario de Marsh] | Equipo fiduciario de Marsh | Broker, externo | Transcripción |
| 7 dic | [Jefa de la operación con Marsh] | Jefa del segmento Marsh en RIMAC | Canal corredores, RIMAC | Transcripción |
| 7 dic | Ejecutiva de Marsh | Riesgos patrimoniales | Broker, externo | Sesión breve de aclaración; no es de salud y no aporta dolores |
| 10 dic | [Implant de RIMAC en Cencosud] | Implant de RIMAC en la cuenta Cencosud | Servicio en la oficina del cliente, RIMAC | Transcripción |
| 10 dic | [Ejecutiva comercial E2] | Ejecutiva comercial, brokers nacionales E2 | Comercial, RIMAC | Transcripción |
| 11 dic | [Ejecutiva de servicio EPS y laborales] | Ejecutiva de servicio, EPS y laborales | Servicio, RIMAC | Transcripción |
| 11 dic | [Ejecutiva comercial de corredores] | Ejecutiva comercial, canal corredores | Comercial, RIMAC | Transcripción |
| 14 dic | [Implant de RIMAC en Repsol] | Implant de RIMAC en la cuenta Repsol, sede San Isidro | Servicio en la oficina del cliente, RIMAC | Transcripción |
| 14 dic | [Implant de RIMAC en Antapacay] | Implant de RIMAC en la cuenta Antapacay, minera en Espinar, Cusco | Servicio en la oficina del cliente, RIMAC | Transcripción; se excluyen la atención a un afiliado durante la llamada y una conversación interna al final |
| 15 dic | Ejecutiva de servicio E1 | Ejecutiva de servicio de posventa corporativa para brokers del segmento E1; llegó hace dos o tres semanas desde E2 y antes trabajó en Operaciones y en el portal de corredores | Servicio, RIMAC | Transcripción; el nombre no se confirma en la grabación |
| nov | Validación AS IS de configuración | [Analista de Configuración de planes] y equipo de Configuración (SAS) | Operaciones, RIMAC | Transcripción |
| nov | Validación AS IS de emisión | [Ejecutiva de Operaciones de Emisión] y Operaciones de Emisión | Operaciones, RIMAC | Transcripción |
| nov | Validación AS IS de facturación | [Responsable de Facturación EPS y AMC] y Facturación EPS y AMC | Operaciones, RIMAC | Solo resumen; falta la transcripción |
| nov | Validación AS IS de cobranza | [Analista de Cobranza], [Supervisora de Cobranza] y Cobranza | Cobranza, RIMAC | Transcripción |
| nov | Alineamiento inicial | Procesos y equipo del estudio | RIMAC | Transcripción con un tramo de 46 minutos faltante |

**Documentos del equipo.** Mapa AS IS de 48 pasos, diagrama de 2023, plan de investigación, síntesis «Tres voces» y cruce del 24 de noviembre.

**Lo que todavía falta escuchar.** Empresas cliente en voz propia (RR. HH. y cuentas por pagar), asegurados, otros brokers grandes y brokers E2, Suscripción, Actuarial, TI, Postemisión, el Hub de Soluciones e implants de otras cuentas. El detalle está en Vacíos.

## 1. Resumen ejecutivo

Cada punto termina con la fuerza de la evidencia, desde qué lado se ve (A aseguradora, E empresa cliente, B broker) y los dolores relacionados.

**Tesis.** Los dolores no nacen en emisión. Nacen en la venta, la configuración y los traspasos, y se pagan el día 1 de vigencia, en la primera factura, en la cobranza y en la renovación. RIMAC vende un contrato a medida y lo opera como una fábrica estándar. Lo que el proceso no captura lo absorben personas, correos, Excel y escalamientos. Las entrevistas de diciembre agregan dos hallazgos. **Nadie revisa el trabajo antes de que lo vea el cliente**, así que el cliente termina siendo el control de calidad. Y **del lado del cliente la cuenta vive en una persona**: en Cencosud, en Repsol y en Antapacay, cruzar planillas, cuidar plazos de pago y corregir errores depende de las implants y de sus Excel.

1. **Nada se revisa antes de que lo vea el cliente.** Es el dolor más repetido. Llegan al cliente planes copiados de otros, primas mal cargadas, códigos de plan cruzados, prestadores retirados que siguen en el plan renovado y asegurados que no se pasan al plan correcto. Lo descubre el cliente, la implant o el broker, a veces meses después, y se corrige con notas de crédito y endosos, que algunos clientes no aceptan. En Cencosud, la implant encontró tarifas equivocadas enviadas al cliente y clínicas sin emergencia configurada. En Antapacay, la base del recupero sale cada mes con los mismos errores de carga. Con los brokers grandes, hay afiliados incluidos en la empresa equivocada que el cliente ve en la factura uno a tres meses después. Fuerte · A, E, B (D7).
2. **La promesa comercial se pierde en el traspaso.** Condiciones que se acuerdan en la venta, como facturar aparte el 2.25% (la parte del aporte a EsSalud que va a la EPS), validar la población antes de la factura o dar una cobertura especial a un gerente, no tienen un lugar donde quedar registradas para el resto de áreas. Fuerte · A, E, B (D1).
3. **El día 1 de la venta nueva falla de forma sistemática.** Implementar una cuenta nueva toma hasta 15 días hábiles por la vía manual, mientras que el portal de autogestión emite en el día. Hay ampliaciones cobradas desde el día 1 sin cobertura y oncológico que sale una semana después que la EPS. Fuerte · E, A (D2).
4. **La renovación vive en el correo y depende de la memoria.** Se negocia por correo, y el flujo de aprobación en el sistema (workflow) no avanza sin un clic manual ni avisa cuando algo queda pendiente. Hay renovaciones que nadie cierra hasta que el broker reclama la factura, y planes facturados sobre la versión equivocada de una propuesta. Fuerte · A, B (D14).
5. **La renovación se juega con desventaja de precio y de información.** Hubo dos años seguidos de aumentos de prima de dos dígitos. RIMAC guarda una reserva alta para atenciones aún no reportadas (IBNR), los meses sin información completa de las clínicas aumentaron y el cliente no puede ver cuánto ha gastado en el último periodo. Hay cuentas grandes en riesgo y negociaciones que se cierran con aportes en efectivo o con la venta de otros seguros. Media-fuerte · A, B (D9).
6. **Nadie explica el plan.** Ni a RR. HH., ni al colaborador, ni al broker. Copago, deducible, honorarios por fuera del convenio y reembolsos que no proceden terminan en reclamos y en "mi seguro es una porquería". Fuerte · E, B (D10).
7. **Facturas que no sirven para pagar y deuda que no es deuda.** RIMAC emite una factura por cada movimiento, envía los productos de un mismo cliente por canales distintos y a veces no emite la factura de renovación. El cliente, en cambio, solo paga si la factura calza con su propio ciclo: en Cencosud pasa por una cadena de aprobación y debe cargarse en siete días; en Repsol debe vencer a los siete días y llevar la orden de compra y la hoja de servicio, pero el sistema la genera a 30 días y alguien la cambia a mano. Lo que no se paga a tiempo aparece como deuda aunque nazca en un error interno: refinanciaciones que cambian el número de póliza sin avisar a Cobranza, saldos a favor que no son reales y, en noviembre, una regla de anulación mal especificada que anuló pólizas. Fuerte · E, A, B (D1, D4, D5).
8. **Dos velocidades.** AMC, oncológico y FOLA, que vende RIMAC Seguros y no la EPS, corren por correo y por el Back Office de trámites, fuera del portal, con plazos de semanas. Cada vez más cuentas compran EPS y oncológico juntos. Fuerte · E, A (D15).
9. **La operación se come la relación.** Comercial termina siendo "el pack de todas las áreas", es decir, quien carga con los problemas de todos. El tiempo para renovar y fidelizar se va en apagar incendios, y la prioridad se consigue yendo a sentarse al lado de quien responde. Con brokers grandes, Servicio tiene un cupo de 15 trámites prioritarios al día para Operaciones y 3 para Cobranza, y lo demás sale por favores. Fuerte · A, B (D8, D12).
10. **Las decisiones llegan al cliente antes que a quien da la cara.** Cambios de red, retiros de prestadores y reglas de cobranza se ejecutan antes de avisar a quien da la cara. Fuerte · A, E, B (D11).
11. **Hay ingreso de RIMAC que depende de un proceso a mano.** En Repsol, el copago de cada atención se cobra después, descontado por planilla: unos 150 a 180 mil al mes que pasan por TI, Suscripción, la implant, el cliente y la facturadora antes de facturarse. Hubo cargos duplicados y devoluciones, y es el error que la implant más teme para la próxima renovación. Antapacay también tiene recupero, con otro circuito, y sus implants corrigen a mano en Excel los mismos errores de carga cada mes. Media · E, A (D7, D17).

**Las voces desde fuera de las oficinas de RIMAC.** [Responsable del equipo fiduciario de Marsh] confirma desde el broker seis dolores que se conocían desde adentro: el buzón sin dueño (D3), un portal que no sirve para volumen (D4), la cartera que no es deuda (D5), la prioridad que solo se consigue por contactos (D8), un cliente que no entiende qué pasa si no paga (D10) y los cambios que no se avisan (D11). Para Marsh, el cliente elige por servicio y no por producto, y mover trámites al portal sin cambiar el proceso no es eficiencia: "No es un ganar-ganar, es un ganar-trasladar".

[Implant de RIMAC en Cencosud], implant de RIMAC en Cencosud, es la primera voz desde la oficina del cliente. Confirma D3, D4, D5, D7, D8 y D16, y muestra algo que no se veía: el ciclo de pago del cliente (tres razones sociales, aprobaciones internas, orden de compra y una ventana de siete días) define si una factura se paga, y RIMAC no lo tiene en su proceso. También muestra cuánto pesa la persona: según ella, la jefa de RR. HH. renovó en parte por el servicio que recibe. Es una sola voz, y lo que dice del cliente es de segunda mano.

[Implant de RIMAC en Repsol], implant de RIMAC en Repsol, confirma ese patrón en otra cuenta y suma dos cosas. Primero, una condición del cliente que no está en el sistema: Repsol exige facturas que venzan a los siete días, y cada una pasa por una facturadora que cambia el vencimiento a mano. Segundo, el recupero: el copago de las atenciones se cobra a la empresa y se descuenta por planilla, y ese ingreso depende de cinco manos (D17). Para ella, lo que más arriesga la renovación de 2027 son los errores operativos, más que el precio.

[Implant de RIMAC en Antapacay], implant de RIMAC en Antapacay, es la primera voz de provincia. La cuenta es una minera de Espinar, en Cusco, a unas cinco o seis horas de Arequipa, con trabajadores en turnos de 10 por 10, muchos padres afiliados y tres sindicatos que escalan hasta el área legal del cliente. Lo que más le cuesta es el tiempo: auditoría médica responde en 48 horas, las oficinas de RIMAC no atienden el fin de semana y Cuidafarma no tiene quién aplique la medicación fuera de Lima (D16). También confirma el recupero en una segunda cuenta, revisado a mano sobre planes mal cargados (D7, D17). Es una sola voz, y lo que dice del cliente y de las clínicas es de segunda mano.

La ejecutiva de servicio E1 atiende la posventa de los brokers más grandes y llegó hace pocas semanas desde E2, así que compara los dos segmentos. En E1 las cuentas son manuales: cada mes se arma un control de afiliados que el broker valida antes de pedir la factura, y hay más errores (D4, D7). Los brokers grandes piden a la ejecutiva lo que el portal ya permite hacer, y ella lo atribuye a que el portal perdió el acompañamiento que tenía cuando ella lo llevaba (D10). La urgencia se reparte con un cupo diario que no alcanza (D8). Es una sola voz y nueva en el segmento.

**Qué implica para el diseño del proceso futuro (To Be).** Antes de automatizar, conviene eliminar el problema en su origen. Mucho trabajo manual (copiar PDF, convertir tramas, cruzar Excel, revertir facturas, emitir notas de crédito) tapa un defecto anterior. Automatizarlo tal como está, incluido lo que hoy se define en el proyecto con Google, dejaría el defecto instalado en el sistema nuevo.

## 2. Dolores

### D1 · Lo que se promete en la venta no llega a quien debe cumplirlo

**En pocas palabras.** Lo que Comercial negocia con el cliente (condiciones especiales, validaciones, beneficios) no queda registrado en un lugar que Configuración, Facturación y Cobranza lean igual, y se pierde en el camino.

- **Qué pasa.** Lo que se negocia no tiene un lugar donde quedar registrado y llegar igual a todos. Configuración recibe un checklist incompleto ([Analista de Configuración de planes]). [Jefa comercial de Adquisición de Empresas] descubre el 2.25% o la cobertura especial de un gerente general recién en implementación: "puede que el cliente me lo haya comentado a mí en una primera reunión, pero nadie lo registró". Además, "el broker en el momento de cotizar no coloca todas las particularidades del cliente, solamente ven a veces precios". Hay cuentas que validan población antes de la factura o piden orden de compra ([Gerente de Producto de Salud Colectiva], Producto; [Responsable de Facturación EPS y AMC], Facturación). [Gerente de Pagos y Operaciones Empresa]: "qué bacán traer la cuenta, pero qué bacán traerme todo problema". [Subgerente comercial de Empresas] compromete flujos para crónicos que nadie sabe dibujar. El diagrama de 2023 ya decía que "el input llega de maneras muy variables".
- **Lo que sumó diciembre.** [Ejecutiva comercial E2] muestra la otra cara: la oferta de valor (ambulancia, charlas, chequeos, lentes) se negocia dentro del ajuste y se cambia a pedido ("no quiero ambulancia, dame charlas"). Cada canje es una promesa más que alguien debe recordar y cumplir. Los documentos del equipo registran beneficios que se activan recién cuando el cliente reclama, sin un inventario de lo prometido.
- **Dónde nace y dónde duele.** Nace en cotización y adjudicación. Duele en configuración, en la primera liquidación, en cobranza y en la relación con RR. HH.
- **Desde el cliente (implant en Repsol, 14 dic).** Repsol tiene como condición que todas sus facturas venzan a los siete días de emitidas, pero las liquidaciones salen a 30 días. Por eso ninguna factura de la cuenta puede ir por el buzón de requerimientos de Cobranza: cada una pasa por la facturadora asignada, que pide el cambio de vencimiento y recién después emite. Las condiciones del recupero (solo atenciones de menos de un año, sin planes de latencia ni potestativos) tampoco están en la base que genera el sistema (D17).
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Posventa se entera de que se ganó una cuenta cuando el broker empieza a escribirle con casos. No hay un pase formal: la ejecutiva sabe que la cuenta es suya porque cada una atiende a ciertos corredores.
- **Causa raíz.** No hay un objeto que Comercial, Operaciones y Cobranza lean igual. Quien promete cobra el beneficio y quien cumple paga el costo.
- **Quién lo menciona.** Noviembre: [Analista de Configuración de planes], [Jefa comercial de Adquisición de Empresas], [Gerente de Producto de Salud Colectiva], [Responsable de Facturación EPS y AMC], [Gerente de Pagos y Operaciones Empresa], [Subgerente comercial de Empresas]. Diciembre: [Ejecutiva comercial E2], [Jefa de la operación con Marsh], [Implant de RIMAC en Repsol], ejecutiva de servicio E1.
- **Fuerza:** Fuerte.

### D2 · El día 1 de vigencia: cinco problemas a la vez

**En pocas palabras.** En una póliza nueva, el primer día de cobertura suele llegar con afiliados sin activar, planes incompletos o productos emitidos tarde, y el colaborador lo descubre en la clínica.

- **Qué pasa.** El concurso de venta nueva cierra cinco días antes de la vigencia, varios el mismo día, y los clientes confirman entre el 25 y el 28 ([Gerente de Producto de Salud Colectiva], Producto): "toda la venta nueva te confirma en el día veintitantos". La trama, es decir, la lista de afiliados, llega el 30 o el 31 ([Jefa comercial de Adquisición de Empresas], Comercial): "Que el broker demore en enviar el maestro de afiliados. Eso es lo que más me complica a mí". Los nombres con Ñ se afilian a mano porque la macro que convierte la trama a texto no los acepta. El oncológico sale después que la EPS (dos razones sociales).
- **Casos de noviembre ([Subgerente comercial de Empresas], Comercial).** Una universidad tuvo la EPS a tiempo solo porque se persiguió la prioridad, y el oncológico seguía sin emitir una semana después. En otra cuenta la póliza "se emitió una semana después" y cuatro personas ya habían ido a la clínica. Una ampliación de 310 personas en una póliza de dos años se emitió el 11 y se cobró desde el 1.
- **Lo que sumó diciembre.** [Ejecutiva comercial de corredores] estima hasta 15 días hábiles para implementar: 3 a 4 en Suscripción, 5 a 6 en carga de planes, 1 a 2 de validación y 2 en Comercial. [Ejecutiva comercial E2] describe la cadena manual: crear al cliente en SAS, pedir un código a verificación de datos "por favorcito" para que viaje a Rímac Salud, pasar por una bandeja de recepción, esperar el plazo de atención del ejecutivo (2 a 5 días) y otros 2 días para que viaje al sistema. Solo con el número de póliza el broker puede mandar la trama, y si la trama viene mal se rechaza entera: "ningún afiliado va a estar". Por esa vía la emisión toma "de 15 a 20 días y a veces más", mientras que por el portal "lo emites ahorita y en la tarde ya tienes tu póliza". Para ganar tiempo, los comerciales cotizan grupos como "por crear", lo que ahorra 3 o 4 días y luego obliga a anular el workflow.
- **Dónde nace y dónde duele.** Nace en el calendario normativo, el broker, la creación del cliente y la capacidad. Duele en el colaborador que aparece anulado en la clínica, en RR. HH. y en los fines de semana: "hay que rogar a Dios que nadie se enferme un domingo".
- **Riesgo regulatorio ([Subgerente comercial de Empresas]).** No se sanciona la demora, sino el perjuicio a un paciente no atendido.
- **Capacidad.** "tú no utilizas recursos por el tamaño de tu facturación, sino por el número de interacciones" ([Subgerente comercial de Empresas]). Se planifica en soles y se consume en afiliados y trámites. Las cuentas chicas quedan al final: "a una multiempresa de 5 gatos no te hacen caso" ([Ejecutiva comercial E2]).
- **Quién lo menciona.** Noviembre: [Gerente de Producto de Salud Colectiva], [Jefa comercial de Adquisición de Empresas], [Subgerente comercial de Empresas], [Ejecutiva de Operaciones de Emisión]. Diciembre: [Ejecutiva comercial de corredores], [Ejecutiva comercial E2].
- **Fuerza:** Fuerte.

### D3 · Proceso partido en estaciones, sin dueño ni trazabilidad

**En pocas palabras.** Cada área atiende su parte con su propio plazo, nadie sigue el caso completo y nadie puede ver dónde está detenido.

- **Qué pasa.** [Subgerente comercial de Empresas] cuenta 5 o 6 estaciones, cada una con su propio plazo comprometido (ANS): algo de dos días toma una semana. El workflow muestra el área, pero no si el trámite está detenido, negado o anulado. "liquidación, facturación y cobranza son tres entes [y] ninguno sabe del otro". El Workflow Salud solo sirve para EPS, y AMC, FOLA, oncológico y las excepciones entran por Back Office. [Jefa de la operación con Marsh]: "las áreas de soporte no dan soporte"; no hay acuerdos de servicio con las áreas internas, y pide que "cada área se hace owner del problema". [Gerente de Producto de Salud Colectiva]: "Hasta ahí no está nadie del negocio. Nadie, ni siquiera Dirección Médica" y "no somos resolutivos en el primer toque". El Hub de Soluciones recibe unos 15,000 casos por correo frente a unos 1,000 por Salesforce.
- **Lo que sumó diciembre.** [Ejecutiva comercial de corredores]: cada operación trabaja para sus propios indicadores. Cobranzas deriva los reprocesos a una bandeja de terceros y los laborales van por portal o por buzón con hasta 72 horas. [Ejecutiva de servicio EPS y laborales]: los tickets a TI por primas mal cargadas toman de 7 a más de 10 días, y la corrección vía suscriptor, 5 días o más. [Ejecutiva comercial E2]: Suscripción "se demora un poco en contestar" ajustes y cotizaciones, y nada alerta cuando un correo lleva dos días sin respuesta.
- **Desde Marsh ([Responsable del equipo fiduciario de Marsh], 3 dic).** No hay un buzón exclusivo para Marsh, como sí tiene Pacífico. Cambia seguido quién atiende cada trámite y se pierde el hilo. Las respuestas confirman la acción sin decir cuándo, contra qué factura ni quién lo pidió. Cada consulta abre un ticket nuevo, sin poder seguir el anterior. Los errores de aplicación los recibe un equipo que no los hizo y que depende de un proveedor tercerizado. Para el buzón, RIMAC pide un correo nuevo por cada trámite, sin el historial abajo; si la respuesta no alcanza, el ticket ya está cerrado y "volvemos a cero". Los acuerdos de servicio se cumplen en 89 a 90%, según [Responsable del equipo fiduciario de Marsh], pero los casos críticos que se caen no se resuelven pronto.
- **Desde el cliente (implant en Cencosud, 10 dic).** La cuenta se reparte entre RIMAC y el broker: el broker factura y emite SCTR, FOLA, Vida Ley y oncológico. Cuando el broker facturó sin revertir una liquidación, anular la factura necesita visto bueno y Cobranza no responde a la implant por Teams durante días: "como es representante la ignoran". Lo resuelve escalando por la administradora de la cuenta.
- **Desde el cliente (implant en Repsol, 14 dic).** Algunos reembolsos se quedan 4 a 7 días en el ingreso sin que se vea por qué, "porque la verdad es que no entendemos por qué hay algunos que se estancan y otros que siguen". La implant busca al ejecutivo de siniestros con quien tiene más contacto, y este la deriva a otra persona. La reconsideración de una carta de garantía rechazada va por correo, fuera del portal. Su pedido: que las áreas respondan, "o al menos tener el motivo de la demora para que también a su vez lo podamos explicar al cliente y no sea como que se están demorando y punto".
- **Desde el cliente (implant en Antapacay, 14 dic).** Cuando un colaborador cesa a mitad de mes, la implant pide la desafiliación a fin de mes y la "invisibilidad" desde el día del cese, para que la clínica ya no vea su cobertura y se pueda cobrar el recupero. La pide por correo al buzón de recepción exprés, que a veces responde que el afiliado ya está desafiliado. Hubo 2 o 3 casos negados que tuvo que escalar a la administradora de la cuenta, y el trámite toma 72 horas aunque, según ella, es "solo poner un check en el sistema". No sabe qué área lo atiende.
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** No hay un área que centralice los reclamos: llegan a la ejecutiva. Algunos asegurados reclaman en el libro de reclamaciones, no reciben respuesta y vuelven por el broker, y la ejecutiva va descubriendo a quién preguntar. Los tickets del centro de ayuda del portal no tienen un contacto que responda; en un caso, los correos al equipo del portal quedaron sin respuesta durante meses, hasta que el caso se escaló a una vicepresidencia. Las ejecutivas no tienen acceso al portal de corredores para ver lo que ve el broker: pidieron un usuario maestro y se lo negaron.
- **Causa raíz.** La experiencia reproduce la estructura interna: dos razones sociales, dos puertas de entrada y equipos por etapa, cada uno con su meta.
- **Quién lo menciona.** Noviembre: [Subgerente comercial de Empresas], [Analista de Configuración de planes], Cobranza (validación), [Gerente de Producto de Salud Colectiva]. Diciembre: [Responsable del equipo fiduciario de Marsh], [Jefa de la operación con Marsh], [Ejecutiva comercial de corredores], [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial E2], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], [Implant de RIMAC en Antapacay], ejecutiva de servicio E1.
- **Fuerza:** Fuerte.

### D4 · Facturas que el cliente no puede pagar tal como llegan

**En pocas palabras.** Las facturas salen con reglas de RIMAC (una por movimiento, por canales distintos, con plazos fijos) que no calzan con la forma en que el cliente aprueba y paga.

- **Qué pasa.** Cada endoso genera una factura, unas 5 a 6 al día ([Analista de Cobranza] y [Supervisora de Cobranza], Cobranza). En la renovación no se compensan altas y bajas ([Gerente de Pagos y Operaciones Empresa], Pagos y Operaciones). La EPS se factura en masa a inicio de mes, mientras FOLA y oncológico se facturan por Rímac Seguros con "facturas adelantadas" de 4 a 5 días. Se probaron dos cortes con un corredor grande y hubo que retroceder por el sistema. La masiva debería cerrar en 5 días hábiles y toma 6 o 7. El sistema central tiene un tope de 1,000 cuentas por descarga.
- **Lo que sumó diciembre.** [Ejecutiva comercial E2]: algunas facturas de renovación de multiempresas no se emiten (2 o 3 clientes al mes en su cartera) y hay que pedirlas a mano, cuando antes era automático. A veces la factura existe pero el broker no la ve en el portal. [Ejecutiva de servicio EPS y laborales]: cuando la prima está mal, el cliente paga igual y la corrección llega como endoso, no como factura limpia. [Ejecutiva comercial de corredores]: la factura del oncológico siempre llega después que la de la EPS.
- **Desde Marsh ([Responsable del equipo fiduciario de Marsh], 3 dic).** Marsh gestiona el 98% de sus trámites por buzón y el 2% por el portal. El portal tiene un tope de $14,000 por factura, no permite notas de crédito y registra los pagos uno por uno, así que no sirve para cuentas grandes. Antes de usar el portal para aplicar un pago, Marsh tiene que confirmar por correo que el saldo a favor es real, porque la contabilidad de RIMAC genera documentos negativos que no siempre lo son (una anulación que no se compensó con el documento original). [Responsable del equipo fiduciario de Marsh] cuenta que en otra aseguradora, La Positiva o Pacífico, los documentos "nacen con factura" y viajan al cliente en su estado de cuenta; quedó en confirmar en qué productos.
- **Desde el cliente (implant en Cencosud, 10 dic).** Cencosud tiene tres razones sociales y la EPS se factura a mes vencido. Cada mes la implant cruza a mano la descarga de RIMAC con la planilla del cliente, por código de colaborador, en un Excel lleno de fórmulas que trata "con agua bendita"; la primera vez le tomó de 8 de la mañana a medianoche. Después la liquidación pasa por la asistente de RR. HH., su jefa, el gerente de RR. HH. y a veces Chile, hasta que sale una orden de compra (SOLPED). Con ella pide la factura, que debe cargarse en el sistema de Cencosud en siete días o queda bloqueada y hay que anularla. Una diferencia de S/ 1 entre la factura y el sistema del cliente bloqueó una carga. EPS regular y oncológico se envían por correo a pagos; FOLA, AMC y los planes de subgerentes se cargan en el sistema del cliente, y la implant no sabe por qué van por caminos distintos.
- **Efecto en el cliente.** Registra facturas una por una y se atrasa ([Supervisora de Cobranza]). Paga con el paquete completo, así que una factura EPS de S/ 200 mil esperó a una FOLA de S/ 20 mil ([Analista de Cobranza]). Tiene plazos para declarar en su planilla electrónica ante SUNAT, el PLAME (Comercial, segmento Marsh).
- **Desde el cliente (implant en Repsol, 14 dic).** Repsol es un grupo de seis empresas. Por cada liquidación emite una orden de compra y una hoja de servicio, y la factura tiene que llevar esos números. La implant sube cada factura con su orden y su hoja al portal de Repsol para que se programe el pago; en EPS son varias facturas, una por plan y por empresa. Los calendarios no coinciden: el cuadro de primas EPS va hasta el día 5 y las órdenes llegan hacia el 21 o 22; el de FOLA va hasta el día 10; las inclusiones de SCTR de trabajadores de mina se facturan en cualquier momento y en menos de tres días.
- **Contraste (implant en Antapacay, 14 dic).** En Antapacay la facturación no es un dolor para la implant: el broker pide las facturas y le envía el detalle, y ella las sube al sistema del cliente con su visto bueno. No se cuenta como voz de este dolor.
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Las cuentas E1 son "muy manuales". Facturación genera cada mes un control de afiliados con los movimientos del 1 al 25, en Excel y en PDF, y la ejecutiva lo envía al broker. El broker lo valida y recién entonces pide por trámite la liquidación y la factura, con el detalle de prima, IGV y derecho de emisión. En E2 eso sale en automático. El portal permite incluir y excluir, pero no generar controles ni facturas: "sería un alivio para nosotros y para el facturador también".
- **Quién lo menciona.** Noviembre: [Analista de Cobranza], [Supervisora de Cobranza], [Gerente de Pagos y Operaciones Empresa], [Responsable de Facturación EPS y AMC]. Diciembre: [Responsable del equipo fiduciario de Marsh], [Jefa de la operación con Marsh], [Ejecutiva comercial E2], [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial de corredores], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], ejecutiva de servicio E1.
- **Fuerza:** Fuerte, con impacto directo en caja.

### D5 · Cartera que no es deuda: errores internos que parecen mora

**En pocas palabras.** Una parte de la deuda que persigue Cobranza nace en errores internos de emisión, facturación o aplicación de pagos, no en clientes que no quieren pagar.

- **Qué pasa.** [Analista de Cobranza]: "no es que no quiera pagar… nace en la emisión o facturación". En Facturación, 5 a 6 de cada 10 casos que reciben son reversiones ([Responsable de Facturación EPS y AMC], Facturación). Anular toma 4 a 5 días más 3 en Facturación, y la nueva factura reinicia el plazo de 30 días. Un abono que no concilia vuelve como deuda ([Supervisora de Cobranza], Cobranza): "para mí no se cierra porque… el documento sigue pendiente". Cobranza reconoce que una parte sí es deuda real y que "No llegamos muchas veces a todos los clientes".
- **Incidente de noviembre.** Una regla nueva de anulación anuló pólizas que no debían anularse. Hubo un fin de semana de rehabilitaciones y pases de atención. La causa tiene tres versiones (ver contradicciones). [Jefa de la operación con Marsh]: "no revisaron, no coordinaron, no validaron qué impacto tenía". [Gerente de Pagos y Operaciones Empresa]: "empezaron a buscar los culpables".
- **Desde Marsh ([Responsable del equipo fiduciario de Marsh], 3 dic).** Los estados de cuenta llegan una vez al día, hasta las 4 de la mañana, así que lo que ve el ejecutivo siempre es del día anterior. Al refinanciar, RIMAC anula la póliza y la crea de nuevo con otro número, sin avisar a Cobranza, y la cuenta por cobrar se infla; en el cierre de diciembre, con renovaciones masivas, pesa más. [Responsable del equipo fiduciario de Marsh] cuenta que hay comerciales que negocian con el cliente pagar a 60 días o firmar y pedir financiamiento después, y Cobranza no se entera hasta que pregunta. La cartera arrastra deudas de hasta 11 años sin castigar, que distraen del cobro reciente. Marsh cobra su comisión con la primera cuota, pero sigue cobrando las demás porque, si la póliza se anula por falta de pago, RIMAC le extorna la comisión. En otras aseguradoras el equipo que concilia es el mismo que cobra y los errores de aplicación se corrigen el mismo día.
- **Desde el cliente (implant en Cencosud, 10 dic).** Cencosud paga en bloque, por varios seguros a la vez, y RIMAC no sabe a qué factura corresponde cada abono. La implant pide la confirmación de pago al cliente y la manda a requerimientos para que se concilie. El año pasado el cliente reclamó un pago que había hecho y que no estaba conciliado. Cuando el cliente demora la orden de compra, recibe cartas de cobranza que amenazan con cortar la EPS, y una vez la implant tuvo que ir al gerente general de RR. HH.
- **Por qué importa la mora (equipo del estudio, 3 dic).** En riesgos humanos se provisiona desde el día 30 de mora, frente a los días 60, 90 y 120 en otros riesgos, así que cada atraso que nace en un error interno inmoviliza dinero antes. Dato de una conversación del equipo; por confirmar con Finanzas.
- **Desde el cliente (implant en Repsol, 14 dic).** El año pasado hubo cargos duplicados en el recupero y devoluciones al cliente por montos importantes. Cerrarlas tomó cerca de un mes y medio, y Comercial y las jefaturas fueron a disculparse en persona (D17).
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Si se incluye a alguien por error, no se puede excluir con la misma fecha salvo con un visto bueno excepcional; se excluye a fin de mes y se corrige con nota de crédito. Algunos clientes no aceptan endosos ni notas de crédito: "yo quiero mi facturación oleada y sacramentada, yo no me equivoqué". Entonces hay que anular el movimiento, y en un caso Operaciones necesitó el visto bueno de la gerencia. No sabe si el motivo del cliente es tributario o contable.
- **Causa raíz.** Gestionar la cartera por saldo y antigüedad mezcla la deuda real con errores internos, y la regla de cobranza se aplica sobre esa mezcla.
- **Quién lo menciona.** Noviembre: [Analista de Cobranza], [Responsable de Facturación EPS y AMC], [Supervisora de Cobranza], [Gerente de Pagos y Operaciones Empresa], [Gerente de Producto de Salud Colectiva]. Diciembre: [Responsable del equipo fiduciario de Marsh], [Jefa de la operación con Marsh], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], ejecutiva de servicio E1.
- **Fuerza:** Fuerte.

### D6 · Los sistemas ponen el límite

**En pocas palabras.** Los sistemas actuales no soportan el volumen ni los casos especiales, y obligan a trabajar a mano.

- **Qué pasa.** SAS genera coberturas nulas en cuentas complejas y "no soporta tanto movimiento" ([Analista de Configuración de planes], Configuración). Soporte técnico ha borrado prestadores al intervenir y se han perdido cambios. El sistema central rechaza la Ñ y tiene un tope de descargas. Al Workflow Salud "ya no se le puede meter plata" y se cae con unas 800 cuentas PYME ([Gerente de Producto de Salud Colectiva], Producto). TI responde "no se puede" sin explicar ([Gerente de Pagos y Operaciones Empresa], Pagos y Operaciones), y las mejoras quedan estancadas en tickets.
- **Lo que sumó diciembre.** [Ejecutiva comercial de corredores]: este año hubo caídas del sistema y constancias provisionales. [Ejecutiva de servicio EPS y laborales]: en EPS no hay cruce con RENIEC, que en laborales sí existe.
- **Con cautela.** TI no ha sido escuchado. Parte de esta lectura es de una voz y en caliente.
- **Desde el cliente (implant en Repsol, 14 dic).** El portal web empresa no permite excluir a un solo dependiente, solo al grupo familiar completo. Para pedir una reconsideración, Backoffice exige un único PDF con todos los documentos, y la implant tiene que unirlos a mano.
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** El portal no permite incluir recién nacidos, que tienen hasta 60 días para entrar con cobertura de enfermedades congénitas, ni cambiar de plan. Bajar de plan está permitido una vez por vigencia sin visto bueno, pero igual va por trámite; subir de plan solo se permite en la renovación, porque el afiliado podría subir justo antes de atenderse. El cambio de broker va por portal en Riesgos Generales y en EPS va por correo, con carta de nombramiento que la empresa valida.
- **Quién lo menciona.** Noviembre: [Analista de Configuración de planes], [Gerente de Pagos y Operaciones Empresa], [Gerente de Producto de Salud Colectiva]. Diciembre: [Ejecutiva comercial de corredores], [Ejecutiva de servicio EPS y laborales], [Implant de RIMAC en Repsol], ejecutiva de servicio E1.
- **Fuerza:** Media-fuerte.

### D7 · Configuración artesanal y sin control de calidad

**En pocas palabras.** Los planes se arman copiando otros y nadie revisa el resultado antes de que llegue al cliente, que descubre los errores en su factura o en la clínica.

Es el dolor con más apoyo entre las entrevistas.

- **Base que cambia cada mes.** Los moldes cambian mensualmente por prestadores, redes y copagos ([Analista de Configuración de planes], Configuración). Una cuenta simple toma 1 o 2 horas, una intermedia hasta 4 y una compleja 2 días. "Pero todo es copia de algo." Revisar es comparar visualmente un PDF con otro ("Es visual"). El agente de comparación que se estrenó este mes "nos ayuda un 80%", pero compara PDF contra PDF y no revisa reglas internas.
- **Nadie revisa a quien configuró.** En renovación, el emparejamiento del código de plan lo valida el mismo operador: "Nosotros mismos". "Malogramos una población." No existe un reporte de errores ([Ejecutiva de Operaciones de Emisión], Emisión). [Ejecutiva comercial de corredores]: "no hay un control de calidad en ninguna parte del proceso", y pone la carga de planes como prioridad uno. [Ejecutiva de servicio EPS y laborales] recuerda que "hace muchos años había un control de calidad… eran menos errores". Hoy los planes se arman copiando: "copian y pegan".
- **Lo que llega al cliente.**
  - Un prestador retirado de salud mental en junio seguía en un plan renovado en agosto, y RIMAC terminó reembolsando ([Ejecutiva de servicio EPS y laborales]).
  - Primas mal cargadas que el cliente paga igual; la corrección toma días y llega como endoso ([Ejecutiva de servicio EPS y laborales]).
  - El plan con código C107 cargado a un cliente que cerró con el C105; una fe de erratas de primas entre agosto y septiembre; un hijo mayor con otra prima en un plan multiempresa ([Ejecutiva comercial E2], Comercial E2).
  - Una renovación que se facturó desde abril con la propuesta equivocada: "Se dio cuenta el cliente, es lo peor". Y casos en que se corrigió el plan pero "nunca migraron a los asegurados" ([Ejecutiva comercial E2]).
  - Clínicas del plan base (Clínica Internacional, Jesús del Norte) sin emergencia configurada en Rímac Salud. La implant lo validó contra el plan un fin de semana, lo escaló a Suscripción y mientras tanto dio el pase a mano ([Implant de RIMAC en Cencosud]).
  - En la renovación de Cencosud, las tarifas venían dispersas; al armar una tabla limpia, la implant encontró que se habían enviado al cliente tarifas equivocadas para los hijos mayores de 18 ([Implant de RIMAC en Cencosud]).
  - Afiliados incluidos en la empresa equivocada por un código duplicado o un DNI cruzado que el emisor no revisa. El cliente lo descubre en la factura uno a tres meses después y el visto bueno retroactivo es difícil de conseguir. En las cuentas manuales de E1 la ejecutiva ve más errores que en E2, donde los movimientos son automáticos (ejecutiva de servicio E1).
- **Costo de corregir.** Explicación, pantallazo y correo de visto bueno para que Operaciones mueva a la población. Cuadro y nota de crédito que prepara Suscripción. Seguimiento de meses. "Si no lo carga bien, ya todo sale mal" ([Ejecutiva comercial E2]).
- **Desde el cliente (implant en Repsol, 14 dic).** En FOLA, Operaciones cargó población en un plan con otro coeficiente. La liquidación salió mal, y hubo que pedir el traslado al plan correcto y revertirla antes de enviar la siguiente.
- **Desde el cliente (implant en Antapacay, 14 dic).** El contrato se renueva en febrero o marzo, pero la póliza tuvo cambios hasta julio y, según la implant, la información se cargó incompleta o por partes. Cada mes encuentra los mismos errores en la base del recupero: la derivación a farmacia sale con el porcentaje de la consulta (80 u 85%) en vez del 95%, padres con recupero aunque pagan en la clínica, coberturas al 100% que no deberían serlo y copagos de clínicas mal cargados. Su arreglo: "Que los planes estén cargados de manera correcta en RIMAC Salud".
- **Causa raíz.** Un proceso hecho de copias, sobre una base que cambia cada mes, sin una segunda mirada ni medición del error. *Inferencia:* el control se habría quitado por costo, pero nadie lo ha confirmado.
- **Quién lo menciona.** Noviembre: [Analista de Configuración de planes], [Ejecutiva de Operaciones de Emisión], [Gerente de Producto de Salud Colectiva] (la carga de planes depende de dos personas). Diciembre: [Ejecutiva comercial de corredores], [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial E2], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], [Implant de RIMAC en Antapacay], ejecutiva de servicio E1.
- **Fuerza:** Fuerte.

### D8 · Lo que funciona depende de personas que escalan

**En pocas palabras.** Los casos avanzan porque alguien conoce a la persona indicada o insiste por WhatsApp, no porque el proceso los priorice.

- **Qué pasa.** [Jefa comercial de Adquisición de Empresas] consigue prioridad por amistades y escribiendo temprano; dice que "siempre he podido cumplir", gracias a escalar. [Subgerente comercial de Empresas] pide "un recurso adicional para pedir prioridad". [Gerente de Producto de Salud Colectiva]: "como sabe que es Pepito y que es Julito…" y "yo ya sé a quién llamar…". [Jefa de la operación con Marsh]: "para que algo se agilice yo tengo que intervenir"; lo que pide una administradora a Legal debería tener la misma prioridad que si lo pide ella. Dos casos suyos: el cuestionario anual de seguridad y datos de Microsoft, pedido a las áreas a inicios de octubre, no estuvo para el plazo del 12 de noviembre; y la presentación bimensual a RR. HH. del BBVA, que debería salir el día 2 para la reunión del día 5, sale el 4 a medianoche.
- **Lo que sumó diciembre.** [Ejecutiva comercial E2]: "yo agarro y me voy al otro lado y me siento al costado. No debería, porque todo debe fluir. Pero te atienden más rápido." [Ejecutiva de servicio EPS y laborales] trabaja "24/7 con el teléfono" y prioriza por llamadas de urgencia, luego por el orden de los correos. [Ejecutiva comercial de corredores]: Suscripción depende en la práctica de dos personas. [Ejecutiva de servicio EPS y laborales]: una bandeja de auditoría de SCTR depende en la práctica de un solo médico auditor.
- **Desde Marsh ([Responsable del equipo fiduciario de Marsh], 3 dic).** Un caso crítico solo avanza por WhatsApp con personas de Cobranza, no por los canales formales. Para Marsh un caso es crítico por el tamaño del cliente y por cuántas veces se repite el problema. Escribe por WhatsApp a tres personas del equipo de [Gerente de Pagos y Operaciones Empresa], que "internamente han presionado" hasta que se asigna una ejecutiva; con el responsable de aplicaciones de pago no ha obtenido respuesta. Su pedido principal es un interlocutor con poder de decisión para esos casos.
- **Desde el cliente (implant en Cencosud, 10 dic).** La implant recibió la cuenta en un traspaso de un viernes, grabado en Teams, que vio diez veces. Antes, la cuenta pasó por dos reemplazos de diez días y se perdió la historia: anulaciones que los colaboradores pedían directo a la implant anterior. El cliente concluyó que "Rimac siempre se equivoca". Hoy la cuenta se sostiene en su Excel de movimientos, sus contactos para cartas de garantía y reembolsos, y sus noches de trabajo. Persigue al único médico auditor de SCTR, como contó [Ejecutiva de servicio EPS y laborales].
- **Desde el cliente (implant en Repsol, 14 dic).** La facturación de Repsol depende de una facturadora. Cuando sale de vacaciones, su reemplazo tiene otras funciones y las facturas se atrasan; la implant escala con la jefatura de Cobranza para pedir prioridad. En noviembre, las facturas del recupero llegaron a las 8 o 9 de la noche del día límite, y el cliente escribió por WhatsApp, llamó y escribió en el grupo que comparten con el broker.
- **Desde el cliente (implant en Antapacay, 14 dic).** Para acelerar una auditoría, la implant escribe directo al médico auditor y reconoce que es "un poquito intensa". Si nadie responde, copia a la administradora de la cuenta y a su supervisora para que insistan. Los fines de semana: "Escalo, escribo a todo el mundo hasta que alguien me responda". La cuenta se cubre con dos implants que rotan 10 días cada una y se pasan entre ellas los casos abiertos.
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Cada segmento de Servicio tiene un cupo diario de 15 trámites prioritarios para Operaciones y 3 para Cobranza; lo demás espera el plazo normal de 3 a 5 días. En E2 había unos 50 corredores y días con 30 pedidos de urgencia. En E1 son cinco o seis corredores, pero de uno solo le escriben unas 20 personas de operaciones y 5 de cobranzas, y todas piden urgencia. Para el resto se piden favores a Operaciones y a supervisores: "algunos ayudan, algunos no". Atiende primero WhatsApp y llamadas, y después los correos en orden; ese día tenía 146. Los brokers grandes tienen el número directo de la gerencia comercial. Como no hay un lineamiento claro, prefiere preguntar antes de decir que no. Al llegar al equipo armó su propio manual en Word con procesos y contactos, y lo pasó a compañeras nuevas: "¿por qué no hacen un manual de ejecutiva de servicio?"
- **Causa raíz.** No hay una señal de prioridad compartida, así que el arreglo personal resuelve el caso y esconde la causa. El servicio depende de quién escala.
- **Quién lo menciona.** Noviembre: [Jefa comercial de Adquisición de Empresas], [Subgerente comercial de Empresas], [Gerente de Producto de Salud Colectiva]. Diciembre: [Responsable del equipo fiduciario de Marsh], [Jefa de la operación con Marsh], [Ejecutiva comercial E2], [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial de corredores], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], [Implant de RIMAC en Antapacay], ejecutiva de servicio E1.
- **Fuerza:** Fuerte.

### D9 · La renovación se juega con desventaja

**En pocas palabras.** RIMAC llega a la renovación con ajustes de prima altos que no puede explicar bien ni anticipar, frente a competidores que proponen ajustes menores.

- **Qué pasa.** Se cotiza con un censo recortado, sin mayores de 50, y el ajuste por edad aparece al renovar ([Jefa comercial de Adquisición de Empresas], Comercial: "Elimina el dígito… en el momento de la renovación sale"). Después de dos años de ajustes, el cliente espera 0% o la inflación ([Gerente de Producto de Salud Colectiva], Producto). [Jefa de la operación con Marsh]: RIMAC propone 40% donde Pacífico propone 15%; en una cuenta de unos S/ 5 millones Pacífico ofrece 1% y el piso de RIMAC es 8.5%; cuatro cuentas por unos S/ 25 millones están "en la cuerda floja". Un cliente suyo renovó tres años con 0% y trajo Vida Ley y SCTR; tras un caso de alto costo, la propuesta salió con 46%, va en 27% y aún no se acerca a la competencia. El piso depende del tamaño, la antigüedad, el histórico y la rentabilidad: este año se dejó ir una cuenta grande tras cinco años de pérdidas. Antamina, que paga unos S/ 60 millones de prima al año, fue a concurso el año pasado y RIMAC la retuvo ofreciendo dos personas destacadas en la mina.
- **Por qué pasa, según Comercial (diciembre).**
  - *Siniestralidad.* [Ejecutiva comercial de corredores] describe una crisis: un sistema de carga de facturas en clínicas, hacia 2024-2025, generó atraso; los ajustes se quedaron cortos un año y medio y luego vinieron dos años de ajustes de dos dígitos. Hubo cuentas perdidas.
  - *IBNR.* [Ejecutiva comercial de corredores] estima el de RIMAC en 10-12 frente a 3-4 de Pacífico ([Jefa de la operación con Marsh] había dicho 10 frente a 2). Ejemplo de [Ejecutiva comercial de corredores]: 90 a 96% de siniestralidad observada pasa a 150% con IBNR, y eso lleva a ajustes de 40 a 50%.
  - *Data.* Suscripción proyecta con 15 meses porque los tres últimos son data abierta: las clínicas mandan la información final después de unos tres meses ([Ejecutiva comercial E2], Comercial E2). [Ejecutiva comercial de corredores] dice que la data abierta pasó de 3 a 6 u 8 meses. El cliente lo lee como un cobro doble ("los estafa") y pide ver lo reciente: "¿de qué me sirve que me muestres data julio…". RIMAC dejó de proyectar a mitad de vigencia porque crea expectativas que el broker y el cliente toman como promesa.
  - *Cambio estándar.* Todas las renovaciones salen con un cambio estándar de red (una clínica pasa, por ejemplo, de la red 1 a la red 3 o 4), y la negociación se hace sobre eso.
- **Desde el cliente (implant en Cencosud, 10 dic).** Cencosud llevó la renovación a concurso con Pacífico y Sanitas. Los colaboradores piden migrar de plan por el alza de la prima y reclaman que el tope de cobertura del plan base (S/ 30,000) no sube mientras la prima sí. Según la implant, la jefa de RR. HH. renovó en parte por el servicio: "no me la quiten".
- **Cómo se negocia.** [Ejecutiva comercial E2]: una cuenta con varios casos de alto costo salió con 90% de ajuste y cerró en 32.5% con un aporte de S/ 250 mil al año. Otras palancas son traer los laborales o vida que están en otra aseguradora, o canjear la oferta de valor por ajuste. Cuando se negocia a nivel gerencial con presupuesto comercial, la ejecutiva queda mal frente al broker que pidió lo mismo antes.
- **Tensión estratégica ([Ejecutiva comercial de corredores], una voz).** "nosotros destruimos a Pacífico en servicio… pero en control del gasto… Pacífico hace una mejor gestión". La gestión de salud solo cubre a las cuentas más grandes (unas 20 a 25) y no hay un área de inteligencia comercial. [Ejecutiva comercial de corredores] plantea que el ecosistema vertical (clínica y farmacia propias dentro del resultado de la EPS) podría encarecer el gasto. Es una hipótesis que hay que validar con datos, no una conclusión.
- **Desde el cliente (implant en Repsol, 14 dic).** Repsol renueva en abril. La negociación la llevan Comercial y Marsh; las implants solo asisten a la reunión final, donde se habla de siniestralidad y cambios, no de servicio. Según la implant, la unidad de salud laboral del cliente valora el servicio y la transparencia de las implants, y lo que más arriesga 2027 son los errores operativos.
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Por lo que ha escuchado, las cuentas se pierden sobre todo por prima: la competencia baja el precio para ganar una cuenta que no conoce, y RIMAC no puede igualarlo cuando la cuenta tuvo mucha siniestralidad. Es de segunda mano.
- **Causa raíz.** La rentabilidad se defiende con factores que el canal no puede explicar a tiempo ni anticipar al cliente. Según [Gerente de Producto de Salud Colectiva], la renovación pesa mucho más que la venta nueva (unos 40 millones de venta nueva al año frente a una cartera de unos 1,700 millones).
- **Quién lo menciona.** Noviembre: [Jefa comercial de Adquisición de Empresas], [Gerente de Producto de Salud Colectiva]. Diciembre: [Jefa de la operación con Marsh], [Ejecutiva comercial de corredores], [Ejecutiva comercial E2], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], ejecutiva de servicio E1.
- **Fuerza:** Media-fuerte. El mecanismo se repite; las cifras son de una o dos voces.

### D10 · Nadie explica el plan

**En pocas palabras.** Nadie se encarga de que el colaborador, RR. HH. o el broker entiendan qué cubre el plan, y eso termina en reclamos.

- **Qué pasa.** No hay una bienvenida estándar ni correos de los asegurados, y los crónicos migran sin un flujo ([Subgerente comercial de Empresas], Comercial, que pide "un proceso estandarizado" en lugar de depender de una buena persona). Las implants nacieron como voceras de beneficios y hoy resuelven problemas operativos (Comercial, segmento Marsh). Según [Jefa de la operación con Marsh], dependen mucho de la administradora de la cuenta aunque ven un solo cliente, y les faltan capacitación, autonomía y empoderamiento. Las gestoras de salud, en cambio, ven las unas 24 cuentas más grandes y les muestran su siniestralidad con planes de acción.
- **Lo que sumó diciembre.** [Ejecutiva comercial E2], que fue implant y hacía inducciones mensuales: "Ellos no entienden qué es un deducible o qué es un copago." Sus casos tipo son tres. Un médico que cobra como particular por encima de la tarifa del convenio y luego el reembolso no procede. Un medicamento comprado fuera de la clínica, cuando por crédito lo habría enviado la farmacia. Una cirugía con un honorario extra que el paciente pagó sin saber. Todo termina en "mi seguro es una porquería". Los brokers tampoco leen el plan: preguntan qué vacuna cubre o qué es una extensión de receta ([Ejecutiva comercial E2], Comercial E2; [Ejecutiva de servicio EPS y laborales], Servicio). [Ejecutiva de servicio EPS y laborales] los llama para enseñarles, pero rotan. [Ejecutiva comercial E2] ofreció a un broker una charla de preguntas frecuentes.
- **El broker E2.** Algunos brokers nacionales trabajan sin oficina, con socios que traen cuentas y cada uno con su propio operativo, sin capacitación ([Ejecutiva comercial E2]). Las consultas que el broker debería resolver llegan a la ejecutiva comercial de RIMAC.
- **El portal sí funciona, pero se usa poco.** Para los brokers que lo usan, el portal resuelve reembolsos, inclusiones, exclusiones, constancias y facturas, y emite pólizas EPS en el día. Muchos prefieren escribir para "evitar la fatiga". [Responsable del equipo fiduciario de Marsh] matiza: para operaciones de volumen el portal no alcanza (ver D4).
- **Desde Marsh ([Responsable del equipo fiduciario de Marsh], 3 dic).** El cliente no siente la consecuencia de no pagar su seguro, a diferencia de un servicio que se corta o una tarjeta que se bloquea. [Responsable del equipo fiduciario de Marsh] dice que los comerciales venden sin explicar qué pasa si no se paga o si se anula la póliza, y que el cambio que hace falta es cultural y empieza en la venta.
- **Desde el cliente (implant en Cencosud, 10 dic).** Los colaboradores de Cencosud no entienden por qué sube la prima si el tope no cambia, y piden migrar de plan. La implant explica coberturas, extensiones de receta y reembolsos, y acompaña a pacientes oncológicos que llegan al tope del plan base.
- **Desde el cliente (implant en Repsol, 14 dic).** Muchos afiliados no usan la app para reembolsos y prefieren que lo haga la implant. Cuando la clínica no sube un documento, el afiliado cree que la que demora es la aseguradora, y la implant le explica y le pide que presione a la clínica. Una exclusión que entró en la renovación llega como rechazo a pacientes que seguían un tratamiento cubierto, y hay que pedirles informes antiguos para reconsiderarla.
- **Desde el cliente (implant en Antapacay, 14 dic).** Muchos afiliados, sobre todo padres, creen que el seguro cubre todo lo que indique el médico. Cuando una clínica cobra una garantía al alta o no entrega la liquidación, el afiliado culpa a la aseguradora: "ya piensan que el seguro es el malo, no la clínica". Como el copago se descuenta por planilla, piden su reporte de consumos para saber cuánto les van a descontar. El ácido hialurónico, que en años anteriores se daba para cualquier diagnóstico por errores de auditoría de clínicas y de RIMAC, hoy se cubre solo para diagnósticos específicos; la implant lo explica afiliado por afiliado y el sindicato lo aceptó "a regañadientes".
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Los brokers grandes de E1 le piden lo que el portal ya hace, como constancias e inclusiones, mientras que los brokers chicos de E2 se autogestionan. Ella lo ve como actitud y falta de acompañamiento. Cuando era responsable del portal capacitaba cada semana o cada 15 días, la medían por la tasa de uso y había una persona que atendía a los corredores por teléfono y correo. Hoy hay un centro de ayuda con tickets y sin un contacto. Con Cobranza pasa algo parecido: los lineamientos para generar facturas o hacer un pago agrupador llegan al broker, pero no los entiende, y las capacitaciones son masivas y sin seguimiento.
- **Causa raíz.** Explicar el plan se trata como un servicio aparte y no como parte del producto. Nadie es dueño de que el colaborador entienda lo que tiene.
- **Quién lo menciona.** Noviembre: [Subgerente comercial de Empresas]. Diciembre: [Responsable del equipo fiduciario de Marsh], [Jefa de la operación con Marsh], [Ejecutiva comercial E2], [Ejecutiva de servicio EPS y laborales], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], [Implant de RIMAC en Antapacay], ejecutiva de servicio E1.
- **Fuerza:** Fuerte.

### D11 · Las decisiones llegan al cliente antes que a quien da la cara

**En pocas palabras.** Los cambios de red, de reglas o de personas se ejecutan sin avisar antes a Comercial, a las implants ni al broker, que se enteran por el cliente.

- **Qué pasa.** [Jefa de la operación con Marsh] le pone "un cero de nota" a la comunicación interna. Cuídate cambió sin avisar a Comercial, las anulaciones de noviembre se ejecutaron sin coordinar y la explicación de los factores de renovación llegó meses después. Tampoco sabe quién es quién en Salud: entran personas nuevas, como una doctora para Cuídate, sin aviso a Comercial. No cuestiona las decisiones, sino que no se comuniquen a tiempo, y pide acordar qué se le cuenta al broker para que sea aliado. [Gerente de Producto de Salud Colectiva]: "la comunicación ha dolido un montón. Yo lo cambio, se lo cuento al comercial y el asegurado se entera cuando ya está tocándole la puerta a la clínica". Las cartas salen sin motivo, la farmacia extendida se retiró y un centro de imágenes salió de la red en diciembre.
- **Lo que sumó diciembre.** [Ejecutiva de servicio EPS y laborales]: "comercial debería de saber primero… son los clientes o a veces los brokers que se enteran primero". [Ejecutiva comercial E2]: Suscripción avisa después que cambiaron las primas multiempresa, cuando la renovación ya salió con las anteriores. Matiz de [Ejecutiva comercial E2]: la comunicación interna "ha mejorado", aunque no sabe "cómo les irá a los otros".
- **Desde Marsh ([Responsable del equipo fiduciario de Marsh], 3 dic).** Pide que RIMAC avise con anticipación sus cambios de procesos, de estructura y de personas: "si nosotros no estamos enterados de los movimientos que hace RIMAC… nos quedamos sin piso y no sabemos cómo defendernos".
- **Quién lo menciona.** Noviembre: [Gerente de Producto de Salud Colectiva]. Diciembre: [Responsable del equipo fiduciario de Marsh], [Jefa de la operación con Marsh], [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial E2].
- **Fuerza:** Fuerte.

### D12 · La operación se come el tiempo de la relación con el cliente

**En pocas palabras.** Comercial pasa el día resolviendo errores operativos y le queda poco tiempo para renovar y cuidar a sus clientes.

- **Qué pasa.** [Jefa de la operación con Marsh]: la función debería ser renovar y fidelizar, pero el día se va en facturas mal emitidas, configuraciones tardías y errores del broker, y ya no hay tiempo para presentar siniestralidad y beneficios. [Subgerente comercial de Empresas]: "yo per se no me encargo de la emisión, pero si algo falla, el cliente lo ve como mi responsabilidad". Desde 2021 la misma jefatura lleva fidelización y venta nueva, y se pierden ventas por propuestas tardías. El equipo de [Jefa de la operación con Marsh] tiene seis administradoras de cuenta y cinco ejecutivas de servicio, y la ejecutiva de servicio ve todo. El broker, en cambio, tiene especialistas por proceso e implants de cara al asegurado y de back, unas 100 a 120 en total.
- **Lo que sumó diciembre.** [Ejecutiva comercial de corredores]: "terminamos siendo el pack de todas las áreas", es decir, quien carga con lo que no resuelven las demás. Propone un frente de operaciones como el que tienen los brokers. En humanos, la ejecutiva de servicio escala el 80% de los casos a Comercial. [Ejecutiva de servicio EPS y laborales] sumó grupos de 15 o más empresas tras una redistribución de cartera. [Ejecutiva comercial E2] guarda en su bandeja cada correo abierto "hasta que no se me haya cerrado todo", y "el día a día te gana".
- **Conflicto de canal.** El equipo que atiende directo a cuentas grandes también trata con clientes que tienen broker, y eso genera llamadas de atención del broker ([Ejecutiva comercial E2]). Los documentos del equipo registran que algunos brokers bloquean el contacto directo con el cliente.
- **Causa raíz.** Cada defecto de D1 a D7 vuelve a Comercial como trabajo operativo, y el tiempo que podría compensar la brecha de D9 se gasta en apagar incendios.
- **Quién lo menciona.** Noviembre: [Subgerente comercial de Empresas], [Gerente de Producto de Salud Colectiva]. Diciembre: [Jefa de la operación con Marsh], [Ejecutiva comercial de corredores], [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial E2].
- **Fuerza:** Fuerte.

### D13 · La trama de afiliados entra sin validar

**En pocas palabras.** La lista de afiliados entra con errores (DNI, nombres, códigos) porque nadie la valida al recibirla, y eso deja a personas sin cobertura activa.

- **Qué pasa.** El broker manda DNI o apellidos mal escritos ([Ejecutiva de Operaciones de Emisión], Emisión). [Ejecutiva de servicio EPS y laborales] estima errores en el 10 a 15% de la masiva y más en las inclusiones una por una: dígitos del DNI, mayúsculas, tipo de documento. En EPS no hay cruce con RENIEC. La corrección va por ticket a verificación de datos. Si la trama de una póliza nueva viene mal, Operaciones la rechaza completa ([Ejecutiva comercial E2], Comercial E2). Emisión activa primero a los asegurados no observados, así que el día 1 puede quedar con parte de la población activa y parte no.
- **Desde el cliente (implant en Cencosud, 10 dic).** Los movimientos dependen de la planilla de Cencosud. Las inclusiones entran hasta el 20 para iniciar el 1 (con excepción hasta el 25). Los ceses llegan en dos cortes, hacia el 25 y entre el 2 y el 3 del mes siguiente. La implant lleva su propio Excel de movimientos (recién nacidos, hijos que cumplen 18) y lo manda a RR. HH. cada 20. Cuando RR. HH. no avisa un cese, pide anularlo con fecha pasada después de que el colaborador ya se atendió, y se discute quién paga (tres casos). Un colaborador que pasa de una razón social a otra se cobra en la planilla equivocada.
- **Caso de diciembre ([Ejecutiva de servicio EPS y laborales]).** Un club deportivo con menores de edad con contrato no podía inscribirlos como titulares. Suscripción usó al padre como titular con una marca de "invisibilidad". No hay una solución de fondo, ya pasó en otras carteras y nadie lo mapeó antes: "esperan a que sucedan estos casos y después están elevándolo a legal, recién correteando a suscripción".
- **Desde el cliente (implant en Repsol, 14 dic).** Las inclusiones de EPS entran hasta el 20 o 22 para iniciar el 1 del mes siguiente; las de FOLA, en el mismo mes. Cada inclusión va en una carpeta con declaración de salud, actas y DNI al buzón de recepción. El portal web empresa solo excluye al grupo familiar completo, así que excluir a un dependiente también va por el buzón. Hacia el 25, la implant arma un consolidado para el broker, que lo pasa a Oncosalud; Oncosalud ha llegado a pedir DNI de afiliados de hace cinco años.
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Hay inclusiones en la empresa equivocada por un código duplicado o un DNI que el emisor no cruza (D7). La queja llega de la otra empresa, que no reconoce a la persona.
- **Causa raíz.** No hay validación en la entrada; la calidad del dato depende de quien llena la trama.
- **Con cautela.** El "3 de cada 5 tramas" que circulaba era un ejemplo en una sesión, no una medición. El 10 a 15% es de una sola voz.
- **Quién lo menciona.** Noviembre: [Ejecutiva de Operaciones de Emisión], [Jefa comercial de Adquisición de Empresas]. Diciembre: [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial E2], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], ejecutiva de servicio E1.
- **Fuerza:** Media-fuerte. El mecanismo se repite; la cifra es de una voz y se debe medir.

### D14 · La renovación vive en el correo y depende de la memoria

**En pocas palabras.** La renovación se negocia por correo, sin un expediente con estados ni alertas, así que depende de que cada persona recuerde lo pendiente.

- **Qué pasa.** [Gerente de Producto de Salud Colectiva]: "Todos esos idas y vueltas son correos…". La orden de colocación llega incompleta. Por regla, si no hay propuesta 60 días antes, el cliente renueva "bajo las mismas condiciones y sin ajuste"; un broker puede dejar dormir una propuesta "30 días" en su bandeja, y "Ganar un mes de prórroga es ganar un mes de ajuste menos". Hay confirmaciones que llegan incluso después de iniciada la vigencia, y los plazos no se pueden anticipar: "hoy eso no es predictivo". Mientras la póliza está en renovación, no se pueden incluir asegurados nuevos.
- **Lo que sumó diciembre ([Ejecutiva comercial E2], Comercial E2).** Mientras se negocia, todo está en correo; el workflow recién se usa al cerrar. Cuando Suscripción devuelve el workflow, "no nos llega ninguna alerta tampoco", y si la comercial no da el clic final la renovación se queda ahí "hasta que el broker te dice mi factura". Con cadenas de correos y varias propuestas, se cierra sobre la equivocada: la factura llega con el plan que el cliente no eligió y la corrección termina en notas de crédito. Pide alertas por correo sin respuesta a los dos días y poder marcar el grado de urgencia.
- **Desde el cliente (implant en Cencosud, 10 dic).** La presentación de renovación de Cencosud traía las tarifas dispersas. La implant armó su propia tabla de primas y así encontró tarifas equivocadas que ya se habían enviado al cliente.
- **Plazos que no cuadran.** [Analista de Configuración de planes] habla de 4 meses de anticipación, Producto de 90 y 60 días antes de la vigencia (T-90 y T-60), Operaciones de 60 días en EPS y 45 en AMC. La norma exige avisar cambios con 45 días (por validar con Legal).
- **Causa raíz.** La renovación no tiene un expediente propio con estados y alertas; el estado vive en la bandeja de cada persona.
- **Quién lo menciona.** Noviembre: [Gerente de Producto de Salud Colectiva], [Analista de Configuración de planes]. Diciembre: [Ejecutiva comercial E2], [Ejecutiva comercial de corredores], [Implant de RIMAC en Cencosud].
- **Fuerza:** Fuerte.

### D15 · Dos velocidades: AMC, oncológico y FOLA van más lentos que la EPS

**En pocas palabras.** AMC, oncológico y FOLA van por canales más lentos que la EPS, aunque cada vez más clientes compran los productos juntos.

- **Qué pasa.** Oncológico, AMC y FOLA van por buzón y Back Office, no por el portal ni el Workflow Salud ([Analista de Configuración de planes], Configuración; [Ejecutiva comercial de corredores], Comercial de corredores). [Ejecutiva comercial de corredores]: renovar toma de 20 a 30 días, y los movimientos de 72 horas a una semana. La factura del oncológico llega siempre después que la de la EPS. Cada año hay más cuentas con EPS y oncológico juntos. El oncológico sale después que la EPS en la venta nueva ([Gerente de Producto de Salud Colectiva], Producto; [Subgerente comercial de Empresas], Comercial). Un cambio de plan oncológico de "sanos" a "enfermos" exige un documento médico y pasa por atención al cliente antes del cambio ([Ejecutiva de servicio EPS y laborales], Servicio).
- **Desde el cliente (implant en Cencosud, 10 dic).** En Cencosud, la EPS regular y el oncológico se facturan y envían por correo a pagos, mientras FOLA, AMC y los planes de subgerentes se cargan en el sistema del cliente. Los pagos llegan en bloque y mezclan EPS, FOLA y otros seguros.
- **Qué le pasa al cliente.** El cliente compra un paquete y lo recibe en dos tiempos, con dos documentos y dos puertas.
- **Desde el cliente (implant en Repsol, 14 dic).** En Repsol, EPS y FOLA los ven las implants, el oncológico va por Oncosalud a través del broker, y SCTR y Vida Ley los gestiona el broker. Cada riesgo tiene su calendario y su flujo, pero la implant factura y sube al portal del cliente las facturas de casi todos. El recupero se factura aparte de la prima.
- **Causa raíz.** Dos razones sociales con sistemas y canales distintos, y una oferta que ya se vende junta.
- **Quién lo menciona.** Noviembre: [Analista de Configuración de planes], [Gerente de Producto de Salud Colectiva], [Subgerente comercial de Empresas], [Analista de Cobranza]. Diciembre: [Ejecutiva comercial de corredores], [Ejecutiva de servicio EPS y laborales], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol].
- **Fuerza:** Fuerte.

### D16 · El servicio en vigencia se resuelve por insistencia

**En pocas palabras.** Cartas de garantía, reembolsos y auditorías avanzan cuando alguien insiste, y fuera de Lima y fuera de horario cuesta más.

- **Qué pasa.** [Ejecutiva de servicio EPS y laborales]: las auditorías de clínicas rechazan atenciones que corresponden; las clínicas sin un representante de RIMAC sufren más; la bandeja de Soluciones EPS no hace el seguimiento completo. [Ejecutiva comercial E2]: una entrega de medicamentos de la farmacia lleva días escalada; los reembolsos por compras fuera de la clínica requieren visto bueno y seguimiento; los asegurados de pólizas recién emitidas que se atienden el fin de semana generan llamadas y reembolsos.
- **Desde el cliente (implant en Cencosud, 10 dic).** Las cartas de garantía avanzan persiguiendo a médicos auditores por Teams y por un grupo de WhatsApp de representantes. Los reembolsos se destraban con contactos personales. Cuando la clínica del plan tiene dos meses de espera para terapias, la implant coordina las citas.
- **Desde el cliente (implant en Repsol, 14 dic).** Los reembolsos de lentes salen en 3 o 4 días, pero los que llevan informes pueden tardar 10. Los de más de unos 800 pasan por médico auditor, y el monto aprobado suele ser distinto del que figura en el sistema. Según la implant, en el último mes unos 8 reembolsos tuvieron que volver a ingresarse o reconsiderarse. Las clínicas le dicen al afiliado que ya ingresaron la carta de garantía cuando aún no lo han hecho; en un caso la carta entró el 10 y se respondió el 11. El broker interviene solo en casos grandes, para presionar.
- **Desde el cliente (implant en Antapacay, 14 dic).** Los afiliados de Antapacay trabajan en turnos de 10 por 10 y viven o trabajan a cinco o seis horas de Cusco o de Arequipa. Auditoría médica responde en 48 horas, pero muchos solo bajan a la ciudad para atenderse y no quieren esperar más de 24. Si no hay respuesta, el caso sube al sindicato, a Bienestar Social y al área legal del cliente: "quienes estamos dando la cara pues somos las implantes". Según la implant:
  - De las reconsideraciones que pide al médico auditor, cerca del 60% se rechaza y el 40% se aprueba. Cuando cambia el médico auditor de la clínica, una medicación aprobada se niega dos semanas después.
  - Las cartas de garantía de menos de 10 o 15 mil soles salen en 6 a 24 horas, pero si se rechazan, la clínica no avisa al afiliado, que acude a Bienestar Social. En un caso reciente se perdieron 48 a 72 horas.
  - Cuidafarma envía por delivery la medicación rechazada en la clínica, pero en provincias nadie la aplica, a diferencia de Lima, y las clínicas no aplican medicación refrigerada ni de otra farmacia.
  - Una clínica de Arequipa cobra S/ 800 de garantía al alta a todos los afiliados aunque tengan cobertura al 100%, y la mayoría de clínicas no entrega preliquidación; según la implant, tienen hasta 12 meses para facturar.
  - Los lentes y monturas tienen montos más altos que en otras pólizas. Las ópticas piden respuesta en minutos aunque el plazo es de 48 horas, y como facturan después, el sistema no muestra un beneficio que otra óptica dio la semana anterior.
  - La mina trabaja todos los días, pero las oficinas de RIMAC atienden hasta el viernes. Pide apoyo el fin de semana para emergencias, auditorías, cirugías y cartas de garantía.
- **Desde servicio (ejecutiva de servicio E1, 15 dic).** Posventa atiende cada día la parte médica: EPS, auditoría de SCTR y accidentes personales. El portal web empresa ya no muestra al broker el diagnóstico de una carta de garantía rechazada, por confidencialidad, así que el broker pregunta a la ejecutiva por qué se rechazó.
- **Causa raíz.** *Inferencia:* el servicio en vigencia se apoya en bandejas sin dueño del caso de punta a punta, igual que la emisión.
- **Quién lo menciona.** Diciembre: [Ejecutiva de servicio EPS y laborales], [Ejecutiva comercial E2], [Implant de RIMAC en Cencosud], [Implant de RIMAC en Repsol], [Implant de RIMAC en Antapacay], ejecutiva de servicio E1. En noviembre apareció de forma indirecta (pases de atención, cartas de garantía).
- **Fuerza:** Fuerte. Seis voces con casos concretos, todas desde quien atiende; faltan Dirección Médica, auditoría y el Hub.

### D17 · El recupero: copagos que RIMAC cobra después y se corrigen a mano

**En pocas palabras.** En algunas cuentas, RIMAC cobra después a la empresa el copago de las atenciones, y armar ese cobro cada mes exige corregir a mano errores que se repiten.

- **Qué pasa.** En Repsol, el afiliado no paga en la clínica la parte del costo que le toca. RIMAC se la factura a cada empresa del grupo y la empresa la descuenta por planilla. Según la implant, son unos 150 a 180 mil al mes (162 mil en octubre y 179 mil en septiembre). El circuito tiene cinco pasos:
  - TI baja todo lo que figura en el sistema, sin las condiciones del cliente.
  - Suscripción limpia la base: saca atenciones de más de un año y planes de latencia o potestativos.
  - La implant la revisa contra lo contratado y la devuelve si encuentra errores.
  - El cliente la confirma, el mismo día o al siguiente.
  - Suscripción pone los números de liquidación de las seis empresas y la facturadora asignada cambia el vencimiento a siete días y emite.
- **El plazo.** La implant envía el reporte el día 1 o 2. El cliente necesita las facturas hacia el día 6 o 7 para pasarlas a planillas.
- **Casos.** Cargos duplicados y devoluciones al cliente el año pasado, que tomaron cerca de un mes y medio. En noviembre, facturas entregadas a las 8 o 9 de la noche del día límite, con la facturadora de vacaciones.
- **Por qué importa.** Es ingreso directo de RIMAC. Según la implant, un error en el recupero puede pesar más que el precio en la próxima renovación.
- **Desde el cliente (implant en Antapacay, 14 dic).** Antapacay también tiene recupero, con otro circuito. A fin de mes la implant pide la base a TI, la recibe al día siguiente, la revisa en Excel contra la última póliza vigente que le envía la administradora de la cuenta y la manda al broker hacia el día 5. El broker la revisa y, si está bien, la pasa al área de honorarios del cliente; si no, la devuelve. Revisar toma 1 o 2 días, a veces más, porque los errores de carga se repiten cada mes (D7) y desde hace un mes y medio el broker exige que el porcentaje salga exacto según la cobertura. Un centro de imágenes factura resonancias como consultas. Para cobrar el recupero de quien cesa hay que pedir su invisibilidad (D3). Para la implant, este trabajo "no debería ser manual", porque un error perjudica a RIMAC o a los afiliados.
- **Causa raíz.** *Inferencia:* las condiciones del cliente y los planes no están bien en el sistema que genera la base, así que se corrigen a mano cada mes. En Repsol la emisión depende de una sola persona; en Antapacay, de dos implants y del broker.
- **Quién lo menciona.** Diciembre: [Implant de RIMAC en Repsol], [Implant de RIMAC en Antapacay]. Las dos cuentas lo arman distinto; falta saber cuántas más lo tienen.
- **Fuerza:** Media. Dos voces del mismo rol en dos cuentas, con casos; falta verlo con Facturación, TI y Suscripción.

## 3. Mapa de dolores

| Dolor | Nace en | Se nota en | Voces nov · dic | Fuerza |
| --- | --- | --- | --- | --- |
| D1 Promesa que no llega | Cotización, adjudicación | Configuración, 1ª factura, cobranza | 6 · 4 | Fuerte |
| D2 Día 1 de vigencia | Calendario, broker, creación del cliente | Clínica, RR. HH. | 4 · 2 | Fuerte |
| D3 Estaciones sin dueño | Diseño organizacional | Todas las etapas | 4 · 9 | Fuerte |
| D4 Facturas que no sirven para pagar | Reglas de facturación, sistema, ciclo de pago del cliente | Programación de pago | 4 · 8 | Fuerte |
| D5 Cartera que no es deuda | Emisión, facturación, aplicación | Cobranza, caja | 5 · 5 | Fuerte |
| D6 Límites de los sistemas | Sistemas heredados | Configuración, emisión | 3 · 4 | Media-fuerte |
| D7 Configuración sin control | Copias, moldes mensuales | Prima, red, factura del cliente, recupero | 3 · 7 | Fuerte |
| D8 Depende de quién escala | Sin señal de prioridad | Servicio desigual según quién insiste | 3 · 9 | Fuerte |
| D9 Renovación en desventaja | Siniestralidad, IBNR, data | Fuga de cuentas | 2 · 6 | Media-fuerte |
| D10 Nadie explica el plan | Fin de la venta | Reclamos, consultas al comercial | 1 · 8 | Fuerte |
| D11 Decisiones antes del aviso | Áreas que deciden solas | Comercial, broker, asegurado | 1 · 4 | Fuerte |
| D12 Operación contra relación | Defectos D1-D7 | Renovación, venta nueva | 2 · 4 | Fuerte |
| D13 Trama sin validar | Broker, planilla del cliente, entrada sin cruce | Día 1, clínica, anulaciones retroactivas | 2 · 5 | Media-fuerte |
| D14 Renovación en el correo | Sin expediente ni alertas | Factura, nota de crédito | 2 · 3 | Fuerte |
| D15 Dos velocidades | Dos razones sociales | Paquete en dos tiempos | 4 · 4 | Fuerte |
| D16 Servicio por insistencia | Bandejas sin dueño, horario y distancia | Clínica, reembolso, provincia | 0 · 6 | Fuerte |
| D17 Recupero a mano | Condiciones del cliente y planes mal cargados | Planilla del cliente, ingreso de RIMAC | 0 · 2 | Media |

## 4. Lectura transversal

1. **Aguas arriba se crea, aguas abajo se paga.** La mayoría de los dolores nacen antes de la emisión: en la venta, la configuración, la trama y la renovación. Mejorar la pantalla del broker sin tocar lo de adentro "no es la mascarita" ([Gerente de Pagos y Operaciones Empresa], Pagos y Operaciones).
2. **El cliente es el control de calidad.** No hay una segunda mirada en configuración, carga ni renovación, y el error se descubre en la factura o en la clínica. Esto cambia el orden de las prioridades: un control simple antes del cliente puede valer más que acelerar una estación.
3. **El correo es el sistema.** Negociación de renovaciones, AMC y oncológico, casos del Hub y alertas personales viven en bandejas. Lo que no está en un sistema no se puede medir ni priorizar.
4. **Se mide la etapa y nadie mide el resultado.** Los estándares de emisión (3, 5, 4 y 7 minutos por tarea) no incluyen la espera. Se proponen cuatro hitos del cliente: afiliados activos el día 1 con el plan correcto, primera factura utilizable, paquete completo para pagar y pago aplicado.
5. **Los estados técnicos no son cierres.** Apto, activo, generado, enviado, abonado y aplicado parecen finales pero no lo son; el cliente queda entre dos estados.
6. **La capacidad se planifica en soles y se consume en interacciones.** Las cuentas chicas generan tanto trabajo como las grandes y reciben menos prioridad.
7. **La prioridad la fija la cercanía o el cargo.** Sin plazos comprometidos entre áreas, avanza lo de quien escala o va a sentarse al lado. Donde sí hay una regla, es un cupo: 15 trámites prioritarios al día para Operaciones y 3 para Cobranza por segmento de Servicio, que con brokers grandes no alcanza.
8. **Explicar el plan es parte del producto.** El reclamo de "mi seguro no sirve" suele nacer de algo que nadie explicó a tiempo, no de una cobertura mal dada.
9. **Servicio contra control del gasto.** Comercial siente que gana en servicio y pierde en precio. El buen servicio no compensa una brecha grande de ajuste (Comercial, segmento Marsh), y la causa del ajuste está en la gestión de la siniestralidad, no en la operación. Desde Marsh se ve al revés: el cliente elige por servicio, y el broker le dice a cada cliente en qué es fuerte y en qué es débil cada aseguradora. En Cencosud, según la implant, el servicio pesó en una renovación que fue a concurso; en Repsol, la implant cree que lo que más arriesga la próxima renovación son los errores operativos.
10. **Los dolores ya estaban en 2023.** Lo que falta es dueño y medición, no diagnóstico. Hay riesgo de escepticismo, así que conviene entregar victorias visibles temprano.
11. **La cuenta vive en una persona.** En Cencosud, la memoria de la cuenta, el cruce de planillas, los plazos de pago del cliente y los contactos para destrabar casos están en la implant y en su Excel. Un traspaso de un viernes y dos reemplazos cortos bastaron para que el cliente dijera "Rimac siempre se equivoca". Lo que funciona depende de que esa persona se quede. En Repsol pasa lo mismo del lado de RIMAC: cuando la facturadora de la cuenta sale de vacaciones, las facturas se atrasan. En Antapacay, el cliente pide una implant exclusiva todo el tiempo, y dos se turnan 10 días cada una.
12. **El ciclo de pago del cliente no está en el diseño.** RIMAC piensa en emitir y facturar; el cliente piensa en aprobar, cargar y pagar, con sus propias reglas y plazos. Si la factura no calza con ese ciclo (razón social, monto exacto, ventana de siete días, orden de compra), no se paga a tiempo aunque esté bien emitida. En Repsol, además, la condición de vencimiento a siete días no está en el sistema y se corrige a mano en cada factura.
13. **Lo que se cobra después también es ingreso.** El recupero de Repsol y el de Antapacay se corrigen a mano cada mes, con circuitos distintos, y son ingreso directo de RIMAC. En Antapacay, la causa principal es la carga de planes (D7): si los planes estuvieran bien en el sistema, la base saldría limpia. Es más fácil de medir que el servicio y puede ser una primera victoria visible.
14. **El servicio no es igual fuera de Lima ni fuera de horario.** En una minera de provincia, los afiliados trabajan todos los días y viven lejos de la clínica, pero auditoría responde en 48 horas, las oficinas cierran el fin de semana y Cuidafarma no tiene quién aplique la medicación. Lo que en Lima es una demora, allá es un viaje perdido o un sindicato que escala. Es una sola voz.
15. **El autoservicio necesita acompañamiento.** El portal funciona para quien lo usa, pero los brokers grandes siguen pidiendo a la ejecutiva lo que podrían hacer solos. Según la ejecutiva de servicio E1, el uso subía cuando había capacitación frecuente, una persona que respondía y una meta de uso; hoy hay un centro de ayuda sin contacto. Coincide con [Ejecutiva comercial E2], que ve el portal subutilizado por costumbre. Es una sola voz desde servicio.

## 5. Estado de las hipótesis

Se usa la numeración del plan de investigación (H1 a H12) más las cinco que sumó el cruce del 24 de noviembre.

| Hipótesis | Estado | Base |
| --- | --- | --- |
| H1, H4, H11 (diferencias entre actores, relación y necesidad real del cliente) | Sin evidencia | Requieren voz externa. |
| H3 Diferencias entre segmentos | Primera señal | La ejecutiva de servicio E1 compara E2 y E1: en E1 las cuentas son manuales, los brokers tienen equipos grandes y piden más, y el cupo de urgencias no alcanza. Hay señales internas de que PYME y multiempresa reciben menos prioridad. Una voz interna. |
| H5 Diferencias por provincia | Primera señal | En Antapacay (Espinar, Cusco): auditoría en 48 horas frente a afiliados que viajan cinco o seis horas, sin atención el fin de semana y Cuidafarma sin quién aplique la medicación fuera de Lima. Una voz desde la implant. |
| H2 Dolores concentrados en suscripción, emisión y renovación | Parcial | Se concentran en traspasos, configuración y renovación, y se extienden a facturación y cobranza. |
| H6 Altas, bajas y endosos causan reprocesos en facturación y cobranza | Respaldada (interna) | D4, D5. |
| H7 El cliente usa atajos paralelos | Respaldada, con una voz desde el cliente | Fuerte del lado interno (correo, Excel). En Cencosud, la implant lleva su propio Excel de movimientos, RR. HH. pide anular ceses con fecha pasada y los colaboradores pedían anulaciones directo a la implant anterior. En Repsol, la implant y el cliente comparten un cuadro de movimientos y montos que alimentan cada mes. En Antapacay, el recupero se revisa y corrige en un Excel compartido. Visto por las implants, no por el cliente. |
| H8 Poca visibilidad en cuentas con broker | Respaldada, con una voz de broker | El broker participa en 19 de los 48 pasos; no ve facturas; conflicto de canal. Marsh: estados de cuenta con un día de atraso, pólizas refinanciadas con otro número sin aviso y saldos a favor que hay que confirmar por correo. El broker ya no ve en el portal el diagnóstico de una carta rechazada, y las ejecutivas de servicio no ven el portal de corredores. |
| H9 El broker juzga a la aseguradora por el esfuerzo operativo | Primera voz directa | Marsh juzga por servicio: tamaño del cliente y recurrencia definen lo crítico, y pide un interlocutor con poder de decisión. Una sola voz. |
| H10 Dimensión social para el broker | Débil | Llamadas de atención por contacto directo, regalos a clientes. |
| H12 Brokers persona natural frente a agencias | Primera señal | Brokers E2 sin oficina, con socios y sin capacitación (una voz). |
| H13 El cliente necesita un paquete pagable | Respaldada | D4. En Cencosud, la factura tiene que calzar con la razón social, el monto exacto, la orden de compra y una ventana de siete días. En Repsol, con la orden de compra, la hoja de servicio y un vencimiento a siete días. |
| H14 La primera liquidación es el primer control de lo negociado | Respaldada | Errores de plan y prima aparecen en la factura (D7, D14). En Cencosud, la implant cruza cada liquidación contra la planilla del cliente. En las cuentas E1, el broker valida un control de afiliados antes de pedir la liquidación. |
| H15 El día 1 es gente atendida con el plan correcto | Respaldada | D2, D13. |
| H16 OC, visto bueno y validaciones son controles de fondo | Parcial | Visto bueno del broker, validadores en persona. En Cencosud y en Repsol, la orden de compra del cliente decide si la factura se puede emitir y pagar. En E1, la validación del control de afiliados por el broker cumple ese papel. |
| H17 Los errores internos llegan al cliente | Respaldada, fuerte | D7. |

## 6. Contradicciones y cifras que no cuadran

1. **Causa del incidente de anulaciones de noviembre, tres versiones.** [Gerente de Pagos y Operaciones Empresa]: los endosos se contaron como cuotas impagas. [Jefa de la operación con Marsh]: se sumó una liquidación de 2021 a dos de 2026. [Gerente de Producto de Salud Colectiva]: pagos hechos entre el día 2 y el 5, después de la corrida de anulación. La regla antigua anulaba a la cuarta factura impaga (unos 120 días); la nueva avisa a los 30 días y resuelve al día 91, y Legal indica que solo cuenta la prima de renovación. Las tres pueden ser ciertas en cuentas distintas.
2. **Soporte.** [Jefa de la operación con Marsh]: "las áreas de soporte no dan soporte". [Subgerente comercial de Empresas]: "jamás he recibido una negativa… así está diseñado el proceso". No es una contradicción de fondo: nadie dice que no, pero la lentitud está en el diseño.
3. **IBNR y su causa.** [Jefa de la operación con Marsh]: 10 frente a 2 de Pacífico, por pasar a auditar el 100% de las facturas de clínicas. [Ejecutiva comercial de corredores]: 10-12 frente a 3-4, tras un sistema de carga de facturas en clínicas que generó atraso. Puede ser el mismo hecho visto desde dos lugares. Lo debe confirmar Actuarial.
4. **Data abierta.** [Ejecutiva comercial E2]: tres meses. [Ejecutiva comercial de corredores]: pasó de 3 a 6 u 8 meses.
5. **Anticipación de la renovación.** 4 meses ([Analista de Configuración de planes], Configuración), 90 y 60 días antes de la vigencia (Producto), 60 días EPS y 45 AMC (Operaciones).
6. **Plazo de emisión de venta nueva.** Hasta 15 días hábiles ([Ejecutiva comercial de corredores]), 15 a 20 días ([Ejecutiva comercial E2], vía manual), en el día por el portal.
7. **Fecha de la liquidación.** Automática el día 7 ([Gerente de Producto de Salud Colectiva]) frente a "del día 20 al último hábil".
8. **Cobertura de la masiva.** Cerca del 80% de cuentas EPS ([Responsable de Facturación EPS y AMC], Facturación) y 80-85% con cierre hacia el día 10 ([Supervisora de Cobranza], Cobranza), sobre unas 10,425 pólizas EPS. El 93% que circulaba no tiene fuente.
9. **Implants.** Unas 30 (dos supervisoras con 15 cada una); Repsol tiene dos, una por sede, y Antapacay dos que se turnan 10 días cada una. Según [Jefa de la operación con Marsh], en la cartera Marsh hay implants en Repsol, BBVA, Cálidda, Antamina e Intercorp; en Antamina llegaron hace año y medio como parte de la oferta para retenerla. [Gerente de Producto de Salud Colectiva] dice que pasaron del canal a Ejecución Comercial; [Jefa de la operación con Marsh], que pasaron de Comercial a Salud. No está claro a quién reportan hoy. [Jefa de la operación con Marsh] dijo que nacieron como voceras de beneficios; la implant de Cencosud hace sobre todo trabajo operativo (movimientos, facturación, seguimiento de pagos) y escala por la administradora de la cuenta.
10. **Cifras de negocio.** Asegurados EPS 480 mil o 420 mil; PYME 12% de la prima "120 M" frente a una cartera de unos 1,700 M (el 12% daría unos 200 M); AMC PYME 3 o 30 M; meta de [Subgerente comercial de Empresas] 7 o 15 M al mes sin periodo claro; ajuste de cierre 2026 cerca de 9% frente a una meta de 11% para 2027.
11. **Tasa de error de tramas.** "3 de 5" fue un ejemplo; 10 a 15% es una estimación de una voz.
12. **Control de calidad.** [Ejecutiva de servicio EPS y laborales] dice que existió hace años; [Ejecutiva comercial de corredores], que no existe en ninguna parte. Compatible si se retiró.
13. **Comunicación interna.** "Un cero de nota" ([Jefa de la operación con Marsh]) frente a "ha mejorado" ([Ejecutiva comercial E2]), según el equipo y el vínculo de cada una.
14. **El portal.** [Ejecutiva comercial E2]: funciona y se usa poco por costumbre. [Responsable del equipo fiduciario de Marsh]: lo usan para el 2% de los trámites porque no sirve para volumen. Pueden ser ciertas las dos: sirve para trámites sueltos y no para cuentas grandes. [Responsable del equipo fiduciario de Marsh] agrega que RIMAC capacitó a Marsh para hacer en el portal lo que antes hacía un equipo de RIMAC, sin que Marsh tenga ese equipo. La ejecutiva de servicio E1 agrega una tercera lectura: el portal se usaba más cuando tenía acompañamiento, y los brokers grandes no lo usan por actitud y falta de seguimiento.
15. **Dos tipos de implant.** RIMAC tiene implants en las empresas, como la de Cencosud. Marsh también asigna implants a sus clientes, que según [Responsable del equipo fiduciario de Marsh] son autónomos y usan el buzón y el portal de RIMAC. En una misma cuenta pueden convivir los dos. En Repsol, Marsh no tiene implant sino una ejecutiva asignada, que gestiona SCTR y Vida Ley y pide a las implants de RIMAC prioridad y facturas. En Antapacay conviven dos implants de RIMAC y dos del broker, que piden las facturas y revisan el recupero. Conviene distinguir las dos figuras al diseñar y al contar.
16. **Dos circuitos de recupero.** En Repsol, Suscripción limpia la base antes de que la vea la implant; en Antapacay, la limpian las implants y la revisa el broker. Puede que ninguna de las dos sea la regla de RIMAC; falta preguntarlo a Facturación y a Suscripción.

## 7. Riesgos de este análisis

- **Casi solo voces internas.** Cada área tiende a ver el error en la de al lado. Fuera de las oficinas de RIMAC solo hablan un broker, en una entrevista exploratoria, y tres implants que trabajan para RIMAC dentro del cliente. Lo que se dice de la empresa cliente es de segunda mano. Ninguna conclusión sobre clientes está validada con ellos.
- **Cifras de una sola voz.** IBNR, ajustes, tasa de error de tramas, plazos de implementación, montos de cuentas y montos de recupero vienen de entrevistas, no de datos. No usarlas como línea base.
- **Transcripciones automáticas con ruido.** Nombres, cifras y algunas frases pueden estar mal transcritos. Las citas se revisaron en contexto, pero conviene confirmar las que se usen en una presentación.
- **Automatizar defectos.** En una sesión se dijo que "lo que se define aquí es lo que se va a diseñar con Google". Si el diseño parte del AS IS sin corregir D1, D7 y D13, el defecto quedará en el sistema nuevo.
- **Temas para Legal.** La continuidad de cobertura que Suscripción niega en algunos casos (riesgo de multa); el aviso de 45 días para cambios de renovación; la inscripción de menores con contrato como titulares; el uso de IA sobre tramas (también para Seguridad de la Información).
- **Afirmaciones sobre clínicas y proveedores.** El cobro de garantía al alta, la falta de preliquidación y la facturación de resonancias como consultas vienen de una sola voz. Confirmarlo con la red de clínicas antes de nombrarlas fuera del equipo.
- **Afirmaciones sobre empresas vinculadas.** Lo dicho sobre la farmacia y el ecosistema vertical viene de una o dos voces y toca a empresas del grupo. Tratarlo como hipótesis, no como hallazgo.
- **Nombres de personas y clientes.** El informe usa nombres porque es material de trabajo del equipo. Antes de circularlo fuera de ese equipo, conviene reemplazar personas por roles y revisar los nombres de clientes.

## 8. Vacíos

- **Voces que faltan.** Suscripción, que es la prioridad uno según dos entrevistas de diciembre; Actuarial; renovaciones; TI; Postemisión y endosos; PYME directa; el Hub de Soluciones; Dirección Médica y auditoría; implants de otras cuentas; gestión de canal. Fuera de RIMAC: empresas en voz propia (RR. HH. y cuentas por pagar), asegurados, otros brokers grandes y los brokers E2. Del lado broker solo se escuchó a Marsh. El plan prevé 12 empresas y 8 brokers.
- **Material que falta.** La transcripción de la sesión de validación de Facturación (solo hay resumen) y un tramo de 46 minutos de la sesión de alineamiento.
- **Datos que faltan.**
  - Volumen y rechazo de tramas por día, y errores por tipo.
  - Porcentaje de afiliados activos el día 1.
  - Reversiones por causa y notas de crédito por error de plan o prima.
  - Errores de configuración detectados por el cliente (hoy no hay reporte).
  - Renovaciones cerradas después del inicio de vigencia.
  - Tiempo de respuesta de Suscripción a ajustes y cotizaciones.
  - Casos por canal (correo frente a Salesforce).
  - Tiempo entre abono y aplicación.
  - Facturas anuladas porque no se cargaron a tiempo en el sistema del cliente.
  - Saldos a favor que no son reales.
  - Cuentas con recupero, monto mensual y errores por cuenta.
  - Facturas que requieren cambio de vencimiento, y cuánto demora ese cambio.
  - Reembolsos y cartas de garantía estancados, por etapa.
  - Auditorías, cartas de garantía y emergencias que llegan el fin de semana en cuentas de provincia.
  - Monto mensual del recupero de Antapacay (se preguntó y no se respondió) y errores por tipo.
  - Tiempo de la invisibilidad de cesados y casos negados.
  - Trámites urgentes pedidos por día frente al cupo de 15 y 3, por segmento.
  - Inclusiones en la empresa equivocada, y clientes que no aceptan endosos ni notas de crédito.
- **Personas sugeridas por las entrevistadas.** [Jefa de la operación con Marsh] sugirió a tres personas del equipo Marsh, dos cuentas grandes y distintas como casos (Antamina y BBVA) y cinco renovaciones de enero y febrero para verlas de cerca, y ofreció contar una renovación en curso. [Ejecutiva comercial de corredores] sugirió un perfil estratégico, una jefatura de operaciones y una de servicio, y evitar fin de mes. Con [Responsable del equipo fiduciario de Marsh] quedó pendiente una reunión de seguimiento. Con Cencosud quedó pendiente preguntar a su responsable de pagos si puede pagar por host to host. Con la implant de Repsol quedó pendiente una sesión corta sobre el cambio de vencimiento de las facturas.
- **Material ofrecido.** La ejecutiva de servicio E1 ofreció compartir el manual de ejecutiva de servicio que armó para sí misma en Word. Falta pedirlo.
- **Competencia.** La implant de Repsol oyó que Mapfre pagaba más rápido las indemnizaciones de Vida Ley, y el equipo menciona un canal de atención por WhatsApp de Mapfre como referencia. Ninguna de las dos cosas está verificada.

## 9. Próximos pasos sugeridos

1. **Entrevistar a Suscripción y a Actuarial** antes que a nadie más. Explican D7, D9 y D14, y hoy solo se conocen por lo que dicen de ellos.
2. **Diseñar un control de calidad mínimo antes del cliente** como primera victoria visible: segunda revisión por muestreo de planes configurados y renovados, una regla que detecte prestadores retirados y un reporte de errores. Puede ir junto con la ficha de particularidades de D1.
3. **Medir los cuatro hitos del cliente** con los datos de emisión y facturación, y sumar un quinto: errores que detecta el cliente (notas de crédito y reprocesos por error de plan o prima).
4. **Rastrear seis casos de punta a punta.** Venta nueva EPS con oncológico; renovación con cambio de código de plan; cuenta EPS más FOLA; renovación multiempresa corregida con nota de crédito; una cuenta con varias razones sociales, desde la planilla del cliente hasta el pago aplicado (Cencosud); y el recupero de Repsol, desde la base de TI hasta el descuento por planilla.
5. **Hacer un análisis sin culpables del incidente de anulaciones** para cerrar las tres versiones.
6. **Probar arreglos baratos para la renovación.** Un tablero semanal de renovaciones abiertas por fecha de vigencia, una sola propuesta vigente por cuenta y un aviso cuando Suscripción devuelve el workflow.
7. **Probar una guía del plan en lenguaje simple** y preguntas frecuentes para brokers E2, partiendo de lo que [Ejecutiva comercial E2] ya ofreció a un broker.
8. **Salir a campo con clientes y más brokers, y volver con Marsh.** Qué vive RR. HH. el día 1, cómo programa el pago cuentas por pagar, cuánto esfuerzo le cuesta al broker cada trámite y por qué no usa el portal. Cencosud y Repsol son buenos primeros clientes: las implants pueden abrir la puerta a RR. HH., salud laboral y pagos. En el seguimiento con [Responsable del equipo fiduciario de Marsh], profundizar en salud colectiva.
9. **Revisar con Legal** los temas de la sección de riesgos.
10. **Antes de cerrar el diseño con Google**, marcar qué pasos del AS IS son defectos que se deben eliminar y no automatizar.
11. **Proteger la continuidad de las implants y de quienes facturan cuentas especiales.** Un traspaso estándar de cuenta (historia, particularidades, calendario de pagos del cliente, contactos) y un respaldo cuando la implant o la facturadora salen de vacaciones. Hoy la cuenta se sostiene en una o dos personas. Para las ejecutivas de servicio, el manual que una de ellas armó por su cuenta puede ser el punto de partida de uno oficial.
12. **Probar recordatorios de pago desde la emisión.** Es una idea del equipo del estudio: capturar al emitir o renovar los datos de quien paga en la empresa y avisarle antes del vencimiento. Si se confirma que en riesgos humanos se provisiona desde el día 30 de mora, cada día ganado libera dinero.
13. **Mapear el recupero.** Qué cuentas lo tienen (Repsol, Antapacay y otras), cuánto suma al mes, cómo pasa de TI a la factura y cuántas veces se corrige. Llevar las condiciones del cliente a la base y el vencimiento a siete días al sistema puede quitar dos pasos manuales. Conviene hacerlo con la facturadora de la cuenta Repsol y con las implants de Antapacay. Antapacay ya está confirmado: corregir la carga de planes de esa cuenta (farmacia, padres, copagos de clínicas) es una prueba barata para ver si la revisión mensual desaparece.
14. **Revisar el servicio fuera de Lima y fuera de horario.** Ver con Dirección Médica y auditoría si las cuentas mineras o de provincia pueden tener un canal de prioridad el fin de semana para auditorías y cartas de garantía, y cómo se aplica en provincias la medicación que envía Cuidafarma. Conviene escuchar también a la implant que atiende las clínicas de Arequipa.
15. **Revisar el cupo de trámites prioritarios.** Medir cuántas urgencias piden por día los brokers de cada segmento frente al cupo de 15 y 3, y ver qué podría salir del cupo si el portal hiciera, con acompañamiento, recién nacidos, bajas de plan y cambios de broker.

## 10. Contraste con fuentes externas

Fuentes del repositorio de investigación, casi todas de otros mercados. Sirven para hacer mejores preguntas, no como prueba.

- **D4.** La empresa con EPS descuenta como crédito el 25% de sus aportes a EsSalud, con tope en el monto de la factura de la EPS (F-1266). Una factura con error puede costarle crédito tributario al cliente.
- **D9, D11, D14.** Las condiciones mínimas de la SBS exigen avisar por escrito los cambios de renovación con 45 días y dar al menos 30 para rechazar (F-1264; por confirmar para todos los seguros de grupo). La explicación tardía puede ser un tema de cumplimiento.
- **D9.** El costo médico global sube cerca de 10% al año entre 2024 y 2026 (F-88).
- **D9.** Una aseguradora digital tuvo que retractarse en 2021 por presumir IA en reclamos (F-168). Conviene hablar de "pagar solo lo que corresponde", no de "la IA revisa".
- **D2, D13.** En un programa público de inscripción, cerca del 25% de los archivos llegaban con errores y se bajó a cerca de 10% (F-1227). Es un orden de magnitud, no una meta.
- **D3.** Los mensajes de estado proactivos bajaron 50% las llamadas por estado en un caso de siniestros (F-1213).
- **D5.** La primera causa de desconfianza en aseguradoras peruanas es "no cumplen el servicio ofrecido" (47%) (F-1).
- **D10, D12.** Las plataformas digitales de beneficios mantienen un equipo humano (F-1254) y el intermediario persiste por razones estructurales (F-180). En Perú la confianza sube con corredor (F-1).
- **Tensión servicio y precio.** [Jefa de la operación con Marsh] dice que el servicio no retiene si la brecha de precio es grande. Evidencia externa débil dice que el servicio lento es la primera razón para cambiar de proveedor (F-1206) y que los promotores renuevan 3.5 veces más (F-1216). Ambas pueden ser ciertas según el tamaño de la brecha.
