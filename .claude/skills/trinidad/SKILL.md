---
name: trinidad
description: Invocar simultáneamente los tres buscadores de espectro amplio del proyecto — `seeker` (empírico/teórico), `gossiper` (social/mediático) y `marketer` (negocio/benchmarks) — sobre un mismo tema, para obtener una investigación de 360° que cubra evidencia académica, percepción social y desempeño de negocio a la vez. Activar SIEMPRE que el usuario invoque /trinidad, o pida una investigación "completa", "desde todos los ángulos", "académica + social + de negocio" sobre un tema, empresa, producto, persona o afirmación. No reemplaza a los tres skills individuales — los orquesta en paralelo y consolida sus resultados en un solo reporte, registrando todas las fuentes en el ledger de `cronista`.
---

# Trinidad — Investigación de 360°

## Propósito

Correr los tres registros de búsqueda del proyecto sobre el **mismo tema, en paralelo**,
y consolidar sus resultados en un solo reporte sin que se contaminen entre sí: evidencia
empírica no se mezcla con rumor social, y un benchmark de negocio no se confunde con
teoría. `trinidad` no reemplaza a `seeker`, `gossiper` ni `marketer` — es la orquesta que
los hace tocar juntos cuando el usuario quiere ver un tema desde los tres ángulos a la vez.

## Cuándo activarse

Activar este skill cuando el usuario:

- Invoque `/trinidad`.
- Pida una investigación "completa", "de 360°", "desde todos los ángulos", "académica +
  social + de negocio" sobre un tema, empresa, producto, persona o afirmación.
- Quiera evaluar algo (una startup, un rumor corporativo, un producto viral) cubriendo a
  la vez: qué dice la evidencia (`seeker`), qué se dice en redes/prensa (`gossiper`), y
  cómo le va en negocio (`marketer`).

Si el usuario solo quiere una de las tres pistas, usa el skill individual correspondiente
en vez de `trinidad` — no fuerces las tres cuando solo una aplica.

## Metodología

### Paso 1: Tipologizar el tema una sola vez, para las tres pistas

Antes de lanzar ninguna búsqueda, identifica en una sola pasada qué aristas tiene el tema
para cada registro:

- ¿Hay una afirmación empírica o teórica de fondo? → pista `seeker`.
- ¿Hay circulación social/mediática (rumor, controversia, percepción pública)? → pista
  `gossiper`.
- ¿Hay una dimensión de negocio (empresa, producto, métrica comercial)? → pista
  `marketer`.

No todos los temas requieren las tres por igual. Si una pista claramente no aplica (p. ej.
un tema sin ninguna empresa involucrada, sin componente de negocio), dilo explícitamente
en el reporte final y omite esa pista en vez de forzarla con evidencia irrelevante.

### Paso 2: Lanzar las tres búsquedas en paralelo

Ejecuta las tres metodologías **simultáneamente, no en serie** (lanza las búsquedas en
paralelo cuando la herramienta lo permita, en vez de esperar a que termine una para
empezar la siguiente):

- **Pista empírica/teórica**: aplica la metodología completa de `seeker`
  (`.claude/skills/seeker/SKILL.md`) — tipologizar capas del claim, mapear registros
  empírico/teórico, buscar en paralelo (con expansión de términos), ampliar por
  snowballing y rastreo por autor, clasificar tipo de evidencia, chequear eco de cita,
  evaluar validez y confiabilidad, y cerrar con la búsqueda adversarial de contraevidencia.
- **Pista social/mediática**: aplica la metodología completa de `gossiper`
  (`.claude/skills/gossiper/SKILL.md`) — mapear plataformas (X/Twitter, Reddit, TikTok,
  foros, comentarios de noticias), buscar cobertura y reacción con expansión de términos,
  rastrear cadena de amplificación y cuentas clave, chequear churnalism/eco de cita, medir
  frecuencia y validación social, y buscar activamente el desmentido antes de cerrar.
- **Pista de negocio**: aplica la metodología completa de `marketer`
  (`.claude/skills/marketer/SKILL.md`) — mapear fuentes de negocio (filings, bases de
  venture, informes de mercado, prensa especializada), buscar métricas con expansión de
  términos, ampliar por snowballing y rastreo de analista, clasificar tipo de evidencia,
  chequear eco de cita, evaluar comparabilidad, y buscar activamente señales de problema
  antes de cerrar el veredicto.

Cada pista conserva su **propio criterio de validez** — nunca promedies ni mezcles rigor
académico con validación social ni con evidencia de negocio: son ejes distintos que miden
cosas distintas.

### Paso 3: Consolidar sin contaminar

Al armar el reporte final, mantén las tres pistas **visualmente separadas**. Nunca uses
una fuente de una pista para respaldar la conclusión de otra: no uses volumen de tuits
como evidencia de validez académica; no uses un paper para inferir tracción social; no
uses una ronda de financiamiento como prueba de que un rumor es cierto.

Si las tres pistas **convergen** en una misma conclusión, dilo explícitamente — es una
señal fuerte. Si **divergen** (ej. evidencia empírica débil pero mucha tracción social, o
buen desempeño de negocio pero percepción social negativa), señala la tensión: no la
resuelvas artificialmente ni promedies las conclusiones.

### Paso 4: Reporte consolidado

Estructura recomendada:

1. **Resumen ejecutivo** (3-5 líneas): qué dice cada pista en una frase, y si convergen
   o divergen entre sí.
2. **🔬 Pista empírica/teórica** — formato de `seeker`: veredicto, lo documentado, lo
   teórico/interpretativo, tabla de rigurosidad si hay 3+ fuentes.
3. **📱 Pista social/mediática** — formato de `gossiper`: nivel de instalación social
   (🔥/🌡️/💬/🧊), tono dominante, validación vs. amplificación.
4. **📈 Pista de negocio** — formato de `marketer`: métricas encontradas, tipo de
   evidencia, vigencia y comparabilidad.
5. **⚖️ Síntesis**: dónde convergen las tres pistas, dónde divergen, y qué implica eso
   para la pregunta original del usuario.
6. **Limitaciones**: qué pista quedó más débil por falta de fuentes, qué no se pudo
   verificar en ninguna de las tres.

Si una pista se omitió por no aplicar (Paso 1), decláralo en el resumen ejecutivo en vez
de dejar la sección vacía sin explicación.

### Paso 5: Registro consolidado: lo riguroso al códice, prensa y redes al archivo social

**Desde el 2026-12-25 (regla del usuario) al códice solo entra lo riguroso** (rigor A, B o C: revisado por pares,
oficial o con método declarado). Todo lo de rigor D o E (prensa, blogs, notas de empresa sin método, redes, foros,
reseñas, comentarios) va al **archivo social de Mu** (`research/fuentes/archivo_social.md`, consultable con `/social`),
venga de la pista social, de la de negocio o de la empírica:

```
python research/grafo/archivo_social.py agregar --json <archivo|->
```

- **Redes y foros (`S-n`):** una entrada por idea que circula, con `tema`, `plataformas`, `dice`, `instalacion`
  (🔥 🌡️ 💬 🧊), `validacion` (confirma, desmiente, mixta, sin datos), `tono`, `enlaces`, `origen` y `nodo`.
- **Prensa y noticias (`N-n`):** una entrada por nota, con `tema`, `medio`, `quien`, `titular`, `publicado`
  (AAAA-MM-DD), `que`, `cita` (texto literal), `enlace`, `origen` y `nodo`.

En el nodo se citan como `[S-n]` o `[N-n]`, en la sección de la pista que corresponda. Una señal social **nunca** sostiene una afirmación de la pista empírica ni de negocio, y el
Criterio de Mu no la cuenta como respaldo. Si una nota de prensa trae un dato verificable con método (encuesta con
muestra, cifra oficial), ese dato sí va al códice como fuente, con su rigor real.

Las fuentes de las pistas empírica y de negocio se registran en el ledger de `cronista`
(`research/fuentes/codice.md`), con la misma rúbrica A-E de siempre:

- Deduplica contra el ledger existente antes de escribir (por URL o Autor+Año+Título).
- En el **Resumen breve** de cada fuente, indica de qué pista viene (empírica / social /
  negocio) para que quede trazable qué parte del reporte consolidado sustenta.
- Es normal que las pistas empírica y de negocio produzcan fuentes de rigor muy distinto
  (un paper A junto a una nota de prensa D) — regístralas todas, cada una con su nivel real.

### Paso 6: Persistir el reporte consolidado (Many Brains)

Si el proyecto tiene un `research/alma.md` (método Many Brains), el reporte de 360° no debe
quedar solo en el chat: **créalo o amplíalo como node** en `research/_nodes/` (kebab-case),
manteniendo las tres pistas visualmente separadas igual que en la respuesta al usuario. Si el
tema ya tiene un node relacionado, amplíalo con una sección nueva en vez de crear un node
redundante — una fuente de verdad por tema. Cita fuentes por ID (`F-n`) del ledger de `cronista`,
no las repitas completas. Actualiza `alma.md` (fila del node, fecha, versión si el cambio es
estructural) y cierra el node con `## Conexiones` recíprocas. Si el proyecto no usa Many Brains
todavía, sigue respondiendo solo en el chat.

## Trinidad como función de Mu

Trinidad también es el paso que Mu da cuando no sabe lo suficiente. La regla que decide es
`research/grafo/escalar.py` y está en la página "Pregúntale a Mu":

- **Obligatoria:** el Criterio dio "sin base", "solo heurística", o la respuesta no pudo citar ninguna fuente.
- **Sugerida:** respaldo parcial y flojo (fuentes de otro contexto, ninguna directa, o la mayoría débiles).

**Modo Mu** (cuando la llama `/pregunta` o la cola):
1. La pregunta de la persona es el tema. Empieza por el `foco` que dio `escalar.py` (lo que el Criterio dijo que falta).
2. Busca antes en el cerebro lo que ya hay (nodo del tema, `codice.md`, `archivo_social.md`) para no repetir.
3. Corre las tres pistas, con la economía de siempre: pocas búsquedas bien elegidas, prioridad a fuentes revisadas
   por pares y oficiales.
4. Registra (paso 5) y amplía el nodo del tema o crea uno (paso 6). Luego regenera el corpus de Mu
   (`python research/grafo/preguntar/build_corpus.py`) y el panel (`build_grafo.py`, `mu.py`).
5. Si el tema venía del backlog con protocolo, márcalo como investigado en `temas`.

**La cola de la página.** Cuando la página decide escalar, deja la pregunta en la colección `investigar` del artefacto
"Pregúntale a Mu" (https://claude.ai/artifact/3564MJATLFeuP7soFwpPSm), con `q`, `tema_id`, `tema`, `nivel`, `tipo`,
`motivo`, `estado: "pendiente"`, `at`. Para procesarla desde Claude Code (`/trinidad cola`):

**Regla del usuario (2026-12-09): nada se investiga sin autorización, y la autorización es un checklist.**
- En la página, el dueño ve "Pendientes de investigar o leer" en el Registro de Mu (antes "Cola de Trinidad"; desde el
  2026-12-25 junta los pedidos a Trinidad y los del botón LEER, cada uno con su tipo): un checklist con botones "Ejecutar
  marcados" (pasa los pedidos a `estado: "autorizado"`) y "Descartar marcados" (`descartado`).
- En Claude Code, `/babilonia` muestra el checklist (`.claude/skills/babilonia/SKILL.md`). Los pedidos `pendiente` se preguntan con AskUserQuestion en forma de checklist (`multiSelect: true`,
  una opción por tema con el número de preguntas, si es obligatoria o sugerida, un ejemplo y el motivo; hasta 4 temas
  por pregunta).
- Se investigan solo los `autorizado` y los que el usuario marque. Los no marcados siguen pendientes; sin respuesta, no
  se hace nada. La rutina de los lunes «Revisión de feedback» lista lo autorizado en la página para que el canal lo pase a Trinidad.

1. `ArtifactData list` de `investigar`; toma las autorizadas (y las pendientes que el usuario marque en el checklist) y agrúpalas por tema (una investigación por tema, no
   por pregunta). Primero las obligatorias, luego las que más se repiten.
2. Corre el modo Mu por cada tema.
3. Marca cada pedido con `update`: `estado: "hecho"`, `hecho_at`, `nodo`, `fuentes` (F-n nuevas) y `senales` (S-n
   nuevas); o `estado: "descartado"` con `motivo_descarte` si la pregunta no es investigable (fuera del alcance de Mu).
4. Commit y republicar la página con el corpus nuevo.

## Anti-patrones a evitar

- **Correr las tres búsquedas en serie** cuando podrían ir en paralelo — pierde tiempo y
  no aporta rigor adicional.
- **Mezclar los criterios de validez** de las tres pistas en un solo puntaje o veredicto
  único ("esto tiene 7/10 de verdad" no significa nada si mezcla rigor + viralidad + ROI).
- **Omitir una pista sin decirlo**: el usuario debe saber explícitamente si faltó
  investigar la dimensión de negocio, por ejemplo, no asumir que no aplicaba.
- **Forzar una pista que no aplica** al tema — si no hay ninguna dimensión de negocio,
  no inventar una solo para completar las tres secciones.
- **Meter la pista social al códice** o citar una señal `S-n` como si fuera evidencia de lo que es verdad.
- **Resolver divergencias artificialmente**: si las pistas están en tensión (buena
  evidencia empírica pero mala percepción social), reportar la tensión tal cual, no
  promediarla en una conclusión falsamente armoniosa.
