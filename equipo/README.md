# Gestión del equipo (interno RIMAC)

Espacio **aislado de Mu** para la gestión del equipo: sprints, historias y tareas, capacidad, vacaciones y ausencias.
Todo va cifrado (AES-GCM, clave derivada con PBKDF2-SHA256) en `equipo.boveda.json`, en entradas `E-n`.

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
