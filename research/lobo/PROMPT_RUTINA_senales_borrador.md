# Borrador: El Lobo como buscador de señales

> **Borrador, no vigente.** Propuesta del 2026-12-11 para que El Lobo, además de retar sus tesis, salga a buscar
> señales nuevas cada día. No cambia nada hasta que el usuario lo apruebe; entonces estos pasos se integran en
> `PROMPT_RUTINA.md` y en `CLAUDE.md`, y se programan los comandos de `lobo.py` que nombra.

## Qué es una señal

Un hecho de los últimos 30 días que puede cambiar una decisión de negocio en seguros, salud, diseño conductual,
experiencia del cliente o IA en Perú o la región. No es un paper viejo que confirma una tesis: eso sigue siendo
lectura y reto. Cada señal dice qué pasó, quién lo dice, cuándo, qué tan sólida es y qué tesis mueve.

## Pasos nuevos (entre el paso 2 y el 3 de la rutina actual)

2 bis. **Radar del día.** `python research/lobo/lobo.py radar` da los temas y fuentes que tocan hoy, según
   `research/lobo/radar.json` (lo edita el usuario: temas, fuentes, peso y frecuencia). Busca en la web lo publicado
   en los últimos 30 días. Guarda **hasta 3 señales** con `python research/lobo/lobo.py senal`:
   - qué pasó, en una frase que se entienda sola;
   - quién lo dice y la fecha de publicación;
   - solidez: dato oficial o regulador, informe con método, prensa especializada o señal social;
   - qué tesis de `opinion_experto.md` refuerza o debilita, o "ninguna: posible tesis nueva";
   - qué cambia para el usuario, en una línea.
   La fuente con método va al ledger con el formato de `cronista`. Lo de redes y comentarios va al registro social
   (`research/fuentes/registro_social.md`) y nunca cuenta como respaldo. Si no hay nada nuevo que pase la barra,
   no se guarda nada: un día sin señales es un resultado válido.

2 ter. **La señal mueve el reto.** Si una tesis junta 2 señales en contra, `lobo.py reto` la pone primera en la
   cola, antes que la tesis más vieja.

## Paso nuevo en la revisión de los lunes

Resumen de la semana: las 3 a 5 señales más importantes, cada una con qué cambia para el usuario y qué tesis
movió. Las señales también viajan en el corpus de Mu, para que "Pregúntale a Mu" pueda responder qué hay de nuevo
sobre un tema.
