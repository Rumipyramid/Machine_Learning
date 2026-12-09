# Gestión del equipo (interno RIMAC)

Espacio **aislado de Mu** para la gestión del equipo: sprints, historias y tareas, capacidad, vacaciones y ausencias.
Todo va cifrado (AES-GCM, clave derivada con PBKDF2-SHA256) en `equipo.boveda.json`, en entradas `E-n`. Su contraseña es propia de este espacio y distinta del código del ojo de Mu (desde el 2026-12-09).

- **No es parte de Mu.** Ningún script de `research/` lo lee: no entra al corpus de "Pregúntale a Mu", ni al grafo, ni
  al ojo. La interfaz para consultarlo se construirá aparte.
- **Contraseña:** va solo en la variable `EQUIPO_CLAVE` al correr el comando (o se pide por teclado). Nunca se escribe
  en el repositorio, un commit ni un nodo.
- **Se guarda tal cual:** los nombres, fechas y tipos de ausencia se registran como los da el usuario.

```bash
python equipo/equipo.py listar
python equipo/equipo.py leer E-1
python equipo/equipo.py buscar "Felipe"
python equipo/equipo.py agregar --tema "Equipo y capacidad" --titulo "…" --archivo notas.md
python equipo/equipo.py reemplazar E-2 --archivo notas.md
python equipo/equipo.py check      # sin contraseña: estructura; con EQUIPO_CLAVE: además descifra
```

⚠️ El repositorio es público: el archivo cifrado se puede descargar e intentar abrir sin conexión. Una contraseña de
una sola palabra resiste poco a un ataque de diccionario.

## Qué guarda y cómo se relaciona con Mu

- E-1 sprint SP5-Q4 · E-2 vacaciones y ausencias · E-3 prioridades Q1 2027 · E-4 precisiones sobre esas iniciativas ·
  E-5 tabla de captura de valor y KPI. E-3 a E-5 venían de la antigua bóveda RIMAC de Mu (`research/boveda/`), que se
  deshizo el 2026-12-09.
- Mu guarda de RIMAC solo insumos de conocimiento, investigaciones y datos que suman al cerebro (tras el ojo). La gestión
  del equipo vive aquí.
- Se puede pedir que el segundo cerebro y las skills contrasten temas del equipo: la sesión lee estas entradas y las cruza
  con Mu, pero no copia datos del equipo a nodos, ledger ni corpus.

## Panel de seguimiento = Beholder v2 (low-fi)

`panel.html` es el **Beholder v2** (skill `/beholder`), el panel del líder: pulso del sprint, alertas con aviso a cada persona, tablero, personas (check-ins
1:1 y respaldos), calendario de ausencias, registro de mensajes e iniciativas Q1 2027 (pendientes de comité; al
aprobarlas se abre su plan de investigación y diseño), libro mayor de fichas (regla 8/2), historial de 15 días y
archivo (el tablero v1 y sus registros, E-6 y E-7). Los datos van cifrados adentro: se abre con la contraseña.
Lo que el líder anota (avisos, decisiones del comité, planes, check-ins) se guarda solo en su navegador y se puede
exportar en JSON.

```bash
EQUIPO_CLAVE=<contraseña> python equipo/build_panel.py   # regenera panel.html desde las entradas cifradas
```

Las alertas salen de reglas fijas (Jira sin movimiento, historia tarde, desestimada abierta, te espera, cobertura,
capacidad, cierre, datos viejos), escritas en la pestaña Alertas.

## Artefacto

El panel vive también como artefacto privado: https://claude.ai/artifact/J4aahP3aGMvbHqom6GHbmk (slug
`J4aahP3aGMvbHqom6GHbmk`). Ahí las anotaciones del líder se guardan **cifradas con la contraseña** en un documento
privado de su cuenta (`db`, ruta `data/users/<id>/beholder`), así que siguen al líder entre dispositivos. Tras
regenerar `panel.html`, se republica como `index.html` del artefacto (publish_files, modo patch).
