---
titulo: "2026-11-19_doc_informe-discovery-tres-voces"
fecha: "2026-11-19"
fecha_confianza: "consta en el documento"
tipo: "Documento de trabajo interno (síntesis)"
tema: "Informe de discovery «Tres voces, una falla de traspaso» ([Jefa comercial de Adquisición de Empresas], [Gerente de Producto de Salud Colectiva], [Gerente de Pagos y Operaciones Empresa])"
participantes:
  - "Equipo de Diseño CX y Behavioral Design (autor)"
proyecto: "Transformación de procesos de Salud Colectiva (EPS y AMC) · RIMAC"
clasificacion: "Conocimiento interno RIMAC — no circular fuera del equipo"
fuente_original: "2026-11-19_informe_salud_colectiva_tres_voces.md"
nombre_previo: "2026-11-19_informe_salud_colectiva_tres_voces.md"
---
# Informe de discovery «Tres voces, una falla de traspaso» ([Jefa comercial de Adquisición de Empresas], [Gerente de Producto de Salud Colectiva], [Gerente de Pagos y Operaciones Empresa])

> **🔒 Privacidad RIMAC · riesgo alto.** Información interna de RIMAC. En Pregúntale a Mu solo se ve con el código del ojo. Motivo: Transcripción o documento interno del proyecto de salud colectiva de RIMAC, con nombres de colaboradores, clientes y cifras de la operación. Registro: `research/fuentes/privacidad_rimac.md`.


**Fecha:** 2026-11-19 · **Tipo:** Documento de trabajo interno (síntesis)

> Cuerpo copiado sin editar desde la fuente original. Los nombres propios, sistemas y cifras pueden venir deformados por el transcriptor: ver el glosario de variantes en `00_indice.md`.

---

**Informe final de discovery · Salud colectiva B2B · Transformación de procesos**
19 de noviembre de 2026 · Equipo de Diseño CX y Behavioral Design · Documento de trabajo interno

> **Fuentes.** Tres entrevistas exploratorias transcritas con Granola:
> **[Jefa comercial de Adquisición de Empresas]**, jefa comercial de adquisición de empresas;
> **[Gerente de Producto de Salud Colectiva]**, gerente de Producto de Salud Colectiva;
> **[Gerente de Pagos y Operaciones Empresa]**, gerente de Pagos y Operaciones Empresa.
>
> **Advertencia.** Las transcripciones mezclan hablantes y deforman nombres propios y cifras (Sanna aparece como «Zana»; Teams, como «tiros»). Las citas están levemente editadas. Ninguna cifra está verificada. Validar nombres, montos y casos con las personas entrevistadas antes de circular este documento fuera del equipo.

---

## Índice

0. Cómo leer este informe
1. Resumen ejecutivo
2. Cifras de contexto
3. Análisis caso por caso
   - 3.1 [Jefa comercial de Adquisición de Empresas]
   - 3.2 [Gerente de Producto de Salud Colectiva]
   - 3.3 [Gerente de Pagos y Operaciones Empresa]
4. Lectura cruzada: dónde coinciden las voces
5. Ocho comportamientos críticos
6. Tensiones entre las voces
7. Riesgos del proyecto
8. Hipótesis a validar
9. Próximos pasos
10. Glosario
11. Referencias
- Anexo A: índice de casos
- Anexo B: guía rápida para la encuesta a operaciones

---

## 0. Cómo leer este informe

**Método.** Primero se analizó cada conversación por separado, caso por caso. Para cada caso se registró qué contó la persona, qué revela, con qué marco se puede leer y qué implica para el diseño o qué hay que validar. Después se cruzaron las tres voces para encontrar coincidencias, contradicciones y comportamientos críticos.

**Marcos.** COM-B se usa como lente de diagnóstico individual. La mayoría de los comportamientos observados, sin embargo, son respuestas racionales a la estructura: incentivos, información, poder y capacidad. Por eso pesan más los marcos de la economía de la información, la economía institucional, la sociología de las organizaciones, la teoría de colas y la economía conductual.

**Convención de evidencia.**

| Nivel | Criterio |
| --- | --- |
| **Fuerte** | Lo mencionan las tres voces de forma independiente, con casos concretos |
| **Media** | Lo mencionan dos voces, o tres desde ángulos distintos |
| **Débil / anécdota** | Una sola voz o un solo caso |
| **Contradictoria** | Las voces coinciden en el tema pero no en el signo o la causa |

**Limitaciones.** Son tres entrevistas con gerencias y jefaturas, todas en autorreporte. No hay todavía voces de ejecutivas de operaciones o servicio, implants, TI, brokers, decisores de RRHH ni asegurados. Este informe sirve para orientar el campo; no sustenta todavía decisiones de solución.

**Los casos llevan un código** (F1, K4, C3…) para poder rastrearlos en las secciones de síntesis. El Anexo A los lista todos.

---

## 1. Resumen ejecutivo

**La tesis.** RIMAC vende un contrato a medida y lo opera como una fábrica estándar. En la venta se acuerdan particularidades: facturas partidas por el 2.25%, planes adicionales para toda la planilla, beneficios añadidos, validaciones previas a la factura, un oncológico vendido en paquete con la EPS. Ninguna viaja en un formato que operaciones pueda leer. La variedad que trae cada cliente no desaparece: la absorben personas, Excel y excepciones.

**El momento crítico** está bien delimitado. Son los treinta días entre la adjudicación y la primera factura, y su eco doce meses después, en la primera renovación. Ahí convergen la cotización incompleta, la trama tardía, la concentración de cierres a fin de mes y las reglas de facturación y cobranza que no distinguen casos.

**Cinco hallazgos que cambian el enfoque**

1. **El problema no es emisión.** Emisión es donde estalla lo que se rompió antes: en la cotización, en la venta y en el traspaso a implementación. *(F1–F4, K2, K4, C7, C8)*
2. **La cotización premia la información incompleta.** Se puede cotizar con un censo de diez personas y se retira a los mayores para bajar el precio. La meta de venta se cumple, el costo llega en la renovación y el broker lo usa para llevarse la cuenta. El propio sistema de incentivos fabrica la fuga. *(F7, F8)*
3. **El fin de mes es una cola, no un mal día.** Con el equipo cerca de su capacidad, cualquier ausencia o error de regla se vuelve una crisis. Aplanar la llegada de tramas y concursos tiene un retorno desproporcionado. *(F4, K2, K12, C3)*
4. **Los héroes tapan el sistema.** El servicio funciona por redes personales y escalamientos informales. Eso resuelve el caso, esconde la causa y vuelve el nivel de servicio una lotería que depende de quién escala. *(F10, K8, K10, C3, C8)*
5. **El precio se juzga contra una referencia, no contra el costo.** Tras dos años de alzas fuertes, el cliente espera 0% o la inflación. La integración vertical (clínica y farmacia del grupo) debilita el argumento del costo, y hay un indicio interno de que el relato del broker tiene base. *(K3, K6, F9)*

**Lo que proponemos.** Ir a fondo en la columna vertebral (venta, implementación, primera factura, primera renovación) y cubrir el resto de procesos con una encuesta rápida. Empezar con un análisis sin culpables del incidente de anulaciones de noviembre, que es el mapa más fresco de reglas, sistemas y traspasos.

**El riesgo principal** lo nombró [Gerente de Pagos y Operaciones Empresa]: mejorar la pantalla del broker sin tocar configuración, facturación y cobranza. En sus palabras: «no es la mascarita», es la cirugía.

---

## 2. Cifras de contexto

Todas dichas por [Gerente de Producto de Salud Colectiva], salvo indicación. **No verificadas.**

| Cifra | Qué es | Comentario |
| --- | --- | --- |
| ≈1,700 millones | Cartera total de salud colectiva | Moneda no explícita; probablemente soles |
| ≈40 millones / año | Venta nueva anual | ≈3% de la cartera; [Gerente de Producto de Salud Colectiva] estima su margen en ≈1.5% |
| 11% | Ajuste promedio objetivo 2027 en planes médicos | Supone inflación médica de 8%; busca +3 pp de resultado técnico por año |
| ≈9% | Ajuste promedio con que cierra 2026 | Tras un año previo de ajustes de 20–30% en muchas empresas |
| Top 30 = 35% | Peso de las corporativas en la prima | Todas con subvención del empleador mayor al 80% |
| 12% (≈120 millones) | Peso de PYME | RT aspiracional de 12%, luego 20% (mercado: 15–20%) |
| 480k / 100k | Asegurados en EPS / en oncológico colectivo | Aspiración de producto: +10% en oncológico |
| ≈30 | Implants en empresas cliente | Dos supervisores, 15 implants cada uno |
| 5 días | Entre el cierre normativo del concurso y la vigencia | En venta nueva |
| AMC PYME | Piloto 2027: ≈8,000 asegurados, ≈130 soles por persona | **Inconsistencia:** [Gerente de Producto de Salud Colectiva] menciona 3 millones de venta nueva presupuestada y también «30 millones». Aclarar |

---

## 3. Análisis caso por caso

### 3.1 [Jefa comercial de Adquisición de Empresas] · Jefa comercial de adquisición de empresas

#### Perfil y posición

- **Desde dónde habla.** Venta nueva y retención de cuentas de empresas de hasta ≈500 mil de prima. Las corporativas grandes las ve el equipo de segmento y canal. Viene de trabajar en brokers y conserva esa red.
- **Qué optimiza.** Cerrar la cuenta y sostener la relación con el cliente, incluso a costa de flexibilizar reglas.
- **Cómo se presenta.** Como alguien que resuelve: «siempre he podido cumplir». Es una *boundary spanner*, alguien que conecta dos mundos: piensa como broker y trabaja como aseguradora. Eso le da un conocimiento valioso del cliente y del intermediario, y también una lealtad primero al cliente.
- **Encuadre inicial.** Pide no centrarse en dolores «del canal» sino en los suyos, y pide precisar los productos: para ella salud colectiva es EPS, AMC, FOLA y oncológico.

#### F1 · La factura partida por el 2.25%

- **Qué contó.** Por ley, el empleador aporta 9% de la remuneración a EsSalud. Con EPS, 25% de ese 9% (el 2.25%) va a la EPS. Muchas empresas piden facturar ese 2.25% aparte porque lo asumen ellas y recuperan IGV; el resto lo descuentan al trabajador y necesitan otra factura de soporte. Cada vez más clientes lo piden, por requerimientos de SUNAT. En julio y diciembre (gratificaciones) el monto cambia. Esto casi nunca se informa en la cotización y aparece en la implementación.
- **Qué revela.** Una particularidad fiscal y contable, conocida y recurrente, que no tiene un campo en la cotización. Afecta la primera factura, que es la que el cliente más mira porque coincide con su cambio de aseguradora y con conversaciones internas con su área de finanzas.
- **Marco.** Pérdida de información en el traspaso y ausencia de un objeto frontera (Star y Griesemer): no hay un artefacto que comercial, operaciones y cobranza lean igual.
- **Implicación.** El 2.25% debería ser un campo estándar de la cotización y de la implementación, con su regla de facturación asociada. Es un candidato a «victoria rápida».

#### F2 · La cobertura especial del gerente general

- **Qué contó.** En un proyecto, el gerente general del cliente tenía condiciones particulares con su EPS anterior (una cobertura de 20%; se negoció 30% con RIMAC). No había forma de mapearlo, y descubrirlo en el camino «fue todo un tema».
- **Qué revela.** Las particularidades más sensibles suelen tocar a los decisores. Si fallan, fallan con quien decide la renovación.
- **Marco.** Contratos relacionales (Macneil): la relación se juega en las excepciones a personas clave.
- **Implicación.** La ficha de particularidades debe incluir «condiciones especiales de personas clave», con un responsable de verificar su configuración antes del día 1.

#### F3 · «Todos están en el plan adicional 1»

- **Qué contó.** Algunos clientes tienen la política de poner a todos en el plan adicional 1. El broker no se acuerda, la trama llega desbalanceada y el cliente reclama: «yo estaba desde un inicio en el plan adicional 1». Los brokers chicos suelen anotar estas cosas porque es su cliente principal; los grandes las olvidan, y menciona a un equipo de broker en particular.
- **Qué revela.** Hay reglas de cliente que podrían aplicarse en bloque y hoy se verifican persona por persona. También muestra que la calidad del dato depende de la atención del broker, no solo de su tamaño.
- **Marco.** Agente-principal: el broker no gana nada por cuidar ese dato.
- **Implicación.** Reglas a nivel de cuenta («todos en el adicional 1») que corrijan la trama en vez de rechazarla. La lista de chequeo que pide [Jefa comercial de Adquisición de Empresas] nace aquí: «este cliente factura el 2.25% aparte, pide validar control de afiliados antes, no quiere factura automática…».

#### F4 · El maestro de afiliados que no llega

- **Qué contó.** Es lo que más le complica. El broker demora la trama, que llega el 30 o el 31, cuando operaciones está en cierre y no contesta. Atribuye parte del retraso a la aseguradora saliente, que demora en entregar la información después de perder la cuenta. Luego reconoce fricción propia: pedimos campos que la otra compañía no tiene (como el correo electrónico) y la exigencia varía según el ejecutivo de operaciones, aunque el campo no esté marcado en rojo como obligatorio. Propone aceptar la trama en el formato que el broker ya tiene y convertirla con IA: «si eso el broker ya lo tiene el día 20, desde el 20 ya lo vamos gestionando».
- **Qué revela.** Tres causas superpuestas: el incentivo del broker, la retención estratégica de la aseguradora saliente y la variabilidad de nuestras propias reglas.
- **Marcos.** Agente-principal (el broker delega la trama a un practicante); problema de retención o *hold-up* (Williamson) por parte de la aseguradora saliente; discrecionalidad del burócrata de ventanilla (Lipsky) en la exigencia de campos; teoría de colas por la llegada concentrada.
- **Implicación.** Un conjunto mínimo y único de campos obligatorios; aceptar cualquier formato y transformarlo del lado de RIMAC; pedir la trama hacia el día 20. **Riesgo:** convertir con IA datos de trabajadores y dependientes exige revisión de Legal y Seguridad de la Información y controles de error.

#### F5 · El plan estándar y la votación de los trabajadores

- **Qué contó.** Suscripción tiene la indicación de dar a todos el mismo plan según el tamaño de la empresa, sin revisar cuáles son las clínicas más usadas por esa población. En RIMAC, Sanna aparece recién desde el plan adicional 1, y los copagos en clínicas económicas muy usadas son más altos que en la competencia (40 soles allá, 60–70 aquí, según su ejemplo; coberturas de 85% frente a 70%). Cuando los trabajadores votan, eligen quedarse. Propone poner Sanna en el plan base el primer año para atraer y, desde el segundo, cuando ya conocen la red propia, moverla a otro plan.
- **Qué revela.** La decisión no la toma solo RRHH: la toman también los trabajadores en una votación, y ahí pesa la clínica y el médico que ya conocen.
- **Marcos.** Sesgo de statu quo y costos de cambio del trabajador; elección colectiva; aversión a la pérdida.
- **Crítica a su propuesta.** Sanna en el base solo el primer año reproduce el mismo patrón que ella critica en F7: un precio o condición de entrada que el cliente después vive como trampa. Hay que evaluarlo con la norma de justicia de precios (Kahneman, Knetsch y Thaler).
- **Implicación.** Antes de cotizar, mirar el uso de red de la población que llega. Revisar convenios con las clínicas económicas más usadas, porque para [Jefa comercial de Adquisición de Empresas] es un problema de negociación de producto.

#### F6 · La continuidad de cobertura que suscripción niega

- **Qué contó.** Según [Jefa comercial de Adquisición de Empresas], suscripción a veces niega la continuidad de cobertura a personas que pueden acreditar que vienen de otra compañía con un diagnóstico atendido. Para ella es un tema normativo con riesgo de multa, no una decisión discrecional. Siente que al equipo le falta conocimiento de leyes y criterio comercial: «se lava un poco las manos», «no procede».
- **Qué revela.** Una tensión entre una cultura de regla («no está en mi cuadro») y una cultura comercial. Si [Jefa comercial de Adquisición de Empresas] tiene razón, también hay un riesgo regulatorio.
- **Marcos.** Burocracia de ventanilla (Lipsky): la regla como protección personal.
- **Implicación.** **Validar con Legal** el alcance de la obligación de continuidad. Si existe, debe estar en la política y no depender de la negociación.

#### F7 · El censo recortado y el shock de la renovación

- **Qué contó.** Para cotizar basta con edades y sexos de un grupo (desde 10 personas se cotiza por composición; con menos, por rango de edad). El broker retira a las personas mayores de 50 y cotiza con los jóvenes. En la renovación, el algoritmo corrige por edad aunque la cuenta no haya sido siniestrosa. Gente de RIMAC también lo sugiere: «al chico que está acá le pinta la venta, pero en la renovación…». Luego el broker usa el salto como argumento: «RIMAC el siguiente año te va a aumentar el 30%». Dice que le está pasando con ocho clientes de su cartera. Cuenta un caso cercano en el que, sabiendo que vendría un ajuste fuerte, recomendó quedarse con la competencia.
- **Qué revela.** El sistema de incentivos fabrica la fuga: la venta nueva se mide al cerrar y el costo aparece un año después, en otro equipo. Incluso una vendedora de RIMAC recomienda a la competencia para cuidar la relación.
- **Marcos.** Selección adversa y reporte estratégico (Akerlof): la información que el sistema pide es la que conviene manipular. Ley de Goodhart: la meta de venta deja de medir lo que importa. Externalidad intertemporal. Salida, voz y lealtad (Hirschman).
- **Implicación.** Conciliar el censo cotizado con la población real en el primer o segundo mes y ajustar o comunicar entonces, no al renovar. Atar parte del incentivo comercial a la permanencia en el segundo año. Que entregar el censo completo sea el camino fácil.
- **A validar.** La frase «ha sido por un tema de ellos mismos» sobre los ocho clientes es ambigua: puede querer decir que el ajuste vino de su propio censo recortado.

#### F8 · Renovar con criterio de siniestralidad

- **Qué contó.** Si la cuenta no supera cierto nivel de siniestralidad, debería renovar con sus condiciones aunque tenga personas mayores. Menciona que la competencia dio 2% de ajuste a una cuenta no siniestrosa con asegurados de 68–70 años. Propone revisar el resultado del algoritmo por bandas: estas cuentas se retienen, a estas un doble chequeo, a estas un poco más y que el broker ayude a negociar. Dice que negocio debería hacerlo, pero «siempre dicen que están muy colapsados», y que hoy cada caso requiere un correo con el RT de todos los ramos.
- **Qué revela.** Hay demanda de una regla de retención explícita, que hoy no existe o no se aplica, y la carga cae sobre la iniciativa comercial individual.
- **Marcos.** Racionalidad limitada (Simon): el algoritmo simplifica y nadie revisa los casos frontera.
- **Implicación.** Una política de retención por bandas de siniestralidad y rentabilidad, con criterios conocidos por comercial. Validar con [Gerente de Producto de Salud Colectiva] si la estrategia «empresa por empresa» que describe (K6) cubre las cuentas de este tamaño.

#### F9 · La cuenta con terapia biológica

- **Qué contó.** Un cliente traía riesgos laborales por cerca de 1 millón y una EPS chica (≈40 mil). Un afiliado con terapia biológica para artritis disparaba la proyección. El cliente amenazó con llevarse todo a otra aseguradora. [Jefa comercial de Adquisición de Empresas] armó un esquema: el laboratorio cubre 30% (negociado vía Cuida Pharma), RIMAC 30% y el paciente 40%, menos de lo que pagaba antes. En el camino descubrió que Cuida Pharma compraba los dos inyectables a unos 6,500 y los facturaba a RIMAC por unos 9,000. Varios brokers le dijeron que Cuida Pharma es la farmacia más cara del mercado.
- **Qué revela.** Tres cosas. Primero, la palanca del paquete multi-ramo (una cuenta de riesgos laborales sostiene una EPS). Segundo, una capacidad de estructurar soluciones que depende de una persona. Tercero, un indicio interno de que el relato del broker sobre la integración vertical (K3) tiene base.
- **Marcos.** Solución heroica de primer orden (Tucker y Edmondson); precios de transferencia entre empresas del grupo; justicia de precios.
- **Implicación.** **Validar con datos** el precio de medicamentos de alto costo en la red propia frente a otras redes. Documentar el esquema como protocolo replicable para casos de alto costo, con criterios.
- **Cuidado.** Es un caso con información de salud de una persona: no circularlo con detalles fuera del equipo.

#### F10 · La prioridad por red personal

- **Qué contó.** Consigue prioridad en operaciones porque conoce a las jefas desde su etapa en broker: les escribe y «le dan prioridad». Escribe temprano y por Teams, porque a las 5 de la tarde no le responden. Reconoce que el resto del equipo no tiene esos contactos. Describe a operaciones como «hormiguitas»: reciben y atienden sin sentido de urgencia. Imagina un asistente de IA que priorice la bandeja. Cuenta que el canal promete a los clientes «si pasa algo me avisas y yo te apoyo con el pase de atención», porque saben que las solicitudes no siempre salen a tiempo.
- **Qué revela.** El servicio depende de quién escala. Lo que para ella es eficacia, para el sistema es una lotería de servicio.
- **Marcos.** Capital social y agujeros estructurales (Burt); solución de primer orden; normalización de la desviación (Vaughan); **error fundamental de atribución**: atribuye a la actitud de operaciones lo que explica la falta de una señal de prioridad en las solicitudes.
- **Implicación.** Toda solicitud debe llevar fecha de vigencia y tipo (venta nueva, renovación, stock). Medir el porcentaje de casos que requieren escalamiento informal. Hacer sombra a [Jefa comercial de Adquisición de Empresas]: su proceso real es un buen candidato a proceso estándar.

#### F11 · Brokers que bloquean el contacto directo

- **Qué contó.** Algunos brokers piden que RIMAC no contacte directamente a sus clientes; uno de alcance global es especialmente estricto. Otros no se complican. A ella le abren las puertas por sus amistades en varios brokers.
- **Qué revela.** El acceso al cliente final está regulado por la relación con el broker, y vuelve a depender de redes personales.
- **Implicación.** Cualquier solución que toque al cliente directamente (portal, comunicación, implants) debe diseñarse con el broker en la mesa. Ver también K9.

#### F12 · La activación del día 1

- **Qué contó.** Lo más urgente para ella es la venta nueva. La aseguradora anterior corta la cobertura a medianoche del último día y en la clínica la persona figura «anulado». Si no está activa en RIMAC el día 1, no tiene atención. Les promete a sus clientes que desde el primer minuto estarán cubiertos. Lo segundo más importante es que el plan esté cargado con las condiciones finales negociadas, aunque dice que el error más crítico es la carga de afiliados.
- **Qué revela.** El criterio de éxito de la implementación es binario y temporal: activo el día 1, con el plan correcto.
- **Implicación.** Una métrica de implementación: porcentaje de afiliados activos el día 1 con el plan y la versión correctos.

#### Patrones en el relato de [Jefa comercial de Adquisición de Empresas]

- **Atribución hacia afuera.** Las causas están en el broker, la aseguradora saliente, operaciones y suscripción. Cuando se le pregunta por el proceso propio, reconoce fricción interna (F4), lo que sugiere que con preguntas sobre casos concretos aparece más.
- **Discreción como valor.** Casi todas sus soluciones piden más criterio caso a caso (F5, F6, F8, F9). Es valioso para retener, pero choca con la estandarización que buscan [Gerente de Producto de Salud Colectiva] y [Gerente de Pagos y Operaciones Empresa] (ver sección 6).
- **Riqueza de casos.** Es la fuente más rica de casos concretos con montos y mecanismos.

#### Lo que [Jefa comercial de Adquisición de Empresas] no mencionó

Facturación mensual y cobranza después de la primera factura; el Hub de Soluciones; incentivos y metas de la fuerza comercial.

#### Preguntas de seguimiento para [Jefa comercial de Adquisición de Empresas]

1. ¿Qué porcentaje de sus implementaciones del último trimestre tuvo alguna particularidad no registrada? ¿Cuáles?
2. ¿Cómo se mide su desempeño: prima nueva, cuentas, permanencia?
3. ¿Qué cuentas de su cartera están en riesgo por ajuste de renovación y por qué? (los ocho clientes)
4. ¿Podemos hacerle sombra en una implementación real, del cierre al día 1?

---

### 3.2 [Gerente de Producto de Salud Colectiva] · Gerente de Producto, Salud Colectiva

#### Perfil y posición

- **Desde dónde habla.** P&L, resultado técnico, precio y defensa del stock. Conoce y describe con detalle la estructura comercial, los productos y las razones sociales.
- **Qué optimiza.** Ajuste de precio por encima de la inflación médica y sostenibilidad del portafolio, con la venta nueva como palanca secundaria.
- **Cómo se presenta.** Como diseñador del sistema: mucho de lo que describe está «en construcción» («estamos diseñando», «estamos viendo si»). Distingue bien entre lo que está definido y lo que no.
- **Rasgo notable.** Es el único que reconoce, sin que se le pregunte, que una parte del problema es interna: en venta nueva «ahí sí es un tema nuestro».

#### K1 · El stock pesa más que la venta nueva

- **Qué contó.** La venta nueva es ≈40 de ≈1,700 millones al año. Si un año no hay venta nueva, el impacto es menor; si se cae una renovación corporativa, el impacto es grande. Propone empezar el análisis por el stock.
- **Qué revela.** La prioridad económica está en renovación y retención, aunque el dolor operativo más agudo esté en la venta nueva.
- **Implicación.** El discovery debe cubrir los dos flujos. La venta nueva importa doblemente: lo que se rompe en su implementación reaparece como riesgo de renovación (F7).

#### K2 · La venta nueva: cinco días y todos el mismo día

- **Qué contó.** El concurso normativo cierra cinco días antes de la vigencia. Varios cierran a la vez (por ejemplo, el 23) y los clientes confirman entre el 25 y el 28. Las listas llegan, la carga corre, los DNI rebotan, y el día 1 ya no tienen el seguro anterior. Si el 1 cae sábado, se dan pases de atención y cartas de garantía sin sistema, llamando a las clínicas. En renovación, en cambio, a veces se puede «echar la culpa al cliente» si confirma tarde.
- **Qué revela.** Una restricción normativa (cinco días) combinada con una concentración de llegadas que el equipo no puede absorber.
- **Marco.** Teoría de colas (Kingman): cerca del 100% de utilización, la espera crece de forma no lineal.
- **Implicación.** Medir la utilización y los errores por día del mes. Explorar qué se puede adelantar antes del cierre del concurso: prevalidación de trama, plan preconfigurado.

#### K3 · La integración vertical y el relato del broker

- **Qué contó.** El P&L de la EPS incluye los ingresos de Clínica Internacional y Cuida Pharma. Los brokers dicen: «tú me subes el precio porque clínica te sube a ti el precio, pero eres dueño de clínica… quieres ganar por acá y por acá». [Gerente de Producto de Salud Colectiva] dice que no es cierto, pero reconoce que la clínica tiene un costo medio más alto. La comparación es con Pacífico y Sanna, que tiene centros médicos primarios que atienden la baja complejidad a menor costo; en RIMAC, casos simples se atienden en una clínica pensada para casos complejos.
- **Qué revela.** Hay una explicación estructural (modelo de red sin primer nivel) y un relato que el broker explota. El caso F9 de [Jefa comercial de Adquisición de Empresas] aporta un indicio contrario a la posición de [Gerente de Producto de Salud Colectiva].
- **Marcos.** Justicia de precios (Kahneman, Knetsch y Thaler): una subida se acepta si traslada un costo, pero si el costo de uno es el ingreso del otro, el argumento pierde fuerza.
- **Implicación.** Tener datos de costo comparables para responder al broker. Es un tema estratégico que excede el proyecto, pero condiciona la renovación.

#### K4 · El oncológico: vendido en paquete, emitido después

- **Qué contó.** Hay dos grandes paraguas: EPS (RIMAC EPS: planes médicos EPS y SCTR Salud) y asistencia médica colectiva (RIMAC Seguros: AMC regular, oncológico colectivo y FOLA). El oncológico solo se vende en espejo con la EPS. Ventajas: bolsa de riesgo de 100 mil asegurados, ajuste plano de 15% anual, red abierta de la 1 a la 9, chequeo especializado. Hay 480 mil asegurados en EPS y 100 mil en oncológico, y la meta es crecer ≈10% porque el resultado del producto se está deteriorando. Al emitir, como son dos razones sociales y el equipo prioriza la EPS, el oncológico puede salir días después aunque se vendió como paquete, y puede haber pacientes oncológicos esperando.
- **Qué revela.** La estructura legal y de capacidad se vuelve la experiencia del cliente.
- **Marco.** Ley de Conway: los sistemas reproducen la estructura de la organización que los diseña.
- **Implicación.** Emisión conjunta del paquete como requisito; si no es posible, al menos misma fecha de vigencia y comunicación única. Es especialmente relevante porque el oncológico es una palanca de crecimiento 2027.

#### K5 · AMC PYME

- **Qué contó.** Piloto en marcha con algunos corredores: un plan acotado (≈130 soles por persona) para empresas que no acceden a una EPS. Mercado potencial de ≈10 millones de trabajadores en planilla sin EPS; foco en Lima Norte, Arequipa, Chiclayo y la zona norte. Meta de ≈8,000 asegurados en 2027, con pólizas desde abril.
- **Qué revela.** Un producto de bajo ticket que solo es rentable si el proceso es casi automático. Hereda los dolores de PYME (K12).
- **A validar.** Las cifras de venta presupuestada son inconsistentes (3 millones vs. 30 millones).
- **Implicación.** Diseñar el flujo de AMC PYME «limpio desde el inicio», sin excepciones ni correo. Es una oportunidad de diseño nueva, no de rediseño.

#### K6 · El ajuste del 11% y el journey de renovación

- **Qué contó.** Primer año: ajustes de 20–30% que los clientes aceptaron por la insuficiencia de prima. Segundo año: ajustes de 10–14% con mucha fricción («¿por qué me ajustas 14% si la inflación en salud es 8%?»). Para 2027 buscan 11% promedio, con clientes que esperan 0%, 3% o 5%, y una competencia que sale a ganar share con precios «antitécnicos». La defensa: anticiparse a la renovación (comunicar desde el mes siguiente a renovar, propuesta normativa tres meses antes, journey de seis meses que armó [Responsable del journey de renovación]) y barreras de salida en el ecosistema (Cuídate exclusivo, clínica, programas de salud) para que el asegurado «sienta que lo va a perder» y defienda a RIMAC en la votación. Hay estrategia empresa por empresa en el top 30, con casos que se darán por perdidos. Sindicatos y nivel de subvención modulan el margen.
- **Qué revela.** Una estrategia de precio razonable que choca con la referencia que el cliente ya fijó.
- **Marcos.** Dependencia de la referencia y aversión a la pérdida (Kahneman y Tversky); efecto dotación (las barreras de salida buscan que el asegurado sienta como suyo lo que perdería); sesgo de statu quo en la votación.
- **Implicación.** Anticipar es correcto, porque la sorpresa convierte un ajuste en agravio. Anclar la conversación en la inflación de siniestros del propio cliente, no en el porcentaje final. Pedir el journey de [Responsable del journey de renovación] y revisar qué parte depende de operaciones (datos de siniestralidad a tiempo, por ejemplo).

#### K7 · Segmento y canal: dos equipos para un cliente

- **Qué contó.** Cada cliente corporativo tiene dos interlocutores. **Segmento** (gerentes comerciales como [Gerente de cuenta corporativo 1]) gestiona al decisor del cliente: CFO, RRHH o gerente general, según la empresa. **Canal** (equipo de [VP comercial del canal corredores]: gerente comercial, jefe comercial, ejecutivo comercial, ejecutivo de servicio) gestiona al broker y el día a día, con equipos dedicados por broker. **Estado** funciona distinto: una sola gerente hace de segmento y canal. **PYME** se gestiona como bloque. El modelo de relacionamiento se está redefiniendo y «todavía no está 100% alineado».
- **Caso.** En una minera, la decisora de seguros cambió y venía de una empresa con larga relación con la competencia. La gerente de segmento ya no conectaba con ella y tuvo que escalar a su jefe y al gerente general.
- **Qué revela.** Mucha estructura de relación y poca claridad de responsabilidad operativa. El vínculo depende de personas concretas y se rompe cuando cambian.
- **Implicación.** El mapa de actores debe distinguir relación (segmento), intermediación (canal) y ejecución (operaciones). Prever el cambio de decisor como un momento de riesgo del journey.

#### K8 · ¿Con quién va el reclamo?

- **Qué contó.** Un trabajador insatisfecho elige a quién escribir según a quién recuerda y a quién cree resolutivo: la implant, el ejecutivo del broker, alguien de RRHH o la asistenta social. El broker replica la misma cadena hacia arriba hasta llamar al VP de canal si es crítico. [Gerente de Producto de Salud Colectiva] plantea una pregunta sin respuesta: si al gerente comercial le reclaman una carta de garantía demorada, ¿a quién va? «Hasta ahí no está nadie del negocio. Nadie, ni siquiera Dirección Médica.»
- **Qué revela.** Múltiples canales paralelos, elegidos por memoria y percepción de eficacia, sin un dueño claro de la resolución.
- **Marcos.** Heurística de disponibilidad (se escribe a quien se recuerda); búsqueda del foro más favorable.
- **Implicación.** Una puerta de entrada única por tipo de caso, conocida por todos. Ver K10.

#### K9 · Las implants

- **Qué contó.** Son ≈30 ejecutivos de RIMAC en las oficinas del cliente (por ejemplo, el Congreso tiene tres por sus seis sedes). Tienen las mismas funciones que el ejecutivo de servicio, pero atienden una sola empresa y además hacen charlas y campañas. Se movieron del equipo de canal a ejecución comercial porque solo hacían lo operativo. Cuando un trabajador pregunta por un seguro individual, la implant lo conecta con un asesor de RIMAC; «no tiene hoy la directriz de decirle tienes que hablar con tu corredor».
- **Qué revela.** La implant es la cara de RIMAC frente al asegurado y un activo para la propuesta de valor. También es un **riesgo de conflicto de canal** con el broker, que aún no está resuelto.
- **Implicación.** Definir el rol de la implant en el nuevo modelo y la regla de derivación de oportunidades. Entrevistar al menos a una implant.

#### K10 · El Hub de Soluciones

- **Qué contó.** Antes, el ejecutivo de servicio que recibía un pedido fuera de política podía escalarlo a varios aprobadores a la vez: «uno rechaza, otro aprueba, me quedo con el que aprueba». A veces escalaba aunque sabía que se rechazaría, porque «es Pepito». Se creó el Hub de Soluciones EPS como entrada única, gestionado en Salesforce: un primer nivel resuelve con protocolos (incluidos los criterios del auditor médico, cargados en una IA de consulta), un segundo nivel escala a producto, auditoría, legal o gestión oncológica, y lo que se repite se convierte en política.
- **Qué revela.** El problema de la búsqueda del aprobador ya fue diagnosticado y se está corrigiendo. El Hub es también la mejor fuente de datos de excepciones que existe hoy.
- **Marcos.** Reciprocidad y contratos relacionales: la excepción es la moneda del vínculo. Ley de variedad requerida (Ashby).
- **Implicación.** Pedir los datos del Hub (volúmenes, categorías, tiempos) para un análisis de Pareto. **Riesgo:** que el Hub se vuelva el nuevo cuello de botella y dependa de la experiencia de su jefa.

#### K11 · La validación previa a la factura

- **Qué contó.** La facturación mensual nace automática: el día 7 se liquida a los afiliados del mes. Pero muchas corporativas, por reglas propias o por «usos y costumbres», validan la población antes de que se emita la factura. Eso retrasa la caja. El año pasado se hizo un estudio de punta a punta porque «faltaba plata en la caja»: la prima liquidada no coincidía con la cobrada.
- **Qué revela.** Una costumbre concedida en algún momento se volvió un proceso paralelo con impacto financiero.
- **Implicación.** Pedir ese estudio: probablemente ya mapeó parte de la columna vertebral. La validación previa debería ser una particularidad registrada desde la venta (F1, F3).

#### K12 · PYME: el frente más golpeado

- **Qué contó.** PYME pesa ≈12% del portafolio y debería dar el mayor margen (RT de 12% hacia 20%). Es el que más provisión de cobranza dudosa genera, por el proceso, la comunicación, la emisión y las reglas de facturación. Las PYME directas, sin broker, las gestiona un responsable con dos analistas, 100% por correo; una de ellas tuvo dos semanas de descanso médico y «reventó todo». Las PYME con broker caen en el equipo de canal, saturado con consultas de brokers pequeños que no conocen salud. [Gerente de Producto de Salud Colectiva] menciona además el reciente fin de semana de anulaciones incorrectas: si un cliente paga entre el día 2 y el 5 y el proceso de anulación ya corrió, hay que rehabilitar la póliza y sus asegurados a mano.
- **Qué revela.** Un segmento que debería ser automático funciona artesanalmente. Su fragilidad es un caso de manual de teoría de colas y de dependencia de personas clave.
- **Divergencia relevante.** [Gerente de Producto de Salud Colectiva] y [Gerente de Pagos y Operaciones Empresa] explican el incidente de anulaciones con causas distintas (ver C3). Probablemente hubo más de un modo de falla.
- **Implicación.** PYME es el mejor candidato para un flujo estandarizado y autogestionado. Entrevistar al responsable de PYME directo.

#### K13 · Promesas organizacionales no ejecutadas

- **Qué contó.** El año pasado se anunció que los gerentes comerciales atenderían directamente a los administradores de los brokers para simplificar. No se ejecutó.
- **Qué revela.** Hay antecedentes de rediseños que quedaron en anuncio. Puede generar escepticismo en los equipos frente a este proyecto.
- **Implicación.** Preguntar por qué no se ejecutó y qué aprendieron. Entregar victorias visibles temprano.

#### Patrones en el relato de [Gerente de Producto de Salud Colectiva]

- **Mirada estructural.** Explica por estructuras, productos y P&L más que por personas. Es la voz más útil para entender restricciones.
- **Distancia de la operación.** La operación aparece como algo que «hay que levantar». Su descripción del modelo comercial es muy precisa, pero de organigrama.
- **Mucho en construcción.** Journey de renovación, Hub, rol de implants, modelo de relacionamiento: buena parte del sistema se está rediseñando en paralelo. El proyecto debe coordinarse con esos frentes para no duplicar ni chocar.

#### Lo que [Gerente de Producto de Salud Colectiva] no mencionó

El censo recortado en la cotización (F7); los incentivos de la fuerza comercial; la calidad de la trama del broker como causa (sí los rebotes); el rol de TI.

#### Preguntas para la segunda parte con [Gerente de Producto de Salud Colectiva] (martes, 10 a 12)

1. ¿Quién es dueño del traspaso de venta a implementación? ¿Existe una definición de «implementación exitosa»?
2. ¿Cómo se incentiva a la fuerza comercial: prima nueva, permanencia, rentabilidad?
3. ¿Qué política rige el censo mínimo para cotizar y quién lo revisa?
4. ¿Por qué se priorizan por separado la EPS y el oncológico al emitir? ¿Se puede emitir como paquete?
5. ¿Qué muestran hoy los datos del Hub: volumen, categorías, tiempos?
6. ¿Cuándo se decide entre Salesforce y Microsoft para la gestión de casos?
7. ¿Nos pueden compartir el journey de renovación de [Responsable del journey de renovación] y el estudio de caja del año pasado?

---

### 3.3 [Gerente de Pagos y Operaciones Empresa] · Gerente de Pagos y Operaciones Empresa

#### Perfil y posición

- **Desde dónde habla.** Emisión, liquidaciones, facturación y cobranza transversal a colectivos. Está recibiendo el área: «recién estoy entendiendo».
- **Qué optimiza.** Integridad operativa y caja.
- **Cómo se presenta.** Con frustración explícita, tras un fin de semana de trabajo por un incidente. Habla de «dos monstruos», el comercial y el tecnológico. Defiende que operaciones esté en la mesa antes de vender.
- **Aporte metodológico.** Es la única que propone un camino de investigación concreto (encuesta a operaciones, segmentación de brokers) y advierte sobre el riesgo de una solución superficial.

#### C1 · El mes de renovación sin neteo

- **Qué contó.** En el mes de renovación entran altas y salen bajas. Hay una fecha de corte: lo declarado a esa fecha se procesa y lo demás pasa al mes siguiente. Los clientes piden facturación agrupada, pero como no hay neteo de altas y bajas, se genera una factura y una nota de crédito por separado.
- **Qué revela.** Una regla de facturación que no refleja cómo el cliente piensa su planilla. Genera documentos, conciliaciones y confusión.
- **Implicación.** Evaluar el neteo de movimientos del mes de renovación. Es un candidato a mejora de regla con impacto directo en la percepción del cliente.

#### C2 · El equipo de TI heredado

- **Qué contó.** El sistema de salud se compró a otra empresa y con él llegó el equipo de TI que lo conocía. En todas las reuniones siente que ese equipo limita: «eso no se puede». «De tecnología se ha empoderado, lo ha agarrado como bebé». Pide otra cosa: «dime por qué no, más allá de si se puede o no se puede».
- **Qué revela.** Un monopolio de conocimiento sobre el sistema central.
- **Marcos.** Zona de incertidumbre (Crozier y Friedberg): el poder se concentra en quien controla lo que los demás no pueden prever, lo busque o no. Dependencia de la trayectoria: el sistema heredado define lo posible.
- **Implicación.** Un mapa de capacidades del sistema, legible para negocio: qué puede hacer, qué no y por qué. Entrevistar a TI con un enfoque de colaboración, no de auditoría. **Cuidado:** esta lectura viene de una sola voz, en caliente.

#### C3 · El incidente de las anulaciones

- **Qué contó.** La regla anterior anulaba la póliza recién al emitir la cuarta factura impaga (≈120 días), y el cliente pagaba una y arrastraba la deuda. En mesas de trabajo con negocio, cobranzas y facturación se cambió: aviso con 30 días de anticipación y resolución al día 91 tras tres meses impagos, consecutivos o no. Unos tres meses después, al correr las anulaciones de noviembre, el equipo de TI contó como cuotas impagas no solo la renovación principal sino también los endosos pendientes de altas. Nadie había especificado esa distinción: «todos estuvimos definiendo y a nadie se le ocurrió». Con Legal se aclaró que solo cuenta la prima de renovación. Siguió un fin de semana de rehabilitaciones, con casos que siguen apareciendo. TI dice no tener cómo diferenciar renovación de endoso. [Gerente de Pagos y Operaciones Empresa] propone una ficha de requerimiento que marque inclusión y exclusión para que el sistema pueda distinguir. Tras el incidente, «empezaron a buscar los culpables».
- **Qué revela.** Es el caso más rico del discovery. Muestra en un solo episodio cómo una regla de negocio bien intencionada se traduce mal a sistema por falta de especificación, cómo el sistema no distingue tipos de movimiento, cómo el costo cae en operaciones y en el cliente, y cómo la organización responde buscando culpables.
- **Divergencia.** [Gerente de Producto de Salud Colectiva] explica el mismo fin de semana por pagos que entraron entre el día 2 y el 5 después de correr la anulación (K12). Probablemente coexistieron dos modos de falla.
- **Marcos.** Seguridad psicológica (Edmondson); normalización de la desviación (Vaughan); Ley de Conway.
- **Implicación.** **Primer entregable recomendado:** un análisis sin culpables del incidente. Reconstruir la línea de tiempo, las reglas, los sistemas y los traspasos. Sirve como mapa de la columna vertebral y como forma de entrar al área como aliados.

#### C4 · Los dos monstruos

- **Qué contó.** El monstruo comercial: manualidad, Excel comercial, suscripción. En emisión hay que agrupar facturas, levantar tramas más rápido y tener los campos que necesitan la cobranza, el control de afiliados y el reporte de atenciones a las clínicas. El monstruo tecnológico: qué permite y qué no permite el sistema. La clave, dice, es la configuración y los tiempos entre suscripción, comercial y la trama, que pueden tomar dos días.
- **Qué revela.** Desde operaciones, el problema tiene dos lados que se refuerzan: lo que llega mal desde comercial y lo que el sistema no deja corregir.
- **Implicación.** Medir el tiempo de configuración desde la recepción de la trama hasta el plan activo, y sus causas de espera.

#### C5 · Lo que distingue a salud del resto de colectivos

- **Qué contó.** En EPS y planes médicos se factura completo (liquidación mensual y consolidación); en el resto de pólizas colectivas solo se emite. La cobranza es transversal a toda la línea de colectivos. Menciona que los mismos problemas se replican en riesgos laborales.
- **Implicación.** Las soluciones de facturación y cobranza deben pensarse para todo colectivo, aunque el piloto sea salud.

#### C6 · ¿Segmentar el proceso por tipo de cliente?

- **Qué contó.** Ante la pregunta de si el proceso cambia entre corporativo, Estado o PYME, responde que el proceso es el mismo: lo que impacta al grande impacta al chico. Diferenciaría por si la cuenta tiene implant y por si las cuotas las paga el corredor. Sugiere que la diferencia por segmento está en la propuesta de valor, no en el proceso.
- **Qué revela.** Una hipótesis útil: un proceso común con variantes por implant y por quién paga, y una propuesta de valor diferenciada por segmento.
- **Implicación.** Usar implant y pagador como variables de segmentación del proceso en el rastreo de casos.

#### C7 · Beneficios prometidos que no se materializan

- **Qué contó.** En la venta se prometen beneficios adicionales (*add-ons*) que forman parte de la propuesta de valor y que luego no se materializan o se gestionan por fuera. No hay un tablero que diga qué beneficios tiene cada cliente, cuáles usa y cuáles le faltan. Antes, en EPS, era común que el cliente llamara para reclamar lo prometido y solo entonces se activara la operación.
- **Qué revela.** La promesa comercial no tiene un registro operativo.
- **Marcos.** Objeto frontera ausente; externalidad: quien promete no paga el costo de cumplir.
- **Implicación.** Un registro de beneficios por cliente, conectado a la ficha de particularidades.

#### C8 · La cuenta minera y la factura que nadie podía subir

- **Qué contó.** Una cuenta grande de riesgos laborales (≈500 mil dólares mensuales, según ella) se ganó con mucho esfuerzo. Al ver la operación, se necesitaba una persona dedicada a perseguir correos y subir la factura al portal del cliente. El broker le había prometido al cliente que alguien subiría la factura, pero su compliance (casa matriz en el extranjero) no se lo permitía. RIMAC pidió una excepción a la Gerencia General para hacerlo durante cuatro meses mientras el broker obtenía la aprobación. Hubo facturas pendientes por meses. [Gerente de Pagos y Operaciones Empresa] se molestó con el área de segmento: «qué bacán traer la cuenta, pero invítanos a saber cómo es la operativa».
- **Qué revela.** Una promesa hecha entre cliente y broker que termina como costo operativo y excepción de alta gerencia para RIMAC.
- **Marcos.** Externalidad; contratos relacionales; búsqueda del aprobador más alto.
- **Implicación.** Para cuentas sobre un umbral, operaciones participa antes del cierre y revisa la operativa del cliente. Las promesas fuera de estándar se registran con su costo y un responsable.

#### C9 · Marsh y los brokers chicos

- **Qué contó.** Marsh concentra la mayor cantidad de operaciones, sufre los mismos dolores y es lento para priorizar: «yo puedo ir a la velocidad de dos semanas y para ellos son seis meses». Además, no son buenos definiendo requerimientos. Los brokers más chicos mueven una fracción del volumen, pero son más rápidos y están «más hambrientos»: piden «dame el lápiz» y una API para conectarse. Los clientes grandes ya no hablan de emisión tradicional sino de interconexión. Propone segmentar brokers por volumen transaccional y apertura, y escuchar tanto su línea comercial como la operativa: «la gente operativa tiene más rico el día; el comercial escucha más rápido al cliente, pero te miente bastante también».
- **Marcos.** Difusión de innovaciones (Rogers): los brokers chicos son los primeros adoptantes, pero no representan el volumen.
- **Implicación.** Una matriz de brokers (volumen × apertura) para elegir pilotos y entrevistas. Entrevistar la línea comercial y la operativa de cada broker.

#### C10 · «No es la mascarita»

- **Qué contó.** Si se mejora solo la experiencia del broker, «le mejoro la pantalla, la tuneo bien bonita, pero por dentro estamos…». Si se entrega algo puntual, todo lo demás sigue sin moverse.
- **Qué revela.** El riesgo de solución más probable del proyecto.
- **Implicación.** Cualquier solución de cara al broker o al cliente debe venir con su cambio interno correspondiente. Es un criterio explícito de priorización.

#### C11 · El método que propone

- **Qué contó.** Sugiere lanzar ya una encuesta rápida a supervisoras, jefa y ejecutivas de servicio: cuáles son tus principales dolores, qué transacciones haces, con qué nivel de servicio, en configuración, emisión y facturación. Menciona a quienes hay que incluir en cobranzas y en la línea de emisión, y a una persona de procesos que conoce bien el flujo. Coincide en que hay que hacer un mapa de actores.
- **Implicación.** Adoptarlo como paso inmediato (ver Anexo B).

#### Nota sobre la conversación interna del equipo

Al final de la sesión con [Gerente de Pagos y Operaciones Empresa], el equipo comentó que la dirección espera cubrir «todos los macromomentos con detalle», que hay alrededor de 40 procesos y que levantar cada uno toma al menos una semana. También que en la dirección se percibe que en los brokers chicos «hay muchos millones». Esto no es testimonio de [Gerente de Pagos y Operaciones Empresa], pero define el riesgo de alcance (sección 7).

#### Patrones en el relato de [Gerente de Pagos y Operaciones Empresa]

- **Identidad operativa fuerte.** Reclama que operaciones esté en la mesa antes de vender. Su enojo con segmento es una demanda de reconocimiento y de participación.
- **Lectura sistémica.** Rechaza las soluciones puntuales y piensa en flujo completo.
- **Sesgo de recencia.** El incidente de noviembre colorea su lectura de TI y de la organización. Hay que contrastarla con TI.

#### Lo que [Gerente de Pagos y Operaciones Empresa] no mencionó

Precio y renovación; el Hub de Soluciones; la calidad de la cotización como origen (sí las promesas de venta).

#### Preguntas de seguimiento para [Gerente de Pagos y Operaciones Empresa]

1. ¿Podemos reconstruir juntos la línea de tiempo del incidente de anulaciones?
2. ¿Cuántas rehabilitaciones hubo y cuánto tiempo tomó cada una?
3. ¿Cuál es hoy el tiempo de configuración desde que llega la trama hasta que el plan está activo?
4. ¿Qué tres reglas de facturación o cobranza cambiaría mañana si pudiera?

---

## 4. Lectura cruzada: dónde coinciden las voces

| Tema | [Jefa comercial de Adquisición de Empresas] | [Gerente de Producto de Salud Colectiva] | [Gerente de Pagos y Operaciones Empresa] | Evidencia |
| --- | --- | --- | --- | --- |
| Información del cliente que se pierde entre venta e implementación | F1, F2, F3 | K4, K11 | C7, C8 | **Fuerte** · 3/3 |
| Trama o maestro de afiliados tardío o rechazado | F4, F12 | K2 | C4 | **Fuerte** · 3/3 |
| Excepciones y escalamiento informal | F9, F10 | K8, K10 | C8 | **Fuerte** · 3/3 |
| Reglas de cobranza y facturación que se rompen | — | K11, K12 | C1, C3 | **Media** · 2/3 |
| Shock de precio en la renovación | F7, F8 | K6 | — | **Media** · 2/3 |
| Tecnología como restricción | F4 (IA) | K10, K12 (correo, Salesforce) | C2, C3 | **Media** · 3/3, ángulos distintos |
| Brokers heterogéneos | F3, F11 | K12 | C9 | **Contradictoria** en el signo |
| Integración vertical y costo de la red propia | F9 | K3 | — | **Contradictoria** |
| Dependencia de personas clave | F10 | K10, K12 | C3 | **Fuerte** · 3/3 |

---

## 5. Ocho comportamientos críticos

### 1. La promesa viaja sin contenedor

*Casos: F1, F2, F3, K4, K11, C7, C8 · Evidencia fuerte*

No existe un objeto frontera que comercial, operaciones y cobranza lean igual. Sin él, cada traspaso degrada la información. La promesa es además una externalidad: quien la hace cobra el beneficio (la cuenta ganada) y quien la cumple paga el costo (el retrabajo, la excepción, el fin de semana).

**Marcos:** objeto frontera (Star y Griesemer); externalidad (Coase, Pigou).
**Diseño:** una ficha de particularidades obligatoria antes del cierre; operaciones en la mesa para cuentas grandes; promesas fuera de estándar registradas con su costo y un responsable.

### 2. La cotización premia la información incompleta

*Casos: F7, F8 · Evidencia media*

Se cotiza con un censo pequeño y se retira a los mayores. La meta de venta se cumple y el costo aparece en la renovación, en otro equipo. El salto se vuelve el argumento del broker para llevarse la cuenta.

**Marcos:** selección adversa (Akerlof); Ley de Goodhart; externalidad intertemporal; salida, voz y lealtad (Hirschman).
**Diseño:** conciliar censo y población real en el mes 1 o 2; atar parte del incentivo al año 2; que entregar el censo completo sea el camino fácil.

### 3. El fin de mes es una cola, no un mal día

*Casos: F4, F10, K2, K12 · Evidencia fuerte*

Concursos que cierran el mismo día, tramas que llegan el 28–30, equipos cerca de su capacidad. Cerca del 100% de utilización, la espera crece de forma no lineal. Atender por orden de llegada es racional cuando la solicitud no trae una señal de prioridad.

**Marcos:** teoría de colas (Kingman); racionalidad limitada (Simon); error fundamental de atribución.
**Diseño:** pedir la trama hacia el día 20 y aceptarla en cualquier formato; toda solicitud con vigencia y tipo; medir la utilización por semana del mes.

### 4. La excepción es la moneda del vínculo

*Casos: F8, F9, K10, C8 · Evidencia fuerte*

En B2B la relación se demuestra con lo que se concede fuera de la regla. Sin un dueño de la decisión, se busca al aprobador más favorable. La variedad del cliente tiene que absorberse en algún lado, y hoy la absorbe la discreción.

**Marcos:** contratos relacionales (Macneil); reciprocidad (Mauss); ley de variedad requerida (Ashby).
**Diseño:** un presupuesto explícito de excepciones con criterios y registro; conversión periódica de lo repetido en política; cuidar que el Hub no sea el nuevo cuello de botella.

### 5. Los héroes tapan el sistema

*Casos: F9, F10, K12, C3, C8 · Evidencia fuerte*

El arreglo resuelve el caso y esconde la causa. El nivel de servicio depende de quién escala por el cliente. Con el tiempo, el esfuerzo extraordinario se vuelve la forma normal de operar.

**Marcos:** solución de primer orden (Tucker y Edmondson); agujeros estructurales (Burt); normalización de la desviación (Vaughan).
**Diseño:** hacer sombra a los héroes para extraer el proceso real; medir el porcentaje de casos con escalamiento informal.

### 6. Quien entiende el sistema gobierna el proceso

*Casos: C2, C3, K4 · Evidencia media*

El equipo que es el único que entiende un sistema heredado tiene poder, lo busque o no. Una regla mal especificada se traduce mal y nadie la detecta a tiempo. La estructura legal se vuelve la experiencia del cliente.

**Marcos:** zona de incertidumbre (Crozier y Friedberg); dependencia de la trayectoria; Ley de Conway; seguridad psicológica (Edmondson).
**Diseño:** mapa de capacidades del sistema legible para negocio; fichas de requerimiento con reglas de negocio explícitas; análisis sin culpables del incidente.

### 7. El precio se juzga contra una referencia, no contra el costo

*Casos: K3, K6, F5, F7, F9 · Evidencia media*

Tras dos años de ajustes, la referencia del cliente es 0% o la inflación. La integración vertical debilita el argumento del costo. Las propuestas de «precio de entrada» reproducen el shock.

**Marcos:** dependencia de la referencia y aversión a la pérdida (Kahneman y Tversky); justicia de precios (Kahneman, Knetsch y Thaler); efecto dotación y sesgo de statu quo.
**Diseño:** anticipar seis meses, como plantea [Gerente de Producto de Salud Colectiva]; anclar en la inflación de siniestros del propio cliente; datos de costo del grupo; evitar diseños de primer año que generen shock en el segundo.

### 8. El broker optimiza su contrato, no nuestro proceso

*Casos: F3, F4, F11, K9, C8, C9 · Evidencia fuerte*

Al broker se le paga por colocar, no por la calidad del dato. La aseguradora saliente tiene incentivos para demorar. Parte de la fricción es nuestra. Los brokers chicos son los primeros adoptantes, pero no el volumen.

**Marcos:** agente-principal; problema de retención o *hold-up* (Williamson); difusión de innovaciones (Rogers).
**Diseño:** bajar el costo del broker (cualquier formato, campos mínimos únicos); segmentar por volumen y apertura; reglas claras de derivación de oportunidades desde las implants.

---

## 6. Tensiones entre las voces

1. **La causa está siempre en el área del lado.** [Jefa comercial de Adquisición de Empresas] señala al broker, la aseguradora saliente, operaciones y suscripción. [Gerente de Pagos y Operaciones Empresa] señala a TI y a segmento. [Gerente de Producto de Salud Colectiva] es el más estructural, aunque opera desde el diseño. En el campo hay que pedir casos con fecha, no opiniones sobre otras áreas.
2. **Flexibilidad comercial o estandarización operativa.** [Jefa comercial de Adquisición de Empresas] pide más discreción (F5, F6, F8, F9). [Gerente de Producto de Salud Colectiva] empuja reglas, el Hub y un PYME sin excepciones (K10, K12). [Gerente de Pagos y Operaciones Empresa] pide reglas que el sistema pueda ejecutar (C3). Es la decisión de diseño de fondo: **dónde se absorbe la variedad del cliente**. Puede ser en la venta, con un menú cerrado de particularidades; en el sistema, con configurabilidad; o en las personas, como hoy.
3. **Brokers chicos: ¿mejor dato o menos capacidad?** [Jefa comercial de Adquisición de Empresas] dice que anotan mejor las particularidades (F3); [Gerente de Producto de Salud Colectiva], que les falta conocimiento de salud (K12). Probablemente miden dimensiones distintas: atención por cliente y capacidad técnica. Hay que separarlas en las entrevistas.
4. **El relato de la integración vertical.** [Gerente de Producto de Salud Colectiva] lo llama percepción (K3). [Jefa comercial de Adquisición de Empresas] aporta un indicio de que tiene base (F9). Se resuelve con datos.
5. **Dos explicaciones del mismo incidente.** [Gerente de Pagos y Operaciones Empresa] lo atribuye a endosos contados como cuotas (C3); [Gerente de Producto de Salud Colectiva], a pagos que entraron después de correr la anulación (K12). Probablemente hubo dos modos de falla.
6. **Velocidad del proyecto y del sistema.** [Gerente de Pagos y Operaciones Empresa] advierte que entregar algo puntual deja todo quieto (C10). El equipo estima ~40 procesos a una semana cada uno, y la dirección espera todos los macromomentos.

---

## 7. Riesgos del proyecto

| Nivel | Riesgo | Por qué | Mitigación |
| --- | --- | --- | --- |
| **Alto** | Alcance | 40 procesos con profundidad no caben en el plazo | Ir a fondo en la columna vertebral; el resto por encuesta |
| **Alto** | La mascarita | Mejorar la experiencia del broker sin tocar configuración, facturación ni cobranza | Toda solución externa con su cambio interno |
| **Alto** | Sesgo de muestra | Tres gerencias, autorreporte, transcripciones con ruido | Entrevistar operaciones, servicio, implants, TI, brokers y RRHH; validar con datos |
| **Medio** | El proyecto como tribunal | Tras el incidente hay búsqueda de culpables; la gente esconderá los arreglos informales | Análisis sin culpables; reglas de confidencialidad en las entrevistas |
| **Medio** | Personas clave | El Hub y el frente PYME dependen de una a tres personas | Diseñar con redundancia; no centralizar sin capacidad |
| **Medio** | IA sobre datos de afiliados | Datos personales de trabajadores y dependientes, posiblemente de salud | Revisión de Legal y Seguridad de la Información; validación de errores |
| **Medio** | Choque con rediseños en curso | Journey de renovación, Hub, implants y modelo comercial se rediseñan en paralelo | Mapa de iniciativas y coordinación con sus dueños |
| **Medio** | Escepticismo interno | Hay antecedentes de rediseños anunciados y no ejecutados (K13) | Victorias visibles tempranas |
| **Bajo** | Flexibilizar la suscripción sin reglas | Más discreción sin criterios aumenta la selección adversa | Criterios explícitos y registro |

---

## 8. Hipótesis a validar

| # | Hipótesis | Evidencia hoy | Cómo probarla | Qué la confirmaría |
| --- | --- | --- | --- | --- |
| 1 | La mayor parte del retrabajo de implementación nace de información no capturada en la cotización | Fuerte (3/3) | Rastrear 20–30 implementaciones recientes y codificar la causa de cada corrección | Más de la mitad de las causas están aguas arriba de operaciones |
| 2 | La brecha entre censo cotizado y población real predice el ajuste de la primera renovación y la fuga | Débil (F7) | Cruzar cotizaciones, primera trama y resultado de renovación por cohorte | Correlación clara entre brecha de edad, ajuste y salida |
| 3 | Los errores de activación crecen de forma no lineal con la concentración de cierres | Fuerte | Rebotes y errores por día del mes y por días entre adjudicación y vigencia | Salto de errores en los últimos 5–7 días |
| 4 | Pocas categorías concentran la mayoría de las excepciones | Media (K10) | Pareto de casos del Hub en Salesforce | Menos de 10 categorías explican cerca del 80% |
| 5 | El nivel de servicio depende de quién escala | Media (F10, K8) | Tiempos de resolución con y sin escalamiento informal | Diferencias grandes no explicadas por la complejidad |
| 6 | Los brokers chicos y abiertos adoptarían la autogestión sin bajar la calidad del dato | Media (C9, F3) | Entrevistas a 2–3 brokers contrastantes y un piloto acotado | Tramas completas a tiempo, menos devoluciones |
| 7 | El relato de la integración vertical tiene base en los costos del grupo | Contradictoria (F9 vs. K3) | Precios de alto costo y costo medio por atención frente a otras redes | Brecha sistemática de precio en la red propia |
| 8 | Emitir EPS y oncológico por separado genera reclamos y riesgo en venta nueva | Débil (K4) | Días entre emisión de EPS y de oncológico en cuentas nuevas; reclamos asociados | Brecha frecuente de varios días |
| 9 | Netear altas y bajas del mes de renovación reduce documentos y reclamos | Débil (C1) | Contar notas de crédito y reclamos de facturación en meses de renovación | Volumen relevante de documentos evitables |

---

## 9. Próximos pasos

### Los próximos diez días

1. **Análisis sin culpables del incidente de anulaciones** (C3, K12). Línea de tiempo, reglas, sistemas, traspasos y número de rehabilitaciones. Es el mapa más fresco de la columna vertebral y una forma de entrar como aliados.
2. **Encuesta de diez minutos** a ejecutivas de servicio, operaciones y cobranzas, como propuso [Gerente de Pagos y Operaciones Empresa] (Anexo B).
3. **Mapa de actores y de decisiones:** segmento, canal, implants, Hub, operaciones EPS y Seguros, TI, broker (línea comercial y operativa), decisor del cliente y asegurado. Para cada uno, qué decide y por dónde escala.
4. **Rastreo de 20 cuentas de venta nueva** de octubre y noviembre, desde la adjudicación hasta la primera factura, con fechas y motivos de cada vuelta atrás. Incluir variables de implant, pagador y broker.
5. **Pedido de datos:** censo cotizado vs. real; casos del Hub; rebotes de carga; anulaciones y rehabilitaciones; estudio de caja del año pasado; journey de renovación de [Responsable del journey de renovación].
6. **Validaciones puntuales:** con Legal, la obligación de continuidad (F6); con Finanzas, las cifras de la sección 2.

### Entrevistas siguientes, en orden de prioridad

1. Ejecutivas de operaciones EPS y de emisión
2. Ejecutivas de servicio del equipo de canal
3. Responsable de PYME directo
4. Jefa del Hub de Soluciones
5. Equipo de TI del sistema de salud
6. [Responsable del journey de renovación], por el journey de renovación
7. Gerencia de canal
8. Una implant
9. Dos brokers contrastantes (uno grande y uno chico abierto), cada uno con su línea comercial y operativa
10. Uno o dos decisores de RRHH de clientes

---

## 10. Glosario

| Término | Definición |
| --- | --- |
| **EPS / planes médicos EPS** | Producto principal de salud colectiva, emitido por RIMAC EPS, que incluye también SCTR Salud |
| **AMC** | Asistencia médica colectiva, en RIMAC Seguros: AMC regular, oncológico colectivo y FOLA (practicantes). AMC PYME es el piloto nuevo |
| **2.25%** | Parte del aporte del empleador (25% del 9%) que va a la EPS. Muchos clientes piden facturarlo aparte |
| **Trama / maestro de afiliados** | Lista de asegurados con sus datos que el broker envía para la carga. Los campos en rojo son obligatorios |
| **Censo para cotizar** | Edades y sexos de un grupo de trabajadores. Desde 10 personas se cotiza por composición |
| **Segmento** | Equipo que gestiona la relación con el decisor del cliente |
| **Canal** | Equipo que gestiona al broker y el día a día: gerente comercial, jefe comercial, ejecutivo comercial (antes «administrador de cuentas») y ejecutivo de servicio |
| **Implant** | Ejecutivo de RIMAC ubicado en las oficinas del cliente. Hay unos 30 |
| **Hub de Soluciones EPS** | Equipo que centraliza los escalamientos fuera de política, con primer y segundo nivel de resolución, gestionado en Salesforce |
| **Concurso** | Proceso normativo de selección de aseguradora en venta nueva; cierra cinco días antes de la vigencia |
| **Votación** | Elección de los trabajadores sobre el cambio de EPS |
| **Endoso** | Modificación de la póliza vigente, como una alta o una baja de asegurados |
| **Rehabilitación** | Reactivación de una póliza anulada y de sus asegurados |
| **RT** | Resultado técnico |
| **PCD** | Provisión de cobranza dudosa |

---

## 11. Referencias

- Akerlof, G. (1970). The market for “lemons”: Quality uncertainty and the market mechanism. *Quarterly Journal of Economics*.
- Ashby, W. R. (1956). *An Introduction to Cybernetics*.
- Burt, R. (1992). *Structural Holes: The Social Structure of Competition*.
- Coase, R. (1960). The problem of social cost. *Journal of Law and Economics*.
- Conway, M. (1968). How do committees invent? *Datamation*.
- Crozier, M. y Friedberg, E. (1977). *L’acteur et le système*.
- Edmondson, A. (1999). Psychological safety and learning behavior in work teams. *Administrative Science Quarterly*.
- Goodhart, C. (1975). Problems of monetary management: The U.K. experience.
- Hirschman, A. (1970). *Exit, Voice, and Loyalty*.
- Kahneman, D. y Tversky, A. (1979). Prospect theory: An analysis of decision under risk. *Econometrica*.
- Kahneman, D., Knetsch, J. y Thaler, R. (1986). Fairness as a constraint on profit seeking. *American Economic Review*.
- Kingman, J. F. C. (1961). The single server queue in heavy traffic. *Mathematical Proceedings of the Cambridge Philosophical Society*.
- Lipsky, M. (1980). *Street-Level Bureaucracy*.
- Macneil, I. (1980). *The New Social Contract*.
- Mauss, M. (1925). *Essai sur le don*.
- Michie, S., van Stralen, M. y West, R. (2011). The behaviour change wheel. *Implementation Science*.
- Rogers, E. (1962). *Diffusion of Innovations*.
- Simon, H. (1955). A behavioral model of rational choice. *Quarterly Journal of Economics*.
- Star, S. L. y Griesemer, J. (1989). Institutional ecology, “translations” and boundary objects. *Social Studies of Science*.
- Tucker, A. y Edmondson, A. (2003). Why hospitals don’t learn from failures. *California Management Review*.
- Vaughan, D. (1996). *The Challenger Launch Decision*.
- Williamson, O. (1985). *The Economic Institutions of Capitalism*.

---

## Anexo A · Índice de casos

| Código | Perfil | Caso | Comportamiento crítico |
| --- | --- | --- | --- |
| F1 | [Jefa comercial de Adquisición de Empresas] | La factura partida por el 2.25% | 1 |
| F2 | [Jefa comercial de Adquisición de Empresas] | La cobertura especial del gerente general | 1, 4 |
| F3 | [Jefa comercial de Adquisición de Empresas] | «Todos están en el plan adicional 1» | 1, 8 |
| F4 | [Jefa comercial de Adquisición de Empresas] | El maestro de afiliados que no llega | 3, 8 |
| F5 | [Jefa comercial de Adquisición de Empresas] | El plan estándar y la votación de los trabajadores | 7 |
| F6 | [Jefa comercial de Adquisición de Empresas] | La continuidad de cobertura que suscripción niega | 4 |
| F7 | [Jefa comercial de Adquisición de Empresas] | El censo recortado y el shock de la renovación | 2, 7 |
| F8 | [Jefa comercial de Adquisición de Empresas] | Renovar con criterio de siniestralidad | 2, 4 |
| F9 | [Jefa comercial de Adquisición de Empresas] | La cuenta con terapia biológica | 4, 5, 7 |
| F10 | [Jefa comercial de Adquisición de Empresas] | La prioridad por red personal | 3, 5 |
| F11 | [Jefa comercial de Adquisición de Empresas] | Brokers que bloquean el contacto directo | 8 |
| F12 | [Jefa comercial de Adquisición de Empresas] | La activación del día 1 | 3 |
| K1 | [Gerente de Producto de Salud Colectiva] | El stock pesa más que la venta nueva | — |
| K2 | [Gerente de Producto de Salud Colectiva] | La venta nueva: cinco días y todos el mismo día | 3 |
| K3 | [Gerente de Producto de Salud Colectiva] | La integración vertical y el relato del broker | 7 |
| K4 | [Gerente de Producto de Salud Colectiva] | El oncológico: vendido en paquete, emitido después | 1, 6 |
| K5 | [Gerente de Producto de Salud Colectiva] | AMC PYME | 3 |
| K6 | [Gerente de Producto de Salud Colectiva] | El ajuste del 11% y el journey de renovación | 7 |
| K7 | [Gerente de Producto de Salud Colectiva] | Segmento y canal: dos equipos para un cliente | 4 |
| K8 | [Gerente de Producto de Salud Colectiva] | ¿Con quién va el reclamo? | 4, 5 |
| K9 | [Gerente de Producto de Salud Colectiva] | Las implants | 8 |
| K10 | [Gerente de Producto de Salud Colectiva] | El Hub de Soluciones | 4 |
| K11 | [Gerente de Producto de Salud Colectiva] | La validación previa a la factura | 1 |
| K12 | [Gerente de Producto de Salud Colectiva] | PYME: el frente más golpeado | 3, 5 |
| K13 | [Gerente de Producto de Salud Colectiva] | Promesas organizacionales no ejecutadas | — |
| C1 | [Gerente de Pagos y Operaciones Empresa] | El mes de renovación sin neteo | 1 |
| C2 | [Gerente de Pagos y Operaciones Empresa] | El equipo de TI heredado | 6 |
| C3 | [Gerente de Pagos y Operaciones Empresa] | El incidente de las anulaciones | 5, 6 |
| C4 | [Gerente de Pagos y Operaciones Empresa] | Los dos monstruos | 1, 6 |
| C5 | [Gerente de Pagos y Operaciones Empresa] | Lo que distingue a salud del resto de colectivos | — |
| C6 | [Gerente de Pagos y Operaciones Empresa] | ¿Segmentar el proceso por tipo de cliente? | — |
| C7 | [Gerente de Pagos y Operaciones Empresa] | Beneficios prometidos que no se materializan | 1 |
| C8 | [Gerente de Pagos y Operaciones Empresa] | La cuenta minera y la factura que nadie podía subir | 1, 4, 5 |
| C9 | [Gerente de Pagos y Operaciones Empresa] | Marsh y los brokers chicos | 8 |
| C10 | [Gerente de Pagos y Operaciones Empresa] | «No es la mascarita» | — |
| C11 | [Gerente de Pagos y Operaciones Empresa] | El método que propone | — |

---

## Anexo B · Guía rápida para la encuesta a operaciones

**Público:** supervisoras, jefa y ejecutivas de servicio, operaciones (emisión, configuración) y cobranzas.
**Duración objetivo:** 10 minutos. Anónima.

1. ¿En qué equipo trabajas? (servicio · emisión · configuración · facturación · cobranza · otro)
2. ¿Cuáles son las tres transacciones que más haces en una semana? ¿Cuánto tiempo te toma cada una, aproximadamente?
3. ¿Qué tres retrabajos te pasan con más frecuencia? Para cada uno: ¿de dónde viene el error o la información faltante? (broker · cliente · comercial · suscripción · sistema · otra área)
4. ¿Qué semana del mes es la más pesada? ¿Qué pasa esa semana?
5. Piensa en el último caso que tuviste que resolver por fuera del proceso (un correo a una jefatura, una excepción, un favor). ¿Qué era y por qué no se pudo por el camino normal?
6. Si pudieras cambiar una sola regla o un solo campo mañana, ¿cuál sería?
7. ¿Hay algo que el sistema no te deja hacer y que necesitarías? ¿Te explicaron por qué?
8. ¿Aceptarías una conversación de 30 minutos con el equipo del proyecto? (opcional, deja tu nombre)
