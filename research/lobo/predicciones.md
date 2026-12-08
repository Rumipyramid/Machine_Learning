# 🎯 Predicciones de El Lobo

> Una tesis que no arriesga nada no se puede calificar. Aquí El Lobo apuesta: cada predicción tiene fecha de
> vencimiento, probabilidad y una forma concreta de verificarla. Al vencer se resuelve con la fuente que dice la
> columna «Cómo se verifica», y queda como `acertó`, `falló` o `anulada` (si el dato no existe o la pregunta quedó
> mal planteada; se explica por qué). `python research/lobo/lobo.py estado` avisa cuáles vencieron y calcula la
> **calibración** (puntaje de Brier: 0 es perfecto, 0,25 es lo que da tirar una moneda).
>
> **Reglas:** una predicción no se edita después de escrita; si cambia la opinión, se escribe una nueva y la vieja
> se resuelve igual. Probabilidad entre 10% y 90%: decir 95% de algo que se puede verificar en un año casi siempre
> es exceso de confianza. Cada reto que cambie una tesis debería dejar al menos una predicción. Iniciado el 2026-12-05.

| ID | Fecha | Predicción | Prob. | Vence | Cómo se verifica | Tesis | Estado | Resultado |
|---|---|---|---|---|---|---|---|---|
| P1 | 2026-12-05 | Las tarifas de reaseguro de catástrofe de propiedad bajan en las renovaciones del 1-1-2027 (promedio global, según los informes de corredores de enero) | 80% | 2027-01-31 | Informes de renovación de Guy Carpenter, Gallagher Re o Howden de enero de 2027 | 11 | abierta | |
| P2 | 2026-12-05 | Las primas netas del sistema asegurador peruano crecen menos de 5% nominal en 2026 (cierre de diciembre frente a diciembre de 2025), lejos del 8%-9% que esperaba Moody's Local | 60% | 2027-03-31 | Boletín estadístico de seguros de la SBS a diciembre de 2026 | 11, 26 | abierta | |
| P3 | 2026-12-05 | En 2026, el resultado de inversiones del sistema asegurador peruano supera a su resultado técnico (la utilidad viene más de invertir que de suscribir) | 65% | 2027-03-31 | Estado de resultados agregado del sistema en la SBS a diciembre de 2026 | 25, 26 | abierta | |
| P4 | 2026-12-05 | INDECOPI publica al menos una sanción nueva (primera instancia o firme) a una aseguradora por contacto comercial sin consentimiento | 55% | 2027-06-30 | Resoluciones de INDECOPI y prensa económica peruana | 8 | abierta | |
| P5 | 2026-12-05 | Ninguna aseguradora en el Perú vende directo al hogar un seguro indexado o paramétrico contra El Niño con más de 10.000 pólizas; si hay cobertura indexada, llega por un tercero (microfinanciera, banco, Estado o gremio) | 75% | 2027-06-30 | Notas de prensa de las aseguradoras, SBS (registro de productos) y prensa | 26 | abierta | |
| P6 | 2026-12-05 | No entra al ledger un estudio arbitrado que muestre que una muestra sintética hecha con modelos de lenguaje estima el tamaño (no solo la dirección) de un efecto conductual con error menor a la mitad del efecto real, en varias pruebas distintas | 70% | 2027-06-30 | Ledger `research/fuentes/codice.md` y búsqueda en revistas arbitradas | 27 | abierta | |
| P7 | 2026-12-05 | No se publica una prueba causal (experimento o cuasiexperimento con grupo de comparación) de gamificación o programa de lealtad en retail del Perú | 80% | 2027-12-31 | Ledger y búsqueda dirigida (revistas, SSRN, informes de retailers peruanos) | 28 | abierta | |
| P8 | 2026-12-05 | El MINSA o EsSalud publican una evaluación con grupo de comparación de un servicio de telesalud o teletriaje | 25% | 2027-12-31 | Portales del MINSA y EsSalud, Revista Peruana de Medicina Experimental y Salud Pública | 9, 10 | abierta | |
| P9 | 2026-12-06 | No entra al ledger un estudio arbitrado de elección de seguros (salud, vida o daños) con más de 1.000 personas que muestre que reducir solo el número de opciones, sin cambiar cómo se presentan, sube la contratación o la calidad de la elección más que una mejora de presentación (ayuda visual, comparador o recomendación) probada en el mismo estudio | 75% | 2027-12-31 | Ledger `research/fuentes/codice.md` y búsqueda dirigida (Health Affairs, JHE, AER, QJE, Journal of Risk and Insurance) | 12 | abierta | |
| P10 | 2026-12-07 | No entra al ledger un experimento arbitrado (de campo o con datos reales) que muestre que pedir datos en pasos progresivos sube la cantidad de datos declarados **y** mantiene o mejora su veracidad, medida contra un registro verificable | 75% | 2027-12-31 | Ledger `research/fuentes/codice.md` y búsqueda dirigida (IJEC, Journal of Cybersecurity, MIS Quarterly, Journal of Marketing Research) | 13 | abierta | |
| P11 | 2026-12-08 | No entra al ledger un experimento arbitrado de campo (más de 1.000 personas) en el que una divulgación genérica (explicar el producto, glosario o tasa destacada, sin cálculo personalizado) cambie la contratación, renovación o cambio de producto financiero o de seguros en más de 3 puntos porcentuales frente al control | 70% | 2027-12-31 | Ledger `research/fuentes/codice.md` y búsqueda dirigida (QJE, JF, AEJ Policy, JFE, Journal of Risk and Insurance) | 1 | abierta | |
