# Matriz de variables para usuarios sintéticos — consumidores de seguros (Perú)

> Deriva de `research/_nodes/seguros-comportamiento-mundo-peru.md`.
> Esquema machine-readable: `synthetic_user_schema.json` · Generador: `generate_synthetic_users.py`
> Fecha: 2026-06-21

Esta matriz convierte los hallazgos de la investigación en **variables, categorías y
distribuciones de probabilidad** para muestrear perfiles sintéticos de consumidores de seguros
peruanos. Cada celda marca su **origen**: `dato` (anclado en fuente citada) o `supuesto`
(estimación ilustrativa, ajustable).

---

## 1. Variables independientes (marginales)

| Variable | Categorías (probabilidad) | Origen |
|---|---|---|
| **generacion** | Gen Z 18-27 (0.197) · Millennial 28-43 (0.279) · Gen X 44-59 (0.270) · Boomer 60+ (0.254) | dato (ENAHO 2025 m200) |
| **genero** | mujer (0.505) · hombre (0.495) | dato (INEI; reporte 2026-07-06) |
| **region** | Lima Metro (0.348) · Resto Costa (0.231) · Sierra (0.308) · Selva (0.113) | dato (ENAHO 2025 m200) |

## 2. Variables condicionales

| Variable | Depende de | Lógica | Origen |
|---|---|---|---|
| **edad** | generacion | entero exacto 18–85 dentro de la cohorte (Boomer 60–85 triangular, moda 64) | dato/supuesto |
| **nse** (APEIM 2025) | region | Lima: A 2.6% · B 18.4% · C 45.5% · D 26.9% · E 6.6%; nacional ≈ A 1.0% · B 9.4% · C 28.1% · D 31.3% · E 30.2% | dato/supuesto (APEIM 2025 / ENAHO 2024, F-1204) |
| **composicion_hogar** | generacion | solo / pareja_sin_hijos / con_hijos / con_adulto_mayor / hijos_y_adulto_mayor (~60% con dependientes) | supuesto (consistente con ENAHO/ENDES y triaje) |
| **educacion_financiera** | nse | gradiente por NSE; marginal nacional ≈ baja 0.50 · media 0.35 · alta 0.15 | supuesto |
| **sesgo_presente** | nse | gradiente moderado por NSE (F-740); marginal nacional ≈ alto 0.45 · medio 0.35 · bajo 0.20 | dato/supuesto (F-3, F-735, F-736, F-740) |
| **canal_preferido** | generacion | jóvenes → más directo/digital; mayores → más broker/bancaseguros (reporte 2026-08-05) | dato/supuesto |
| **experiencia_siniestro** | nse | ninguna / positiva / negativa_propia_o_cercana; motor principal de desconfianza | dato/supuesto (SBS 2023 F-1: 47% incumplimiento) |
| **exposicion_riesgo_sismico** | region | Lima/Costa → mayoritariamente alta; Sierra/Selva → media/baja | dato (Perú sísmico) |
| **exposicion_inundacion_nino** | region | Costa norte y Selva más altas; marginal nacional alta ≈ 0.575 | dato/supuesto (F-772: 57.5% en riesgo alto/muy alto) |
| **apertura_datos_ia** | generacion | Gen Z muy alta → Boomer baja. Mide confianza **abstracta** en IA, no conducta real de compartir datos (ver `disposicion_compartir_datos_pricing` en §3) | dato (Gen Z 87% confía en IA vs 75% Boomers) |
| **enfermedad_cronica** | generacion | 24% Gen Z · 38% Millennial · 58% Gen X · 80% Boomer 60+ | dato (INEI ENAHO 3T 2024, F-1205: 79.8% en 60+) |
| **tenencia_vivienda** | nse | propietario_formal / propietario_informal / alquila / cedida; define asegurabilidad de hogar y desastres | dato/supuesto (Mivivienda/Banco Mundial, reporte 2026-07-21) |
| **situacion_laboral** | nse+region | NSE alto y Lima → más formal_dependiente; NSE bajo y provincias → más informal | dato/supuesto (informalidad ~70%) |
| **cobertura_previsional** | situacion_laboral | formal → AFP/ONP; informal → ninguna (~60% sin pensión) | dato (8º retiro AFP 2025) |
| **tenencia_vehiculo** | region+nse | Lima NSE A ~83% auto vs. NSE E ~5%; Sierra/Selva → más moto/mototaxi | dato/supuesto (2/10 con seguro; 4/5 motos sin SOAT) |
| **acceso_digital** | region+nse+generacion+genero | logit ordenado estocástico → {alta/media/baja}; urbano/NSE alto/joven ↑ | dato (bancarización 59%; Yape/Plin) |
| **bancarizado** | nse+region+acceso_digital+genero | prob. logística; marginal ≈ 0.59 (leve brecha de género −2 pp) | dato (~59% adultos en sist. financiero) |
| **trabajo_plataforma_digital** | situacion_laboral+generacion+acceso_digital | score logístico; marginal ≈ 0.07; joven+informal/independiente+alto acceso ↑ | dato (Bloomberg Línea/Pandape: ~113k repartidores, ~2M usuarios de apps) |

> **v1.5 (2026-12-09):** auditoría de metodología de usuarios sintéticos (27 variables):
> (1) se corrigieron correlaciones faltantes (`tenencia_vehiculo|region+nse`, `confianza_aseguradora|canal+experiencia_siniestro+educacion+nse`,
> `situacion_laboral|nse+region`, `generacion|region`);
> (2) la app de entrevistas con Claude (`apps/llm/app.py`) pasó a llamadas independientes en paralelo
> por persona con ancla situacional y aleatorización del orden de etiquetas (F-560), más síntesis final;
> (3) se incorporaron `composicion_hogar` (~60% con dependientes) y `experiencia_siniestro` (desconfianza
> 65% con experiencia negativa vs. 23% con positiva, alineado a SBS 2023 F-1);
> (4) las reglas heurísticas (`contratar`, `marca`) en `simulate_rules.py` y `engine.js` pasaron a logit
> ordenado estocástico y cada pregunta declara explícitamente su origen (`variable_calibrada` vs. `regla_heuristica`).
> Marginales validadas (n=20 000, semilla 42): any-seguro 0.387, desconfía 0.484, desastres 0.032,
> bancarizado 0.587, sin pensión 0.608, comparte datos 0.146, plataforma 0.072, microseguro 0.342,
> inundación alta 0.572 (`validate.py --check` → PASS).

> **v1.4 (2026-12-09):** auditoría integral de las 8 brechas de `lapuerta`:
> (1) se eliminó la independencia entre variables base (`nse|region` anclado a APEIM 2025 F-1204,
> `educacion_financiera|nse`, `sesgo_presente|nse` y `canal_preferido|generacion`);
> (2) `acceso_digital` y `propension_microseguro` pasaron de cortes deterministas (0% de varianza
> intra-celda) a logit ordenado estocástico (88% y 98% de celdas con >1 valor);
> (3) se agregaron rangos de incertidumbre epistémica (`incertidumbre_parametros`, `perturb_schema`,
> `validate.py --sensitivity`) aplicando RF6/PF6 sobre el sesgo del presente;
> (4) se incorporaron 5 variables (`edad`, `genero`, `enfermedad_cronica` F-1205, `tenencia_vivienda`
> y `exposicion_inundacion_nino` F-772 → **25 variables**);
> (5) se actualizaron las dos apps web (`apps/reglas/engine.js` + standalone y `apps/llm/app.py`),
> `simulate_rules.py` (`datos_ia` ahora usa `disposicion_compartir_datos_pricing`), `enaho_loader.py`
> (Módulo 400) y `validate.py` (anclas de segmento y `--benchmark`).
> Marginales validadas (n=20 000, semilla 42): any-seguro 0.398, desconfía 0.444, desastres 0.033,
> bancarizado 0.594, sin pensión 0.610, comparte datos 0.159, plataforma 0.070, microseguro 0.339,
> inundación alta 0.574, Lima NSE A/B 0.210, crónica 60+ 0.796 (`validate.py --check` → PASS).

> **v1.3 (2026-07-19):** se añadieron `trabajo_plataforma_digital` (booleano) y `propension_microseguro`
> (derivada), únicas propuestas de prioridad **Alta** del reporte 2026-08-05 — incorporadas de forma
> automática (ver `.claude/skills/cerrajero/`). Intercepto de `trabajo_plataforma_digital` recalibrado
> de -2.2 (propuesto) a **-3.2**.
>
> **v1.3 (2026-07-06):** se añadió `disposicion_compartir_datos_pricing` (§3), derivada de
> `apertura_datos_ia` × `confianza_aseguradora`, a partir de hallazgos de `/trinidad` sobre cómo
> funcionan hoy los modelos de seguros más rentables. Ver detalle abajo.
>
> **v1.2 (2026-07-21):** se añadió `cobertura_previsional` (AFP/ONP/ninguna), driver de `tenencia_seguro`.
>
> **v1.1 (2026-07-06):** se añadieron `situacion_laboral`, `tenencia_vehiculo`, `acceso_digital` y
> `bancarizado` (reportes quincenales).

> **Pendientes de incorporar** — candidatas de prioridad Media/Baja que siguen requiriendo revisión
> manual antes de incorporarse:
>
> | Variable | Prioridad | Reporte | Nota |
> |---|---|---|---|
> | `vulnerabilidad_economica` | Media | 2026-07-06 | — |
> | `recibe_remesas` | Media | 2026-07-21 | — |
> | `dependientes_hogar` | Baja | 2026-07-21 | — |
> | `nivel_endeudamiento` | Baja | 2026-07-06 | — |
> | Recalibración de marginales por ramo (salud/vida) | Baja | 2026-08-05 | no es variable nueva; chequeo de calibración |
>
> Al incorporar una, moverla a su tabla correspondiente arriba y anotar la versión (como v1.1–v1.4).

## 3. Variables derivadas (modeladas)

| Variable | Modelo | Marginal objetivo | Origen |
|---|---|---|---|
| **confianza_aseguradora** | marginal + ajuste por canal (broker ↑ confianza) | desconfía 0.48 · neutral 0.29 · confía 0.23 | dato (SBS/APESEG) |
| **tenencia_seguro** | score logístico: NSE + edu. financiera + sesgo presente (−) + confianza | any-insurance ≈ 0.40 | dato (SBS ~4/10) |
| **seguro_desastres_naturales** | base 3.3% × NSE × exposición × tenencia | ≈ 0.033 | dato (APESEG) |
| **wtp_ratio** | gaussiana: no asegurado μ≈0.66 · asegurado μ≈1.05 | — | dato (literatura WTP) |
| **disposicion_compartir_datos_pricing** | tabla condicional: `apertura_datos_ia` × `confianza_aseguradora` → {alta/media/baja} | marginal implícita ≈ 0.15 "alta" | supuesto ajustado por analogía internacional (F-166, F-167) |
| **propension_microseguro** | score: NSE+situación laboral+acceso digital+trabajo plataforma+sesgo presente → {alta/media/baja} | alta ≈ 0.34 · media ≈ 0.46 · baja ≈ 0.20 | dato/supuesto (Mordor, BID Invest, MAPFRE) |

**`disposicion_compartir_datos_pricing`** (nueva en v1.3): separa la confianza **abstracta**
en IA (`apertura_datos_ia`, que en Gen Z llega a "alta" 55%) de la disposición **conductual**
real a compartir datos de comportamiento (telemetría, geolocalización) para un producto tipo
usage-based insurance o triage con IA. La brecha entre ambas está documentada
internacionalmente: en el Reino Unido, 62% de los conductores está preocupado por compartir
sus datos de manejo y solo 32% se siente cómodo con que el asegurador recolecte telemática, y
la adopción real de telemática es de solo ~12% pese a intenciones declaradas más altas
(Insurance Business Mag 2026; Carrier Management 2026 — F-166, F-167). Incluso en el segmento
más favorable del modelo (`apertura_datos_ia=alta` + `confianza_aseguradora=confía_plena`),
el techo de "alta" disposición se calibró en 45%, no en 90%+, precisamente para capturar esa
brecha. La marginal implícita resultante (~15%) es consistente con el orden de magnitud de
adopción real observado en mercados más maduros que el peruano.

⚠️ **Riesgo reputacional no modelado dinámicamente**: un evento de comunicación no transparente
sobre IA en siniestros (caso Lemonade 2021: acusación viral de "fisonomía" algorítmica tras un
hilo de Twitter — F-168) puede erosionar `confianza_aseguradora` de forma abrupta en el segmento
expuesto, arrastrando hacia abajo esta variable. El generador no simula shocks temporales; se
documenta aquí como advertencia cualitativa para el diseño de producto (transparencia en cómo
se usa la IA en claims es condición previa para conseguir datos, no un extra opcional).

**`propension_microseguro`** (nueva en v1.3, ver nota de incorporación automática arriba):
eje independiente de la tenencia tradicional — mide propensión a un microseguro de bajo costo
(S/ 5-15/mes) a partir de NSE, situación laboral, acceso digital, `trabajo_plataforma_digital`
y sesgo del presente. Por diseño no mueve `tenencia_seguro` (any-insurance se mantiene en 0.401
tras incorporarla).

---

## 4. Relaciones / dependencias clave (resumen del grafo causal)

```
region ───────────────▶ exposicion_riesgo_sismico ─┐
generacion ───────────▶ apertura_datos_ia ──┐       │
canal_preferido ──────▶ confianza_aseguradora ┼─▶ disposicion_compartir_datos_pricing
                                          │    │
nse ─────────────────┐                   │    │
educacion_financiera ┼─▶ tenencia_seguro ◀┘    │
sesgo_presente ──────┘          │              │
                                ▼               ▼
                     seguro_desastres_naturales ◀─────┘
                                │
                                ▼
                            wtp_ratio  (◀ tenencia)

situacion_laboral ────┐
generacion ───────────┼─▶ trabajo_plataforma_digital ──┐
acceso_digital ────────┘                                │
nse ────────────────────────────────────────────────────┼─▶ propension_microseguro
situacion_laboral ──────────────────────────────────────┤   (eje paralelo, no mueve
acceso_digital ─────────────────────────────────────────┤    tenencia_seguro)
sesgo_presente ─────────────────────────────────────────┘
```

Insights codificados:
- **El broker eleva la confianza** (intermediación) → +15 pp hacia "confía plena".
- **Sesgo del presente** reduce la tenencia (procrastinación: "lo contrato después").
- **NSE y educación financiera** son los principales empujes positivos de tenencia.
- **El seguro contra desastres es marginal** (~3.3%) incluso con alta exposición sísmica.
- **Los no asegurados subvaloran el riesgo**: WTP ≈ 2/3 del precio justo.
- **Confiar en la IA en abstracto no implica compartir datos reales**: la disposición a
  compartir datos para pricing depende tanto de `apertura_datos_ia` como, con igual o mayor
  peso, de `confianza_aseguradora` — la confianza específica en el asegurador es la que
  destraba (o bloquea) la adopción de modelos data-driven (hallazgo de `/trinidad` 2026-07-06).
- **La propensión a microseguro es un eje paralelo a la tenencia tradicional**: corre por
  trabajo en plataforma digital + NSE/acceso/sesgo, sin mover `tenencia_seguro` (by design).

---

## 5. Cómo generar usuarios

```bash
# 5 perfiles en consola
python research/personas/generador/generate_synthetic_users.py --n 5 --seed 42

# 1000 perfiles a CSV reproducible
python research/personas/generador/generate_synthetic_users.py --n 1000 --out usuarios.csv --seed 42
```

Salida (columnas): `id, generacion, nse, region, educacion_financiera, sesgo_presente,
canal_preferido, situacion_laboral, cobertura_previsional, tenencia_vehiculo, acceso_digital,
bancarizado, trabajo_plataforma_digital, exposicion_riesgo_sismico, apertura_datos_ia,
confianza_aseguradora, disposicion_compartir_datos_pricing, tenencia_seguro,
seguro_desastres_naturales, wtp_ratio, propension_microseguro`.

Datasets generados en `datasets/`:
- `datasets/usuarios_sinteticos_ejemplo.csv` — 200 filas (ejemplo de referencia del generador).
- `datasets/muestra_22_usuarios.csv` — 22 filas (simulación de pregunta abierta).
- `datasets/grupo_nse_A.csv` — 10 filas (grupo NSE A, simulación de opinión RIMAC).

---

## 6. Perfiles arquetípicos (personas) derivados de la matriz

Tres arquetipos frecuentes que emergen de las distribuciones, útiles como anclas narrativas:

### 🟥 "El postergador desconfiado" (segmento mayoritario)
NSE D/E · educación financiera baja · **sesgo presente alto** · **desconfía** · canal directo/digital
o ninguno · **sin seguro** · WTP ≈ 0.6. *Barrera: precio + falta de información + procrastinación.*

### 🟨 "El protegido por obligación"
NSE C · educación media · canal bancaseguros · confianza neutral · **solo seguro obligatorio**
(SOAT / Vida Ley) · alta exposición sísmica pero **sin cobertura de desastres**. *Oportunidad de
upsell informado.*

### 🟩 "El asegurado confiado vía broker"
NSE A/B · educación financiera alta · **sesgo presente bajo** · canal **broker** · **confía plena**
· **seguro voluntario** (y a veces desastres) · WTP ≥ 1.0. *Segmento premium, fideliza con
servicio y claims ágiles.*

---

## 7. Advertencias de uso

- Varias marginales son **supuestos ilustrativos**; recalibrar con micro-datos reales (ENAHO,
  encuestas SBS, datos propios de la aseguradora) antes de usar en decisiones.
- `disposicion_compartir_datos_pricing` (v1.3) se calibró por **analogía internacional** (Reino
  Unido/EE.UU., mercados con mayor madurez de telemática que Perú), no con dato peruano directo.
  Es la variable más especulativa del esquema: úsala para explorar la brecha actitud-conducta
  cualitativamente, no como cifra dura, hasta que se valide con una encuesta local.
- Los **sesgos** de la matriz reflejan los de las fuentes (urbano-céntricas, 2023-2025).
- Datos sintéticos = **no representan personas reales**; aptos para prototipado, prueba de
  pipelines, balanceo de clases y simulación, no para inferencia causal.
