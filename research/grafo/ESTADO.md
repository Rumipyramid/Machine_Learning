# 🕸️ Grafo del segundo cerebro — ESTADO

*Generado: 2026-12-31 por `research/grafo/build_grafo.py` (determinista, sin LLM). No editar a mano: se regenera. Definiciones: `METRICAS.md`.*

> **Transparencia:** cada cifra de este reporte sale de contar archivos del repo. Lo que no se puede medir está listado en §7. Un número alto aquí significa *más material y mejor enlazado*, **no** que el conocimiento sea *verdadero* ni que haya tenido impacto fuera del repo.

## 1. Estado actual (qué hay)

| Capa | Cantidad | Detalle |
|---|---|---|
| Nodes (`_nodes/`) | 40 | 12,126 líneas |
| Outputs (`_outputs/`) | 5 | derivan de nodes: 5 de 5 citan algún node |
| Fuentes en el ledger | 1543 | 🟢A 492 · 🔵B 296 · 🟡C 378 · 🟠D 308 · 🔴E 51 · otras/sin clasificar 18 |
| Aristas wikilink (node→node) | 318 | recíprocas: 318 de 318 (100%) |
| Fuentes citadas por ≥1 node | 1495 de 1543 | 97% del ledger; **48 viven solo en el ledger** |
| Fuentes citadas por ≥2 nodes (transversales) | 242 | evidencia reutilizada entre temas |
| **Grafo semántico** (relaciones extraídas) | 1227 de 1543 fuentes (80%) | 2527 relaciones · 139 barridos · detalle en `relaciones/RELACIONES.md` |
| Componentes conexas del grafo de nodes | 1 | grafo conexo |

## 2. Segundo cerebro de DISEÑO (índice `tendencias-diseno-innovacion`, los cuatro nodos que lo heredaron y los nodos de dominio `diseno-*`)

| Indicador | Valor | Cómo leerlo |
|---|---|---|
| Iteraciones de bitácora | 10 (2026-07-26, 2026-07-29, 2026-08-02, 2026-10-02, 2026-10-12, 2026-12-11) | cuántas veces se confrontó el node |
| Tamaño | 2,438 líneas | crecimiento ≠ calidad; ver trazabilidad |
| Fuentes citadas explícitamente | 534 | F-n individuales dentro del node |
| …de rigor A/B | 275 (51%) | solidez de la base |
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
| `conducta-humano-ia` | 30 | 0.049 | ✅ |
| `proyecto-back-to-basics-ffvv-vida` | 19 | 0.035 | ✅ |
| `convergencia-psicologia-economia-ia` | 12 | 0.019 | ✅ |
| `fenomenos-psicologicos` | 10 | 0.015 | ✅ |
| `behavioral-design-estado-disciplina` | 9 | 0.016 | ✅ |
| `evaluacion-calidad-agentes-conversacionales-ia` | 8 | 0.015 | ✅ |
| `material-visual-venta-consultiva` | 8 | 0.015 | ✅ |
| `mecanismos-seguros-salud` | 7 | 0.012 | ✅ |
| `seguros-comportamiento-mundo-peru` | 6 | 0.01 | ✅ |
| `glosario-seguro-vida-peru` | 4 | 0.007 | ✅ |
| `transicion-venta-fria-a-opt-in` | 4 | 0.007 | ✅ |
| `glosario-seguro-salud-peru` | 3 | 0.006 | ✅ |
| `palancas-captura-valor-seguros` | 3 | 0.005 | ❌ sin enlace |
| `salud-colectiva-que-funciona` | 3 | 0.005 | ❌ sin enlace |
| `fenomeno-el-nino-impacto-personas` | 2 | 0.003 | ❌ sin enlace |
| `modelo-salud-ia-farmacias-peru` | 2 | 0.003 | ✅ |
| `carga-administrativa-seguros-salud` | 1 | 0.002 | ❌ sin enlace |
| `modelo-personas-sinteticas` | 1 | 0.002 | ✅ |
| `conciencia-cuantica` | 0 | 0.0 | ❌ sin enlace |
| `futuro-asesores-seguros-venta-digital` | 0 | 0.0 | ✅ |
| `lealtad-gamificacion-recompensas-retail` | 0 | 0.0 | ✅ |
| `matriz-productos-vida-rimac` | 0 | 0.0 | ❌ sin enlace |
| `recomendaciones-acciones-2026` | 0 | 0.0 | ❌ sin enlace |
| `rentabilidad-modelos-seguros` | 0 | 0.0 | ❌ sin enlace |
| `retencion-cuentas-corporativas-salud` | 0 | 0.0 | ❌ sin enlace |
| `salud-colectiva-latam-mercado` | 0 | 0.0 | ❌ sin enlace |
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
| 2026-12-14 | 52 | 1305 | 31 | █████████████ |
| 2026-12-15 | 3 | 1308 | 3 | █ |
| 2026-12-16 | 3 | 1311 | 3 | █ |
| 2026-12-17 | 2 | 1313 | 1 | █ |
| 2026-12-18 | 2 | 1315 | 2 | █ |
| 2026-12-19 | 5 | 1320 | 4 | █ |
| 2026-12-20 | 6 | 1326 | 4 | ██ |
| 2026-12-21 | 6 | 1332 | 1 | ██ |
| 2026-12-22 | 6 | 1338 | 2 | ██ |
| 2026-12-23 | 6 | 1344 | 5 | ██ |
| 2026-12-24 | 45 | 1389 | 14 | ███████████ |
| 2026-12-25 | 69 | 1458 | 37 | █████████████████ |
| 2026-12-26 | 4 | 1462 | 3 | █ |
| 2026-12-27 | 6 | 1468 | 2 | ██ |
| 2026-12-28 | 67 | 1535 | 43 | █████████████████ |
| 2026-12-30 | 5 | 1540 | 4 | █ |
| 2026-12-31 | 3 | 1543 | 3 | █ |

### 3.2 Instantáneas por git (estado completo del grafo en cada día con commits)

*Fuente: `git show` de cada commit. **El clon es superficial (shallow)**: el historial verificable empieza en 2026-06-21; antes de eso solo vale §3.1.*

| Fecha | Commit | Fuentes | Nodes | Outputs | Wikilinks | Fuentes citadas | Diseño: líneas | H abiertas | H resueltas | Reglas |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-21 | `37d2429` | 0 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-06-22 | `4c15334` | 5 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-06-25 | `493a06e` | 15 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-12 | `d1b3f1c` | 27 | 0 | 0 | 0 | 0 | – | – | – | – |
| 2026-07-19 | `b91d071` | 171 | 9 | 0 | 29 | 95 | – | – | – | – |
| 2026-07-20 | `b545ba3` | 179 | 9 | 0 | 29 | 108 | – | – | – | – |
| 2026-07-22 | `160b09e` | 202 | 10 | 0 | 35 | 136 | – | – | – | – |
| 2026-07-23 | `78584ad` | 228 | 11 | 1 | 44 | 154 | – | – | – | – |
| 2026-07-24 | `2e2bb24` | 235 | 13 | 1 | 52 | 162 | – | – | – | – |
| 2026-07-26 | `e23f6bd` | 328 | 14 | 1 | 64 | 242 | – | – | – | – |
| 2026-07-28 | `1a68c70` | 379 | 15 | 2 | 68 | 264 | – | – | – | – |
| 2026-07-29 | `ef3a2a3` | 398 | 15 | 2 | 68 | 283 | – | – | – | – |
| 2026-08-02 | `725dbf0` | 468 | 15 | 2 | 69 | 352 | 1800 | 19 | 12 | 22 |
| 2026-08-05 | `4f03b8d` | 468 | 15 | 4 | 69 | 352 | 1800 | 19 | 12 | 22 |
| 2026-10-03 | `d14be3a` | 528 | 16 | 4 | 84 | 423 | 1948 | 17 | 17 | 22 |
| 2026-10-07 | `5537e05` | 800 | 19 | 5 | 116 | 694 | 2001 | 15 | 20 | 22 |
| 2026-10-15 | `29c5195` | 845 | 20 | 5 | 124 | 738 | 2002 | 15 | 20 | 22 |
| 2026-11-30 | `d539dee` | 1114 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-05 | `16f064d` | 1117 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-06 | `7cfee77` | 1119 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-07 | `5bd2912` | 1123 | 31 | 5 | 238 | 1084 | 1125 | 16 | 20 | 22 |
| 2026-12-08 | `c41954a` | 1200 | 31 | 5 | 238 | 1158 | 1125 | 16 | 20 | 22 |
| 2026-12-09 | `2b96550` | 1223 | 32 | 5 | 250 | 1178 | 1128 | 16 | 20 | 22 |
| 2026-12-10 | `8e18367` | 1244 | 32 | 5 | 250 | 1197 | 1129 | 7 | 29 | 22 |
| 2026-12-11 | `daa35e6` | 1247 | 32 | 5 | 250 | 1197 | 1129 | 7 | 29 | 22 |
| 2026-12-12 | `d8b14d2` | 1250 | 32 | 5 | 250 | 1197 | 1129 | 7 | 29 | 22 |
| 2026-12-14 | `2e883c7` | 1305 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-15 | `0fdffa1` | 1308 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-16 | `4fab2cf` | 1311 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-17 | `3822a3c` | 1313 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-18 | `a7fad30` | 1315 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-19 | `1173ef3` | 1320 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-20 | `cfd8f0c` | 1326 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-21 | `2b92ba7` | 1332 | 33 | 5 | 254 | 1245 | 1129 | 7 | 29 | 22 |
| 2026-12-22 | `54539f4` | 1338 | 33 | 5 | 254 | 1247 | 1129 | 7 | 29 | 22 |
| 2026-12-23 | `2238d62` | 1344 | 33 | 5 | 254 | 1250 | 1129 | 7 | 29 | 22 |
| 2026-12-24 | `523a563` | 1391 | 34 | 5 | 262 | 1293 | 1129 | 7 | 29 | 22 |
| 2026-12-25 | `4e8df00` | 1458 | 36 | 5 | 278 | 1362 | 1135 | 7 | 29 | 22 |
| 2026-12-26 | `4e0be08` | 1462 | 36 | 5 | 278 | 1364 | 1135 | 7 | 29 | 22 |
| 2026-12-27 | `721ce4d` | 1468 | 36 | 5 | 278 | 1367 | 1135 | 7 | 29 | 22 |
| 2026-12-28 | `89dcebe` | 1535 | 36 | 5 | 278 | 1433 | 1135 | 7 | 29 | 22 |
| 2026-12-30 | `c02e3f9` | 1540 | 36 | 5 | 278 | 1436 | 1135 | 7 | 29 | 22 |
| 2026-12-31 | `d0017d1` | 1543 | 40 | 5 | 318 | 1495 | 2438 | 7 | 29 | 22 |

*(Se omiten los días sin cambio en estas columnas.)*

## 4. Métricas de impacto (definidas en `METRICAS.md`)

| Métrica | Valor | Qué dice | Qué NO dice |
|---|---|---|---|
| M1 Base sólida (A+B / ledger) | 51% | proporción de evidencia primaria/oficial | no que el hallazgo sea cierto |
| M2 Cobertura de citación | 97% | cuánto del ledger sostiene algún node | un node puede citar mal |
| M3 Reciprocidad de enlaces | 100% | cumplimiento de la regla 5 de `alma.md` | calidad del enlace |
| M4 Falsabilidad ejercida (diseño) | 75% | el node confronta, no solo acumula | que las pruebas fueran rigurosas |
| M5 Trazabilidad de reglas (diseño) | 100% | las reglas se apoyan en fuentes | que la fuente sea la correcta |
| M6 Integración (diseño↔resto) | 17/27 nodes enlazados; 18 comparten evidencia | el diseño informa a los demás temas | uso real por personas |
| M7 Lectura profunda (Lobo) | 437 fuentes leídas = 28% del ledger (2 con texto completo); 436 casos en 24 heurísticas madre | el cerebro se relee, no solo crece | que las intuiciones sean correctas |
| M8 Uso externo (`impacto.json`) | 79 preguntas · 2 personas · 8 valoradas (88% útiles) · 2 decisiones | Mu se usa fuera del repo | que las decisiones fueran buenas (son autodeclaradas) |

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
| `fenomenos-psicologicos` | 589 | 126 | 121 | 11/11 | 2026-12-31 | 2026-12-31 v1.0 |
| `convergencia-psicologia-economia-ia` | 269 | 125 | 53 | 14/14 | 2026-12-31 | 2026-12-31 v1.0 |
| `conducta-humano-ia` | 380 | 111 | 56 | 13/13 | 2026-12-31 | 2026-12-31 v1.1 |
| `interfaces-decision-usuario` | 404 | 100 | 77 | 16/16 | 2026-12-31 | 2026-12-31 v1.0 |
| `valor-diseno-innovacion-negocio` | 696 | 92 | 37 | 10/10 | 2026-12-31 | 2026-12-31 v1.0 |
| `ia-trabajo-diseno` | 703 | 90 | 30 | 8/8 | 2026-12-31 | 2026-12-31 v1.0 |
| `diseno-estrategico-organizacional` | 239 | 81 | 35 | 4/4 | 2026-12-31 | 2026-12-31 v1.0 |
| `diseno-producto-digital` | 194 | 80 | 44 | 10/10 | 2026-12-31 | 2026-12-31 v2.0 |
| `fenomeno-el-nino-impacto-personas` | 506 | 80 | 52 | 6/6 | 2026-12-28 | 2026-12-28 v1.1 |
| `conciencia-cuantica` | 352 | 72 | 36 | 3/3 | 2026-10-10 | 2026-10-10 v1.0 |
| `mecanismos-seguros-salud` | 399 | 71 | 40 | 16/16 | 2026-12-31 | 2026-12-31 v1.2 |
| `seguros-comportamiento-mundo-peru` | 527 | 70 | 36 | 22/22 | 2026-12-31 | 2026-12-31 v1.1 |
| `mercado-diseno-innovacion` | 409 | 66 | 23 | 10/10 | 2026-12-31 | 2026-12-31 v1.0 |
| `tendencias-diseno-innovacion` | 226 | 58 | 29 | 12/12 | 2026-12-31 | 2026-12-31 v6.0 |
| `modelo-salud-ia-farmacias-peru` | 708 | 55 | 36 | 8/8 | 2026-12-31 | 2026-12-31 v1.0 |
| `diseno-servicios-politicas-salud` | 102 | 45 | 23 | 7/7 | 2026-12-31 | 2026-12-31 v1.0 |
| `lealtad-gamificacion-recompensas-retail` | 230 | 45 | 17 | 5/5 | 2026-12-31 | 2026-12-31 v1.0 |
| `palancas-captura-valor-seguros` | 165 | 41 | 16 | 10/10 | 2026-12-31 | 2026-12-31 v1.1 |
| `salud-colectiva-latam-mercado` | 218 | 40 | 8 | 6/6 | 2026-12-25 | 2026-12-25 v1.0 |
| `transicion-venta-fria-a-opt-in` | 431 | 38 | 18 | 5/5 | 2026-12-31 | 2026-12-31 v1.0 |
| `behavioral-design-estado-disciplina` | 389 | 37 | 30 | 14/14 | 2026-12-31 | 2026-12-31 v1.1 |
| `proyecto-back-to-basics-ffvv-vida` | 987 | 34 | 30 | 16/16 | 2026-12-31 | 2026-12-31 v1.4 |
| `salud-colectiva-que-funciona` | 191 | 34 | 22 | 5/5 | 2026-12-25 | 2026-12-25 v1.0 |
| `carga-administrativa-seguros-salud` | 202 | 31 | 24 | 5/5 | 2026-12-26 | 2026-12-26 v1.0 |
| `futuro-asesores-seguros-venta-digital` | 401 | 26 | 5 | 10/10 | 2026-12-31 | 2026-12-31 v1.0 |
| `diseno-sostenibilidad-circularidad` | 67 | 23 | 13 | 4/4 | 2026-12-31 | 2026-12-31 v1.0 |
| `rentabilidad-modelos-seguros` | 105 | 22 | 7 | 9/9 | 2026-12-31 | 2026-12-31 v1.0 |
| `evaluacion-calidad-agentes-conversacionales-ia` | 259 | 17 | 11 | 4/4 | 2026-12-31 | 2026-12-31 v1.0 |
| `material-visual-venta-consultiva` | 382 | 17 | 12 | 10/10 | 2026-12-31 | 2026-12-31 v1.1 |
| `retencion-cuentas-corporativas-salud` | 148 | 17 | 6 | 4/4 | 2026-12-25 | 2026-12-25 v1.0 |
| `diseno-producto-fisico-industrial` | 58 | 16 | 11 | 4/4 | 2026-12-31 | 2026-12-31 v1.0 |
| `diseno-espacios-ciudad` | 87 | 15 | 10 | 4/4 | 2026-12-31 | 2026-12-31 v1.0 |
| `diseno-social-participativo` | 59 | 14 | 9 | 3/3 | 2026-12-31 | 2026-12-31 v1.0 |
| `recomendaciones-acciones-2026` | 72 | 11 | 2 | 3/3 | 2026-11-30 | 2026-11-30 v1.0 |
| `glosario-seguro-vida-peru` | 228 | 10 | 6 | 5/5 | 2026-12-31 | 2026-12-31 v1.0 |
| `glosario-seguro-salud-peru` | 207 | 9 | 5 | 6/6 | 2026-12-31 | 2026-12-31 v1.0 |
| `venta-vida-digital-hibrida-latam` | 239 | 8 | 4 | 5/5 | 2026-12-31 | 2026-12-31 v1.0 |
| `modelo-personas-sinteticas` | 94 | 6 | 6 | 8/8 | 2026-12-31 | 2026-12-31 v1.5 |
| `innovacion-evidencia` | 17 | 0 | 0 | 1/1 | 2026-12-31 | 2026-12-31 v2.0 |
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
