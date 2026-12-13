# 🕸️ Grafo del segundo cerebro — ESTADO

*Generado: 2026-12-13 por `research/grafo/build_grafo.py` (determinista, sin LLM). No editar a mano: se regenera. Definiciones: `METRICAS.md`.*

> **Transparencia:** cada cifra de este reporte sale de contar archivos del repo. Lo que no se puede medir está listado en §7. Un número alto aquí significa *más material y mejor enlazado*, **no** que el conocimiento sea *verdadero* ni que haya tenido impacto fuera del repo.

## 1. Estado actual (qué hay)

| Capa | Cantidad | Detalle |
|---|---|---|
| Nodes (`_nodes/`) | 32 | 10,231 líneas |
| Outputs (`_outputs/`) | 5 | derivan de nodes: 5 de 5 citan algún node |
| Fuentes en el ledger | 1253 | 🟢A 409 · 🔵B 217 · 🟡C 289 · 🟠D 273 · 🔴E 50 · otras/sin clasificar 15 |
| Aristas wikilink (node→node) | 250 | recíprocas: 250 de 250 (100%) |
| Fuentes citadas por ≥1 node | 1197 de 1253 | 96% del ledger; **56 viven solo en el ledger** |
| Fuentes citadas por ≥2 nodes (transversales) | 241 | evidencia reutilizada entre temas |
| **Grafo semántico** (relaciones extraídas) | 1114 de 1253 fuentes (89%) | 2386 relaciones · 132 barridos · detalle en `relaciones/RELACIONES.md` |
| Componentes conexas del grafo de nodes | 1 | grafo conexo |

## 2. Segundo cerebro de DISEÑO (`tendencias-diseno-innovacion` y sus nodos de dominio `diseno-*`, `innovacion-evidencia`)

| Indicador | Valor | Cómo leerlo |
|---|---|---|
| Iteraciones de bitácora | 10 (2026-07-26, 2026-07-29, 2026-08-02, 2026-10-02, 2026-10-12, 2026-12-11) | cuántas veces se confrontó el node |
| Tamaño | 1,129 líneas | crecimiento ≠ calidad; ver trazabilidad |
| Fuentes citadas explícitamente | 492 | F-n individuales dentro del node |
| …de rigor A/B | 245 (50%) | solidez de la base |
| Hipótesis vivas | 36: abierta 7 · parcial 18 · respaldada 3 · refutada 6 · cerrada sin veredicto 2 | tablero §6 |
| **Falsabilidad ejercida** | 75% (27/36) | hipótesis que ya se movieron de `abierta` |
| **Tasa de autocorrección** | 22% (6/27) | de las resueltas, cuántas se refutaron: 0% sostenido sería señal de confirmación sesgada |
| Reglas de criterio | 22 | §7 |
| **Trazabilidad de reglas** | 100% (22/22) | reglas con ≥1 F-n en su propio párrafo |
| Escala de madurez §5 | 🟢 16 · 🟡 10 · 🔴 15 · ⚔️ 4 | dónde está el peso de la evidencia |
| **Huérfanos de cita** | 0 de 181 (0%) | fuentes en los rangos de diseño/innovación (CLAUDE.md) registradas pero **sin cita individual** en el node (pueden estar en un rango 'F-a a F-b' o en otro node) |
| …de ellos citados en otro node | 0 | no están perdidos, solo fuera del node de diseño |

**Vecinos por evidencia compartida** (candidatos a conexión; ✅ = ya enlazado por wikilink):

| Node | F-n compartidas | Jaccard | Enlazado |
|---|---|---|---|
| `conducta-humano-ia` | 28 | 0.051 | ✅ |
| `proyecto-back-to-basics-ffvv-vida` | 19 | 0.037 | ✅ |
| `convergencia-psicologia-economia-ia` | 11 | 0.018 | ✅ |
| `fenomenos-psicologicos` | 10 | 0.017 | ✅ |
| `behavioral-design-estado-disciplina` | 9 | 0.018 | ✅ |
| `evaluacion-calidad-agentes-conversacionales-ia` | 8 | 0.016 | ✅ |
| `material-visual-venta-consultiva` | 8 | 0.016 | ✅ |
| `mecanismos-seguros-salud` | 7 | 0.013 | ✅ |
| `seguros-comportamiento-mundo-peru` | 5 | 0.009 | ✅ |
| `glosario-seguro-vida-peru` | 4 | 0.008 | ✅ |
| `transicion-venta-fria-a-opt-in` | 4 | 0.008 | ✅ |
| `glosario-seguro-salud-peru` | 3 | 0.006 | ✅ |
| `fenomeno-el-nino-impacto-personas` | 2 | 0.004 | ❌ sin enlace |
| `modelo-salud-ia-farmacias-peru` | 2 | 0.004 | ✅ |
| `palancas-captura-valor-seguros` | 2 | 0.004 | ❌ sin enlace |
| `modelo-personas-sinteticas` | 1 | 0.002 | ✅ |
| `conciencia-cuantica` | 0 | 0.0 | ❌ sin enlace |
| `futuro-asesores-seguros-venta-digital` | 0 | 0.0 | ✅ |
| `lealtad-gamificacion-recompensas-retail` | 0 | 0.0 | ✅ |
| `matriz-productos-vida-rimac` | 0 | 0.0 | ❌ sin enlace |
| `recomendaciones-acciones-2026` | 0 | 0.0 | ❌ sin enlace |
| `rentabilidad-modelos-seguros` | 0 | 0.0 | ❌ sin enlace |
| `venta-vida-digital-hibrida-latam` | 0 | 0.0 | ✅ |

## 3. Evolución

### 3.1 Enriquecimiento del ledger por fecha de registro (reconstruido, cubre desde el origen)

*Fuente: columna `fecha` del ledger. Es la fecha en que `cronista` registró cada F-n, no la fecha del estudio.*

| Fecha | Nuevas | Acumuladas | de ellas A/B | Barra |
|---|---|---|---|---|
| 2026-06-22 | 5 | 5 | 3 | █ |
| 2026-06-25 | 10 | 15 | 6 | ██ |
| 2026-07-06 | 62 | 77 | 31 | ████████████████ |
| 2026-07-10 | 41 | 118 | 25 | ██████████ |
| 2026-07-12 | 12 | 130 | 8 | ███ |
| 2026-07-13 | 9 | 139 | 7 | ██ |
| 2026-07-14 | 19 | 158 | 7 | █████ |
| 2026-07-15 | 13 | 171 | 9 | ███ |
| 2026-07-21 | 8 | 179 | 5 | ██ |
| 2026-07-22 | 28 | 207 | 8 | ███████ |
| 2026-07-23 | 12 | 219 | 3 | ███ |
| 2026-07-24 | 16 | 235 | 11 | ████ |
| 2026-07-25 | 1 | 236 | 1 | █ |
| 2026-07-26 | 92 | 328 | 29 | ███████████████████████ |
| 2026-07-27 | 51 | 379 | 24 | █████████████ |
| 2026-07-29 | 19 | 398 | 7 | █████ |
| 2026-08-02 | 70 | 468 | 24 | ██████████████████ |
| 2026-10-02 | 47 | 515 | 20 | ████████████ |
| 2026-10-03 | 130 | 645 | 56 | ████████████████████████████████ |
| 2026-10-04 | 95 | 740 | 94 | ████████████████████████ |
| 2026-10-07 | 60 | 800 | 33 | ███████████████ |
| 2026-10-10 | 74 | 874 | 36 | ██████████████████ |
| 2026-10-11 | 5 | 879 | 0 | █ |
| 2026-10-12 | 97 | 976 | 43 | ████████████████████████ |
| 2026-10-15 | 45 | 1021 | 17 | ███████████ |
| 2026-10-25 | 88 | 1109 | 52 | ██████████████████████ |
| 2026-11-30 | 5 | 1114 | 5 | █ |
| 2026-12-05 | 3 | 1117 | 0 | █ |
| 2026-12-06 | 2 | 1119 | 2 | █ |
| 2026-12-07 | 4 | 1123 | 4 | █ |
| 2026-12-08 | 70 | 1193 | 29 | ██████████████████ |
| 2026-12-09 | 30 | 1223 | 11 | ████████ |
| 2026-12-10 | 2 | 1225 | 2 | █ |
| 2026-12-11 | 22 | 1247 | 8 | ██████ |
| 2026-12-12 | 3 | 1250 | 3 | █ |
| 2026-12-13 | 3 | 1253 | 3 | █ |

### 3.2 Instantáneas por git (estado completo del grafo en cada día con commits)

*Fuente: `git show` de cada commit. **El clon es superficial (shallow)**: el historial verificable empieza en 2026-06-21; antes de eso solo vale §3.1.*

| Fecha | Commit | Fuentes | Nodes | Outputs | Wikilinks | Fuentes citadas | Diseño: líneas | H abiertas | H resueltas | Reglas |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-21 | `2997753` | 0 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-06-22 | `3e89dce` | 5 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-06-23 | `715bccb` | 0 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-06-25 | `c456024` | 15 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-06-28 | `40a3ad9` | 0 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-06-29 | `6b05da2` | 15 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-06 | `9e36a2c` | 66 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-08 | `739861d` | 77 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-10 | `9dd75d5` | 95 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-11 | `832cc6b` | 116 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-12 | `d1b3f1c` | 27 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-13 | `773e9a2` | 127 | 5 | 0 | 14 | 62 | – | – | – | – |
| 2026-07-14 | `8c161fe` | 138 | 6 | 0 | 18 | 73 | – | – | – | – |
| 2026-07-15 | `e812f19` | 159 | 7 | 0 | 20 | 93 | – | – | – | – |
| 2026-07-16 | `6b5adbd` | 27 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-17 | `4226b71` | 171 | 8 | 0 | 25 | 95 | – | – | – | – |
| 2026-07-18 | `a9e7d9c` | 27 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-19 | `00e1c21` | 171 | 8 | 0 | 25 | 95 | – | – | – | – |
| 2026-07-20 | `2561161` | 171 | 9 | 0 | 29 | 95 | – | – | – | – |
| 2026-07-21 | `eb992b6` | 179 | 9 | 0 | 29 | 108 | – | – | – | – |
| 2026-07-22 | `3c3935e` | 207 | 10 | 0 | 36 | 141 | – | – | – | – |
| 2026-07-23 | `90e4fac` | 217 | 10 | 0 | 36 | 141 | – | – | – | – |
| 2026-07-24 | `939d26e` | 235 | 13 | 1 | 52 | 162 | – | – | – | – |
| 2026-07-26 | `9ee4d52` | 328 | 14 | 1 | 64 | 242 | – | – | – | – |
| 2026-07-27 | `bf1df1e` | 371 | 14 | 2 | 65 | 256 | – | – | – | – |
| 2026-07-28 | `1a68c70` | 379 | 15 | 2 | 68 | 264 | – | – | – | – |
| 2026-07-29 | `ef3a2a3` | 398 | 15 | 2 | 68 | 283 | – | – | – | – |
| 2026-08-02 | `e2760b7` | 468 | 15 | 2 | 69 | 352 | 1800 | 19 | 12 | 22 |
| 2026-08-05 | `552b433` | 468 | 15 | 4 | 69 | 352 | 1800 | 19 | 12 | 22 |
| 2026-10-02 | `e32e8e5` | 515 | 16 | 4 | 84 | 404 | 1898 | 19 | 14 | 22 |
| 2026-10-03 | `d80e14b` | 645 | 17 | 4 | 96 | 540 | 2000 | 15 | 20 | 22 |
| 2026-10-04 | `b635cd4` | 740 | 18 | 4 | 110 | 636 | 2001 | 15 | 20 | 22 |
| 2026-10-06 | `944e196` | 528 | 16 | 4 | 84 | 423 | 1948 | 17 | 17 | 22 |
| 2026-10-07 | `7d6f508` | 800 | 19 | 5 | 116 | 694 | 2001 | 15 | 20 | 22 |
| 2026-10-08 | `686a858` | 740 | 18 | 4 | 110 | 636 | 2001 | 15 | 20 | 22 |
| 2026-10-09 | `de3c9ed` | 800 | 19 | 5 | 116 | 694 | 2001 | 15 | 20 | 22 |
| 2026-10-11 | `614bf74` | 879 | 20 | 5 | 142 | 770 | 2033 | 16 | 20 | 22 |
| 2026-10-12 | `e54ba41` | 800 | 19 | 5 | 116 | 694 | 2001 | 15 | 20 | 22 |
| 2026-10-13 | `a2dacd5` | 976 | 20 | 5 | 158 | 870 | 2215 | 16 | 20 | 22 |
| 2026-10-14 | `0798365` | 800 | 19 | 5 | 116 | 694 | 2001 | 15 | 20 | 22 |
| 2026-10-15 | `d2adac5` | 845 | 20 | 5 | 124 | 738 | 2002 | 15 | 20 | 22 |
| 2026-10-25 | `f258445` | 1064 | 30 | 5 | 230 | 1027 | 1124 | 16 | 20 | 22 |
| 2026-10-28 | `91e3195` | 845 | 20 | 5 | 124 | 738 | 2002 | 15 | 20 | 22 |
| 2026-11-02 | `527a01c` | 1064 | 30 | 5 | 230 | 1027 | 1124 | 16 | 20 | 22 |
| 2026-11-03 | `b66993f` | 845 | 20 | 5 | 124 | 738 | 2002 | 15 | 20 | 22 |
| 2026-11-08 | `2b5bc24` | 1064 | 30 | 5 | 230 | 1027 | 1124 | 16 | 20 | 22 |
| 2026-11-09 | `b36b1e2` | 845 | 20 | 5 | 124 | 738 | 2002 | 15 | 20 | 22 |
| 2026-11-30 | `39b6f8f` | 1114 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-05 | `16f064d` | 1117 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-06 | `7cfee77` | 1119 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-07 | `5bd2912` | 1123 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-08 | `c41954a` | 1200 | 31 | 5 | 238 | 1158 | 1125 | 16 | 20 | 22 |
| 2026-12-09 | `f4415e2` | 1223 | 32 | 5 | 250 | 1178 | 1128 | 16 | 20 | 22 |
| 2026-12-10 | `bb53e3b` | 1225 | 32 | 5 | 250 | 1178 | 1128 | 16 | 20 | 22 |
| 2026-12-11 | `80eac60` | 1247 | 32 | 5 | 250 | 1197 | 1129 | 7 | 29 | 22 |
| 2026-12-12 | `c1450f6` | 1250 | 32 | 5 | 250 | 1197 | 1129 | 7 | 29 | 22 |
| 2026-12-13 | `2bdc292` | 1253 | 32 | 5 | 250 | 1197 | 1129 | 7 | 29 | 22 |

*(Se omiten los días sin cambio en estas columnas.)*

## 4. Métricas de impacto (definidas en `METRICAS.md`)

| Métrica | Valor | Qué dice | Qué NO dice |
|---|---|---|---|
| M1 Base sólida (A+B / ledger) | 50% | proporción de evidencia primaria/oficial | no que el hallazgo sea cierto |
| M2 Cobertura de citación | 96% | cuánto del ledger sostiene algún node | un node puede citar mal |
| M3 Reciprocidad de enlaces | 100% | cumplimiento de la regla 5 de `alma.md` | calidad del enlace |
| M4 Falsabilidad ejercida (diseño) | 75% | el node confronta, no solo acumula | que las pruebas fueran rigurosas |
| M5 Trazabilidad de reglas (diseño) | 100% | las reglas se apoyan en fuentes | que la fuente sea la correcta |
| M6 Integración (diseño↔resto) | 17/23 nodes enlazados; 16 comparten evidencia | el diseño informa a los demás temas | uso real por personas |
| M7 Lectura profunda (Lobo) | 385 fuentes leídas = 31% del ledger (0 con texto completo); 384 casos en 24 heurísticas madre | el cerebro se relee, no solo crece | que las intuiciones sean correctas |
| M8 Uso externo (`impacto.json`) | 44 preguntas · 1 personas · 1 valoradas (100% útiles) · 0 decisiones | Mu se usa fuera del repo | que las decisiones fueran buenas (son autodeclaradas) |

## 5. Auditoría de integridad (fallas reales, sin maquillar)

- ✅ F-n citadas en un node pero **ausentes del ledger**: **0**
- ✅ Wikilinks **no recíprocos** (viola regla 5): **0**
- ✅ Wikilinks **rotos** (destino inexistente): **0**
- ✅ Nodes **aislados** (sin enlaces): **0**
- ✅ Nodes **ausentes** de la tabla de `alma.md`: **0**
- ✅ Nodes **más nuevos que su fecha en `alma.md`** (solo se juzga si el último commit es posterior al inicio del historial visible, 2023-04-26; antes es indeterminable): **0**
- ✅ Outputs que **no citan ningún node** (viola regla 4): **0**

## 6. Tabla por node

| Node | Líneas | F-n citadas | A/B | Enlaces ent./sal. | Última modif. visible (git) | alma |
|---|---|---|---|---|---|---|
| `tendencias-diseno-innovacion` | 1129 | 290 | 146 | 25/25 | 2026-12-11 | 2026-12-11 v4.1 |
| `diseno-producto-digital` | 782 | 149 | 60 | 6/6 | 2026-12-09 | 2026-12-09 v1.0 |
| `convergencia-psicologia-economia-ia` | 262 | 123 | 53 | 14/14 | 2026-11-30 | 2026-11-30 v1.0 |
| `fenomenos-psicologicos` | 562 | 115 | 112 | 11/11 | 2026-11-30 | 2026-11-30 v1.0 |
| `conducta-humano-ia` | 282 | 90 | 50 | 12/12 | 2026-12-09 | 2026-12-09 v1.1 |
| `conciencia-cuantica` | 352 | 72 | 36 | 3/3 | 2026-10-10 | 2026-10-10 v1.0 |
| `fenomeno-el-nino-impacto-personas` | 413 | 59 | 32 | 6/6 | 2026-10-25 | 2026-10-25 v1.1 |
| `mecanismos-seguros-salud` | 360 | 57 | 35 | 14/14 | 2026-12-09 | 2026-12-09 v1.2 |
| `innovacion-evidencia` | 329 | 55 | 22 | 2/2 | 2026-10-25 | 2026-10-25 v1.0 |
| `seguros-comportamiento-mundo-peru` | 457 | 48 | 20 | 20/20 | 2026-12-11 | 2026-12-11 v1.1 |
| `modelo-salud-ia-farmacias-peru` | 675 | 47 | 28 | 8/8 | 2026-12-09 | 2026-12-09 v1.0 |
| `diseno-estrategico-organizacional` | 136 | 44 | 14 | 3/3 | 2026-12-08 | 2026-12-08 v1.0 |
| `lealtad-gamificacion-recompensas-retail` | 223 | 44 | 17 | 5/5 | 2026-12-09 | 2026-12-09 v1.0 |
| `diseno-servicios-politicas-salud` | 57 | 41 | 22 | 5/5 | 2026-10-25 | 2026-10-25 v1.0 |
| `proyecto-back-to-basics-ffvv-vida` | 987 | 34 | 30 | 15/15 | 2026-12-09 | 2026-12-09 v1.4 |
| `transicion-venta-fria-a-opt-in` | 418 | 31 | 12 | 5/5 | 2026-12-09 | 2026-12-09 v1.0 |
| `palancas-captura-valor-seguros` | 87 | 25 | 10 | 6/6 | 2026-12-10 | 2026-12-10 v1.0 |
| `diseno-sostenibilidad-circularidad` | 67 | 23 | 13 | 4/4 | 2026-12-09 | 2026-12-09 v1.0 |
| `futuro-asesores-seguros-venta-digital` | 393 | 23 | 2 | 10/10 | 2026-12-09 | 2026-12-09 v1.0 |
| `rentabilidad-modelos-seguros` | 86 | 19 | 4 | 9/9 | 2026-10-25 | 2026-10-25 v1.0 |
| `evaluacion-calidad-agentes-conversacionales-ia` | 259 | 17 | 11 | 4/4 | 2026-12-09 | 2026-12-09 v1.0 |
| `material-visual-venta-consultiva` | 382 | 17 | 12 | 10/10 | 2026-12-09 | 2026-12-09 v1.1 |
| `diseno-espacios-ciudad` | 87 | 15 | 10 | 4/4 | 2026-10-25 | 2026-10-25 v1.0 |
| `diseno-producto-fisico-industrial` | 52 | 15 | 10 | 4/4 | 2026-10-25 | 2026-10-25 v1.0 |
| `diseno-social-participativo` | 59 | 14 | 9 | 3/3 | 2026-10-25 | 2026-10-25 v1.0 |
| `behavioral-design-estado-disciplina` | 331 | 13 | 12 | 14/14 | 2026-12-09 | 2026-12-09 v1.1 |
| `recomendaciones-acciones-2026` | 72 | 11 | 2 | 3/3 | 2026-11-30 | 2026-11-30 v1.0 |
| `glosario-seguro-vida-peru` | 221 | 8 | 4 | 5/5 | 2026-12-09 | 2026-12-09 v1.0 |
| `venta-vida-digital-hibrida-latam` | 239 | 8 | 4 | 5/5 | 2026-12-09 | 2026-12-09 v1.0 |
| `glosario-seguro-salud-peru` | 198 | 6 | 5 | 6/6 | 2026-10-11 | 2026-10-11 v1.0 |
| `modelo-personas-sinteticas` | 87 | 4 | 4 | 7/7 | 2026-12-09 | 2026-12-09 v1.5 |
| `matriz-productos-vida-rimac` | 187 | 0 | 0 | 2/2 | 2026-12-09 | 2026-12-09 v1.2 |

## 7. Límites declarados de esta medición

- **Historial git truncado:** el clon es superficial; las instantáneas (§3.2) empiezan en la fecha indicada. §3.1 reconstruye el ledger desde su columna `fecha`, que puede ser corregida a mano y no prueba *cuándo* se leyó la fuente.
- **Citar no es validar:** M2/M5 cuentan referencias `F-n`, no si la cita respalda la afirmación (eso lo audita el chequeo de eco de cita del propio node, no este script).
- **Rangos 'F-a a F-b' no se expanden:** si un node cita un rango, esas fuentes cuentan como huérfanas aquí. Es deliberado: un rango no es trazabilidad por afirmación.
- **Rigor A–E es el del ledger** (juicio de `cronista`), no re-evaluado aquí.
- **Hipótesis y reglas se leen por formato** (`| **Hn** |`, `- **Cn —`). Si el node cambia de formato, las métricas de diseño caerán a 0: tomarlo como alarma de parser, no como pérdida de conocimiento.
- **Uso externo, medición joven y autodeclarada:** desde 2026-10-04 `impacto.json` cuenta preguntas reales a Mu, valoraciones ¿te sirvió? y decisiones que las personas dicen haber tomado con Mu (artefacto + `impacto_manual.jsonl`). Prueba uso, no que la decisión fuera buena; solo mide a quien usa el artefacto o lo declara.
- **Wikilinks se cuentan en todo el texto del node**, no solo en `## Conexiones`.

---
*Visor interactivo: `research/grafo/grafo.html` · grafo crudo: `grafo.json` · serie: `historial.jsonl`.*
