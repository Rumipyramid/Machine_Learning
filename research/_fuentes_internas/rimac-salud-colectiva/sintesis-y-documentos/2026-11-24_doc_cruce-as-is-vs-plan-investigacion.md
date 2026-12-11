---
titulo: "2026-11-24_doc_cruce-as-is-vs-plan-investigacion"
fecha: "2026-11-24"
fecha_confianza: "consta en el documento"
tipo: "Documento de trabajo interno (análisis)"
tema: "Cruce del AS IS interno con el plan de investigación"
participantes:
  - "CoE Diseño Estratégico (autor)"
proyecto: "Transformación de procesos de Salud Colectiva (EPS y AMC) · RIMAC"
clasificacion: "Conocimiento interno RIMAC — no circular fuera del equipo"
fuente_original: "2026-11-24_cruce_as_is_interno_vs_plan.md"
nombre_previo: "2026-11-24_cruce_as_is_interno_vs_plan.md"
---
# Cruce del AS IS interno con el plan de investigación

> **🔒 Privacidad RIMAC · riesgo alto.** Información interna de RIMAC. En Pregúntale a Mu solo se ve con el código del ojo. Motivo: Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. Registro: `research/fuentes/privacidad_rimac.md`.


**Fecha:** 2026-11-24 · **Tipo:** Documento de trabajo interno (análisis)

> Cuerpo copiado sin editar desde la fuente original. Los nombres propios, sistemas y cifras pueden venir deformados por el transcriptor: ver el glosario de variantes en `00_indice.md`.

---

CoE Diseño Estratégico · RIMAC · 24 de noviembre de 2026 · Documento de trabajo

> **Estado.** Análisis, no acuerdos. Nada de lo que contiene está decidido. Los puntos marcados `[Pendiente de confirmación]` requieren la validación de [Líder del estudio, CoE 1] antes de pasar al plan o a la bitácora.
>
> **Insumos analizados.** `Salud_Colectivos_AS_IS_MD_madre.md` y `Journey_Salud_Colectivos_AS_IS.html`, que comparten el mismo set de datos (48 pasos, 7 etapas, 115 conexiones). Se contrastaron con `plan_investigacion_salud_colectiva_contexto.md` (versión de noviembre), el informe *Tres voces, una falla de traspaso* (19-nov) y las transcripciones de [Gerente de Pagos y Operaciones Empresa] (11-nov), [Jefa comercial de Adquisición de Empresas] (17-nov) y [Gerente de Producto de Salud Colectiva] (18-nov).
>
> **Convención.** `[Propuesta]` texto sugerido para el plan. `[Pendiente]` falta una decisión. `[Pendiente de confirmación]` hay información que lo resolvería, pero falta tu validación.

---

## 0. Qué tipo de insumo es

Es una síntesis del AS IS interno. Se construyó con las cuatro sesiones de validación que ya están en el proyecto (Configuración, Emisión, Facturación y Cobranza empresas) y con el informe *Tres voces*. Es una fuente secundaria interna:

- No es una sesión de acuerdos: no trae decisiones ni cambios de rumbo.
- No es voz externa. Los pasos donde aparecen empresa o broker están reconstruidos desde la mirada interna, y el propio documento reconoce que falta observar «la recepción por clientes».
- Los tiempos y porcentajes son reportes de sesión. No se revisaron logs ni expedientes reales.

Su valor para el estudio es de encuadre: indica dónde toca RIMAC al cliente y qué podría estar pasando del otro lado. No dice qué vive el cliente.

Las fuentes que el MD cita por enlace apuntan a una biblioteca externa. Los documentos de base sí están en el proyecto.

---

## 1. Qué complementa, por sección del plan

### §5 Procesos que vive el cliente

Es el ajuste más importante. Al cruzar los 9 procesos del plan con las 7 etapas del AS IS, aparecen huecos en ambos sentidos.

| Proceso del plan | Pasos AS IS | Observación |
| --- | --- | --- |
| 1. Relacionamiento | A01 | Solo viene del discovery, con poco detalle |
| 2. Cotización y venta | A02–A04 | — |
| 3. Suscripción | Interno (A03, A04, bloque C) | El cliente no lo ve directamente |
| 4. Coaseguro | — | No aparece en el AS IS |
| 5. Emisión | E01–E06 | Meta interna: cobertura efectiva el día 1 de vigencia |
| 6. Despacho | E09 | Postemisión no se observó directamente |
| 7. Renovación | R01, R02, C02, C07, E08 | Configuración interviene antes de negociar |
| 8. Endosos | C10, E10, F08 | El AS IS separa dos cosas que el plan junta: cambiar una condición del plan (C10) y mover a una persona (E10) |
| 9. Cobranza | B01–B06 | El broker y el área de cuentas por pagar del cliente aparecen como actores |
| *Sin equivalente* | **Facturación F01–F11** | Seis pasos con actores externos (F01, F05–F09) |
| *Sin equivalente* | **Servicio en vigencia S01–S03** | El asegurado en la clínica: ahí se manifiesta un error de configuración |
| *Sin equivalente* | **Conciliación B07–B09** | Un abono sin aplicar vuelve como deuda; una anulación incorrecta deja sin cobertura |

### §6 Hipótesis

- **H6 (movimientos en vigencia y reprocesos en facturación).** Tiene respaldo interno. Los movimientos posteriores al corte generan documentos adicionales y reprocesos (FA5, F08, CB3), y [Gerente de Pagos y Operaciones Empresa] describe el mes de renovación sin neteo (C1).
- **H8 (visibilidad de la empresa en cuentas intermediadas).** El AS IS la amplía. El broker participa en 19 pasos, incluidos la validación de facturas, el armado del paquete documental y la gestión de pendientes de cobranza (B01, B02, B05). Su rol no termina en la emisión.
- **Hipótesis nuevas.** Ver la sección 5 (H13 a H17).

### §7.2 Muestra

Al rastrear las fuentes del paso A01 aparecen declaraciones de [Gerente de Producto de Salud Colectiva] (18-nov) que el plan todavía no integra. Se detallan en las secciones 2 y 3.

### §7.3 Guía

El AS IS da anclas concretas para el recuerdo, la línea de tiempo y las tarjetas de etapas:

- **Artefactos:** censo, propuesta en PDF, prospecto de renovación, comunicado, trama en Excel, póliza electrónica, liquidación revisable en web, factura, estado de cuenta, orden de compra y avisos de deuda.
- **Momentos de calendario:** día 1 de vigencia, liquidación de cuentas nuevas cerca del día 20, factura el último día hábil y cierre de mes.

### §9 Análisis

Los códigos de paso del AS IS pueden servir de columna vertebral para la matriz actor × etapa. Si cada job o dolor externo se etiqueta con los pasos internos donde se origina, el traspaso al To Be queda trazable.

La condición es usar el mapa solo en el análisis, no en la guía. Si el participante recorre las etapas internas, se pierde el lenguaje propio del cliente y se introduce sesgo de encuadre.

---

## 2. Pendientes que el cruce ayuda a resolver

- **Pymes con venta directa (pendiente de §7.2)** `[Pendiente de confirmación]`
  - [Gerente de Producto de Salud Colectiva] (18-nov): «hay un gran bloque de clientes directos en PYME». Ese bloque lo gestiona [Responsable de PYME directa] con dos analistas, 100% por correo. El paso A01 del AS IS recoge lo mismo.
  - Es una declaración de un stakeholder, no una cifra.
  - Si se confirma, las simulaciones A y C son viables y [Responsable de PYME directa] es la vía natural de reclutamiento para las Pymes directas.
- **Rol del área de cuentas por pagar del cliente.** El AS IS la ubica en el registro y la programación del pago (B01, B02, B05, B06). Sustenta la propuesta de perfil de la sección 4.

---

## 3. Contradicciones y tensiones con el plan vigente

1. **Facturación como efecto indirecto o como punto de contacto directo.**
   - El plan (§5) dice que los efectos de facturación se capturan de forma indirecta.
   - El AS IS describe contacto directo: la empresa revisa la primera liquidación en web, declara cómo se divide la prima, emite órdenes de compra y da visto bueno (F06, F07).
   - Si no se pregunta por facturación como etapa propia, se pierde uno de los momentos más cargados.
2. **La inferencia «empresas con Marsh = corporativas».**
   - El plan (§7.2) la usa en las simulaciones.
   - [Gerente de Producto de Salud Colectiva] (18-nov) menciona Pymes intermediadas por Marsh.
   - La inferencia queda debilitada, aunque probablemente sigue siendo la norma.
3. **Falta el segmento Estado.**
   - [Gerente de Producto de Salud Colectiva] (18-nov) habla de cuatro segmentos: corporativo, Estado, empresa y PYME. Estado opera a la vez como segmento y canal, y el AS IS (A01) nota variantes para Estado y PYME.
   - El criterio del plan solo tiene corporativo/empresarial y Pyme.
   - Hay que decidir si Estado entra o se excluye de forma explícita. Trade-off: tiene dinámicas propias (concurso, poblaciones de hasta ~20 mil asegurados), y con 12 empresas sumar un valor resta casos a los demás.
4. **Etapas de foco del broker.**
   - El plan (§5, inferencia) concentra al broker entre cotización y endosos, y recorre rápido las demás etapas.
   - El AS IS lo ubica también en facturación y cobranza, y [Gerente de Pagos y Operaciones Empresa] (11-nov) menciona cuentas donde el corredor paga las cuotas.
   - Recorrer cobranza rápido con brokers puede dejar fuera parte de su carga real.
5. **Reparto del levantamiento con Procesos (§1).**
   - Entre los próximos pasos, el AS IS propone «verificar con un broker y un responsable de cuentas por pagar» la reconstrucción de una programación de pago.
   - Eso es levantamiento externo, que según el plan le corresponde a este estudio.
   - Hay riesgo de duplicar contactos con el mismo grupo reducido de brokers que facilita comercial. Conviene acordar con Procesos que esa reconstrucción ocurra dentro de nuestras sesiones y que se comparta.
6. **Pareo empresa–broker (§7.4).**
   - El AS IS (A01) registra que algunos brokers restringen el contacto directo con la empresa.
   - Esto refuerza el riesgo de sesgo de selección del pareo y la importancia de la mitigación propuesta: el equipo elige la empresa, no el broker.

---

## 4. Implicancias metodológicas

### Criterios nuevos de muestra

El AS IS sugiere cinco variables:

- cuenta multiproducto (EPS con FOLA u Oncológico);
- facturación masiva o no masiva (manual, con orden de compra o con circuito del 2.25%);
- presencia de implant;
- quién paga las cuotas;
- renovación con cambio de plan.

Con 12 empresas no se pueden convertir en cuotas sin romper la distribución. La propuesta es incluirlas en el formulario de reclutamiento como variables de screening y asegurar al menos 2 casos multiproducto y 2 no masivos dentro de las plazas flexibles. Si no aparecen, la hipótesis H13 no se puede contrastar.

### Triangulación con datos operativos

El plan supone cruzar percepciones con datos operativos de Procesos, pero el AS IS confirma que esos datos todavía no existen: no se revisaron logs. El AS IS propone cuatro métricas:

- afiliados activos el día 1 con el plan correcto;
- tiempo hasta la primera factura utilizable;
- tiempo hasta tener el paquete completo;
- tiempo entre el abono y su aplicación.

Si en las entrevistas preguntamos cómo percibe el cliente esos mismos hitos, más adelante se podrá comparar percepción con medición. Esto depende de los datos que pueda entregar [Coordinadora de Emisión y Facturación].

### Perfil del entrevistado

En cuentas corporativas o no masivas, conviene invitar a quien registra y programa el pago (cuentas por pagar o tesorería) dentro de las 3 personas por sesión. «Finanzas» es demasiado amplio para asegurar que llegue esa persona.

---

## 5. Texto sugerido para el plan

**§5, agregar proceso** `[Propuesta]`

> 10. Facturación: recepción y revisión de liquidaciones y facturas, incluida la primera liquidación de cuentas nuevas, la división de prima, la orden de compra o el visto bueno, y la consolidación de documentos de varios productos para programar el pago.

**§5, separar en el proceso 8** `[Propuesta]`

> Distinguir en la guía «cambiar una condición del plan» de «incluir, excluir o cambiar de plan a una persona». Son recorridos distintos en la operación y pueden serlo en la experiencia.

**§5, servicio en vigencia** `[Pendiente]`

> Definir si se incluye la consulta de cobertura y la atención del asegurado (S01–S03) o si se captura de forma indirecta, cuando RRHH la absorbe.

**§6, hipótesis nuevas** `[Propuesta]`

Todas se derivan del relato interno; ninguna tiene evidencia externa.

- **H13. Paquete pagable.** Cuando la empresa tiene más de un producto, programa el pago al recibir el último documento del paquete; parte de lo que RIMAC registra como morosidad sería espera.
  - Fuente interna: [Analista de Cobranza], sesión de Cobranza (CB2); FA4.
  - *Explicación alternativa:* el retraso responde a presupuesto, disputa de montos o condiciones de crédito.
- **H14. La primera liquidación como verificación.** La ventana de la primera liquidación es el primer momento en que la empresa comprueba si lo negociado quedó bien.
  - Fuente interna: FA7, F06.
  - *Explicación alternativa:* lo que se pide en esa ventana son cambios nuevos, no omisiones.
- **H15. El día 1 de vigencia.** El resultado esperado de la empresa no es «póliza emitida», sino que sus colaboradores puedan atenderse con el plan correcto desde el primer día. Los vacíos de activación los absorbe RRHH (pases, llamadas a clínicas).
  - Fuente interna: E04, E06.
- **H16. Requisitos de pago de fondo o heredados.** La orden de compra, el visto bueno, la validación de nómina y la carga en el portal propio responden a controles internos de la empresa. Un To Be que masifique sin preservarlos le traslada la fricción al cliente.
  - Fuente interna: tensión «masificar y preservar requisitos de pago» del AS IS; FA3, CB2.
  - *Explicación alternativa:* [Gerente de Producto de Salud Colectiva] (18-nov) atribuye parte de estos requisitos a «usos y costumbres», es decir, hábitos heredados y negociables.
  - Responde directamente al objetivo específico 3.
- **H17. Errores internos que llegan como cobro o pérdida de cobertura.** Cuando un abono no se aplica o un endoso se trata como cuota impaga, la empresa recibe gestiones de cobranza o pierde cobertura por un error que no es suyo. Esto afectaría la confianza más que una demora.
  - Fuente interna: CB6, B09.
  - Evidencia débil: un incidente de noviembre con dos versiones sin verificar.

**§7.2, pendiente de Pymes** `[Pendiente de confirmación]`

> [Gerente de Producto de Salud Colectiva] (18-nov) indica que existe un bloque relevante de Pymes con venta directa, gestionado por [Responsable de PYME directa]. Si se confirma, las simulaciones A y C son viables y [Responsable de PYME directa] es la vía de reclutamiento para ese grupo. Se debilita la inferencia «empresas con Marsh = corporativas»: [Gerente de Producto de Salud Colectiva] menciona Pymes intermediadas por Marsh.

---

## 6. Decisiones abiertas que agrega este cruce

1. Si facturación entra como proceso propio en la guía (§5).
2. Si servicio en vigencia entra al alcance o se captura de forma indirecta (§5).
3. Si Estado se suma como segmento o se excluye explícitamente (§7.2).
4. Confirmar la existencia de Pymes con venta directa y a [Responsable de PYME directa] como vía de reclutamiento (§7.2).
5. Acordar con Procesos quién levanta la reconstrucción de la programación de pago con broker y cuentas por pagar (§1).
6. Incluir las variables de screening (multiproducto, facturación no masiva, implant, pagador, cambio de plan) en el formulario de reclutamiento (§7.2).

---

## 7. Entrada propuesta para la bitácora

`bitacora_decisiones` no está entre los archivos del proyecto. Como no hay acuerdos, la entrada queda en borrador hasta que se confirme:

> 2026-11-24 · Canal de Pymes · Existen Pymes con venta directa · Reemplaza a: pendiente §7.2 (plan v. noviembre) · Motivo: declaración de [Gerente de Producto de Salud Colectiva] en sesión del 18-nov · Quién: [Gerente de Producto de Salud Colectiva] (fuente), confirmación de [Líder del estudio, CoE 1] · §7.2
