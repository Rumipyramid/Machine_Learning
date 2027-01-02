# 00 — Hub de investigación (research/) — Rumipyramid/Machine_Learning

*Mapa maestro de los documentos de conocimiento del proyecto. Última actualización: 2026-12-09.*

Este archivo es el **índice vivo** de `research/`: la vista **global** de qué está vigente y qué
deriva de qué. Como `_nodes/` es plano (sin carpetas por tema), la navegación no la dan las
carpetas: la dan este `alma.md` y la vista **local** de cada node, en su sección
`## Conexiones`.

> **Alcance de este hub**: cubre el conocimiento de investigación de `research/` (seguros, salud,
> Perú). **No** cubre `research/personas/` (subsistema de código del generador de personas
> sintéticas — schema JSON + matriz + scripts, ya estructurado y referenciado en `CLAUDE.md`) ni
> `research/updates/` (reportes quincenales, ya estructurado y auto-indexado en `CLAUDE.md`) —
> con una excepción declarada: `_nodes/modelo-personas-sinteticas.md` cuenta la historia
> *conceptual* del modelo (que no vivía en un solo doc) sin mover ni duplicar el código/schema,
> que sigue exactamente donde estaba.

---

## Reglas de gestión (las cinco consignas)

**1. Una fuente de verdad por tema.** Cada tema es un solo node en `_nodes/`. No se duplica
contenido entre nodes.

**2. Versionado solo por cambio estructural.** La versión sube solo ante un cambio de fundamento
(premisa, modelo, arquitectura, alcance). Lo incremental solo actualiza la fecha.

**3. Hub como mapa.** Este archivo es el único lugar donde se ve qué nodes están vigentes, cuándo
se actualizaron y qué output deriva de cuáles.

**4. Los outputs citan sus nodes-fuente.** "Basado en `node.md` (versión del YYYY-MM-DD)" + citas
por afirmación cuando corresponda.

**5. Conexiones explícitas y recíprocas en wikilinks.** Cada node cierra con `## Conexiones`
(`[[...]]`, con alias). Si A enlaza a B, B enlaza a A.

---

## Estructura de carpetas

| Ruta | Contenido |
|---|---|
| `alma.md` | Este índice vivo (raíz de `research/`) |
| `_nodes/` | Todo el conocimiento, plano, un `.md` por tema (kebab-case) |
| `fuentes/codice.md` | Ledger de `cronista` (se consulta con `/codice`) — bibliografía compartida de todos los nodes, citada por ID (`F-n`). No se movió a `_nodes/` porque `cronista` referencia esta ruta en su propio SKILL.md y en las 235+ filas existentes. |
| `personas/` | Subsistema de código del modelo de personas sintéticas (`lapuerta`) — fuera del alcance de este hub, ver `CLAUDE.md` |
| `updates/` | Reportes quincenales de fortalecimiento del modelo — fuera del alcance de este hub, ver `CLAUDE.md` |
| `lobo/opinion_experto.md` | Opinión de negocio acumulada del skill `lobo`, refinada diariamente contra el ledger de `cronista` — subsistema con su propia lógica de confianza/tope, fuera del alcance de este hub, ver `CLAUDE.md` |
| `yopersona/perfil.md` | Perfil profesional del usuario (CV) — fuente de verdad para cartas de presentación y asesoría de carrera, fuera del alcance de este hub, ver `CLAUDE.md` |

`_nodes/` es plano: nada de subcarpetas por tema.

---

## Nodes vigentes

> 🔒 **Privacidad RIMAC (2026-12-09).** Dos nodos son internos de RIMAC enteros (`proyecto-back-to-basics-ffvv-vida`, `matriz-productos-vida-rimac`) y siete tienen secciones internas. Están etiquetados y listados en `research/fuentes/privacidad_rimac.md`; Mu solo los usa con el código del ojo.

| Documento | Tema | Última actualización | Versión |
|---|---|---|---|
| `_nodes/seguros-comportamiento-mundo-peru.md` | Comportamiento, percepción y mercado global de seguros (Mundo vs. Perú) | 2026-12-31 | v1.1 · **2026-12-11 (/trinidad):** §3.10 mercado peruano al cierre de 2026 — primas casi planas (sin dato oficial del 3T), utilidad +13% a setiembre concentrada en Pacífico y sostenida por inversiones, provisiones por El Niño en el 3T, el 'CAGR ~12%' es una proyección de Mordor y deja de usarse como dato, sin encuesta de confianza nueva; F-1227 a F-1239, S-4 a S-6 · **2026-11-30:** contraste de alcance en confianza con estudios de APESEG (F-1115) · **2026-12-08:** cifras en disputa resueltas en el informe original: confianza 25% (plena 4%) y desconfianza 48% (SBS 2023, F-1), causa principal "no cumplen el servicio"; Mapfre Perú 1T 2026 con ratio combinado de 102,4% confirmado (F-1128 a F-1131) · ***§3.9 actualización Perú (2026-10-02)**: primas S/24.034 M (+8,3%), penetración 2,01% estimada, Res. SBS 01923-2026, multas Indecopi; F-482 a F-486* · *2026-10-02: §3.9 ampliada (1S 2026 +1,1% sin verificar, Rímac −40% en el 2T, Mapfre ratio combinado 102,4%, penetración reconciliada, PL 08488); F-504 a F-508* · **2026-10-03:** lectura a fondo por resúmenes oficiales (F-6, F-9, F-484, F-504, F-506, F-508): matiz a la Res. SBS 01923-2026, PL 08488 con dictamen en comisión (dic-2025), 'explicar más no basta'; 2026-12-31: lectura a fondo de F-1655 a F-1660 (aportes de El Lobo); 2026-12-31: 14 fuente(s) del registro enlazadas | · **2026-12-25:** resumen ejecutivo rehecho para que diga lo que el nodo dice hoy (pedido de Alejandro tras la revisión de El Santo).
| `_nodes/glosario-seguro-salud-peru.md` | Glosario de términos de seguro de salud en lenguaje claro (Perú) | 2026-12-31 | v1.0; 2026-12-31: 3 fuente(s) del registro enlazadas |
| `_nodes/modelo-salud-ia-farmacias-peru.md` | Modelo de triage con IA + farmacias + atención humana (Perú): investigación, RE-AIM, estrategias de testeo | 2026-12-28 | v1.0 (revisión profunda de F-36/F-40/F-41/F-42 (2026-07-29): factor dominante de automedicación OR=29, ventana de adopción de telesalud, safety vs. exact-match en Omaolo; revisión profunda de F-43/F-44/F-50/F-53/F-54 (2026-08-05): por qué falla el symptom-checker japonés, el argumento relacional de por qué precisión≠outcome, el defecto metodológico exacto de Babylon, y dos correcciones de cita/autoría — F-53→Holtrop et al. 2021, F-54→Garner 2022; revisión profunda de F-55/F-56/F-57/F-58/F-59 (2026-08-12, §4 estrategias de testeo): E1 silent trial sin guías formales todavía y caso de colapso de AUC 0.90→0.50 por distribution shift; E2 resultados reales del ejemplo de Curran tipo 2 (Cully et al. 2017: 50% vs 32.8% de respuesta, efecto modesto y desigual por subgrupo) + corrección de autoría F-55 (Cully, no "Bauer"); E3 el stepped-wedge está en mayor riesgo de sesgo que el paralelo-CRT según Hemming & Taljaard y su ventaja ética es objeto de controversia académica activa (Kotz et al. 2012 vs. Mdege et al. 2011) — tres URLs bloqueadas por el proxy de red del entorno, reconstruido vía búsqueda dirigida) · 2026-10-03: estado del PL 08488 actualizado (dictamen en comisión) · 2026-10-03: benchmark de sesgo de automatización corregido (5,2% de F-61, no 5-7% de F-60) · 2026-12-25: verificadores de síntomas y consulta virtual, F-1386 a F-1388, F-1427, F-1428 |
| `_nodes/mecanismos-seguros-salud.md` | Mecanismos de seguros de salud: presión demográfica/costo, balance financiero/rentabilidad global (incl. contraste Europa/Asia/Perú-Latam), y modelos que la navegan (global, comparativo) | 2026-12-31 | v1.2 (amplía con contraste regional del balance financiero) · ***actualización de actualidad (iteración de seguros, 2026-10-02)**: corrección de Allianz F-203, margen de salud EE.UU. recuperado en 2026, Root 92,1%, sigma 2/2026; F-477 a F-478, F-480, F-481 (y F-198), F-487* · **2026-12-25:** §2.7 PBM integradas y GLP-1, F-1407 a F-1412; 2026-12-31: 6 fuente(s) del registro enlazadas |
| `_nodes/material-visual-venta-consultiva.md` | Material visual en la venta consultiva: qué reduce la incertidumbre y facilita la elección (empírico + negocio + regulatorio; pista social sin cobertura) | 2026-12-09 | v1.1 (amplía con anclaje/regulatorio/confianza; aplicada a flyers Vida Ahorro) · **2026-10-03:** corregido el respaldo de F-123 (pictograma > texto, evidencia débil; 'frecuencia > porcentaje' queda sin fuente) |
| `_nodes/transicion-venta-fria-a-opt-in.md` | Cómo transicionan las organizaciones de venta fría a venta opt-in (seguros y sectores análogos): disparadores, impacto en volumen, tácticas puente | 2027-01-01 | v1.0; 2026-12-31: 7 fuente(s) del registro enlazadas |
| `_nodes/evaluacion-calidad-agentes-conversacionales-ia.md` | Escalas y frameworks para medir la calidad de un agente/chatbot de IA (usabilidad, métricas técnicas RAG, específicos de banca/seguros) | 2026-12-09 | v1.0 |
| `_nodes/behavioral-design-estado-disciplina.md` | Estado del behavioral design como disciplina/mercado + checklist para ser los mejores (seguros/Rimac) | 2026-12-31 | v1.1 (revisión profunda de F-23: UBI es RCT preregistrado con efecto sostenido en seguimiento, pero valida feedback+incentivo, no pricing dinámico real); 2026-12-28: lectura a fondo de F-1639 a F-1654: marcos clásicos y equipos de referencia; 2026-12-31: 9 fuente(s) del registro enlazadas |
| `_nodes/modelo-personas-sinteticas.md` | Cómo funciona y se calibra el modelo `lapuerta` (27 variables, v1.5) — excepción declarada de alcance, no mueve el código | 2026-12-31 | v1.5 (2026-12-09: correlaciones vehículo/confianza/laboral, composicion_hogar + experiencia_siniestro, entrevistas LLM independientes en paralelo, reglas probabilísticas con origen y rediseño brutalista); 2026-12-31: 2 fuente(s) del registro enlazadas |
| `_nodes/futuro-asesores-seguros-venta-digital.md` | ¿Desaparecerán los asesores de seguros? Automatización, venta 100% digital y el rol del intermediario (empírico + social + negocio); §3.7 amplía con casos de éxito comercial verificable en venta de vida 100% digital (Ethos, Bowtie) | 2026-12-25 | v1.0 (amplía §3.7, sin bump — afina la tesis, no la cambia) |
| `_nodes/proyecto-back-to-basics-ffvv-vida.md` | Proyecto Back to Basics — FFVV Vida Individual (RIMAC): conocimiento construido — Modelo de Experiencia de Venta Vida (deck al VP, Dx1-Dx3), mapa sistémico AS IS (9 frentes / 4 hallazgos operativos), estrategias de contacto (DS 016), playbook del asesor, encuesta a 19 asesores + Taller de Manejo de Objeciones, Universidad Vida, backlog Espejo/Transformación (ramo AMI), cruce con evidencia/tesis del Lobo, Plan Piloto de validación (10 asesores), plan puente sin IA (acta 7-oct) | 2026-12-09 | v1.4 (deck low-fi para Milagros: origen del pedido, regla metodológica, hallazgos previos, evidencia McKinsey nueva, datos primarios de diagnóstico, alcance nuevo AMI, Felipe como colaborador no listado antes) |
| `_nodes/matriz-productos-vida-rimac.md` | Matriz de productos Vida RIMAC: catálogo de 3(+1) productos reales (VFP, Plan Vida Flexible, Vida Contigo, Vida Temporal Total), coberturas/addons, trazabilidad de fuentes y niveles de confianza — VCD digital/Endosable digital pendientes, no confirmados | 2026-12-09 | v1.2 |
| `_nodes/glosario-seguro-vida-peru.md` | Glosario de seguro de vida en lenguaje claro — FAQ de cliente (investigación `/trinidad`: pista empírica + social + negocio) para completar el Playbook del Asesor | 2026-12-26 | v1.0 |
| `_nodes/tendencias-diseno-innovacion.md` | **Índice y criterio común del diseño** (v5.0, 2026-10-25: las iteraciones 2-9 se movieron a nodos de dominio; aquí quedan alcance, escala de madurez, hipótesis, reglas y bitácora) — antes **Node acumulativo** — Tendencias en **diseño e innovación**: qué tiene impacto tangible demostrado y qué es propuesta sin respaldo. 🎨 Diseño (producto/UX, IA, design systems, servicio, visual) + 💡 innovación (gestión de la innovación, innovation labs, difusión, ROI, insurtech). ⚠️ **Alcance ampliado y node renombrado el 2026-08-02** (antes `tendencias-diseno.md`; ver §0). Escala de madurez de evidencia, tablero de **35 hipótesis vivas**, **22 reglas de criterio** destiladas y bitácora de iteraciones | 2026-12-28 | *Iteración 10 (2026-12-11): 9 hipótesis cerradas o movidas: H32 respaldada; H19 y H34 refutadas; H1, H24, H26 y H28 parciales; H2 y H6 cerradas sin veredicto (estado nuevo); F-1300 a F-1305.* · **v4.1 (iteración 5, 2026-10-02)** — confrontación de vencimientos: H13 `respaldada` (Figma +48%, la acción no recuperó los US$33, pero por costo de IA → H32), H14 `abierta` con señales cruzadas, H33 nueva (generative UI: percepción vs. implementación), H19 sin resolver, auditoría de F-442 (UBI simulado). F-469 a F-476. · **v4.0 (iteración 4)** — 💡 **apertura del dominio de innovación y prueba de transferencia de la tesis**: el vínculo I+D→desempeño es real, pequeño y mediado igual que diseño→desempeño (F-430); 4 cadenas de eco nuevas con la misma anatomía; y un defecto **peor** que el eco — el **huérfano de cita** (F-444: las cifras de fracaso del dominio no colapsan en *ninguna* fuente) → regla **C22**. ⭐ Con dos puntos donde innovación **supera** a diseño: se autocorrige sola (F-431/F-432 desmienten el mito del "80-95% de productos que fracasan" con 83.719 SKU reales) y aporta **el único RCT preregistrado de todo el node, y es de seguros** (F-442, UBI/telemática, N=1.449). La crisis del modelo se replica pero **le ocurre a otro eslabón**: muere la función interna (labs, CVC), sobrevive el proveedor externo fusionándose (H28). 5 hipótesis nuevas (H27-H31). F-430 a F-468. · *v3.0 (iteración 3)* — **la iteración en que el node se auditó a sí mismo**: el *impuesto de verificación* que la iter. 2 celebró **no tiene fuente primaria rastreable** (6.ª cadena de eco, y la primera propia) → **H19 degradada**; **H20 `respaldada`** con 13/13 (100%) de cifras hispanohablantes de emisores anglosajones interesados, tres atribuidas a un Gartner que nunca las publicó; **H5, H10, H11, H15 → `parcial`**; **H22 reformulada** (la industria no rota cifras, las acumula); desmentido oficial de MercadoLibre vuelve contestado el caso testigo de la iter. 2. 4 hipótesis nuevas (H23-H26), 3 reglas nuevas (C19-C21), 2 corregidas (C16, C17). F-399 a F-429 · *2026-10-02: reglas C1-C22 con fuente explícita; H29 → parcial (Lemonade 2T 2026, F-509/F-510)* · *2026-10-03: §2.8 con 10 fuentes A/B nuevas (F-516 a F-525), corrección a la tesis social (evidencia causal de caída de demanda, H34)* · **5f (2026-10-03)**: §2.9 puente con 42 fuentes A/B; H7, H9 → parcial, H25 → respaldada (N4) · **5i (2026-10-03):** H22, H30 y H27 → `refutada`, H23 → `parcial`, H35 nueva; autocorrección 4/20 (20%, umbral de N5, con evidencia delgada); F-529 a F-541 · 5j 2026-10-11: recorrido del cliente en órbitas (§13.10, H36, F-880) · iter. 6 2026-10-12: ¿qué es lo más relevante hoy en diseño de producto digital y de servicios? (§14, F-881 a F-909; iter. 7 2026-10-12: diseño con efecto medido en conversión o retención, §15, F-910 a F-935; iter. 8 2026-10-12: serie de la OCDE sobre IA, productividad y trabajo, §16, F-936 a F-940; iter. 9 2026-10-12: diseño de servicios, políticas públicas y salud, §17, F-947 a F-977) · **2026-12-25:** resumen ejecutivo rehecho para que diga lo que el nodo dice hoy (pedido de Alejandro tras la revisión de El Santo). | · **2026-12-08:** premisa de la idea H8 corregida (la causa principal de desconfianza es que "no cumplen el servicio", F-1)
| `_nodes/diseno-producto-digital.md` | Diseño de producto digital: confrontaciones de hipótesis (iteraciones 2, 3 y 5), lo más relevante en producto digital (6) y efecto medido en conversión y retención (7); §18 experimentos de conversión y retención en seguros, finanzas y Perú (/trinidad 2026-12-28, F-1556 a F-1566). Separado del nodo de diseño sin cambiar contenido | 2026-12-28 | v1.0 (separación); 2026-12-28: lectura a fondo de F-1556 a F-1566 |
| `_nodes/innovacion-evidencia.md` | Innovación: qué gestión de la innovación tiene impacto medido (iteración 4) y la serie de la OCDE sobre IA, productividad y trabajo (8). Separado del nodo de diseño | 2026-10-25 | v1.0 (separación) |
| `_nodes/diseno-servicios-politicas-salud.md` | Diseño de servicios, políticas públicas y salud (iteración 9). Separado del nodo de diseño | 2026-12-25 | v1.0 (separación) |
| `_nodes/diseno-estrategico-organizacional.md` | Diseño estratégico y organizacional: valor del diseño para la empresa, madurez, design thinking corporativo (/trinidad) | 2026-12-25 | v1.0 · F-986 a F-996 · **2026-12-08:** iteración 2 (/trinidad) sobre relevancia actual del diseño estratégico: experimentar temprano y dirección que sabe de diseño, polarización cúpula/capa media; F-1132 a F-1155 · **2026-12-14:** iteración 3 (/trinidad cola) "qué es lo más relevante hoy en diseño": orden de cinco cambios con su nivel de evidencia, transversal a los dominios; F-1320 a F-1341, S-7 a S-11 · **2026-12-25:** capacidad de diseño de producto y ventas, F-1419 y F-1421 (F-1423 retractado) |
| `_nodes/diseno-producto-fisico-industrial.md` | Diseño de producto físico e industrial: empaque, seguridad, ergonomía, dispositivos médicos (/trinidad) | 2026-12-23 | v1.0 · F-997 a F-1010 |
| `_nodes/diseno-espacios-ciudad.md` | Diseño de espacios, arquitectura y ciudad: espacio público, oficinas, hospitales, sucursales (/trinidad) | 2026-10-25 | v1.0 · F-1011 a F-1025 |
| `_nodes/diseno-sostenibilidad-circularidad.md` | Diseño para la sostenibilidad y la circularidad: ecodiseño, reparación, efecto rebote, greenwashing (/trinidad); diseño de la elección: opción verde por defecto, etiquetas, índice de reparabilidad (/seeker 2026-12-09) | 2026-12-09 | v1.0 · F-1026 a F-1040 · F-1195 a F-1201 |
| `_nodes/diseno-social-participativo.md` | Diseño social, participativo y especulativo: co-diseño, diseño con comunidades, diseño de futuros (/trinidad) | 2026-10-25 | v1.0 · F-1041 a F-1053 |
| `_nodes/rentabilidad-modelos-seguros.md` | Modelos de seguros rentables: telemática, paramétricos, reaseguro, embedded, riesgo reputacional de la IA en siniestros. Rescatado del registro de fuentes (/trinidad 2026-07-06 nunca se había guardado como nodo) | 2026-12-31 | v1.0 (rescate); 2026-12-31: lectura a fondo de F-1661; 2026-12-31: 2 fuente(s) del registro enlazadas |
| `_nodes/recomendaciones-acciones-2026.md` | Foto fechada (julio 2026) de recomendaciones de acciones en EE.UU. y la BVL, separadas por tipo de evidencia; no es asesoría. Rescatado del registro de fuentes (/trinidad 2026-07-23) | 2026-11-30 | v1.0 (rescate · 2026-11-30: verificación de ingresos primarios 2026 de NVIDIA, F-1114) |
| `_nodes/conducta-humano-ia.md` | Conducta humano-IA: confianza, sobre-confianza, adulación, persuasión y descarga cognitiva; tablero HC1-HC8; §2.12 IA en finanzas personales y su supervisión (OCDE, F-941 a F-945); §2.14 ¿la IA reemplaza al buscador? (/trinidad 2026-12-28, F-1620 a F-1638) | 2027-01-02 | v1.1 (iteración 2: pistas social y de negocio/legal, búsqueda adversarial; reglas CH1-CH2; HC9-HC10) · **2026-10-03:** lectura a fondo de persuasión: F-488 en *Science* (HC2 → parcial), cifra +81,7% reatribuida a Salvi (F-542), RP4 resuelta como alcance distinto · 2026-10-11: §2.11 delegar en la IA (viajes, F-876 a F-879) e idea en prueba HC11 · **2026-12-25:** resumen ejecutivo rehecho para que diga lo que el nodo dice hoy (pedido de Alejandro tras la revisión de El Santo).; 2026-12-28: lectura a fondo de F-1620 a F-1638 (IA y buscadores); 2026-12-29: corrección de F-1621, F-1623 y F-1624 | · **2026-12-08:** §2.13 adulación de la IA y cambio real de conducta (/trinidad iter. 3), F-1156 a F-1194
| `_nodes/venta-vida-digital-hibrida-latam.md` | Venta de seguros de vida en LATAM (Brasil, Chile, Colombia; excluye Perú): modelo digital vs. híbrido vs. tradicional y cómo performa cada uno — extensión regional de `futuro-asesores-seguros-venta-digital.md` | 2026-12-09 | v1.0 |
| `_nodes/fenomeno-el-nino-impacto-personas.md` | Fenómeno El Niño: impacto en la vida de las personas — evidencia cuanti y cualitativa (empírica + social + negocio), Perú primero, con coyuntura del Niño Costero extraordinario 2026-27 y §8 oportunidades para RIMAC | 2026-12-28 | v1.1 (`/trinidad` iter. 1-2; F-742 a F-801; 2026-12-28: hasta cuándo dura El Niño 2026-27, F-1590 a F-1605); 2026-12-28: lectura a fondo de F-1590 a F-1605 |
| `_nodes/convergencia-psicologia-economia-ia.md` | Convergencia psicología + economía + IA (`/trinidad`: empírica + social + negocio): LLMs como sujetos simulados y sus fallas, modelos fundacionales de cognición (Centaur), sesgos en la IA, agentes como actores económicos, encuestados sintéticos como negocio; implicaciones para `lapuerta` (§6); tablero PE1-PE8 | 2026-12-27 | v1.0 (iteración 1; F-543 a F-645 + F-1112/F-1113 sobre Centaur en *PNAS* y PsyArXiv, todo leído por resumen) |
| `_nodes/fenomenos-psicologicos.md` | **Capa transversal** — Fenómenos psicológicos clásicos y su estado de replicación (44): influencia social (Asch, Milgram, Stanford, espectador, disonancia), percepción (tiempo, bouba/kiki, color-emoción, Gestalt, cegueras de atención), cognición encarnada y priming, juicio y memoria (pico-final, dotación, aversión a la pérdida, señuelo, anclaje); reglas RF1-RF6, preguntas PF1-PF6 | 2026-12-31 | v1.0 (F-647 a F-741 + F-978 a F-985 (2026-10-25: Asch y pico-final contrastados; pico-final baja a "replicado con matices"), leído por resumen; todo en el grafo semántico); 2026-12-31: lectura a fondo de F-1662; 2026-12-31: 9 fuente(s) del registro enlazadas |
| `_nodes/conciencia-cuantica.md` | Conciencia cuántica (`/trinidad`: empírica + social + negocio): Orch-OR, decoherencia, Gran Sasso, anestesia y microtúbulos, Fisher, *quantum cognition* como otra cosa; circulación mediática y misticismo cuántico; financiamiento, sensores OPM-MEG y sanciones; escala de evidencia y CQ1-CQ5 | 2026-10-10 | v1.0 (F-802 a F-875, leído por resumen; pista empírica en el grafo semántico) |
| `_nodes/lealtad-gamificacion-recompensas-retail.md` | Gamificación, recompensas y lealtad en retail (`/trinidad`: empírica + social + negocio): catálogo de 31 intervenciones con diseño, método y efecto; solo 1 experimento fuerte de gamificación; sin evidencia causal en LatAm; F-1066 a F-1110 (renumeradas desde F-802 a F-846 al reconciliar N6) | 2027-01-02 | v1.0; 2026-12-31: 1 fuente(s) del registro enlazadas |
| `_nodes/palancas-captura-valor-seguros.md` | Palancas de captura de valor en una aseguradora: renovación de cuentas corporativas, conocimiento compartido, comunicación de cambios a la primera línea, autoatención, pago automático, propuestas por segmento, copilotos de IA, ecosistemas y servicio y portales para el corredor (§6) (`/trinidad`) | 2026-12-31 | v1.1 · F-1206 a F-1224 · S-1 a S-3 · §6: F-1485, F-1486, F-1515 a F-1526; 2026-12-31: 1 fuente(s) del registro enlazadas |
| `_nodes/carga-administrativa-seguros-salud.md` | Carga administrativa en seguros de salud: cuánto cuesta el trámite (inscripción, renovación, acreditación, autorizaciones, cobros) y qué lo reduce con efecto medido — inscripción y renovación automáticas, avisos simples, plazos, trámite electrónico, auditorías de sludge; regulación en Perú (ACREDITA SALUD), Brasil, EE. UU. y Chile | 2026-12-26 | v1.0 · F-1472 a F-1484 · F-1487 a F-1502 |
| `_nodes/retencion-cuentas-corporativas-salud.md` | Retención de cuentas corporativas de salud: por qué renuevan o se van las pólizas de grupo y las EPS — costo de cambio e inercia, cotización del rival, incentivos del corredor, relación y servicio entre empresas, renovación de EPS en Perú | 2027-01-01 | v1.0 · F-1503 a F-1512 · F-1514 |
| `_nodes/salud-colectiva-que-funciona.md` | Salud colectiva (seguro de salud de grupo, EPS y programas del empleador): qué funciona con efecto medido — bienestar corporativo (ensayos de Illinois y BJ's), manejo de crónicos y navegación, diseño del plan (redes, copagos, deducibles, telemedicina), retención de pólizas de grupo y contexto peruano (`/trinidad cola`, pedido desde Mu) | 2026-12-25 | v1.0 · F-1360 a F-1385 · S-12 a S-14 |
| `_nodes/salud-colectiva-latam-mercado.md` | Seguros de salud colectiva y empresariales en Latinoamérica: cómo funcionan por país (Brasil, México, Colombia, Chile, Perú, Argentina), cómo hacen eficiente la operación (red propia, redes cerradas, IA, gestión de alto costo), retos (costo médico ~10% anual, margen técnico delgado, cuentas chicas, judicialización) y prensa por país (`/trinidad`, pedido del usuario) | 2026-12-25 | v1.0 · F-1432 a F-1471 (dos repetidas fusionadas) · F-1489 · F-1513 · S-15 a S-22 |

---

## Outputs activos

| Output | Construido sobre (nodes) | Última actualización | Estado |
|---|---|---|---|
| `_outputs/back-to-basics-presentacion-milagros-2026-07-23.md` — afirmaciones fortalecidas + estructura de deck para presentar Back to Basics (FFVV Vida Individual) | `transicion-venta-fria-a-opt-in`, `behavioral-design-estado-disciplina`, `material-visual-venta-consultiva`, `futuro-asesores-seguros-venta-digital`, `seguros-comportamiento-mundo-peru`, `proyecto-back-to-basics-ffvv-vida` | 2026-11-30 | `al día` (2026-11-30: actualizadas las citas corregidas F-123, F-191, F-80 y F-145, métricas 2T 2026 de Lemonade F-509/F-510 y plan puente sin IA de oct-2026) |
| `_outputs/guia-triaje-200-usuarios-sinteticos-2026-08-05.md` — simulación de la "Guía de preguntas" (estudio de triaje digital + kit) sobre 200 usuarios sintéticos `lapuerta` (18-65, NSE A/B/C). ⚠️ Parcial: 8 de 16 preguntas quedaron sin responder porque el prototipo no fue alcanzable desde el entorno | `modelo-salud-ia-farmacias-peru`, `modelo-personas-sinteticas`, `futuro-asesores-seguros-venta-digital` | 2026-11-30 | `al día` (2026-11-30: incorporadas la corrección de F-59 sobre diseño escalonado, comparación con ENSUSALUD F-1056 y límites de paneles sintéticos F-1061) |
| `_outputs/back-to-basics-presentacion-lowfi-2026-07-27.html` — presentación low-fi de Back to Basics (HTML) | `proyecto-back-to-basics-ffvv-vida`, `transicion-venta-fria-a-opt-in`, `futuro-asesores-seguros-venta-digital` | 2026-11-30 | `al día` (2026-11-30: sincronizada con v1.4 de `proyecto-back-to-basics-ffvv-vida` — plan puente sin IA, consentimiento expreso Ruta 2 CUA en referidos y datos 2026 de Lemonade) |
| `_outputs/informe-el-nino-oportunidades-rimac-2026-10-07.md` — informe de diseño y transformación de negocio: impacto de El Niño en la vida de las personas y portafolio de oportunidades para RIMAC (O1-O9, hoja de ruta de 90 días) | `fenomeno-el-nino-impacto-personas` (v1.1), `seguros-comportamiento-mundo-peru`, `modelo-salud-ia-farmacias-peru` | 2026-10-07 | `requiere refresh` (el nodo de El Niño cambió el 2026-12-28) |

> **Estado**: `al día` o `requiere refresh`.

---

## Documentos pendientes de crear

- _(vacío)_

---

## Bibliografía compartida

`fuentes/codice.md` (ledger de `cronista`, mantenido por ese skill; se consulta con el skill
`/codice`) — 235+ fuentes (F-1...) citadas por ID desde cualquier node. Reglas de uso desde
este hub:

- Cada node cita fuentes por ID (`F-n`) en vez de repetir la referencia completa.
- Al crear/actualizar un node con evidencia nueva, registrar la fuente en el ledger primero
  (skill `cronista`), luego citarla por ID en el node.

**Nota de reconciliación (2026-07-17):** el PR de esta rama divergió de `main` — `main` nunca
recibió la migración a Many Brains y avanzó en paralelo (skill `lobo`, `yopersona`, skill
`contexto-peruano`, marketplace de plugins, e investigación propia de behavioral design con
IDs F-16 a F-27 del ledger). Al reconciliar: los flat files que `main` mantenía
(`seguros_comportamiento_mundo_peru.md`, `glosario_seguro_salud_peru.md`) eran superset-subset
exactos de los nodes ya migrados — se descartaron sin pérdida de contenido.
`behavioral_design_360.md` era investigación nueva y real — se migró como
`_nodes/behavioral-design-estado-disciplina.md`, conservando sus IDs F-16 a F-27 sin cambio.
Los IDs F-16 a F-27 que esta rama había asignado a otra investigación (rentabilidad P/C,
telemática, seguros paramétricos) se renumeraron a F-160 a F-171 para no chocar — ver ledger.

**Segunda reconciliación (2026-07-20):** `main` siguió evolucionando el layout viejo en
paralelo tras la primera reconciliación (nunca recibió el merge, sigue sin `alma.md`/`_nodes/`).
El ledger (renombrado `registro_fuentes.md`→`codice.md` el 2026-07-19) solo recibió cambios
cosméticos de `main` (formato `[[wikilink]]`, sin filas nuevas) — se conservó la versión de esta
rama, ya migrada. De paso se corrigió una referencia obsoleta que había quedado de la primera
reconciliación: F-16 a F-27 en `codice.md` seguían apuntando a `research/behavioral_design_360.md`
(ruta pre-migración) en vez de `research/_nodes/behavioral-design-estado-disciplina.md`.

---

## Cómo se mantiene este hub

`/seeker` y `/trinidad` escriben directamente a `_nodes/` al terminar una investigación (ver regla
en `CLAUDE.md`), no solo responden en el chat. El agente mantiene este hub en cada sesión:
actualiza fechas/versiones al tocar nodes, agrega filas nuevas al crear/mover/renombrar, y
actualiza la fecha de cabecera con cada cambio.
