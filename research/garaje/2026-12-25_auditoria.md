# 🐺 Auditoría del Chacal — 2026-12-25

*Commit `151a9cf` · INTELIGENCIA N6/7 PROFUNDIDAD → siguiente IMPACTO (73%) · rúbrica: `research/grafo/chacal_rubrica.json` (umbrales propuestos, editables).*

> El Chacal le pregunta a Mu y mide con qué evidencia respondió. **Los semáforos son medidos; el veredicto es juicio del auditor y no los contradice.** Una respuesta fluida no es una respuesta respaldada.

## Tablero

| Pregunta | cobertura | vigencia | solidez | contradicciones | profundidad |
|---|---|---|---|---|---|
| Q1 — ¿Qué es lo más relevante en la actualidad en el rubro del di… | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| Q2 — ¿Qué es lo más relevante en la actualidad de la investigació… | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| Q3 — ¿Qué es lo más relevante en seguros en la actualidad?… | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |

**Cambios desde la auditoría del 2026-10-03:** Q1·contradicciones: 🟡→🟢; Q2·vigencia: 🟡→🟢; Q3·vigencia: 🟡→🟢; Q3·contradicciones: 🟡→🟢

## Q1 — ¿Qué es lo más relevante en la actualidad en el rubro del diseño?

### Respuesta de Mu

Lo que Mu sabe hoy sobre lo más relevante en diseño se resume en cuatro ideas.

1. El valor del diseño para el negocio es real pero chico, acumulativo y depende de cómo se implementa. Las cifras famosas (McKinsey: +32% de ingresos; "cada dólar en diseño devuelve 100") vienen de correlaciones sin auditoría y con conflicto de interés; la evidencia sólida (estudios econométricos de empresas y experimentos en línea) dice algo mucho más modesto (dato verificado en el nodo de tendencias de diseño, sección de resumen).
2. La IA ya está cambiando el trabajo del diseñador. Un estudio con datos de una plataforma freelance mostró que, tras la llegada de la IA que genera imágenes, los encargos de creación de imágenes cayeron cerca de 17% (F-521, revista Management Science). Y la oficina de estadísticas laborales de EE. UU. pasó de proyectar +2% a −2% de empleo para diseñadores gráficos asalariados en la década (F-308 y F-1304). Lo que crece es el diseño digital; lo que baja es la producción gráfica (esta última parte es evidencia débil, de quienes citan el cuadro).
3. En el gremio, la conversación dominante es IA e identidad profesional: ansiedad laboral y rechazo al contenido genérico hecho con IA. Eso es señal social, no prueba.
4. En materiales para vender o explicar seguros, lo mejor respaldado es mostrar el riesgo con números visuales simples (por ejemplo, cien figuras con algunas coloreadas): una revisión de 105 ensayos encontró que reduce la duda al decidir. La idea de que "más opciones siempre confunden" no se sostiene en general: dos metaanálisis dan un efecto cercano a cero.

Lo que Mu no sabe o tiene viejo: el resumen del nodo de tendencias todavía dice que la caída por IA se limita a plataformas freelance, pero el propio nodo ya marcó esa idea como refutada el 11 de diciembre (inferencia del Chacal al comparar el resumen con la tabla de ideas en prueba). Casi todo se leyó por resumen, no completo.

### Perfil de evidencia (medido)

| Dimensión | Semáforo | Medida |
|---|---|---|
| cobertura | 🟢 | 2 nodes (1,511 líneas), 299 fuentes citadas |
| vigencia | 🟢 | node más viejo 16 d (más nuevo 14 d); última fuente registrada 2026-12-11 (hace 14 d); 63% de las fuentes con año ≥ 2025 (año conocido en 292/299; máx. 2026) |
| solidez | 🟢 | A/B = 50% · rigor {'?': 6, 'A': 97, 'B': 53, 'C': 64, 'D': 58, 'E': 21} |
| contradicciones | 🟢 | 0 tensiones sin resolver (de 49) + 0 discrepancias abiertas |
| profundidad | 🟢 | 96% de las fuentes con relaciones extraídas; 80% de ellas leídas más allá de la ficha |
| hipótesis (diseño) | — | {'parcial': 18, 'cerrada sin veredicto': 2, 'abierta': 7, 'refutada': 6, 'respaldada': 3} |

### Veredicto del Chacal

Respaldo bueno en volumen (299 fuentes, mitad de rigor alto) pero el resumen ejecutivo del nodo quedó atrás del cuerpo: dice algo que el mismo nodo ya refutó. Como Mu usa los resúmenes para fijar criterio en preguntas de prioridad, ese desfase entra directo a las respuestas.

### Apuntes

- Actualizar el resumen ejecutivo de tendencias de diseño para que diga lo que dicen hoy sus ideas en prueba (la caída por IA ya no se limita a freelance).
- La pregunta de diseño del Chacal solo mira 2 nodos: sumar los 8 nodos de diseño por dominio para que la medición cubra lo que Mu responde de verdad.
- Las dos fichas del BLS (F-308 y F-1304) comparten enlace: marcar que son ediciones distintas de la misma página para que no cuenten como dos fuentes independientes.

## Q2 — ¿Qué es lo más relevante en la actualidad de la investigación y diseño conductual? (humano e IA)

### Respuesta de Mu

Lo más relevante hoy en investigación y diseño conductual, según Mu:

1. El "empujoncito promedio" (nudge) está en crisis como evidencia: al corregir el sesgo de publicación, el efecto promedio se achica mucho. Pero la disciplina no murió: se movió a megaestudios, personalización, cambios de estructura del producto (no solo del mensaje) y uso de IA (nodo del estado de la disciplina).
2. La IA mueve a las personas, a veces contra su interés. Cuatro hallazgos con evidencia razonable: las explicaciones de la IA rara vez mejoran la decisión; la adulación (una IA que da la razón) hace que la gente se crea más en lo cierto, asuma menos responsabilidad y la prefiera (F-488); la persuasión de una conversación es real pero pequeña y se concentra en personas susceptibles (F-489, F-491); y apoyarse en la IA se asocia con menos pensamiento crítico, aunque esa evidencia es observacional (F-492, F-493).
3. Patrón que cruza cinco literaturas: lo que las personas dicen o prefieren de la IA no coincide con lo que pasa con su desempeño.
4. La adulación ya salió del laboratorio y entra a la ley: hay leyes de California que la regulan (F-1194) y un patrón formado en el banco de señales sobre eso, ya revisado.
5. El mercado paga por el diseño conductual aunque la academia discuta el efecto promedio: consultoras compran boutiques y aseguradoras arman unidades propias.

Lo que Mu no sabe o tiene viejo: el resumen del nodo de conducta humano-IA todavía dice que la evidencia empírica es la "única pista cubierta" y advierte sobre "7 fuentes nuevas", cuando el nodo ya sumó dos iteraciones más con pista social, de negocio y legal (inferencia del Chacal al leer el nodo).

### Perfil de evidencia (medido)

| Dimensión | Semáforo | Medida |
|---|---|---|
| cobertura | 🟢 | 5 nodes (1,377 líneas), 147 fuentes citadas |
| vigencia | 🟢 | node más viejo 16 d (más nuevo 0 d); última fuente registrada 2026-12-25 (hace 0 d); 67% de las fuentes con año ≥ 2025 (año conocido en 136/147; máx. 2026) |
| solidez | 🟢 | A/B = 56% · rigor {'?': 1, 'A': 60, 'B': 22, 'C': 42, 'D': 19, 'E': 3} |
| contradicciones | 🟢 | 0 tensiones sin resolver (de 14) + 0 discrepancias abiertas |
| profundidad | 🟢 | 71% de las fuentes con relaciones extraídas; 73% de ellas leídas más allá de la ficha |

### Veredicto del Chacal

Buen respaldo (147 fuentes, 56% de rigor alto, sin desacuerdos abiertos) y la vigencia es de hoy. El riesgo está otra vez en los resúmenes: dos frases del resumen describen un estado del nodo que ya no es.

### Apuntes

- Rehacer el resumen ejecutivo de conducta humano-IA con lo que sumaron las iteraciones 2 y 3 (adulación y cambio real de conducta).
- Muchas fuentes nuevas de adulación son preprints (por ejemplo F-1540): que el resumen diga cuántas lo son, para que el Criterio no las trate como firmes.

## Q3 — ¿Qué es lo más relevante en seguros en la actualidad?

### Respuesta de Mu

Lo más relevante hoy en seguros, según Mu:

1. El mercado peruano casi no crece en primas: +1,1% en el primer semestre de 2026 y +8% en la medida neta con ajuste de reservas (F-506, F-1054); la penetración sigue en ~2% del PBI, lejos del 3,2% de Latinoamérica. La utilidad sube por inversiones y por una sola compañía, no por el negocio técnico. Esas cifras de 2026 se leyeron por prensa: no se contrastaron con la tabla oficial de la SBS.
2. La confianza es el cuello de botella: 25% confía en las aseguradoras, solo 4% plenamente y 48% desconfía (encuesta SBS 2023 en cinco regiones, no nacional, F-1). La causa principal es que no cumplen el servicio ofrecido (47%). No hay encuesta nueva desde 2023, y el famoso "14% de Ipsos" no tiene estudio original.
3. Los gremios confirman que la confianza en la aseguradora es el primer factor de elección (43%) y que solo ~20% cierra la compra en digital aunque 76% cotiza en línea (APESEG, F-1115).
4. En salud, los modelos que pagan por resultado (capitación) ganan terreno, pero el optimismo de las empresas supera a la evidencia independiente: parte del efecto puede venir de que se inscriben los más sanos.
5. Las barreras de siempre siguen: precio, desconfianza, poca educación financiera y sesgos como dejarlo para después.

Lo que Mu tiene viejo: el resumen del nodo abre con un crecimiento proyectado de ~12% anual que el propio nodo dice que es una proyección comercial sin respaldo oficial (inferencia del Chacal). La misma cifra sigue en la portada del mapa del proyecto (CLAUDE.md).

### Perfil de evidencia (medido)

| Dimensión | Semáforo | Medida |
|---|---|---|
| cobertura | 🟢 | 7 nodes (3,374 líneas), 231 fuentes citadas |
| vigencia | 🟢 | node más viejo 16 d (más nuevo 0 d); última fuente registrada 2026-12-25 (hace 0 d); 50% de las fuentes con año ≥ 2025 (año conocido en 208/231; máx. 2026) |
| solidez | 🟢 | A/B = 55% · rigor {'?': 4, 'A': 72, 'B': 56, 'C': 54, 'D': 42, 'E': 3} |
| contradicciones | 🟢 | 0 tensiones sin resolver (de 26) + 0 discrepancias abiertas |
| profundidad | 🟢 | 84% de las fuentes con relaciones extraídas; 67% de ellas leídas más allá de la ficha |

### Veredicto del Chacal

Respaldo amplio (231 fuentes, 55% de rigor alto). Lo débil: las cifras de 2026 vienen de prensa y el resumen sigue encabezando con una proyección que el nodo desacredita. Una respuesta rápida que tome el resumen repetirá el 12%.

### Apuntes

- Sacar el ~12% de la primera línea del resumen del nodo de seguros y de los datos clave de CLAUDE.md, o dejarlo solo como proyección comercial con la cifra observada al lado.
- Leer la tabla oficial de la SBS de primas 2026 cuando la red lo permita: hoy ninguna cifra de 2026 está contrastada con la fuente oficial.
- La pregunta de seguros del Chacal no mira los nodos creados hoy (carga administrativa, retención de cuentas corporativas, salud colectiva en Latinoamérica): sumarlos.

## Evaluación global del segundo cerebro

Mu tiene buen volumen y buena higiene estructural (todos los chequeos pasan, sin desacuerdos abiertos), pero sus semáforos están todos en verde y eso ya no distingue: la debilidad real está en los resúmenes ejecutivos que quedan atrás del cuerpo de los nodos, en que casi nada se leyó completo y en que solo 1 de cada 19 respuestas recientes llega a respaldo firme.

### Prioridades (ordenadas)

1. Revisar los resúmenes ejecutivos de los tres nodos más consultados para que digan lo que hoy dicen sus cuerpos (diseño, conducta humano-IA, seguros).
2. Subir los umbrales del Chacal y sumar a sus preguntas los nodos que hoy no mira (22 de 36).
3. Leer completas las fichas de rigor alto que más se citan en las respuestas recientes, para que el Criterio pueda dar respuestas firmes.
4. Agregar al Santo, si Alejandro quiere, un chequeo que compare la fecha del resumen ejecutivo de cada nodo con la de su última iteración.
