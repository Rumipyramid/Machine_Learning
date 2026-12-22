# 📮 Pendientes de El Lobo para `cronista`

> Lo que El Lobo nota al leer una fuente y que la ficha del ledger no recoge: un DOI, un autor, una réplica, una
> cifra. Antes vivía enterrado en la Bitácora; desde el 2026-12-05 va aquí, una fila por aviso. **Desde el
> 2026-12-11 El Lobo también los cierra:** cada corrida toma los 2 más viejos (`python research/lobo/lobo.py
> pendientes`) y los cierra como `aplicado` (autor, año, revista, volumen o DOI corregidos en el ledger tras
> verificarlos contra el resumen oficial, anotado con `lobo.py cita`; o la réplica que faltaba registrada como ficha
> nueva), `descartado` (no se confirmó) o `requiere autorización` (cifras, hallazgos, título, rigor o URL: la
> propuesta queda en la nota de cierre y solo se aplica con permiso del usuario). La revisión profunda de `cronista`
> (`research/fuentes/revision_profunda.md`) sigue pudiendo cerrarlos. Filas 1 a 80 migradas de la Bitácora (fechas
> del 2026-10-05 al 2026-10-15 aproximadas: venían de un bloque resumido).

| Fecha | Fuente | Qué revisar | Estado | Nota de cierre |
|---|---|---|---|---|
| 2026-10-05 | F-490 | autoría de F-490 (el artículo es de Bai y otros), revista de F-519 (*Journal of Advertising Research*), autores de F-514, F-524 y F-525, autoría sin confirmar de F-738, y F-707 sin las réplicas de 2016 | aplicado | 2026-12-14: F-490 corregida (Bai, Voelkel, Muldowney, Eichstaedt y Willer; vol. 16; DOI) contra el resumen en PMC y RePEc. F-519 ya tenía la revista corregida desde el 2026-10-03. Lo demás (F-514, F-524, F-525, F-738, F-707) pasa a una fila nueva abierta. |
| 2026-10-16 | F-1075 | título y revista de F-1075 | aplicado | 2026-12-14: ya corregido en el registro el 2026-11-30 (Taylor y Neslin, *Journal of Retailing* 81(4):293-305, verificado en catálogos). Queda el hallazgo leído solo por revisión secundaria; eso no es dato de cita. |
| 2026-10-18 | F-1073 | título y DOI de F-1073 | aplicado | 2026-12-15: el título ya estaba corregido (2026-11-30); se agrega el DOI 10.1016/j.ijresmar.2014.06.001, verificado contra el registro editorial (RePEc/EconPapers) y el manuscrito aceptado. |
| 2026-10-19 | F-679 | F-679 sin el meta-análisis de Gnambs (2020) | descartado | 2026-12-15: el meta-análisis ya está registrado como F-680 (Gnambs, 2020, *Psychonomic Bulletin & Review* 27(6):1374-1382) y la ficha de F-679 lo cita en su resumen. Nada que agregar. |
| 2026-10-21 | F-713 | confirmar el resultado del anclaje de F-713 | requiere autorización | 2026-12-16: el resumen vía búsqueda dice que el anclaje se replicó; la ficha ya lo dice. Falta ver la magnitud en el artículo (dominio no abierto desde el entorno). Propuesta: dejar la ficha como está y anotar la magnitud cuando se lea el texto completo. |
| 2026-10-22 | F-732 | F-732 sin la réplica conceptual fallida de 2017, F-568 sin cifras verificadas | requiere autorización | 2026-12-16: no se pudo identificar ni abrir la réplica de 2017 ni las cifras de F-568 desde el entorno. Propuesta: registrar la réplica como ficha nueva cuando se tenga autor y DOI verificados, y agregar a F-568 las cifras del resumen de la revista. |
| 2026-10-23 | F-746 | año de F-746 | aplicado | 2026-12-17: el año 2022 es correcto (World Development 150, febrero de 2022); se agregaron número de artículo 105690 y DOI 10.1016/j.worlddev.2021.105690, verificados contra Crossref |
| 2026-10-24 | F-659 | F-659 sin el subgrupo de emergencias peligrosas, F-586 sin cómo se verificó la exactitud de la IA | requiere autorización | 2026-12-17: Crossref confirma la cita de F-659 (Psychological Bulletin 137(4):517-537, 2011), que ya estaba bien. Lo que falta son cifras del subgrupo (F-659) y el método de verificación de exactitud (F-586): son hallazgos, no datos de cita, y no se pudieron leer las páginas (doi.org y science.org fuera de la red). Propuesta: agregar a F-659 el tamaño de efecto en emergencias peligrosas y a F-586 que un verificador profesional revisó una muestra de afirmaciones de la IA, una vez leídos los resúmenes oficiales |
| 2026-10-25 | F-687 | conteo de hallazgos de F-687 y cifras de F-758 | descartado | 2026-12-18: las cifras de F-758 coinciden con el resumen de PLOS Medicine en PubMed Central vía búsqueda (diferencia de riesgo 3,0 pp de pareja controladora, IC 1,3-4,6; 0,8 pp de violencia física, IC 0,1-1,5; 83.990 mujeres, 19 encuestas). Los 18 hallazgos de F-687 son el conteo canónico de la revisión de MacLeod. Nada que cambiar; la ficha de F-758 podría sumar que la sequía leve o moderada también se asocia (+0,7 pp) y que en Namibia, Tanzania y Uganda la sequía resultó protectora (requeriría autorización: es hallazgo nuevo) |
| 2026-10-26 | F-1066 | cifras y volumen de F-1066 | descartado | 2026-12-18: el volumen ya se corrigió el 2026-11-30 (32(4):504-512, DOI 10.1086/500480, coincide con RePEc). Las cifras (300 tarjetas, 34% contra 19% de canje) coinciden con el resumen del autor y la cobertura de Wharton vía búsqueda. Nada que cambiar |
| 2026-10-27 | F-1079 | autores, año y DOI de F-1079 y el número de agentes de F-580 | aplicado | 2026-12-19: autores, año, revista, volumen y páginas de F-1079 ya estaban corregidos en el registro el 2026-11-30; F-580 ya da 5.172 agentes. Queda solo el DOI de F-1079, que no se pudo verificar (ScienceDirect no abre desde el entorno): si hace falta, aviso nuevo. |
| 2026-10-29 | F-698 | réplicas de F-698 y tope de 150 V en F-652 | aplicado | 2026-12-19: registradas como fichas nuevas el análisis al que responde F-698 (Simmons y Simonsohn 2017, F-1399) y el metaanálisis preregistrado que ordena la disputa (Körner y otros 2022, F-1400: efecto en autopercepción, no en hormonas); la réplica de Ranehill (F-696) ya estaba. El tope de 150 V es de Burger 2009 (F-651, ya registrado); F-652 ya dice «versión acotada». |
| 2026-10-30 | F-729 | respuesta de Huber, Payne y Puto (2014) en F-729 y réplica de 2020 en F-658 | aplicado | 2026-12-20: registrada la respuesta de Huber, Payne y Puto (JMR 51(4):520-525, DOI verificado en el registro de Duke; F-1404). Para F-658, la defensa de Zimbardo y Haney (2020) no se encontró; se registró la réplica de Le Texier a esa defensa (preprint, F-1405). |
| 2026-10-31 | F-1076 | autores de F-1076 (Meyer-Waarden y Benavent) y la crítica de Arstila (2012) en F-670 | aplicado | 2026-12-20: los autores de F-1076 ya estaban corregidos desde el 2026-11-30. Registrada la crítica de Arstila (Frontiers in Psychology 3:196, 2012; F-1406), que es teoría sin datos: no cambia el hallazgo de F-670. |
| 2026-11-01 | F-560 | número de modelos de F-560 y réplicas de F-695 | aplicado | 2026-12-21: la ficha ya dice 43 modelos, que es la cifra de la versión final (arXiv v4, NeurIPS 2024); las versiones previas decían 39 o 40, y la del clasificador casi perfecto solo figura en la v3, como ya anota la ficha. Las réplicas de las poses de poder ya están registradas (F-696, F-1399, F-1400). Sin cambios en el ledger. |
| 2026-11-02 | F-741 | número de participantes de F-741 y control de memorización de F-545 | requiere autorización | 2026-12-21: la búsqueda confirma revista, volumen, páginas y DOI (10.1037/xge0000049) y que se juntaron el estudio original y 16 réplicas, pero no da el total de participantes; agregarlo es una cifra y exige leer el texto completo (repositorios de Georgia Southern o Chapman). El control de memorización de F-545 no se pudo verificar sin el artículo. Propuesta: agregar el N total y el DOI a F-741 tras leer el texto. |
| 2026-11-03 | F-579 | cita completa de F-579 y primer autor de F-567 | aplicado | 2026-12-22: F-579 completada con los ocho autores, volumen 646(8083) y DOI, verificados contra Crossref. Las páginas (126-134) quedan como propuesta: no entran en la excepción permanente. F-567 ya estaba corregida desde el 2026-10-04. |
| 2026-11-04 | F-701 | d = 0,20 en F-701 y título exacto de F-1080 | requiere autorización | 2026-12-22: el título de F-1080 ya estaba corregido (2026-11-30). El resumen oficial confirma 286 efectos, 138 estudios y «significativo pero pequeño», pero no da el d = 0,20. Propuesta: dejar la cifra y anotar que no figura en el resumen, hasta leer el artículo; y completar las páginas (610-651, según Crossref). |
| 2026-11-06 | F-669 | F-669, confirmar el DOI en el artículo | abierto |  |
| 2026-11-06 | F-1070 | F-1070, el dato de «tres meses» viene del blog de la autora, no del artículo | abierto |  |
| 2026-11-07 | F-739 | F-739 no recoge la réplica de Watts, Duncan y Quan (2018, *Psychological Science*) | abierto |  |
| 2026-11-07 | F-723 | F-723, confirmar en el artículo las réplicas de Simonson-Kivetz y Higgins-Liberman | abierto |  |
| 2026-11-08 | F-714 | F-714, la ficha no recoge el 32% de réplicas en dirección contraria ni la caída de d = 0,60 a 0,15 | abierto |  |
| 2026-11-08 | F-686 | F-686, confirmar en el artículo el rango de estímulos (hasta 14) | abierto |  |
| 2026-11-09 | F-660 | F-660, la ficha no recoge el límite de muestra (solo centros urbanos) | abierto |  |
| 2026-11-09 | F-800 | F-800, confirmar el DOI 10.1146/annurev-resource-100516-053352 | abierto |  |
| 2026-11-11 | F-737 | F-737 no recoge la refutación de Klusowski, Small y Simmons (2021) ni el volumen y páginas (32(2), 311-328, sin confirmar en fuente oficial) | abierto |  |
| 2026-11-11 | F-702 | F-702, las fichas discrepan en el número de la revista (6(12), pp. 1731-1742, es la más repetida) | abierto |  |
| 2026-11-12 | F-674 | el DOI de F-674 aparece en una búsqueda como 10.1145/1753326.1753552 y la ficha dice …1753556 | abierto |  |
| 2026-11-13 | F-591 | F-591, el autor publicó actualizaciones en 2024 y 2025 que la ficha no recoge | abierto |  |
| 2026-11-13 | F-685 | F-685, la ficha no menciona el segundo experimento (ocho estímulos nuevos, +18 puntos con opciones cerradas) | abierto |  |
| 2026-11-14 | F-564 | F-564 tiene autores y título incompletos | abierto |  |
| 2026-11-15 | F-699 | F-699 no recoge la réplica de 17 laboratorios (Wagenmakers y otros, 2016) ni el estudio de la cámara (Noah, Schul y Mayo, 2018) | abierto |  |
| 2026-11-15 | F-573 | F-573, confirmar en el artículo publicado el estudio de anclaje | abierto |  |
| 2026-11-16 | F-718 | F-718 sin DOI en la ficha (10.1016/j.obhdp.2022.104149, visto en fichas bibliográficas | abierto |  |
| 2026-11-16 | F-718 | F-718 no recoge que el promedio predice igual que el pico y el final | abierto |  |
| 2026-11-17 | F-683 | F-683 no registra el tamaño de muestra (chico, según reseñas) ni la segunda condición con trabajadores de construcción | abierto |  |
| 2026-11-18 | F-1068 | F-1068 no registra los coautores (vi a O'Rourke en las fichas | abierto |  |
| 2026-11-18 | F-671 | F-671 no recoge la explicación rival de la contracción de lo repetido (Pariyadath y Eagleman) | abierto |  |
| 2026-11-19 | F-574 | F-574 no registra las tasas de acierto por modelo (GPT-4 ~69%, Claude 2 55%) ni que la mayoría de errores no fueron sesgos humanos | abierto |  |
| 2026-11-19 | F-704 | F-704 no registra cuántos de los diez efectos se replicaron (verificar en el texto completo) | abierto |  |
| 2026-11-20 | F-719 | F-719 no registra el meta-análisis de Bornstein (1989, r ≈ 0,26) | abierto |  |
| 2026-11-20 | F-656 | F-656 no registra la réplica crítica «True believers?» | abierto |  |
| 2026-11-21 | F-1072 | el resumen de F-1072 dice que «los mensajes repetidos pierden efecto o dañan» | abierto |  |
| 2026-11-22 | F-571 | F-571 no dice que el modelo probado fue GPT-3.5 Turbo (los resultados caducan con la versión) | abierto |  |
| 2026-11-22 | F-792 | F-792 dice «sin magnitudes» | abierto |  |
| 2026-11-23 | F-598 | F-598 no recoge las críticas que dicen que el estudio prueba factibilidad y no escala (Research Live | abierto |  |
| 2026-11-23 | F-575 | F-575 no registra la crítica de Ullman (2023) aunque el hallazgo la menciona, ni que el 75% está confirmado solo en el preprint | abierto |  |
| 2026-11-23 | F-653 | F-653 aclara que el 43,6% es de 21 de las 23 condiciones | abierto |  |
| 2026-11-24 | F-694 | F-694 no recoge la respuesta de Williams ni la réplica bayesiana posterior (Chabris y otros, 2019, DOI 10.1027/1864-9335/a000361), que no está en el ledger | abierto |  |
| 2026-11-24 | F-724 | F-724 podría anotar que la muestra de autos es de 360 compradores y que el efecto del conocimiento es por atributo | abierto |  |
| 2026-11-25 | F-662 | F-662 debería anotar las exclusiones posteriores al tratamiento y la cifra del grupo de US$20, que difiere entre fuentes secundarias (−0,05 frente a −0,50) | abierto |  |
| 2026-11-25 | F-581 | F-581 no registra que 68% de los tratados entregó el texto sin editar, el límite de tareas sin contexto ni el seguimiento de adopción (33% frente a 18%) | abierto |  |
| 2026-11-26 | F-725 | F-725 debería anotar la crítica de André y de Langhe (2021), la respuesta de los autores y la réplica que no logró la inversión | abierto |  |
| 2026-11-26 | F-712 | F-712 podría anotar que la cognitiva replicó cerca del doble que la social y que la fuerza de la evidencia original fue el mejor predictor | abierto |  |
| 2026-11-27 | F-1074 | F-1074 ya tiene título verificado («The Effect of Loyalty Program Expiration Policy on Consumer Behavior», pp. 537-550) | abierto |  |
| 2026-11-27 | F-743 | F-743 puede anotar volumen 106 y pp. 37-54 | abierto |  |
| 2026-11-27 | F-715 | F-715 debería decir que el «cerca de 70%» viene de reseñas, no del texto original | abierto |  |
| 2026-11-28 | F-1078 | F-1078 ya tiene autor completo (Woojung Chang), título («The Detrimental Effect of Customer Demotion on Customer Profitability in Hierarchical Loyalty Programs»), pp. 1-26 y DOI 10.15830/amj.2020.22.1.1 | abierto |  |
| 2026-11-28 | F-726 | F-726 puede anotar que los autores originales aceptaron la crítica de medición en su respuesta | abierto |  |
| 2026-11-29 | F-708 | F-708 puede anotar la crítica de Baumeister y Vohs y el reanálisis de Sripada y otros (2016), cuyas cifras por subgrupo difieren entre secundarias | abierto |  |
| 2026-11-29 | F-736 | F-736 puede anotar el número 636 y el DOI 10.1093/ej/ueaa115 (verificados en RePEc), que hoy figuran como «fascículo no visto» | abierto |  |
| 2026-11-30 | F-742 | F-742 puede anotar el DOI 10.1126/science.adf2983 y el dato de Perú (>10% menos PBI hacia 2003) | abierto |  |
| 2026-11-30 | F-517 | F-517 debería aclarar si la ficha corresponde a la ponencia ECCE o al artículo de 2026 en *Behaviour & Information Technology* con el mismo metaanálisis (el repositorio de Tilburg lista ambos) | abierto |  |
| 2026-11-30 | F-684 | F-684 puede anotar que el estudio comentado es Nieder y Miller (2003 | abierto |  |
| 2026-12-01 | F-441 | F-441, verificar si la revisión dice o no «hasta 90% de los proyectos fracasan», que una cita secundaria le atribuye | abierto |  |
| 2026-12-01 | F-784 | F-784, la ficha dice que no menciona personas, pero el plan tiene un componente comunitario (7 colegios, más de 7.500 estudiantes) | abierto |  |
| 2026-12-01 | F-138 | F-138, distinguirla de la multa de 279,5 UIT a BBVA en primera instancia | abierto |  |
| 2026-12-02 | F-938 | F-938, la autoría difiere entre RePEc (Chaar, Filippucci, Jona-Lasinio | abierto |  |
| 2026-12-02 | F-452 | F-452 puede anotar las fechas de firma (20-03-2025) y cierre (01-07-2025), el 29% previo de ERGO y la valuación de US$4.000 millones de 2021 | abierto |  |
| 2026-12-02 | F-217 | F-217 puede anotar la proyección de inflación de 3,8% del mismo reporte | abierto |  |
| 2026-12-03 | F-480 | F-480 puede anotar la base comparable (US$10.061 millones en el primer trimestre de 2025) y que el semestre dio +127,6% de utilidad neta | abierto |  |
| 2026-12-03 | F-1032 | F-1032 puede anotar que la Comisión dio luego 7% para 2020 y más de €120.000 millones de ahorro para 2021, y que BEUC actualizó el cálculo en 2023 | abierto |  |
| 2026-12-03 | F-996 | F-996 tiene autora completa (Martha Fernanda Pérez Quintana), año de defensa 2023 y publicación en Cuadernos del CEDC n.º 245, corrección permitida por la excepción de autoría pero no aplicada: no la verifiqué contra el resumen oficial | abierto |  |
| 2026-12-04 | F-265 | F-265 dice «primeras demandas en Francia en noviembre de 2025»: puede precisar que fueron medidas urgentes pedidas por asociaciones contra cuatro supermercados el 12-11-2025 y que no hay multas confirmadas a mediados de 2026 | abierto |  |
| 2026-12-04 | F-763 | F-763 puede anotar el rango de pérdidas (US$3.124 a 4.000 millones según Macroconsult | abierto |  |
| 2026-12-04 | F-374 | F-374 puede anotar la base de 2024 (US$92 millones), el 51% de habilitadoras y las 576 empresas de mediados de 2026 | abierto |  |
| 2026-12-05 | F-48 | F-48 puede anotar que el comunicado de febrero de 2026 da más de 9 millones de atenciones y 3.072 establecimientos, que la fecha de la resolución es 27 o 30 de marzo según la página y que el «7 de cada 10» no tiene fuente localizada | abierto |  |
| 2026-12-05 | F-482 | F-482 puede anotar el +8,8% anualizado a marzo de 2026 (APESEG, vía prensa) frente al +1,1% del 1S de F-506 | abierto |  |
| 2026-12-05 | F-1011 | F-1011 puede anotar que el seguimiento de 1993 (160 pacientes, al azar) usó fotos, no ventanas, y que no hay réplica directa | abierto |  |
| 2026-12-06 | F-988 | F-988 puede anotar la réplica verificada: Camuffo, Gambardella, Messinese, Novelli, Paolucci y Spina (2024), *Strategic Management Journal* 45(6):1209-1237, DOI 10.1002/smj.3580, 759 empresas en 4 ensayos | abierto |  |
| 2026-12-06 | F-1114 | F-1114 puede anotar el cierre del trimestre (25-oct-2026), centros de datos US$107.600 M (~93%), margen GAAP 74,8% y guía de US$130.000 M para el 4T | abierto |  |
| 2026-12-06 | F-4 | F-4 puede anotar que el informe no da disposición a pagar por ESG; la cifra más cercana es >40% de millennials que pagaría por vida con prevención | abierto |  |
| 2026-12-06 | F-1120 | F-1120 debe verificar autores, volumen y páginas contra el artículo de *Health Affairs* (las cifras vienen de resúmenes) | abierto |  |
| 2026-12-07 | F-33 | F-33 puede anotar que la meta 2026 subió a €6.600 M el 23-oct-2026 (9 meses: €5.667 M; 3T: €1.742 M) | abierto |  |
| 2026-12-07 | F-987 | F-987 puede completar el título («Design centrality, design investments and innovation performance: an empirical analysis of European firms») y el DOI 10.1093/icc/dtz046 | abierto |  |
| 2026-12-07 | F-916 | F-916 debe verificar g=0,25 en conducta contra el texto completo (la búsqueda solo confirmó cognitivo 0,49 y motivacional 0,36) | abierto |  |
| 2026-12-07 | F-1122, F-1123, F-1124 | Verificar volumen y páginas (anotados de memoria del registro bibliográfico) y la cifra r≈−0,13 de F-1122 en el artículo | abierto |  |
| 2026-12-08 | F-163 | Verificar la cifra US$21.000 a 39.000 millones contra el texto del artículo (no se halló en línea) y anotar que proviene de una firma de estudios de mercado, no de la SOA | abierto |  |
| 2026-12-08 | F-990 | Agregar el DOI 10.1111/caim.12153 | abierto |  |
| 2026-12-08 | F-1125, F-1126 | Verificar autores completos y páginas contra la versión publicada (F-1125 leído por el documento de trabajo del NBER; F-1126 por el resumen de J-PAL) | abierto |  |

| 2026-12-09 | F-160 | El informe especial de AM Best (jun-2026) da ratio combinado reportado de 92,0% (no 91,9%) y US$16.300 millones de ganancia de suscripción (no 22.100); verificar qué corte cita Carrier Management y anotar el ratio del año de accidente (96,6%) | abierto |  |
| 2026-12-09 | F-1137 | Completar autoría y referencia: Lestan y Clausen, «Innovation Capabilities and Firm Performance: A Meta-analysis of the Schumpeter's Hypothesis», *Journal of Innovation & Knowledge* 13 (2026), art. 100943, DOI 10.1016/j.jik.2026.100943 | abierto |  |
| 2026-12-10 | F-1225 | Completar volumen, número de artículo y DOI de Li, Maniadis y Sedikides (2021, JBEE); leído por la página del documento de trabajo de Southampton | abierto |  |
| 2026-12-10 | F-1214 | Completar la autoría del artículo del *European Journal of Marketing* (DOI 10.1108/EJM-10-2019-0750); la ficha dice «autoría no capturada» | abierto |  |
| 2026-12-10 | F-1017 | Anotar la cifra exacta: razón de tasas de homicidio 0,33 (IC95% 0,18-0,61), es decir, una caída 66% mayor que en los barrios de comparación; violencia reportada por residentes OR 0,25 (IC95% 0,11-0,67); encuestas 2003 y 2008 | abierto |  |
| 2026-12-11 | F-1134 | Completar autoría (Azzolini, Doppio, Mion, Quarto Russo y Tomelleri) y título del documento de trabajo («Enhancing SMEs' Digital Innovation Capabilities: Experimental Evidence from a User Experience Design Challenge»); anotar que no hubo efecto significativo en la intención de adoptar y que existe versión arbitrada posterior («Empowering digital innovation in SMEs…»); aclarar la muestra (190 pymes; CORDIS habla de 60 tratadas y 130 controles) | abierto |  |
| 2026-12-11 | F-1306 | Verificar DOI y número de artículo de la réplica de Mertens y colegas en *PNAS* 119(31) (2022) | abierto |  |
| 2026-12-12 | F-1132 | Completar la autoría: además de Magistretti, Dell'Era, Candi y Swan, firman Bianchi, Calabretta, Stigliani y Verganti (repositorio de TU Delft) | abierto |  |
| 2026-12-12 | F-1041 | Revisar el conteo de estudios: la ficha dice 13 proyectos incluidos; el resumen publicado dice 16 estudios incluidos (volumen 22, artículo 58; PROSPERO CRD42022330172) | abierto |  |
| 2026-12-12 | F-1117 | Anotar que notas posteriores de KBW (Reinsurance News, Artemis) elevaron la expectativa a bajas de 15%-20% en el 1-1-2027 y que la encuesta de Fitch daba bajas menores a 10% | abierto |  |
| 2026-12-13 | F-229 | Revisar año (2011 en Bath y en el DOI; 2012 en Swansea y EconBiz, fecha del número impreso) y si el rigor 🟢A se sostiene: artículo de 10 páginas que, según el resumen, compara respuestas entre grupos demográficos y no mide motivación; el «uso» de la ficha le atribuye más de lo que el estudio prueba | abierto |  |
| 2026-12-13 | F-1118 | Anotar que la encuesta de Moody's es de setiembre de 2026, que 86% espera bajas en 2027 (74% en la encuesta de 2025), que 7,5%-15% es la respuesta más común (~40%), no la mayoría, y que en la encuesta anterior los participantes subestimaron la caída | abierto |  |
| 2026-12-14 | F-514 | resto del aviso del 2026-10-05: autores de F-514, F-524 y F-525, autoría sin confirmar de F-738, y F-707 sin las réplicas de 2016 | abierto |  |
| 2026-12-14 | F-1315 | estado actual del PL 08488 tras el dictamen 015-2024-2025-CR (¿Orden del Día, archivado o trasladado al Congreso bicameral?) y vigencia de F-508, que dice «estado no verificado» | abierto |  |
| 2026-12-15 | F-1314 | La ficha dice que predicen el ingreso, la inflación y el desarrollo bancario; el resumen del artículo arbitrado agrega indicadores religiosos e institucionales como robustos. La versión de documento de trabajo (2002, 63 países) daba la educación como robusta y el ingreso como débil: conviene decirlo en la ficha | abierto |  |
| 2026-12-15 | F-1120 | Agregar páginas y DOI: *Health Affairs* 30(9):1786-1794, DOI 10.1377/hlthaff.2011.0132 (visto en resúmenes; falta verificar contra la página de la revista, que no abre desde el entorno). Autores confirmados por varias fuentes: McWilliams, Afendulis, McGuire y Landon | abierto |  |
| 2026-12-15 | F-1205 | La ficha no recoge el desglose urbano 42,7% y rural 35,6%, ni que solo 40% de quienes tienen un problema crónico buscó atención en el trimestre (nota del INEI y prensa; PDF no abierto) | abierto |  |
| 2026-12-16 | F-1214 | autoría y número faltantes: Ferdous, A. S.; Polonsky, M.; Bednall, D. H. B.; vol. 55, n.º 8 (2021); muestra de 293 vendedores de una aseguradora de seguros generales | abierto |  |
| 2026-12-16 | F-1341 | año no verificado: el proyecto se publicó con la R. M. 269-2024-PCM y la aprobación final fue en 2025 (nota de prensa de la PCM, junio); falta el número de la resolución de la SGTD | abierto |  |
| 2026-12-16 | F-7 | las cifras por edad que usa la tesis 3 (4,7 / 5,7 / 6,4 de 10) están en el anexo de la encuesta de KFF, que también da 4,5 vs. 7,2 por educación y 4,4 vs. 6,2 por tener seguro; la ficha no las recoge y su año (2017) no coincide con la encuesta de 2014 | abierto |  |
| 2026-12-17 | F-1084 | el resumen del artículo (visto en resultados de búsqueda) dice que suscribirse al boletín y escribir reseñas acortan el tiempo entre compras sin subir el ingreso; la ficha dice que no hubo diferencia en el tiempo entre compras con y sin insignias. Verificar contra el resumen oficial (Springer o el repositorio de la Universidad de Bolonia, que no abren desde el entorno) | abierto |  |
| 2026-12-17 | F-117 | la ficha deja el caso de Pacífico como «abierto»; ya tiene sanción firme en sede administrativa (agosto de 2026, 21,49 UIT, registrada como F-1392). Proponer nota de cruce en F-117 (requiere autorización) | abierto |  |
| 2026-12-18 | F-254 | autores no registrados («Varios»); la búsqueda no encontró el artículo en el índice de 2026 de *Journal of Retailing and Consumer Services*. Verificar autores, volumen y DOI contra ScienceDirect (no abre desde el entorno) | abierto |  |
| 2026-12-18 | F-1372 | falta el DOI 10.1257/pol.20140335 (visto en la URL del PDF de la AEA en resultados de búsqueda; no verificado contra el resumen oficial) | abierto |  |
| 2026-12-18 | F-1131 | la ficha no recoge las primas de Mapfre Perú en el 1T 2025: 243,5 M€, +20,1% en euros y +14,1% en moneda local (página oficial de resultados en mapfre.com). Agregar la cifra requiere autorización | abierto |  |
| 2026-12-18 | F-1395 | autores y título exacto sin confirmar; la revista (*Journal of Marketing*) se infiere del prefijo del DOI. Verificar contra la página de SAGE | abierto |  |
| 2026-12-19 | F-1204 | total de hogares (10.360.811) y porcentajes de NSE de la ficha: la búsqueda solo halló una columna con unos 9,6 M de hogares y 3,2 M en Lima; confirmar contra el PDF de APEIM 2025 | abierto |  |
| 2026-12-19 | F-1006 | volumen y DOI faltantes: 20(1):424, DOI 10.3390/ijerph20010424 (vía resultados de búsqueda; verificar contra MDPI) | abierto |  |
| 2026-12-19 | F-449 | la columna de hallazgo aún dice «combined ratio 91,4%» aunque la nota la corrigió a 98,2% (2025); proponer reescribir el hallazgo | abierto |  |
| 2026-12-20 | F-1391 | la ficha dice que los usuarios eligieron «10,3 veces más a menudo» un plan plata u oro: es una razón de probabilidades (OR 10,32; IC 95% 5,94-17,95), no un riesgo relativo. Y el OR 2,52 es solo de la medida de comprensión de términos; la de estimar costos no fue significativa (OR 1,48; 0,92-2,36). Proponer reescribir la frase | abierto |  |
| 2026-12-20 | F-1239 | la ficha no recoge fecha ni método del diagnóstico del PNUD: publicado el 24 de marzo de 2026, con 22 entrevistas a actores del mercado y una sesión de diálogo; excluye los productos de salud del análisis de oferta | abierto |  |
| 2026-12-20 | F-1099 | la cifra de más de 12 millones de suscriptores del Monedero del Ahorro viene de una nota de junio de 2020, no de la de resultados del 3T 2020 que cita la ficha | abierto |  |
| 2026-12-21 | F-1379 | la ficha da el 18% de cambio de aseguradora sin decir que es sobre las empresas que cotizaron (54% de las que ofrecen salud); sobre todas las que ofrecen, el cambio fue ~10%. Agregar la base requiere autorización | abierto |  |
| 2026-12-22 | F-1115 | la ficha junta dos estudios: el de BCG 2023 (1.440 encuestados en línea, 480 en Perú; leído completo) y el de LIMRA 2022. El 76% que cotiza y el ~20% que contrata en digital no están en el PDF de BCG enlazado; deben venir del otro. Y 43%/40%/32% (confianza, precio, cobertura) es solo del ramo de salud. Proponer dividirla en dos fichas (requiere autorización) | abierto |  |
| 2026-12-22 | F-5 | la base es viviendas, no hogares, en las notas de Gestión que citan a APESEG (3,3% nacional; 4,7%-4,9% urbano). Confirmar contra Infobae y proponer corregir la frase | abierto |  |
| 2026-12-22 | F-173 | falta el año y saber si sigue vigente frente a los lineamientos de competencia desleal y publicidad comercial de diciembre de 2019; posible enlace permanente hdl.handle.net/11724/4174 | abierto |  |
| 2026-12-22 | F-1403 | la ficha no da el tamaño del efecto: −21% de frenadas bruscas diarias tras seis meses, según INFORMS vía búsqueda. Agregar la cifra requiere autorización | abierto |  |
