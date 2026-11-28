# campaign_matrix.csv — column dictionary (campaign V4)

**131 rows. One row = one Fluent case. Everything the runner needs is on the row.**

Regenerate with `python make_campaign_matrix_v4.py` (`--summary` for counts and the time
projection). **Never hand-edit the CSV.** Edit the generator and re-run it. The generator
cross-checks every twin, every reference and every water flow against `../reference/` and aborts if
one disagrees; `07_PROPERTY_MODELS_V5.py --verify` then resolves every row.

---

## Columns carried over from V2 and V3 (meaning unchanged)

| column | meaning |
|---|---|
| `case_id` | unique; it is the folder name. `<block>_<set3>_<fluid>_p<φ×1000>_<model>_<flow>`. A fixed-flow row ends `_eqQ_Re<Re>` (equal volumetric flow) or `_eqM_Re<Re>` (equal mass flow): `<Re>` labels the **V2 water case whose flow is reused**, never the row's own Reynolds number |
| `block`, `block_name` | `R` regression · `C` cleanup_stopping_rule · `T` tio2_loading · `D` design_map · `P` two_phase_mixture |
| `set` | `alhulaifi` (R0 only) · `ours` (P) · `rig` (R1, R2, C, T, D). Sets the mesh, bore, hot inlet and outer wall, as in V2 |
| `fluid` | a label. Variants sit in it, as V3's R2 did: `TiO2_brk` / `TiO2_kd3` (the two viscosity rules), `GEN_k120_mu300` (the generic fluid, k_r = 1.20, μ_r = 3.00; `mu600` = μ_r 6.00), `TiO2_mix` (the mixture model) |
| `particle`, `phi`, `particle2`, `phi2`, `dp_nm`, `shape` | as V3. **`particle = GENERIC`** marks block D's generic fluid (φ = 0) |
| `prop_model` | `as_published` (R0) · `model_A` (one C row) · `model_B` (set B) · **`generic`** (block D; the ratios below replace any model) |
| `basefluid` | `frozen` (R0) · `variable` (every other row: 51-knot tables) |
| `Re_inner` | sets ṁ = Re·πDμ/4 **unless** `mdot_override_kg_s` is set; then it only labels the water flow |
| `export_tier` | `F` (full field) on R and on four chosen rows: T brinkman 2 % and T kd_agg3 15 % at the Re-1200 flow; D (1.2, 1.0) and (1.2, 3.0) at the Re-1200 flow. `S` elsewhere |
| `prop_status` | `published` · `PLACEHOLDER` · `REPRODUCTION-ONLY` · **`SENSITIVITY`** (T: placeholder TiO₂ values and an assumed viscosity rule) · **`DESIGN-MAP`** (D: a hypothetical fluid) · **`ROBUSTNESS-CHECK`** (P). **It travels with every number** |
| `priority` | 0 R · 1 C, T and the five D water-check rows · 2 the rest of D, including its ten μ_r = 6.0 rows · 3 D's μ_r = 1.5 rows and P. **The published cut is P first, then D's cut group: the μ_r = 1.5 rows (priority 3) and the μ_r = 6.0 rows (priority 2, taken by name: `run_batch.py --block D --max-priority 2 --exclude mu600` runs D without them).** 0 and 1 are never cut |
| `hybrid_blend`, `shape2`, `cp_rule_override`, `mdot_override_kg_s`, `flow_basis` | as V3 |
| `v2_twin_case_id` | the V2 case this row is most directly compared with, where there is one |
| `ref_case_id`, `ref_source` | the denominator of the row's comparison. **`ref_source` is now `V2` \| `V3` \| `V4`**: V2 = `reference/V2_ALL_RESULTS.csv`, V3 = `reference/V3_ALL_RESULTS.csv`, V4 = a row of this campaign |

## Columns new in V4

| column | values | read by | meaning |
|---|---|---|---|
| `mu_rule_override` | `brinkman` \| `kd_agg3` \| empty | `07_PROPERTY_MODELS_V5.py` | block T. Replaces μ only: Brinkman (1−φ)^−2.5, or Krieger–Dougherty with φ_a = 3φ, [η] = 2.5, φ_m = 0.605. Spheres and a single particle only |
| `k_ratio`, `mu_ratio`, `rho_ratio`, `cp_ratio` | numbers \| empty | V5 | block D (`particle = GENERIC`): each property is water's × its ratio at every knot. Empty = 1 |
| `multiphase` | `mixture` \| empty | `run_case.py` | block P: the journal comes from `scripts/P_mixture_template.jou` |
| `stability_iters` | 300 \| 3000 | `run_case.py` | the stability run after convergence (criteria 1e-12). 3000 on block C, 300 elsewhere |
| `v3_twin_case_id` | V3 case id \| empty | reports | the V3 case this row repeats (R2; the three C hybrids) |

---

## Quick facts

| | |
|---|---|
| total | **131** |
| by block | R 3 · C 4 · T 50 · D 70 (12 k_r × μ_r pairs of the full grid + μ_r 6.0 for k_r 1.20 and 1.40) · P 4 |
| by priority | 0: 3 · 1: 59 · 2: 45 · 3: 24 |
| by property model | model_B 59 · generic 70 · as_published 1 · model_A 1 |
| base fluid | variable 130 · frozen 1 |
| tier F | 7 |
| never cut | **97**: R, C, T and D's 40 core rows (priority 0, 1, and D's priority 2 apart from μ_r = 6.0) |
| projected solver time | **19.2 h** at V3's measured pace (`--summary`); P 1.7 h of it, D's cut group 4.0 h (μ_r 1.5: 2.6 h, μ_r 6.0: 1.5 h) |

## Flow rule (T and D)

ṁ_nf = ρ_nf(295.15 K) / ρ_w(295.15 K) × ṁ_w, with ṁ_w the **final-pass** solved flow of V2
`B4_rig_water_p000_mB_Re<400|800|1200|1600|2000>` (0.003650466 / 0.007758417 / 0.011912575 /
0.016082915 / 0.020261264 kg/s as typed into Fluent). For the generic fluid ρ_r = 1, so ṁ_nf = ṁ_w
exactly. This is block E's rule from V3 (D-157, confirmed as the headline basis by D-195).

## Sanity checks the generator enforces

- every `case_id` unique, no dot or space; every `as_published` row frozen; every `rig` row
  convective and no other; every hybrid row names its blend;
- every `mdot_override_kg_s` has a matching `flow_basis`, and every fixed-Re row has none;
- every twin and reference id exists in the V2/V3 files, every water flow equals V2's CSV, and every
  R, C and P row's seed equals its twin's matrix seed (so their pass-1 journals match);
- every block-P row can be matched to set B by the mixture's rules (model_B, spheres, single particle,
  variable, no override).
