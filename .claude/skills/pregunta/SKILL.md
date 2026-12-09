---
name: pregunta
description: Pregúntale a Mu desde Claude Code, con la misma búsqueda, el mismo razonamiento en dos pasos y el mismo Criterio que la página "Pregúntale a Mu", y registra la consulta en el backlog de temas. Úsalo SIEMPRE que el usuario invoque /pregunta, o haga en una sesión una pregunta dirigida a Mu o a lo que sabe el segundo cerebro ("¿qué dice Mu de…?", "según el cerebro…", "pregúntale a Mu…").
---

# /pregunta — Mu en la terminal

La página "Pregúntale a Mu" (https://claude.ai/artifact/3564MJATLFeuP7soFwpPSm) busca en el cerebro, planifica, redacta,
agrega el Criterio y registra la consulta. Este skill hace lo mismo desde una sesión de Claude Code, para que una
respuesta de Mu no dependa de abrir la página. La sesión hace de modelo; la búsqueda y los prompts son los de la
página, sin cambios.

## Pasos

1. **Recuperar** con la página real (Playwright, sin conexión):
   ```
   python research/grafo/preguntar/pregunta.py recuperar "<pregunta exacta>" --dir <scratchpad>/pregunta
   ```
   Deja `plan_prompt.txt`, `respuesta_prompt.txt` y `contexto.json` (nodos y fuentes recuperadas).
   Si sale con código 3 (no hay Playwright), ve al **camino de respaldo** de abajo.

2. **Planificar** (paso interno, no se muestra): lee `plan_prompt.txt` y sigue sus instrucciones al pie de la letra,
   usando solo los extractos que trae. Escribe el plan en JSON en `<dir>/plan.json`.

3. **Armar y redactar**:
   ```
   python research/grafo/preguntar/pregunta.py armar --plan <dir>/plan.json --dir <dir>
   ```
   Lee `respuesta_final.txt` y redacta la respuesta siguiendo sus reglas (las mismas de la página: citas `[F-n]` solo
   de los extractos, nodos nombrados por su tema, redacción de `.claude/skills/mentes/REDACCION.md`).

4. **Criterio** (siempre): guarda la respuesta en `<dir>/respuesta.txt` y corre
   ```
   python research/grafo/criterio.py --pregunta "<pregunta>" --respuesta <dir>/respuesta.txt --json
   ```
   Cierra con `⚖️ Criterio de Mu · respaldo <nivel> · relevancia <grado>` y uno o dos párrafos (reglas en
   `.claude/skills/criterio/SKILL.md`). El nivel es un techo: el texto puede ser más prudente, nunca más seguro.

4 bis. **¿Llamar a Trinidad?** Guarda la salida del Criterio en `<dir>/criterio.json` y corre
   ```
   python research/grafo/escalar.py --criterio <dir>/criterio.json
   ```
   - `escalar: false` → sigue al paso 5.
   - `tipo: "obligatoria"` (Mu no tiene con qué responder): dilo en una línea ("El respaldo no alcanza: <motivo>.
     Llamo a Trinidad.") y corre `/trinidad` sobre la pregunta en **modo Mu** (ver `.claude/skills/trinidad/SKILL.md`,
     "Trinidad como función de Mu"), empezando por el `foco`. Al terminar, vuelve a correr los pasos 1 a 4 con el cerebro
     actualizado y muestra la respuesta nueva con su Criterio; di qué cambió.
   - `tipo: "sugerida"` (Mu respondió, pero el respaldo es flojo): ofrécelo en una línea al final, con el motivo. Si el
     usuario acepta, igual que arriba.

5. **Registrar la consulta** con `ArtifactData` en el artefacto de arriba:
   - Primero `list` de `temas`; reutiliza el `tema_id` si el tema ya existe.
   - Luego `set` en `consultas`, con doc_id nuevo y los campos `q`, `tema_id`, `tema`, `cubierto` (si, parcial o no),
     `node`, `fuentes_citadas`, `criterio` (nivel), `at` (ISO) y `quien: "claude-code"`.
   - Si no hay fuentes citadas, o el nivel es "sin base" o "solo heurística", cuenta como `cubierto: "no"`.
   - Si con esa consulta un tema supera 3 consultas sin cobertura, marca `protocolo: true` en `temas` y avísale al
     usuario en el acto.
   - `quien: "claude-code"` no cuenta como persona en las métricas de impacto (`impacto.py`).

Muestra al usuario solo la respuesta y el Criterio (y, si hubo, lo que trajo Trinidad), no el plan ni los prompts.

## Camino de respaldo (sin Playwright)

- Busca en `research/_nodes/*.md` con Grep, por las palabras clave de la pregunta y sus sinónimos.
- Lee las secciones que traten la pregunta y verifica en `research/fuentes/codice.md` cada `F-n` que vayas a citar.
- Responde con las mismas reglas, corre el Criterio igual y registra la consulta igual.
- Di en una línea que la búsqueda fue manual y no la de la página.

## Límites

- La sesión no es el mismo modelo ni tiene la misma configuración que la página: la búsqueda es idéntica, la redacción
  puede variar.
- Las mentes (Mago, Papisa) siguen siendo opcionales y posteriores: no se ofrecen aquí.
- `/razonar-mu` es el método de razonamiento (solo evidencia guardada, citar, marcar disputas). `/pregunta` lo aplica
  con la búsqueda real de la página y además registra la consulta; si la página no corre, el camino de respaldo
  equivale a `/razonar-mu`.
