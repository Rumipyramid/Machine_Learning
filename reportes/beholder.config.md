# ⚙️ Configuración del Beholder (este despliegue)

> **🔒 Privacidad RIMAC · riesgo alto.** Información interna de RIMAC. En Pregúntale a Mu solo se ve con el código del ojo. Motivo: Configuración del tablero interno con el nombre y el correo del aprobador. Registro: `research/fuentes/privacidad_rimac.md`.


> El skill lee este archivo al iniciar para saber quién aprueba y dónde guardar alertas e historial.

- **Owner / aprobador de fechas:** **Alejandro (GitHub: `Rumipyramid`)** — alejandrorv89@gmail.com
- **Tablero:** `TABLERO_BEHOLDER.md`
- **Matriz (Excel):** `reportes/Status_Proyectos_Behavioral_Design.xlsx`
- **Alertas de fecha:** `reportes/ALERTAS_FECHAS.md`
- **Repositorio de historial (15 días):** `reportes/historial/` (`CAMBIOS.md` + `CAMBIOS.csv`)
- **Retención del historial:** **15 días**

### Campos controlados (requieren aprobación del owner)
- Fechas proyectadas: **Fecha de entrega**, fecha de cierre, sprint asignado, hitos.

### Campos de edición libre (se aplican directo, pero se registran en el historial)
- Estado, % Avance, Status (detalle), Riesgos, Impacto, Intervención de diseño de conducta,
  Equipo Behavioral Design (owners), Stakeholder, Fichas, Objetivo, Prioridad.

> Para cambiar el aprobador o la retención, edita este archivo.
