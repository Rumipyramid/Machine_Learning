# 📱 Registro social de Mu

> Qué se dice de un tema en redes, foros y prensa: lo que trae la pista social de Trinidad.
> Iniciado el 2026-12-09, a pedido del usuario, al hacer de Trinidad una función de Mu.
> Se escribe con `python research/grafo/registro_social.py agregar` y se revisa con `… check`.

**Por qué va aparte del registro de fuentes (`codice.md`).** Una señal social mide otra cosa que un estudio: cuánto
circula una idea y si la gente la confirma o la desmiente, no si es cierta. Si se mezclan, la conversación en redes
parece evidencia y la solidez del cerebro se diluye. Por eso:

- Las fuentes académicas y de negocio de Trinidad van al registro de fuentes (`F-n`), como siempre.
- Las señales sociales van aquí (`S-n`), con su propia escala.
- **Una señal social nunca cuenta como respaldo** en el Criterio de Mu. Sirve para saber qué cree o teme la gente, no
  para afirmar que algo es verdad.

## Escala de instalación (la de `/gossip`)

| Nivel | Qué significa |
|---|---|
| 🔥 Instalado | 10 o más fuentes independientes en menos de 7 días; los comentarios en su mayoría confirman |
| 🌡️ Circulando | Varias fuentes, con desmentidos o dudas activas |
| 💬 Rumor aislado | 1 o 2 fuentes o un solo hilo, sin corroboración independiente |
| 🧊 Sin tracción | Una sola mención, sin eco |

**Validación:** si los comentarios de personas reales confirman, desmienten o se dividen (mixta); `sin datos` si no se
pudo ver la reacción.

## Señales

| ID | Tema | Capturado | Plataformas | Qué se dice | Instalación | Validación | Tono | Enlaces | Origen | Nodo |
|---|---|---|---|---|---|---|---|---|---|---|
| S-1 | Telemedicina y médico a domicilio: quejas de usuarios | 2026-12-09 | Trustpilot, App Store, Capterra | Las quejas recurrentes de plataformas de telemedicina son esperas mayores a las anunciadas, derivación a atención presencial que rompe la promesa, cobros mal aplicados y consultas apuradas; también hay reseñas positivas por rapidez. | 🌡️ Circulando | mixta | frustración operativa más que rechazo al canal | https://www.trustpilot.com/review/www.mdlive.com · https://uk.trustpilot.com/review/livehealthonline.com · https://www.capterra.com/p/190055/Teladoc/reviews/ | /trinidad 2026-12-09 (captura de valor Q1 2027) | research/_nodes/palancas-captura-valor-seguros.md |
| S-2 | Renovación de beneficios corporativos: el servicio pesa más que la prima | 2026-12-09 | blogs de corredores y prensa especializada de beneficios | Corredores y proveedores repiten que las cuentas se pierden por servicio lento, mala experiencia de siniestros y poca comunicación durante el año, no solo por precio; citan retención promedio de clientes ~84%. | 💬 Rumor aislado | sin datos | interesado (lo dicen quienes venden servicios a corredores) | https://brokerblog.wordandbrown.com/sales-marketing-tips/broker-client-retention-renewal-guide · https://www.healthjoy.com/resources/the-renewal-reckoning-how-brokers-can-win-in-a-volatile-market | /trinidad 2026-12-09 (captura de valor Q1 2027) | research/_nodes/palancas-captura-valor-seguros.md |
| S-3 | Cifra de 1,8 horas al día buscando información | 2026-12-09 | blogs de software de conocimiento | La cifra atribuida a McKinsey se repite en decenas de blogs de proveedores; al menos un blog de 2026 sostiene que no aparece en el informe original. | 🌡️ Circulando | mixta | comercial | https://ainora.lt/blog/hours-wasted-searching-for-information-studies · https://bloomfire.com/blog/lost-productivity/ | /trinidad 2026-12-09 (captura de valor Q1 2027) | research/_nodes/palancas-captura-valor-seguros.md |
| S-4 | Utilidad de las aseguradoras peruanas en 2026: la sostienen las inversiones, no el negocio técnico | 2026-12-11 | LinkedIn (publicaciones de analistas del sector), eco en prensa económica | Analistas del sector repiten que las aseguradoras ganan más en 2026 (+13,9% a agosto, +13,4% a setiembre), pero que el resultado lo sostienen los ingresos por inversiones y que el crecimiento se concentra en una o dos compañías, mientras varias ganan menos. | 💬 Rumor aislado | sin datos | analítico, de advertencia | https://pe.linkedin.com/in/carlos-hidalgo-castillo-32864662 · https://pe.linkedin.com/in/carolina-badajoz | /trinidad 2026-12-11 (mercado peruano al cierre de 2026) | research/_nodes/seguros-comportamiento-mundo-peru.md |
| S-5 | Rechazo de siniestros y letra chica: tema recurrente en guías de consumo y en la difusión de sanciones de Indecopi | 2026-12-11 | comparadores y blogs de consumo (Comparabien, Trámites Perú), prensa con eco en LinkedIn | Las guías de consumo más visibles sobre seguros en Perú tratan qué hacer cuando la aseguradora niega el reclamo, cuándo no cubre el seguro vehicular y cómo cobrar el SOAT; la prensa difunde sanciones de Indecopi por rechazos sin sustento (desgravamen por preexistencia, SOAT por invalidez). El mensaje que circula es que el problema aparece al reclamar, no al comprar. | 🌡️ Circulando | confirma | instructivo, con desconfianza de fondo | https://comparabien.com.pe/blog-consejos/que-hacer-si-tu-aseguradora-niega-tu-reclamo-guia-practica-peru · https://comparabien.com.pe/blog-consejos/seguro-vehicular-por-que-comprarlo-si-no-obligatorio · https://comparabien.com.pe/blog-consejos/como-cobrar-seguro-soat-por-accidente-transito | /trinidad 2026-12-11 (mercado peruano al cierre de 2026) | research/_nodes/seguros-comportamiento-mundo-peru.md |
| S-6 | EPS frente a EsSalud: complemento caro que conviene si paga el empleador | 2026-12-11 | comparadores y blogs de consumo (Trámites Perú, Comparabien, ComparaBanca) | El contenido de consumo presenta la EPS como un complemento de EsSalud, no un reemplazo, con precios de S/150 a S/400 al mes por persona, y la recomienda solo si el empleador paga parte o si se valora la rapidez de la clínica privada. | 💬 Rumor aislado | sin datos | comercial | https://tramitesperu.com/comparadores/eps-vs-essalud/ · https://comparabien.com.pe/blog-consejos/eps-vs-seguro-salud-cual-conviene-segun-tu-estilo-vida | /trinidad 2026-12-11 (mercado peruano al cierre de 2026) | research/_nodes/seguros-comportamiento-mundo-peru.md |
