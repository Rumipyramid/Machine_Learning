---
name: lapuerta
description: >-
  Genera y consulta usuarios (personas) sintéticos de consumidores de seguros del
  Perú, calibrados con datos reales (SBS 2023, APESEG, APEIM y economía conductual).
  Invócalo con /lapuerta o úsalo cuando se pidan perfiles sintéticos de asegurados
  peruanos, simular o "entrevistar" consumidores de seguros, muestrear poblaciones para
  prototipado, encuestas sintéticas o pruebas de mensajes/segmentos. Variables: generación,
  NSE, región, educación financiera, sesgo del presente, canal, exposición sísmica,
  apertura a datos/IA, confianza, tenencia, seguro de desastres y disposición a pagar (WTP).
---

# lapuerta · Usuarios sintéticos de seguros (Perú)

> Invocación: **`/lapuerta`**. Abre la "puerta" a una población sintética de consumidores
> de seguros peruanos.

Skill autocontenido para **generar poblaciones sintéticas** de consumidores de seguros
peruanos y **simular sus respuestas**. Las distribuciones están calibradas con datos
reales y validadas (marginales del modelo ≈ realidad).

## Cuándo usarlo
- "Genera N usuarios/personas sintéticas de seguros (Perú)."
- "Hazle una pregunta a un grupo de consumidores simulados / a un segmento (NSE A, Gen Z…)."
- "Necesito una muestra para prototipar, balancear clases o probar un mensaje."
- "¿Qué proporción desconfía / tiene seguro / pagaría más en tal segmento?"

## Cómo generar usuarios

El generador usa **solo la librería estándar** de Python (no requiere instalar nada).

```bash
# N perfiles a consola (CSV)
python scripts/generate_synthetic_users.py --n 20 --seed 42

# N perfiles a archivo, reproducible
python scripts/generate_synthetic_users.py --n 1000 --out usuarios.csv --seed 42
```

Banderas: `--n` (cantidad), `--out` (ruta CSV; si se omite, imprime), `--seed`
(semilla para reproducibilidad), `--schema` (ruta a otro esquema).

**Semilla:** misma semilla → exactamente las mismas personas (experimento reproducible).

### Filtrar por segmento
El generador muestrea la población completa. Para un segmento (p. ej. solo NSE A,
o Gen Z de Lima), genera un lote grande y filtra por el campo correspondiente. Patrón:

```python
import importlib.util, random, csv, os
spec = importlib.util.spec_from_file_location("g", "scripts/generate_synthetic_users.py")
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
rng = random.Random(101); schema = g.load_schema()
grupo, i = [], 0
while len(grupo) < 30:                 # 30 usuarios NSE A
    u = g.generate_user(rng, schema, i); i += 1
    if u["nse"] == "A":
        u["id"] = f"A_{len(grupo):02d}"; grupo.append(u)
```

Campos para filtrar: `generacion`, `nse`, `region`, `canal_preferido`, etc.

## Las 27 variables (v1.5, qué significa cada una)
| Variable | Significado |
|---|---|
| `generacion` | Cohorte de edad: `Gen_Z_18_27`, `Millennial_28_43`, `Gen_X_44_59`, `Boomer_60_mas` (condicionada por `region`, ENAHO 2025). |
| `edad` | Edad exacta en años (`18`–`85`), muestreada coherentemente dentro de la generación. |
| `genero` | `mujer` / `hombre` (INEI ~50.5% / 49.5%); modula levemente `acceso_digital` y `bancarizado`. |
| `region` | `Lima_Metropolitana`, `Resto_Costa`, `Sierra`, `Selva` (ENAHO 2025). |
| `nse` | Nivel socioeconómico `A` (alto) … `E` (bajo), condicionado por `region` (APEIM 2025, F-1204). |
| `composicion_hogar` | `solo`, `pareja_sin_hijos`, `con_hijos`, `con_adulto_mayor`, `hijos_y_adulto_mayor` (≈60% con dependientes). |
| `educacion_financiera` | `baja` / `media` / `alta` (condicionada por `nse`). |
| `sesgo_presente` | Tendencia a postergar la decisión (`alto`/`medio`/`bajo`, gradiente por `nse`); frena la compra. |
| `canal_preferido` | `directo_digital`, `bancaseguros`, `broker_corredor`, `ninguno` (condicionado por `generacion`). |
| `experiencia_siniestro` | `ninguna` / `positiva` / `negativa_propia_o_cercana` (principal motor de desconfianza, SBS 2023 F-1). |
| `situacion_laboral` | `formal_dependiente` / `independiente_microemprendedor` / `informal` (depende de `nse` + `region`). |
| `cobertura_previsional` | `AFP` / `ONP` / `ninguna` (depende de `situacion_laboral`). |
| `tenencia_vehiculo` | `ninguno` / `auto` / `moto_mototaxi` (depende de `region` + `nse`). Base de SOAT y su cumplimiento. |
| `tenencia_vivienda` | `propietario_formal` / `propietario_informal` / `alquila` / `cedida` (depende de `nse`). |
| `acceso_digital` | `alta` / `media` / `baja` (logit ordenado estocástico por región+NSE+generación+género). |
| `bancarizado` | `True`/`False`. Pertenece al sistema financiero (≈59%); habilita bancaseguros. |
| `trabajo_plataforma_digital` | `True`/`False`. Reparto o movilidad por app sin cobertura propia (≈7%). |
| `enfermedad_cronica` | `True`/`False`. Condición crónica de salud (condicionada por generación; INEI 3T 2024, F-1205). |
| `exposicion_riesgo_sismico` | `alta` / `media` / `baja` (depende de `region`). |
| `exposicion_inundacion_nino` | `alta` / `media` / `baja` (depende de `region`; ≈57.5% alta, F-772). |
| `apertura_datos_ia` | Confianza **abstracta** en la IA (depende de `generacion`). |
| `confianza_aseguradora` | `confia_plena` / `neutral` / `desconfia` (canal + experiencia de siniestro + educación + NSE; ≈48% desconfía). |
| `disposicion_compartir_datos_pricing` | Disposición **conductual** real a compartir datos para UBI/pricing con IA (`alta`/`media`/`baja`; ≈15% alta). |
| `tenencia_seguro` | `voluntario` / `solo_obligatorio` (SOAT/Vida Ley) / `ninguno` (≈39–40% tiene seguro). |
| `seguro_desastres_naturales` | `True`/`False` (cobertura ante sismos/desastres; ≈3.2%). |
| `wtp_ratio` | Disposición a pagar como fracción del precio justo (`1.0` = precio técnico; sube con crónica y dependientes). |
| `propension_microseguro` | `alta` / `media` / `baja` (logit ordenado estocástico; microseguro S/ 5–15/mes, eje paralelo). |

## Cómo simular respuestas (dos motores)
A partir del perfil de cada persona se construye su respuesta:

1. **Por reglas (catálogo declarativo de 26 preguntas en 6 temas):** `scripts/simulate_rules.py`
   lee `scripts/preguntas_lapuerta.json` (temas: `mercado`, `salud`, `vida`, `desastres`,
   `canales_ia`, `microseguros`) y rotula cada pregunta como `variable_calibrada` o
   `regla_heuristica` (logit ordenado estocástico). Para agregar preguntas nuevas basta editar el JSON.
   ```bash
   python scripts/simulate_rules.py --list                      # las 26 preguntas por tema
   python scripts/simulate_rules.py --list --tema salud         # filtrar por tema
   python scripts/simulate_rules.py --question seguro_parametrico_nino --n 1000 --by region
   python scripts/simulate_rules.py --question triaje_ia_farmacia --n 1000 --by nse
   python scripts/simulate_rules.py --question marca --brand "RIMAC" --filter nse=A --by generacion
   ```
   Banderas: `--n`, `--seed`, `--tema`, `--catalog <json>`, `--filter campo=valor` (repetible), `--by <dimensión>`, `--bootstrap B`.
   El explorador autocontenido (`research/personas/apps/reglas/explorador_standalone.html`) integra
   4 modos: catálogo de 26 preguntas, comparador de ofertas A/B sin API, analizador de mensajes/guiones
   y entrevistas libres con IA directo en el navegador.
2. **Con un LLM (Claude):** dale al modelo el perfil + el codebook de arriba y pídele
   responder en primera persona, coherente con los atributos, devolviendo `quote` +
   `sentiment` (favorable/neutral/desfavorable). Útil para ordenar hipótesis y explorar mensajes; reporta también la dispersión, no solo la media.

Para clasificar/agregar: cuenta por `sentiment` o por categoría y reporta porcentajes y
diferencias por segmento (NSE, generación, canal).

## De dónde sale cada parámetro (trazabilidad)
- Confianza (confía/desconfía) y tenencia → **SBS 2023** (F-1).
- Penetración y desastres → **APESEG**.
- Segmentación NSE por región (Lima vs. Perú total) → **APEIM 2025 / ENAHO 2024** (F-1204).
- Cohorte, región y enfermedad crónica → **INEI ENAHO 2024–2025** (F-1205).
- Exposición a inundaciones / El Niño → **F-772** (57.5% en riesgo alto/muy alto).
- Sesgo del presente y WTP → **economía conductual** (tratado con incertidumbre epistémica, F-735, F-736, F-740).

## Validación (evidencia de que reproduce la realidad)
Re-muestreo de n=20 000 (v1.4, semilla 42): tiene seguro **39.8%** vs 40%, desconfía **44.4%** vs 48%,
seguro de desastres **3.3%** vs 3.3%, bancarizado **59.4%** vs 59%, trabajo en plataformas **7.0%** vs 7%,
Lima NSE A/B **21.0%** vs 21.0% (APEIM 2025), enfermedad crónica en 60+ **79.6%** vs 79.8% (INEI 3T 2024).

**Harness automático** (`scripts/validate.py`): mide marginales vs objetivo, asociaciones y segmentos anclados,
varianza intra-celda, intervalos bootstrap de muestreo, incertidumbre epistémica sobre supuestos (`--sensitivity`),
curva de estabilidad (`--stability`) y contraste contra un CSV externo (`--benchmark`):
```bash
python scripts/validate.py                      # reporte completo
python scripts/validate.py --check              # pass/fail para CI (exit 1 si falla)
python scripts/validate.py --sensitivity        # rango por incertidumbre de parámetros (RF6/PF6)
python scripts/validate.py --stability          # incluye varianza vs n
python scripts/validate.py --joint fitted.csv   # validar sembrando desde IPF/ENAHO
python scripts/validate.py --benchmark real.csv # contrastar tasas por segmento contra microdato real
```
El generador acepta `--perturb-params` para muestrear con parámetros inciertos perturbados dentro de sus rangos.
El motor de reglas reporta incertidumbre con `--bootstrap B` (IC 95% por categoría):
```bash
python scripts/simulate_rules.py --question contratar --filter nse=A --bootstrap 1000
```

## Ajustar / recalibrar
Edita `scripts/synthetic_user_schema.json`: marginales, tablas condicionales, pesos logísticos,
rangos en `incertidumbre_parametros` y la WTP. Cada variable marca su `origen` (`dato` vs `supuesto`). Recalibra con
micro-datos locales (ENAHO vía `scripts/enaho_loader.py` + `scripts/ipf.py`) antes de usar en decisiones reales.

## Límites
Datos **sintéticos**: no representan personas reales. Aptos para prototipado,
exploración de hipótesis y diseño de mensajes; **no** sustituyen una encuesta de
mercado ni prueban relaciones causales.

## Archivos del skill
- `scripts/generate_synthetic_users.py` — generador (stdlib).
- `scripts/simulate_rules.py` — motor de respuestas por reglas (stdlib): distribución + desglose.
- `scripts/synthetic_user_schema.json` — distribuciones calibradas (editable).
- `references/matriz_usuarios_sinteticos.md` — matriz completa, grafo de dependencias y arquetipos.
- `SKILL.en.md` — guía equivalente en inglés (para compartir).

## Instalación (para compartir)
Copia la carpeta `lapuerta/` a `.claude/skills/` (proyecto) o `~/.claude/skills/`
(personal). Reinicia la sesión y se invoca con **`/lapuerta`**.
