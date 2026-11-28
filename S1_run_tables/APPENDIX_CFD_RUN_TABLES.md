# Appendix: the runs of the numerical campaign

**What this is:** every run of the three campaigns, the mesh study, the scripts and the journals, for the report's appendix.
**For:** the Chapter 0 agent, who gives it its appendix letter.
**Written by:** CH08 agent · **Date:** 30 October 2026 · **Status:** complete, generated from the result files
**→ feeds** the report's appendices; the same tables are Appendix 8.A of the LaTeX chapter
**Script:** `REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/h01_handoffs.py`. It is generated: correct the script, not this file.

## How to read the tables

There are 413 runs in three campaigns, with 49.9 h of solver time, and every run passed its hard gates (Section 4.8.8). h and Nu are on the bulk-mean definition. "Cond." is the set of conditions of Table M-2: reference, bridging or rig. "Set" is the property set: "ref. study" for the properties of the reference study, A, B, or the generic fluid of Section 8.8. "Basis" is what the run holds equal. Re is the Reynolds number of the run at its solved bulk properties, which on equal-flow rows differs from the Re in the run's name. T_out is the mass-weighted tube-side outlet, Q the heat through the inner wall, Δp the tube-side pressure drop. "Passes" is the number of solver passes.

Twenty rows are not quoted as they stand, and each is marked in the last column. **a:** 16 hybrid runs of the first campaign, superseded by the hybrid runs of the second, which use the blend of Section 4.8.3. **b:** `B4_rig_TiO2_0p3_p003_mB_Re2000`, which stopped before its wall temperature had settled. **c:** three runs of the second campaign whose values here are those of their re-solve in the third (block C). Chapter 8 uses no marked row, apart from the three marked c at their re-solved values. The regression run `R_rig_HYB_WA_TiO2_ownphi_p006_mB_Re800` keeps the earlier hybrid blend on purpose and is not quoted either.

## Journals

Each pass of each run has one Fluent journal, the exact text given to the solver. The model and solver lines are the same in all of them (`analysis/A02_verification.md`, §4.1).

| Campaign | Runs | Journals | Where |
|---|---:|---:|---|
| First (V2) | 170 | 350 | `SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data/<block>/<run>/pass<n>/journal.jou` |
| Second (V3) | 116 | 178 | `RESULTS_TO_BRING_BACK_V3/data/<block>/<run>/pass<n>/journal.jou` |
| Third (V4) | 127 | 254 | `RESULTS_TO_BRING_BACK_V4/data/<block>/<run>/pass<n>/journal.jou` |
| All | 413 | 782 |  |

Beside each journal, the run folder holds `monitors.csv`, `residuals.csv`, `transcript.trn`, and, one level up, `summary.json`, `report.txt`, `axial_profiles.csv`, `radial_profiles.csv`, `field.csv`, `axis_export.txt` and `wall_profile.txt`. The run tables are `ALL_RESULTS.csv` in the `data/` folder of each campaign.

## Scripts

| Script (in `WINDOWS_CFD_PACKAGE_V4/scripts/`) | What it does |
|---|---|
| `mesh/make_mesh.py` | writes the Fluent mesh; the mesh files carry the MD5 that gate G16 checks |
| `04_PROPERTY_CALCULATOR_CORRECTED.py` | water polynomials, the particles, the reference study's rules, the annulus flow |
| `05_PROPERTY_MODELS_V3.py` | set A, set B, the shapes, both specific-heat rules |
| `06_PROPERTY_MODELS_V4.py` | the hybrid blend, the specific-heat override, constant properties at the inlet |
| `07_PROPERTY_MODELS_V5.py` | the two viscosity rules of the loading sweep, the generic fluid |
| `run_case.py` | one case: journal, Fluent, passes, reduction, gates, summary.json |
| `run_batch.py` | the campaign: the order of the cases, resume after a stop |
| `cfdpost.py` | axial and radial profiles and field files from Fluent's exports |
| `collect_results.py` | the run table ALL_RESULTS.csv and the campaign summaries |
| `check_twin_journals.py` | each new campaign's journals against the earlier campaign's, line by line |
| `check_v2_inputs.py` | the inputs of later campaigns against the first campaign's |

Earlier copies are in `WINDOWS_CFD_PACKAGE_V3/` and in the V2 package. The mesh files are `A10_rig.msh`, MD5 `5c6fbcae6cb0130efa92992d5fd8c9b4`, and `A10_alhulaifi.msh`, MD5 `8aa741c7352dc04333893db8c4212dc1`. The scripts that turn the runs into the numbers of Chapter 8 are in `REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/`, and those of its figures and number macros in `chapter/figs/`.

## The mesh study

The 26 grid runs of 22 September lie outside the 413, as do 2 further runs in the first campaign's `grid_check/` folder. Together they are the mesh study of 28 runs reported in Section 8.2. Source: `RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study/GRID_RESULTS.csv`.

| Grid | Branch | Fluid | Cells along | Cells across | Cells | Nu | Δp, Pa |
|---|---|---|---:|---:|---:|---:|---:|
| `A01` | A | CuO | 300 | 140 | 42000 | 7.12769 | 34.055 |
| `A02` | A | CuO | 350 | 140 | 49000 | 7.12236 | 34.065 |
| `A03` | A | CuO | 450 | 140 | 63000 | 7.11933 | 34.073 |
| `A04` | A | CuO | 550 | 140 | 77000 | 7.11838 | 34.082 |
| `A05` | A | CuO | 650 | 140 | 91000 | 7.11639 | 34.093 |
| `A06` | A | CuO | 750 | 140 | 105000 | 7.11577 | 34.103 |
| `A07` | A | CuO | 850 | 140 | 119000 | 7.11560 | 34.113 |
| `A08` | A | CuO | 950 | 140 | 133000 | 7.11497 | 34.123 |
| `A09` | A | CuO | 1050 | 140 | 147000 | 7.11476 | 34.132 |
| `A10` | A | CuO | 1150 | 140 | 161000 | 7.11471 | 34.140 |
| `B070` | B | CuO | 1150 | 70 | 80500 | 7.10327 | 34.078 |
| `B210` | B | CuO | 1150 | 210 | 241500 | 7.13092 | 34.142 |
| `B280` | B | CuO | 1150 | 280 | 322000 | 7.12850 | 34.163 |
| `Bb070` | Bb | CuO | 1150 | 70 | 80500 | 7.10693 | 34.091 |
| `Bb210` | Bb | CuO | 1150 | 210 | 241500 | 7.11957 | 34.146 |
| `Bb280` | Bb | CuO | 1150 | 280 | 322000 | 7.12134 | 34.146 |
| `C025` | C | CuO | 1150 | 140 | 161000 | 7.11357 | 34.139 |
| `C100` | C | CuO | 1150 | 140 | 161000 | 7.11573 | 34.130 |
| `A01` | A | water | 300 | 140 | 42000 | 6.26264 | 14.226 |
| `A05` | A | water | 650 | 140 | 91000 | 6.25427 | 14.241 |
| `A10` | A | water | 1150 | 140 | 161000 | 6.25283 | 14.261 |
| `B070` | B | water | 1150 | 70 | 80500 | 6.24290 | 14.235 |
| `B210` | B | water | 1150 | 210 | 241500 | 6.25497 | 14.264 |
| `B280` | B | water | 1150 | 280 | 322000 | 6.25655 | 14.266 |
| `C025` | C | water | 1150 | 140 | 161000 | 6.25142 | 14.260 |
| `C100` | C | water | 1150 | 140 | 161000 | 6.25384 | 14.257 |

## First campaign (V2), 170 runs

| Run | Cond. | Fluid | φ, % | Set | Basis | Re | ṁ, g/s | T_out, °C | Q, W | h, W/m²K | Nu | Δp, Pa | Passes | Note |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `B0_alh_CuO_p050_asp_Re800` | reference | CuO | 5 | ref. study | same Re | 800 | 13.337 | 27.65 | 301.2 | 338.4 | 7.115 | 34.14 | 2 |  |
| `B0_our_TiO2_p006_mB_Re800` | bridging | TiO2 | 0.6 | B | same Re | 802 | 7.748 | 30.52 | 270.0 | 289.9 | 6.575 | 12.80 | 2 |  |
| `B0_rig_water_p000_mB_Re800` | rig | water | 0 | B | same Re | 801 | 7.758 | 28.97 | 226.1 | 285.4 | 6.582 | 13.30 | 2 |  |
| `B1_alh_Al2O3_p050_asp_Re1200` | reference | Al2O3 | 5 | ref. study | same Re | 1200 | 20.404 | 25.91 | 319.7 | 390.7 | 8.136 | 63.39 | 2 |  |
| `B1_alh_Al2O3_p050_asp_Re1600` | reference | Al2O3 | 5 | ref. study | same Re | 1600 | 27.490 | 25.00 | 331.1 | 431.2 | 9.001 | 90.71 | 2 |  |
| `B1_alh_Al2O3_p050_asp_Re2000` | reference | Al2O3 | 5 | ref. study | same Re | 2000 | 34.586 | 24.45 | 339.3 | 466.7 | 9.758 | 120.34 | 2 |  |
| `B1_alh_Al2O3_p050_asp_Re400` | reference | Al2O3 | 5 | ref. study | same Re | 400 | 6.322 | 32.53 | 266.9 | 279.3 | 5.713 | 16.37 | 2 |  |
| `B1_alh_Al2O3_p050_asp_Re800` | reference | Al2O3 | 5 | ref. study | same Re | 800 | 13.337 | 27.65 | 302.2 | 342.5 | 7.098 | 38.53 | 2 |  |
| `B1_alh_Al2O3_p050_mB_Re2000` | reference | Al2O3 | 5 | B | same Re | 2002 | 22.864 | 25.76 | 312.1 | 427.2 | 8.606 | 47.95 | 2 |  |
| `B1_alh_Al2O3_p050_mB_Re800` | reference | Al2O3 | 5 | B | same Re | 803 | 8.673 | 30.70 | 274.4 | 319.8 | 6.399 | 14.57 | 2 |  |
| `B1_alh_CuO_p050_asp_Re1200` | reference | CuO | 5 | ref. study | same Re | 1200 | 20.404 | 25.91 | 318.8 | 386.2 | 8.157 | 56.18 | 2 |  |
| `B1_alh_CuO_p050_asp_Re1600` | reference | CuO | 5 | ref. study | same Re | 1600 | 27.490 | 25.00 | 330.2 | 426.2 | 9.026 | 80.39 | 2 |  |
| `B1_alh_CuO_p050_asp_Re2000` | reference | CuO | 5 | ref. study | same Re | 2000 | 34.585 | 24.45 | 338.4 | 461.4 | 9.787 | 106.64 | 2 |  |
| `B1_alh_CuO_p050_asp_Re400` | reference | CuO | 5 | ref. study | same Re | 400 | 6.322 | 32.52 | 265.8 | 275.8 | 5.723 | 14.51 | 2 |  |
| `B1_alh_CuO_p050_asp_Re800` | reference | CuO | 5 | ref. study | same Re | 800 | 13.337 | 27.65 | 301.2 | 338.4 | 7.115 | 34.14 | 2 |  |
| `B1_alh_CuO_p050_mB_Re2000` | reference | CuO | 5 | B | same Re | 2002 | 22.763 | 26.17 | 308.1 | 411.0 | 8.320 | 41.97 | 2 |  |
| `B1_alh_CuO_p050_mB_Re800` | reference | CuO | 5 | B | same Re | 804 | 8.595 | 31.62 | 268.6 | 308.6 | 6.201 | 12.64 | 2 |  |
| `B1_alh_Cu_p050_asp_Re1200` | reference | Cu | 5 | ref. study | same Re | 1200 | 20.394 | 25.95 | 321.7 | 401.3 | 8.047 | 51.15 | 2 |  |
| `B1_alh_Cu_p050_asp_Re1600` | reference | Cu | 5 | ref. study | same Re | 1600 | 27.480 | 25.04 | 332.9 | 442.6 | 8.898 | 73.21 | 2 |  |
| `B1_alh_Cu_p050_asp_Re2000` | reference | Cu | 5 | ref. study | same Re | 2000 | 34.576 | 24.47 | 341.1 | 478.9 | 9.643 | 97.14 | 2 |  |
| `B1_alh_Cu_p050_asp_Re400` | reference | Cu | 5 | ref. study | same Re | 400 | 6.312 | 32.68 | 268.9 | 287.8 | 5.669 | 13.18 | 2 |  |
| `B1_alh_Cu_p050_asp_Re800` | reference | Cu | 5 | ref. study | same Re | 800 | 13.327 | 27.72 | 304.3 | 352.1 | 7.027 | 31.07 | 2 |  |
| `B1_alh_Cu_p050_mB_Re2000` | reference | Cu | 5 | B | same Re | 2003 | 22.668 | 26.55 | 305.4 | 402.9 | 8.058 | 37.86 | 2 |  |
| `B1_alh_Cu_p050_mB_Re800` | reference | Cu | 5 | B | same Re | 800 | 8.466 | 32.55 | 264.2 | 303.2 | 6.013 | 11.22 | 3 |  |
| `B1_alh_FlyAsh_p050_asp_Re1200` | reference | FlyAsh | 5 | ref. study | same Re | 1200 | 20.418 | 25.85 | 315.2 | 368.7 | 8.299 | 73.20 | 2 |  |
| `B1_alh_FlyAsh_p050_asp_Re1600` | reference | FlyAsh | 5 | ref. study | same Re | 1600 | 27.503 | 24.96 | 326.7 | 407.3 | 9.190 | 104.70 | 2 |  |
| `B1_alh_FlyAsh_p050_asp_Re2000` | reference | FlyAsh | 5 | ref. study | same Re | 2000 | 34.598 | 24.41 | 335.2 | 441.1 | 9.970 | 138.87 | 2 |  |
| `B1_alh_FlyAsh_p050_asp_Re400` | reference | FlyAsh | 5 | ref. study | same Re | 400 | 6.335 | 32.31 | 261.9 | 261.9 | 5.794 | 18.96 | 2 |  |
| `B1_alh_FlyAsh_p050_asp_Re800` | reference | FlyAsh | 5 | ref. study | same Re | 800 | 13.351 | 27.55 | 297.4 | 322.6 | 7.228 | 44.52 | 2 |  |
| `B1_alh_FlyAsh_p050_mB_Re2000` | reference | FlyAsh | 5 | B | same Re | 2001 | 22.987 | 25.27 | 306.3 | 382.8 | 9.454 | 55.63 | 2 |  |
| `B1_alh_FlyAsh_p050_mB_Re800` | reference | FlyAsh | 5 | B | same Re | 802 | 8.778 | 29.51 | 268.7 | 282.3 | 6.931 | 17.07 | 2 |  |
| `B1_alh_SiO2_p050_asp_Re1200` | reference | SiO2 | 5 | ref. study | same Re | 1200 | 20.412 | 25.87 | 316.8 | 376.5 | 8.235 | 67.63 | 2 |  |
| `B1_alh_SiO2_p050_asp_Re1600` | reference | SiO2 | 5 | ref. study | same Re | 1600 | 27.497 | 24.98 | 328.3 | 415.8 | 9.116 | 96.75 | 2 |  |
| `B1_alh_SiO2_p050_asp_Re2000` | reference | SiO2 | 5 | ref. study | same Re | 2000 | 34.593 | 24.43 | 336.7 | 450.2 | 9.888 | 128.34 | 2 |  |
| `B1_alh_SiO2_p050_asp_Re400` | reference | SiO2 | 5 | ref. study | same Re | 400 | 6.330 | 32.40 | 263.7 | 268.1 | 5.762 | 17.50 | 2 |  |
| `B1_alh_SiO2_p050_asp_Re800` | reference | SiO2 | 5 | ref. study | same Re | 800 | 13.345 | 27.60 | 299.1 | 329.7 | 7.177 | 41.12 | 2 |  |
| `B1_alh_SiO2_p050_mB_Re2000` | reference | SiO2 | 5 | B | same Re | 2002 | 22.921 | 25.53 | 308.9 | 402.5 | 8.990 | 51.23 | 2 |  |
| `B1_alh_SiO2_p050_mB_Re800` | reference | SiO2 | 5 | B | same Re | 803 | 8.722 | 30.14 | 271.1 | 298.9 | 6.635 | 15.64 | 2 |  |
| `B1_alh_water_p000_asp_Re1200` | reference | water | 0 | ref. study | same Re | 1200 | 11.772 | 27.94 | 292.4 | 309.3 | 7.144 | 23.85 | 2 |  |
| `B1_alh_water_p000_asp_Re1600` | reference | water | 0 | ref. study | same Re | 1600 | 15.933 | 26.59 | 305.9 | 340.9 | 7.889 | 34.44 | 2 |  |
| `B1_alh_water_p000_asp_Re2000` | reference | water | 0 | ref. study | same Re | 2000 | 20.104 | 25.76 | 315.7 | 368.8 | 8.545 | 45.96 | 2 |  |
| `B1_alh_water_p000_asp_Re400` | reference | water | 0 | ref. study | same Re | 400 | 3.526 | 37.56 | 229.3 | 221.2 | 5.044 | 5.76 | 3 |  |
| `B1_alh_water_p000_asp_Re800` | reference | water | 0 | ref. study | same Re | 800 | 7.631 | 30.52 | 271.6 | 271.6 | 6.253 | 14.26 | 2 |  |
| `B1_alh_water_p000_mB_Re2000` | reference | water | 0 | B | same Re | 2001 | 20.131 | 25.64 | 305.9 | 387.5 | 8.978 | 41.80 | 2 |  |
| `B1_alh_water_p000_mB_Re800` | reference | water | 0 | B | same Re | 802 | 7.642 | 30.37 | 267.2 | 287.3 | 6.614 | 12.71 | 2 |  |
| `B2_our_Al2O3_0p6_p006_mA_Re800` | bridging | Al2O3_0p6 | 0.6 | A | same Re | 802 | 8.210 | 30.00 | 273.0 | 294.4 | 6.724 | 14.45 | 2 |  |
| `B2_our_Al2O3_0p6_p006_mB_Re800` | bridging | Al2O3_0p6 | 0.6 | B | same Re | 802 | 7.750 | 30.49 | 270.4 | 290.8 | 6.578 | 12.86 | 2 |  |
| `B2_our_HYB_WA_TiO2_p006_mA_Re1200` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 1201 | 12.208 | 27.71 | 289.9 | 330.2 | 7.596 | 22.68 | 2 | a |
| `B2_our_HYB_WA_TiO2_p006_mA_Re2000` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 2001 | 20.838 | 25.58 | 310.1 | 392.1 | 9.049 | 44.20 | 2 | a |
| `B2_our_HYB_WA_TiO2_p006_mA_Re400` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 402 | 3.680 | 37.15 | 231.8 | 236.6 | 5.374 | 5.45 | 2 | a |
| `B2_our_HYB_WA_TiO2_p006_mB_Re1200` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 1201 | 11.895 | 27.89 | 288.4 | 326.6 | 7.513 | 21.51 | 2 | a |
| `B2_our_HYB_WA_TiO2_p006_mB_Re2000` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 2001 | 20.318 | 25.70 | 308.9 | 387.8 | 8.947 | 41.98 | 2 | a |
| `B2_our_HYB_WA_TiO2_p006_mB_Re400` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 400 | 3.557 | 37.67 | 229.2 | 233.8 | 5.308 | 5.11 | 3 | a |
| `B2_our_TiO2_0p3_p003_mA_Re1200` | bridging | TiO2_0p3 | 0.3 | A | same Re | 1201 | 12.210 | 27.70 | 290.0 | 330.4 | 7.602 | 22.77 | 2 |  |
| `B2_our_TiO2_0p3_p003_mA_Re2000` | bridging | TiO2_0p3 | 0.3 | A | same Re | 2001 | 20.840 | 25.57 | 310.2 | 392.4 | 9.056 | 44.37 | 2 |  |
| `B2_our_TiO2_0p3_p003_mA_Re400` | bridging | TiO2_0p3 | 0.3 | A | same Re | 400 | 3.662 | 37.18 | 231.7 | 236.4 | 5.370 | 5.43 | 3 |  |
| `B2_our_TiO2_0p3_p003_mB_Re1200` | bridging | TiO2_0p3 | 0.3 | B | same Re | 1201 | 11.869 | 27.88 | 288.7 | 327.7 | 7.514 | 21.50 | 2 |  |
| `B2_our_TiO2_0p3_p003_mB_Re2000` | bridging | TiO2_0p3 | 0.3 | B | same Re | 2001 | 20.272 | 25.69 | 309.2 | 389.0 | 8.948 | 41.95 | 2 |  |
| `B2_our_TiO2_0p3_p003_mB_Re400` | bridging | TiO2_0p3 | 0.3 | B | same Re | 400 | 3.549 | 37.64 | 229.6 | 234.6 | 5.310 | 5.11 | 3 |  |
| `B2_our_TiO2_0p6_p006_mA_Re1200` | bridging | TiO2_0p6 | 0.6 | A | same Re | 1201 | 12.651 | 27.54 | 291.5 | 334.6 | 7.669 | 24.24 | 2 |  |
| `B2_our_TiO2_0p6_p006_mA_Re2000` | bridging | TiO2_0p6 | 0.6 | A | same Re | 2001 | 21.580 | 25.47 | 311.5 | 397.5 | 9.138 | 47.17 | 2 |  |
| `B2_our_TiO2_0p6_p006_mA_Re400` | bridging | TiO2_0p6 | 0.6 | A | same Re | 402 | 3.823 | 36.73 | 234.2 | 239.7 | 5.426 | 5.84 | 2 |  |
| `B2_our_TiO2_0p6_p006_mB_Re1200` | bridging | TiO2_0p6 | 0.6 | B | same Re | 1202 | 11.956 | 27.91 | 289.0 | 329.2 | 7.493 | 21.61 | 2 |  |
| `B2_our_TiO2_0p6_p006_mB_Re2000` | bridging | TiO2_0p6 | 0.6 | B | same Re | 2001 | 20.422 | 25.70 | 309.5 | 390.7 | 8.921 | 42.17 | 2 |  |
| `B2_our_TiO2_0p6_p006_mB_Re400` | bridging | TiO2_0p6 | 0.6 | B | same Re | 400 | 3.573 | 37.71 | 229.8 | 235.8 | 5.298 | 5.13 | 3 |  |
| `B2_our_WA_0p3_p003_mA_Re1200` | bridging | WA_0p3 | 0.3 | A | same Re | 1201 | 12.209 | 27.70 | 290.0 | 330.4 | 7.602 | 22.91 | 2 |  |
| `B2_our_WA_0p3_p003_mA_Re2000` | bridging | WA_0p3 | 0.3 | A | same Re | 2001 | 20.840 | 25.57 | 310.2 | 392.4 | 9.056 | 44.64 | 2 |  |
| `B2_our_WA_0p3_p003_mA_Re400` | bridging | WA_0p3 | 0.3 | A | same Re | 402 | 3.681 | 37.12 | 232.0 | 236.7 | 5.378 | 5.50 | 2 |  |
| `B2_our_WA_0p3_p003_mB_Re1200` | bridging | WA_0p3 | 0.3 | B | same Re | 1201 | 11.903 | 27.83 | 288.6 | 326.5 | 7.547 | 21.75 | 2 |  |
| `B2_our_WA_0p3_p003_mB_Re2000` | bridging | WA_0p3 | 0.3 | B | same Re | 2001 | 20.327 | 25.66 | 309.1 | 387.8 | 8.989 | 42.43 | 2 |  |
| `B2_our_WA_0p3_p003_mB_Re400` | bridging | WA_0p3 | 0.3 | B | same Re | 400 | 3.563 | 37.51 | 229.7 | 233.6 | 5.330 | 5.17 | 3 |  |
| `B2_our_WA_0p6_p006_mA_Re1200` | bridging | WA_0p6 | 0.6 | A | same Re | 1201 | 12.649 | 27.54 | 291.5 | 334.6 | 7.669 | 24.53 | 2 |  |
| `B2_our_WA_0p6_p006_mA_Re2000` | bridging | WA_0p6 | 0.6 | A | same Re | 2001 | 21.579 | 25.47 | 311.5 | 397.5 | 9.138 | 47.75 | 2 |  |
| `B2_our_WA_0p6_p006_mA_Re400` | bridging | WA_0p6 | 0.6 | A | same Re | 402 | 3.821 | 36.74 | 234.2 | 239.7 | 5.426 | 5.91 | 2 |  |
| `B2_our_WA_0p6_p006_mB_Re1200` | bridging | WA_0p6 | 0.6 | B | same Re | 1201 | 12.129 | 27.76 | 289.1 | 327.7 | 7.578 | 22.51 | 2 |  |
| `B2_our_WA_0p6_p006_mB_Re2000` | bridging | WA_0p6 | 0.6 | B | same Re | 2001 | 20.707 | 25.61 | 309.5 | 389.2 | 9.028 | 43.89 | 2 |  |
| `B2_our_WA_0p6_p006_mB_Re400` | bridging | WA_0p6 | 0.6 | B | same Re | 400 | 3.634 | 37.34 | 230.5 | 234.4 | 5.351 | 5.36 | 3 |  |
| `B2_our_water_p000_mB_Re1200` | bridging | water | 0 | B | same Re | 1201 | 11.782 | 27.86 | 288.4 | 326.2 | 7.535 | 21.39 | 2 |  |
| `B2_our_water_p000_mB_Re2000` | bridging | water | 0 | B | same Re | 2001 | 20.123 | 25.67 | 308.9 | 387.4 | 8.975 | 41.73 | 2 |  |
| `B2_our_water_p000_mB_Re400` | bridging | water | 0 | B | same Re | 400 | 3.525 | 37.57 | 229.4 | 233.4 | 5.322 | 5.08 | 3 |  |
| `B3_our_TiO2_phi0p3_p003_mA_Re800` | bridging | TiO2_phi0p3 | 0.3 | A | same Re | 802 | 7.918 | 30.22 | 271.3 | 290.7 | 6.666 | 13.51 | 2 |  |
| `B3_our_TiO2_phi0p3_p003_mB_Re800` | bridging | TiO2_phi0p3 | 0.3 | B | same Re | 802 | 7.691 | 30.48 | 269.8 | 288.5 | 6.591 | 12.74 | 2 |  |
| `B3_our_TiO2_phi0p6_p006_mA_Re800` | bridging | TiO2_phi0p6 | 0.6 | A | same Re | 802 | 8.210 | 30.00 | 273.0 | 294.4 | 6.724 | 14.40 | 2 |  |
| `B3_our_TiO2_phi0p6_p006_mB_Re800` | bridging | TiO2_phi0p6 | 0.6 | B | same Re | 802 | 7.748 | 30.52 | 270.0 | 289.9 | 6.575 | 12.80 | 2 |  |
| `B3_our_TiO2_phi1_p010_mA_Re800` | bridging | TiO2_phi1 | 1 | A | same Re | 802 | 8.613 | 29.71 | 275.3 | 299.3 | 6.802 | 15.66 | 2 |  |
| `B3_our_TiO2_phi1_p010_mB_Re800` | bridging | TiO2_phi1 | 1 | B | same Re | 802 | 7.824 | 30.56 | 270.4 | 291.7 | 6.553 | 12.90 | 2 |  |
| `B3_our_TiO2_phi2_p020_mA_Re800` | bridging | TiO2_phi2 | 2 | A | same Re | 801 | 9.697 | 29.05 | 280.8 | 311.9 | 6.999 | 19.31 | 2 |  |
| `B3_our_TiO2_phi2_p020_mB_Re800` | bridging | TiO2_phi2 | 2 | B | same Re | 803 | 8.019 | 30.68 | 271.3 | 296.6 | 6.502 | 13.14 | 2 |  |
| `B3_our_TiO2_phi3_p030_mA_Re800` | bridging | TiO2_phi3 | 3 | A | same Re | 801 | 10.900 | 28.44 | 286.0 | 324.9 | 7.200 | 23.74 | 2 |  |
| `B3_our_TiO2_phi3_p030_mB_Re800` | bridging | TiO2_phi3 | 3 | B | same Re | 803 | 8.222 | 30.78 | 272.3 | 301.5 | 6.455 | 13.42 | 2 |  |
| `B3_our_TiO2_phi5_p050_mA_Re2000` | bridging | TiO2_phi5 | 5 | A | same Re | 2000 | 35.472 | 24.31 | 328.1 | 478.5 | 10.390 | 113.46 | 2 |  |
| `B3_our_TiO2_phi5_p050_mA_Re400` | bridging | TiO2_phi5 | 5 | A | same Re | 401 | 6.509 | 32.10 | 263.4 | 285.6 | 6.135 | 14.99 | 2 |  |
| `B3_our_TiO2_phi5_p050_mA_Re800` | bridging | TiO2_phi5 | 5 | A | same Re | 801 | 13.704 | 27.39 | 295.8 | 352.2 | 7.613 | 35.66 | 2 |  |
| `B3_our_TiO2_phi5_p050_mB_Re2000` | bridging | TiO2_phi5 | 5 | B | same Re | 2002 | 22.834 | 25.88 | 313.5 | 417.3 | 8.577 | 46.37 | 2 |  |
| `B3_our_TiO2_phi5_p050_mB_Re400` | bridging | TiO2_phi5 | 5 | B | same Re | 401 | 3.967 | 38.61 | 233.2 | 255.1 | 5.157 | 5.58 | 3 |  |
| `B3_our_TiO2_phi5_p050_mB_Re800` | bridging | TiO2_phi5 | 5 | B | same Re | 804 | 8.651 | 30.96 | 274.4 | 312.0 | 6.369 | 14.05 | 2 |  |
| `B3_our_WA_phi0p3_p003_mA_Re800` | bridging | WA_phi0p3 | 0.3 | A | same Re | 802 | 7.917 | 30.22 | 271.3 | 290.7 | 6.666 | 13.59 | 2 |  |
| `B3_our_WA_phi0p3_p003_mB_Re800` | bridging | WA_phi0p3 | 0.3 | B | same Re | 802 | 7.715 | 30.41 | 269.7 | 287.4 | 6.618 | 12.89 | 2 |  |
| `B3_our_WA_phi0p6_p006_mA_Re800` | bridging | WA_phi0p6 | 0.6 | A | same Re | 801 | 8.208 | 30.00 | 273.0 | 294.4 | 6.724 | 14.57 | 2 |  |
| `B3_our_WA_phi0p6_p006_mB_Re800` | bridging | WA_phi0p6 | 0.6 | B | same Re | 802 | 7.863 | 30.31 | 270.3 | 288.3 | 6.645 | 13.35 | 2 |  |
| `B3_our_WA_phi1_p010_mA_Re800` | bridging | WA_phi1 | 1 | A | same Re | 801 | 8.610 | 29.71 | 275.3 | 299.3 | 6.802 | 15.97 | 2 |  |
| `B3_our_WA_phi1_p010_mB_Re800` | bridging | WA_phi1 | 1 | B | same Re | 801 | 8.170 | 30.10 | 271.6 | 290.6 | 6.705 | 14.35 | 2 |  |
| `B3_our_WA_phi1p5_p015_mA_Re800` | bridging | WA_phi1p5 | 1.5 | A | same Re | 801 | 9.137 | 29.37 | 278.1 | 305.5 | 6.900 | 17.91 | 2 |  |
| `B3_our_WA_phi1p5_p015_mB_Re800` | bridging | WA_phi1p5 | 1.5 | B | same Re | 801 | 8.729 | 29.72 | 274.1 | 295.0 | 6.817 | 16.31 | 2 |  |
| `B3_our_WA_phi2_p020_mA_Re800` | bridging | WA_phi2 | 2 | A | same Re | 801 | 9.692 | 29.05 | 280.8 | 311.8 | 6.999 | 20.07 | 2 |  |
| `B3_our_WA_phi2_p020_mB_Re800` | bridging | WA_phi2 | 2 | B | same Re | 801 | 9.484 | 29.25 | 277.3 | 301.0 | 6.965 | 19.17 | 2 |  |
| `B3_our_WA_phi2brink_p020_mB_Re800` | bridging | WA_phi2brink | 2 | B | same Re | 802 | 8.042 | 30.32 | 270.0 | 287.5 | 6.643 | 13.73 | 2 |  |
| `B3_our_WA_phi3_p030_mA_Re2000` | bridging | WA_phi3 | 3 | A | same Re | 2000 | 28.388 | 24.77 | 321.0 | 440.3 | 9.810 | 81.01 | 2 |  |
| `B3_our_WA_phi3_p030_mA_Re400` | bridging | WA_phi3 | 3 | A | same Re | 401 | 5.123 | 34.01 | 250.8 | 264.0 | 5.807 | 10.39 | 2 |  |
| `B3_our_WA_phi3_p030_mA_Re800` | bridging | WA_phi3 | 3 | A | same Re | 800 | 10.891 | 28.44 | 286.0 | 324.8 | 7.200 | 25.13 | 2 |  |
| `B3_our_WA_phi3_p030_mB_Re2000` | bridging | WA_phi3 | 3 | B | same Re | 2000 | 30.142 | 24.68 | 319.8 | 430.4 | 10.040 | 91.27 | 2 |  |
| `B3_our_WA_phi3_p030_mB_Re400` | bridging | WA_phi3 | 3 | B | same Re | 400 | 5.458 | 33.55 | 249.9 | 256.4 | 5.910 | 11.77 | 2 |  |
| `B3_our_WA_phi3_p030_mB_Re800` | bridging | WA_phi3 | 3 | B | same Re | 800 | 11.581 | 28.20 | 284.8 | 316.6 | 7.349 | 28.38 | 2 |  |
| `B3_our_WA_phi3brink_p030_mB_Re800` | bridging | WA_phi3brink | 3 | B | same Re | 802 | 8.257 | 30.26 | 270.3 | 287.7 | 6.662 | 14.31 | 2 |  |
| `B3_our_water_p000_mB_Re800` | bridging | water | 0 | B | same Re | 802 | 7.636 | 30.44 | 269.5 | 287.1 | 6.608 | 12.67 | 2 |  |
| `B4_rig_HYB_WA_TiO2_p006_mA_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 1201 | 12.339 | 26.74 | 243.4 | 328.1 | 7.559 | 23.53 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mA_Re1600` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 1601 | 16.654 | 25.66 | 253.5 | 361.0 | 8.329 | 33.99 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mA_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 2000 | 20.977 | 24.99 | 260.8 | 389.8 | 9.002 | 45.42 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mA_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 401 | 3.787 | 34.36 | 194.7 | 235.4 | 5.368 | 5.86 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mA_Re800` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 801 | 8.040 | 28.80 | 227.5 | 288.7 | 6.634 | 14.11 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mB_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 1201 | 12.028 | 26.89 | 242.2 | 324.6 | 7.477 | 22.34 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mB_Re1600` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 1601 | 16.239 | 25.78 | 252.4 | 357.0 | 8.236 | 32.29 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mB_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 2001 | 20.459 | 25.09 | 259.8 | 385.4 | 8.901 | 43.16 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mB_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 402 | 3.685 | 34.72 | 192.8 | 233.1 | 5.312 | 5.55 | 2 | a |
| `B4_rig_HYB_WA_TiO2_p006_mB_Re800` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 801 | 7.833 | 29.02 | 226.1 | 285.8 | 6.564 | 13.38 | 2 | a |
| `B4_rig_TiO2_0p3_p003_mA_Re1200` | rig | TiO2_0p3 | 0.3 | A | same Re | 1201 | 12.341 | 26.73 | 243.5 | 328.4 | 7.565 | 23.62 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mA_Re1600` | rig | TiO2_0p3 | 0.3 | A | same Re | 1601 | 16.656 | 25.65 | 253.6 | 361.2 | 8.335 | 34.12 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mA_Re2000` | rig | TiO2_0p3 | 0.3 | A | same Re | 2000 | 20.979 | 24.98 | 260.9 | 390.1 | 9.009 | 45.59 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mA_Re400` | rig | TiO2_0p3 | 0.3 | A | same Re | 401 | 3.789 | 34.33 | 194.8 | 235.6 | 5.372 | 5.89 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mA_Re800` | rig | TiO2_0p3 | 0.3 | A | same Re | 801 | 8.042 | 28.79 | 227.6 | 289.0 | 6.639 | 14.16 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mB_Re1200` | rig | TiO2_0p3 | 0.3 | B | same Re | 1201 | 12.000 | 26.88 | 242.4 | 325.7 | 7.478 | 22.32 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mB_Re1600` | rig | TiO2_0p3 | 0.3 | B | same Re | 1601 | 16.202 | 25.77 | 252.7 | 358.2 | 8.237 | 32.26 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mB_Re2000` | rig | TiO2_0p3 | 0.3 | B | same Re | 2001 | 20.412 | 25.08 | 259.8 | 387.0 | 8.908 | 43.12 | 2 | b |
| `B4_rig_TiO2_0p3_p003_mB_Re400` | rig | TiO2_0p3 | 0.3 | B | same Re | 402 | 3.677 | 34.70 | 193.1 | 233.9 | 5.314 | 5.55 | 2 |  |
| `B4_rig_TiO2_0p3_p003_mB_Re800` | rig | TiO2_0p3 | 0.3 | B | same Re | 801 | 7.815 | 29.00 | 226.3 | 286.7 | 6.565 | 13.37 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mA_Re1200` | rig | TiO2_0p6 | 0.6 | A | same Re | 1201 | 12.783 | 26.60 | 244.8 | 332.5 | 7.632 | 25.12 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mA_Re1600` | rig | TiO2_0p6 | 0.6 | A | same Re | 1601 | 17.247 | 25.55 | 254.8 | 365.9 | 8.410 | 36.27 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mA_Re2000` | rig | TiO2_0p6 | 0.6 | A | same Re | 2000 | 21.720 | 24.90 | 262.0 | 395.1 | 9.090 | 48.44 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mA_Re400` | rig | TiO2_0p6 | 0.6 | A | same Re | 401 | 3.931 | 34.03 | 196.6 | 238.5 | 5.419 | 6.28 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mA_Re800` | rig | TiO2_0p6 | 0.6 | A | same Re | 801 | 8.334 | 28.61 | 229.1 | 292.6 | 6.696 | 15.08 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mB_Re1200` | rig | TiO2_0p6 | 0.6 | B | same Re | 1201 | 12.089 | 26.90 | 242.6 | 327.2 | 7.457 | 22.44 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mB_Re1600` | rig | TiO2_0p6 | 0.6 | B | same Re | 1601 | 16.322 | 25.79 | 252.9 | 359.7 | 8.213 | 32.44 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mB_Re2000` | rig | TiO2_0p6 | 0.6 | B | same Re | 2001 | 20.564 | 25.09 | 260.2 | 388.4 | 8.875 | 43.36 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mB_Re400` | rig | TiO2_0p6 | 0.6 | B | same Re | 402 | 3.704 | 34.75 | 193.3 | 235.1 | 5.303 | 5.57 | 2 |  |
| `B4_rig_TiO2_0p6_p006_mB_Re800` | rig | TiO2_0p6 | 0.6 | B | same Re | 801 | 7.872 | 29.03 | 226.6 | 288.1 | 6.549 | 13.44 | 2 |  |
| `B4_rig_WA_0p3_p003_mA_Re1200` | rig | WA_0p3 | 0.3 | A | same Re | 1201 | 12.340 | 26.73 | 243.5 | 328.4 | 7.565 | 23.77 | 2 |  |
| `B4_rig_WA_0p3_p003_mA_Re1600` | rig | WA_0p3 | 0.3 | A | same Re | 1601 | 16.656 | 25.65 | 253.6 | 361.2 | 8.335 | 34.33 | 2 |  |
| `B4_rig_WA_0p3_p003_mA_Re2000` | rig | WA_0p3 | 0.3 | A | same Re | 2000 | 20.979 | 24.98 | 260.9 | 390.1 | 9.009 | 45.87 | 2 |  |
| `B4_rig_WA_0p3_p003_mA_Re400` | rig | WA_0p3 | 0.3 | A | same Re | 401 | 3.788 | 34.33 | 194.8 | 235.6 | 5.372 | 5.92 | 2 |  |
| `B4_rig_WA_0p3_p003_mA_Re800` | rig | WA_0p3 | 0.3 | A | same Re | 801 | 8.041 | 28.79 | 227.6 | 289.0 | 6.639 | 14.25 | 2 |  |
| `B4_rig_WA_0p3_p003_mB_Re1200` | rig | WA_0p3 | 0.3 | B | same Re | 1201 | 12.034 | 26.84 | 242.3 | 324.5 | 7.510 | 22.58 | 2 |  |
| `B4_rig_WA_0p3_p003_mB_Re1600` | rig | WA_0p3 | 0.3 | B | same Re | 1601 | 16.246 | 25.74 | 252.5 | 357.0 | 8.274 | 32.63 | 2 |  |
| `B4_rig_WA_0p3_p003_mB_Re2000` | rig | WA_0p3 | 0.3 | B | same Re | 2001 | 20.466 | 25.05 | 259.9 | 385.4 | 8.943 | 43.62 | 2 |  |
| `B4_rig_WA_0p3_p003_mB_Re400` | rig | WA_0p3 | 0.3 | B | same Re | 402 | 3.689 | 34.59 | 193.1 | 232.9 | 5.333 | 5.61 | 2 |  |
| `B4_rig_WA_0p3_p003_mB_Re800` | rig | WA_0p3 | 0.3 | B | same Re | 801 | 7.838 | 28.94 | 226.3 | 285.6 | 6.591 | 13.53 | 2 |  |
| `B4_rig_WA_0p6_p006_mA_Re1200` | rig | WA_0p6 | 0.6 | A | same Re | 1201 | 12.782 | 26.60 | 244.8 | 332.6 | 7.632 | 25.43 | 2 |  |
| `B4_rig_WA_0p6_p006_mA_Re1600` | rig | WA_0p6 | 0.6 | A | same Re | 1601 | 17.247 | 25.55 | 254.8 | 365.9 | 8.410 | 36.71 | 2 |  |
| `B4_rig_WA_0p6_p006_mA_Re2000` | rig | WA_0p6 | 0.6 | A | same Re | 2000 | 21.719 | 24.90 | 262.0 | 395.2 | 9.090 | 49.03 | 2 |  |
| `B4_rig_WA_0p6_p006_mA_Re400` | rig | WA_0p6 | 0.6 | A | same Re | 401 | 3.930 | 34.03 | 196.6 | 238.5 | 5.418 | 6.36 | 2 |  |
| `B4_rig_WA_0p6_p006_mA_Re800` | rig | WA_0p6 | 0.6 | A | same Re | 801 | 8.333 | 28.61 | 229.1 | 292.6 | 6.696 | 15.26 | 2 |  |
| `B4_rig_WA_0p6_p006_mB_Re1200` | rig | WA_0p6 | 0.6 | B | same Re | 1201 | 12.261 | 26.79 | 242.7 | 325.6 | 7.541 | 23.36 | 2 |  |
| `B4_rig_WA_0p6_p006_mB_Re1600` | rig | WA_0p6 | 0.6 | B | same Re | 1601 | 16.550 | 25.70 | 252.9 | 358.2 | 8.309 | 33.76 | 2 |  |
| `B4_rig_WA_0p6_p006_mB_Re2000` | rig | WA_0p6 | 0.6 | B | same Re | 2000 | 20.848 | 25.02 | 260.3 | 386.8 | 8.981 | 45.11 | 2 |  |
| `B4_rig_WA_0p6_p006_mB_Re400` | rig | WA_0p6 | 0.6 | B | same Re | 401 | 3.761 | 34.46 | 193.8 | 233.6 | 5.354 | 5.82 | 2 |  |
| `B4_rig_WA_0p6_p006_mB_Re800` | rig | WA_0p6 | 0.6 | B | same Re | 801 | 7.988 | 28.86 | 226.8 | 286.6 | 6.618 | 14.00 | 2 |  |
| `B4_rig_water_p000_mB_Re1200` | rig | water | 0 | B | same Re | 1201 | 11.913 | 26.86 | 242.2 | 324.2 | 7.499 | 22.21 | 2 |  |
| `B4_rig_water_p000_mB_Re1600` | rig | water | 0 | B | same Re | 1601 | 16.083 | 25.75 | 252.4 | 356.6 | 8.262 | 32.10 | 2 |  |
| `B4_rig_water_p000_mB_Re2000` | rig | water | 0 | B | same Re | 2001 | 20.261 | 25.07 | 259.8 | 385.1 | 8.929 | 42.90 | 2 |  |
| `B4_rig_water_p000_mB_Re400` | rig | water | 0 | B | same Re | 402 | 3.650 | 34.64 | 192.9 | 232.7 | 5.325 | 5.52 | 2 |  |
| `B4_rig_water_p000_mB_Re800` | rig | water | 0 | B | same Re | 801 | 7.758 | 28.97 | 226.1 | 285.4 | 6.582 | 13.30 | 2 |  |

## Second campaign (V3), 116 runs

| Run | Cond. | Fluid | φ, % | Set | Basis | Re | ṁ, g/s | T_out, °C | Q, W | h, W/m²K | Nu | Δp, Pa | Passes | Note |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `E_our_TiO2_phi5_p050_mA_eqQ_Re800` | bridging | TiO2_phi5 | 5 | A | equal vol. | 533 | 8.877 | 29.81 | 277.8 | 310.7 | 6.694 | 21.47 | 2 |  |
| `E_our_TiO2_phi5_p050_mB_eqQ_Re800` | bridging | TiO2_phi5 | 5 | B | equal vol. | 823 | 8.877 | 30.77 | 275.5 | 314.2 | 6.416 | 14.49 | 2 |  |
| `E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | equal vol. | 1137 | 12.072 | 26.84 | 242.8 | 326.7 | 7.496 | 23.59 | 2 |  |
| `E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | equal vol. | 1894 | 20.532 | 25.05 | 260.3 | 387.7 | 8.917 | 45.39 | 2 | c |
| `E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | equal vol. | 380 | 3.699 | 34.59 | 193.7 | 234.7 | 5.329 | 5.89 | 2 |  |
| `E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal vol. | 1191 | 12.072 | 26.88 | 242.4 | 325.5 | 7.479 | 22.66 | 2 |  |
| `E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal vol. | 1984 | 20.532 | 25.08 | 260.0 | 386.5 | 8.902 | 43.76 | 2 | c |
| `E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal vol. | 398 | 3.699 | 34.69 | 193.1 | 233.8 | 5.315 | 5.64 | 2 |  |
| `E_rig_TiO2_0p6_p006_mA_eqQ_Re1200` | rig | TiO2_0p6 | 0.6 | A | equal vol. | 1144 | 12.145 | 26.81 | 243.0 | 327.3 | 7.510 | 23.62 | 2 |  |
| `E_rig_TiO2_0p6_p006_mA_eqQ_Re2000` | rig | TiO2_0p6 | 0.6 | A | equal vol. | 1905 | 20.657 | 25.03 | 260.5 | 388.5 | 8.936 | 45.46 | 2 |  |
| `E_rig_TiO2_0p6_p006_mA_eqQ_Re400` | rig | TiO2_0p6 | 0.6 | A | equal vol. | 382 | 3.722 | 34.53 | 194.0 | 235.1 | 5.338 | 5.90 | 2 |  |
| `E_rig_TiO2_0p6_p006_mB_eqQ_Re1200` | rig | TiO2_0p6 | 0.6 | B | equal vol. | 1206 | 12.145 | 26.89 | 242.8 | 327.6 | 7.468 | 22.57 | 2 |  |
| `E_rig_TiO2_0p6_p006_mB_eqQ_Re2000` | rig | TiO2_0p6 | 0.6 | B | equal vol. | 2009 | 20.657 | 25.08 | 260.4 | 388.9 | 8.889 | 43.61 | 2 |  |
| `E_rig_TiO2_0p6_p006_mB_eqQ_Re400` | rig | TiO2_0p6 | 0.6 | B | equal vol. | 404 | 3.722 | 34.71 | 193.5 | 235.4 | 5.310 | 5.60 | 2 |  |
| `E_rig_WA_0p6_p006_mA_eqQ_Re1200` | rig | WA_0p6 | 0.6 | A | equal vol. | 1130 | 11.998 | 26.86 | 242.6 | 326.1 | 7.481 | 23.56 | 2 |  |
| `E_rig_WA_0p6_p006_mA_eqQ_Re2000` | rig | WA_0p6 | 0.6 | A | equal vol. | 1883 | 20.407 | 25.06 | 260.1 | 386.9 | 8.899 | 45.32 | 2 |  |
| `E_rig_WA_0p6_p006_mA_eqQ_Re400` | rig | WA_0p6 | 0.6 | A | equal vol. | 378 | 3.677 | 34.65 | 193.4 | 234.4 | 5.320 | 5.89 | 2 |  |
| `E_rig_WA_0p6_p006_mB_eqQ_Re1200` | rig | WA_0p6 | 0.6 | B | equal vol. | 1176 | 11.998 | 26.88 | 242.0 | 323.5 | 7.490 | 22.76 | 2 |  |
| `E_rig_WA_0p6_p006_mB_eqQ_Re2000` | rig | WA_0p6 | 0.6 | B | equal vol. | 1960 | 20.407 | 25.08 | 259.6 | 384.1 | 8.915 | 43.91 | 2 |  |
| `E_rig_WA_0p6_p006_mB_eqQ_Re400` | rig | WA_0p6 | 0.6 | B | equal vol. | 393 | 3.677 | 34.67 | 192.7 | 232.2 | 5.320 | 5.67 | 2 |  |
| `EM_our_TiO2_phi5_p050_mA_eqM_Re800` | bridging | TiO2_phi5 | 5 | A | equal mass | 464 | 7.636 | 30.86 | 271.0 | 298.1 | 6.413 | 18.03 | 2 |  |
| `EM_our_TiO2_phi5_p050_mB_eqM_Re800` | bridging | TiO2_phi5 | 5 | B | equal mass | 717 | 7.636 | 31.93 | 268.4 | 301.7 | 6.152 | 12.11 | 2 |  |
| `EM_rig_HYB_WA_TiO2_p006_mA_eqM_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | equal mass | 1123 | 11.913 | 26.89 | 242.3 | 325.4 | 7.465 | 23.21 | 2 |  |
| `EM_rig_HYB_WA_TiO2_p006_mA_eqM_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | equal mass | 1870 | 20.261 | 25.08 | 259.9 | 386.0 | 8.877 | 44.64 | 2 |  |
| `EM_rig_HYB_WA_TiO2_p006_mA_eqM_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | equal mass | 376 | 3.650 | 34.71 | 193.0 | 233.9 | 5.310 | 5.80 | 2 |  |
| `EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal mass | 1176 | 11.913 | 26.94 | 241.9 | 324.2 | 7.448 | 22.30 | 2 |  |
| `EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal mass | 1959 | 20.261 | 25.11 | 259.6 | 384.8 | 8.862 | 43.03 | 2 | c |
| `EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal mass | 394 | 3.650 | 34.81 | 192.4 | 233.0 | 5.296 | 5.55 | 2 |  |
| `EM_rig_TiO2_0p6_p006_mA_eqM_Re1200` | rig | TiO2_0p6 | 0.6 | A | equal mass | 1123 | 11.913 | 26.89 | 242.3 | 325.4 | 7.464 | 23.07 | 2 |  |
| `EM_rig_TiO2_0p6_p006_mA_eqM_Re2000` | rig | TiO2_0p6 | 0.6 | A | equal mass | 1870 | 20.261 | 25.08 | 259.9 | 386.0 | 8.877 | 44.37 | 2 |  |
| `EM_rig_TiO2_0p6_p006_mA_eqM_Re400` | rig | TiO2_0p6 | 0.6 | A | equal mass | 376 | 3.650 | 34.71 | 193.0 | 233.9 | 5.310 | 5.77 | 2 |  |
| `EM_rig_TiO2_0p6_p006_mB_eqM_Re1200` | rig | TiO2_0p6 | 0.6 | B | equal mass | 1184 | 11.913 | 26.97 | 242.1 | 325.7 | 7.423 | 22.04 | 2 |  |
| `EM_rig_TiO2_0p6_p006_mB_eqM_Re2000` | rig | TiO2_0p6 | 0.6 | B | equal mass | 1972 | 20.261 | 25.13 | 259.8 | 386.4 | 8.830 | 42.55 | 2 |  |
| `EM_rig_TiO2_0p6_p006_mB_eqM_Re400` | rig | TiO2_0p6 | 0.6 | B | equal mass | 397 | 3.650 | 34.89 | 192.6 | 234.2 | 5.282 | 5.48 | 2 |  |
| `EM_rig_WA_0p6_p006_mA_eqM_Re1200` | rig | WA_0p6 | 0.6 | A | equal mass | 1123 | 11.913 | 26.89 | 242.3 | 325.4 | 7.465 | 23.36 | 2 |  |
| `EM_rig_WA_0p6_p006_mA_eqM_Re2000` | rig | WA_0p6 | 0.6 | A | equal mass | 1870 | 20.261 | 25.08 | 259.9 | 386.0 | 8.877 | 44.91 | 2 |  |
| `EM_rig_WA_0p6_p006_mA_eqM_Re400` | rig | WA_0p6 | 0.6 | A | equal mass | 376 | 3.650 | 34.71 | 193.0 | 233.9 | 5.310 | 5.84 | 2 |  |
| `EM_rig_WA_0p6_p006_mB_eqM_Re1200` | rig | WA_0p6 | 0.6 | B | equal mass | 1168 | 11.913 | 26.91 | 241.7 | 322.8 | 7.473 | 22.56 | 2 |  |
| `EM_rig_WA_0p6_p006_mB_eqM_Re2000` | rig | WA_0p6 | 0.6 | B | equal mass | 1946 | 20.261 | 25.10 | 259.4 | 383.1 | 8.894 | 43.51 | 2 |  |
| `EM_rig_WA_0p6_p006_mB_eqM_Re400` | rig | WA_0p6 | 0.6 | B | equal mass | 391 | 3.650 | 34.74 | 192.3 | 231.8 | 5.310 | 5.62 | 2 |  |
| `H_our_HYB_WA_TiO2_p006_mA_Re1200` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 1201 | 12.650 | 27.54 | 291.5 | 334.6 | 7.669 | 24.38 | 2 |  |
| `H_our_HYB_WA_TiO2_p006_mA_Re2000` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 2001 | 21.579 | 25.47 | 311.5 | 397.5 | 9.138 | 47.46 | 2 |  |
| `H_our_HYB_WA_TiO2_p006_mA_Re400` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 402 | 3.821 | 36.74 | 234.2 | 239.7 | 5.426 | 5.88 | 2 |  |
| `H_our_HYB_WA_TiO2_p006_mB_Re1200` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 1201 | 12.042 | 27.83 | 289.0 | 328.4 | 7.535 | 22.06 | 2 |  |
| `H_our_HYB_WA_TiO2_p006_mB_Re2000` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 2001 | 20.565 | 25.66 | 309.5 | 389.9 | 8.974 | 43.02 | 2 |  |
| `H_our_HYB_WA_TiO2_p006_mB_Re400` | bridging | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 400 | 3.604 | 37.52 | 230.1 | 235.1 | 5.325 | 5.25 | 3 |  |
| `H_rig_HYB_WA_TiO2_p006_mA_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 1201 | 12.782 | 26.60 | 244.8 | 332.5 | 7.632 | 25.28 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mA_Re1600` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 1601 | 17.247 | 25.55 | 254.8 | 365.9 | 8.410 | 36.49 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mA_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 2000 | 21.719 | 24.90 | 262.0 | 395.1 | 9.090 | 48.74 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mA_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 401 | 3.930 | 34.03 | 196.6 | 238.5 | 5.418 | 6.32 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mA_Re800` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | same Re | 801 | 8.333 | 28.61 | 229.1 | 292.6 | 6.696 | 15.17 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mB_Re1200` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 1201 | 12.175 | 26.85 | 242.7 | 326.4 | 7.499 | 22.90 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mB_Re1600` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 1601 | 16.436 | 25.74 | 252.9 | 359.0 | 8.261 | 33.09 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mB_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 2001 | 20.705 | 25.06 | 260.3 | 387.6 | 8.927 | 44.23 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mB_Re400` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 402 | 3.732 | 34.61 | 193.5 | 234.4 | 5.328 | 5.69 | 2 |  |
| `H_rig_HYB_WA_TiO2_p006_mB_Re800` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 801 | 7.930 | 28.95 | 226.7 | 287.4 | 6.583 | 13.72 | 2 |  |
| `M_our_TiO2_0p6_p006_mB_Re800` | bridging | TiO2_0p6 | 0.6 | B | same Re | 802 | 7.748 | 30.52 | 270.1 | 289.9 | 6.576 | 12.81 | 2 |  |
| `M_our_water_p000_mB_Re800` | bridging | water | 0 | B | same Re | 802 | 7.636 | 30.45 | 269.6 | 287.2 | 6.609 | 12.68 | 2 |  |
| `R_alh_CuO_p050_asp_Re800` | reference | CuO | 5 | ref. study | same Re | 800 | 13.337 | 27.65 | 301.2 | 338.4 | 7.115 | 34.14 | 2 |  |
| `R_rig_HYB_WA_TiO2_ownphi_p006_mB_Re800` | rig | HYB_WA_TiO2_ownphi | 0.3 + 0.3 | B | same Re | 801 | 7.833 | 29.02 | 226.1 | 285.8 | 6.564 | 13.38 | 2 |  |
| `R_rig_water_p000_mB_Re800` | rig | water | 0 | B | same Re | 801 | 7.758 | 28.97 | 226.1 | 285.4 | 6.582 | 13.30 | 2 |  |
| `S1_alh_Al2O3_p050_asp_Re1200` | reference | Al2O3 | 5 | ref. study | same Re | 1200 | 21.361 | 26.07 | 316.2 | 381.4 | 8.030 | 69.45 | 1 |  |
| `S1_alh_Al2O3_p050_asp_Re1600` | reference | Al2O3 | 5 | ref. study | same Re | 1600 | 28.482 | 25.16 | 327.3 | 420.1 | 8.846 | 97.34 | 1 |  |
| `S1_alh_Al2O3_p050_asp_Re2000` | reference | Al2O3 | 5 | ref. study | same Re | 2000 | 35.602 | 24.59 | 335.5 | 454.2 | 9.564 | 127.48 | 1 |  |
| `S1_alh_Al2O3_p050_asp_Re400` | reference | Al2O3 | 5 | ref. study | same Re | 400 | 7.120 | 32.26 | 265.6 | 274.3 | 5.776 | 20.74 | 1 |  |
| `S1_alh_Al2O3_p050_asp_Re800` | reference | Al2O3 | 5 | ref. study | same Re | 800 | 14.241 | 27.77 | 299.1 | 335.2 | 7.058 | 43.90 | 1 |  |
| `S1_alh_CuO_p050_asp_Re1200` | reference | CuO | 5 | ref. study | same Re | 1200 | 21.361 | 26.48 | 311.0 | 364.5 | 7.785 | 61.55 | 1 |  |
| `S1_alh_CuO_p050_asp_Re1600` | reference | CuO | 5 | ref. study | same Re | 1600 | 28.482 | 25.48 | 322.5 | 401.3 | 8.570 | 86.27 | 1 |  |
| `S1_alh_CuO_p050_asp_Re2000` | reference | CuO | 5 | ref. study | same Re | 2000 | 35.602 | 24.86 | 331.0 | 433.6 | 9.262 | 112.98 | 1 |  |
| `S1_alh_CuO_p050_asp_Re400` | reference | CuO | 5 | ref. study | same Re | 400 | 7.120 | 33.18 | 258.8 | 263.1 | 5.621 | 18.38 | 1 |  |
| `S1_alh_CuO_p050_asp_Re800` | reference | CuO | 5 | ref. study | same Re | 800 | 14.241 | 28.33 | 293.3 | 320.8 | 6.851 | 38.91 | 1 |  |
| `S1_alh_Cu_p050_asp_Re1200` | reference | Cu | 5 | ref. study | same Re | 1200 | 21.361 | 26.90 | 310.3 | 368.6 | 7.475 | 56.09 | 1 |  |
| `S1_alh_Cu_p050_asp_Re1600` | reference | Cu | 5 | ref. study | same Re | 1600 | 28.482 | 25.82 | 322.0 | 405.1 | 8.216 | 78.62 | 1 |  |
| `S1_alh_Cu_p050_asp_Re2000` | reference | Cu | 5 | ref. study | same Re | 2000 | 35.602 | 25.14 | 330.6 | 437.3 | 8.870 | 102.97 | 1 |  |
| `S1_alh_Cu_p050_asp_Re400` | reference | Cu | 5 | ref. study | same Re | 400 | 7.120 | 34.19 | 257.0 | 268.3 | 5.441 | 16.75 | 1 |  |
| `S1_alh_Cu_p050_asp_Re800` | reference | Cu | 5 | ref. study | same Re | 800 | 14.241 | 28.93 | 292.3 | 325.3 | 6.597 | 35.46 | 1 |  |
| `S1_alh_FlyAsh_p050_asp_Re1200` | reference | FlyAsh | 5 | ref. study | same Re | 1200 | 21.361 | 25.63 | 316.0 | 372.9 | 8.486 | 80.08 | 1 |  |
| `S1_alh_FlyAsh_p050_asp_Re1600` | reference | FlyAsh | 5 | ref. study | same Re | 1600 | 28.482 | 24.82 | 327.0 | 411.5 | 9.366 | 112.24 | 1 |  |
| `S1_alh_FlyAsh_p050_asp_Re2000` | reference | FlyAsh | 5 | ref. study | same Re | 2000 | 35.602 | 24.31 | 335.2 | 445.4 | 10.138 | 147.00 | 1 |  |
| `S1_alh_FlyAsh_p050_asp_Re400` | reference | FlyAsh | 5 | ref. study | same Re | 400 | 7.120 | 31.18 | 266.4 | 265.5 | 6.042 | 23.92 | 1 |  |
| `S1_alh_FlyAsh_p050_asp_Re800` | reference | FlyAsh | 5 | ref. study | same Re | 800 | 14.241 | 27.15 | 299.1 | 326.7 | 7.435 | 50.62 | 1 |  |
| `S1_alh_SiO2_p050_asp_Re1200` | reference | SiO2 | 5 | ref. study | same Re | 1200 | 21.361 | 25.86 | 315.2 | 373.2 | 8.254 | 74.03 | 1 |  |
| `S1_alh_SiO2_p050_asp_Re1600` | reference | SiO2 | 5 | ref. study | same Re | 1600 | 28.482 | 25.00 | 326.4 | 411.6 | 9.102 | 103.77 | 1 |  |
| `S1_alh_SiO2_p050_asp_Re2000` | reference | SiO2 | 5 | ref. study | same Re | 2000 | 35.602 | 24.46 | 334.6 | 445.3 | 9.847 | 135.91 | 1 |  |
| `S1_alh_SiO2_p050_asp_Re400` | reference | SiO2 | 5 | ref. study | same Re | 400 | 7.120 | 31.74 | 265.0 | 266.9 | 5.903 | 22.11 | 1 |  |
| `S1_alh_SiO2_p050_asp_Re800` | reference | SiO2 | 5 | ref. study | same Re | 800 | 14.241 | 27.48 | 298.1 | 327.5 | 7.242 | 46.80 | 1 |  |
| `S1_alh_water_p000_asp_Re1200` | reference | water | 0 | ref. study | same Re | 1200 | 12.598 | 27.58 | 294.2 | 313.7 | 7.306 | 27.30 | 1 |  |
| `S1_alh_water_p000_asp_Re1600` | reference | water | 0 | ref. study | same Re | 1600 | 16.797 | 26.37 | 306.9 | 344.9 | 8.034 | 38.26 | 1 |  |
| `S1_alh_water_p000_asp_Re2000` | reference | water | 0 | ref. study | same Re | 2000 | 20.997 | 25.60 | 316.2 | 372.5 | 8.676 | 50.11 | 1 |  |
| `S1_alh_water_p000_asp_Re400` | reference | water | 0 | ref. study | same Re | 400 | 4.199 | 35.55 | 237.9 | 227.5 | 5.300 | 8.15 | 1 |  |
| `S1_alh_water_p000_asp_Re800` | reference | water | 0 | ref. study | same Re | 800 | 8.399 | 29.83 | 275.0 | 276.6 | 6.442 | 17.25 | 1 |  |
| `S2_alh_Al2O3_p050_asp_Re1200` | reference | Al2O3 | 5 | ref. study | same Re | 1200 | 21.361 | 25.73 | 319.9 | 393.1 | 8.277 | 69.45 | 1 |  |
| `S2_alh_Al2O3_p050_asp_Re1600` | reference | Al2O3 | 5 | ref. study | same Re | 1600 | 28.482 | 24.90 | 330.8 | 433.4 | 9.125 | 97.34 | 1 |  |
| `S2_alh_Al2O3_p050_asp_Re2000` | reference | Al2O3 | 5 | ref. study | same Re | 2000 | 35.602 | 24.37 | 338.7 | 468.8 | 9.870 | 127.48 | 1 |  |
| `S2_alh_Al2O3_p050_asp_Re400` | reference | Al2O3 | 5 | ref. study | same Re | 400 | 7.120 | 31.48 | 270.6 | 281.6 | 5.929 | 20.74 | 1 |  |
| `S2_alh_Al2O3_p050_asp_Re800` | reference | Al2O3 | 5 | ref. study | same Re | 800 | 14.241 | 27.31 | 303.2 | 345.1 | 7.266 | 43.90 | 1 |  |
| `S2_alh_CuO_p050_asp_Re1200` | reference | CuO | 5 | ref. study | same Re | 1200 | 21.361 | 25.73 | 318.9 | 388.6 | 8.300 | 61.55 | 1 |  |
| `S2_alh_CuO_p050_asp_Re1600` | reference | CuO | 5 | ref. study | same Re | 1600 | 28.482 | 24.90 | 329.9 | 428.4 | 9.151 | 86.27 | 1 |  |
| `S2_alh_CuO_p050_asp_Re2000` | reference | CuO | 5 | ref. study | same Re | 2000 | 35.602 | 24.37 | 337.9 | 463.5 | 9.900 | 112.98 | 1 |  |
| `S2_alh_CuO_p050_asp_Re400` | reference | CuO | 5 | ref. study | same Re | 400 | 7.120 | 31.47 | 269.6 | 278.1 | 5.940 | 18.38 | 1 |  |
| `S2_alh_CuO_p050_asp_Re800` | reference | CuO | 5 | ref. study | same Re | 800 | 14.241 | 27.31 | 302.2 | 341.0 | 7.283 | 38.91 | 1 |  |
| `S2_alh_Cu_p050_asp_Re1200` | reference | Cu | 5 | ref. study | same Re | 1200 | 21.361 | 25.77 | 321.8 | 403.7 | 8.188 | 56.09 | 1 |  |
| `S2_alh_Cu_p050_asp_Re1600` | reference | Cu | 5 | ref. study | same Re | 1600 | 28.482 | 24.93 | 332.6 | 444.8 | 9.021 | 78.62 | 1 |  |
| `S2_alh_Cu_p050_asp_Re2000` | reference | Cu | 5 | ref. study | same Re | 2000 | 35.602 | 24.40 | 340.5 | 481.0 | 9.755 | 102.97 | 1 |  |
| `S2_alh_Cu_p050_asp_Re400` | reference | Cu | 5 | ref. study | same Re | 400 | 7.120 | 31.60 | 272.8 | 290.0 | 5.882 | 16.75 | 1 |  |
| `S2_alh_Cu_p050_asp_Re800` | reference | Cu | 5 | ref. study | same Re | 800 | 14.241 | 27.37 | 305.3 | 354.7 | 7.193 | 35.46 | 1 |  |
| `S2_alh_FlyAsh_p050_asp_Re1200` | reference | FlyAsh | 5 | ref. study | same Re | 1200 | 21.361 | 25.68 | 315.4 | 371.0 | 8.443 | 80.08 | 1 |  |
| `S2_alh_FlyAsh_p050_asp_Re1600` | reference | FlyAsh | 5 | ref. study | same Re | 1600 | 28.482 | 24.86 | 326.5 | 409.4 | 9.317 | 112.24 | 1 |  |
| `S2_alh_FlyAsh_p050_asp_Re2000` | reference | FlyAsh | 5 | ref. study | same Re | 2000 | 35.602 | 24.34 | 334.6 | 443.1 | 10.084 | 147.00 | 1 |  |
| `S2_alh_FlyAsh_p050_asp_Re400` | reference | FlyAsh | 5 | ref. study | same Re | 400 | 7.120 | 31.30 | 265.6 | 264.3 | 6.015 | 23.92 | 1 |  |
| `S2_alh_FlyAsh_p050_asp_Re800` | reference | FlyAsh | 5 | ref. study | same Re | 800 | 14.241 | 27.22 | 298.4 | 325.1 | 7.399 | 50.62 | 1 |  |
| `S2_alh_SiO2_p050_asp_Re1200` | reference | SiO2 | 5 | ref. study | same Re | 1200 | 21.361 | 25.70 | 317.0 | 378.9 | 8.379 | 74.03 | 1 |  |
| `S2_alh_SiO2_p050_asp_Re1600` | reference | SiO2 | 5 | ref. study | same Re | 1600 | 28.482 | 24.87 | 328.0 | 417.9 | 9.242 | 103.77 | 1 |  |
| `S2_alh_SiO2_p050_asp_Re2000` | reference | SiO2 | 5 | ref. study | same Re | 2000 | 35.602 | 24.36 | 336.1 | 452.2 | 10.001 | 135.91 | 1 |  |
| `S2_alh_SiO2_p050_asp_Re400` | reference | SiO2 | 5 | ref. study | same Re | 400 | 7.120 | 31.37 | 267.4 | 270.4 | 5.981 | 22.11 | 1 |  |
| `S2_alh_SiO2_p050_asp_Re800` | reference | SiO2 | 5 | ref. study | same Re | 800 | 14.241 | 27.26 | 300.2 | 332.2 | 7.347 | 46.80 | 1 |  |

## Third campaign (V4), 127 runs

| Run | Cond. | Fluid | φ, % | Set | Basis | Re | ṁ, g/s | T_out, °C | Q, W | h, W/m²K | Nu | Δp, Pa | Passes | Note |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `C_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | A | equal vol. | 1894 | 20.532 | 25.05 | 260.3 | 387.7 | 8.917 | 45.39 | 2 |  |
| `C_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal mass | 1959 | 20.261 | 25.11 | 259.6 | 384.8 | 8.862 | 43.03 | 2 |  |
| `C_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | equal vol. | 1984 | 20.532 | 25.08 | 260.0 | 386.5 | 8.902 | 43.76 | 2 |  |
| `C_rig_water_p000_mB_Re2000` | rig | water | 0 | B | same Re | 2001 | 20.261 | 25.07 | 259.8 | 385.0 | 8.928 | 42.90 | 2 |  |
| `D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200` | rig | GEN_k100_mu100 | 0 | generic | equal vol. | 1201 | 11.913 | 26.86 | 242.2 | 324.2 | 7.499 | 22.21 | 2 |  |
| `D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1600` | rig | GEN_k100_mu100 | 0 | generic | equal vol. | 1601 | 16.083 | 25.75 | 252.4 | 356.6 | 8.261 | 32.10 | 2 |  |
| `D_rig_GEN_k100_mu100_p000_gen_eqQ_Re2000` | rig | GEN_k100_mu100 | 0 | generic | equal vol. | 2001 | 20.261 | 25.07 | 259.8 | 385.0 | 8.928 | 42.90 | 2 |  |
| `D_rig_GEN_k100_mu100_p000_gen_eqQ_Re400` | rig | GEN_k100_mu100 | 0 | generic | equal vol. | 402 | 3.650 | 34.64 | 192.9 | 232.7 | 5.325 | 5.52 | 2 |  |
| `D_rig_GEN_k100_mu100_p000_gen_eqQ_Re800` | rig | GEN_k100_mu100 | 0 | generic | equal vol. | 801 | 7.758 | 28.97 | 226.1 | 285.4 | 6.582 | 13.30 | 2 |  |
| `D_rig_GEN_k100_mu150_p000_gen_eqQ_Re1200` | rig | GEN_k100_mu150 | 0 | generic | equal vol. | 800 | 11.913 | 26.86 | 241.8 | 322.5 | 7.459 | 31.63 | 2 |  |
| `D_rig_GEN_k100_mu150_p000_gen_eqQ_Re1600` | rig | GEN_k100_mu150 | 0 | generic | equal vol. | 1067 | 16.083 | 25.75 | 251.9 | 353.9 | 8.198 | 45.09 | 2 |  |
| `D_rig_GEN_k100_mu150_p000_gen_eqQ_Re2000` | rig | GEN_k100_mu150 | 0 | generic | equal vol. | 1334 | 20.261 | 25.06 | 259.1 | 381.2 | 8.841 | 59.53 | 2 |  |
| `D_rig_GEN_k100_mu150_p000_gen_eqQ_Re400` | rig | GEN_k100_mu150 | 0 | generic | equal vol. | 268 | 3.650 | 34.63 | 192.8 | 232.4 | 5.318 | 8.12 | 2 |  |
| `D_rig_GEN_k100_mu150_p000_gen_eqQ_Re800` | rig | GEN_k100_mu150 | 0 | generic | equal vol. | 534 | 7.758 | 28.96 | 225.8 | 284.5 | 6.561 | 19.24 | 2 |  |
| `D_rig_GEN_k100_mu300_p000_gen_eqQ_Re1200` | rig | GEN_k100_mu300 | 0 | generic | equal vol. | 400 | 11.913 | 26.85 | 241.4 | 321.1 | 7.426 | 59.91 | 2 |  |
| `D_rig_GEN_k100_mu300_p000_gen_eqQ_Re1600` | rig | GEN_k100_mu300 | 0 | generic | equal vol. | 534 | 16.083 | 25.74 | 251.3 | 351.6 | 8.146 | 84.05 | 2 |  |
| `D_rig_GEN_k100_mu300_p000_gen_eqQ_Re2000` | rig | GEN_k100_mu300 | 0 | generic | equal vol. | 667 | 20.261 | 25.05 | 258.5 | 378.0 | 8.765 | 109.31 | 2 |  |
| `D_rig_GEN_k100_mu300_p000_gen_eqQ_Re400` | rig | GEN_k100_mu300 | 0 | generic | equal vol. | 134 | 3.650 | 34.63 | 192.7 | 232.1 | 5.312 | 15.91 | 2 |  |
| `D_rig_GEN_k100_mu300_p000_gen_eqQ_Re800` | rig | GEN_k100_mu300 | 0 | generic | equal vol. | 267 | 7.758 | 28.96 | 225.6 | 283.7 | 6.544 | 37.05 | 2 |  |
| `D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200` | rig | GEN_k110_mu100 | 0 | generic | equal vol. | 1202 | 11.913 | 26.95 | 246.6 | 348.5 | 7.326 | 22.28 | 2 |  |
| `D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1600` | rig | GEN_k110_mu100 | 0 | generic | equal vol. | 1602 | 16.083 | 25.82 | 256.7 | 382.6 | 8.057 | 32.19 | 2 |  |
| `D_rig_GEN_k110_mu100_p000_gen_eqQ_Re2000` | rig | GEN_k110_mu100 | 0 | generic | equal vol. | 2002 | 20.261 | 25.12 | 263.9 | 412.6 | 8.698 | 43.02 | 2 |  |
| `D_rig_GEN_k110_mu100_p000_gen_eqQ_Re400` | rig | GEN_k110_mu100 | 0 | generic | equal vol. | 403 | 3.650 | 34.94 | 197.5 | 252.2 | 5.246 | 5.53 | 2 |  |
| `D_rig_GEN_k110_mu100_p000_gen_eqQ_Re800` | rig | GEN_k110_mu100 | 0 | generic | equal vol. | 802 | 7.758 | 29.12 | 230.8 | 307.7 | 6.449 | 13.34 | 2 |  |
| `D_rig_GEN_k110_mu150_p000_gen_eqQ_Re1200` | rig | GEN_k110_mu150 | 0 | generic | equal vol. | 801 | 11.913 | 26.94 | 246.2 | 346.6 | 7.287 | 31.73 | 2 |  |
| `D_rig_GEN_k110_mu150_p000_gen_eqQ_Re1600` | rig | GEN_k110_mu150 | 0 | generic | equal vol. | 1068 | 16.083 | 25.81 | 256.1 | 379.7 | 7.995 | 45.22 | 2 |  |
| `D_rig_GEN_k110_mu150_p000_gen_eqQ_Re2000` | rig | GEN_k110_mu150 | 0 | generic | equal vol. | 1334 | 20.261 | 25.11 | 263.2 | 408.5 | 8.612 | 59.69 | 2 |  |
| `D_rig_GEN_k110_mu150_p000_gen_eqQ_Re400` | rig | GEN_k110_mu150 | 0 | generic | equal vol. | 269 | 3.650 | 34.93 | 197.4 | 251.9 | 5.239 | 8.14 | 2 |  |
| `D_rig_GEN_k110_mu150_p000_gen_eqQ_Re800` | rig | GEN_k110_mu150 | 0 | generic | equal vol. | 535 | 7.758 | 29.11 | 230.5 | 306.7 | 6.428 | 19.30 | 2 |  |
| `D_rig_GEN_k110_mu300_p000_gen_eqQ_Re1200` | rig | GEN_k110_mu300 | 0 | generic | equal vol. | 401 | 11.913 | 26.94 | 245.8 | 345.0 | 7.254 | 60.08 | 2 |  |
| `D_rig_GEN_k110_mu300_p000_gen_eqQ_Re1600` | rig | GEN_k110_mu300 | 0 | generic | equal vol. | 534 | 16.083 | 25.80 | 255.6 | 377.2 | 7.943 | 84.27 | 2 |  |
| `D_rig_GEN_k110_mu300_p000_gen_eqQ_Re2000` | rig | GEN_k110_mu300 | 0 | generic | equal vol. | 667 | 20.261 | 25.10 | 262.6 | 405.0 | 8.537 | 109.58 | 2 |  |
| `D_rig_GEN_k110_mu300_p000_gen_eqQ_Re400` | rig | GEN_k110_mu300 | 0 | generic | equal vol. | 134 | 3.650 | 34.93 | 197.3 | 251.6 | 5.234 | 15.95 | 2 |  |
| `D_rig_GEN_k110_mu300_p000_gen_eqQ_Re800` | rig | GEN_k110_mu300 | 0 | generic | equal vol. | 267 | 7.758 | 29.10 | 230.2 | 305.9 | 6.412 | 37.16 | 2 |  |
| `D_rig_GEN_k120_mu100_p000_gen_eqQ_Re1200` | rig | GEN_k120_mu100 | 0 | generic | equal vol. | 1203 | 11.913 | 27.03 | 250.6 | 372.4 | 7.177 | 22.34 | 2 |  |
| `D_rig_GEN_k120_mu100_p000_gen_eqQ_Re1600` | rig | GEN_k120_mu100 | 0 | generic | equal vol. | 1603 | 16.083 | 25.87 | 260.4 | 408.2 | 7.879 | 32.28 | 2 |  |
| `D_rig_GEN_k120_mu100_p000_gen_eqQ_Re2000` | rig | GEN_k120_mu100 | 0 | generic | equal vol. | 2003 | 20.261 | 25.16 | 267.5 | 439.8 | 8.497 | 43.14 | 2 |  |
| `D_rig_GEN_k120_mu100_p000_gen_eqQ_Re400` | rig | GEN_k120_mu100 | 0 | generic | equal vol. | 404 | 3.650 | 35.21 | 201.6 | 271.8 | 5.181 | 5.55 | 2 |  |
| `D_rig_GEN_k120_mu100_p000_gen_eqQ_Re800` | rig | GEN_k120_mu100 | 0 | generic | equal vol. | 804 | 7.758 | 29.24 | 234.9 | 329.8 | 6.336 | 13.38 | 2 |  |
| `D_rig_GEN_k120_mu150_p000_gen_eqQ_Re1200` | rig | GEN_k120_mu150 | 0 | generic | equal vol. | 802 | 11.913 | 27.02 | 250.2 | 370.4 | 7.137 | 31.82 | 2 |  |
| `D_rig_GEN_k120_mu150_p000_gen_eqQ_Re1600` | rig | GEN_k120_mu150 | 0 | generic | equal vol. | 1069 | 16.083 | 25.87 | 259.9 | 405.0 | 7.818 | 45.34 | 2 |  |
| `D_rig_GEN_k120_mu150_p000_gen_eqQ_Re2000` | rig | GEN_k120_mu150 | 0 | generic | equal vol. | 1335 | 20.261 | 25.15 | 266.8 | 435.4 | 8.412 | 59.84 | 2 |  |
| `D_rig_GEN_k120_mu150_p000_gen_eqQ_Re400` | rig | GEN_k120_mu150 | 0 | generic | equal vol. | 269 | 3.650 | 35.20 | 201.5 | 271.4 | 5.173 | 8.16 | 2 |  |
| `D_rig_GEN_k120_mu150_p000_gen_eqQ_Re800` | rig | GEN_k120_mu150 | 0 | generic | equal vol. | 536 | 7.758 | 29.24 | 234.6 | 328.7 | 6.315 | 19.35 | 2 |  |
| `D_rig_GEN_k120_mu300_p000_gen_eqQ_Re1200` | rig | GEN_k120_mu300 | 0 | generic | equal vol. | 401 | 11.913 | 27.02 | 249.8 | 368.7 | 7.105 | 60.24 | 2 |  |
| `D_rig_GEN_k120_mu300_p000_gen_eqQ_Re1600` | rig | GEN_k120_mu300 | 0 | generic | equal vol. | 534 | 16.083 | 25.86 | 259.4 | 402.4 | 7.767 | 84.48 | 2 |  |
| `D_rig_GEN_k120_mu300_p000_gen_eqQ_Re2000` | rig | GEN_k120_mu300 | 0 | generic | equal vol. | 667 | 20.261 | 25.14 | 266.2 | 431.6 | 8.338 | 109.84 | 2 |  |
| `D_rig_GEN_k120_mu300_p000_gen_eqQ_Re400` | rig | GEN_k120_mu300 | 0 | generic | equal vol. | 135 | 3.650 | 35.20 | 201.3 | 271.2 | 5.168 | 15.99 | 2 |  |
| `D_rig_GEN_k120_mu300_p000_gen_eqQ_Re800` | rig | GEN_k120_mu300 | 0 | generic | equal vol. | 268 | 7.758 | 29.23 | 234.4 | 327.8 | 6.299 | 37.26 | 2 |  |
| `D_rig_GEN_k120_mu600_p000_gen_eqQ_Re1200` | rig | GEN_k120_mu600 | 0 | generic | equal vol. | 200 | 11.913 | 27.01 | 249.6 | 368.1 | 7.094 | 117.08 | 2 |  |
| `D_rig_GEN_k120_mu600_p000_gen_eqQ_Re1600` | rig | GEN_k120_mu600 | 0 | generic | equal vol. | 267 | 16.083 | 25.85 | 259.2 | 401.4 | 7.748 | 162.77 | 2 |  |
| `D_rig_GEN_k120_mu600_p000_gen_eqQ_Re2000` | rig | GEN_k120_mu600 | 0 | generic | equal vol. | 334 | 20.261 | 25.14 | 265.9 | 430.1 | 8.311 | 209.82 | 2 |  |
| `D_rig_GEN_k120_mu600_p000_gen_eqQ_Re400` | rig | GEN_k120_mu600 | 0 | generic | equal vol. | 67 | 3.650 | 35.19 | 201.3 | 271.1 | 5.166 | 31.65 | 2 |  |
| `D_rig_GEN_k120_mu600_p000_gen_eqQ_Re800` | rig | GEN_k120_mu600 | 0 | generic | equal vol. | 134 | 7.758 | 29.22 | 234.3 | 327.5 | 6.293 | 73.08 | 2 |  |
| `D_rig_GEN_k140_mu100_p000_gen_eqQ_Re1200` | rig | GEN_k140_mu100 | 0 | generic | equal vol. | 1205 | 11.913 | 27.17 | 257.3 | 419.7 | 6.931 | 22.46 | 2 |  |
| `D_rig_GEN_k140_mu100_p000_gen_eqQ_Re1600` | rig | GEN_k140_mu100 | 0 | generic | equal vol. | 1605 | 16.083 | 25.97 | 266.8 | 458.5 | 7.585 | 32.44 | 2 |  |
| `D_rig_GEN_k140_mu100_p000_gen_eqQ_Re2000` | rig | GEN_k140_mu100 | 0 | generic | equal vol. | 2004 | 20.261 | 25.23 | 273.5 | 492.9 | 8.162 | 43.34 | 2 |  |
| `D_rig_GEN_k140_mu100_p000_gen_eqQ_Re400` | rig | GEN_k140_mu100 | 0 | generic | equal vol. | 406 | 3.650 | 35.67 | 208.6 | 311.0 | 5.078 | 5.58 | 2 |  |
| `D_rig_GEN_k140_mu100_p000_gen_eqQ_Re800` | rig | GEN_k140_mu100 | 0 | generic | equal vol. | 806 | 7.758 | 29.46 | 242.0 | 373.9 | 6.155 | 13.46 | 2 |  |
| `D_rig_GEN_k140_mu150_p000_gen_eqQ_Re1200` | rig | GEN_k140_mu150 | 0 | generic | equal vol. | 803 | 11.913 | 27.16 | 256.9 | 417.3 | 6.892 | 31.97 | 2 |  |
| `D_rig_GEN_k140_mu150_p000_gen_eqQ_Re1600` | rig | GEN_k140_mu150 | 0 | generic | equal vol. | 1070 | 16.083 | 25.96 | 266.3 | 454.8 | 7.524 | 45.55 | 2 |  |
| `D_rig_GEN_k140_mu150_p000_gen_eqQ_Re2000` | rig | GEN_k140_mu150 | 0 | generic | equal vol. | 1336 | 20.261 | 25.22 | 272.9 | 487.8 | 8.078 | 60.11 | 2 |  |
| `D_rig_GEN_k140_mu150_p000_gen_eqQ_Re400` | rig | GEN_k140_mu150 | 0 | generic | equal vol. | 271 | 3.650 | 35.66 | 208.5 | 310.6 | 5.070 | 8.20 | 2 |  |
| `D_rig_GEN_k140_mu150_p000_gen_eqQ_Re800` | rig | GEN_k140_mu150 | 0 | generic | equal vol. | 537 | 7.758 | 29.45 | 241.7 | 372.6 | 6.134 | 19.46 | 2 |  |
| `D_rig_GEN_k140_mu300_p000_gen_eqQ_Re1200` | rig | GEN_k140_mu300 | 0 | generic | equal vol. | 402 | 11.913 | 27.15 | 256.5 | 415.4 | 6.860 | 60.52 | 2 |  |
| `D_rig_GEN_k140_mu300_p000_gen_eqQ_Re1600` | rig | GEN_k140_mu300 | 0 | generic | equal vol. | 535 | 16.083 | 25.95 | 265.8 | 451.8 | 7.474 | 84.85 | 2 |  |
| `D_rig_GEN_k140_mu300_p000_gen_eqQ_Re2000` | rig | GEN_k140_mu300 | 0 | generic | equal vol. | 668 | 20.261 | 25.22 | 272.3 | 483.5 | 8.006 | 110.29 | 2 |  |
| `D_rig_GEN_k140_mu300_p000_gen_eqQ_Re400` | rig | GEN_k140_mu300 | 0 | generic | equal vol. | 135 | 3.650 | 35.65 | 208.3 | 310.2 | 5.065 | 16.06 | 2 |  |
| `D_rig_GEN_k140_mu300_p000_gen_eqQ_Re800` | rig | GEN_k140_mu300 | 0 | generic | equal vol. | 268 | 7.758 | 29.45 | 241.5 | 371.6 | 6.117 | 37.45 | 2 |  |
| `D_rig_GEN_k140_mu600_p000_gen_eqQ_Re1200` | rig | GEN_k140_mu600 | 0 | generic | equal vol. | 201 | 11.913 | 27.15 | 256.4 | 414.7 | 6.849 | 117.62 | 2 |  |
| `D_rig_GEN_k140_mu600_p000_gen_eqQ_Re1600` | rig | GEN_k140_mu600 | 0 | generic | equal vol. | 267 | 16.083 | 25.95 | 265.6 | 450.7 | 7.455 | 163.46 | 2 |  |
| `D_rig_GEN_k140_mu600_p000_gen_eqQ_Re2000` | rig | GEN_k140_mu600 | 0 | generic | equal vol. | 334 | 20.261 | 25.21 | 272.1 | 481.8 | 7.979 | 210.65 | 2 |  |
| `D_rig_GEN_k140_mu600_p000_gen_eqQ_Re400` | rig | GEN_k140_mu600 | 0 | generic | equal vol. | 68 | 3.650 | 35.65 | 208.3 | 310.1 | 5.063 | 31.79 | 2 |  |
| `D_rig_GEN_k140_mu600_p000_gen_eqQ_Re800` | rig | GEN_k140_mu600 | 0 | generic | equal vol. | 134 | 7.758 | 29.44 | 241.4 | 371.2 | 6.111 | 73.44 | 2 |  |
| `R_alh_CuO_p050_asp_Re800` | reference | CuO | 5 | ref. study | same Re | 800 | 13.337 | 27.65 | 301.2 | 338.4 | 7.115 | 34.14 | 2 |  |
| `R_rig_HYB_WA_TiO2_p006_mB_Re800` | rig | HYB_WA_TiO2 | 0.3 + 0.3 | B | same Re | 801 | 7.930 | 28.95 | 226.7 | 287.4 | 6.583 | 13.72 | 2 |  |
| `R_rig_water_p000_mB_Re800` | rig | water | 0 | B | same Re | 801 | 7.758 | 28.97 | 226.1 | 285.4 | 6.582 | 13.30 | 2 |  |
| `T_rig_TiO2_brk_p010_mB_eqQ_Re1200` | rig | TiO2_brk | 1 | B | equal vol. | 1210 | 12.300 | 26.90 | 243.2 | 329.9 | 7.448 | 22.81 | 2 |  |
| `T_rig_TiO2_brk_p010_mB_eqQ_Re1600` | rig | TiO2_brk | 1 | B | equal vol. | 1612 | 16.606 | 25.78 | 253.4 | 362.7 | 8.202 | 32.97 | 2 |  |
| `T_rig_TiO2_brk_p010_mB_eqQ_Re2000` | rig | TiO2_brk | 1 | B | equal vol. | 2015 | 20.920 | 25.09 | 260.8 | 391.6 | 8.862 | 44.08 | 2 |  |
| `T_rig_TiO2_brk_p010_mB_eqQ_Re400` | rig | TiO2_brk | 1 | B | equal vol. | 405 | 3.769 | 34.75 | 193.9 | 237.3 | 5.300 | 5.66 | 2 |  |
| `T_rig_TiO2_brk_p010_mB_eqQ_Re800` | rig | TiO2_brk | 1 | B | equal vol. | 807 | 8.011 | 29.03 | 227.2 | 290.6 | 6.542 | 13.66 | 2 |  |
| `T_rig_TiO2_brk_p020_mB_eqQ_Re1200` | rig | TiO2_brk | 2 | B | equal vol. | 1217 | 12.687 | 26.94 | 244.3 | 335.7 | 7.398 | 23.43 | 2 |  |
| `T_rig_TiO2_brk_p020_mB_eqQ_Re1600` | rig | TiO2_brk | 2 | B | equal vol. | 1622 | 17.129 | 25.81 | 254.4 | 368.9 | 8.143 | 33.88 | 2 |  |
| `T_rig_TiO2_brk_p020_mB_eqQ_Re2000` | rig | TiO2_brk | 2 | B | equal vol. | 2027 | 21.579 | 25.11 | 261.7 | 398.1 | 8.797 | 45.30 | 2 |  |
| `T_rig_TiO2_brk_p020_mB_eqQ_Re400` | rig | TiO2_brk | 2 | B | equal vol. | 408 | 3.888 | 34.85 | 194.9 | 242.0 | 5.276 | 5.81 | 2 |  |
| `T_rig_TiO2_brk_p020_mB_eqQ_Re800` | rig | TiO2_brk | 2 | B | equal vol. | 812 | 8.263 | 29.08 | 228.2 | 295.9 | 6.503 | 14.02 | 2 |  |
| `T_rig_TiO2_brk_p050_mB_eqQ_Re1200` | rig | TiO2_brk | 5 | B | equal vol. | 1231 | 13.849 | 27.04 | 247.2 | 353.4 | 7.253 | 25.40 | 2 |  |
| `T_rig_TiO2_brk_p050_mB_eqQ_Re1600` | rig | TiO2_brk | 5 | B | equal vol. | 1640 | 18.698 | 25.89 | 257.3 | 387.9 | 7.974 | 36.74 | 2 |  |
| `T_rig_TiO2_brk_p050_mB_eqQ_Re2000` | rig | TiO2_brk | 5 | B | equal vol. | 2048 | 23.555 | 25.17 | 264.5 | 418.3 | 8.606 | 49.15 | 2 |  |
| `T_rig_TiO2_brk_p050_mB_eqQ_Re400` | rig | TiO2_brk | 5 | B | equal vol. | 413 | 4.244 | 35.17 | 197.8 | 256.4 | 5.206 | 6.29 | 2 |  |
| `T_rig_TiO2_brk_p050_mB_eqQ_Re800` | rig | TiO2_brk | 5 | B | equal vol. | 822 | 9.020 | 29.24 | 231.3 | 312.3 | 6.391 | 15.20 | 2 |  |
| `T_rig_TiO2_brk_p100_mB_eqQ_Re1200` | rig | TiO2_brk | 10 | B | equal vol. | 1228 | 15.786 | 27.22 | 251.9 | 384.5 | 7.029 | 29.14 | 2 |  |
| `T_rig_TiO2_brk_p100_mB_eqQ_Re1600` | rig | TiO2_brk | 10 | B | equal vol. | 1635 | 21.312 | 26.02 | 261.7 | 421.0 | 7.707 | 42.14 | 2 |  |
| `T_rig_TiO2_brk_p100_mB_eqQ_Re2000` | rig | TiO2_brk | 10 | B | equal vol. | 2042 | 26.849 | 25.27 | 268.8 | 453.1 | 8.305 | 56.36 | 2 |  |
| `T_rig_TiO2_brk_p100_mB_eqQ_Re400` | rig | TiO2_brk | 10 | B | equal vol. | 414 | 4.837 | 35.69 | 202.4 | 282.1 | 5.101 | 7.21 | 2 |  |
| `T_rig_TiO2_brk_p100_mB_eqQ_Re800` | rig | TiO2_brk | 10 | B | equal vol. | 821 | 10.281 | 29.51 | 236.2 | 341.3 | 6.220 | 17.43 | 2 |  |
| `T_rig_TiO2_brk_p150_mB_eqQ_Re1200` | rig | TiO2_brk | 15 | B | equal vol. | 1197 | 17.723 | 27.39 | 256.2 | 417.9 | 6.824 | 33.57 | 2 |  |
| `T_rig_TiO2_brk_p150_mB_eqQ_Re1600` | rig | TiO2_brk | 15 | B | equal vol. | 1593 | 23.927 | 26.14 | 265.9 | 456.1 | 7.460 | 48.50 | 2 |  |
| `T_rig_TiO2_brk_p150_mB_eqQ_Re2000` | rig | TiO2_brk | 15 | B | equal vol. | 1990 | 30.143 | 25.37 | 272.7 | 490.0 | 8.022 | 64.79 | 2 |  |
| `T_rig_TiO2_brk_p150_mB_eqQ_Re400` | rig | TiO2_brk | 15 | B | equal vol. | 405 | 5.431 | 36.19 | 206.6 | 310.0 | 5.007 | 8.32 | 2 |  |
| `T_rig_TiO2_brk_p150_mB_eqQ_Re800` | rig | TiO2_brk | 15 | B | equal vol. | 801 | 11.542 | 29.78 | 240.7 | 372.7 | 6.068 | 20.10 | 2 |  |
| `T_rig_TiO2_kd3_p010_mB_eqQ_Re1200` | rig | TiO2_kd3 | 1 | B | equal vol. | 1149 | 12.300 | 26.90 | 243.2 | 329.6 | 7.442 | 23.84 | 2 |  |
| `T_rig_TiO2_kd3_p010_mB_eqQ_Re1600` | rig | TiO2_kd3 | 1 | B | equal vol. | 1531 | 16.606 | 25.78 | 253.3 | 362.3 | 8.192 | 34.39 | 2 |  |
| `T_rig_TiO2_kd3_p010_mB_eqQ_Re2000` | rig | TiO2_kd3 | 1 | B | equal vol. | 1913 | 20.920 | 25.09 | 260.7 | 391.0 | 8.848 | 45.90 | 2 |  |
| `T_rig_TiO2_kd3_p010_mB_eqQ_Re400` | rig | TiO2_kd3 | 1 | B | equal vol. | 384 | 3.769 | 34.75 | 193.9 | 237.2 | 5.299 | 5.95 | 2 |  |
| `T_rig_TiO2_kd3_p010_mB_eqQ_Re800` | rig | TiO2_kd3 | 1 | B | equal vol. | 766 | 8.011 | 29.03 | 227.1 | 290.5 | 6.538 | 14.30 | 2 |  |
| `T_rig_TiO2_kd3_p020_mB_eqQ_Re1200` | rig | TiO2_kd3 | 2 | B | equal vol. | 1093 | 12.687 | 26.93 | 244.1 | 335.1 | 7.385 | 25.68 | 2 |  |
| `T_rig_TiO2_kd3_p020_mB_eqQ_Re1600` | rig | TiO2_kd3 | 2 | B | equal vol. | 1457 | 17.129 | 25.81 | 254.2 | 368.0 | 8.123 | 36.98 | 2 |  |
| `T_rig_TiO2_kd3_p020_mB_eqQ_Re2000` | rig | TiO2_kd3 | 2 | B | equal vol. | 1820 | 21.579 | 25.11 | 261.5 | 396.9 | 8.769 | 49.28 | 2 |  |
| `T_rig_TiO2_kd3_p020_mB_eqQ_Re400` | rig | TiO2_kd3 | 2 | B | equal vol. | 366 | 3.888 | 34.85 | 194.9 | 241.8 | 5.273 | 6.43 | 2 |  |
| `T_rig_TiO2_kd3_p020_mB_eqQ_Re800` | rig | TiO2_kd3 | 2 | B | equal vol. | 729 | 8.263 | 29.08 | 228.2 | 295.6 | 6.496 | 15.44 | 2 |  |
| `T_rig_TiO2_kd3_p050_mB_eqQ_Re1200` | rig | TiO2_kd3 | 5 | B | equal vol. | 909 | 13.849 | 27.04 | 246.9 | 351.9 | 7.221 | 32.99 | 2 |  |
| `T_rig_TiO2_kd3_p050_mB_eqQ_Re1600` | rig | TiO2_kd3 | 5 | B | equal vol. | 1211 | 18.698 | 25.88 | 256.8 | 385.5 | 7.923 | 47.21 | 2 |  |
| `T_rig_TiO2_kd3_p050_mB_eqQ_Re2000` | rig | TiO2_kd3 | 5 | B | equal vol. | 1513 | 23.555 | 25.16 | 264.0 | 414.9 | 8.536 | 62.56 | 2 |  |
| `T_rig_TiO2_kd3_p050_mB_eqQ_Re400` | rig | TiO2_kd3 | 5 | B | equal vol. | 305 | 4.244 | 35.16 | 197.7 | 256.1 | 5.200 | 8.38 | 2 |  |
| `T_rig_TiO2_kd3_p050_mB_eqQ_Re800` | rig | TiO2_kd3 | 5 | B | equal vol. | 607 | 9.020 | 29.24 | 231.1 | 311.5 | 6.374 | 19.98 | 2 |  |
| `T_rig_TiO2_kd3_p100_mB_eqQ_Re1200` | rig | TiO2_kd3 | 10 | B | equal vol. | 567 | 15.786 | 27.20 | 251.2 | 381.2 | 6.968 | 57.85 | 2 |  |
| `T_rig_TiO2_kd3_p100_mB_eqQ_Re1600` | rig | TiO2_kd3 | 10 | B | equal vol. | 755 | 21.312 | 26.00 | 260.9 | 415.7 | 7.612 | 81.70 | 2 |  |
| `T_rig_TiO2_kd3_p100_mB_eqQ_Re2000` | rig | TiO2_kd3 | 10 | B | equal vol. | 943 | 26.849 | 25.26 | 267.7 | 445.8 | 8.171 | 106.93 | 2 |  |
| `T_rig_TiO2_kd3_p100_mB_eqQ_Re400` | rig | TiO2_kd3 | 10 | B | equal vol. | 191 | 4.837 | 35.67 | 202.2 | 281.5 | 5.090 | 15.11 | 2 |  |
| `T_rig_TiO2_kd3_p100_mB_eqQ_Re800` | rig | TiO2_kd3 | 10 | B | equal vol. | 379 | 10.281 | 29.50 | 235.7 | 339.5 | 6.188 | 35.52 | 2 |  |
| `T_rig_TiO2_kd3_p150_mB_eqQ_Re1200` | rig | TiO2_kd3 | 15 | B | equal vol. | 229 | 17.723 | 27.37 | 255.3 | 413.0 | 6.744 | 153.89 | 2 |  |
| `T_rig_TiO2_kd3_p150_mB_eqQ_Re1600` | rig | TiO2_kd3 | 15 | B | equal vol. | 305 | 23.927 | 26.13 | 264.7 | 448.5 | 7.336 | 214.23 | 2 |  |
| `T_rig_TiO2_kd3_p150_mB_eqQ_Re2000` | rig | TiO2_kd3 | 15 | B | equal vol. | 381 | 30.143 | 25.36 | 271.3 | 479.3 | 7.847 | 276.50 | 2 |  |
| `T_rig_TiO2_kd3_p150_mB_eqQ_Re400` | rig | TiO2_kd3 | 15 | B | equal vol. | 77 | 5.431 | 36.17 | 206.3 | 309.2 | 4.993 | 41.38 | 2 |  |
| `T_rig_TiO2_kd3_p150_mB_eqQ_Re800` | rig | TiO2_kd3 | 15 | B | equal vol. | 153 | 11.542 | 29.76 | 240.1 | 370.1 | 6.026 | 95.89 | 2 |  |
