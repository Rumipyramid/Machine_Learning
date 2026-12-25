---
name: social
description: >-
  El archivo social de Mu: prensa y redes (`research/fuentes/archivo_social.md`). Úsalo SIEMPRE que el usuario
  invoque /social, o pida ver qué noticias, notas de prensa, hilos de Reddit, foros, reseñas o conversación en redes
  hay guardados sobre un tema — "qué dice la prensa de X", "qué circula en redes sobre Y", "muéstrame el archivo
  social", "busca N-3", "qué hay de S-12". Lee y resume; para agregar entradas usa
  `python research/grafo/archivo_social.py agregar`. Nada del archivo social es respaldo de una respuesta de Mu.
---

# 📰 /social — Archivo social de Mu (prensa y redes)

## Dónde está el cerebro (leer antes de usar cualquier ruta)
Las rutas de esta skill son relativas a la **raíz del cerebro de Mu**. Ubícala en este orden:
1. Si el directorio actual tiene `research/alma.md`, la raíz es el directorio actual.
2. Si no, la raíz es `$MU_HOME` o, si no está definida, `~/mu-cerebro`.
3. Si esa carpeta no existe, clónala: `git clone --depth 1 https://github.com/Rumipyramid/Machine_Learning ~/mu-cerebro`.
   Si existe, actualízala con `git -C ~/mu-cerebro pull --ff-only`; si falla, sigue con esa copia y dilo.
Fuera del repo del cerebro, esa copia es **de solo lectura**.

## Qué es
Regla de Alejandro (2026-12-25): al **códice** (`/codice`) solo entra lo riguroso (rigor A, B o C: oficial, con método
o revisado por pares). La **prensa, los blogs, las redes, los foros y las reseñas** van a este archivo, también los que
traigan Trinidad, Black Horse o El Lobo. Dos tablas:
- **Prensa y noticias (`N-n`):** un medio informa un hecho (medio, quién, titular, fecha de publicación, qué dice, cita
  literal, enlace, tema, nodo).
- **Redes y foros (`S-n`):** cuánto circula una idea y si la gente la confirma (plataformas, escala de instalación
  🔥 🌡️ 💬 🧊, validación, tono).

Nada de aquí respalda una respuesta de Mu: sirve para saber qué circula y qué cree o teme la gente. En los patrones
entre señales cuenta como prensa o social, nunca como oficial o con método.

## Cómo responder a /social
1. Corre `python research/grafo/archivo_social.py check` (conteos y avisos) y
   `python research/grafo/archivo_social.py listar --dias 14` (lo más reciente).
2. Responde en corto:
   - el enlace a la vista del archivo en el portal: https://rumipyramid.github.io/Machine_Learning/social.html
   - cuántas entradas hay (prensa y redes) y cuántas entraron en los últimos 14 días;
   - las 3 a 5 más recientes, una línea cada una: qué dice, quién o qué medio, cuándo;
   - si `check` avisó de fichas no rigurosas que entraron al códice después de la regla, dilo en una línea.
3. Con un tema o un código: `listar --tema "…"`, `listar --tipo prensa|social`, o busca el `N-n`/`S-n` en el archivo, y
   resume lo que hay con su fecha y su fuente. No inventes entradas: si no hay nada, dilo.

## Cómo se alimenta
- `archivo_social.py agregar --json <archivo|->` (objeto o lista; el tipo sale de `tipo` o de los campos). No duplica
  enlaces.
- Black Horse: la revisión semanal (`black_horse.py semanal`) manda la prensa del banco de señales aquí como `N-n` y
  lo riguroso al códice; lo social ya llega con su `S-n`.
- Trinidad, `gossiper` y `marketer`: lo que sería D o E en la rúbrica de `cronista` viene aquí.
- Los patrones entre señales leen lo capturado aquí en los últimos 60 días (`archivo_social.py recientes`).
