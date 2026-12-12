# Palancas de captura de valor en una aseguradora: qué evidencia hay para cada una

*Node · v1.0 · creado 2026-12-09 · actualizado 2026-12-12 (mentoría e incentivos de venta, F-1309 a F-1311) (`/trinidad`: empírica + social + negocio) · fuentes F-1206 a F-1224 y señales S-1 a S-3, más fuentes ya registradas en otros nodos.*

> **Para qué sirve.** Reúne la evidencia pública sobre cuánto valor mueven las palancas típicas de un equipo de diseño
> y experiencia en seguros: renovación de cuentas corporativas, conocimiento compartido, comunicación de cambios a la
> primera línea, autoatención, pago automático, propuestas por segmento, copilotos de IA y ecosistemas. Sirve para
> poner metas creíbles y elegir cómo medir. No trae datos internos de ninguna empresa.

## 0. Conclusión

1. **La evidencia más sólida respalda proteger la renovación, no captar clientes.** Captar cuesta más que retener
   (F-1217). Los clientes promotores renuevan unas 3,5 veces más que los detractores (F-1216, seguros generales). En
   beneficios corporativos, la primera razón que dan los empleadores para irse es el servicio lento, según la
   descripción de una encuesta de proveedor (F-1206, débil).
2. **La opción por defecto es la palanca de retención con mejor prueba causal.** Mantener inscrita por defecto a la
   gente retuvo cobertura en un mercado de salud real (F-1211). El pago por débito electrónico se asocia a menos
   caducidad, pero solo como correlación (F-1210).
3. **El costo de que la información viaje se puede medir, pero las cifras públicas son flojas.** La cifra de 1,8 horas
   al día buscando información tiene atribución disputada (F-1208, S-3). Las bases de conocimiento compartidas
   reportan grandes mejoras, pero son autorreportadas (F-1209). Conviene medir la línea base propia antes de citar
   cifras de terceros.
4. **Comunicar los cambios a la primera línea tiene respaldo teórico, no causal.** Un estudio arbitrado vincula la
   comunicación interna con la conducta orientada al cliente (F-1214, correlacional). No se encontró ningún
   experimento que mida su efecto en satisfacción o retención.
5. **Los copilotos de IA tienen la prueba más fuerte, pero fuera de seguros.** El mejor estudio midió +14% de
   productividad en soporte, con más efecto en novatos (F-580). En ventas de comercio electrónico el efecto fue de cero
   a +16% (F-1221). Para asesores de seguros solo hay estimaciones de consultora (F-1220).

## 1. 🔬 Pista empírica

| Palanca | Qué se sabe | Solidez |
|---|---|---|
| Retención por defecto | La inscripción automática retuvo cobertura en el mercado de salud de Massachusetts (F-1211). Ojo: el formato de exclusión voluntaria (opt-out) no superó al de inclusión voluntaria (opt-in) en un ensayo de monitoreo remoto de presión (F-357); la opción por defecto no funciona igual en todo | 🟢 A |
| Costo de buscar información | ~1,8 h/día (F-1208), con atribución disputada; IDC habla de ~2,5 h | 🟡 C |
| Comunicación interna a primera línea | Aumenta la identificación y la satisfacción del personal, y con ellas la conducta orientada al cliente (F-1214) | 🟢 A, correlacional |
| Copiloto de IA | +14% de productividad en soporte, mayor en novatos (F-580); RCT en escritura (F-581); la frontera irregular: mejora dentro de lo que la IA hace bien y empeora fuera (F-582); en ventas, de 0 a +16% (F-1221) | 🟢 A fuera de seguros |
| Mentoría de nuevos vendedores | La mentoría obligatoria subió 19% los ingresos diarios de los nuevos en sus dos primeros meses; la voluntaria no tuvo efecto (F-1310). Reuniones con un compañero de alto desempeño subieron las ventas más de 15%, con efecto duradero (F-1309). Call centers de ventas, no seguros | 🟢 A fuera de seguros |
| Incentivos de venta | Pasar de bonos a comisiones subió ~24% la productividad, más en los de menor desempeño (F-1311, farmacéutica). Incentivos por producción conjunta suben ventas solo mientras se pagan y casi no suman a la mentoría (F-1309) | 🟢 A fuera de seguros |
| Sobre-confianza en IA | Ver el nodo de conducta humano-IA: la explicación reduce la sobre-confianza solo en tareas difíciles (F-246) | 🟢 A |
| Lealtad y gamificación | Efecto real pero ~7 veces menor que el ingenuo; sin evidencia causal en LATAM (ver el nodo de lealtad, F-1069, F-1071) | 🟢 A |

## 2. 📱 Pista social

- **Telemedicina (S-1, 🌡️, mixta):** las quejas se concentran en esperas mayores a las anunciadas, derivaciones a
  atención presencial, cobros mal aplicados y consultas apuradas. El problema es operativo, no de rechazo al canal.
- **Renovación corporativa (S-2, 💬, sin datos):** corredores repiten que las cuentas se pierden por servicio, no solo
  por precio. Lo dicen quienes venden servicios a corredores.
- **Horas buscando información (S-3, 🌡️, mixta):** la cifra circula en blogs de proveedores con atribución dudosa.

Ninguna señal social sostiene una conclusión de las otras pistas.

## 3. 📈 Pista de negocio

| Palanca | Qué reportan | Solidez |
|---|---|---|
| Renovación y NPS | Promotores renuevan ~3,5 veces más (F-1216); en vida y salud se valoran recompensas por vida sana y ayuda para encontrar prestadores (F-1217) | 🟡 C |
| Servicio al corredor | Servicio lento es la primera causa de salida (F-1206); el costo de salud por empleado sube 8,2% en 2027 en EE. UU. (F-1207) | 🟠 D |
| Base de conocimiento | 50-60% menos tiempo de resolución, 30-50% más resolución en el primer contacto, 70% menos tiempo hasta ser competente (F-1209) | 🟡 C, autorreportado |
| Autoatención | Las directas tienen menor costo por prima (F-1212); mensajes de estado proactivos redujeron 50% las llamadas de consulta en un caso (F-1213) | 🟡 C |
| Propuesta de valor por segmento | Propuesta clara: 1,6 veces más crecimiento (F-1218); especialización por industria sube el tamaño del trato (F-1219) | 🟡 C |
| Copiloto para asesores de seguros | 30-50% de productividad estimada (F-1220) | 🟡 C, estimación |
| Ecosistemas en LATAM | Porto Seguro: salud, banco y servicios ya son ~la mitad del resultado; el seguro tradicional crece 3% (F-1222). Los intermediarios digitales pasan a modelos B2B2C (F-1224). Hay marketplaces de salud colectiva para PYME con operación en Perú (F-1223) | 🟡 C / 🟠 D |

## 4. ⚖️ Síntesis

- **Convergen:** las tres pistas apuntan a que el valor está en retener y en reducir fricción operativa, más que en
  captar. Ninguna pista tiene evidencia causal del sector seguros para la comunicación de cambios, el conocimiento
  compartido o los copilotos.
- **Divergen:** las cifras más repetidas (horas buscando información, 30-50% de productividad con IA) son las de menor
  respaldo.
- **Implicación:** para estas palancas, la captura de valor creíble viene de una **línea base propia y un grupo de
  control**, no de benchmarks. Los benchmarks sirven para fijar el orden de magnitud de la meta.

## 5. Limitaciones

- Todo se leyó por resúmenes y búsquedas; ningún informe completo se abrió.
- No hay evidencia específica de salud colectiva en Perú ni de corredores latinoamericanos.
- La autoría de F-1214 queda por completar.

## Conexiones

- [[lealtad-gamificacion-recompensas-retail|Lealtad y gamificación en retail]]
- [[conducta-humano-ia|Conducta humano-IA]]
- [[diseno-producto-digital|Diseño de producto digital]]
- [[futuro-asesores-seguros-venta-digital|Futuro de los asesores de seguros]]
- [[mecanismos-seguros-salud|Mecanismos de seguros de salud]]
- [[modelo-salud-ia-farmacias-peru|Modelo de salud con IA y farmacias]]
