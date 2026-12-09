# lapuerta · Synthetic insurance users (Peru) — English guide

> Invoke with `/lapuerta`. English mirror of `SKILL.md`. Claude Code loads `SKILL.md`
> (Spanish) as the active skill; this file is a reference for English-speaking users.

Self-contained skill to **generate synthetic populations** of Peruvian insurance
consumers and **simulate their answers**. Distributions are calibrated with real data
and validated (model marginals ≈ reality).

## When to use it
- "Generate N synthetic insurance personas (Peru)."
- "Ask a question to a simulated group / a segment (NSE A, Gen Z…)."
- "I need a sample for prototyping, class balancing, or message testing."
- "What share distrusts / has insurance / would pay more in segment X?"

## Generate users

Standard-library only Python (nothing to install).

```bash
# N profiles to console (CSV)
python scripts/generate_synthetic_users.py --n 20 --seed 42

# N profiles to a reproducible file
python scripts/generate_synthetic_users.py --n 1000 --out users.csv --seed 42
```

Flags: `--n` (count), `--out` (CSV path; prints if omitted), `--seed`
(reproducibility), `--schema` (alternate schema). **Same seed → same people.**

### Filter a segment
Generate a large batch and filter by field (`generacion`, `nse`, `region`,
`canal_preferido`, …) — see the Spanish `SKILL.md` for the snippet.

## Simulate answers (two engines)
1. **Rule-based** — ready to use:
   ```bash
   python scripts/simulate_rules.py --list
   python scripts/simulate_rules.py --question confianza --n 1000 --seed 42
   python scripts/simulate_rules.py --question marca --brand "RIMAC" --filter nse=A --by generacion
   ```
   Each trait adds or subtracts to decide the stance; supports `--filter`, `--by`
   (segment breakdown) and `--bootstrap B`. Questions: `confianza`, `contratar`,
   `tenencia`, `marca`, `datos_ia` (uses `disposicion_compartir_datos_pricing`),
   `microseguro`, `desastres`.
2. **LLM-based (Claude)** — give the model each profile + the codebook and ask it to
   answer in first person, returning `quote` + `sentiment` (favorable/neutral/unfavorable).
   Use it to rank hypotheses and explore messages; report dispersion, not just the mean.

## The 25 variables (v1.4)
generación · **edad** · **género** · región · nse (conditioned on región, APEIM 2025) ·
educación financiera (conditioned on nse) · present bias (conditioned on nse) ·
preferred channel (conditioned on generación) · situación laboral · cobertura previsional ·
tenencia de vehículo · **tenencia de vivienda** · acceso digital (stochastic ordered logit) ·
bancarizado · **trabajo en plataforma digital** · **enfermedad crónica** (INEI ENAHO 3T 2024) ·
seismic exposure · **flood/El Niño exposure** (F-772) · abstract openness to AI ·
trust in insurers · **behavioral willingness to share data for pricing** · insurance tenure ·
disaster cover · WTP (fraction of fair price) · **microinsurance propensity** (stochastic ordered logit).
Full table in `SKILL.md` / `references/`.

## Where each parameter comes from
Trust & tenure → **SBS 2023 (F-1)** · disaster cover → **APESEG** · regional NSE → **APEIM 2025 / ENAHO 2024 (F-1204)** ·
demographics & chronic illness → **INEI ENAHO 2024–2025 (F-1205)** · flood risk → **F-772** ·
present bias & WTP → **behavioral economics** (with epistemic parameter uncertainty, `--sensitivity`).

## Validation
Re-sample n=20,000 (v1.4, seed 42): has-insurance **39.8%** vs 40%, distrust **44.4%** vs 48%,
disaster cover **3.3%** vs 3.3%, banked **59.4%** vs 59%, platform workers **7.0%** vs 7%,
Lima NSE A/B **21.0%** vs 21.0% (APEIM 2025), 60+ chronic illness **79.6%** vs 79.8% (INEI).
Run `python scripts/validate.py --check` or `--sensitivity` (epistemic uncertainty).

## Files
- `scripts/generate_synthetic_users.py` — generator (stdlib).
- `scripts/simulate_rules.py` — rule-based answer engine (stdlib).
- `scripts/synthetic_user_schema.json` — calibrated distributions (editable).
- `references/matriz_usuarios_sinteticos.md` — full matrix, dependency graph, archetypes.

## Limits
Synthetic data: not real people. For prototyping, hypothesis exploration and message
design; **not** a substitute for a market survey, and not causal evidence.

## Install (to share)
Copy the `lapuerta/` folder into `.claude/skills/` (project) or `~/.claude/skills/`
(personal), then restart the session. Invoke with **`/lapuerta`**.
