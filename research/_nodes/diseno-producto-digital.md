# Diseño de producto digital: qué cambios suben la conversión y la retención

> Nodo de dominio del diseño, separado de [[tendencias-diseno-innovacion]] el 2026-10-25 y reducido el 2026-12-31: las confrontaciones de hipótesis (§10, §11 y §13.1 a §13.9) pasaron a los nodos de su hipótesis ([[valor-diseno-innovacion-negocio]], [[ia-trabajo-diseno]], [[interfaces-decision-usuario]], [[mercado-diseno-innovacion]]) y el diseño de servicios (§10.2) a [[diseno-servicios-politicas-salud]].
> Fecha de elaboración: 2026-07-29 (como secciones del nodo principal) · Última actualización: 2026-12-31 (partición: quedan §13.10, §14, §15 y §18) · Versión: **v2.0 (partición)**
> Pregunta: **¿qué cambios de diseño de producto digital suben la conversión o la retención, medidos con conducta real?** Las secciones conservan su numeración original.

## 13. 🔁 Iteración 5 (2026-10-02) — confrontación de vencimientos

> Las secciones 13.1 a 13.9 (confrontación de vencimientos) pasaron el 2026-12-31 a los nodos de su hipótesis; ver [[tendencias-diseno-innovacion|el índice de diseño]]. Aquí queda §13.10.

### 13.10 🧭 Addendum 5j (2026-10-11) — El recorrido del cliente se dibuja en órbitas, no en embudo
*Aporte del usuario: el gráfico "Representative orbital booking journey" del informe de McKinsey y Skift sobre viajes (sep-2026), leído completo (F-880); el resto del informe solo por resumen y prensa (F-876).*

**Qué muestra.** El recorrido de compra ya no baja en línea recta de la inspiración a la compra. Avanza en órbitas: en cada etapa la persona da vueltas, vuelve atrás y sigue buscando, incluso después de confirmar la reserva. El gráfico distingue cuatro etapas (inspiración, investigación, reserva y post-reserva) y la plataforma que predomina en cada una:

| Etapa | Plataforma predominante |
|---|---|
| Inspiración | Redes sociales, búsqueda con IA y buscador web, sin una dominante |
| Investigación | Buscador web |
| Reserva | Sitio directo del proveedor |
| Post-reserva | Búsqueda con IA |

Dos datos del mismo informe le dan escala: unos 65 puntos de contacto antes de reservar (frente a unos 45 en 2018) y un 78% que sigue investigando después de reservar (F-876).

**Qué tan sólido es.** 🟡 *Plausible, mal probado* en la escala de §5. El gráfico sale de un estudio de diario de Skift Research: 211 sesiones de planificación, registradas por 26 viajeros de EE.UU. según el resumen del informe (F-876). El propio informe lo llama "representativo", así que es una ilustración bien fundada, no una medición. Es evidencia cualitativa de un solo sector.

**Qué cambia para el diseño (deducción, no hallazgo).**
- **El mapa de recorrido debería dibujar bucles, no una línea.** Un mapa lineal esconde los momentos de reingreso, que es donde se pierde al cliente.
- **La post-compra es una etapa a diseñar, no un cierre.** Si el 78% sigue buscando después de comprar, la confirmación no termina la relación.
- **Cada etapa tiene su canal.** El canal de la compra (el sitio del proveedor) no es el de la inspiración (redes sociales e IA). Diseñar un solo canal para todo el recorrido deja huecos.
- **La memoria entre canales es la palanca principal.** McKinsey llama "impuesto de reinicio" a obligar al cliente a empezar de nuevo cuando un sistema no lo recuerda (F-876; ver [[conducta-humano-ia]] §2.11).

**Para seguros (inferencia).** La compra de un seguro es más rara y más larga que la de un viaje. Si el patrón se sostiene, las órbitas serían menos frecuentes pero más largas, y el asesor sería quien guarda la memoria entre canales. Queda como idea en prueba (H36). Toca de cerca el frente de service design (H18, §10.2) y la venta de seguros de vida ([[proyecto-back-to-basics-ffvv-vida]]).

---

## 14. 🔁 Iteración 6 (2026-10-12) — ¿qué es lo más relevante hoy en diseño de producto digital y de servicios?
*Origen: una pregunta del usuario a Mu ("¿Qué es lo más relevante hoy en diseño?") que el Criterio respondió solo en parte; propuso acotarla e investigarla con `/trinidad`. Las tres pistas se leyeron por resumen y resultados de búsqueda: el entorno no abre páginas web. Fuentes F-881 a F-909.*

**En pocas palabras.** Lo más relevante hoy no es lo más ruidoso. El gremio habla sobre todo de la IA en el proceso de diseño y del cambio de rol del diseñador. En cambio, la evidencia más sólida está en dos temas menos vistosos: la estructura de las decisiones (patrones oscuros y fricción) y la calibración de la confianza en interfaces con IA. El negocio crece, pero el costo de servir IA ya le pasa factura al margen.

### 14.1 🔬 Pista empírica — lo que tiene impacto medido
1. **Los patrones oscuros mueven decisiones, y la transparencia no basta para revertirlos.** Un experimento publicado en 2026 encontró que tres patrones oscuros subieron entre 6 y 12 puntos la inconsistencia de las elecciones de privacidad, y que un aviso de transparencia no la corrigió (F-881). En compras, aumentaron la compra impulsiva en todos los diseños probados (F-882). Es evidencia experimental revisada por pares.
2. **Lo que mueve la elección es la estructura, no el aspecto.** En el consentimiento de cookies, esconder opciones detrás de clics cambia la decisión; los retoques visuales casi no la cambian (F-883, experimento de campo aún sin arbitraje). Coincide con estudios previos sobre la fuerza de la fricción (§2.1) y con la revisión sistemática de 2026 (F-884).
3. **Más señales de incertidumbre no calibran mejor la confianza en la IA.** Es el experimento de 2026 que el Criterio pidió leer a fondo, hecho por Ojewale y colegas, preregistrado y con 495 personas (F-520). Las señales visuales hicieron a la gente más sensible a la precisión en lo que declaraba, pero también más dispuesta a aceptar respuestas equivocadas. Las advertencias verbales bajaron el acuerdo sin mejorar la discriminación entre respuestas buenas y malas. Las dos juntas produjeron la mayor sobreconfianza y la menor verificación. Dos estudios de 2026 van en la misma dirección: la incertidumbre por palabra sube el acuerdo con la IA (F-885) y el consenso de varias IA empuja a la sobredependencia (F-886). No son réplicas: son tareas distintas que convergen. Los tamaños de efecto de F-520 no se vieron.
4. **La IA en el servicio mejora la velocidad, no siempre la calidad, y no a todos por igual.** En un experimento de campo con unos 6.000 agentes de Alibaba, el asistente de IA mejoró tiempos y calificaciones sin cambiar la calidad objetiva; ganaron los agentes más débiles y empeoraron los mejores (F-888, preprint). Otro experimento de campo, publicado, encontró un efecto mixto (F-889).
5. **La IA en el proceso de diseño sube la novedad, no la utilidad.** Los anuncios hechos con IA se juzgaron más creativos, pero no más útiles ni más alineados con la marca (F-887, preprint con 36 personas).

**Contraevidencia que importa.** Un metaanálisis de 106 experimentos publicado en *Nature Human Behaviour* muestra que, en decisiones, la combinación humano-IA rinde en promedio peor que el mejor de los dos por separado; en tareas de creación, en cambio, gana (F-516). Las explicaciones de la IA suman poco (F-498), y el efecto promedio de los nudges se diluye al corregir el sesgo de publicación (F-16, F-17). En personalización hay fatiga: la respuesta cae con la exposición repetida (F-890). Cumplir el estándar de accesibilidad no siempre mejora las medidas de usabilidad. El service design sigue sin estudios cuasi-experimentales recientes: la revisión de 2021 halló resultados evaluados en menos de la mitad de los estudios (F-252), y en 2025-2026 no apareció ninguno nuevo.

### 14.2 📱 Pista social — de qué se habla
- 🔥 **La IA en el proceso y el prototipado con IA ("vibe coding")** dominan la conversación, con entusiasmo práctico y reservas de calidad: sirve para prototipar, no para producción. La encuesta de Figma muestra a los diseñadores menos convencidos que los desarrolladores (satisfacción 69% frente a 83%; solo 27% cree que la IA moverá las metas de la empresa este año) (F-892). La UX Tools Survey 2026 dice que la herramienta más usada después de Figma ya es una IA (F-895).
- 🔥 **El cambio de rol** ("builder", "design engineer") se discute con réplica. La tesis de que "el proceso de diseño murió" (F-897) tuvo respuestas de matiz (F-898). Las cifras que circulan (91% de uso semanal de IA) vienen de un solo informe de un fondo, repetido por la prensa (F-899, eco de F-410).
- 🌡️ **UX agéntica** (cómo diseñar el control y el consentimiento de los agentes): hay un marco de seis patrones muy reciclado (F-891), pero nadie lo ha validado empíricamente.
- 🌡️ **Homogeneización ("AI slop")**: la queja de que las interfaces generadas se parecen todas tiene respaldo académico incipiente (F-894).
- 🌡️ **Accesibilidad**: empeoró. El 95,9% de las portadas principales de la web tiene fallas detectables, contra 94,8% en 2025 (WebAIM 2026, vía F-896).
- 💬 **Backlash a rediseños** sin opción de volver atrás, con caídas de calificación en las tiendas de apps (F-900; cifras secundarias).
- **Ecos detectados:** el "32% de diseñadores confía en la IA" no coincide con la fuente que se le atribuye (F-893). Reddit, X y LinkedIn no se pudieron medir con la herramienta disponible.

### 14.3 📈 Pista de negocio — qué rinde
- **Lo más sólido son las empresas que cotizan.** Adobe reporta ingresos +13% en su último trimestre, aunque no publica cuánto factura su negocio de IA (F-901, documento ante la SEC). Figma mantiene una retención neta de 136% (ya en el registro). Wix crece 15% (F-902).
- **El costo de servir IA presiona el margen en tres empresas distintas.** Canva recortó su crecimiento esperado de 30% a ~20% por ese costo (F-903). El creador de apps con IA de Wix arrancó con margen bruto cercano a cero (F-902). Figma ya lo había mostrado. Esto **suma apoyo a H32**, la idea de que la IA no destruye la demanda de las herramientas de diseño sino que les cobra un impuesto de margen.
- **Los creadores de apps con IA crecen rápido, pero con cifras privadas o estimadas.** Replit vale US$9.000 millones sin publicar sus ingresos (F-904, F-905); Vercel tiene ~US$340 millones anualizados según una estimación de analista (F-906, F-907); Framer, ~US$50 millones (F-908). Ninguna publica su tasa de abandono de clientes.
- **El retorno del diseño sigue sin medición independiente reciente.** Las cifras de ROI que circulan vienen de estudios pagados por el proveedor. Los despidos de diseño en 2026 existen, pero la relación con la IA está en disputa (F-909).

### 14.4 ⚖️ Síntesis
- **Divergencia principal.** Lo que más se discute (la IA en el proceso, el nuevo rol del diseñador) es lo que tiene menos evidencia de impacto en el usuario final. Lo que tiene evidencia sólida (la estructura de las decisiones, la calibración de la confianza) casi no aparece en la conversación.
- **Convergencia.** Las tres pistas coinciden en un mensaje de cautela: "más" no es mejor. Más señales de incertidumbre no calibran mejor, más opciones generadas no son más útiles y más IA en el producto cuesta margen.
- **Respuesta prudente a la pregunta original.** Hoy, lo más relevante con impacto demostrado en diseño de producto digital es:
  1. Diseñar bien la estructura de cada decisión: dónde está la fricción y qué opción viene por defecto.
  2. Diseñar cómo se calibra la confianza en las interfaces con IA, sin depender de señales visuales.

  La IA en el proceso de diseño es lo más relevante por adopción, pero todavía no por impacto medido.

### 14.5 Limitaciones
- Todo se leyó por resúmenes: varios tamaños de efecto y tamaños de muestra quedaron sin ver, empezando por los de F-520.
- La pista social no pudo medir la validación en Reddit, X ni LinkedIn.
- Las cifras de negocio de las empresas privadas son órdenes de magnitud.
- La evidencia de service design sigue siendo la más delgada.

## 15. 🔁 Iteración 7 (2026-10-12) — ¿qué tendencia de diseño tiene efecto medido en conversión o retención?
*Origen: el Criterio de Mu propuso acotar la pregunta sobre qué priorizar en diseño y leer a fondo el metaanálisis de personalización que el cerebro ya tenía (F-519). Corrida de `/trinidad` con tres pistas en paralelo. Todo se leyó por resúmenes y fichas de revista: el entorno no abre páginas web. Fuentes F-910 a F-935.*

**En pocas palabras.** Muy pocas prácticas de diseño tienen efecto medido sobre conversión o retención real. Las más sólidas son tres: la opción que viene por defecto, la velocidad de la página y los rankings o recomendaciones personalizados. Casi todo lo demás mide intención declarada, viene de proveedores o no se replicó con muestras grandes. Además, los efectos de una prueba corta no predicen bien lo que pasa a largo plazo, que es justo lo que importa para la retención.

### 15.1 🔬 Pista empírica — qué tiene efecto medido
1. **La opción por defecto es la palanca más fuerte, pero su cifra está inflada.** Un metaanálisis de 58 estudios y más de 73.000 personas encontró un efecto grande sobre la elección (F-910): d de 0,68 (IC 95% 0,53 a 0,83), unos 27 puntos de diferencia en la elección cuando el resultado es sí o no. Pero varía muchísimo entre estudios (I² 98%) y dos de los 58 encontraron el efecto contrario. Rinde más en decisiones de consumo y cuando la opción por defecto se lee como una recomendación o como algo que ya es de la persona; rinde menos en decisiones ambientales, y hacer la opción más fácil no explicó la diferencia (lectura completa del 2026-12-28). Sin embargo, muchos estudios son de laboratorio, y en los programas reales los nudges rinden cerca de un cuarto de lo que reportan los artículos académicos (F-21). Conviene esperar un efecto real, pero mucho menor.
2. **La velocidad de carga mueve ventas, y el paso de pago es el más sensible.** Un estudio con datos de transacciones de un minorista en línea mostró que las demoras reducen las ventas, con más fuerza en el pago (F-914). Es un estudio observacional con un método casi experimental. La cifra que circula ("10% más lento, 4,2% menos ventas") no se verificó en el artículo.
3. **Personalizar el orden de los productos funciona; personalizar el mensaje según la personalidad, no.** Un experimento aleatorizado con un minorista encontró más búsqueda y más compras con rankings personalizados que con el de más vendidos (F-915). En cambio, un metaanálisis de 41 estudios halló que adaptar mensajes a la personalidad tiene un efecto sobre la conducta casi nulo (F-911).
4. **La prueba social ayuda solo cuando hay suficientes reseñas.** En un experimento de campo, mostrar comentarios de clientes subió la conversión cuando había muchos y la bajó cuando había pocos (F-913). Mostrar prueba social sin volumen puede restar.
5. **La escasez y la gamificación suben la intención, no necesariamente la conducta.** Un metaanálisis de 131 estudios encontró que las señales de escasez aumentan la intención de compra (F-912). La gamificación en educación tiene un efecto pequeño sobre la conducta, y se vuelve inestable en los estudios más rigurosos (F-916).

**Lectura a fondo del metaanálisis de personalización (F-519).** Yeo, Chu y Li revisaron 53 experimentos con casi 12.000 personas y lo publicaron en el *Journal of Advertising Research* en 2025. Encontraron que la publicidad personalizada persuade más que la genérica, aunque con un efecto pequeño. El efecto pasa por la relevancia percibida: el anuncio parece más pertinente. La sensación de intrusión, en cambio, no tuvo un efecto detectable. Lo decisivo para esta pregunta es que el estudio mide actitudes e intenciones, no clics ni compras observadas. Por eso no prueba un efecto sobre conversión ni retención. La ficha del registro dice que la ruta por intrusión es "menor"; en realidad no fue significativa, y la ficha omite las intenciones y la magnitud. La ficha se corrigió el mismo día con autorización del usuario.

**Contraevidencia que importa.**
- Solo una de cada ocho pruebas A/B gana en su métrica principal, según 127.000 experimentos de Optimizely (F-922).
- Cerca de tres de cada cuatro experimentadores detienen la prueba en cuanto ven un resultado favorable, lo que infla los aciertos (F-918).
- Unas pocas ideas excepcionales generan casi toda la ganancia (F-917). Sumar muchos pequeños lifts no da lo que promete.
- El famoso "+55% de clics por redondear botones" se probó con muestras dos mil veces mayores: el efecto fue unas cien veces menor y compatible con cero (F-919).
- En Google, las pruebas cortas no predijeron el efecto a largo plazo cuando los usuarios aprendían a ignorar algo (F-934). Kohavi y colegas resumen: mover clics es fácil, reducir el abandono es difícil (F-933, F-923).

**Vacíos.** No apareció ningún estudio revisado por pares sobre simplificar formularios o el checkout, sobre el onboarding ni sobre el efecto de las rachas en la retención.

### 15.2 📱 Pista social — qué se repite
- 🔥 **"El 70% abandona el carrito"** es la cifra más repetida. Baymard la compila de 50 estudios, pero advierte que buena parte es navegación normal, no pérdida por mal diseño (F-920).
- 🔥 **"La personalización da 40% más ingresos"** circula en dos versiones. La original de McKinsey compara empresas que crecen rápido con las lentas; no mide un efecto causal (F-921).
- 🔥 **"El chat con IA multiplica por cuatro la conversión"** compara a quienes eligieron usar el chat con quienes no. Esa diferencia refleja sobre todo la intención previa de comprar (F-924). El tráfico que llega desde ChatGPT convierte algo más, pero con pocas sesiones y atribución dudosa (F-925).
- 🌡️ **El escepticismo sobre los A/B** gana terreno entre los propios practicantes: la mayoría de las pruebas no gana y muchas victorias publicadas no se repiten (F-922, F-923).
- 💬 **Patrones oscuros en la cancelación.** Una encuesta con escenarios mostró menos confianza y usabilidad declaradas (F-926). Nadie midió si retienen o espantan clientes en la realidad.
- 🌡️ **Duolingo y sus rachas** es el caso más admirado. Lo cuentan sus propios ejecutivos, con interés en el relato (F-927).

### 15.3 📈 Pista de negocio — qué resultados publican las empresas
- **Duolingo es el mejor caso público, pero no aísla el diseño.** Sus usuarios activos diarios crecieron 30% en 2025, y la empresa lo atribuye sobre todo a mejor retención (F-928, documento ante la SEC sin auditoría de esa métrica). Que la mayoría de sus usuarios tenga una racha larga es correlación: los leales acumulan racha (F-929). Su prueba interna más citada, separar la meta diaria de la racha, subió más de 40% la cantidad de usuarios con rachas de una semana (F-930, blog de la empresa). El crecimiento se frenó tras su anuncio de "primero la IA", sin datos que separen las causas (F-931).
- **Netflix estima que sus recomendaciones valen unos US$1.000 millones al año**, sobre todo porque reducen las cancelaciones. Las recomendaciones personalizadas se eligen tres a cuatro veces más que la lista de populares. Es una estimación de la propia empresa (F-935).
- **Booking.com corre más de mil experimentos a la vez**, pero no publica cuánto le suman (F-932).
- Las cifras más espectaculares (el "un clic" de Amazon, el +50% de Shop Pay) no tienen autor ni método. Los casos con nombre muestran efectos diez a cuarenta veces menores.

### 15.4 ⚖️ Síntesis
- **Convergencia.** Las tres pistas coinciden: los efectos reales de diseño sobre conversión son pequeños, dependen del contexto y se inflan al publicarse. Las prácticas con efecto medido sobre conducta real son pocas: la opción por defecto, la velocidad, los rankings personalizados y la prueba social con volumen suficiente.
- **Divergencia.** Lo que más se repite (checkout corto, personalización "+40%", chat con IA "x4") es justo lo que tiene menos evidencia causal. Esta brecha entre ruido y prueba es la misma de la iteración 6 (§14.4).
- **Respuesta prudente: qué priorizar.**
  1. Diseñar la estructura de la decisión: qué viene por defecto y dónde está la fricción.
  2. Cuidar la velocidad, sobre todo en el paso de pago.
  3. Personalizar el orden y las recomendaciones, no el tono del mensaje.

  Y medir la retención con pruebas largas o con grupos de control que se mantengan, no con lifts de una semana.
- **Para Rimac.** Ninguna de estas fuentes es de seguros. Las de mayor transferencia son la de opciones por defecto y la de velocidad; la de rachas y gamificación es la de menor transferencia, porque un seguro no se usa todos los días.

### 15.5 Limitaciones
- No se leyó ningún texto completo. Faltan los tamaños de efecto de varios estudios (rankings, prueba social, escasez y velocidad).
- La pista social no pudo medir Reddit ni LinkedIn.
- Las cifras de Duolingo y Netflix las reporta la propia empresa.
- Ninguna fuente estudia seguros ni Perú.

## 18. 🔁 Actualización 2026-12-28 — qué cambios de diseño digital subieron la conversión o la retención en experimentos
*Origen: una pregunta a Mu ("¿qué cambios de diseño digital han demostrado subir la conversión o la retención?") quedó con respaldo parcial porque ninguna fuente citada lo estudiaba de forma directa. Corrida de `/trinidad` en modo Mu, autorizada en la cola. Foco: experimentos controlados con efecto medido en conversión o retención, en seguros, finanzas o servicios, y algo de Perú o Latinoamérica. Completa los vacíos de la iteración 7 (§15). Todo se leyó por resúmenes oficiales; varios sitios (INFORMS, SERNAC, el gobierno australiano) no abrieron desde este entorno. Fuentes F-1556 a F-1566.*

**En pocas palabras.** Ya hay experimentos de campo que miden compras y permanencia reales, no solo intención. Tres sirven directo para seguros y finanzas. En una aseguradora, alinear el anuncio con la página de producto subió la compra de 1,51% a 2,05% (F-1556). Los recordatorios bien diseñados sostienen el ahorro en Colombia y en bancos de Perú y Bolivia (F-1562, F-1563). Y en Perú, destacar las rachas subió el uso de una plataforma digital en un ensayo con 60.000 escolares (F-1558). La advertencia más fuerte es de retención: la renovación automática, que parece retener, hizo perder suscriptores (F-1557).

### 18.1 🔬 Pista empírica — experimentos con conducta real
1. **Seguros: el anuncio y la página de producto deben contar la misma historia.** Una aseguradora de salud china probó al azar, con 777.412 clics desde Douyin, dos páginas de producto: una con datos y otra con la experiencia de un cliente. La compra subió de 1,51% a 2,05% solo cuando el anuncio era narrativo y la página mostraba esa experiencia; ninguna pieza funcionó sola. Más del 80% del efecto pasa por más tiempo de atención en la página (F-1556, A). Es el experimento más cercano a la pregunta: seguro, conversión real, venta digital regulada.
2. **Retención: la renovación automática espanta clientes que la anticipan.** Un diario europeo ofreció al azar, a más de un millón de lectores, contratos que se renuevan solos o que se cancelan solos. La renovación automática bajó la contratación 35% y los suscriptores totales 23% en 20 meses (F-1557, B; la versión de 2023 decía 24% y 10% en dos años). La gente sabe que olvidará cancelar y prefiere no entrar. *Lectura completa (versión de enero de 2026):* fueron 1,39 millones de lectores en 2018; en los primeros meses la renovación automática tenía 20% a 38% más suscritos, pero la diferencia se invirtió hacia el mes 12 y el ingreso acumulado ya no difería de forma significativa al mes 16. El modelo estima que 83% a 92% de quienes tienden a la inercia la anticipa. Es un solo diario en un mercado. Coincide con el experimento sobre patrones oscuros que ya estaba en el cerebro (F-241): lo que sube la aceptación en el momento puede costar clientes después.
3. **Recordatorios: suben el ahorro y el efecto dura, también en Latinoamérica.** En Colombia, los recordatorios por SMS subieron los saldos de jóvenes 28% (mensuales) y 43% (quincenales); los mensajes de educación financiera no los movieron, y el efecto seguía ocho meses después (F-1563, B). En tres bancos, entre ellos de Perú y Bolivia, los recordatorios ayudaron a cumplir metas de ahorro; funcionaron mejor los que nombraban la meta y el incentivo, y enmarcar en ganancia o pérdida no cambió nada (F-1562, A). *Lectura completa:* con 14.167 clientes, cualquier recordatorio subió 3 puntos la probabilidad de cumplir la meta (frente a 55%) y cerca de 6% el saldo, este último con significancia marginal. En la Caja de Ica, las cartas que nombraban la meta del cliente subieron el saldo cerca de 16%; las cartas genéricas no hicieron nada, y costaban casi un dólar cada una. En Colombia (10.053 cuentas juveniles), el efecto vino de retirar menos, no de depositar más, y los recordatorios quincenales seguían notándose ocho meses después de terminar (F-1563).
4. **Rachas: el primer ensayo grande es peruano.** Con 60.000 escolares de 4.º a 6.º de primaria, destacar las rachas y enviar recordatorios personalizados subieron el uso de una plataforma de matemáticas frente a recordatorios genéricos y al control. Las rachas aumentaron cuánto usaban la plataforma quienes ya entraban; los recordatorios personalizados, cuántos entraban. Las rachas también mejoraron el puntaje en matemáticas frente al control, pero solo se midió en 1.500 de los 60.000 estudiantes y no difiere de los otros mensajes (F-1558, B; resumen, el texto completo no abrió). Cubre el vacío sobre rachas que dejó §15, aunque en educación, no en un producto pagado.
5. **Notificaciones: funcionan, con techo.** Enviar un cupón por notificación en vez de dejarlo en la app subió su canje 6,0% en un experimento de campo grande (F-1561, A). Con más de 200 campañas y dos experimentos, las notificaciones suben el uso del día y derraman hacia otros comercios, pero la exposición repetida rinde menos y puede bajar el uso (F-1560, A).
6. **Gamificación: suma, pero puede distraer.** En una app con 18.952 usuarios, puntos y niveles subieron el uso por encima de los descuentos; cuando el usuario se absorbe en el juego, ese uso se traduce menos en actividad que genera valor (F-1559, B; observacional). *Lectura completa:* lograr una recompensa de juego bajó la probabilidad de responder encuestas, que es lo que da valor al negocio; la cercanía a ganar ambas recompensas fue lo que más sumó.

**Lo que mide intención, no conducta (en seguros).**
- En Chile, una cotización de seguro de auto simplificada subió la comprensión hasta 36 puntos y la intención de cotizar otras ofertas en 4,13 puntos (F-1564, B; experimento en línea del regulador).
- En Australia, mostrar una hoja de información bajó la compra de seguros complementarios de 38% a 29% en una compra simulada (F-1565, B; 6.243 adultos, informe de marzo de 2021). *Lectura completa:* el color de la hoja no cambió nada, mostrar cuánto paga en siniestros por cada 100 dólares tampoco, y solo 44% entendió ese dato. En el seguro de crédito el efecto no fue significativo. Mejor información puede bajar la conversión de lo que la gente no necesitaba: para un regulador eso es un éxito.

**Vacío que sigue.** Tampoco esta vez apareció un experimento revisado por pares sobre simplificar formularios o el checkout. Lo que hay son casos de agencias (ver pista social).

### 18.2 📱 Pista social — qué se repite (archivo social, no respaldo)
- 🔥 **"Menos campos, más conversión."** Agencias y proveedores repiten casos como pasar de 20 a 4 campos o quitar ofertas del modal de confirmación, con alzas de dos dígitos. No publican diseño ni muestra. El mismo proveedor que los difunde reporta un caso en que simplificar bajó los registros.
- 🌡️ **La racha que agota.** En Reddit, Hacker News y blogs de UX circula que la racha de Duolingo genera ansiedad y que perderla es la salida de usuarios leales. Son relatos y entrevistas pequeñas. Tensión con el ensayo peruano: destacar rachas sube el uso, pero nadie midió qué pasa cuando se rompen.
- 💬 **Promesas de insurtech.** Proveedores hablan de alzas de 5% a 30% en conversión de cotización a póliza y de aseguradoras digitales que convierten seis veces más. Sin método ni grupo de control.

### 18.3 📈 Pista de negocio — qué publican las aseguradoras
- La pista es débil. BCG evaluó la venta digital de más de 70 aseguradoras europeas: solo cerca de 10% de los clientes compra todo el proceso en línea (F-1566, C). No publica efectos sobre conversión.
- El único resultado con método y cifra de una aseguradora es el experimento chino de §18.1 (F-1556), que estima unas 8.400 pólizas más al mes a escala de campaña. No apareció ninguna aseguradora latinoamericana que publique un experimento de diseño con su resultado.

### 18.4 ⚖️ Síntesis
- **Convergencia.** Las tres pistas coinciden en que se habla mucho de simplificar y poco se mide. Lo medido en conducta real que sí transfiere a seguros y finanzas: coherencia entre anuncio y página de producto, recordatorios con la meta del cliente, notificaciones dosificadas y señales de progreso como las rachas.
- **Divergencia.** Lo que el negocio cree que retiene (renovación automática, insistencia) puede bajar la retención cuando el cliente lo anticipa (F-1557). Y una mejor divulgación baja la venta de productos que no se necesitaban (F-1565): conversión no es siempre la métrica correcta.
- **Respuesta prudente.** Para subir la conversión en seguros: alinear el mensaje del anuncio con la página, con historias de clientes y no solo datos, y probarlo con grupo de control. Para la retención: recordatorios que nombren la meta, sin abusar de la frecuencia, y cancelación sin trampas, porque la inercia forzada se paga en la entrada.
- **Para Perú.** Hay dos piezas locales: el ensayo de rachas (escolares, no clientes) y los recordatorios de ahorro en bancos de la región. Ninguna es de seguros.

### 18.5 Límites
- Todo se leyó por resúmenes oficiales o extractos; ningún texto completo. Las cifras de Chile y Australia vienen de comunicados o extractos, no del informe abierto.
- Tres fuentes clave son documentos de trabajo (F-1557, F-1558, F-1563). Para F-1562, el registro de autores en OpenAlex no coincide con el de la revista.
- El experimento de seguros es de China y de salud; su transferencia a Perú es una hipótesis.
- Los efectos son de un solo experimento cada uno; ninguno está replicado.

## 🐺 Aportes de El Lobo

> Hallazgos que la rutina diaria de El Lobo agregó al leer una fuente. Cada línea dice el rigor y cómo se leyó; no reemplaza el análisis del nodo. Registro: `research/lobo/aportes_mu.md`.

- **2026-12-25 · F-1527 (A) · leído en resumen oficial:** En un estudio con 24 personas, una interfaz que la persona y un agente de IA construyen juntos durante la tarea mejoró la eficiencia y la usabilidad frente a una línea base: ya hay evidencia de desempeño, no solo de preferencia, aunque el resumen no prueba uso repetido.
- **2026-12-25 · F-1528 (B) · leído en resumen oficial:** Generar controles gráficos dentro de un chat redujo el tiempo de tarea, el esfuerzo y la demanda mental frente a un chat de solo texto, sobre todo cuando hay varias preguntas de aclaración; no se comparó con una pantalla diseñada por personas.

## Conexiones

- [[rentabilidad-modelos-seguros|Modelos de seguros rentables: qué está medido]] — qué modelos de seguros son rentables y con qué evidencia (telemática, paramétricos, reaseguro), rescatado del registro de fuentes el 2026-10-25.
- [[tendencias-diseno-innovacion|Diseño: mapa de dominios y dónde quedó cada sección]] — índice y criterio común del diseño.
- [[valor-diseno-innovacion-negocio|Diseño e innovación en el negocio: qué efecto está medido y qué cifras no se sostienen]] — recibió las confrontaciones del ROI del diseño y de la auditoría hispanohablante (§11.5, §11.9, §13.9).
- [[ia-trabajo-diseno|La IA y el trabajo del diseño: qué pasa con el empleo, la productividad y el gremio]] — recibió las confrontaciones de productividad con IA y del gremio (§10.3, §10.4, §11.2, §11.3, §11.6, §11.7, §13.3).
- [[interfaces-decision-usuario|Interfaces e IA: qué ayuda al usuario a decidir mejor y qué solo le gusta]] — recibió las confrontaciones de generative UI y fluidez (§10.1, §11.1, §11.4, §13.4); el recorrido en órbitas (§13.10, H36) continúa allí.
- [[mercado-diseno-innovacion|Empresas de diseño e innovación: quién crece, quién cierra y qué publica]] — recibió Figma, Lovable, consultoras e insurtech (§10.5, §11.8, §13.1, §13.2, §13.5, §13.6, §13.8).
- [[conducta-humano-ia|Conducta humano-IA: cómo la IA cambia lo que la gente decide, cree y deja de pensar]] — la iteración 5 cruza sus hallazgos de confianza y adulación de la IA.
- [[proyecto-back-to-basics-ffvv-vida|Proyecto Back to Basics — FFVV Vida Individual (RIMAC): conocimiento construido]] — la iteración 5 corrige cifras que ese proyecto usaba para su piloto.
- [[diseno-servicios-politicas-salud|Diseño de servicios, políticas públicas y salud: qué impacto está medido]] — el recorrido del cliente (§13.10) continúa en el dominio de servicios.
- [[palancas-captura-valor-seguros|Palancas de captura de valor en una aseguradora]] — ese nodo usa esta evidencia para estimar cuánto valor mueve cada palanca y cómo medirlo
