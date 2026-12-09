# Modelo de personas sintéticas (lapuerta)

> **Nodo nuevo, fuera del alcance formal declarado en `alma.md`** (que excluye
> `research/personas/` por ser "subsistema de código, ya estructurado en `CLAUDE.md`"). Se
> propone como excepción deliberada: la explicación *conceptual* del modelo no existía como un
> solo documento — vivía repartida entre `research/README.md`, `CLAUDE.md` y
> `matriz_usuarios_sinteticos.md`. El código, el esquema y los datos **no se mueven** de
> `research/personas/` — decenas de referencias por ruta fija (skills, GitHub Action, scripts)
> dependen de que sigan ahí. Este node cuenta la historia y cita dónde vive cada pieza activa.
> Última actualización: 2026-12-09.

## Qué es

Un generador de perfiles sintéticos de consumidores de seguros peruanos (solo stdlib de Python),
calibrado con datos reales — SBS 2023 (F-1), APESEG, APEIM 2025 / ENAHO 2024 (F-1204), INEI ENAHO
2024–2025 (F-1205), BCRP, más los reportes quincenales de `cerrajero` y los hallazgos de `/trinidad`.
**v1.4, 25 variables**: 19 de base/condicionales (`generacion`, `edad`, `genero`, `region`, `nse`
condicionado por región, `educacion_financiera` y `sesgo_presente` condicionados por NSE,
`canal_preferido` condicionado por generación, `situacion_laboral`, `cobertura_previsional`,
`tenencia_vehiculo`, `tenencia_vivienda`, `acceso_digital` en logit ordenado estocástico,
`bancarizado`, `trabajo_plataforma_digital`, `enfermedad_cronica`, `exposicion_riesgo_sismico`,
`exposicion_inundacion_nino`, `apertura_datos_ia`) + 6 modelos derivados (`confianza_aseguradora`,
`disposicion_compartir_datos_pricing`, `tenencia_seguro`, `seguro_desastres_naturales`, `wtp_ratio`,
`propension_microseguro` en logit ordenado estocástico).

**v1.4 (2026-12-09)** corrige ocho brechas estructurales: correlaciona las variables base (`nse|region`
con APEIM 2025 F-1204, `educacion_financiera|nse`, `sesgo_presente|nse` y `canal_preferido|generacion`),
añade variación estocástica intra-celda a `acceso_digital` y `propension_microseguro`, incorpora
incertidumbre epistémica de parámetros (`validate.py --sensitivity` y `--perturb-params`, aplicando
RF6/PF6 sobre el sesgo del presente), suma 5 variables (`edad`, `genero`, `enfermedad_cronica` F-1205,
`tenencia_vivienda` y `exposicion_inundacion_nino` F-772), corrige `datos_ia` en `simulate_rules.py`,
sincroniza ambas apps web (`apps/reglas/` y `apps/llm/`), añade soporte de ENAHO Módulo 400 y
contraste por segmento (`--benchmark`), y actualiza la documentación de `/lapuerta`.

Marginales validadas (n=20 000, semilla 42): any-insurance 0.398, desconfía 0.444, desastres 0.033,
bancarizado 0.594, sin pensión 0.610, comparte datos pricing (alta) 0.159, trabajo en plataforma
digital 0.070, propensión a microseguro (alta) 0.339, exposición a inundación (alta) 0.574, Lima
NSE A/B 0.210 (APEIM 2025), enfermedad crónica 60+ 0.796 (INEI 3T 2024)[^1].

## Dónde vive cada pieza (no se mueve de aquí)

| Pieza | Ruta |
|---|---|
| Esquema (fuente de verdad machine-readable) | `research/personas/generador/synthetic_user_schema.json` |
| Generador | `research/personas/generador/generate_synthetic_users.py` |
| Matriz legible + changelog de versiones | `research/personas/generador/matriz_usuarios_sinteticos.md` |
| Harness de validación | `research/personas/generador/validate.py` |
| Calibración con dato real (ENAHO → IPF) | `research/personas/datos_enaho/`, `enaho_loader.py`, `ipf.py` |
| Apps web (explorador por reglas + preguntas libres a Claude) | `research/personas/apps/` |
| Skill portátil (copia autocontenida para compartir) | `.claude/skills/lapuerta/` |

## Cómo se sigue alimentando

Cada ~15 días, `cerrajero` (a demanda) o el GitHub Action `fortalecimiento-modelo.yml`
(desatendido) investigan evidencia nueva y proponen variables candidatas en
`research/updates/`. Las de **prioridad Alta se aplican solas** al esquema/generador — con
recalibración empírica del intercepto y `validate.py --check` como gate; si falla, se revierte.
En el ciclo a demanda el cambio queda en la rama de trabajo; en el desatendido va a un **PR
aparte** (nunca push directo a main) porque ahí no hay nadie mirando la sesión en vivo. Las
propuestas Media/Baja quedan pendientes de revisión manual.

## Por qué importa

Es el activo diferencial que [[behavioral-design-estado-disciplina|behavioral design: estado de
la disciplina]] identifica en la frontera de "AI Behavioral Science": pocos equipos en la región
tienen simulación de consumidores calibrada con microdato nacional, no solo supuestos.

## Conexiones
- [[rentabilidad-modelos-seguros|Modelos de seguros rentables: qué está medido]] — qué modelos de seguros son rentables y con qué evidencia (telemática, paramétricos, reaseguro), rescatado del registro de fuentes el 2026-10-25.
- Propuesta pendiente desde → [[fenomeno-el-nino-impacto-personas|Fenómeno El Niño: impacto en la
  vida de las personas]] §6.1: variable de exposición a inundación/Niño análoga a `exposicion_sismica`
  (no aplicada; decide `cerrajero`/usuario).
- Calibrado con → [[seguros-comportamiento-mundo-peru|Comportamiento, percepción y valoración
  frente a seguros (Mundo vs. Perú)]] (SBS, APESEG, marginales)
- Posicionado por → [[behavioral-design-estado-disciplina|Behavioral design: estado de la
  disciplina y del mercado]] en la frontera de IA + usuarios sintéticos
- Patrón compartido con → [[tendencias-diseno-innovacion|Tendencias en diseño e innovación: qué tiene impacto
  real y qué es propuesta]]: su hipótesis H9 (los diseñadores declaran rechazo a la IA mientras la adoptan
  masivamente) es estructuralmente el mismo fenómeno que modela la variable
  `disposicion_compartir_datos_pricing` — desconfianza abstracta declarada ≠ conducta real.
- Evaluado por → [[convergencia-psicologia-economia-ia|Convergencia psicología + economía + IA]] §6: qué fallas
  documentadas de las muestras sintéticas con LLM (varianza comprimida, segmentos exagerados 2-4x, peor ajuste en
  NSE bajo) afectan al generador y a la app de preguntas libres, con las pruebas PE1-PE3.
- Parametrizado con cautela por → [[fenomenos-psicologicos|Fenómenos psicológicos clásicos]] (RF6/PF6: sesgo del presente y aversión a la pérdida como rangos, no constantes)

[^1]: `research/personas/generador/matriz_usuarios_sinteticos.md` §2-3, notas v1.1-v1.3; medido
    con `validate.py --check`.
