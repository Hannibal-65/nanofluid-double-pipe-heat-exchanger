# Predictions addendum: the loadings of Run Sheets v1.2

**What this is:** what the numerical model predicts for the three fluids the rig now runs (TiO₂ 2 %, palm ash 2 %, hybrid 1 % + 1 %), added beside the frozen predictions. `PREDICTIONS_FOR_THE_RIG.md` (frozen 30 October, D-317) is not edited.
**For:** the Chapter 9 agent and the team at the rig. **Written by:** CH08 agent · **Status:** version 1, estimates, 14 November 2026 at 21:48, before any nanofluid session and before any nanofluid reading exists. The solved values are added in version 2 with the time each case was solved.

## 1. Where each prediction comes from

| Fluid at the new loading | Session | Set B | Set A |
|---|---|---|---|
| TiO₂ 2 % | Mon 16 Nov | solved and frozen (Table P-5 of the frozen file, +3.62 % mean of five flows, dispersed viscosity) | estimate below; solving in campaign V5 |
| Palm ash 2 % | Tue 17 Nov | estimate below; solving in campaign V5 | estimate below; solving in campaign V5 |
| Hybrid 1 % + 1 % | Wed 18 Nov | estimate below; solving in campaign V5 | estimate below; solving in campaign V5 |

Campaign V5 is `task0/SDP2_CFD_Windows_Package_V5.zip` (27 cases, about 4 h): two regression cases that must reproduce campaign V4 to 0.1 %, then the 25 new cases in the order of the sessions. Same model, mesh, gates and stopping rule as campaign V4.

## 2. Inputs, fixed before any reading

| Input | Value | Status |
|---|---|---|
| Palm-ash particle density | 1886 kg/m³ | the team's flask measurement, 10 November (one batch) |
| Palm-ash conductivity and specific heat | 0.5 W/m·K, 795 J/kg·K | placeholders, as in every earlier campaign |
| TiO₂ | 4250 kg/m³, 8.4 W/m·K, 686 J/kg·K, 40 nm | textbook placeholders, as in every earlier campaign |
| Hybrid | equal volumes of the two 2 % parents: ash 1 % + TiO₂ 1 %; each parent's ratio at the total 2 %, weighted by volume | the rule of Section 8.7 |
| Basis | equal volumetric flow, at the five water flows (0.219 to 1.216 L/min) | as the rig sets it |
| Rig | hot water 55 °C at 1.83 L/min, cold inlet 22 °C | Run Sheets v1.2 |

## 3. The estimates (version 1)

Change in bulk-mean h against water at equal volumetric flow, %. Every value here is an **estimate**, to be replaced by the solved case.

| Fluid | Set | Re-400 flow | Re-800 | Re-1200 | Re-1600 | Re-2000 | Mean of five flows |
|---|---|---:|---:|---:|---:|---:|---:|
| TiO₂ 2 % | A | +3.54 | +3.38 | +3.23 | +3.11 | +3.00 | **+3.25** |
| Palm ash 2 % | A | +2.28 | +2.05 | +1.81 | +1.64 | +1.48 | **+1.85** |
| Palm ash 2 % | B | −0.71 | −0.82 | −0.93 | −1.05 | −1.18 | **−0.94** |
| Hybrid 1 % + 1 % | A | +2.92 | +2.72 | +2.53 | +2.39 | +2.25 | **+2.56** |
| Hybrid 1 % + 1 % | B | +1.64 | +1.45 | +1.27 | +1.14 | +1.02 | **+1.31** |

How they are made: the property rule of Sections 8.5 and 8.8, ln(h/h_w) = a ln k_r + b ln (ρc_p)_r + c ln μ_r, with the exponents a, b and c of each flow (a 0.848 to 0.727, b 0.271 to 0.332, c −0.003 to −0.024), and the property ratios of each fluid at 295.15 K from the campaign's property module with the ash density of 1886 kg/m³:

| Fluid | Set | k_r | (ρc_p)_r | μ_r |
|---|---|---:|---:|---:|
| TiO₂ 2 % | A | 1.0275 | 1.0472 | 1.2508 |
| Palm ash 2 % | A | 1.0275 | 1.0012 | 1.2508 |
| Palm ash 2 % | B | 0.9965 | 0.9872 | 1.2266 |
| Hybrid | A | 1.0275 | 1.0242 | 1.2508 |
| Hybrid | B | 1.0230 | 0.9906 | 1.1392 |

**How good the estimate is.** The rule was tested on the cases that are solved, before it was used:
- TiO₂ 2 %, set B: the rule gives +3.24 to +4.00 % at the five flows against +3.40 to +3.99 % solved, worst 0.16 point (Re-2000 flow), mean of five flows 0.06 point low;
- TiO₂ 1 %, set B: worst 0.08 point;
- all 18 solved cells at 0.6 % (three fluids, two sets, three flows): worst 0.04 point.

The brief's other method, a straight line through the 0.3 % and 0.6 % cells extended to 2 %, does as well on TiO₂ (worst 0.03 point) and gives +3.22 % for TiO₂ set A. It is not used for the ash and the hybrid. Set B's ash viscosity, 1 + 1.9φ + 471.4φ², is quadratic in the loading, so a straight line in φ misses its rise: it gives −0.79 % where the rule gives −0.94 %. There is no 0.3 % hybrid to draw the line from.

## 4. What the estimates say before the rig runs

- **TiO₂ 2 %:** +3.25 % (set A, estimate) and +3.62 % (set B, solved). Both lie above the band of 1.2 to 2.9 % (mean of five flows, frozen Table P-6), so the rig is expected to resolve it under either set, provided the scatter is pooled over the campaign (with one session's blocks alone the wide end is 3.85 %).
- **Palm ash 2 %:** the two sets disagree in sign, +1.85 % (A) and −0.94 % (B), a gap of 2.8 points. Set A takes the conductivity from the loading alone; set B takes it from the ash's own conductivity, and the placeholder 0.5 W/m·K lies below water's 0.60. Set B's value therefore rests on that placeholder: with 1.0 W/m·K it becomes +0.20 % and with 1.5 W/m·K +0.98 % (same rule). The measured density changes it by 0.04 point against the old 2200 kg/m³.
- **Hybrid 1 % + 1 %:** +2.56 % (A) and +1.31 % (B). Each lies within 0.04 point of the mean of its two parents, as at 0.6 %, so the hybrid session tests the mean of the two parents' measured changes.

## 5. How this file is completed

1. When campaign V5 returns, version 2 of this file adds, for each fluid and set, the solved change at each flow and the date and time the case finished on the Windows PC, taken from its `summary.json`.
2. A solved case replaces its estimate. Version 1 stays in the logs (its SHA-256 is recorded as D-501), so the estimate and the solved value can both be shown.
3. If a case is not solved before its session, Chapter 9 uses the estimate above and says so in one sentence, and reports the solved case beside it when it arrives.
4. Nothing here is changed after a measured value is seen, except by adding the solved case.

## Open questions

1. When can Team T run campaign V5, and is the Windows PC free for about 4 hours on Sunday 15 November? (Abdullah)
2. Is the ash's thermal conductivity measurable this week? It decides the sign of set B's prediction for the ash, and nothing else in this file depends so much on one input.
