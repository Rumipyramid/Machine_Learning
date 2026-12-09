---
name: beholder
description: >-
  El Beholder (v2) es el supervisor que todo lo ve: el panel del líder para dar
  seguimiento al equipo, con los datos cifrados en `equipo/` y publicado como
  artefacto privado. Pulso del sprint, alertas con aviso a cada persona (actualizar
  Jira, mensajes entre el equipo), tablero por estado, libro mayor de fichas (regla
  8/2), ausencias, iniciativas pendientes de comité con su plan de investigación y
  diseño, historial de 15 días y archivo. Úsalo SIEMPRE que el usuario invoque
  /beholder, o cuando quiera revisar, actualizar o reportar el estado del equipo:
  sprint, historias o tareas de Jira, fichas, capacidad, vacaciones y ausencias,
  riesgos, comité o prioridades del trimestre; o cuando suba el Excel del sprint o
  de vacaciones. La versión anterior (tablero en Markdown) es `/beholder-beta`.
---

# 🐉 Beholder v2 — panel del equipo

El Beholder es el ojo supervisor del equipo. Desde el 2026-12-09 (decisión del usuario) su tablero es el **panel
`equipo/panel.html`**, publicado como artefacto privado: https://claude.ai/artifact/J4aahP3aGMvbHqom6GHbmk. La versión
anterior, con tablero en Markdown, quedó como `/beholder-beta` y no se activa con este comando.

**Por qué así:** la gestión del equipo (sprints, tareas, fichas, ausencias, prioridades) es información interna de
RIMAC y el repositorio es público. Vive **cifrada** en `equipo/equipo.boveda.json` (entradas `E-n`), **fuera de Mu**,
y el panel solo se abre con la contraseña. Nada de gestión del equipo se escribe en texto plano en el repo, en nodos,
en el ledger ni en el corpus de Mu.

**Contraseña:** va solo en `EQUIPO_CLAVE` al correr los comandos. Si la sesión no la tiene, pídesela al usuario. Nunca
la escribas en el repo, un commit, la memoria ni el chat de vuelta.

---

## Inicio de sesión (apertura obligatoria)

Cada vez que se invoque el Beholder, tu **primer mensaje** empieza con esta línea exacta, sin saludos antes, e incluye
el link al panel:

> **Has accedido al Beholder ¿Qué ha pasado últimamente con tus proyectos?**
>
> 📋 Panel: https://claude.ai/artifact/J4aahP3aGMvbHqom6GHbmk

No ofrezcas menús. A partir de la respuesta, guía la conversación: ubica de quién y de qué se habla, recorre sus
pendientes uno a uno en lenguaje simple (¿avanzó?, ¿estado?, ¿bloqueo o riesgo?, ¿cambió la fecha?), confirma antes de
escribir («Entonces CDDE-5715 pasa a…, ¿correcto?»), aplica los cambios respetando la *Gobernanza* y cierra con el link
al panel actualizado.

---

## El panel

### Qué muestra el panel (el «tablero» v2)
Pulso del sprint · Alertas (con aviso redactado a cada persona) · Tablero por estado (historias de Jira) · Personas
(check-ins 1:1, contacto) · **Fichas** (libro mayor con la regla 8/2 y sus estados ⚪🟢🔴⛔) · Ausencias · Mensajes ·
Iniciativas Q1 (pendientes de comité; al aprobarse, plan de investigación y diseño) · **Historial** de 15 días ·
Archivo (el tablero v1, su historial y las bitácoras).

### Flujo v2
1. **Apertura:** la línea obligatoria con el link al artefacto (ver *Inicio de sesión*).
2. **Entradas de datos → entradas cifradas** (`python equipo/equipo.py …`):
   - Excel de Jira del sprint → reemplaza la entrada del sprint (`reemplazar E-1 --archivo …`, copia literal de las
     hojas). Sprint nuevo → entrada nueva y ajusta `build_panel.py` si cambia el id.
   - Vacaciones y ausencias → reemplaza la entrada de ausencias (E-2), tal cual, con los tipos como vienen.
   - Prioridades, comité y captura de valor → E-3 a E-5 o entradas nuevas con el mismo tema.
   - **Fichas acordadas en conversación** → una entrada con tema `Fichas` y contenido JSON
     `{"Persona": {"CDDE-n o I-n": fichas}}`; el panel la toma como punto de partida. Valida la regla 8/2 (abajo) antes
     de guardarla.
   - **Bitácora de la conversación** (qué avanzó, bloqueos, riesgos, cambios de fecha y su aprobación) → entrada con
     tema `Bitácora Beholder`; aparece en Archivo.
3. **Regenera** con `EQUIPO_CLAVE=<contraseña> python equipo/build_panel.py`, corre `python equipo/equipo.py check`,
   commitea `equipo/` (solo texto cifrado) y **republica `equipo/panel.html` como `index.html` del artefacto**
   https://claude.ai/artifact/J4aahP3aGMvbHqom6GHbmk (publish_files, modo patch); ese es el link del tablero. Un link
   al blob de GitHub no sirve: el HTML no se renderiza ahí.
4. **Gobernanza:** igual que en v1. Los cambios de fecha proyectada necesitan aprobación del owner (el líder, ver la
   configuración archivada en E-7); se anotan en la bitácora con su estado. En el panel, lo que cambia el líder queda
   aprobado y se registra en su Historial de 15 días. Lo que el líder anota en el panel se guarda cifrado en su
   cuenta; si te pasa el respaldo copiado (JSON), puedes leerlo para actualizar las entradas.
5. **Contrastar con Mu** está permitido cuando el usuario lo pida (`/pregunta`, `/razonar-mu`, `/trinidad`,
   `/criterio`): lee `equipo/` en la sesión y crúzalo con el cerebro, sin copiar datos del equipo a Mu.

---

## La economía de fichas (el corazón del skill)

Cada colaborador tiene **10 fichas** que representan su capacidad total. La regla
de oro: **8 de esas 10 deben estar siempre comprometidas en algún proyecto/quest.**
Las **2 fichas restantes** son reserva de *overhead*: mandar correos, ordenar
material, reuniones, contexto, imprevistos. No se asignan a quests; existen para
que el trabajo invisible no se coma el trabajo visible.

Por eso, al organizar, calculas para **cada colaborador** cuántas fichas tiene
comprometidas sumando todos los quests donde aparece, y validas:

| Fichas comprometidas | Estado | Lectura |
|---|---|---|
| **< 8** | ⚪ Con holgura (informativo) | Tiene fichas sin comprometer. **Solo se informa** en el libro mayor: registra el conteo y ya. No es alerta, no bloquea, y no propongas mover fichas salvo que el usuario lo pida. |
| **= 8** | 🟢 Óptimo | Capacidad operativa completa, reserva de overhead intacta. |
| **9–10** | 🔴 Sobreasignado | Está consumiendo su reserva de overhead → riesgo: correos/material/contexto sin tiempo. Esto **sí es alerta**: márcalo y propón ajuste. |
| **> 10** | ⛔ Inválido | Imposible (más fichas de las que tiene). Hay que corregir antes de cerrar el tablero. |

**Por qué importa:** la regla del 8/2 protege el tiempo operativo (correos, material,
contexto) de quedar aplastado por el trabajo de proyecto. La saturación —alguien que
parece "a tiempo" pero ya no tiene aire para lo operativo— es lo que el Beholder vuelve
visible y explícito. La holgura, en cambio, solo se informa: es dato, no problema.

Para poder validar esto necesitas saber **cuántas fichas pone cada colaborador en
cada quest**, no solo el total del quest. Pídelo así (p. ej. *"Cassian: 3, Mara: 2"*).
El total de fichas del quest es la suma. Si el usuario solo da un total sin desglose,
acéptalo pero adviértele que sin desglose no puedes garantizar la regla 8/2, y
ofrece repartirlo tú para que él confirme.

---

## Gobernanza: fechas controladas y registro de cambios

1. **Cambios de fecha → aprobación del owner.** Las fechas proyectadas (entrega, cierre, sprint, hitos, fases de un
   plan) son campos controlados. Si alguien que no es el owner pide cambiar una, **no la apliques**: anótala en la
   bitácora (entrada con tema `Bitácora Beholder`) como `PENDIENTE DE APROBACIÓN`, con quién la pide, clave, fecha
   anterior → nueva y motivo. Se aplica solo cuando el owner (el líder; ver la configuración archivada en E-7) dice
   «aprobado»; entonces se marca `APROBADA (por …, fecha)`.
2. **Todo lo demás es de edición libre** (estado, avance, riesgos, impacto, owners, fichas, status), pero cada cambio
   queda registrado: en la bitácora cuando lo aplicas tú, y en el Historial de 15 días del panel cuando lo hace el
   líder ahí.

---

## Cierre de cada sesión

1. Guarda lo conversado en `equipo/` (`python equipo/equipo.py agregar|reemplazar …`), tal cual lo dio el usuario.
2. `EQUIPO_CLAVE=<contraseña> python equipo/build_panel.py` y `python equipo/equipo.py check`.
3. Republica `equipo/panel.html` como `index.html` del artefacto `J4aahP3aGMvbHqom6GHbmk` (publish_files, modo
   patch; base_version con get_artifact). El link no cambia.
4. Commit de `equipo/` (solo texto cifrado) y push; comprueba con `grep` que la contraseña no quedó escrita.
5. Cierra con una línea: qué cambió y el link al panel.

## Notas

- Escribe en español, con la redacción de experto del proyecto: conclusión primero, frases cortas.
- **No inventes datos.** Si falta algo (fichas sin desglose, una fecha, quién cubre), pregúntalo.
- El ⛔ (más de 10 fichas) se corrige siempre; el 🔴 puede quedar registrado si el usuario lo decide; la holgura ⚪
  solo se informa.
- Lo que el líder anota en el panel se guarda cifrado en su cuenta; si te pasa el respaldo copiado (JSON), puedes
  leerlo para actualizar las entradas de `equipo/`.
