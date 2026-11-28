# Chapter 9, Draft 2: quoted numbers

**What this is:** every number Chapter 9 prints that does not come from `asrun_numbers.json` or from the readings as taken (`input/energy_balance_as_run.csv`), with its source. The build script reads the first column of the table below. **Written by:** Chapter 9 agent · **Date:** 25 November 2026.

| Value | Source | Where |
|---|---|---|
| 24 | date of the run night, 24 to 25 November 2026 (06_DRAFT2_PLAN section 1) | 9.1, 9.7 |
| 25 | same | 9.1, 9.7 |
| 2026 | year | 9.1, 9.3, 9.7 |
| 30 | 30 October 2026, the prediction file fixed (Chapter 8 Section 8.9) | 9.3, 9.7 |
| 20 | readings in the file | 9.1, 9.5, 9.7 |
| 15 | water readings | 9.1, 9.2 |
| 13 | water readings inside ±10 % (water.inside10) | 9.2 |
| 1.83 | design hot flow, L/min (Chapter 3; Table P-2) | 9.1, 9.3 |
| 55 | design hot inlet, °C (Chapter 3) | 9.1, 9.3 |
| 50 | lowest hot inlet as run, rounded from 50.1 (Table 9.1) | 9.1, 9.3 |
| 57 | highest hot inlet as run on water, rounded from 57.1 (Table 9.1) | 9.1, 9.2, 9.3 |
| 0.016 | tube outside diameter, m (Chapter 3; asrun.py D_O) | Calc. 9.1 |
| 1.8 | heated length, m (Chapter 3; asrun.py L) | Calc. 9.1 |
| 15.9 | tube diameter the team sheet uses, mm (asrun.py D_O_TEAM) | 9.2 |
| 16 | tube outside diameter, mm | 9.2 |
| 33.0 | the model's inlet temperature difference, 55 − 22 K (asrun.py) | 9.3 |
| 10 | the ±10 % balance limit; 10⁻³ in Calculation 9.1 | 9.2, 9.5 |
| 0.5 | probe error, K, the team sheet's value (asrun.py PROBE_C) | 9.5, 9.6 |
| 4 | flow error, % of full scale, and the 4 L/min scale (asrun.py FLOW_PCT_FS, FS) | 9.2, 9.6 |
| 69 | Gr/Re² in the annulus, low end (Chapter 8 Section 8.10.3) | 9.4 |
| 82 | Gr/Re² in the annulus, high end (Chapter 8 Section 8.10.3) | 9.4 |
| 4250 | TiO₂ density, kg/m³ (Chapter 4 Section 4.3; asrun.py) | 9.5 |
| 686 | TiO₂ c_p, J/kg·K (asrun.py) | 9.5 |
| 1886 | palm ash density, kg/m³ (Chapter 4 Section 4.3) | 9.5 |
| 795 | palm ash c_p placeholder, J/kg·K (asrun.py) | 9.5 |
| 0.965 | the team sheet's density correction of the tube rotameter, TiO₂ (file flags) | 9.5 |
| 0.952 | same, the mixture (file flags) | 9.5 |
| 3 | "about 3 %": predicted change in h for TiO₂ at 2 %, +3.25 % (set A) and +3.62 % (set B) (Chapter 8 Table 8.10) | 9.5, 9.6, 9.7 |
| 1 | "about 1 %": flow accuracy a test of that change needs (06_DRAFT2_PLAN section 2 item 5; Chapter 4 Section 4.7, Chapter 8 Section 8.9) | 9.6, 9.7 |
| 2.08 | the estimate's duty ratio at the model's 1.216 L/min (model1p216.estimate_ratio) | Fig. 9.3 caption |
| 17 | trial runs from 17 November 2026 (team, fact.run_days) | 9.1 |
| 23 | trial runs to 23 November 2026 (team) | 9.1 |
| 22 | 22:00, start of the final night (fact.run_night) | 9.1 |
| 05 | 05:00, end of the final night (fact.run_night) | 9.1 |
| 00 | 22:00 | 9.1 |
| 75 | the sieve the ash passed, µm (team's answer of 27 November; Section 4.3) | 9.5 |
| 14 | bore of the copper tube, mm (Table 3.1) | 9.5 |
| 4.9 | time for a 75 µm ash grain to settle across the bore, s (Section 2.6.4, Table 2.8) | 9.5 |
