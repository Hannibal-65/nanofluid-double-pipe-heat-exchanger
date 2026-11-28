# As-run results: the 20 readings of 24 to 25 November 2026 (15 on water, 3 on TiO₂, 2 on TiO₂ + ash)

**What this is:** the raw flows and temperatures of the team's file reduced with this script, beside the team sheet's own columns. Source file `energy_balance_as_run.csv`, SHA-256 `4177b13671418cc626e9c536235afe10603b0cfa7cd708fc53f9138197e9d998`. Every number below is printed by `asrun.py`; nothing is rounded by hand. **Written by:** the Chapter 9 analysis agent · **Status:** as-run analysis, updated 27 November 2026 with the team's answers.

**Stated by the team (27 November 2026).** Each row of the file is the average of readings logged over 2 minutes, taken after the rig ran for 15 minutes at each flow setting; steady state was taken as no change of more than 0.2 °C. No flow was timed: both flows were set and read on the rotameters. No wall thermocouple exists on the rig. The hot-side meter reads 0.4 to 4 L/min and the tube (cold-side) meter 0.2 to 1.8 L/min. The ambient temperature on the run night was about 26 to 27 °C. The tube loop holds 10 L of water (a 9.5 L tank and about 0.5 L in 6 m of half-inch tubing and fittings); 850 g of TiO₂ was added for 2 %, and 377 g of palm ash after it, 2 % by the same rule. The hot loop holds 14 L, 0.5 L of it in pipes and fittings. The file holds no time stamps. **Temperatures.** The four probes were checked in ice and in boiling water (`input/probe_check.csv`: ice reading a and boiling reading, in °C, hot inlet 0.2 and 99.6, hot outlet 0.3 and 99.8, tube inlet −0.1 and 99.4, tube outlet 0.2 and 99.7; the gains 100/(boiling − ice) recompute to 1.006, 1.005, 1.005, 1.005, the team's 1.006, 1.005, 1.005, 1.005). The readings were corrected with T = (T_read − a) G, and **the temperatures in the data file are the corrected ones; they are the ones reduced here.** **Run days.** From 17 to 23 November 2026 the rig was run about 3 hours each day; on the final night, 24 to 25 November, from 22:00 to 05:00, about 10 hours for each of the four members. The ambient temperature was about 26 to 27 °C. The ultrasonic bath was used to disperse the particles.

**Caveat on the comparison with the model.** The hot flow as run was 1.2 L/min against the model's 1.83 L/min, and the hot inlet 50 to 57 °C against 55 °C (62 and 55 °C on the suspensions). No model run exists at the conditions as run. The model values below are those of the prediction file fixed on 30 October 2026 (Tables P-2 and P-3), scaled only by the ratio of the inlet temperature differences where a duty is compared.

**Properties.** Water's density, c_p, viscosity and conductivity come from `analysis/scripts/props.py`, which holds the reference study's four polynomials (Alhulaifi, 2025, Eqs. 5 to 8), not a table lookup. The brief names Bergman and Lavine (2017, Table A.6); that table was not re-entered here, so the agreement with it is the writing master's independent check (balance within 0.6 point, U within 1 %), and this script's own agreement with the team sheet is in Section 8.

Geometry: A_o = π × 16 mm × 1.8 m = 0.09048 m² (the team sheet seems to use a 15.9 mm tube, A = 0.08991 m², -0.62 %); tube D_i = 14 mm; annulus hydraulic diameter 78 − 16 = 62 mm, flow area 45.77 cm².

## 1. Every reading, ours beside the team sheet's

Heat rates, balance, log-mean difference and U as read (flows as read from the rotameters). For the suspensions Section 5 shows the density correction of the cold rotameter. ε = (Q_h − Q_c)/[(Q_h + Q_c)/2] × 100, signed. U on the outside area of the copper tube from the mean of Q_h and Q_c.

| No. | Fluid, hot / tube flow, L/min | T1, T2, T3, T4, °C | Q_h, W (team) | Q_c, W (team) | ε, % (team) | LMTD, K (team) | U, W/m²K (team) | U on 15.9 mm, W/m²K | Re tube (team) | Re annulus (team) |
|---:|---|---|---|---|---|---|---|---:|---|---|
| 1 | Water, 1.2 / 1.2 | 50.4, 43.8, 31.1, 24.8 | 546.8 (545.9) | 525.5 (524.5) | +3.97 (+3.99) | 19.15 (19.15) | 309.5 (311) | 311.4 | 2178 (2193) | 469 (478) |
| 2 | Water, 1.2 / 1.2 | 50.2, 43.7, 31.5, 24.9 | 538.6 (537.7) | 550.5 (549.5) | -2.19 (-2.17) | 18.75 (18.75) | 321.0 (323) | 323.0 | 2190 (2205) | 468 (477) |
| 3 | Water, 1.2 / 1.2 | 50.1, 43.8, 31.7, 25.0 | 522.0 (521.1) | 558.8 (557.8) | -6.81 (-6.80) | 18.60 (18.60) | 321.1 (323) | 323.1 | 2197 (2213) | 468 (477) |
| 4 | Water, 1.2 / 1 | 50.2, 44.5, 32.2, 25.7 | 472.2 (471.4) | 451.7 (450.8) | +4.45 (+4.46) | 18.40 (18.40) | 277.5 (279) | 279.3 | 1854 (1868) | 471 (480) |
| 5 | Water, 1.2 / 1 | 50.1, 44.6, 32.2, 25.9 | 455.6 (454.9) | 437.8 (437.0) | +4.00 (+4.02) | 18.30 (18.30) | 269.8 (271) | 271.5 | 1858 (1873) | 471 (480) |
| 6 | Water, 1.2 / 1 | 50.1, 44.5, 32.2, 26.0 | 463.9 (463.1) | 430.8 (430.0) | +7.41 (+7.42) | 18.20 (18.20) | 271.7 (273) | 273.4 | 1860 (1875) | 471 (479) |
| 7 | Water, 1.2 / 0.715 | 50.9, 44.9, 33.8, 23.2 | 497.0 (496.1) | 526.7 (525.8) | -5.82 (-5.80) | 19.31 (19.31) | 293.0 (295) | 294.8 | 1313 (1323) | 476 (484) |
| 8 | Water, 1.2 / 0.715 | 50.8, 44.7, 33.5, 23.9 | 505.3 (504.4) | 477.0 (476.1) | +5.75 (+5.77) | 19.00 (19.00) | 285.8 (287) | 287.6 | 1319 (1329) | 475 (483) |
| 9 | Water, 1.2 / 0.715 | 50.8, 44.9, 33.4, 24.0 | 488.7 (487.9) | 467.1 (466.2) | +4.52 (+4.54) | 19.10 (19.10) | 276.6 (278) | 278.3 | 1319 (1329) | 475 (484) |
| 10 | Water, 1.2 / 0.715 | 50.9, 44.9, 33.4, 24.5 | 497.0 (496.1) | 442.2 (441.4) | +11.66 (+11.68) | 18.91 (18.91) | 274.4 (276) | 276.1 | 1326 (1336) | 476 (484) |
| 11 | Water, 1.2 / 0.466 | 57.0, 50.9, 37.6, 23.3 | 504.1 (503.2) | 462.8 (462.0) | +8.55 (+8.55) | 23.26 (23.26) | 229.7 (231) | 231.2 | 892 (899) | 525 (534) |
| 12 | Water, 1.2 / 0.466 | 57.1, 50.9, 37.6, 23.2 | 512.4 (511.5) | 466.1 (465.2) | +9.47 (+9.48) | 23.36 (23.36) | 231.5 (233) | 232.9 | 891 (899) | 526 (535) |
| 13 | Water, 1.2 / 0.466 | 57.1, 50.8, 37.5, 23.1 | 520.7 (519.7) | 466.1 (465.2) | +11.06 (+11.07) | 23.42 (23.42) | 232.9 (234) | 234.3 | 889 (897) | 525 (534) |
| 14 | Water, 1.2 / 0.466 | 57.1, 50.8, 37.7, 23.1 | 520.7 (519.7) | 472.5 (471.7) | +9.69 (+9.70) | 23.30 (23.30) | 235.5 (237) | 237.0 | 891 (899) | 525 (534) |
| 15 | Water, 1.2 / 0.466 | 57.0, 50.9, 37.7, 23.1 | 504.1 (503.2) | 472.5 (471.7) | +6.47 (+6.48) | 23.29 (23.29) | 231.7 (233) | 233.2 | 891 (899) | 525 (534) |
| 16 | TiO₂ 2 %, 0.9 / 1.2 | 62.8, 52.0, 31.4, 24.2 | 668.6 (667.3) | 597.0 (575.3) | +11.31 (+14.80) | 29.56 (29.56) | 236.6 (234) | 238.1 | n/a (2138) | 416 (422) |
| 17 | TiO₂ 2 %, 0.9 / 1.2 | 62.3, 52.0, 31.1, 24.1 | 637.7 (636.5) | 580.5 (559.4) | +9.39 (+12.89) | 29.52 (29.52) | 228.0 (226) | 229.5 | n/a (2128) | 414 (421) |
| 18 | TiO₂ 2 %, 0.9 / 1.2 | 62.1, 52.2, 31.0, 24.3 | 612.9 (611.8) | 555.6 (535.4) | +9.81 (+13.31) | 29.47 (29.47) | 219.1 (217) | 220.5 | n/a (2131) | 414 (421) |
| 19 | TiO₂ 2 % + ash 2 %, 1.4 / 0.6 | 54.8, 52.1, 35.7, 27.8 | 260.4 (259.9) | 322.9 (307.5) | -21.43 (-16.78) | 21.60 (21.60) | 149.2 (146) | 150.2 | n/a (1116) | 608 (618) |
| 20 | TiO₂ 2 % + ash 2 %, 1.4 / 0.6 | 54.9, 52.2, 35.3, 27.9 | 260.4 (259.9) | 302.4 (288.1) | -14.95 (-10.28) | 21.87 (21.87) | 142.2 (140) | 143.1 | n/a (1112) | 609 (619) |

Our Re in the tube uses D_i = 14 mm and the mixture's mass flow (water rows only are printed as Re of water). The annulus Re uses the hydraulic diameter 62 mm and the annulus flow area above; the team's Re_hot is 1.5 to 1.9 % above ours on every reading, which suggests a slightly different annulus bore or hydraulic diameter on the team sheet (not stated in the file). The suspension rows print n/a for the tube Re because the viscosity of the suspension was not measured.

## 2. Water: repeatability at each flow

Mean, range (largest minus smallest) and sample standard deviation (n − 1) over the repeated readings at each tube flow, of ε and of U.

| Tube flow, L/min | n | mean T1 − T4, K | ε mean, % | ε range, points | ε s, points | U mean, W/m²K | U range, W/m²K | U s, W/m²K | U range, % of mean | team U mean |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.2 | 3 | 25.3 | -1.68 | 10.79 | 5.41 | 317.2 | 11.7 | 6.7 | 3.7 | 319.0 |
| 1 | 3 | 24.3 | +5.28 | 3.40 | 1.85 | 273.0 | 7.7 | 4.0 | 2.8 | 274.3 |
| 0.715 | 4 | 26.9 | +4.03 | 17.48 | 7.27 | 282.4 | 18.6 | 8.6 | 6.6 | 284.0 |
| 0.466 | 5 | 33.9 | +9.05 | 4.59 | 1.70 | 232.3 | 5.8 | 2.1 | 2.5 | 233.6 |

**13 of 15 water readings lie inside ±10 %.** The range of ε is -6.8 to +11.7 %. Outside: reading 10 (0.715 L/min, +11.7 %), reading 13 (0.466 L/min, +11.1 %).

## 3. Uncertainty of each reading, 95 %, root-sum-square

Inputs (one place, top of the script). **Main case (A):** the hot flow ±4 % of a 4 L/min full scale (±0.16 L/min) and the tube flow ±4 % of a 1.8 L/min full scale (±0.072 L/min), as the team stated the meter ranges; each probe ±0.5 K; property and area terms 0 % and 0 %. **Case T (secondary):** the team sheet's own, with 4 L/min for both meters (tube flow ±0.16 L/min). **Case C:** the main flows with probes ±0.2 K, the value a calibration gives. Partial derivatives are taken numerically through the whole reduction, so the property changes with temperature are included.

- case A: MAIN: hot flow ±4 % of a 4 L/min scale (±0.16 L/min), tube flow ±4 % of a 1.8 L/min scale (±0.072 L/min), probes ±0.5 K
- case C: main flows, probes ±0.2 K (the value after calibration)
- case T: SECONDARY, the team sheet's own: both flows ±4 % of a 4 L/min scale, probes ±0.5 K

The flow error as a share of the reading (water readings; the hot flow was 1.2 L/min on every one):

| Tube flow, L/min | tube meter, main (±0.072 L/min), % of reading | tube meter, team sheet (±0.16 L/min), % of reading | hot meter at 1.2 L/min (±0.16 L/min), % of reading |
|---:|---:|---:|---:|
| 1.2 | 6.0 | 13.3 | 13.3 |
| 1 | 7.2 | 16.0 | 13.3 |
| 0.715 | 10.1 | 22.4 | 13.3 |
| 0.466 | 15.5 | 34.3 | 13.3 |

Main case (A), every reading (± at 95 %):

| No. | u(Q_h), W (%) | u(Q_c), W (%) | u(ε), points | u(U), W/m²K (%) |
|---:|---|---|---|---|
| 1 | 94 (17.1) | 67 (12.7) | 21.3 | 34 (11.0) |
| 2 | 93 (17.2) | 68 (12.3) | 21.1 | 35 (10.9) |
| 3 | 91 (17.4) | 68 (12.1) | 21.2 | 35 (10.8) |
| 4 | 86 (18.2) | 59 (13.0) | 22.4 | 32 (11.6) |
| 5 | 84 (18.5) | 58 (13.3) | 22.8 | 32 (11.8) |
| 6 | 85 (18.4) | 58 (13.5) | 22.8 | 32 (11.8) |
| 7 | 88 (17.8) | 64 (12.1) | 21.5 | 32 (10.9) |
| 8 | 89 (17.7) | 60 (12.5) | 21.6 | 32 (11.2) |
| 9 | 88 (17.9) | 59 (12.6) | 21.9 | 31 (11.3) |
| 10 | 88 (17.8) | 57 (12.8) | 21.9 | 31 (11.5) |
| 11 | 89 (17.7) | 75 (16.2) | 23.9 | 28 (12.2) |
| 12 | 90 (17.5) | 76 (16.2) | 23.8 | 28 (12.1) |
| 13 | 91 (17.4) | 76 (16.2) | 23.7 | 28 (12.1) |
| 14 | 91 (17.4) | 77 (16.2) | 23.7 | 28 (12.1) |
| 15 | 89 (17.7) | 77 (16.2) | 23.9 | 28 (12.2) |
| 16 | 127 (18.9) | 66 (11.5) | 22.0 | 27 (11.6) |
| 17 | 122 (19.1) | 66 (11.7) | 22.3 | 26 (11.7) |
| 18 | 117 (19.2) | 65 (12.1) | 22.6 | 25 (11.8) |
| 19 | 74 (28.6) | 46 (15.0) | 32.0 | 23 (15.5) |
| 20 | 74 (28.6) | 44 (15.3) | 32.4 | 22 (15.9) |

Over the 15 water readings (main case) the uncertainty of the balance runs from ±21.1 to ±23.9 points and that of U from ±10.8 to ±12.2 %.

The team sheet's own case (T), every reading, against the sheet's `eps_uncert_pct`:

| No. | u(ε), points, case T (team sheet) | u(U), % in case T |
|---:|---|---:|
| 1 | 24.4 (24.4) | 12.5 |
| 2 | 24.3 (24.3) | 12.4 |
| 3 | 24.3 (24.3) | 12.5 |
| 4 | 26.6 (26.6) | 13.5 |
| 5 | 26.9 (26.9) | 13.7 |
| 6 | 26.9 (26.9) | 13.7 |
| 7 | 29.3 (29.3) | 15.0 |
| 8 | 29.4 (29.4) | 14.8 |
| 9 | 29.6 (29.6) | 14.9 |
| 10 | 29.6 (29.6) | 14.8 |
| 11 | 38.9 (38.9) | 19.1 |
| 12 | 38.8 (38.8) | 19.0 |
| 13 | 38.7 (38.7) | 18.9 |
| 14 | 38.7 (38.7) | 19.0 |
| 15 | 38.9 (38.9) | 19.2 |
| 16 | 25.0 (25.0) | 12.8 |
| 17 | 25.3 (25.3) | 12.9 |
| 18 | 25.5 (25.5) | 13.0 |
| 19 | 39.8 (39.8) | 20.2 |
| 20 | 40.1 (40.1) | 20.2 |

Largest difference between our u(ε) in case T and the team sheet's `eps_uncert_pct`: **0.05 point**. The team sheet combined the relative uncertainties of Q_h and Q_c in quadrature, each built from ±4 % of a 4 L/min scale on both meters and ±0.5 K on each probe, with no property or area term; case T does the same through the numerical derivatives. The tube meter's range is 0.2 to 1.8 L/min, so the main case A uses its 1.8 L/min full scale.

Water, mean of the readings at each flow, u(U) as % of U:

| Tube flow, L/min | A (main) | C (probes ±0.2 K) | T (team sheet) |
|---:|---:|---:|---:|
| 1.2 | 10.9 | 8.0 | 12.5 |
| 1 | 11.8 | 8.5 | 13.7 |
| 0.715 | 11.2 | 8.9 | 14.9 |
| 0.466 | 12.1 | 10.5 | 19.0 |

Uncertainty of U in the main case: 10.9 % at 1.2 L/min and 12.1 % at 0.466 L/min.

## 4. Comparison with the model's two cases

Model values: Table P-2 (model without gravity) and Table P-3 (estimate for an annulus mixed by natural convection), read from the numbers behind them and cross-checked against the printed tables (largest difference after rounding: 0). For each case U is on the outside area 0.09048 m² from the mean of the two heat rates, the model's hot-side rate being the cold one plus 16.4 W. The model's flows are 0.466, 0.715, 0.965 and 1.216 L/min; the values at 1.0 and 1.2 L/min are linear interpolations in flow between neighbouring model flows (1.2 lies inside the range). The tube-only limit is h_i D_i/D_o with h_i the model's mean over the wall.

| Model flow, L/min | Q_c, W (no gravity) | duty ratio, estimate | U, no gravity | U, mixed estimate | tube-only limit |
|---:|---:|---:|---:|---:|---:|
| 0.2191 | 192.9 | 1.48 | 87.3 | 152.2 | 203.6 |
| 0.4657 | 226.1 | 1.72 | 90.9 | 175.0 | 249.7 |
| 0.7150 | 242.2 | 1.87 | 93.7 | 192.7 | 283.7 |
| 0.9653 | 252.4 | 1.99 | 95.9 | 207.1 | 312.0 |
| 1.2161 | 259.8 | 2.08 | 97.5 | 219.2 | 336.9 |

Measured against the model, per water flow (U measured = mean of the readings at that flow; duty = mean of Q_h and Q_c, the model's duty scaled by (T_hi − T_ci as run)/33.0 K):

| Tube flow, L/min | T_hi − T_ci, K | U measured | U no gravity | U mixed | limit | U / no gravity | U / mixed | U / tube-only limit | duty / no gravity | duty / mixed estimate | estimate's own ratio | duty / no gravity, cold side only |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.2 | 25.3 | 317.2 | 97.4 | 218.4 | 335.3 | 3.26 | 1.45 | 0.95 | 2.63 | 1.29 | 2.07 | 2.74 |
| 1 | 24.3 | 273.0 | 96.1 | 208.7 | 315.5 | 2.84 | 1.31 | 0.87 | 2.35 | 1.19 | 2.00 | 2.36 |
| 0.715 | 26.9 | 282.4 | 93.7 | 192.7 | 283.7 | 3.01 | 1.47 | 1.00 | 2.38 | 1.29 | 1.87 | 2.42 |
| 0.466 | 33.9 | 232.3 | 90.9 | 175.0 | 249.7 | 2.55 | 1.33 | 0.93 | 2.04 | 1.20 | 1.72 | 2.01 |

Over the four flows the measured duty is 2.04 to 2.63 times the model's without gravity, against the estimate's 1.72 to 2.07. These are comparisons of a rig run at a hot flow of 1.2 L/min with a model run at 1.83 L/min; the model was not re-solved at the conditions as run.

## 5. The suspension readings (a first trial)

Density by Equation (2.9): ρ = (1 − φ)ρ_w + Σφ_p ρ_p with ρ_TiO₂ = 4250 and ρ_ash = 1886 kg/m³; ρc_p mixed by volume with c_p of TiO₂ = 686 and of ash = 795 J/kg·K. These are the values of Chapter 4 Section 4.7 ("TiO₂ 686 J/kg·K, ash 795 J/kg·K placeholder") and Section 4.3 (4250 and 1886 kg/m³): **they do not differ**. The fluid is taken as 2 % TiO₂ (readings 16 to 18) and 2 % TiO₂ + 2 % ash, 4 % in all (readings 19 and 20), which the file does not state beyond its labels. The hot side is water.

| No. | Fluid | ρ, kg/m³ | ρc_p, MJ/m³K | Q_c as read, W | Q_c with correction, W | correction | team Q_cold, W | ε as read, % | ε corrected, % | team ε, % | U as read | U corrected | team U |
|---:|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 16 | TiO₂ 2 % | 1063 | 4.146 | 597.0 | 576.1 | ×0.965 | 575.3 | +11.3 | +14.9 | +14.8 | 237 | 233 | 234 |
| 17 | TiO₂ 2 % | 1063 | 4.146 | 580.5 | 560.1 | ×0.965 | 559.4 | +9.4 | +12.9 | +12.9 | 228 | 224 | 226 |
| 18 | TiO₂ 2 % | 1063 | 4.146 | 555.6 | 536.1 | ×0.965 | 535.4 | +9.8 | +13.4 | +13.3 | 219 | 215 | 217 |
| 19 | TiO₂ 2 % + ash 2 % | 1080 | 4.087 | 322.9 | 307.4 | ×0.952 | 307.5 | -21.4 | -16.6 | -16.8 | 149 | 145 | 146 |
| 20 | TiO₂ 2 % + ash 2 % | 1080 | 4.087 | 302.4 | 287.9 | ×0.952 | 288.1 | -15.0 | -10.1 | -10.3 | 142 | 139 | 140 |

Q_c with the flow as read differs from the team sheet's Q_cold_W by up to 5.0 %; with the density correction of the rotameter (×0.965 for TiO₂, ×0.952 for the hybrid, from the flags) it differs by up to 0.1 %. **The corrected flow reproduces the team's Q_cold_W.** The correction multiplies the cold flow reading; the viscosity effect on the float is not corrected, as the flags say.

Uncertainty, case A, with the corrected flow; the hybrid's hot ΔT is only 2.7 K, so the probe error alone is large on Q_h:

| No. | u(Q_h), % | u(Q_c), % | u(ε), points | u(U), % |
|---:|---:|---:|---:|---:|
| 16 | 18.9 | 11.5 | 22.0 | 11.6 |
| 17 | 19.1 | 11.7 | 22.3 | 11.7 |
| 18 | 19.2 | 12.1 | 22.6 | 11.8 |
| 19 | 28.6 | 15.0 | 32.0 | 15.5 |
| 20 | 28.6 | 15.3 | 32.4 | 15.9 |

No change in heat transfer is claimed, and no comparison with a prediction is made, for these five readings.

## 6. The fluid dose and the float correction of the tube meter

**Dose rule** m = φ V ρ_p, with V = 10 L the water volume of the tube loop (φ = 0.02): TiO₂ 0.02 × 0.01 m³ × 4250 kg/m³ = 850.0 g, against 850 g added (-0.00 %); palm ash 0.02 × 0.01 m³ × 1886 kg/m³ = 377.2 g, against 377 g added (-0.05 %). Both doses agree with the rule.

**Volume fraction in the mixture itself** (particle volume over total volume, volumes taken as additive): the TiO₂ alone is 0.200 L in 10 L of water, 1.96 % of 10.20 L. After the ash (0.200 L) the mixture is 10.40 L, with 1.92 % TiO₂ and 1.92 % ash (3.85 % in all). The reduction above uses 2 % and 2 % (the dose rule's value).
With the mixture's own fractions in place of 2 % the cold heat rate changes by +0.01 to +0.07 % (readings 16 to 20).

**The float correction (Equation (3.12) of Chapter 3, steel float 8000 kg/m³, water 999.64 kg/m³).** For TiO₂ at 2 % (ρ = 1064.65 kg/m³) the factor is 0.9645; the team used 0.965. For the mixture with 2 % TiO₂ and 2 % ash, ρ = 0.96 × 999.64 + 0.02 × 4250 + 0.02 ρ_ash. The team's 0.952 is reproduced by ρ_ash = 2213 kg/m³ (any value from 2164 to 2263 kg/m³ rounds to 0.952). With 2200 kg/m³, the placeholder the model used, the factor is 0.9521; with the measured 1886 kg/m³ it is 0.9553, which is +0.34 % from the 2200 value. The tube flow, and so Q_c, of readings 19 and 20 would be +0.35 % larger with the factor for 1886 kg/m³ than with 0.952.

## 7. Reading the file: what looks unusual

- The hot flow was 1.2 L/min on every water reading against the model's 1.83 L/min; the hot inlet was 50.1 to 50.9 °C at three tube flows and 57.0 to 57.1 °C at 0.466 L/min.
- Tube flows 0.466 and 0.715 L/min are the model's own flows; 1.0 and 1.2 L/min are not (the model has 0.965 and 1.216).
- The team sheet's `cold_meter_should_read` is 0.93 to 1.12 times the cold rotameter reading on the water rows, and `hot_meter_should_read` is 0.89 to 1.07 times the hot reading (the hot reading was 1.2 on every row). No flow was timed, so these targets are not checked against a collected volume.
- **The file holds 20 readings (15 water, 3 TiO₂, 2 hybrid), not 19 as the brief and the plan say.**
- The file has no `time` entries, and its `hot_timed_Lmin` and `cold_timed_Lmin` columns are empty on all 20 rows: no flow was timed on the run night.
- On readings 19 and 20 the hybrid's hot ΔT is 2.7 K, so a probe error of 0.5 K is ±26 % on Q_h (the team's own flag).
- Reading 19's group name has the suffix "(H=0.9, C=1.2)" although its flows are 1.4 and 0.6 L/min: the label of the group is not the setting. The flows in the numeric columns are used.

## 8. What reproduces and what does not (water readings against the team sheet)

| Quantity | Largest difference, ours (flows as read) against the team sheet | Limit of the check |
|---|---:|---:|
| Q_h | 0.18 % | 2 % |
| Q_c | 0.19 % | 2 % |
| LMTD | 0.02 % | 2 % |
| U (on 16 mm) | 0.68 % | 2 % |
| U (on 15.9 mm) | 0.19 % | for information |
| ε | 0.02 points | 1 point |

Reproduced: heat rates, balance, LMTD and U of every water reading; the team's ε definition (signed, (Q_h − Q_c) over the mean); the team's uncertainty of ε (Section 3, case T); the suspension Q_cold with the density correction. Not reproduced: the team's annulus Reynolds number (different annulus geometry, not stated in the file); nothing else.

## Open questions

1. Which annulus bore and hydraulic diameter did the team sheet use for Re_hot?
2. Was palm ash run alone? (The file has no such reading.)

