# Bóveda RIMAC

Conocimiento interno de RIMAC que el usuario comparte en las sesiones. Se guarda **cifrado** en `rimac.boveda.json`
(AES-GCM, clave por PBKDF2-SHA256 con 1.000.000 de iteraciones). En GitHub solo se ve texto cifrado: ni el título ni
el tema se leen sin la contraseña.

- **La contraseña nunca se escribe en el repositorio**, ni en commits, ni como argumento de un comando. Se pasa en la
  variable de entorno `MU_BOVEDA` o se escribe cuando el script la pide.
- Agregar: `MU_BOVEDA=… python research/boveda/boveda.py agregar --tema "…" --titulo "…" --archivo nota.md`
  (el archivo de trabajo va al scratchpad y se borra después; nunca al repo).
- Leer: `listar`, `leer [R-n …]`, `buscar "término"`.
- `check` corre en CI sin contraseña: verifica que la estructura sea válida y que ninguna entrada tenga texto sin cifrar.

**En Pregúntale a Mu.** El código del ojo es esta contraseña. Al regenerar el corpus con `MU_CODIGO_OJO=<contraseña>`,
la bóveda viaja cifrada junto con los nodos internos y sus relaciones; quien abre el ojo la consulta como el nodo
«Bóveda RIMAC». Cada vez que se agrega una entrada, hay que regenerar el corpus y republicar `mu-corpus.json`.

**Límite.** La contraseña actual es una sola palabra. Con el archivo público, alguien podría probar palabras de
diccionario sin límite de intentos. Las 1.000.000 de iteraciones lo vuelven lento, no imposible. Una frase de cuatro o
más palabras lo haría impráctico.

> La gestión del equipo (sprints, tareas, vacaciones y ausencias) **no va aquí**: va a `equipo/`, aislado de Mu. Las entradas R-4 y R-5 se movieron allí el 2026-12-09 (`boveda.py quitar`).
