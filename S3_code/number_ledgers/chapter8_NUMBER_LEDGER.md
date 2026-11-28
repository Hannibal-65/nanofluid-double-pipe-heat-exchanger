# Number ledger of Chapter 8

**What this is:** every computed number of Chapter 8, one row per number macro: the value as the chapter prints it, the unit printed beside it, the section that computes it, the sections that print it, and its source. **For:** the number audit, the Word build (Phase W) and the Chapter 0 agent. **Written by:** CH08 agent · **Date:** 6 November 2026, regenerated for Version 2 · **Status:** generated; merged from `chapter/ledger/s8_*.csv`, which the figure scripts of `chapter/figs/` write together with the macros of `chapter/num/`.
**Script:** `analysis/scripts/w01_ledger_refs.py`. Correct the figure script, never this file.

2244 numbers; 1021 printed in the chapter; 254 with a unit printed beside them. A blank unit means the number is a ratio, a count, a Reynolds number or a percentage written out in the text ("per cent" follows the macro after a space the scan does not read). Numbers typed into the text as settings of the model (0.6 %, Re = 400, 22 °C and the like) are inputs, listed in `draft/NUMERICAL_METHOD_FOR_CH4.md`, not here. The numbers of the opener and the summary panel of the Word build are checked against this file in `draft/WORD_OPENER.md`.

| Computed in | Macro | Value as printed | Unit | Printed in | Source |
|---|---|---|---|---|---|
| 8.1 | caRuns | 413 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), number of rows |
| 8.1 | caRunsFirst | 170 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), rows of campaign V2 |
| 8.1 | caHoursFirst | 22.3 | h | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, sum of column wall_clock_total_s / 3600 |
| 8.1 | caRunsSecond | 116 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), rows of campaign V3 |
| 8.1 | caHoursSecond | 10.3 | h | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, sum of column wall_clock_total_s / 3600 |
| 8.1 | caRunsThird | 127 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), rows of campaign V4 |
| 8.1 | caHoursThird | 17.3 | h | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, sum of column wall_clock_total_s / 3600 |
| 8.1 | caHours | 49.9 | h | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), sum of column wall_clock_total_s / 3600 |
| 8.1 | caNotPassed | 0 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows whose column status is not PASS |
| 8.1 | caNBzero | 3 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, rows with block B0 |
| 8.1 | caNBone | 42 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, rows with block B1 |
| 8.1 | caNBtwo | 35 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, rows with block B2 |
| 8.1 | caNBthree | 35 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, rows with block B3 |
| 8.1 | caNBfour | 55 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, rows with block B4 |
| 8.1 | caNSone | 30 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block S1 |
| 8.1 | caNStwo | 25 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block S2 |
| 8.1 | caNE | 20 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block E |
| 8.1 | caNEM | 20 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block EM |
| 8.1 | caNH | 16 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block H |
| 8.1 | caNM | 2 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block M |
| 8.1 | caNRsecond | 3 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block R |
| 8.1 | caNRthird | 3 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, rows with block R |
| 8.1 | caNC | 4 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, rows with block C |
| 8.1 | caNT | 50 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, rows with block T |
| 8.1 | caND | 70 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, rows with block D |
| 8.1 | caNSboth | 55 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, rows with block S1 or S2 |
| 8.1 | caNBoneRef | 30 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, block B1, rows with prop_model as_published |
| 8.1 | caNBoneSetB | 12 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, block B1, rows with prop_model model_B |
| 8.1 | caNErig | 18 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, block E, rows with set rig |
| 8.1 | caNEbridge | 2 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, block E, rows with set ours |
| 8.1 | caNHrig | 10 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, block H, rows with set rig |
| 8.1 | caNHbridge | 6 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, block H, rows with set ours |
| 8.1 | caNHybFirst | 16 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, rows whose fluid is the hybrid (replaced by block H of V3) |
| 8.1 | caSetRef | 100 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), rows with set alhulaifi |
| 8.1 | caSetBridge | 83 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), rows with set ours |
| 8.1 | caSetRig | 230 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), rows with set rig |
| 8.1 | caSetRefConst | 88 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), set alhulaifi, rows whose basefluid is not variable (constant properties) |
| 8.1 | caSetRefTables | 12 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), set alhulaifi, rows with basefluid variable |
| 8.1 | caPropRef | 88 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows with prop_model as_published |
| 8.1 | caPropA | 86 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows with prop_model model_A |
| 8.1 | caPropB | 169 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows with prop_model model_B |
| 8.1 | caPropGen | 70 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows with prop_model generic |
| 8.1 | caBasisRe | 250 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows with flow_basis fixed_Re (all rows of V2 are at a fixed Re) |
| 8.1 | caBasisV | 142 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows with flow_basis equal_volumetric |
| 8.1 | caBasisM | 21 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), rows with flow_basis equal_mass |
| 8.1 | caRepConditions | 12 |  | 8.1, 8.2 | a01_duplicates.csv, number of groups |
| 8.1 | caRepRuns | 30 |  | not printed | a01_duplicates.csv, number of rows |
| 8.1 | caDistinct | 395 |  | 8.1 | 413 runs minus (a01_duplicates.csv rows minus groups) |
| 8.1 | caMeshStudy | 26 |  | not printed | a02_grid_runs.csv, number of rows (the grid study of 22 September) |
| 8.1 | caMeshExtra | 2 |  | not printed | a02_settings.csv, rows with source 'V2 grid_check' |
| 8.1 | caMeshRuns | 28 |  | 8.1 | a02_grid_runs.csv rows + a02_settings.csv rows with source 'V2 grid_check' |
| 8.1 | caFluent | 2026 R1 |  | 8.1 | run table of campaign V4, column fluent |
| 8.1 | caPhiProject | 0.3 and 0.6 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, block B4, TiO2, values of phi x 100 |
| 8.1 | caPhiPct | 0.6 | % | 8.2 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, block B4, TiO2, largest phi x 100 |
| 8.1 | caPhiHalf | 0.3 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, block B4, TiO2, smallest phi x 100 |
| 8.1 | caPhiRef | 5 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, block S1, phi x 100 |
| 8.1 | caPhiSweepTi | 0.3 to 5 | % | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, block B3, TiO2, range of phi x 100 |
| 8.1 | caPhiSweepAsh | 0.3 to 3 | % | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V2, block B3, palm ash, range of phi x 100 |
| 8.1 | caPhiT | 1, 2, 5, 10 and 15 | % | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, block T, values of phi x 100 |
| 8.1 | caGenK | 1.0 to 1.4 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, block D, range of column k_ratio |
| 8.1 | caGenMu | 1.0 to 6.0 |  | 8.1 | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, block D, range of column mu_ratio |
| 8.1 | caIterC | 3000 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V4, block C, column stability_iters_ran |
| 8.1 | caReM | 800 |  | not printed | run tables of the three campaigns (ALL_RESULTS.csv), campaign V3, block M, column Re |
| 8.1 | caTin | 22 |  | not printed | run tables of the three campaigns, column T_nf_in_K (295.15 K on every row) minus 273.15 |
| 8.1 | caThotRef | 62 |  | not printed | run tables of the three campaigns, set alhulaifi, column T_hw_in_K minus 273.15 |
| 8.1 | caThotRig | 55 |  | not printed | run tables of the three campaigns, set rig, column T_hw_in_K minus 273.15 |
| 8.1 | caOuterRef | 80 |  | not printed | run tables of the three campaigns, set alhulaifi, column bore_m x 1000 |
| 8.1 | caOuterRig | 78 |  | not printed | run tables of the three campaigns, sets ours and rig, column bore_m x 1000 |
| 8.1 | caHloss | 1.26 |  | not printed | run tables of the three campaigns, set rig, column outer_wall (convective, h = 1.2575 W/m2K) |
| 8.1 | caTroom | 25 |  | not printed | run tables of the three campaigns, set rig, column outer_wall (T_inf = 298.15 K) minus 273.15 |
| 8.1 | caQloss | 16.4 |  | not printed | run tables of the three campaigns, set rig, mean of /Q_pvc_W/ over its 230 rows (range below 0.002 W) |
| 8.1 | caReAnn | 800 |  | not printed | run tables of the three campaigns, column Re_annulus (800 on every row) |
| 8.1 | caReLo | 400 |  | 8.2 | run tables of the three campaigns, campaign V2, block B4, smallest Re |
| 8.1 | caReHi | 2000 |  | 8.2 | run tables of the three campaigns, campaign V2, block B4, largest Re |
| 8.1 | caBore | 14 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: 2 x radius of the inner wall surface x 1000 |
| 8.1 | caBoreM | 0.014 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: 2 x radius of the inner wall surface |
| 8.1 | caRadius | 7 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: radius of the inner wall surface x 1000 |
| 8.1 | caWall | 1 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: outer minus inner radius of the copper wall x 1000 |
| 8.1 | caLength | 1.8 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: largest x |
| 8.1 | caCellsAx | 1150 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: number of axial node columns minus 1 |
| 8.1 | caCellsRad | 140 |  | 8.2 | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: number of radial node rows minus 1 |
| 8.1 | caCells | 161\,000 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: axial cells x radial cells |
| 8.1 | caCellsTube | 52 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: radial cells between the axis and the inner wall surface |
| 8.1 | caCellsWall | 8 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: radial cells across the copper wall |
| 8.1 | caCellsAnn | 80 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: radial cells across the annulus |
| 8.1 | caFirstCell | 0.050 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: height of the tube-side cell at the wall x 1000 |
| 8.1 | caFirstCellAnn | 0.100 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: height of the annulus-side cell at the tube wall x 1000 |
| 8.1 | caCellLen | 1.57 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: tube length / axial cells x 1000 |
| 8.1 | caAspect | 31 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: cell length / height of the tube-side cell at the wall |
| 8.1 | caArea | 0.0792 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: pi x D x L, the inner surface of the tube |
| 8.1 | caReCalc | 800 |  | 8.1, 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, Re |
| 8.1 | caTbPass | 25.42 |  | not printed | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), last pass, props, T_bulk_nf_K minus 273.15 (the bulk temperature returned by the first pass) |
| 8.1 | caMuPass | 8.820 |  | not printed | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), last pass, props, nf, mu x 1e4 (equals Eq. 7 of the reference study at that temperature) |
| 8.1 | caMdot | 7.758 |  | not printed | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), last pass, flows, mdot_nf x 1000; equals column mdot_nf of the run table |
| 8.1 | caRhoIn | 999.64 |  | not printed | Eq. 5 of the reference study (script 04 of RESULTS_TO_BRING_BACK_V4/scripts, function rho_water) at 295.15 K |
| 8.1 | caAc | 1.539 |  | not printed | pi x D^2 / 4 x 1e4, with D from the mesh |
| 8.1 | caVdot | 7.761 |  | not printed | case B4_rig_water_p000_mB_Re800: mdot_nf / density of water at 295.15 K x 1e6 |
| 8.1 | caVdotL | 0.466 |  | not printed | case B4_rig_water_p000_mB_Re800: mdot_nf / density of water at 295.15 K x 60 000 (L/min) |
| 8.1 | caUmean | 0.0504 |  | not printed | run table of campaign V2, case B4_rig_water_p000_mB_Re800, column V_mean_m_s |
| 8.1 | caReSolved | 801.1 |  | not printed | run table of campaign V2, case B4_rig_water_p000_mB_Re800, column Re_check |
| 8.1 | caTbFinal | 25.49 |  | not printed | run table of campaign V2, case B4_rig_water_p000_mB_Re800, column T_bulk_nf_K minus 273.15 |
| 8.1 | caShift | 0.07 |  | not printed | case B4_rig_water_p000_mB_Re800: T_bulk_nf_K of the run table minus T_bulk_nf_K of the last pass |
| 8.1 | caKnots | 51 |  | not printed | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), provenance, property_table_knots |
| 8.1 | caFlowA | 0.22 |  | not printed | a06_water_curve.csv, Re 400, column mdot / density of water at 295.15 K x 60 000 (L/min) |
| 8.1 | caFlowB | 0.47 |  | not printed | a06_water_curve.csv, Re 800, column mdot / density of water at 295.15 K x 60 000 (L/min) |
| 8.1 | caFlowC | 0.72 |  | not printed | a06_water_curve.csv, Re 1200, column mdot / density of water at 295.15 K x 60 000 (L/min) |
| 8.1 | caFlowD | 0.97 |  | not printed | a06_water_curve.csv, Re 1600, column mdot / density of water at 295.15 K x 60 000 (L/min) |
| 8.1 | caFlowE | 1.22 |  | not printed | a06_water_curve.csv, Re 2000, column mdot / density of water at 295.15 K x 60 000 (L/min) |
| 8.1 | caPhi | 0.006 |  | not printed | run table of campaign V3, case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column phi |
| 8.1 | caOnePlus | 1.006 |  | not printed | 1 + phi, phi from the run table |
| 8.1 | caOneMinus | 0.994 |  | not printed | 1 - phi, phi from the run table |
| 8.1 | caRhoP | 4250 |  | not printed | script 04 of RESULTS_TO_BRING_BACK_V4/scripts (the property calculator of the campaigns), PARTICLES['TiO2'], rho |
| 8.1 | caCpP | 686 |  | not printed | script 04 of RESULTS_TO_BRING_BACK_V4/scripts (the property calculator of the campaigns), PARTICLES['TiO2'], cp |
| 8.1 | caKP | 8.4 |  | not printed | script 04 of RESULTS_TO_BRING_BACK_V4/scripts (the property calculator of the campaigns), PARTICLES['TiO2'], k |
| 8.1 | caReHead | 1200 |  | not printed | run table of campaign V3, case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column Re (the water flow that is matched) |
| 8.1 | caTbE | 24.41 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): column T_bulk_nf_K minus 273.15 |
| 8.1 | caRhoW | 998.98 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): Eq. 5 of the reference study at T_bulk_nf_K |
| 8.1 | caCpW | 4180.2 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): Eq. 6 of the reference study at T_bulk_nf_K |
| 8.1 | caMuW | 9.026 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): Eq. 7 of the reference study at T_bulk_nf_K, x 1e4 |
| 8.1 | caKW | 0.6052 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): Eq. 8 of the reference study at T_bulk_nf_K |
| 8.1 | caRhoNf | 1018.49 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): (1 - phi) rho_w + phi rho_p; equals column rho_nf |
| 8.1 | caRhoR | 1.0195 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): rho_nf / rho_w |
| 8.1 | caAKr | 1.0082 |  | not printed | (1 + phi)^1.37, phi = 0.006 |
| 8.1 | caAMur | 1.0699 |  | not printed | (1 + phi)^11.3, phi = 0.006 |
| 8.1 | caACpNf | 4159.2 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): (1 - phi) cp_w + phi cp_p; equals column cp_nf |
| 8.1 | caACpr | 0.9950 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): cp_nf / cp_w, specific heat mixed by volume |
| 8.1 | caBTwoKW | 1.2105 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): 2 k_w |
| 8.1 | caBDk | 7.7948 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): k_p - k_w |
| 8.1 | caBNum | 9.7040 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): numerator of the Maxwell rule |
| 8.1 | caBDen | 9.5637 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): denominator of the Maxwell rule |
| 8.1 | caBKr | 1.0147 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): Maxwell rule at T_bulk_nf_K |
| 8.1 | caBMur | 1.0152 |  | not printed | (1 - phi)^-2.5, phi = 0.006 |
| 8.1 | caBCpNf | 4092.7 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): [(1 - phi) rho_w cp_w + phi rho_p cp_p] / rho_nf |
| 8.1 | caBCpr | 0.9791 |  | not printed | case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 (campaign V3, block E): cp_nf / cp_w, specific heat mixed by mass |
| 8.1 | caTableDev | 0.01 |  | not printed | cases E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 and E_rig_TiO2_0p6_p006_mB_eqQ_Re1200: largest relative difference between the four rules evaluated at T_bulk_nf_K and columns rho_nf, cp_nf, k_nf, mu_nf, x 100 |
| 8.1 | caATbB | 0.04 |  | not printed | T_bulk_nf_K of case E_rig_TiO2_0p6_p006_mB_eqQ_Re1200 minus that of case E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 |
| 8.1 | caAVisPct | 7.0 |  | not printed | 100 x [(1 + phi)^11.3 - 1] |
| 8.1 | caBVisPct | 1.5 |  | not printed | 100 x [(1 - phi)^-2.5 - 1] |
| 8.1 | caStretch | 6 |  | not printed | fig8_domain.py: scale of the radial axis of panel (b) over the scale of its axial axis |
| 8.1 | caXmid | 0.90 |  | not printed | field.csv of case R_rig_water_p000_mB_Re800 (campaign V4, block R), node coordinates: the axial node nearest to mid-length |
| 8.1 | caMeshFiner | 1.5 |  | not printed | mesh B210 of block M: 210 radial cells in the tube, wall and annulus count of the production mesh 140 (A01, Table A01-2) |
| 8.2 | veJournals | 441 |  | not printed | a02_settings.csv, number of rows (one final-pass journal per run) |
| 8.2 | veJournalsRuns | 413 |  | 8.2 | a02_settings.csv, rows with source V2, V3 or V4 |
| 8.2 | veJournalsMesh | 28 |  | 8.2 | a02_settings.csv, rows of the grid study of 22 September and of the V2 folder grid_check |
| 8.2 | veResExp | 6 |  | not printed | a02_settings.csv, column 'criteria (solve)': 1e-6 on the four equations of every journal |
| 8.2 | veStabEarly | 100 |  | 8.2 | a02_settings.csv, column 'stability iterations', sources V2, V3 and the mesh runs |
| 8.2 | veStabLate | 300 |  | not printed | a02_settings.csv, column 'stability iterations', source V4 (123 runs) |
| 8.2 | veStabClean | 3000 |  | not printed | a02_settings.csv, column 'stability iterations', source V4, block C (4 runs) |
| 8.2 | veGridLevels | 10 |  | 8.2 | a02_grid_runs.csv, CuO, branch A, number of grids |
| 8.2 | veGridNlo | 300 |  | 8.2 | a02_grid_runs.csv, branch A, smallest N_x |
| 8.2 | veGridNhi | 1150 |  | 8.2 | a02_grid_runs.csv, branch A, largest N_x |
| 8.2 | veGridNr | 140 |  | not printed | a02_grid_runs.csv, branch A, N_r |
| 8.2 | veGridRe | 800 |  | 8.2 | a02_grid_runs.csv: the grid study is at Re 800 (A01, Section 9; case names of the grid study) |
| 8.2 | veGridPhi | 5 | % | 8.2 | a02_grid_runs.csv: CuO at 5 % (A01, Section 9; case names of the grid study) |
| 8.2 | veNfine | 1150 |  | 8.2 | a02_grid_runs.csv, CuO, grid A10, column N_x |
| 8.2 | veNmed | 650 |  | 8.2 | a02_grid_runs.csv, CuO, grid A05, column N_x |
| 8.2 | veNcoarse | 350 |  | 8.2 | a02_grid_runs.csv, CuO, grid A02, column N_x |
| 8.2 | veHfine | 1.565 |  | 8.2 | 1.8 m / N_x of grid A10, x 1000 |
| 8.2 | veHmed | 2.769 |  | 8.2 | 1.8 m / N_x of grid A05, x 1000 |
| 8.2 | veHcoarse | 5.143 | mm | 8.2 | 1.8 m / N_x of grid A02, x 1000 |
| 8.2 | veNuFine | 7.114712 |  | 8.2 | a02_grid_runs.csv, CuO, grid A10, column Nu |
| 8.2 | veNuMed | 7.116388 |  | 8.2 | a02_grid_runs.csv, CuO, grid A05, column Nu |
| 8.2 | veNuCoarse | 7.122360 |  | 8.2 | a02_grid_runs.csv, CuO, grid A02, column Nu |
| 8.2 | veRtwoone | 1.7692 |  | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column r21 |
| 8.2 | veRthreetwo | 1.8571 |  | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column r32 |
| 8.2 | veEpsTwoOne | 0.001676 |  | 8.2 | a02_grid_runs.csv, CuO, Nu of grid A05 minus Nu of grid A10 |
| 8.2 | veEpsThreeTwo | 0.005972 |  | 8.2 | a02_grid_runs.csv, CuO, Nu of grid A02 minus Nu of grid A05 |
| 8.2 | veOrder | 1.98 |  | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column p |
| 8.2 | veOrderLong | 1.9836 |  | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column p |
| 8.2 | veRp | 3.101 |  | 8.2 | r21^p with the two values of a02_gci.csv, three decimals |
| 8.2 | veRpMinus | 2.101 |  | 8.2 | r21^p - 1, three decimals |
| 8.2 | veNuExt | 7.113914 |  | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column extrapolated |
| 8.2 | veEa | 0.0236 | % | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column e_a21_pct |
| 8.2 | veEext | 0.0112 | % | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column fine_minus_ext_pct (magnitude) |
| 8.2 | veGci | 0.0140 | % | 8.2 | a02_gci.csv, CuO, Nu, A10/A05/A02, column GCI_fine_pct |
| 8.2 | veQp | −0.1389 |  | 8.2 | q(p) of the procedure at the converged p, from r21, r32 of a02_gci.csv |
| 8.2 | veLnEps | 1.2707 |  | 8.2 | ln(eps32/eps21), Nu of grids A10, A05, A02 in a02_grid_runs.csv |
| 8.2 | veLnR | 0.5705 |  | 8.2 | ln(r21) |
| 8.2 | veTOneGrids | 1150, 650, 350 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A05/A02, columns N_fine, N_medium, N_coarse |
| 8.2 | veTOneR | 1.77, 1.86 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A05/A02, columns r21, r32 |
| 8.2 | veTOneP | 1.98 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A05/A02, column p |
| 8.2 | veTOneExt | +0.011 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A05/A02, column fine_minus_ext_pct |
| 8.2 | veTOneGci | 0.014 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A05/A02, column GCI_fine_pct |
| 8.2 | veTTwoGrids | 1150, 750, 450 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A06/A03, columns N_fine, N_medium, N_coarse |
| 8.2 | veTTwoR | 1.53, 1.67 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A06/A03, columns r21, r32 |
| 8.2 | veTTwoP | 2.18 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A06/A03, column p |
| 8.2 | veTTwoExt | +0.010 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A06/A03, column fine_minus_ext_pct |
| 8.2 | veTTwoGci | 0.012 |  | 8.2 | a02_gci.csv, CuO, Nu, grids A10/A06/A03, column GCI_fine_pct |
| 8.2 | veTThreeGrids | 1150, 650, 300 |  | 8.2 | a02_gci.csv, water, Nu, grids A10/A05/A01, columns N_fine, N_medium, N_coarse |
| 8.2 | veTThreeR | 1.77, 2.17 |  | 8.2 | a02_gci.csv, water, Nu, grids A10/A05/A01, columns r21, r32 |
| 8.2 | veTThreeP | 2.10 |  | 8.2 | a02_gci.csv, water, Nu, grids A10/A05/A01, column p |
| 8.2 | veTThreeExt | +0.010 |  | 8.2 | a02_gci.csv, water, Nu, grids A10/A05/A01, column fine_minus_ext_pct |
| 8.2 | veTThreeGci | 0.012 |  | 8.2 | a02_gci.csv, water, Nu, grids A10/A05/A01, column GCI_fine_pct |
| 8.2 | veTFourGrids | 1150, 650, 350 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A05/A02, columns N_fine, N_medium, N_coarse |
| 8.2 | veTFourR | 1.77, 1.86 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A05/A02, columns r21, r32 |
| 8.2 | veTFourP | 1.10 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A05/A02, column p |
| 8.2 | veTFourExt | −0.157 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A05/A02, column fine_minus_ext_pct |
| 8.2 | veTFourGci | 0.20 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A05/A02, column GCI_fine_pct |
| 8.2 | veTFiveGrids | 1150, 750, 450 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A06/A03, columns N_fine, N_medium, N_coarse |
| 8.2 | veTFiveR | 1.53, 1.67 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A06/A03, columns r21, r32 |
| 8.2 | veTFiveP | 0.95 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A06/A03, column p |
| 8.2 | veTFiveExt | −0.213 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A06/A03, column fine_minus_ext_pct |
| 8.2 | veTFiveGci | 0.27 |  | 8.2 | a02_gci.csv, CuO, dP, grids A10/A06/A03, column GCI_fine_pct |
| 8.2 | veTSixGrids | 1150, 650, 300 |  | 8.2 | a02_gci.csv, water, dP, grids A10/A05/A01, columns N_fine, N_medium, N_coarse |
| 8.2 | veTSixR | 1.77, 2.17 |  | 8.2 | a02_gci.csv, water, dP, grids A10/A05/A01, columns r21, r32 |
| 8.2 | veTSixP | 1.29 |  | 8.2 | a02_gci.csv, water, dP, grids A10/A05/A01, column p |
| 8.2 | veTSixExt | −0.127 |  | 8.2 | a02_gci.csv, water, dP, grids A10/A05/A01, column fine_minus_ext_pct |
| 8.2 | veTSixGci | 0.16 |  | 8.2 | a02_gci.csv, water, dP, grids A10/A05/A01, column GCI_fine_pct |
| 8.2 | veOrderLo | 1.98 |  | 8.2 | a02_gci.csv, the three Nu rows of the table of the mesh study, smallest p |
| 8.2 | veOrderHi | 2.18 |  | 8.2 | a02_gci.csv, the three Nu rows of the table of the mesh study, largest p |
| 8.2 | veGciLo | 0.012 |  | not printed | a02_gci.csv, the three Nu rows of the table of the mesh study, smallest GCI_fine_pct |
| 8.2 | veGciHi | 0.014 |  | not printed | a02_gci.csv, the three Nu rows of the table of the mesh study, largest GCI_fine_pct |
| 8.2 | veExtLo | 0.010 |  | 8.2 | a02_gci.csv, the three Nu rows of the table of the mesh study, smallest fine_minus_ext_pct |
| 8.2 | veExtHi | 0.011 | % | 8.2 | a02_gci.csv, the three Nu rows of the table of the mesh study, largest fine_minus_ext_pct |
| 8.2 | vePOrderLo | 0.95 |  | not printed | a02_gci.csv, the three pressure-drop rows of the table of the mesh study, smallest p |
| 8.2 | vePOrderHi | 1.29 |  | not printed | a02_gci.csv, the three pressure-drop rows of the table of the mesh study, largest p |
| 8.2 | vePExtLo | 0.13 |  | not printed | a02_gci.csv, the three pressure-drop rows of the table of the mesh study, smallest /fine_minus_ext_pct/ |
| 8.2 | vePExtHi | 0.21 |  | not printed | a02_gci.csv, the three pressure-drop rows of the table of the mesh study, largest /fine_minus_ext_pct/ |
| 8.2 | veAxCoarse | 0.18 |  | not printed | a02_grid_runs.csv, CuO, grid A01, column dNu_vs_A10_pct |
| 8.2 | veLastThree | 0.004 |  | not printed | a02_grid_runs.csv, CuO, grids A08 and A09, largest /dNu_vs_A10_pct/ |
| 8.2 | veRadCoarseW | 0.159 |  | 8.2 | a02_grid_runs.csv, grid B070 (70 cells across), column dNu_vs_A10_pct with the sign reversed, water |
| 8.2 | veRadCoarseN | 0.161 |  | not printed | a02_grid_runs.csv, grid B070 (70 cells across), column dNu_vs_A10_pct with the sign reversed, CuO |
| 8.2 | veRadFineW | 0.018 | % | 8.2 | a02_block_M.csv, water, Nu, column change_pct |
| 8.2 | veRadFineN | 0.018 |  | not printed | a02_block_M.csv, TiO2_0p6, Nu, column change_pct |
| 8.2 | veRadNlo | 70 |  | 8.2 | a02_grid_runs.csv, grid B070, column N_r |
| 8.2 | veRadNhi | 210 |  | 8.2 | a02_block_M.csv: mesh B210, 210 cells across (A02, Table A02-5) |
| 8.2 | veRadOrder | 2.8 |  | not printed | procedure of Celik et al. on the two radial steps of water (a02_grid_runs.csv grid B070; a02_block_M.csv water Nu), as a02_verification.py part 3; a02_report.txt prints 2.81 |
| 8.2 | veRadExtShort | 0.03 | % | 8.2 | the same estimate: distance of the 140-cell mesh from the extrapolated value, two decimals; a02_report.txt prints -0.0265 % |
| 8.2 | veAxExtShort | 0.01 |  | not printed | a02_gci.csv, Nu rows of the table, largest fine_minus_ext_pct, two decimals |
| 8.2 | veMeshTotal | 0.04 | % | 8.2 | axial distance (a02_gci.csv) plus radial distance (estimate above) |
| 8.2 | veWallLo | 0.014 |  | 8.2 | a02_grid_runs.csv, branch C (four runs), smallest /dNu_vs_A10_pct/ |
| 8.2 | veWallHi | 0.023 | % | 8.2 | a02_grid_runs.csv, branch C (four runs), largest /dNu_vs_A10_pct/ |
| 8.2 | veWallHalf | 0.025 |  | not printed | a02_grid_runs.csv, branch C, column t1_mm, smaller value |
| 8.2 | veWallDouble | 0.100 |  | not printed | a02_grid_runs.csv, branch C, column t1_mm, larger value |
| 8.2 | veWallBase | 0.050 |  | not printed | a02_grid_runs.csv, grid A10, column t1_mm |
| 8.2 | veRatioMove | 0.00013 | percentage point | 8.2 | a02_block_M.csv, the six ratio rows, largest /change_pct/ (percentage points) |
| 8.2 | veRatioN | 6 |  | not printed | a02_block_M.csv, number of ratio rows |
| 8.2 | veRatioBound | 0.001 | percentage point | 8.2 | a02_block_M.csv, largest /change_pct/ of the ratio rows, rounded up to the next power of ten |
| 8.2 | veMfluidLo | 0.012 |  | not printed | a02_block_M.csv, the twelve single-fluid rows, smallest change_pct |
| 8.2 | veMfluidHi | 0.030 |  | not printed | a02_block_M.csv, the twelve single-fluid rows, largest change_pct |
| 8.2 | veCellsFine | 241\,500 |  | 8.2 | mesh B210 of block M: 1150 x 210 cells (A01, Table A01-2) |
| 8.2 | veRatioHfine | 1.009621 |  | not printed | a02_block_M.csv, ratio row, h_W_m2K, column B210 |
| 8.2 | veRatioHprod | 1.009622 |  | not printed | a02_block_M.csv, ratio row, h_W_m2K, column A10 |
| 8.2 | veHiReAx | 0.001 |  | not printed | summary.json of the run on mesh A05 in the V2 folder grid_check, final Nu, against case B1_alh_water_p000_asp_Re2000 of the V2 run table |
| 8.2 | veHiReRad | 0.044 |  | not printed | summary.json of the run on mesh B210 in the V2 folder grid_check, final Nu, against case B1_alh_water_p000_asp_Re2000 of the V2 run table |
| 8.2 | veHiRe | 2000 |  | not printed | V2 run table, case B1_alh_water_p000_asp_Re2000, column Re |
| 8.2 | veFxLo | 1.2 |  | not printed | a02_verification.py, part 4: start of the stretch over which the pressure gradient is fitted |
| 8.2 | veFxHi | 1.7 |  | not printed | a02_verification.py, part 4: end of that stretch |
| 8.2 | veFpts | 319 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): axial_profiles.csv, number of wall faces between 1.2 and 1.7 m |
| 8.2 | veFdpdx | 8.50596 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): axial_profiles.csv, least-squares slope of p_centre_Pa against x_m between 1.2 and 1.7 m, sign reversed |
| 8.2 | veFrho | 999.641 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): run table, column rho_nf |
| 8.2 | veFvel | 0.0545782 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): run table, column V_mean_m_s |
| 8.2 | veFmu | 9.548 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): run table, column mu_nf x 1e4 |
| 8.2 | veFdyn | 1.488855 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): rho_nf x V_mean_m_s^2 / 2 |
| 8.2 | veFf | 0.07998 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): friction factor from the fitted gradient |
| 8.2 | veFRe | 800 |  | 8.2 | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): run table, column Re_check |
| 8.2 | veFReB | 63.99 |  | 8.2 | a02_fre.csv, reference water, Re 800, column fRe_1.2-1.7m |
| 8.2 | veFReA | 63.97 |  | 8.2 | a02_fre.csv, reference water, Re 400, column fRe_1.2-1.7m |
| 8.2 | veFDevB | 0.02 |  | not printed | a02_fre.csv, Re 800: 100 x (1 - fRe/64) |
| 8.2 | veFDevA | 0.04 |  | not printed | a02_fre.csv, Re 400: 100 x (1 - fRe/64) |
| 8.2 | veUcA | 1.9992 |  | not printed | a02_fre.csv, reference water, Re 400, column u_c/u_m at 1.45 m |
| 8.2 | veUcB | 1.9990 |  | not printed | a02_fre.csv, reference water, Re 800, column u_c/u_m at 1.45 m |
| 8.2 | veFReHi | 65.45 |  | 8.2 | a02_fre.csv, reference water, Re 2000, column fRe_1.2-1.7m |
| 8.2 | veFReMid | 64.15 |  | not printed | a02_fre.csv, reference water, Re 1200, column fRe_1.2-1.7m |
| 8.2 | veUcHi | 98.7 |  | not printed | a02_fre.csv, Re 2000, u_c/u_m at 1.45 m as a percentage of 2 |
| 8.2 | veLhB | 0.56 |  | not printed | a02_fre.csv, Re 800, column L_h_m (0.05 Re D) |
| 8.2 | veLhHi | 1.40 |  | not printed | a02_fre.csv, Re 2000, column L_h_m (0.05 Re D) |
| 8.2 | veUcCrit | 99 |  | not printed | typed: criterion of a03_water.py, line 141 (centreline velocity >= 0.99 x 2 u_mean), per cent, as waCrit of Section 8.3; a03_development.csv, set ref_inlet (V3 block S1 water), column x_uc_99pct_of_2: reached 0.32 to 1.58 m from the inlet at the five flows, inside the 1.8 m tube |
| 8.2 | veFReLong | 63.987 |  | not printed | case S1_alh_water_p000_asp_Re800 (campaign V3, block S1): f x Re_check, three decimals; equals a02_fre.csv, Re 800, column fRe_1.2-1.7m |
| 8.2 | veEnMax | 0.029 | % | 8.2 | a02_energy.csv, 413 rows, largest /imbalance_tube_pct/ (case B1_alh_Cu_p050_mB_Re2000, V2) |
| 8.2 | veEnMedian | 0.007 |  | not printed | a02_energy.csv, 413 rows, median /imbalance_tube_pct/ |
| 8.2 | veAnnMax | 0.061 | % | 8.2 | every summary.json (final, Q_hw_stream) with columns Q_W and Q_pvc_W of the run tables, as a02_verification.py part 8: largest /closure/ over the 413 runs |
| 8.2 | veAnnRigMax | 0.035 |  | not printed | every summary.json (final, Q_hw_stream) with columns Q_W and Q_pvc_W of the run tables, as a02_verification.py part 8: largest /closure/ over the 230 runs with a convective outer wall |
| 8.2 | veAnnRigN | 230 |  | not printed | run tables, rows with a convective outer wall |
| 8.2 | veAnnAdN | 183 |  | not printed | run tables, rows with an adiabatic outer wall |
| 8.2 | veEmdot | 7.7584 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), raw_fluent, mdot_nf_inlet x 1000 (the mass flow of Calculation 8.1) |
| 8.2 | veEcp | 4179.9 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, cp_nf (specific heat of water at the bulk temperature) |
| 8.2 | veETin | 295.15 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, T_in |
| 8.2 | veETout | 302.1224 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, T_out |
| 8.2 | veEdT | 6.9724 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, T_out - T_in |
| 8.2 | veEQstream | 226.110 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), mdot x cp x (T_out - T_in); equals final, Q_stream |
| 8.2 | veEQwall | 226.108 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, Q (heat through the inner wall, column Q_W of the run table) |
| 8.2 | veEdiff | 0.002 |  | not printed | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), /Q - Q_stream/ |
| 8.2 | veEimb | −0.0007 | % | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), 100 x (Q - Q_stream) / Q_stream; equals column energy_imbalance_pct of the run table |
| 8.2 | veEmdotHw | 30.052 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), raw_fluent, mdot_hw_inlet x 1000 |
| 8.2 | veEcpHw | 4182.1 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, Q_hw_stream / (mdot_hw x (T_hw_in - T_hw_out)): specific heat of the hot water at its bulk temperature |
| 8.2 | veEThIn | 328.15 | K | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, T_hw_in |
| 8.2 | veEThOut | 326.2210 | K | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, T_hw_out |
| 8.2 | veEdTh | 1.9290 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, T_hw_in - T_hw_out |
| 8.2 | veEQhw | 242.44 |  | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, Q_hw_stream |
| 8.2 | veEQloss | 16.38 | W | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, Q_pvc_W (heat through the outer wall), magnitude |
| 8.2 | veEQsum | 242.49 | W | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, Q + /Q_pvc_W/ |
| 8.2 | veEclose | −0.02 | % | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), 100 x (Q_hw_stream - Q - /Q_pvc_W/) / Q |
| 8.2 | veEQwallShort | 226.11 | W | 8.2 | summary.json of case B4_rig_water_p000_mB_Re800 (campaign V2, block B4), final, Q, two decimals |
| 8.2 | veRepDigits | 12 |  | not printed | a02_repeat.csv, the three rows 'V3 R_...', column min_sigfig |
| 8.2 | veRepQuantities | 8 |  | not printed | a02_verification.py, part 6: list QTY of the eight compared quantities |
| 8.2 | veRepSigLo | 6 |  | not printed | a02_repeat.csv, rows 'V4 R_rig_...', smallest min_sigfig |
| 8.2 | veRepSigHi | 7 |  | not printed | a02_repeat.csv, rows 'V4 R_rig_...', floor(-log10(largest max_rel)) |
| 8.2 | veRepThird | 0.0015 | % | 8.2 | a02_repeat.csv, row 'V4 R_alh_CuO_p050_asp_Re800', column max_rel x 100 |
| 8.2 | veRepWaterLo | 0.0033 |  | not printed | a02_repeat.csv, rig water at Re 1600 solved again in V4, /dh_pct/ |
| 8.2 | veRepWaterHi | 0.0044 |  | not printed | a02_repeat.csv, rig water at Re 2000 solved again in V4, /dh_pct/ |
| 8.2 | veEarlyLo | 0.01 |  | not printed | a02_repeat.csv, the three rows 'V4 C_rig_HYB...', smallest /dh_pct/ |
| 8.2 | veEarlyHi | 0.09 |  | not printed | a02_repeat.csv, the three rows 'V4 C_rig_HYB...', largest /dh_pct/ |
| 8.2 | veOutDrift | 0.001 | K | 8.2 | a02_drift.csv, 413 rows, largest out_drift_K |
| 8.2 | veOutLimit | 0.01 |  | not printed | gate G05 of every summary.json: limit '< 0.01 K' (A02, Section 4.6) |
| 8.2 | veWallDriftThird | \ensuremath{8.5\times10^{-5}} |  | not printed | a02_drift.csv, campaign V4, largest wall_drift_K |
| 8.2 | veWallLimit | \ensuremath{2\times10^{-4}} | K | 8.2 | a02_verification.py, part 7: LIM, the limit of gate G21 of campaign V4 |
| 8.2 | veDriftFirst | 30 |  | not printed | a02_drift.csv, campaign V2, rows with wall_drift_K above 2e-4 K |
| 8.2 | veDriftSecond | 47 |  | not printed | a02_drift.csv, campaign V3, rows with wall_drift_K above 2e-4 K |
| 8.2 | veDriftThird | 0 |  | not printed | a02_drift.csv, campaign V4, rows with wall_drift_K above 2e-4 K |
| 8.2 | veDriftConst | 65 |  | not printed | a02_drift.csv, rows above the limit whose basefluid is not variable (constant properties) |
| 8.2 | veIterRef | 0.017 |  | not printed | a02_drift.csv, constant-property rows above the limit, largest wall_drift_pct_of_dT |
| 8.2 | veIterRefShort | 0.02 | % | 8.2 | the same value, rounded up to two decimals |
| 8.2 | veIterProj | 0.005 | % | 8.2 | largest of: a02_repeat.csv /dh_pct/ of rig water at Re 1600 and 2000 solved again; a02_pass1_check.csv /final_minus_pass1_pct/ of the two sound V3 rows above the limit; rounded up to three decimals |
| 8.2 | vePassN | 158 |  | not printed | a02_pass1_check.csv, equal-flow rows with drift_K at or below 2e-4 K |
| 8.2 | vePassMax | 0.013 |  | not printed | a02_pass1_check.csv, those rows, largest /final_minus_pass1_pct/ |
| 8.2 | veEarlyTi | 0.07 |  | not printed | V2 run table, column dh_pct: TiO2 0.3 % set B at Re 2000 minus (mean ratio of 0.3 % to 0.6 % at Re 400 to 1600) x TiO2 0.6 % set B at Re 2000 |
| 8.2 | veEarlyTiIter | 635 |  | not printed | V2 run table, case B4_rig_TiO2_0p3_p003_mB_Re2000, column iter_converged_last |
| 8.2 | veEarlyTiRe | 2000 |  | not printed | V2 run table, case B4_rig_TiO2_0p3_p003_mB_Re2000, column Re |
| 8.2 | veEarlyTiPhi | 0.3 |  | not printed | V2 run table, case B4_rig_TiO2_0p3_p003_mB_Re2000, column phi x 100 |
| 8.2 | veCalN | 6 |  | not printed | a02_repeat.csv with a02_drift.csv: earlier runs above the limit that were solved again |
| 8.2 | veCalMax | 0.75 |  | not printed | the same six runs: largest /dh_pct/ / wall_drift_pct_of_dT |
| 8.2 | veGatesLo | 19 |  | not printed | a01_case_files.csv, column gates, smallest value (campaign V2) |
| 8.2 | veGatesHi | 21 |  | not printed | a01_case_files.csv, column gates, largest value (campaign V4) |
| 8.2 | veGatesFailed | 0 |  | not printed | a01_case_files.csv, sum of column gates_failed over 413 runs |
| 8.2 | veCcell | 59\,225 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): cell number (J - 1) x 1150 + I |
| 8.2 | veCi | 575 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): axial index I |
| 8.2 | veCj | 52 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): radial index J |
| 8.2 | veCx | 0.899 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): x_P, the axial position of the cell centre |
| 8.2 | veCrLo | 6.950 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): r_s x 1000, inner radius of the cell |
| 8.2 | veCrHi | 7.000 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): r_n x 1000, the wall |
| 8.2 | veCk | 0.6082 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): k, conductivity of the fluid in that run |
| 8.2 | veCcp | 4179.7 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): cp, specific heat of the fluid in that run |
| 8.2 | veCaE | 0.0020 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): coefficient a_E x 1e4 |
| 8.2 | veCaW | 0.0175 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): coefficient a_W x 1e4 |
| 8.2 | veCaN | 4.0061 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): coefficient a_N x 1e4 |
| 8.2 | veCaS | 1.9550 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): coefficient a_S x 1e4 |
| 8.2 | veCaP | 5.9807 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): coefficient a_P x 1e4 |
| 8.2 | veCTE | 312.3425 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_E |
| 8.2 | veCTW | 312.3222 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_W |
| 8.2 | veCTN | 312.4589 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_wall |
| 8.2 | veCTS | 312.0741 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_S |
| 8.2 | veCDn | 4.0061 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): D_n x 1e4, conductance to the wall |
| 8.2 | veCDs | 1.9550 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): D_s x 1e4, conductance to the cell below |
| 8.2 | veCDe | 0.0020 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): D_e x 1e4, conductance to each axial neighbour |
| 8.2 | veCFw | 0.0155 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): F_w x 1e4, mass flow through the west face |
| 8.2 | veCTP | 312.3327 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_P_hand |
| 8.2 | veCTfield | 312.3324 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_P_field |
| 8.2 | veCdiff | 0.28 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): (T_P_hand - T_P_field) x 1000 |
| 8.2 | veCdiffShort | 0.3 | mK | 8.2 | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): (T_P_hand - T_P_field) x 1000, one decimal |
| 8.2 | veCstep | 127 | mK | 8.2 | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): (T_wall - T_P_field) x 1000 |
| 8.2 | veCstepPct | 0.2 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): difference as a percentage of the wall-to-cell step |
| 8.2 | veCshare | 99.67 | % | 8.2 | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): 100 x (D_n + D_s) / a_P |
| 8.2 | veCRe | 800 |  | not printed | summary.json of the run ours_water_Re800_62C, final, Re |
| 8.2 | veCdTn | 0.3848 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_wall - T_S |
| 8.2 | veCdTe | 0.2685 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_E - T_S |
| 8.2 | veCdTw | 0.2481 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): T_W - T_S |
| 8.2 | veCrise | 0.2586 |  | not printed | a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): (a_N (T_wall - T_S) + a_E (T_E - T_S) + a_W (T_W - T_S)) / a_P |
| 8.2 | veSmallEffect | −0.23 | % | 8.2 | a06_bases.csv, palm ash, set B, water_Re 1200, equal volumetric flow, column dh |
| 8.2 | veTiA | +0.96 |  | not printed | a06_bases.csv, TiO2, set A, water_Re 1200, equal volumetric flow, column dh |
| 8.2 | veTiB | +1.05 |  | not printed | a06_bases.csv, TiO2, set B, water_Re 1200, equal volumetric flow, column dh |
| 8.2 | veEffectRe | 1200 |  | 8.2 | a06_bases.csv, column water_Re of the three rows above |
| 8.2 | veEffectN | 6 |  | not printed | a06_bases.csv, rows with water_Re 1200 and basis 'equal volumetric flow' (three fluids, two sets) |
| 8.2 | veSmallAbs | 0.23 |  | not printed | a06_bases.csv, the six rows above, smallest /dh/ (palm ash, set B) |
| 8.2 | veFactor | 45 |  | 8.2 | /dh/ of palm ash under set B (a06_bases.csv) / the iteration bound of the project's fluids (0.005 %), rounded down to a multiple of 5 |
| 8.2 | veHybMean | 0.004 | percentage point | 8.2 | a07_hybrid.csv, 22 rows, largest /hyb_minus_mean_h/ |
| 8.2 | veRestLimit | 0.01 |  | not printed | analysis/scripts/a02_draft_figure.py: threshold of a run 'at rest' in the mesh figure |
| 8.2 | veRestN | 5 |  | not printed | a02_grid_runs.csv, CuO, branch A, rows with wall_drift_pct_of_dT below 0.01 |
| 8.3 | waD | 0.014 |  | 8.3 | PROJECT_FACTS section 4 (14 mm bore); constant D_I of a03_water.py |
| 8.3 | waL | 1.8 | m | 8.3 | PROJECT_FACTS section 4 (1.8 m heated length); constant L of a03_water.py |
| 8.3 | waArea | 0.079168 |  | 8.3 | pi x 0.014 m x 1.8 m; gate G14 of the run report gives 0.079168135 m2 |
| 8.3 | waDo | 0.016 |  | not printed | PROJECT_FACTS section 4 (1 mm wall on a 14 mm bore); constant D_O of a03_water.py |
| 8.3 | waKcu | 385 |  | not printed | copper conductivity of the journals (material copper_sdp2); constant K_CU of a03_water.py |
| 8.3 | waXa | 0.1 | m | 8.3 | typed: station of a03_water.py, line 152 (np.interp(0.1, ...)), m |
| 8.3 | waXb | 1.7 |  | not printed | typed: station of a03_water.py, line 158 (np.interp(1.7, ...)), m |
| 8.3 | waXtc | 0.90 |  | not printed | typed: position of the rig's wall thermocouple, a03_water.py, line 159 (np.interp(0.90, ...)), m |
| 8.3 | waXlast | 0.1 |  | not printed | 1.8 m (tube length) minus the station at 1.7 m of a03_water.py, line 155, m |
| 8.3 | waCrit | 99 | % | 8.3 | typed: criterion of a03_water.py, line 141 (centreline velocity >= 0.99 x 2 u_mean), per cent |
| 8.3 | waSemOne | 5 |  | not printed | typed: CONTEXT/FINAL_REPORT_SEM1.txt, line 4187 (Semester 1 report, section 4.8.4, Step 1: acceptance within 5 per cent) |
| 8.3 | waReAnn | 800 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Re_annulus |
| 8.3 | waQ | 226.11 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Q_W (W) |
| 8.3 | waTin | 22.000 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_nf_in_K minus 273.15 |
| 8.3 | waTout | 28.972 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_nf_out_K minus 273.15 |
| 8.3 | waTw | 35.494 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_wall_i_K minus 273.15 (area-mean inner-wall temperature) |
| 8.3 | waDTb | 10.008 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, T_wall_i_K minus T_bulk_nf_K (K) |
| 8.3 | waDTin | 13.494 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, T_wall_i_K minus T_nf_in_K (K) |
| 8.3 | waDTout | 6.522 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, T_wall_i_K minus T_nf_out_K (K) |
| 8.3 | waDTlm | 9.589 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column dT_lm_K; equals (T_out - T_in)/ln[(T_w - T_in)/(T_w - T_out)] |
| 8.3 | waHb | 285.4 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column h_W_m2K (bulk-mean) |
| 8.3 | waHin | 211.7 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column h_ref_inlet_W_m2K (inlet-referenced) |
| 8.3 | waHlm | 297.8 | W/m²K | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column h_lmtd_W_m2K (log-mean) |
| 8.3 | waKw | 0.60704 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column k_nf (W/mK, water at the solved bulk temperature) |
| 8.3 | waNub | 6.58 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Nu (bulk-mean) |
| 8.3 | waNuin | 4.88 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Nu_ref_inlet (inlet-referenced) |
| 8.3 | waNulm | 6.87 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Nu_lmtd (log-mean) |
| 8.3 | waInlLo | 15.3 |  | 8.3 | a03_global.csv, set rig: 100 x (1 - Nu_inlet/Nu), smallest of the five flows (Re 2000) |
| 8.3 | waInlHi | 37.6 | % | 8.3 | a03_global.csv, set rig: 100 x (1 - Nu_inlet/Nu), largest of the five flows (Re 400) |
| 8.3 | waLmLo | 1.1 |  | 8.3 | a03_global.csv, set rig: 100 x (Nu_lm/Nu - 1), smallest of the five flows (Re 2000) |
| 8.3 | waLmHi | 15.8 | % | 8.3 | a03_global.csv, set rig: 100 x (Nu_lm/Nu - 1), largest of the five flows (Re 400) |
| 8.3 | waMdot | 7.7584 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column mdot_nf x 1000 (g/s) |
| 8.3 | waMu | 8.8073 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column mu_nf x 1e4 (viscosity at the solved bulk temperature, 1e-4 Pa s) |
| 8.3 | waCp | 4179.9 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column cp_nf (J/kgK) |
| 8.3 | waRe | 801.1 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Re_check (4 mdot / pi D mu at the solved bulk temperature) |
| 8.3 | waPr | 6.064 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Pr |
| 8.3 | waRePrDL | 37.8 |  | not printed | a03_global.csv, set rig, Re 800, column X = Re_check x Pr x D/L (the group Re Pr D/L) |
| 8.3 | waST | 6.167 |  | 8.3 | a03_global.csv, set rig, Re 800, column ST = 1.86 (Re Pr D/L)^0.33 (Eq. 19 of the reference study) |
| 8.3 | waShah | 6.55 |  | not printed | a03_global.csv, set rig, Re 800, column Shah = 1.953 (Re Pr D/L)^(1/3) (Eq. 32 of the reference study) |
| 8.3 | waHausen | 5.40 |  | not printed | a03_global.csv, set rig, Re 800, column Hausen (Eq. 33 of the reference study) |
| 8.3 | waNubLong | 6.582 |  | 8.3 | a03_global.csv, set rig, Re 800, column Nu (bulk-mean) |
| 8.3 | waSTdev | 6.7 |  | not printed | a03_correlations.csv, set rig, bulk-mean, Re 800, column vs_ST_pct |
| 8.3 | waRigSTlo | 5.2 |  | 8.3 | a03_correlations.csv, set rig, bulk-mean, column vs_ST_pct, smallest of five flows |
| 8.3 | waRigSThi | 11.0 | % | 8.3 | a03_correlations.csv, set rig, bulk-mean, column vs_ST_pct, largest of five flows (Re 400) |
| 8.3 | waRefSTlo | 0.6 |  | 8.3 | a03_correlations.csv, set ref_inlet (V3 block S1 water), bulk-mean, column vs_ST_pct, smallest of five flows |
| 8.3 | waRefSThi | 4.9 | % | 8.3 | a03_correlations.csv, set ref_inlet (V3 block S1 water), bulk-mean, column vs_ST_pct, largest of five flows (Re 400) |
| 8.3 | waRigShLo | −1.3 |  | 8.3 | a03_correlations.csv, set rig, bulk-mean, column vs_Shah_pct, smallest of five flows |
| 8.3 | waRigShHi | +4.7 | % | 8.3 | a03_correlations.csv, set rig, bulk-mean, column vs_Shah_pct, largest of five flows (Re 400) |
| 8.3 | waRigHaLo | 16.1 |  | 8.3 | a03_correlations.csv, set rig, bulk-mean, column vs_Hausen_pct, smallest of five flows (Re 400) |
| 8.3 | waRigHaHi | 23.5 | % | 8.3 | a03_correlations.csv, set rig, bulk-mean, column vs_Hausen_pct, largest of five flows |
| 8.3 | waShStLo | 6.1 |  | not printed | a03_global.csv, set ref_inlet: 100 x (Shah/ST - 1), smallest of five flows |
| 8.3 | waShStHi | 6.6 |  | not printed | a03_global.csv, set ref_inlet: 100 x (Shah/ST - 1), largest of five flows |
| 8.3 | waShHaLo | 13.5 |  | not printed | a03_global.csv, set ref_inlet: 100 x (Shah/Hausen - 1), smallest of five flows |
| 8.3 | waShHaHi | 25.1 | % | 8.3 | a03_global.csv, set ref_inlet: 100 x (Shah/Hausen - 1), largest of five flows |
| 8.3 | waStHaLo | 7.0 |  | not printed | a03_global.csv, set ref_inlet: 100 x (ST/Hausen - 1), smallest of five flows |
| 8.3 | waStHaHi | 17.4 |  | not printed | a03_global.csv, set ref_inlet: 100 x (ST/Hausen - 1), largest of five flows |
| 8.3 | waRefPr | 6.64 |  | not printed | a03_global.csv, set ref_inlet, column Pr (the same at the five flows) |
| 8.3 | waPropNuLo | 5.0 |  | not printed | a03_global.csv: set ours (V2 blocks B2, B3) against set ref_bulk (V2 block B1) at Re 400, 800, 1200, 2000: 100 x (Nu ratio - 1), smallest |
| 8.3 | waPropNuHi | 5.7 |  | not printed | a03_global.csv: set ours (V2 blocks B2, B3) against set ref_bulk (V2 block B1) at Re 400, 800, 1200, 2000: 100 x (Nu ratio - 1), largest |
| 8.3 | waPropDpLo | 9.2 |  | not printed | a03_global.csv: set ours (V2 blocks B2, B3) against set ref_bulk (V2 block B1) at Re 400, 800, 1200, 2000: 100 x (1 - dP ratio), smallest |
| 8.3 | waPropDpHi | 11.7 |  | not printed | a03_global.csv: set ours (V2 blocks B2, B3) against set ref_bulk (V2 block B1) at Re 400, 800, 1200, 2000: 100 x (1 - dP ratio), largest |
| 8.3 | waViscWall | 19 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800: 100 x (1 - mu(T_wall_i_K)/mu(T_bulk_nf_K)), mu from Eq. 7 of the reference study, as in a03_water.py |
| 8.3 | waRefRe | 800 |  | not printed | a03_global.csv, set ref_inlet, case S1_alh_water_p000_asp_Re800, column Re_check |
| 8.3 | waLhText | 0.56 |  | not printed | a03_development.csv, set ref_inlet (V3 block S1 water), Re 800, column L_h_textbook = 0.05 Re D (m) |
| 8.3 | waLhSolved | 0.64 |  | not printed | a03_development.csv, set ref_inlet (V3 block S1 water), Re 800, column x_uc_99pct_of_2 (m) |
| 8.3 | waLhCoef | 0.057 |  | 8.3 | a03_development.csv, set ref_inlet (V3 block S1 water): x_uc_99pct_of_2 / (Re D), the same to three decimals at the five flows |
| 8.3 | waLhLo | 0.32 |  | not printed | a03_development.csv, set ref_inlet (V3 block S1 water), Re 400, column x_uc_99pct_of_2 (m) |
| 8.3 | waLhHi | 1.58 |  | not printed | a03_development.csv, set ref_inlet (V3 block S1 water), Re 2000, column x_uc_99pct_of_2 (m) |
| 8.3 | waLtText | 3.72 |  | not printed | a03_development.csv, set ref_inlet (V3 block S1 water), Re 800, column L_t_textbook = 0.05 Re Pr D (m) |
| 8.3 | waRefPrLong | 6.641 |  | not printed | a03_global.csv, set ref_inlet, Re 800, column Pr |
| 8.3 | waLtOverL | 2.1 |  | not printed | a03_development.csv, set ref_inlet (V3 block S1 water), Re 800: L_t_textbook / 1.8 m |
| 8.3 | waLtLo | 1.86 |  | 8.3 | a03_development.csv, set ref_inlet (V3 block S1 water), Re 400, column L_t_textbook (m) |
| 8.3 | waLtHi | 9.3 | m | 8.3 | a03_development.csv, set ref_inlet (V3 block S1 water), Re 2000, column L_t_textbook (m) |
| 8.3 | waUcLo | 1.88 |  | not printed | a03_development.csv, set rig, column uc_over_um_exit, smallest of five flows |
| 8.3 | waUcHi | 1.89 |  | not printed | a03_development.csv, set rig, column uc_over_um_exit, largest of five flows |
| 8.3 | waXcStart | 1.2 |  | not printed | a03_development.csv, set rig, Re 800, column x_centre_T_starts (m): where the centreline has taken up 1 per cent of the local wall-to-inlet difference |
| 8.3 | waTcLow | 5.5 |  | not printed | a03_development.csv, set rig, Re 400, column T_c_exit_minus_in (K) |
| 8.3 | waTcE | 0.77 |  | not printed | a03_development.csv, set rig, Re 800, column T_c_exit_minus_in (K) |
| 8.3 | waTcHigh | 0.005 |  | not printed | a03_development.csv, set rig, Re 2000, column T_c_exit_minus_in (K) |
| 8.3 | waTwMin | 24.8 |  | not printed | a03_development.csv, set rig, Re 800, column T_wall_min_C |
| 8.3 | waTwMax | 46.2 |  | not printed | a03_development.csv, set rig, Re 800, column T_wall_max_C |
| 8.3 | waTwSpanE | 21 | K | 8.3 | a03_development.csv, set rig, Re 800: T_wall_max_C minus T_wall_min_C (K) |
| 8.3 | waTwLast | 4.9 |  | not printed | a03_development.csv, set rig, Re 800: T_wall_max_C minus T_wall_1p7m_C (K over the last 0.1 m) |
| 8.3 | waQwIn | 3224 |  | not printed | a03_development.csv, set rig, Re 800, column q_0p1m (W/m2) |
| 8.3 | waQwMin | 2535 |  | not printed | a03_development.csv, set rig, Re 800, column q_min (W/m2) |
| 8.3 | waQwOut | 3385 |  | not printed | a03_development.csv, set rig, Re 800, column q_1p7m (W/m2) |
| 8.3 | waNuxIn | 11.6 |  | 8.3 | a03_development.csv, set rig, Re 800, column Nu_local_0p1m |
| 8.3 | waNuxMin | 5.42 |  | 8.3 | a03_development.csv, set rig, Re 800, column Nu_local_min |
| 8.3 | waNuxMinX | 1.37 | m | 8.3 | a03_development.csv, set rig, Re 800, column x_Nu_min (m) |
| 8.3 | waNuxExit | 8.32 |  | not printed | a03_development.csv, set rig, Re 800, column Nu_local_exit (at 1.79 m) |
| 8.3 | waNuxMinLo | 4.65 |  | 8.3 | a03_development.csv, set rig, column Nu_local_min, smallest of five flows (Re 400) |
| 8.3 | waNuxMinHi | 7.14 |  | 8.3 | a03_development.csv, set rig, column Nu_local_min, largest of five flows (Re 2000) |
| 8.3 | waQwMid | 2541.1 |  | not printed | a03_development.csv, set rig, Re 800, column q_0p9m (W/m2) |
| 8.3 | waTwMid | 35.700 |  | not printed | a03_development.csv, set rig, Re 800, column T_id_0p90m_C |
| 8.3 | waTbMid | 25.480 |  | not printed | a03_development.csv, set rig, Re 800, column T_bulk_0p90m_C |
| 8.3 | waHxMid | 248.6 |  | not printed | a03_development.csv, set rig, Re 800: q_0p9m / (T_id_0p90m_C - T_bulk_0p90m_C) |
| 8.3 | waNuxMid | 5.73 |  | 8.3 | a03_development.csv, set rig, Re 800, column Nu_local_0p9m |
| 8.3 | waTbHot | 54.035 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_bulk_hw_K minus 273.15 |
| 8.3 | waTwo | 35.501 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_wall_o_K minus 273.15 (area-mean outer surface of the copper) |
| 8.3 | waDTcu | 6.9 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, (T_wall_o_K minus T_wall_i_K) x 1000 (mK) |
| 8.3 | waRi | 0.04426 |  | not printed | a03_resistance.csv, set rig, Re 800, column R_tube_K_per_W |
| 8.3 | waRo | 0.08197 |  | not printed | a03_resistance.csv, set rig, Re 800, column R_annulus |
| 8.3 | waRw | 3.07 |  | not printed | a03_resistance.csv, set rig, Re 800, column R_wall_formula x 1e5 = ln(Do/Di)/(2 pi k L) |
| 8.3 | waRtot | 0.12626 |  | not printed | a03_resistance.csv, set rig, Re 800: R_tube_K_per_W + R_wall + R_annulus |
| 8.3 | waShare | 35.1 | % | 8.3 | a03_resistance.csv, set rig, Re 800, column share_tube_pct |
| 8.3 | waShareAnn | 64.9 |  | not printed | a03_resistance.csv, set rig, Re 800, column share_annulus_pct |
| 8.3 | waShareLo | 28 |  | not printed | a03_resistance.csv, set rig, column share_tube_pct, smallest of five flows (Re 2000) |
| 8.3 | waShareHi | 41 |  | not printed | a03_resistance.csv, set rig, column share_tube_pct, largest of five flows (Re 400) |
| 8.3 | waShareCu | 0.02 |  | not printed | a03_resistance.csv, set rig, Re 800, column share_wall_pct |
| 8.3 | waUgainLo | 0.28 |  | 8.3 | a03_resistance.csv, set rig: share_tube_pct / 100, smallest (rise of the overall conductance per 1 per cent of h) |
| 8.3 | waUgainHi | 0.41 | % | 8.3 | a03_resistance.csv, set rig: share_tube_pct / 100, largest |
| 8.3 | waTabReA | 400 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re400, column Re (nominal) |
| 8.3 | waTabFlowA | 0.219 |  | 8.3 | a03_global.csv, set rig, Re 400, column flow_L_min_at_22C |
| 8.3 | waTabToutA | 34.64 |  | 8.3 | a03_global.csv, set rig, Re 400, column T_out_C |
| 8.3 | waTabTwA | 38.79 |  | not printed | a03_global.csv, set rig, Re 400, column T_wall_C |
| 8.3 | waTabQA | 192.9 |  | 8.3 | a03_global.csv, set rig, Re 400, column Q |
| 8.3 | waTabDpA | 5.52 |  | 8.3 | a03_global.csv, set rig, Re 400, column dP |
| 8.3 | waTabHA | 232.7 |  | 8.3 | a03_global.csv, set rig, Re 400, column h |
| 8.3 | waTabNuA | 5.33 |  | 8.3 | a03_global.csv, set rig, Re 400, column Nu |
| 8.3 | waTabNuInA | 3.32 |  | not printed | a03_global.csv, set rig, Re 400, column Nu_inlet |
| 8.3 | waTabNuLmA | 6.17 |  | not printed | a03_global.csv, set rig, Re 400, column Nu_lm |
| 8.3 | waTabRePrDLA | 17.6 |  | not printed | a03_global.csv, set rig, Re 400, column X |
| 8.3 | waTabSTA | 4.80 |  | not printed | a03_global.csv, set rig, Re 400, column ST |
| 8.3 | waTabDevA | +11.0 |  | not printed | a03_correlations.csv, set rig, bulk-mean, Re 400, column vs_ST_pct |
| 8.3 | waTabShareA | 40.5 |  | 8.3 | a03_resistance.csv, set rig, Re 400, column share_tube_pct |
| 8.3 | waTabReB | 800 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column Re (nominal) |
| 8.3 | waTabFlowB | 0.466 |  | 8.3 | a03_global.csv, set rig, Re 800, column flow_L_min_at_22C |
| 8.3 | waTabToutB | 28.97 |  | 8.3 | a03_global.csv, set rig, Re 800, column T_out_C |
| 8.3 | waTabTwB | 35.49 |  | not printed | a03_global.csv, set rig, Re 800, column T_wall_C |
| 8.3 | waTabQB | 226.1 |  | 8.3 | a03_global.csv, set rig, Re 800, column Q |
| 8.3 | waTabDpB | 13.30 |  | 8.3 | a03_global.csv, set rig, Re 800, column dP |
| 8.3 | waTabHB | 285.4 |  | 8.3 | a03_global.csv, set rig, Re 800, column h |
| 8.3 | waTabNuB | 6.58 |  | 8.3 | a03_global.csv, set rig, Re 800, column Nu |
| 8.3 | waTabNuInB | 4.88 |  | not printed | a03_global.csv, set rig, Re 800, column Nu_inlet |
| 8.3 | waTabNuLmB | 6.87 |  | not printed | a03_global.csv, set rig, Re 800, column Nu_lm |
| 8.3 | waTabRePrDLB | 37.8 |  | not printed | a03_global.csv, set rig, Re 800, column X |
| 8.3 | waTabSTB | 6.17 |  | not printed | a03_global.csv, set rig, Re 800, column ST |
| 8.3 | waTabDevB | +6.7 |  | not printed | a03_correlations.csv, set rig, bulk-mean, Re 800, column vs_ST_pct |
| 8.3 | waTabShareB | 35.1 |  | 8.3 | a03_resistance.csv, set rig, Re 800, column share_tube_pct |
| 8.3 | waTabReC | 1200 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re1200, column Re (nominal) |
| 8.3 | waTabFlowC | 0.715 |  | 8.3 | a03_global.csv, set rig, Re 1200, column flow_L_min_at_22C |
| 8.3 | waTabToutC | 26.86 |  | 8.3 | a03_global.csv, set rig, Re 1200, column T_out_C |
| 8.3 | waTabTwC | 33.87 |  | not printed | a03_global.csv, set rig, Re 1200, column T_wall_C |
| 8.3 | waTabQC | 242.2 |  | 8.3 | a03_global.csv, set rig, Re 1200, column Q |
| 8.3 | waTabDpC | 22.21 |  | 8.3 | a03_global.csv, set rig, Re 1200, column dP |
| 8.3 | waTabHC | 324.2 |  | 8.3 | a03_global.csv, set rig, Re 1200, column h |
| 8.3 | waTabNuC | 7.50 |  | 8.3 | a03_global.csv, set rig, Re 1200, column Nu |
| 8.3 | waTabNuInC | 5.96 |  | not printed | a03_global.csv, set rig, Re 1200, column Nu_inlet |
| 8.3 | waTabNuLmC | 7.67 |  | not printed | a03_global.csv, set rig, Re 1200, column Nu_lm |
| 8.3 | waTabRePrDLC | 58.2 |  | not printed | a03_global.csv, set rig, Re 1200, column X |
| 8.3 | waTabSTC | 7.11 |  | not printed | a03_global.csv, set rig, Re 1200, column ST |
| 8.3 | waTabDevC | +5.5 |  | not printed | a03_correlations.csv, set rig, bulk-mean, Re 1200, column vs_ST_pct |
| 8.3 | waTabShareC | 31.9 |  | 8.3 | a03_resistance.csv, set rig, Re 1200, column share_tube_pct |
| 8.3 | waTabReD | 1600 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re1600, column Re (nominal) |
| 8.3 | waTabFlowD | 0.965 |  | 8.3 | a03_global.csv, set rig, Re 1600, column flow_L_min_at_22C |
| 8.3 | waTabToutD | 25.75 |  | 8.3 | a03_global.csv, set rig, Re 1600, column T_out_C |
| 8.3 | waTabTwD | 32.82 |  | not printed | a03_global.csv, set rig, Re 1600, column T_wall_C |
| 8.3 | waTabQD | 252.4 |  | 8.3 | a03_global.csv, set rig, Re 1600, column Q |
| 8.3 | waTabDpD | 32.10 |  | 8.3 | a03_global.csv, set rig, Re 1600, column dP |
| 8.3 | waTabHD | 356.6 |  | 8.3 | a03_global.csv, set rig, Re 1600, column h |
| 8.3 | waTabNuD | 8.26 |  | 8.3 | a03_global.csv, set rig, Re 1600, column Nu |
| 8.3 | waTabNuInD | 6.83 |  | not printed | a03_global.csv, set rig, Re 1600, column Nu_inlet |
| 8.3 | waTabNuLmD | 8.39 |  | not printed | a03_global.csv, set rig, Re 1600, column Nu_lm |
| 8.3 | waTabRePrDLD | 78.7 |  | not printed | a03_global.csv, set rig, Re 1600, column X |
| 8.3 | waTabSTD | 7.86 |  | not printed | a03_global.csv, set rig, Re 1600, column ST |
| 8.3 | waTabDevD | +5.2 |  | not printed | a03_correlations.csv, set rig, bulk-mean, Re 1600, column vs_ST_pct |
| 8.3 | waTabShareD | 29.7 |  | 8.3 | a03_resistance.csv, set rig, Re 1600, column share_tube_pct |
| 8.3 | waTabReE | 2000 |  | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re2000, column Re (nominal) |
| 8.3 | waTabFlowE | 1.216 |  | 8.3 | a03_global.csv, set rig, Re 2000, column flow_L_min_at_22C |
| 8.3 | waTabToutE | 25.07 |  | 8.3 | a03_global.csv, set rig, Re 2000, column T_out_C |
| 8.3 | waTabTwE | 32.06 |  | not printed | a03_global.csv, set rig, Re 2000, column T_wall_C |
| 8.3 | waTabQE | 259.8 |  | 8.3 | a03_global.csv, set rig, Re 2000, column Q |
| 8.3 | waTabDpE | 42.90 |  | 8.3 | a03_global.csv, set rig, Re 2000, column dP |
| 8.3 | waTabHE | 385.1 |  | 8.3 | a03_global.csv, set rig, Re 2000, column h |
| 8.3 | waTabNuE | 8.93 |  | 8.3 | a03_global.csv, set rig, Re 2000, column Nu |
| 8.3 | waTabNuInE | 7.57 |  | not printed | a03_global.csv, set rig, Re 2000, column Nu_inlet |
| 8.3 | waTabNuLmE | 9.03 |  | not printed | a03_global.csv, set rig, Re 2000, column Nu_lm |
| 8.3 | waTabRePrDLE | 99.2 |  | not printed | a03_global.csv, set rig, Re 2000, column X |
| 8.3 | waTabSTE | 8.48 |  | not printed | a03_global.csv, set rig, Re 2000, column ST |
| 8.3 | waTabDevE | +5.3 |  | not printed | a03_correlations.csv, set rig, bulk-mean, Re 2000, column vs_ST_pct |
| 8.3 | waTabShareE | 28.1 |  | 8.3 | a03_resistance.csv, set rig, Re 2000, column share_tube_pct |
| 8.3 | waHlo | 233 |  | not printed | a03_global.csv, set rig, Re 400, column h |
| 8.3 | waHhi | 385 |  | not printed | a03_global.csv, set rig, Re 2000, column h |
| 8.3 | waNuLo | 5.33 |  | not printed | a03_global.csv, set rig, Re 400, column Nu |
| 8.3 | waNuHi | 8.93 |  | not printed | a03_global.csv, set rig, Re 2000, column Nu |
| 8.3 | waQlo | 193 |  | not printed | a03_global.csv, set rig, Re 400, column Q |
| 8.3 | waQhi | 260 |  | not printed | a03_global.csv, set rig, Re 2000, column Q |
| 8.3 | waHrise | 65 |  | not printed | a03_global.csv, set rig: 100 x (h at Re 2000 / h at Re 400 - 1) |
| 8.3 | waQrise | 35 |  | not printed | a03_global.csv, set rig: 100 x (Q at Re 2000 / Q at Re 400 - 1) |
| 8.3 | waRiseLo | 3.1 |  | not printed | a03_global.csv, set rig, Re 2000, column dT_c (K) |
| 8.3 | waRiseHi | 12.6 |  | not printed | a03_global.csv, set rig, Re 400, column dT_c (K) |
| 8.3 | waTcLo | 1.0 |  | not printed | a09_water.csv: 100 x (1 - h_tc/h_area), smallest of five flows (Re 2000) |
| 8.3 | waTcHi | 3.3 |  | not printed | a09_water.csv: 100 x (1 - h_tc/h_area), largest of five flows (Re 400) |
| 8.3 | waRefNuLo | 5.30 |  | not printed | a03_global.csv, set ref_inlet (V3 block S1 water), Re 400, column Nu |
| 8.3 | waRefNuHi | 8.68 |  | not printed | a03_global.csv, set ref_inlet (V3 block S1 water), Re 2000, column Nu |
| 8.3 | waStretchAll | 10 |  | not printed | layout of fig8_fields: (32.5 mm per 39 mm of radius) / (150 mm per 1800 mm of length) |
| 8.3 | waStretchTube | 30 |  | not printed | layout of fig8_fields: (20 mm per 8 mm of radius) / (150 mm per 1800 mm of length) |
| 8.3 | waRepSig | 6 |  | not printed | a02_repeat.csv, row V4 R_rig_water_p000_mB_Re800 against V2 B4_rig_water_p000_mB_Re800, column min_sigfig |
| 8.3 | waThot | 55 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_hw_in_K minus 273.15 |
| 8.3 | waThotOut | 53.07 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_hw_out_K minus 273.15 |
| 8.3 | waTinShort | 22 | °C | 8.3 | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_nf_in_K minus 273.15 |
| 8.3 | waToutShort | 28.97 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, column T_nf_out_K minus 273.15 |
| 8.3 | waDTbShort | 10.0 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, T_wall_i_K minus T_bulk_nf_K (K) |
| 8.3 | waDTannShort | 18.5 |  | not printed | V2 ALL_RESULTS.csv, case B4_rig_water_p000_mB_Re800, T_bulk_hw_K minus T_wall_o_K (K) |
| 8.3 | waUm | 50.4 |  | not printed | a03_global.csv, set rig, Re 800, column V_mean x 1000 (mm/s); printed in panel (c) of fig8_fields |
| 8.4 | rsRuns | 30 |  | 8.4 | V3 ALL_RESULTS.csv, number of rows of block S1 |
| 8.4 | rsTin | 295.15 | K | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column T_nf_in_K |
| 8.4 | rsThot | 335.15 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column T_hw_in_K |
| 8.4 | rsPhi | 0.05 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column phi |
| 8.4 | rsOneMinusPhi | 0.95 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, 1 - phi |
| 8.4 | rsDpNm | 40 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column dp_nm |
| 8.4 | rsTc | 22 | °C | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, T_nf_in_K - 273.15: the temperature in deg C at which we evaluated Eqs. 11 and 12 of the reference study (as a04_reproduction.py, T_C = 22.0) |
| 8.4 | rsCells | 161\,000 |  | 8.4 | GRID_RESULTS.csv, branch A, finest grid, column cells (= 1150 x 140) |
| 8.4 | rsRhoW | 999.641 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column rho_nf (= the reference study's Table 2 (p. 4)) |
| 8.4 | rsKW | 0.6011 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column k_nf (= the reference study's Table 2 (p. 4)) |
| 8.4 | rsCpW | 4181.0 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column cp_nf (= the reference study's Table 2 (p. 4)) |
| 8.4 | rsMuW | 9.5478\times10^{-4} |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column mu_nf (= the reference study's Table 2 (p. 4)) |
| 8.4 | rsRhoP | 8978 |  | 8.4 | a04_properties.csv, Cu, column rho_p (the reference study's Table 2 (p. 4), typed in a04_reproduction.py) |
| 8.4 | rsKP | 387.6 |  | not printed | a04_properties.csv, Cu, column k_p (the reference study's Table 2 (p. 4), typed in a04_reproduction.py) |
| 8.4 | rsCpP | 381 |  | 8.4 | a04_properties.csv, Cu, column cp_p (the reference study's Table 2 (p. 4), typed in a04_reproduction.py) |
| 8.4 | rsRhoNf | 1398.56 |  | 8.4 | a04_properties.csv, Cu, column rho_nf (its Eq. 9); equals the run's rho_nf |
| 8.4 | rsRhoR | 1.3991 |  | 8.4 | a04_properties.csv, Cu, column rho_ratio |
| 8.4 | rsAlphaP | 1.133\times10^{-4} |  | not printed | k_p / (rho_p cp_p) from a04_properties.csv, Cu |
| 8.4 | rsAlphaW | 1.438\times10^{-7} |  | not printed | k / (rho cp) of water, V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000 |
| 8.4 | rsAlphaR | 787.9 |  | not printed | ratio of the two diffusivities above |
| 8.4 | rsKFacPhi | 1.06913 |  | not printed | (1 + phi)^1.37, phi = 0.05 |
| 8.4 | rsKFacT | 1.07885 |  | not printed | (1 + T/70)^0.2777, T = 22 deg C |
| 8.4 | rsKFacD | 0.99209 |  | not printed | (1 + d_p/150)^-0.0336, d_p = 40 nm |
| 8.4 | rsKFacA | 1.12282 |  | not printed | (alpha_p/alpha_bf)^0.01737 |
| 8.4 | rsKR | 1.1484 |  | 8.4 | a04_properties.csv, Cu, column k_ratio (its Eq. 11) |
| 8.4 | rsKNf | 0.6903 |  | 8.4 | a04_properties.csv, Cu, column k_nf; equals the run's k_nf |
| 8.4 | rsMuFacPhi | 1.73556 |  | not printed | (1 + phi)^11.3, phi = 0.05 |
| 8.4 | rsMuFacT | 0.98967 |  | not printed | (1 + T/70)^-0.038, T = 22 deg C |
| 8.4 | rsMuFacD | 0.98719 |  | not printed | (1 + d_p/170)^-0.061, d_p = 40 nm |
| 8.4 | rsMuR | 1.6956 |  | 8.4 | a04_properties.csv, column mu_ratio (its Eq. 12; the same for all five fluids) |
| 8.4 | rsMuNf | 1.6189\times10^{-3} |  | not printed | a04_properties.csv, column mu_nf; equals the run's mu_nf |
| 8.4 | rsPropChk | 4\times10^{-7} |  | 8.4 | a04_properties.csv, largest /chk_*/ over the five fluids: hand value against the value in the run table |
| 8.4 | rsArea | 0.079168 |  | 8.4 | pi D L with D = 0.014 m, L = 1.8 m (A of its Eq. 13) |
| 8.4 | rsQ | 330.59 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column Q_W |
| 8.4 | rsTw | 306.266 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column T_wall_i_K |
| 8.4 | rsTout | 298.286 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column T_nf_out_K |
| 8.4 | rsTb | 296.718 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column T_bulk_nf_K |
| 8.4 | rsDT | 9.548 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column dT_wall_bulk_K |
| 8.4 | rsH | 437.3 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column h_W_m2K |
| 8.4 | rsHW | 372.5 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column h_W_m2K |
| 8.4 | rsNuCu | 8.8696 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column Nu |
| 8.4 | rsNuW | 8.6758 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column Nu |
| 8.4 | rsImbHW | 0.06 | % | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column energy_imbalance_hw_pct (heat given up by the hot water against the wall heat) |
| 8.4 | rsNuCuTwo | 8.87 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column Nu, to two decimals (the hand value of the worked calculation) |
| 8.4 | rsPubCu | 2.52 | % | 8.4 | a04_enhancements.csv, Re 2000, Cu, column published (Alhulaifi 2025, Section 4.1, p. 5; typed in a04_reproduction.py) |
| 8.4 | rsOurCu | 2.23 | % | 8.4 | a04_enhancements.csv, Re 2000, Cu, column S1_dNu |
| 8.4 | rsDiffCu | 0.29 | percentage point | 8.4 | a04_enhancements.csv, Re 2000, Cu, /S1_dNu - published/ |
| 8.4 | rsPubCuO | 6.84 |  | 8.4 | a04_enhancements.csv, Re 2000, CuO, column published (Alhulaifi 2025, Section 4.1, p. 5; typed in a04_reproduction.py) |
| 8.4 | rsOurCuO | 6.75 |  | 8.4 | a04_enhancements.csv, Re 2000, CuO, column S1_dNu |
| 8.4 | rsDiffCuO | 0.09 |  | not printed | a04_enhancements.csv, Re 2000, CuO, /S1_dNu - published/ |
| 8.4 | rsPubAl | 10.55 |  | 8.4 | a04_enhancements.csv, Re 2000, Al2O3, column published (Alhulaifi 2025, Section 4.1, p. 5; typed in a04_reproduction.py) |
| 8.4 | rsOurAl | 10.23 |  | 8.4 | a04_enhancements.csv, Re 2000, Al2O3, column S1_dNu |
| 8.4 | rsDiffAl | 0.32 |  | not printed | a04_enhancements.csv, Re 2000, Al2O3, /S1_dNu - published/ |
| 8.4 | rsPubSi | 13.79 |  | 8.4 | a04_enhancements.csv, Re 2000, SiO2, column published (Alhulaifi 2025, Section 4.1, p. 5; typed in a04_reproduction.py) |
| 8.4 | rsOurSi | 13.50 |  | 8.4 | a04_enhancements.csv, Re 2000, SiO2, column S1_dNu |
| 8.4 | rsDiffSi | 0.29 |  | not printed | a04_enhancements.csv, Re 2000, SiO2, /S1_dNu - published/ |
| 8.4 | rsPubFA | 17.16 | % | 8.4 | a04_enhancements.csv, Re 2000, FlyAsh, column published (Alhulaifi 2025, Section 4.1, p. 5; typed in a04_reproduction.py) |
| 8.4 | rsOurFA | 16.85 | % | 8.4 | a04_enhancements.csv, Re 2000, FlyAsh, column S1_dNu |
| 8.4 | rsDiffFA | 0.31 |  | not printed | a04_enhancements.csv, Re 2000, FlyAsh, /S1_dNu - published/ |
| 8.4 | rsGapMax | 0.32 | percentage point | 8.4 | a04_enhancements.csv, Re 2000, max /S1_dNu - published/ |
| 8.4 | rsGapMin | 0.09 | percentage point | 8.4 | a04_enhancements.csv, Re 2000, min /S1_dNu - published/ |
| 8.4 | rsSpreadPub | 14.64 | percentage point | 8.4 | a04_enhancements.csv, Re 2000, published: fly ash minus Cu |
| 8.4 | rsSpreadOurs | 14.62 | percentage point | 8.4 | a04_enhancements.csv, Re 2000, S1_dNu: fly ash minus Cu |
| 8.4 | rsSpreadVol | 3.80 |  | not printed | a04_enhancements.csv, Re 2000, S2_dNu: largest minus smallest of the five |
| 8.4 | rsGridPub | 0.141 | % | 8.4 | GRID_RESULTS.csv, branch A, column his_Nu (its Table 1, p. 3): fall from grid 1 to grid 10 |
| 8.4 | rsGridOurs | 0.145 |  | not printed | GRID_RESULTS.csv, branch A (CuO 5 %, Re 800), column Nu_ref_inlet: fall from grid 1 to grid 10 |
| 8.4 | rsGridOursBulk | 0.182 | % | 8.4 | GRID_RESULTS.csv, branch A (CuO 5 %, Re 800), column Nu (bulk-mean): fall from grid 1 to grid 10 |
| 8.4 | rsRiseLo | 63.0 |  | 8.4 | a04_enhancements.csv, S1_Nu and water_Nu: Nu(Re 2000)/Nu(Re 400) - 1, smallest of six fluids (Cu) |
| 8.4 | rsRiseHi | 67.8 | % | 8.4 | a04_enhancements.csv, the same, largest of six fluids (fly ash) |
| 8.4 | rsRiseW | 63.7 |  | not printed | a04_enhancements.csv, water_Nu: Nu(Re 2000)/Nu(Re 400) - 1 |
| 8.4 | rsRisePub | 65 | % | 8.4 | typed: Alhulaifi (2025), Section 4.3, p. 8: 'by up to 65 %' |
| 8.4 | rsDpCu | 102.97 |  | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column dP_Pa |
| 8.4 | rsDpW | 50.11 | Pa | 8.4 | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column dP_Pa |
| 8.4 | rsDpRatio | 2.055 |  | 8.4 | a04_dp.csv, Re 2000, Cu, column dP_ratio |
| 8.4 | rsDpCuPct | 105.5 | % | 8.4 | a04_dp.csv, Re 2000, Cu, column S1_ddP |
| 8.4 | rsDpFA | 147.0 | Pa | 8.4 | a04_dp.csv, Re 2000, FlyAsh, column S1_dP |
| 8.4 | rsDpCuPub | 105 | % | 8.4 | typed: Alhulaifi (2025), Section 4.2, p. 7: 'about 105 %' |
| 8.4 | rsDpFAPub | 150 | Pa | 8.4 | typed: Alhulaifi (2025), Section 4.2, p. 7: 'reaches 150 Pa' |
| 8.4 | rsVelCu | 0.16537 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column V_mean_m_s |
| 8.4 | rsVelW | 0.13645 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column V_mean_m_s |
| 8.4 | rsVelRatio | 1.212 |  | 8.4 | a04_dp.csv, Re 2000, Cu, column S1_V |
| 8.4 | rsDpScale | 2.055 |  | 8.4 | a04_dp.csv, Re 2000, Cu, column mu_r2_over_rho_r |
| 8.4 | rsMdot | 0.03560 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column mdot_nf (= Re pi D mu / 4, its Eq. 4) |
| 8.4 | rsCpRun | 2961.3 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column cp_nf |
| 8.4 | rsAtube | 1.539\times10^{-4} |  | not printed | pi D^2 / 4 with D = 0.014 m |
| 8.4 | rsAreaShort | 0.07917 |  | not printed | pi D L with D = 0.014 m, L = 1.8 m |
| 8.4 | rsLam | 14.0 |  | 8.4 | a04_eq31.csv, block S1, Cu, Re 2000, column Lambda (evaluated as defined in its Eq. 29) |
| 8.4 | rsNuCorr | 8.810 |  | 8.4 | a04_eq31.csv, block S1, Cu, Re 2000, column Nu_eq31 (its Eq. 31) |
| 8.4 | rsNuCuShort | 8.870 |  | 8.4 | a04_eq31.csv, block S1, Cu, Re 2000, column Nu_cfd |
| 8.4 | rsCorrDevAbs | 0.7 | % | 8.4 | a04_eq31.csv, block S1, Cu, Re 2000, column cfd_vs_eq31_pct (positive: the solved value is above the correlation) |
| 8.4 | rsCorrDev | +0.7 |  | not printed | a04_eq31.csv, block S1, Cu, Re 2000, column cfd_vs_eq31_pct |
| 8.4 | rsEqLo | −2.1 |  | 8.4 | a04_eq31.csv, block S1, min cfd_vs_eq31_pct |
| 8.4 | rsEqHi | +1.5 | % | 8.4 | a04_eq31.csv, block S1, max cfd_vs_eq31_pct |
| 8.4 | rsEqRms | 1.04 | % | 8.4 | a04_eq31.csv, block S1, root mean square of cfd_vs_eq31_pct |
| 8.4 | rsLamLo | 0.51 |  | 8.4 | a04_eq31.csv, block S1, smallest value of column Lambda (water, Re 400) |
| 8.4 | rsLamHi | 33.4 |  | 8.4 | a04_eq31.csv, block S1, largest value of column Lambda (fly ash, Re 2000) |
| 8.4 | rsRsqPub | 99 | % | 8.4 | typed: Alhulaifi (2025), Section 4.4, pp. 9-10: 'the value of the R-squared exceeds 99 %' |
| 8.4 | rsFitC | 5.8238 |  | 8.4 | a04_eq31.csv, block S1: least-squares line of ln Nu_cfd on ln of column Lambda (as a04_reproduction.py, part 6; a04_report.txt), coefficient |
| 8.4 | rsFitN | 0.1551 |  | 8.4 | a04_eq31.csv, block S1: least-squares line of ln Nu_cfd on ln of column Lambda (as a04_reproduction.py, part 6; a04_report.txt), exponent |
| 8.4 | rsFitR | 0.998 |  | not printed | a04_eq31.csv, block S1: least-squares line of ln Nu_cfd on ln of column Lambda (as a04_reproduction.py, part 6; a04_report.txt), R squared |
| 8.4 | rsFitRPct | 99.8 | % | 8.4 | a04_eq31.csv, block S1: least-squares line of ln Nu_cfd on ln of column Lambda (as a04_reproduction.py, part 6; a04_report.txt), R squared in per cent |
| 8.4 | rsTavSiPub | 18.4 |  | 8.4 | a10_tavousi.csv, SiO2, Re 1200, column printed_dNu (Tavousi 2024, printed p. 119) |
| 8.4 | rsTavCuPub | 9.8 | % | 8.4 | a10_tavousi.csv, CuO, Re 1200, column printed_dNu (Tavousi 2024, printed p. 119) |
| 8.4 | rsTavPrSi | 1.74 |  | 8.4 | a10_tavousi.csv, SiO2, column Pr_r |
| 8.4 | rsLawPrLo | 1.05 |  | 8.4 | a05_pr_exponent.csv, smallest of Pr_S1 and Pr_S2 over Pr of water (V3, S1 water Re 2000) |
| 8.4 | rsLawPrHi | 1.62 |  | 8.4 | a05_pr_exponent.csv, largest of Pr_S1 and Pr_S2 over Pr of water |
| 8.4 | rsTavSi | 19.1 |  | 8.4 | a10_tavousi.csv, SiO2, Re 1200, column dNu_fitted_law |
| 8.4 | rsTavCu | 10.4 | % | 8.4 | a10_tavousi.csv, CuO, Re 1200, column dNu_fitted_law |
| 8.4 | rsCpMass | 2961.3 |  | 8.4 | a04_properties.csv, Cu, column cp_mass; equals cp_nf of the S1 run |
| 8.4 | rsCpVol | 3991.0 |  | 8.4 | a04_properties.csv, Cu, column cp_vol; equals cp_nf of case S2_alh_Cu_p050_asp_Re2000 |
| 8.4 | rsCpMassR | 0.708 |  | 8.4 | a04_properties.csv, Cu, column cp_mass_ratio |
| 8.4 | rsCpVolR | 0.955 |  | 8.4 | a04_properties.csv, Cu, column cp_vol_ratio |
| 8.4 | rsRunsTwo | 25 |  | 8.4 | V3 ALL_RESULTS.csv, number of rows of block S2 (the five fluids at five Re; water is shared with S1) |
| 8.5 | prPrW | 6.641 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column Pr |
| 8.5 | prPrMass | 6.945 |  | not printed | a05_pr_exponent.csv, Re 2000, Cu, column Pr_S1 (case S1_alh_Cu_p050_asp_Re2000) |
| 8.5 | prPrVol | 9.360 |  | not printed | a05_pr_exponent.csv, Re 2000, Cu, column Pr_S2 (case S2_alh_Cu_p050_asp_Re2000) |
| 8.5 | prNuMass | 8.8696 |  | 8.5 | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column Nu |
| 8.5 | prNuVol | 9.7547 |  | not printed | V3 ALL_RESULTS.csv, case S2_alh_Cu_p050_asp_Re2000, column Nu |
| 8.5 | prNuRatio | 1.0998 |  | not printed | ratio of the two Nusselt numbers above |
| 8.5 | prPrRatio | 1.3477 |  | not printed | ratio of the two Prandtl numbers above |
| 8.5 | prLnNu | 0.0951 |  | not printed | natural logarithm of the ratio of the two Nusselt numbers |
| 8.5 | prLnPr | 0.2984 |  | not printed | natural logarithm of the ratio of the two Prandtl numbers |
| 8.5 | prNCu | 0.319 |  | 8.5 | a05_pr_exponent.csv, Re 2000, Cu, column n |
| 8.5 | prMuNf | 1.6189\times10^{-3} |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column mu_nf |
| 8.5 | prKNf | 0.6903 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column k_nf |
| 8.5 | prCpMass | 2961.3 |  | not printed | V3 ALL_RESULTS.csv, case S1_alh_Cu_p050_asp_Re2000, column cp_nf |
| 8.5 | prCpVol | 3991.0 |  | not printed | V3 ALL_RESULTS.csv, case S2_alh_Cu_p050_asp_Re2000, column cp_nf |
| 8.5 | prNMeanFour | 0.267 |  | not printed | a05_pr_exponent.csv, Re 400, mean of column n over Cu, CuO, Al2O3, SiO2 |
| 8.5 | prNMeanEight | 0.296 |  | not printed | a05_pr_exponent.csv, Re 800, mean of column n over Cu, CuO, Al2O3, SiO2 |
| 8.5 | prNMeanTwelve | 0.310 |  | not printed | a05_pr_exponent.csv, Re 1200, mean of column n over Cu, CuO, Al2O3, SiO2 |
| 8.5 | prNMeanSixteen | 0.317 |  | not printed | a05_pr_exponent.csv, Re 1600, mean of column n over Cu, CuO, Al2O3, SiO2 |
| 8.5 | prNMeanTwenty | 0.322 |  | not printed | a05_pr_exponent.csv, Re 2000, mean of column n over Cu, CuO, Al2O3, SiO2 |
| 8.5 | prNLo | 0.27 |  | 8.5 | a05_pr_exponent.csv, Re 400, mean of column n over four fluids, two decimals |
| 8.5 | prNHi | 0.32 |  | 8.5 | a05_pr_exponent.csv, Re 2000, mean of column n over four fluids, two decimals |
| 8.5 | prNTwentyLo | 0.319 |  | not printed | a05_pr_exponent.csv, Re 2000, smallest n of Cu, CuO, Al2O3, SiO2 |
| 8.5 | prNTwentyHi | 0.325 |  | not printed | a05_pr_exponent.csv, Re 2000, largest n of Cu, CuO, Al2O3, SiO2 |
| 8.5 | prFACpDiff | 1.6 | % | 8.5 | a04_properties.csv, FlyAsh, /cp_vol / cp_mass - 1/ in per cent |
| 8.5 | prPairs | 20 |  | 8.5 | a05_pr_exponent.csv, number of rows without fly ash (four fluids at five Re) |
| 8.5 | prNzFour | 0.254 |  | not printed | a05_fit.csv, Re 400, column a (exponent of Pr at water's Pr) |
| 8.5 | prNoFour | 0.029 |  | not printed | a05_fit.csv, Re 400, column b (curvature) |
| 8.5 | prSFour | 0.104 |  | not printed | a05_fit.csv, Re 400, column m (conductivity, through the wall) |
| 8.5 | prKexpLawFour | 0.850 |  | not printed | a05_fit.csv, Re 400, column k_exponent_of_h_at_water (= 1 + m - a) |
| 8.5 | prNzEight | 0.282 |  | not printed | a05_fit.csv, Re 800, column a (exponent of Pr at water's Pr) |
| 8.5 | prNoEight | 0.026 |  | not printed | a05_fit.csv, Re 800, column b (curvature) |
| 8.5 | prSEight | 0.077 |  | not printed | a05_fit.csv, Re 800, column m (conductivity, through the wall) |
| 8.5 | prKexpLawEight | 0.795 |  | not printed | a05_fit.csv, Re 800, column k_exponent_of_h_at_water (= 1 + m - a) |
| 8.5 | prNzTwelve | 0.299 |  | not printed | a05_fit.csv, Re 1200, column a (exponent of Pr at water's Pr) |
| 8.5 | prNoTwelve | 0.021 |  | not printed | a05_fit.csv, Re 1200, column b (curvature) |
| 8.5 | prSTwelve | 0.067 |  | not printed | a05_fit.csv, Re 1200, column m (conductivity, through the wall) |
| 8.5 | prKexpLawTwelve | 0.768 |  | not printed | a05_fit.csv, Re 1200, column k_exponent_of_h_at_water (= 1 + m - a) |
| 8.5 | prNzSixteen | 0.308 |  | not printed | a05_fit.csv, Re 1600, column a (exponent of Pr at water's Pr) |
| 8.5 | prNoSixteen | 0.018 |  | not printed | a05_fit.csv, Re 1600, column b (curvature) |
| 8.5 | prSSixteen | 0.061 |  | not printed | a05_fit.csv, Re 1600, column m (conductivity, through the wall) |
| 8.5 | prKexpLawSixteen | 0.752 |  | not printed | a05_fit.csv, Re 1600, column k_exponent_of_h_at_water (= 1 + m - a) |
| 8.5 | prNzTwenty | 0.314 |  | not printed | a05_fit.csv, Re 2000, column a (exponent of Pr at water's Pr) |
| 8.5 | prNoTwenty | 0.015 |  | not printed | a05_fit.csv, Re 2000, column b (curvature) |
| 8.5 | prSTwenty | 0.056 |  | not printed | a05_fit.csv, Re 2000, column m (conductivity, through the wall) |
| 8.5 | prKexpLawTwenty | 0.742 |  | not printed | a05_fit.csv, Re 2000, column k_exponent_of_h_at_water (= 1 + m - a) |
| 8.5 | prFitMax | 0.06 |  | 8.5 | a05_fit.csv, largest max_residual_logpct of the five Re (units of 100 ln) |
| 8.5 | prFitRuns | 50 |  | 8.5 | a05_fit.csv: ten runs (five fluids, two sets) at each of five Re |
| 8.5 | prKexpDFour | 0.848 |  | 8.5 | a05_blockD.csv, flow_Re 400, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1) |
| 8.5 | prKexpDEight | 0.789 |  | not printed | a05_blockD.csv, flow_Re 800, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1) |
| 8.5 | prKexpDTwelve | 0.757 |  | not printed | a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1) |
| 8.5 | prKexpDSixteen | 0.738 |  | not printed | a05_blockD.csv, flow_Re 1600, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1) |
| 8.5 | prKexpDTwenty | 0.727 |  | 8.5 | a05_blockD.csv, flow_Re 2000, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1) |
| 8.5 | prKexpDiff | 0.015 |  | 8.5 | largest /k_exponent_of_h_at_water (a05_fit.csv) - ln(h_r)/ln(1.1) (a05_blockD.csv)/ over the five Re |
| 8.5 | prKexpDLo | 0.73 |  | not printed | a05_blockD.csv, k_r 1.1, mu_r 1: smallest ln(h_r)/ln(1.1) (Re-2000 flow) |
| 8.5 | prKexpDHi | 0.85 |  | not printed | a05_blockD.csv, k_r 1.1, mu_r 1: largest ln(h_r)/ln(1.1) (Re-400 flow) |
| 8.5 | prNuexpDLo | 0.16 |  | not printed | a05_blockD.csv, k_r 1.1, mu_r 1: smallest /ln(Nu_r)/ln(1.1)/ (Re-400 flow) |
| 8.5 | prNuexpDHi | 0.27 |  | not printed | a05_blockD.csv, k_r 1.1, mu_r 1: largest /ln(Nu_r)/ln(1.1)/ (Re-2000 flow) |
| 8.5 | prNzCalc | 0.31447 |  | 8.5 | a05_fit.csv, Re 2000, column a, five decimals for the worked calculation |
| 8.5 | prNoCalc | 0.01502 |  | 8.5 | a05_fit.csv, Re 2000, column b, five decimals for the worked calculation |
| 8.5 | prSCalc | 0.05618 |  | 8.5 | a05_fit.csv, Re 2000, column m, five decimals for the worked calculation |
| 8.5 | prMuR | 1.69563 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column mu_ratio |
| 8.5 | prCpRCalc | 0.70828 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column cp_ratio |
| 8.5 | prKRCalc | 1.14840 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column k_ratio |
| 8.5 | prLnMu | 0.52805 |  | 8.5 | ln of the printed mu_ratio; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prLnCp | −0.34492 |  | 8.5 | ln of the printed cp_ratio; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prLnCpAbs | 0.34492 |  | 8.5 | magnitude of ln of the printed cp_ratio; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prLnK | 0.13837 |  | 8.5 | ln of the printed k_ratio; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prXtwo | 0.18313 |  | 8.5 | ln mu_r + ln c_r; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prXthree | 0.04476 |  | 8.5 | ln mu_r + ln c_r - ln k_r; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prTaOne | 16.6056 |  | 8.5 | 100 n0 x, the first term of the law at this step; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prTbOne | 0.4188 |  | 8.5 | 100 n1 x^2, the second term of the law at this step; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prTaTwo | 5.7589 |  | 8.5 | 100 n0 x, the first term of the law at this step; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prTbTwo | 0.0504 |  | 8.5 | 100 n1 x^2, the second term of the law at this step; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prTaThree | 1.4076 |  | 8.5 | 100 n0 x, the first term of the law at this step; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prTbThree | 0.0030 |  | 8.5 | 100 n1 x^2, the second term of the law at this step; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prTcThree | 0.7774 |  | 8.5 | 100 s y, the third term of the law at the last step; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prFone | 17.0244 |  | 8.5 | sum of the printed terms of the law at x = ln mu_r, y = 0; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prFtwo | 5.8093 |  | 8.5 | sum of the printed terms of the law at x = ln mu_r + ln c_r, y = 0; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prFthree | 2.1880 |  | 8.5 | sum of the printed terms of the law at x = ln Pr_r, y = ln k_r; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prCpCalc | −11.2151 |  | not printed | printed F at step 2 minus printed F at step 1; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prKCalc | −3.6213 |  | not printed | printed F at step 3 minus printed F at step 2; hand chain of the worked calculation, from the printed values before it |
| 8.5 | prNuW | 8.6758 |  | 8.5 | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column Nu |
| 8.5 | prPrRatioCu | 1.046 |  | not printed | Pr of the Cu fluid (mass weighting) over Pr of water, V3 ALL_RESULTS.csv |
| 8.5 | prMuRShort | 1.696 |  | 8.5 | a05_channels.csv, Re 2000, column mu_ratio (the same for the five fluids), three decimals |
| 8.5 | prVisc | +17.02 |  | 8.5 | a05_channels.csv, Re 2000, column visc_1 (the same for the five fluids) |
| 8.5 | prViscOne | 17.0 |  | 8.5 | a05_channels.csv, Re 2000, column visc_1, one decimal |
| 8.5 | prRhoPCu | 8978 |  | not printed | a04_properties.csv, Cu, column rho_p (the reference study's Table 2) |
| 8.5 | prRhoRCu | 1.399 |  | not printed | a05_channels.csv, Re 2000, Cu, column rho_ratio |
| 8.5 | prCpRCu | 0.708 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column cp_ratio (mass weighting) |
| 8.5 | prKRCu | 1.148 |  | not printed | a05_channels.csv, Re 2000, Cu, column k_ratio |
| 8.5 | prPrRCu | 1.046 |  | not printed | a04_properties.csv, Cu, column Pr_mass, over Pr of water (case S1_alh_water_p000_asp_Re2000) |
| 8.5 | prCpCu | −11.22 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column cp_1 |
| 8.5 | prKCu | −3.62 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column k_1 |
| 8.5 | prSumCu | 2.19 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column law_logpct |
| 8.5 | prSolvedCu | 2.21 |  | 8.5 | a05_channels.csv, Re 2000, Cu, column solved_logpct |
| 8.5 | prGainCu | 2.23 | % | 8.5 | a05_channels.csv, Re 2000, Cu, column solved_pct |
| 8.5 | prVelCu | 1.21 |  | not printed | a05_channels.csv, Re 2000, Cu, column V_ratio |
| 8.5 | prHCu | 17.4 |  | not printed | a04_enhancements.csv, Re 2000, Cu, column S1_dh |
| 8.5 | prRhoPCuO | 6500 |  | not printed | a04_properties.csv, CuO, column rho_p (the reference study's Table 2) |
| 8.5 | prRhoRCuO | 1.275 |  | not printed | a05_channels.csv, Re 2000, CuO, column rho_ratio |
| 8.5 | prCpRCuO | 0.778 |  | not printed | a05_channels.csv, Re 2000, CuO, column cp_ratio (mass weighting) |
| 8.5 | prKRCuO | 1.090 |  | not printed | a05_channels.csv, Re 2000, CuO, column k_ratio |
| 8.5 | prPrRCuO | 1.209 |  | not printed | a04_properties.csv, CuO, column Pr_mass, over Pr of water (case S1_alh_water_p000_asp_Re2000) |
| 8.5 | prCpCuO | −8.21 |  | not printed | a05_channels.csv, Re 2000, CuO, column cp_1 |
| 8.5 | prKCuO | −2.30 |  | not printed | a05_channels.csv, Re 2000, CuO, column k_1 |
| 8.5 | prSumCuO | 6.52 |  | not printed | a05_channels.csv, Re 2000, CuO, column law_logpct |
| 8.5 | prSolvedCuO | 6.53 |  | not printed | a05_channels.csv, Re 2000, CuO, column solved_logpct |
| 8.5 | prGainCuO | 6.75 |  | not printed | a05_channels.csv, Re 2000, CuO, column solved_pct |
| 8.5 | prVelCuO | 1.33 |  | not printed | a05_channels.csv, Re 2000, CuO, column V_ratio |
| 8.5 | prHCuO | 16.4 |  | not printed | a04_enhancements.csv, Re 2000, CuO, column S1_dh |
| 8.5 | prRhoPAl | 3600 |  | not printed | a04_properties.csv, Al2O3, column rho_p (the reference study's Table 2) |
| 8.5 | prRhoRAl | 1.130 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column rho_ratio |
| 8.5 | prCpRAl | 0.870 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column cp_ratio (mass weighting) |
| 8.5 | prKRAl | 1.106 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column k_ratio |
| 8.5 | prPrRAl | 1.333 |  | not printed | a04_properties.csv, Al2O3, column Pr_mass, over Pr of water (case S1_alh_water_p000_asp_Re2000) |
| 8.5 | prCpAl | −4.58 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column cp_1 |
| 8.5 | prKAl | −2.71 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column k_1 |
| 8.5 | prSumAl | 9.74 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column law_logpct |
| 8.5 | prSolvedAl | 9.74 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column solved_logpct |
| 8.5 | prGainAl | 10.23 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column solved_pct |
| 8.5 | prVelAl | 1.50 |  | not printed | a05_channels.csv, Re 2000, Al2O3, column V_ratio |
| 8.5 | prHAl | 21.9 |  | not printed | a04_enhancements.csv, Re 2000, Al2O3, column S1_dh |
| 8.5 | prRhoPSi | 2200 |  | not printed | a04_properties.csv, SiO2, column rho_p (the reference study's Table 2) |
| 8.5 | prRhoRSi | 1.060 |  | not printed | a05_channels.csv, Re 2000, SiO2, column rho_ratio |
| 8.5 | prCpRSi | 0.914 |  | not printed | a05_channels.csv, Re 2000, SiO2, column cp_ratio (mass weighting) |
| 8.5 | prKRSi | 1.053 |  | not printed | a05_channels.csv, Re 2000, SiO2, column k_ratio |
| 8.5 | prPrRSi | 1.471 |  | not printed | a04_properties.csv, SiO2, column Pr_mass, over Pr of water (case S1_alh_water_p000_asp_Re2000) |
| 8.5 | prCpSi | −2.97 |  | not printed | a05_channels.csv, Re 2000, SiO2, column cp_1 |
| 8.5 | prKSi | −1.40 |  | not printed | a05_channels.csv, Re 2000, SiO2, column k_1 |
| 8.5 | prSumSi | 12.65 |  | not printed | a05_channels.csv, Re 2000, SiO2, column law_logpct |
| 8.5 | prSolvedSi | 12.66 |  | not printed | a05_channels.csv, Re 2000, SiO2, column solved_logpct |
| 8.5 | prGainSi | 13.50 |  | not printed | a05_channels.csv, Re 2000, SiO2, column solved_pct |
| 8.5 | prVelSi | 1.60 |  | not printed | a05_channels.csv, Re 2000, SiO2, column V_ratio |
| 8.5 | prHSi | 19.5 |  | not printed | a04_enhancements.csv, Re 2000, SiO2, column S1_dh |
| 8.5 | prRhoPFA | 600 |  | not printed | a04_properties.csv, FlyAsh, column rho_p (the reference study's Table 2) |
| 8.5 | prRhoRFA | 0.980 |  | not printed | a05_channels.csv, Re 2000, FlyAsh, column rho_ratio |
| 8.5 | prCpRFA | 0.975 |  | 8.5 | a05_channels.csv, Re 2000, FlyAsh, column cp_ratio (mass weighting) |
| 8.5 | prKRFA | 1.023 |  | not printed | a05_channels.csv, Re 2000, FlyAsh, column k_ratio |
| 8.5 | prPrRFA | 1.616 |  | not printed | a04_properties.csv, FlyAsh, column Pr_mass, over Pr of water (case S1_alh_water_p000_asp_Re2000) |
| 8.5 | prCpFA | −0.83 |  | not printed | a05_channels.csv, Re 2000, FlyAsh, column cp_1 |
| 8.5 | prKFA | −0.63 |  | not printed | a05_channels.csv, Re 2000, FlyAsh, column k_1 |
| 8.5 | prSumFA | 15.56 |  | not printed | a05_channels.csv, Re 2000, FlyAsh, column law_logpct |
| 8.5 | prSolvedFA | 15.57 |  | not printed | a05_channels.csv, Re 2000, FlyAsh, column solved_logpct |
| 8.5 | prGainFA | 16.85 | % | 8.5 | a05_channels.csv, Re 2000, FlyAsh, column solved_pct |
| 8.5 | prVelFA | 1.73 |  | not printed | a05_channels.csv, Re 2000, FlyAsh, column V_ratio |
| 8.5 | prHFA | 19.6 |  | not printed | a04_enhancements.csv, Re 2000, FlyAsh, column S1_dh |
| 8.5 | prCpAbsCu | 11.22 |  | 8.5 | a05_channels.csv, Re 2000, Cu, magnitude of column cp_1 |
| 8.5 | prKAbsCu | 3.62 |  | 8.5 | a05_channels.csv, Re 2000, Cu, magnitude of column k_1 |
| 8.5 | prCpAbsFA | 0.83 |  | 8.5 | a05_channels.csv, Re 2000, FlyAsh, magnitude of column cp_1 |
| 8.5 | prKAbsFA | 0.63 |  | 8.5 | a05_channels.csv, Re 2000, FlyAsh, magnitude of column k_1 |
| 8.5 | prSpreadLn | 13.36 |  | 8.5 | a05_channels.csv, Re 2000, solved_logpct: fly ash minus Cu |
| 8.5 | prShareCpA | 78 | % | 8.5 | a05_channels.csv, Re 2000: (cp_1 of fly ash - cp_1 of Cu) / spread of solved_logpct, per cent |
| 8.5 | prShareKA | 22 | % | 8.5 | a05_channels.csv, Re 2000: the same with k_1 |
| 8.5 | prShareCpB | 73 |  | 8.5 | a05_channels.csv, Re 2000: the same with cp_2 (properties switched on in the opposite order) |
| 8.5 | prShareKB | 22 | % | 8.5 | a05_channels.csv, Re 2000: the same with k_2 |
| 8.5 | prShareViscB | 5 |  | not printed | a05_channels.csv, Re 2000: the same with visc_2 |
| 8.5 | prRhoCpCu | 0.991 |  | 8.5 | a04_properties.csv, Cu, column rhocp_ratio |
| 8.5 | prRhoNfCu | 1399 |  | 8.5 | a04_properties.csv, Cu, column rho_nf |
| 8.5 | prRhoWater | 1000 |  | 8.5 | V3 ALL_RESULTS.csv, case S1_alh_water_p000_asp_Re2000, column rho_nf |
| 8.5 | prVelLo | 1.21 |  | not printed | a05_channels.csv, Re 2000, smallest V_ratio (Cu) |
| 8.5 | prVelHi | 1.73 |  | not printed | a05_channels.csv, Re 2000, largest V_ratio (fly ash) |
| 8.5 | prCpMassLo | 0.708 |  | not printed | a04_properties.csv, smallest cp_mass_ratio (Cu) |
| 8.5 | prCpMassHi | 0.975 |  | not printed | a04_properties.csv, largest cp_mass_ratio (fly ash) |
| 8.5 | prCpVolLo | 0.955 |  | not printed | a04_properties.csv, smallest cp_vol_ratio |
| 8.5 | prCpVolHi | 0.960 |  | not printed | a04_properties.csv, largest cp_vol_ratio |
| 8.5 | prSpreadMass | 14.62 |  | not printed | a04_enhancements.csv, Re 2000, S1_dNu: largest minus smallest |
| 8.5 | prSpreadVol | 3.80 |  | not printed | a04_enhancements.csv, Re 2000, S2_dNu: largest minus smallest |
| 8.5 | prHGenBase | 324.20 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, column h_W_m2K |
| 8.5 | prHGenK | 348.45 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200, column h_W_m2K |
| 8.5 | prKGenBase | 0.60527 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, column k_nf |
| 8.5 | prKGenK | 0.66588 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200, column k_nf |
| 8.5 | prNuGenBase | 7.499 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, column Nu |
| 8.5 | prNuGenK | 7.326 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200, column Nu |
| 8.5 | prReGenBase | 1201 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, column Re_actual |
| 8.5 | prReGenK | 1202 |  | not printed | V4 ALL_RESULTS.csv, case D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200, column Re_actual |
| 8.5 | prHRatioGen | 1.0748 |  | not printed | a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1, column h_r |
| 8.5 | prKRatioGen | 1.1001 |  | not printed | ratio of the two conductivities above (each at the bulk temperature of its run) |
| 8.5 | prNuRatioGen | 0.9770 |  | not printed | a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1, column Nu_r |
| 8.5 | prDhGen | +7.48 |  | not printed | a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', column dh |
| 8.5 | prDNuGen | −2.30 |  | not printed | a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', column dNu |
| 8.5 | prDhGenAbs | 7.48 | % | 8.5 | a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', magnitude of column dh |
| 8.5 | prDNuGenAbs | 2.30 | % | 8.5 | a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', magnitude of column dNu |
| 8.5 | prKexpGen | 0.757 |  | not printed | a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1) |
| 8.5 | prLnHGen | 0.0721 |  | not printed | a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1, column ln_h |
| 8.5 | prLnKGen | 0.0953 |  | not printed | ln 1.1 (the conductivity ratio set in the run, at equal temperature) |
| 8.5 | prHLo | 16.4 |  | 8.5 | a04_enhancements.csv, Re 2000, smallest S1_dh (CuO) |
| 8.5 | prHHi | 21.9 | % | 8.5 | a04_enhancements.csv, Re 2000, largest S1_dh (Al2O3) |
| 8.6 | baTiAReLo | +2.51 |  | 8.6 | a06_bases.csv: TiO2, set A, same Re, water_Re 400, column dh (run B4_rig_TiO2_0p6_p006_mA_Re400) |
| 8.6 | baTiAReMid | +2.57 | % | 8.6 | a06_bases.csv: TiO2, set A, same Re, water_Re 1200, column dh (run B4_rig_TiO2_0p6_p006_mA_Re1200) |
| 8.6 | baTiAReHi | +2.62 |  | 8.6 | a06_bases.csv: TiO2, set A, same Re, water_Re 2000, column dh (run B4_rig_TiO2_0p6_p006_mA_Re2000) |
| 8.6 | baTiAVLo | +1.05 |  | 8.6 | a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 400, column dh (run E_rig_TiO2_0p6_p006_mA_eqQ_Re400) |
| 8.6 | baTiAVMid | +0.96 | % | 8.6 | a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 1200, column dh (run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200) |
| 8.6 | baTiAVHi | +0.89 |  | 8.6 | a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 2000, column dh (run E_rig_TiO2_0p6_p006_mA_eqQ_Re2000) |
| 8.6 | baTiAMLo | +0.54 |  | 8.6 | a06_bases.csv: TiO2, set A, equal mass flow, water_Re 400, column dh (run EM_rig_TiO2_0p6_p006_mA_eqM_Re400) |
| 8.6 | baTiAMMid | +0.36 | % | 8.6 | a06_bases.csv: TiO2, set A, equal mass flow, water_Re 1200, column dh (run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200) |
| 8.6 | baTiAMHi | +0.24 |  | 8.6 | a06_bases.csv: TiO2, set A, equal mass flow, water_Re 2000, column dh (run EM_rig_TiO2_0p6_p006_mA_eqM_Re2000) |
| 8.6 | baTiAWLo | +0.21 |  | 8.6 | a06_bases.csv: TiO2, set A, equal pumping power, water_Re 400, column dh (run E_rig_TiO2_0p6_p006_mA_eqQ_Re400) |
| 8.6 | baTiAWMid | +0.08 | % | 8.6 | a06_bases.csv: TiO2, set A, equal pumping power, water_Re 1200, column dh (run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200) |
| 8.6 | baTiAWHi | not solved |  | 8.6 | a06_bases.csv: TiO2, set A, equal pumping power, water_Re 2000, column dh (run E_rig_TiO2_0p6_p006_mA_eqQ_Re2000); column solved: outside water's solved range |
| 8.6 | baTiBReLo | +1.05 |  | 8.6 | a06_bases.csv: TiO2, set B, same Re, water_Re 400, column dh (run B4_rig_TiO2_0p6_p006_mB_Re400) |
| 8.6 | baTiBReMid | +0.91 |  | 8.6 | a06_bases.csv: TiO2, set B, same Re, water_Re 1200, column dh (run B4_rig_TiO2_0p6_p006_mB_Re1200) |
| 8.6 | baTiBReHi | +0.86 |  | 8.6 | a06_bases.csv: TiO2, set B, same Re, water_Re 2000, column dh (run B4_rig_TiO2_0p6_p006_mB_Re2000) |
| 8.6 | baTiBVLo | +1.18 |  | 8.6 | a06_bases.csv: TiO2, set B, equal volumetric flow, water_Re 400, column dh (run E_rig_TiO2_0p6_p006_mB_eqQ_Re400) |
| 8.6 | baTiBVMid | +1.05 |  | 8.6 | a06_bases.csv: TiO2, set B, equal volumetric flow, water_Re 1200, column dh (run E_rig_TiO2_0p6_p006_mB_eqQ_Re1200) |
| 8.6 | baTiBVHi | +1.01 |  | 8.6 | a06_bases.csv: TiO2, set B, equal volumetric flow, water_Re 2000, column dh (run E_rig_TiO2_0p6_p006_mB_eqQ_Re2000) |
| 8.6 | baTiBMLo | +0.67 |  | 8.6 | a06_bases.csv: TiO2, set B, equal mass flow, water_Re 400, column dh (run EM_rig_TiO2_0p6_p006_mB_eqM_Re400) |
| 8.6 | baTiBMMid | +0.46 |  | 8.6 | a06_bases.csv: TiO2, set B, equal mass flow, water_Re 1200, column dh (run EM_rig_TiO2_0p6_p006_mB_eqM_Re1200) |
| 8.6 | baTiBMHi | +0.35 |  | 8.6 | a06_bases.csv: TiO2, set B, equal mass flow, water_Re 2000, column dh (run EM_rig_TiO2_0p6_p006_mB_eqM_Re2000) |
| 8.6 | baTiBWLo | +0.99 |  | 8.6 | a06_bases.csv: TiO2, set B, equal pumping power, water_Re 400, column dh (run E_rig_TiO2_0p6_p006_mB_eqQ_Re400) |
| 8.6 | baTiBWMid | +0.82 |  | 8.6 | a06_bases.csv: TiO2, set B, equal pumping power, water_Re 1200, column dh (run E_rig_TiO2_0p6_p006_mB_eqQ_Re1200) |
| 8.6 | baTiBWHi | not solved |  | not printed | a06_bases.csv: TiO2, set B, equal pumping power, water_Re 2000, column dh (run E_rig_TiO2_0p6_p006_mB_eqQ_Re2000); column solved: outside water's solved range |
| 8.6 | baAshAReLo | +2.50 |  | 8.6 | a06_bases.csv: palm ash, set A, same Re, water_Re 400, column dh (run B4_rig_WA_0p6_p006_mA_Re400) |
| 8.6 | baAshAReMid | +2.57 |  | 8.6 | a06_bases.csv: palm ash, set A, same Re, water_Re 1200, column dh (run B4_rig_WA_0p6_p006_mA_Re1200) |
| 8.6 | baAshAReHi | +2.62 |  | 8.6 | a06_bases.csv: palm ash, set A, same Re, water_Re 2000, column dh (run B4_rig_WA_0p6_p006_mA_Re2000) |
| 8.6 | baAshAVLo | +0.73 |  | 8.6 | a06_bases.csv: palm ash, set A, equal volumetric flow, water_Re 400, column dh (run E_rig_WA_0p6_p006_mA_eqQ_Re400) |
| 8.6 | baAshAVMid | +0.59 |  | 8.6 | a06_bases.csv: palm ash, set A, equal volumetric flow, water_Re 1200, column dh (run E_rig_WA_0p6_p006_mA_eqQ_Re1200) |
| 8.6 | baAshAVHi | +0.49 |  | 8.6 | a06_bases.csv: palm ash, set A, equal volumetric flow, water_Re 2000, column dh (run E_rig_WA_0p6_p006_mA_eqQ_Re2000) |
| 8.6 | baAshAMLo | +0.54 |  | 8.6 | a06_bases.csv: palm ash, set A, equal mass flow, water_Re 400, column dh (run EM_rig_WA_0p6_p006_mA_eqM_Re400) |
| 8.6 | baAshAMMid | +0.37 |  | 8.6 | a06_bases.csv: palm ash, set A, equal mass flow, water_Re 1200, column dh (run EM_rig_WA_0p6_p006_mA_eqM_Re1200) |
| 8.6 | baAshAMHi | +0.24 |  | 8.6 | a06_bases.csv: palm ash, set A, equal mass flow, water_Re 2000, column dh (run EM_rig_WA_0p6_p006_mA_eqM_Re2000) |
| 8.6 | baAshAWLo | −0.08 |  | 8.6 | a06_bases.csv: palm ash, set A, equal pumping power, water_Re 400, column dh (run E_rig_WA_0p6_p006_mA_eqQ_Re400) |
| 8.6 | baAshAWMid | −0.26 | % | 8.6 | a06_bases.csv: palm ash, set A, equal pumping power, water_Re 1200, column dh (run E_rig_WA_0p6_p006_mA_eqQ_Re1200) |
| 8.6 | baAshAWHi | not solved |  | not printed | a06_bases.csv: palm ash, set A, equal pumping power, water_Re 2000, column dh (run E_rig_WA_0p6_p006_mA_eqQ_Re2000); column solved: outside water's solved range |
| 8.6 | baAshBReLo | +0.40 |  | 8.6 | a06_bases.csv: palm ash, set B, same Re, water_Re 400, column dh (run B4_rig_WA_0p6_p006_mB_Re400) |
| 8.6 | baAshBReMid | +0.44 |  | 8.6 | a06_bases.csv: palm ash, set B, same Re, water_Re 1200, column dh (run B4_rig_WA_0p6_p006_mB_Re1200) |
| 8.6 | baAshBReHi | +0.47 |  | 8.6 | a06_bases.csv: palm ash, set B, same Re, water_Re 2000, column dh (run B4_rig_WA_0p6_p006_mB_Re2000) |
| 8.6 | baAshBVLo | −0.20 |  | 8.6 | a06_bases.csv: palm ash, set B, equal volumetric flow, water_Re 400, column dh (run E_rig_WA_0p6_p006_mB_eqQ_Re400) |
| 8.6 | baAshBVMid | −0.23 |  | 8.6 | a06_bases.csv: palm ash, set B, equal volumetric flow, water_Re 1200, column dh (run E_rig_WA_0p6_p006_mB_eqQ_Re1200) |
| 8.6 | baAshBVHi | −0.26 |  | 8.6 | a06_bases.csv: palm ash, set B, equal volumetric flow, water_Re 2000, column dh (run E_rig_WA_0p6_p006_mB_eqQ_Re2000) |
| 8.6 | baAshBMLo | −0.39 |  | 8.6 | a06_bases.csv: palm ash, set B, equal mass flow, water_Re 400, column dh (run EM_rig_WA_0p6_p006_mB_eqM_Re400) |
| 8.6 | baAshBMMid | −0.45 |  | 8.6 | a06_bases.csv: palm ash, set B, equal mass flow, water_Re 1200, column dh (run EM_rig_WA_0p6_p006_mB_eqM_Re1200) |
| 8.6 | baAshBMHi | −0.50 |  | 8.6 | a06_bases.csv: palm ash, set B, equal mass flow, water_Re 2000, column dh (run EM_rig_WA_0p6_p006_mB_eqM_Re2000) |
| 8.6 | baAshBWLo | −0.53 |  | 8.6 | a06_bases.csv: palm ash, set B, equal pumping power, water_Re 400, column dh (run E_rig_WA_0p6_p006_mB_eqQ_Re400) |
| 8.6 | baAshBWMid | −0.57 |  | 8.6 | a06_bases.csv: palm ash, set B, equal pumping power, water_Re 1200, column dh (run E_rig_WA_0p6_p006_mB_eqQ_Re1200) |
| 8.6 | baAshBWHi | not solved |  | not printed | a06_bases.csv: palm ash, set B, equal pumping power, water_Re 2000, column dh (run E_rig_WA_0p6_p006_mB_eqQ_Re2000); column solved: outside water's solved range |
| 8.6 | baHybAReLo | +2.50 |  | 8.6 | a06_bases.csv: hybrid, set A, same Re, water_Re 400, column dh (run H_rig_HYB_WA_TiO2_p006_mA_Re400) |
| 8.6 | baHybAReMid | +2.57 |  | 8.6 | a06_bases.csv: hybrid, set A, same Re, water_Re 1200, column dh (run H_rig_HYB_WA_TiO2_p006_mA_Re1200) |
| 8.6 | baHybAReHi | +2.62 |  | 8.6 | a06_bases.csv: hybrid, set A, same Re, water_Re 2000, column dh (run H_rig_HYB_WA_TiO2_p006_mA_Re2000) |
| 8.6 | baHybAVLo | +0.89 |  | 8.6 | a06_bases.csv: hybrid, set A, equal volumetric flow, water_Re 400, column dh (run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re400) |
| 8.6 | baHybAVMid | +0.77 |  | 8.6 | a06_bases.csv: hybrid, set A, equal volumetric flow, water_Re 1200, column dh (run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re1200) |
| 8.6 | baHybAVHi | +0.69 |  | 8.6 | a06_bases.csv: hybrid, set A, equal volumetric flow, water_Re 2000, column dh (run C_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000) |
| 8.6 | baHybAMLo | +0.54 |  | 8.6 | a06_bases.csv: hybrid, set A, equal mass flow, water_Re 400, column dh (run EM_rig_HYB_WA_TiO2_p006_mA_eqM_Re400) |
| 8.6 | baHybAMMid | +0.36 |  | 8.6 | a06_bases.csv: hybrid, set A, equal mass flow, water_Re 1200, column dh (run EM_rig_HYB_WA_TiO2_p006_mA_eqM_Re1200) |
| 8.6 | baHybAMHi | +0.24 |  | 8.6 | a06_bases.csv: hybrid, set A, equal mass flow, water_Re 2000, column dh (run EM_rig_HYB_WA_TiO2_p006_mA_eqM_Re2000) |
| 8.6 | baHybAWLo | +0.07 |  | 8.6 | a06_bases.csv: hybrid, set A, equal pumping power, water_Re 400, column dh (run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re400) |
| 8.6 | baHybAWMid | −0.09 |  | 8.6 | a06_bases.csv: hybrid, set A, equal pumping power, water_Re 1200, column dh (run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re1200) |
| 8.6 | baHybAWHi | not solved |  | not printed | a06_bases.csv: hybrid, set A, equal pumping power, water_Re 2000, column dh (run C_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000); column solved: outside water's solved range |
| 8.6 | baHybBReLo | +0.72 |  | 8.6 | a06_bases.csv: hybrid, set B, same Re, water_Re 400, column dh (run H_rig_HYB_WA_TiO2_p006_mB_Re400) |
| 8.6 | baHybBReMid | +0.68 |  | 8.6 | a06_bases.csv: hybrid, set B, same Re, water_Re 1200, column dh (run H_rig_HYB_WA_TiO2_p006_mB_Re1200) |
| 8.6 | baHybBReHi | +0.66 |  | 8.6 | a06_bases.csv: hybrid, set B, same Re, water_Re 2000, column dh (run H_rig_HYB_WA_TiO2_p006_mB_Re2000) |
| 8.6 | baHybBVLo | +0.49 |  | 8.6 | a06_bases.csv: hybrid, set B, equal volumetric flow, water_Re 400, column dh (run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re400) |
| 8.6 | baHybBVMid | +0.41 |  | 8.6 | a06_bases.csv: hybrid, set B, equal volumetric flow, water_Re 1200, column dh (run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re1200) |
| 8.6 | baHybBVHi | +0.38 |  | 8.6 | a06_bases.csv: hybrid, set B, equal volumetric flow, water_Re 2000, column dh (run C_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000) |
| 8.6 | baHybBMLo | +0.14 |  | 8.6 | a06_bases.csv: hybrid, set B, equal mass flow, water_Re 400, column dh (run EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re400) |
| 8.6 | baHybBMMid | +0.01 |  | 8.6 | a06_bases.csv: hybrid, set B, equal mass flow, water_Re 1200, column dh (run EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re1200) |
| 8.6 | baHybBMHi | −0.07 |  | 8.6 | a06_bases.csv: hybrid, set B, equal mass flow, water_Re 2000, column dh (run C_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000) |
| 8.6 | baHybBWLo | +0.23 |  | 8.6 | a06_bases.csv: hybrid, set B, equal pumping power, water_Re 400, column dh (run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re400) |
| 8.6 | baHybBWMid | +0.12 |  | 8.6 | a06_bases.csv: hybrid, set B, equal pumping power, water_Re 1200, column dh (run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re1200) |
| 8.6 | baHybBWHi | not solved |  | not printed | a06_bases.csv: hybrid, set B, equal pumping power, water_Re 2000, column dh (run C_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000); column solved: outside water's solved range |
| 8.6 | baKA | 1.0082 |  | 8.6 | a06_bases.csv: equal volumetric flow, water_Re 1200, set A, column k_ratio (the same for the three fluids) |
| 8.6 | baMuAlo | 1.070 |  | 8.6 | a06_bases.csv: equal volumetric flow, water_Re 1200, set A, column mu_ratio, smallest of three fluids |
| 8.6 | baMuAhi | 1.071 |  | 8.6 | a06_bases.csv: equal volumetric flow, water_Re 1200, set A, column mu_ratio, largest of three fluids |
| 8.6 | baMuBlo | 1.015 |  | 8.6 | a06_bases.csv: equal volumetric flow, water_Re 1200, set B, column mu_ratio, smallest (TiO2) |
| 8.6 | baMuBhi | 1.028 |  | 8.6 | a06_bases.csv: equal volumetric flow, water_Re 1200, set B, column mu_ratio, largest (palm ash) |
| 8.6 | baRhoTi | 1.0195 |  | not printed | a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 1200, column mdot_ratio (= density ratio at 22 C) |
| 8.6 | baRhoAsh | 1.0072 |  | not printed | a06_bases.csv: palm ash, set A, equal volumetric flow, water_Re 1200, column mdot_ratio (= density ratio at 22 C) |
| 8.6 | baRhoHyb | 1.0134 |  | not printed | a06_bases.csv: hybrid, set A, equal volumetric flow, water_Re 1200, column mdot_ratio (= density ratio at 22 C) |
| 8.6 | baSpreadARe | 0.002 |  | not printed | a06_bases.csv: set A, same Re, water_Re 1200, column dh, largest minus smallest of the three fluids |
| 8.6 | baSpreadAM | 0.004 | percentage point | 8.6 | a06_bases.csv: set A, equal mass flow, water_Re 1200, column dh, largest minus smallest of the three fluids |
| 8.6 | baVminusMTi | 0.60 |  | not printed | a06_bases.csv: TiO2, water_Re 1200, column dh, equal volumetric flow minus equal mass flow (sets A and B give the same) |
| 8.6 | baVminusMAsh | 0.22 |  | not printed | a06_bases.csv: palm ash, water_Re 1200, column dh, equal volumetric flow minus equal mass flow (sets A and B give the same) |
| 8.6 | baTiBmin | +0.46 |  | 8.6 | a06_bases.csv: TiO2, set B, water_Re 1200, column dh, smallest of the four bases |
| 8.6 | baTiBmax | +1.05 | % | 8.6 | a06_bases.csv: TiO2, set B, water_Re 1200, column dh, largest of the four bases |
| 8.6 | baWatWlo | 0.0202 |  | not printed | a06_water_curve.csv: Re 400, column W (W) x 1000 |
| 8.6 | baWatWhi | 0.870 |  | not printed | a06_water_curve.csv: Re 2000, column W (W) x 1000 |
| 8.6 | baReAtWLoa | 404 |  | not printed | a06_bases.csv: equal pumping power, water_Re 400, column water_Re_at_that_power, smallest of six |
| 8.6 | baReAtWLob | 413 |  | not printed | a06_bases.csv: equal pumping power, water_Re 400, column water_Re_at_that_power, largest of six |
| 8.6 | baReAtWMida | 1209 |  | not printed | a06_bases.csv: equal pumping power, water_Re 1200, column water_Re_at_that_power, smallest of six |
| 8.6 | baReAtWMidb | 1233 |  | not printed | a06_bases.csv: equal pumping power, water_Re 1200, column water_Re_at_that_power, largest of six |
| 8.6 | baWexLo | 1.6 |  | 8.6 | a06_bases.csv: equal volumetric flow, water_Re 2000, column W_ratio, smallest of six, as per cent above 1 |
| 8.6 | baWexHi | 6.0 | % | 8.6 | a06_bases.csv: equal volumetric flow, water_Re 2000, column W_ratio, largest of six, as per cent above 1 |
| 8.6 | baExpWlo | 0.30 |  | not printed | a06_water_curve.csv: ln(h) against ln(mdot) between Re 800 and 1200 |
| 8.6 | baExpWhi | 0.32 |  | not printed | a06_water_curve.csv: ln(h) against ln(mdot) between Re 1200 and 1600 |
| 8.6 | baWmdot | 11.9126 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column mdot_nf (kg/s) x 1000 |
| 8.6 | baWmu | 0.9022 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column mu_nf (Pa s) x 1000 |
| 8.6 | baWum | 0.077413 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column V_mean_m_s |
| 8.6 | baWVdot | 11.917 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column V_mean_m_s x pi D^2/4, in mL/s |
| 8.6 | baWRe | 1201 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column Re_check |
| 8.6 | baWh | 324.205 |  | 8.6 | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column h_W_m2K |
| 8.6 | baWdP | 22.2069 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column dP_Pa |
| 8.6 | baWrho | 998.98 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column rho_nf (at the bulk temperature) |
| 8.6 | baWW | 0.26481 |  | 8.6 | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column pump_W (W) x 1000 |
| 8.6 | baRmdot | 12.7828 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column mdot_nf (kg/s) x 1000 |
| 8.6 | baRmu | 0.9682 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column mu_nf (Pa s) x 1000 |
| 8.6 | baRum | 0.081479 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column V_mean_m_s |
| 8.6 | baRVdot | 12.543 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column V_mean_m_s x pi D^2/4, in mL/s |
| 8.6 | baRRe | 1201 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column Re_check |
| 8.6 | baRh | 332.545 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column h_W_m2K |
| 8.6 | baRdP | 25.1242 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column dP_Pa |
| 8.6 | baRrho | 1018.52 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column rho_nf (at the bulk temperature) |
| 8.6 | baRW | 0.31532 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column pump_W (W) x 1000 |
| 8.6 | baVmdot | 12.1450 |  | 8.6 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column mdot_nf (kg/s) x 1000 |
| 8.6 | baVmu | 0.9659 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column mu_nf (Pa s) x 1000 |
| 8.6 | baVum | 0.077413 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column V_mean_m_s |
| 8.6 | baVVdot | 11.917 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column V_mean_m_s x pi D^2/4, in mL/s |
| 8.6 | baVRe | 1144 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column Re_check |
| 8.6 | baVh | 327.319 |  | 8.6 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column h_W_m2K |
| 8.6 | baVdP | 23.6171 |  | 8.6 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column dP_Pa |
| 8.6 | baVrho | 1018.49 |  | 8.6 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column rho_nf (at the bulk temperature) |
| 8.6 | baVW | 0.28162 |  | 8.6 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column pump_W (W) x 1000 |
| 8.6 | baMmdot | 11.9126 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column mdot_nf (kg/s) x 1000 |
| 8.6 | baMmu | 0.9650 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column mu_nf (Pa s) x 1000 |
| 8.6 | baMum | 0.075932 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column V_mean_m_s |
| 8.6 | baMVdot | 11.689 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column V_mean_m_s x pi D^2/4, in mL/s |
| 8.6 | baMRe | 1123 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column Re_check |
| 8.6 | baMh | 325.379 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column h_W_m2K |
| 8.6 | baMdP | 23.0734 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column dP_Pa |
| 8.6 | baMrho | 1018.48 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column rho_nf (at the bulk temperature) |
| 8.6 | baMW | 0.26988 |  | not printed | campaign V3 block EM, run EM_rig_TiO2_0p6_p006_mA_eqM_Re1200, column pump_W (W) x 1000 |
| 8.6 | baWbh | 356.621 |  | 8.6 | campaign V2 block B4, run B4_rig_water_p000_mB_Re1600, column h_W_m2K |
| 8.6 | baWbW | 0.51666 |  | 8.6 | campaign V2 block B4, run B4_rig_water_p000_mB_Re1600, column pump_W (W) x 1000 |
| 8.6 | baTin | 22 | °C | 8.6 | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column T_nf_in_K minus 273.15 (inlet temperature of the tube-side fluid, C) |
| 8.6 | baWLmin | 0.715 | L/min | 8.6 | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column V_mean_m_s x pi D^2/4, in L/min |
| 8.6 | baRmdotRatio | 1.0730 |  | 8.6 | a06_bases.csv: TiO2, set A, same Re, water_Re 1200, column mdot_ratio |
| 8.6 | baRdPRatio | 1.131 |  | not printed | a06_bases.csv: TiO2, set A, same Re, water_Re 1200, column dP_ratio |
| 8.6 | baRWRatio | 1.191 |  | not printed | a06_bases.csv: TiO2, set A, same Re, water_Re 1200, column W_ratio |
| 8.6 | baVmdotRatio | 1.0195 |  | 8.6 | a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 1200, column mdot_ratio |
| 8.6 | baVdPRatio | 1.064 |  | not printed | a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 1200, column dP_ratio |
| 8.6 | baVWRatio | 1.063 |  | not printed | a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 1200, column W_ratio |
| 8.6 | baMmdotRatio | 1.0000 |  | not printed | a06_bases.csv: TiO2, set A, equal mass flow, water_Re 1200, column mdot_ratio |
| 8.6 | baMdPRatio | 1.039 |  | not printed | a06_bases.csv: TiO2, set A, equal mass flow, water_Re 1200, column dP_ratio |
| 8.6 | baMWRatio | 1.019 |  | not printed | a06_bases.csv: TiO2, set A, equal mass flow, water_Re 1200, column W_ratio |
| 8.6 | baRmuRatio | 1.0731 |  | not printed | a06_bases.csv: TiO2, set A, same Re, water_Re 1200, column mu_ratio |
| 8.6 | baStepMdot | 5.3 | % | 8.6 | runs B4_rig_TiO2_0p6_p006_mA_Re1200 and E_rig_TiO2_0p6_p006_mA_eqQ_Re1200: ratio of column mdot_nf, as per cent |
| 8.6 | baStepH | 1.6 | % | 8.6 | runs B4_rig_TiO2_0p6_p006_mA_Re1200 and E_rig_TiO2_0p6_p006_mA_eqQ_Re1200: ratio of column h_W_m2K, as per cent |
| 8.6 | baExpFluid | 0.31 |  | 8.6 | runs B4_rig_TiO2_0p6_p006_mA_Re1200 and E_rig_TiO2_0p6_p006_mA_eqQ_Re1200: ln(ratio of h_W_m2K) / ln(ratio of mdot_nf) |
| 8.6 | baVWpct | 6.3 | % | 8.6 | runs E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 and B4_rig_water_p000_mB_Re1200: ratio of column pump_W, as per cent above 1 |
| 8.6 | baWexp | 0.1426 |  | 8.6 | runs B4_rig_water_p000_mB_Re1200 and B4_rig_water_p000_mB_Re1600: ln(ratio of h_W_m2K) / ln(ratio of pump_W) |
| 8.6 | baHwAtW | 327.063 |  | 8.6 | water's h at the pumping power of run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200: ln-ln line between runs B4_rig_water_p000_mB_Re1200 and B4_rig_water_p000_mB_Re1600 (a06_bases.py: at_power) |
| 8.6 | baWReAtW | 1233 |  | not printed | a06_bases.csv: TiO2, set A, equal pumping power, water_Re 1200, column water_Re_at_that_power |
| 8.6 | baWmdotRatio | 0.9917 |  | not printed | a06_bases.csv: TiO2, set A, equal pumping power, water_Re 1200, column mdot_ratio |
| 8.6 | baRatioMesh | 0.00013 |  | not printed | a02_block_M.csv: rows 'ratio TiO2 0.6 % / water', largest /change_pct/ (percentage points, mesh 1150 x 140 against 1150 x 210) |
| 8.7 | pfNsolved | 18 |  | 8.7 | a07_equal_flow_all.csv: rows with phi_pct 0.6 and cell = solved |
| 8.7 | pfTiAhFa | +1.05 | % | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 400, column dh (solved run E_rig_TiO2_0p6_p006_mA_eqQ_Re400) |
| 8.7 | pfTiAqFa | +0.56 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 400, column dQ (solved run E_rig_TiO2_0p6_p006_mA_eqQ_Re400) |
| 8.7 | pfTiAhFb | +1.00 | % | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 800, column dh (interpolated cell) |
| 8.7 | pfTiAqFb | +0.38 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 800, column dQ (interpolated cell) |
| 8.7 | pfTiAhFc | +0.96 | % | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 1200, column dh (solved run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200) |
| 8.7 | pfTiAqFc | +0.34 | % | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 1200, column dQ (solved run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200) |
| 8.7 | pfTiAhFd | +0.93 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 1600, column dh (interpolated cell) |
| 8.7 | pfTiAqFd | +0.30 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 1600, column dQ (interpolated cell) |
| 8.7 | pfTiAhFe | +0.89 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 2000, column dh (solved run E_rig_TiO2_0p6_p006_mA_eqQ_Re2000) |
| 8.7 | pfTiAqFe | +0.26 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 2000, column dQ (solved run E_rig_TiO2_0p6_p006_mA_eqQ_Re2000) |
| 8.7 | pfTiAhFm | +0.97 | % | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, mean of column dh over the five flows |
| 8.7 | pfTiAqFm | +0.37 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, mean of column dQ over the five flows |
| 8.7 | pfTiAnuFm | +0.15 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set A, mean of column dNu over the five flows |
| 8.7 | pfTiBhFa | +1.18 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 400, column dh (solved run E_rig_TiO2_0p6_p006_mB_eqQ_Re400) |
| 8.7 | pfTiBqFa | +0.32 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 400, column dQ (solved run E_rig_TiO2_0p6_p006_mB_eqQ_Re400) |
| 8.7 | pfTiBhFb | +1.10 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 800, column dh (interpolated cell) |
| 8.7 | pfTiBqFb | +0.29 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 800, column dQ (interpolated cell) |
| 8.7 | pfTiBhFc | +1.05 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 1200, column dh (solved run E_rig_TiO2_0p6_p006_mB_eqQ_Re1200) |
| 8.7 | pfTiBqFc | +0.26 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 1200, column dQ (solved run E_rig_TiO2_0p6_p006_mB_eqQ_Re1200) |
| 8.7 | pfTiBhFd | +1.03 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 1600, column dh (interpolated cell) |
| 8.7 | pfTiBqFd | +0.25 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 1600, column dQ (interpolated cell) |
| 8.7 | pfTiBhFe | +1.01 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 2000, column dh (solved run E_rig_TiO2_0p6_p006_mB_eqQ_Re2000) |
| 8.7 | pfTiBqFe | +0.24 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, water_Re 2000, column dQ (solved run E_rig_TiO2_0p6_p006_mB_eqQ_Re2000) |
| 8.7 | pfTiBhFm | +1.08 | % | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, mean of column dh over the five flows |
| 8.7 | pfTiBqFm | +0.27 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, mean of column dQ over the five flows |
| 8.7 | pfTiBnuFm | −0.39 |  | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, set B, mean of column dNu over the five flows |
| 8.7 | pfAshAhFa | +0.73 | % | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 400, column dh (solved run E_rig_WA_0p6_p006_mA_eqQ_Re400) |
| 8.7 | pfAshAqFa | +0.25 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 400, column dQ (solved run E_rig_WA_0p6_p006_mA_eqQ_Re400) |
| 8.7 | pfAshAhFb | +0.66 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 800, column dh (interpolated cell) |
| 8.7 | pfAshAqFb | +0.17 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 800, column dQ (interpolated cell) |
| 8.7 | pfAshAhFc | +0.59 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 1200, column dh (solved run E_rig_WA_0p6_p006_mA_eqQ_Re1200) |
| 8.7 | pfAshAqFc | +0.16 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 1200, column dQ (solved run E_rig_WA_0p6_p006_mA_eqQ_Re1200) |
| 8.7 | pfAshAhFd | +0.53 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 1600, column dh (interpolated cell) |
| 8.7 | pfAshAqFd | +0.14 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 1600, column dQ (interpolated cell) |
| 8.7 | pfAshAhFe | +0.49 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 2000, column dh (solved run E_rig_WA_0p6_p006_mA_eqQ_Re2000) |
| 8.7 | pfAshAqFe | +0.11 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, water_Re 2000, column dQ (solved run E_rig_WA_0p6_p006_mA_eqQ_Re2000) |
| 8.7 | pfAshAhFm | +0.60 | % | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, mean of column dh over the five flows |
| 8.7 | pfAshAqFm | +0.17 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, mean of column dQ over the five flows |
| 8.7 | pfAshAnuFm | −0.22 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set A, mean of column dNu over the five flows |
| 8.7 | pfAshBhFa | −0.20 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 400, column dh (solved run E_rig_WA_0p6_p006_mB_eqQ_Re400) |
| 8.7 | pfAshBqFa | −0.13 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 400, column dQ (solved run E_rig_WA_0p6_p006_mB_eqQ_Re400) |
| 8.7 | pfAshBhFb | −0.21 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 800, column dh (interpolated cell) |
| 8.7 | pfAshBqFb | −0.10 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 800, column dQ (interpolated cell) |
| 8.7 | pfAshBhFc | −0.23 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 1200, column dh (solved run E_rig_WA_0p6_p006_mB_eqQ_Re1200) |
| 8.7 | pfAshBqFc | −0.08 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 1200, column dQ (solved run E_rig_WA_0p6_p006_mB_eqQ_Re1200) |
| 8.7 | pfAshBhFd | −0.24 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 1600, column dh (interpolated cell) |
| 8.7 | pfAshBqFd | −0.07 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 1600, column dQ (interpolated cell) |
| 8.7 | pfAshBhFe | −0.26 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 2000, column dh (solved run E_rig_WA_0p6_p006_mB_eqQ_Re2000) |
| 8.7 | pfAshBqFe | −0.06 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, water_Re 2000, column dQ (solved run E_rig_WA_0p6_p006_mB_eqQ_Re2000) |
| 8.7 | pfAshBhFm | −0.23 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, mean of column dh over the five flows |
| 8.7 | pfAshBqFm | −0.09 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, mean of column dQ over the five flows |
| 8.7 | pfAshBnuFm | −0.12 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, set B, mean of column dNu over the five flows |
| 8.7 | pfHybAhFa | +0.89 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 400, column dh (solved run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re400) |
| 8.7 | pfHybAqFa | +0.40 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 400, column dQ (solved run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re400) |
| 8.7 | pfHybAhFb | +0.83 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 800, column dh (interpolated cell) |
| 8.7 | pfHybAqFb | +0.28 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 800, column dQ (interpolated cell) |
| 8.7 | pfHybAhFc | +0.77 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 1200, column dh (solved run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re1200) |
| 8.7 | pfHybAqFc | +0.25 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 1200, column dQ (solved run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re1200) |
| 8.7 | pfHybAhFd | +0.73 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 1600, column dh (interpolated cell) |
| 8.7 | pfHybAqFd | +0.22 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 1600, column dQ (interpolated cell) |
| 8.7 | pfHybAhFe | +0.69 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 2000, column dh (solved run C_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000) |
| 8.7 | pfHybAqFe | +0.20 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, water_Re 2000, column dQ (solved run C_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000) |
| 8.7 | pfHybAhFm | +0.78 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, mean of column dh over the five flows |
| 8.7 | pfHybAqFm | +0.27 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, mean of column dQ over the five flows |
| 8.7 | pfHybAnuFm | −0.04 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set A, mean of column dNu over the five flows |
| 8.7 | pfHybBhFa | +0.49 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 400, column dh (solved run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re400) |
| 8.7 | pfHybBqFa | +0.10 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 400, column dQ (solved run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re400) |
| 8.7 | pfHybBhFb | +0.45 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 800, column dh (interpolated cell) |
| 8.7 | pfHybBqFb | +0.09 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 800, column dQ (interpolated cell) |
| 8.7 | pfHybBhFc | +0.41 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 1200, column dh (solved run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re1200) |
| 8.7 | pfHybBqFc | +0.09 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 1200, column dQ (solved run E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re1200) |
| 8.7 | pfHybBhFd | +0.39 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 1600, column dh (interpolated cell) |
| 8.7 | pfHybBqFd | +0.09 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 1600, column dQ (interpolated cell) |
| 8.7 | pfHybBhFe | +0.38 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 2000, column dh (solved run C_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000) |
| 8.7 | pfHybBqFe | +0.09 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, water_Re 2000, column dQ (solved run C_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000) |
| 8.7 | pfHybBhFm | +0.42 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, mean of column dh over the five flows |
| 8.7 | pfHybBqFm | +0.09 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, mean of column dQ over the five flows |
| 8.7 | pfHybBnuFm | −0.26 |  | 8.7 | a07_equal_flow_all.csv: hybrid 0.6 %, set B, mean of column dNu over the five flows |
| 8.7 | pfAbout | 1 | % | 8.7 | rounded bound: largest /dh/ of the 30 cells with phi_pct 0.6 in a07_equal_flow_all.csv is 1.18 (A07, Section 1: about 1 % or less) |
| 8.7 | pfHmin | −0.26 |  | 8.7 | a07_equal_flow_all.csv: phi_pct 0.6, smallest of column dh (30 cells) |
| 8.7 | pfHmax | +1.18 | % | 8.7 | a07_equal_flow_all.csv: phi_pct 0.6, largest of column dh (30 cells) |
| 8.7 | pfFallLo | 0.06 |  | 8.7 | a07_equal_flow_all.csv: phi_pct 0.6, dh at water_Re 400 minus dh at 2000, smallest of six series |
| 8.7 | pfFallHi | 0.24 | percentage point | 8.7 | a07_equal_flow_all.csv: phi_pct 0.6, dh at water_Re 400 minus dh at 2000, largest of six series |
| 8.7 | pfGapTiMax | 0.14 | percentage point | 8.7 | a07_equal_flow_all.csv: TiO2 0.6 %, /dh set A - dh set B/, largest of the five flows |
| 8.7 | pfGapAshLo | 0.75 |  | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, dh set A - dh set B, smallest of the five flows |
| 8.7 | pfGapAshHi | 0.93 | percentage point | 8.7 | a07_equal_flow_all.csv: palm ash 0.6 %, dh set A - dh set B, largest of the five flows |
| 8.7 | pfGapHybLo | 0.31 |  | not printed | a07_equal_flow_all.csv: hybrid, dh set A - dh set B, smallest of the five flows |
| 8.7 | pfGapHybHi | 0.40 |  | not printed | a07_equal_flow_all.csv: hybrid, dh set A - dh set B, largest of the five flows |
| 8.7 | pfNuMin | −0.39 |  | 8.7 | a07_equal_flow_all.csv: phi_pct 0.6, mean of dNu over five flows, smallest of six series |
| 8.7 | pfNuMax | +0.15 | % | 8.7 | a07_equal_flow_all.csv: phi_pct 0.6, mean of dNu over five flows, largest of six series |
| 8.7 | pfHalfLo | 0.47 |  | not printed | a07_equal_flow_all.csv: dh at phi_pct 0.3 over dh at 0.6, mean of five flows, smallest of four series (palm ash, set B) |
| 8.7 | pfHalfHi | 0.50 |  | not printed | a07_equal_flow_all.csv: dh at phi_pct 0.3 over dh at 0.6, mean of five flows, largest of four series |
| 8.7 | pfItpInMax | 0.006 | percentage point | 8.7 | a07_interp_check.csv: rows with how = interpolated (12), largest /diff_pts/ |
| 8.7 | pfItpInMed | 0.003 |  | not printed | a07_interp_check.csv: rows with how = interpolated (12), median /diff_pts/ |
| 8.7 | pfItpOutMax | 0.068 | percentage point | 8.7 | a07_interp_check.csv: rows with how = extrapolated (6), largest /diff_pts/ |
| 8.7 | pfItpOutFlow | 6.9 |  | not printed | a07_interp_check.csv: rows with how = extrapolated (6), largest distance in flow, from column how |
| 8.7 | pfItpLine | 0.062 | percentage point | 8.7 | a07_interp_check.csv: rows with how = interpolated (12), largest /straight_line_diff_pts/ |
| 8.7 | pfExpWlo | 0.27 |  | not printed | a06_water_curve.csv: ln(h) against ln(mdot) between Re 400 and 800 |
| 8.7 | pfExpWhi | 0.33 |  | not printed | a06_water_curve.csv: ln(h) against ln(mdot) between Re 1600 and 2000 |
| 8.7 | pfHybMax | 0.004 | percentage point | 8.7 | a07_hybrid.csv: 22 rows, largest /hyb_minus_mean_h/ |
| 8.7 | pfKA | 1.0082 |  | 8.7 | a07_gap.csv: water_Re 1200, column kA (the same for the three fluids) |
| 8.7 | pfKApct | 0.82 | % | 8.7 | a07_gap.csv: water_Re 1200, column kA, as per cent above 1 |
| 8.7 | pfTiKB | 1.0147 |  | 8.7 | a07_gap.csv: TiO2, water_Re 1200, column kB |
| 8.7 | pfTiMuA | 1.0706 |  | 8.7 | a07_gap.csv: TiO2, water_Re 1200, column muA |
| 8.7 | pfTiMuB | 1.0149 |  | 8.7 | a07_gap.csv: TiO2, water_Re 1200, column muB |
| 8.7 | pfTiRho | 1.0195 |  | not printed | a07_gap.csv: TiO2, water_Re 1200, column rho |
| 8.7 | pfTiRcA | 1.0144 |  | 8.7 | a07_gap.csv: TiO2, water_Re 1200, column rho x column cpA |
| 8.7 | pfTiRcB | 0.9982 |  | 8.7 | a07_gap.csv: TiO2, water_Re 1200, column rho x column cpB |
| 8.7 | pfTiGap | −0.09 |  | not printed | a07_gap.csv: TiO2, water_Re 1200, column gap_pts |
| 8.7 | pfTiGapK | −0.49 | percentage point | 8.7 | a07_gap.csv: TiO2, water_Re 1200, column from_k |
| 8.7 | pfTiGapC | +0.50 | percentage point | 8.7 | a07_gap.csv: TiO2, water_Re 1200, column from_cp |
| 8.7 | pfTiGapM | −0.07 |  | not printed | a07_gap.csv: TiO2, water_Re 1200, column from_mu |
| 8.7 | pfTiGapSum | −0.06 |  | not printed | a07_gap.csv: TiO2, water_Re 1200, column sum |
| 8.7 | pfAshKB | 0.9989 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column kB |
| 8.7 | pfAshMuA | 1.0700 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column muA |
| 8.7 | pfAshMuB | 1.0282 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column muB |
| 8.7 | pfAshRho | 1.0072 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column rho |
| 8.7 | pfAshRcA | 1.0023 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column rho x column cpA |
| 8.7 | pfAshRcB | 0.9965 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column rho x column cpB |
| 8.7 | pfAshGap | +0.81 | percentage point | 8.7 | a07_gap.csv: palm ash, water_Re 1200, column gap_pts |
| 8.7 | pfAshGapK | +0.70 |  | 8.7 | a07_gap.csv: palm ash, water_Re 1200, column from_k |
| 8.7 | pfAshGapC | +0.18 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column from_cp |
| 8.7 | pfAshGapM | −0.05 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column from_mu |
| 8.7 | pfAshGapSum | +0.83 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column sum |
| 8.7 | pfHybKB | 1.0068 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column kB |
| 8.7 | pfHybMuA | 1.0703 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column muA |
| 8.7 | pfHybMuB | 1.0216 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column muB |
| 8.7 | pfHybRho | 1.0134 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column rho |
| 8.7 | pfHybRcA | 1.0084 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column rho x column cpA |
| 8.7 | pfHybRcB | 0.9974 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column rho x column cpB |
| 8.7 | pfHybGap | +0.36 | percentage point | 8.7 | a07_gap.csv: hybrid, water_Re 1200, column gap_pts |
| 8.7 | pfHybGapK | +0.10 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column from_k |
| 8.7 | pfHybGapC | +0.34 |  | 8.7 | a07_gap.csv: hybrid, water_Re 1200, column from_cp |
| 8.7 | pfHybGapM | −0.06 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column from_mu |
| 8.7 | pfHybGapSum | +0.38 |  | not printed | a07_gap.csv: hybrid, water_Re 1200, column sum |
| 8.7 | pfGapMisfit | 0.05 | percentage point | 8.7 | a07_gap.csv: nine rows, largest /misfit/ (sum of the three parts minus the solved difference) |
| 8.7 | pfTiRcApct | +1.44 |  | not printed | a07_gap.csv: TiO2, water_Re 1200, rho x cpA, as per cent above 1 |
| 8.7 | pfTiRcBpct | −0.18 |  | not printed | a07_gap.csv: TiO2, water_Re 1200, rho x cpB, as per cent above 1 |
| 8.7 | pfAshKp | 0.5 | W/m·K | 8.7 | TYPED: analysis/A07_the_project_fluids.md line 234 (placeholder conductivity of the ash particle, 0.5 W/m K); the property script in the scripts folder of the V3 results package carries the same value under PALM_ASH |
| 8.7 | pfAshCut | 5 to 8 |  | 8.7 | TYPED: analysis/A11_limits_and_threats.md line 30 and A01_data_inventory.md line 175 (planned cut of the ash, 5 to 8 micrometres) |
| 8.7 | pfDutyThr | 0.3 | % | 8.7 | analysis/scripts/a07_project_fluids.py, section 4: the ratio dQ/dh is quoted for runs with /dh/ > 0.3 % |
| 8.7 | pfDutyN | 15 |  | 8.7 | a07_duty.csv: number of runs with /dh/ > 0.3 |
| 8.7 | pfDutyHmin | −0.26 |  | 8.7 | a07_duty.csv: 18 runs, smallest dh |
| 8.7 | pfDutyHmax | +1.18 | % | 8.7 | a07_duty.csv: 18 runs, largest dh |
| 8.7 | pfDutyQmin | −0.13 |  | 8.7 | a07_duty.csv: 18 runs, smallest dQ |
| 8.7 | pfDutyQmax | +0.56 | % | 8.7 | a07_duty.csv: 18 runs, largest dQ |
| 8.7 | pfDutyRatLo | 0.20 |  | 8.7 | a07_duty.csv: 15 runs with /dh/ > 0.3, smallest dQ_over_dh |
| 8.7 | pfDutyRatHi | 0.53 |  | 8.7 | a07_duty.csv: 15 runs with /dh/ > 0.3, largest dQ_over_dh |
| 8.7 | pfDutyRatMed | 0.27 |  | 8.7 | a07_duty.csv: 15 runs with /dh/ > 0.3, median dQ_over_dh |
| 8.7 | pfShareLo | 28 |  | 8.7 | a07_duty.csv: smallest tube_share (Re-2000 flow), per cent |
| 8.7 | pfShareHi | 41 | % | 8.7 | a07_duty.csv: largest tube_share (Re-400 flow), per cent |
| 8.7 | pfEqWmin | −0.57 |  | 8.7 | a06_bases.csv: equal pumping power, 12 solved cells, smallest dh |
| 8.7 | pfEqWmax | +0.99 | % | 8.7 | a06_bases.csv: equal pumping power, 12 solved cells, largest dh |
| 8.7 | pfEqWAmax | 0.26 | % | 8.7 | a06_bases.csv: equal pumping power, set A, 6 solved cells, largest /dh/ |
| 8.7 | pfEqWTiBlo | +0.82 |  | 8.7 | a06_bases.csv: equal pumping power, TiO2, set B, water_Re 1200, dh |
| 8.7 | pfEqWTiBhi | +0.99 | % | 8.7 | a06_bases.csv: equal pumping power, TiO2, set B, water_Re 400, dh |
| 8.7 | pfTin | 22 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column T_nf_in_K minus 273.15 (inlet temperature of the tube-side fluid, C) |
| 8.7 | pfArea | 0.079168 |  | 8.7 | geometry: pi x D x L with D = 0.014 m and L = 1.8 m |
| 8.7 | pfCwQ | 192.906 |  | 8.7 | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column Q_W |
| 8.7 | pfCwTin | 295.15 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column T_nf_in_K |
| 8.7 | pfCwTout | 307.79254 |  | 8.7 | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column T_nf_out_K |
| 8.7 | pfCwTw | 311.9439 |  | 8.7 | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column T_wall_i_K |
| 8.7 | pfCwTb | 301.4713 |  | 8.7 | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column T_bulk_nf_K |
| 8.7 | pfCwdT | 10.4726 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column T_wall_i_K minus T_bulk_nf_K |
| 8.7 | pfCwh | 232.67 |  | 8.7 | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column h_W_m2K |
| 8.7 | pfCnQ | 193.978 |  | 8.7 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column Q_W |
| 8.7 | pfCnTin | 295.15 |  | 8.7 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column T_nf_in_K |
| 8.7 | pfCnTout | 307.68237 |  | 8.7 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column T_nf_out_K |
| 8.7 | pfCnTw | 311.8378 |  | 8.7 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column T_wall_i_K |
| 8.7 | pfCnTb | 301.4162 |  | 8.7 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column T_bulk_nf_K |
| 8.7 | pfCndT | 10.4216 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column T_wall_i_K minus T_bulk_nf_K |
| 8.7 | pfCnh | 235.11 |  | 8.7 | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column h_W_m2K |
| 8.7 | pfImRa | 3.9312 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re400, column mdot_nf (kg/s) x 1000 |
| 8.7 | pfIhRa | 238.511 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re400, column h_W_m2K |
| 8.7 | pfImRb | 8.3342 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re800, column mdot_nf (kg/s) x 1000 |
| 8.7 | pfIhRb | 292.571 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re800, column h_W_m2K |
| 8.7 | pfImRc | 12.7828 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column mdot_nf (kg/s) x 1000 |
| 8.7 | pfIhRc | 332.545 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1200, column h_W_m2K |
| 8.7 | pfImRd | 17.2472 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1600, column mdot_nf (kg/s) x 1000 |
| 8.7 | pfIhRd | 365.893 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re1600, column h_W_m2K |
| 8.7 | pfImRe | 21.7196 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re2000, column mdot_nf (kg/s) x 1000 |
| 8.7 | pfIhRe | 395.139 |  | not printed | campaign V2 block B4, run B4_rig_TiO2_0p6_p006_mA_Re2000, column h_W_m2K |
| 8.7 | pfIwm | 7.7584 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re800, column mdot_nf (kg/s) x 1000 |
| 8.7 | pfIwh | 285.379 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re800, column h_W_m2K |
| 8.7 | pfIrho | 1.01951 |  | not printed | a07_equal_flow_all.csv: TiO2 0.6 %, set A, column mdot_ratio (density ratio at 22 C, from the solved runs at equal volumetric flow) |
| 8.7 | pfImt | 7.9098 |  | not printed | target mass flow: column mdot_ratio of a07_equal_flow_all.csv x mdot_nf of run B4_rig_water_p000_mB_Re800, x 1000 |
| 8.7 | pfIhCub | 288.238 |  | not printed | a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 800, column dh_interp, as h = h_W_m2K of run B4_rig_water_p000_mB_Re800 x (1 + dh_interp/100); it is the shape-preserving cubic (scipy PchipInterpolator) through ln h against ln mdot of the five runs B4_rig_TiO2_0p6_p006_mA_Re400..2000, read at the target mass flow (a07_project_fluids.py: interp_to), repeated here |
| 8.7 | pfIexp | 0.2719 |  | not printed | runs B4_rig_TiO2_0p6_p006_mA_Re400 and _Re800: ln(ratio of h_W_m2K) / ln(ratio of mdot_nf) |
| 8.7 | pfIhLin | 288.443 |  | not printed | straight line in ln h against ln mdot between runs B4_rig_TiO2_0p6_p006_mA_Re400 and _Re800, read at the target mass flow |
| 8.7 | pfIline | 0.07 |  | not printed | straight line minus cubic, as per cent of the h of run B4_rig_water_p000_mB_Re800 |
| 8.7 | pfHwh | 232.670 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re400, column h_W_m2K |
| 8.7 | pfHTih | 235.108 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re400, column h_W_m2K |
| 8.7 | pfHTid | +1.05 |  | 8.7 | a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column TiO2_h |
| 8.7 | pfHTidU | 1.05 |  | not printed | a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column TiO2_h (without sign, for the mean) |
| 8.7 | pfHAshh | 234.365 |  | not printed | campaign V3 block E, run E_rig_WA_0p6_p006_mA_eqQ_Re400, column h_W_m2K |
| 8.7 | pfHAshd | +0.73 | % | 8.7 | a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column ash_h |
| 8.7 | pfHAshdU | 0.73 |  | not printed | a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column ash_h (without sign, for the mean) |
| 8.7 | pfHHybh | 234.737 |  | not printed | campaign V3 block E, run E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re400, column h_W_m2K |
| 8.7 | pfHHybd | +0.89 | % | 8.7 | a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column hyb_h |
| 8.7 | pfHHybdU | 0.89 |  | not printed | a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column hyb_h (without sign, for the mean) |
| 8.7 | pfHmean | 0.89 |  | not printed | a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, mean of columns TiO2_h and ash_h |
| 8.7 | pfDTw | 307.0174 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column T_wall_i_K |
| 8.7 | pfDTb | 297.5818 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column T_bulk_nf_K |
| 8.7 | pfDTh | 327.1226 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column T_bulk_hw_K |
| 8.7 | pfDshare | 0.3194 |  | 8.7 | tube-side share of the resistance: (T_wall_i_K - T_bulk_nf_K) / (T_bulk_hw_K - T_bulk_nf_K) of run B4_rig_water_p000_mB_Re1200 |
| 8.7 | pfDQw | 242.18009 |  | not printed | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column Q_W |
| 8.7 | pfDQA | 242.99142 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mA_eqQ_Re1200, column Q_W |
| 8.7 | pfDdhA | 0.96 | % | 8.7 | a07_duty.csv: TiO2_0p6, set A, water_Re 1200, column dh (without sign, for the substitution) |
| 8.7 | pfDestA | 0.31 | % | 8.7 | tube-side share of run B4_rig_water_p000_mB_Re1200 x column dh of a07_duty.csv (TiO2_0p6, set A, water_Re 1200) |
| 8.7 | pfDcapA | +1.44 | % | 8.7 | a07_duty.csv: TiO2_0p6, set A, water_Re 1200, column dCap (change of mdot x cp against water) |
| 8.7 | pfDratA | 0.35 |  | not printed | a07_duty.csv: TiO2_0p6, set A, water_Re 1200, column dQ_over_dh |
| 8.7 | pfDTbShiftA | −26 |  | not printed | runs E_rig_TiO2_0p6_p006_mA_eqQ_Re1200 and B4_rig_water_p000_mB_Re1200: difference of column T_bulk_nf_K, in mK |
| 8.7 | pfDQB | 242.80793 |  | not printed | campaign V3 block E, run E_rig_TiO2_0p6_p006_mB_eqQ_Re1200, column Q_W |
| 8.7 | pfDdhB | 1.05 |  | not printed | a07_duty.csv: TiO2_0p6, set B, water_Re 1200, column dh (without sign, for the substitution) |
| 8.7 | pfDestB | 0.34 |  | not printed | tube-side share of run B4_rig_water_p000_mB_Re1200 x column dh of a07_duty.csv (TiO2_0p6, set B, water_Re 1200) |
| 8.7 | pfDcapB | −0.18 | % | 8.7 | a07_duty.csv: TiO2_0p6, set B, water_Re 1200, column dCap (change of mdot x cp against water) |
| 8.7 | pfDratB | 0.25 |  | not printed | a07_duty.csv: TiO2_0p6, set B, water_Re 1200, column dQ_over_dh |
| 8.7 | pfDTbShiftB | +11 |  | not printed | runs E_rig_TiO2_0p6_p006_mB_eqQ_Re1200 and B4_rig_water_p000_mB_Re1200: difference of column T_bulk_nf_K, in mK |
| 8.7 | pfExpA | 0.757 |  | not printed | a08_rule.csv: water_Re 1200, column a (exponent of h on conductivity; campaign V4, block D) |
| 8.7 | pfExpC | −0.0132 |  | not printed | a08_rule.csv: water_Re 1200, column c_mu15 (exponent of h on viscosity; campaign V4, block D) |
| 8.7 | pfExpB | 0.307 |  | not printed | a06_water_curve.csv: mean of the exponents of h on mdot between Re 800 and 1200 and between Re 1200 and 1600 |
| 8.7 | pfExpBa | 0.297 |  | not printed | a06_water_curve.csv: ln(h) against ln(mdot) between Re 800 and 1200 |
| 8.7 | pfExpBb | 0.317 |  | not printed | a06_water_curve.csv: ln(h) against ln(mdot) between Re 1200 and 1600 |
| 8.7 | pfAshKA | 1.0082 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column kA |
| 8.7 | pfAshAhThree | +0.588 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column dh_A (three decimals, for the difference) |
| 8.7 | pfAshBhThree | −0.225 |  | not printed | a07_gap.csv: palm ash, water_Re 1200, column dh_B (three decimals, for the difference) |
| 8.7 | pfAshKBpct | 0.11 | % | 8.7 | a07_gap.csv: palm ash, water_Re 1200, column kB, as per cent below 1 |
| 8.7 | pfWk | 0.605 | W/m·K | 8.7 | campaign V2 block B4, run B4_rig_water_p000_mB_Re1200, column k_nf (water at its bulk temperature) |
| 8.8 | dmRunsT | 50 |  | 8.8 | V4 ALL_RESULTS.csv, rows of block T |
| 8.8 | dmRunsD | 70 |  | 8.8 | V4 ALL_RESULTS.csv, rows of block D |
| 8.8 | dmKrOne | 1.025 |  | 8.8 | a08_T.csv, TiO2 1 % brinkman, Re-1200 flow, column k_r |
| 8.8 | dmRcOne | 0.997 |  | 8.8 | a08_T.csv, TiO2 1 % brinkman, Re-1200 flow, rho_r x cp_r |
| 8.8 | dmMuDOne | 1.025 |  | 8.8 | a08_T.csv, TiO2 1 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmEvDOne | +1.69 to +1.98 | % | 8.8 | a08_T_summary.csv, 1 % brinkman, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpDOne | 1.03 |  | 8.8 | a08_T_summary.csv, 1 % brinkman, columns dP_r_min, dP_r_max |
| 8.8 | dmEwDOneA | +1.65 |  | 8.8 | a08_T.csv, 1 % brinkman, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDOneB | +1.48 |  | 8.8 | a08_T.csv, 1 % brinkman, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDOneC | +1.38 |  | 8.8 | a08_T.csv, 1 % brinkman, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDOneD | +1.31 |  | 8.8 | a08_T.csv, 1 % brinkman, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDOneE | not solved |  | 8.8 | a08_T.csv, 1 % brinkman, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmMuCOne | 1.080 |  | 8.8 | a08_T.csv, TiO2 1 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmEvCOne | +1.53 to +1.96 |  | 8.8 | a08_T_summary.csv, 1 % kd_agg3, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpCOne | 1.07 to 1.08 |  | 8.8 | a08_T_summary.csv, 1 % kd_agg3, columns dP_r_min, dP_r_max |
| 8.8 | dmEwCOneA | +1.01 |  | 8.8 | a08_T.csv, 1 % kd_agg3, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCOneB | +0.79 |  | 8.8 | a08_T.csv, 1 % kd_agg3, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCOneC | +0.65 |  | 8.8 | a08_T.csv, 1 % kd_agg3, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCOneD | +0.57 |  | 8.8 | a08_T.csv, 1 % kd_agg3, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCOneE | not solved |  | 8.8 | a08_T.csv, 1 % kd_agg3, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmKrTwo | 1.050 |  | 8.8 | a08_T.csv, TiO2 2 % brinkman, Re-1200 flow, column k_r |
| 8.8 | dmRcTwo | 0.994 |  | 8.8 | a08_T.csv, TiO2 2 % brinkman, Re-1200 flow, rho_r x cp_r |
| 8.8 | dmMuDTwo | 1.051 |  | 8.8 | a08_T.csv, TiO2 2 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmEvDTwo | +3.40 to +3.99 |  | 8.8 | a08_T_summary.csv, 2 % brinkman, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpDTwo | 1.05 to 1.06 |  | 8.8 | a08_T_summary.csv, 2 % brinkman, columns dP_r_min, dP_r_max |
| 8.8 | dmEwDTwoA | +3.32 |  | 8.8 | a08_T.csv, 2 % brinkman, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTwoB | +2.96 |  | 8.8 | a08_T.csv, 2 % brinkman, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTwoC | +2.76 |  | 8.8 | a08_T.csv, 2 % brinkman, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTwoD | +2.64 |  | 8.8 | a08_T.csv, 2 % brinkman, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTwoE | not solved |  | 8.8 | a08_T.csv, 2 % brinkman, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmMuCTwo | 1.170 |  | 8.8 | a08_T.csv, TiO2 2 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmEvCTwo | +3.08 to +3.94 |  | 8.8 | a08_T_summary.csv, 2 % kd_agg3, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpCTwo | 1.15 to 1.17 |  | 8.8 | a08_T_summary.csv, 2 % kd_agg3, columns dP_r_min, dP_r_max |
| 8.8 | dmEwCTwoA | +1.97 |  | 8.8 | a08_T.csv, 2 % kd_agg3, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCTwoB | +1.52 |  | 8.8 | a08_T.csv, 2 % kd_agg3, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCTwoC | +1.24 |  | 8.8 | a08_T.csv, 2 % kd_agg3, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCTwoD | +1.07 |  | 8.8 | a08_T.csv, 2 % kd_agg3, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCTwoE | not solved |  | 8.8 | a08_T.csv, 2 % kd_agg3, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmKrFive | 1.127 |  | 8.8 | a08_T.csv, TiO2 5 % brinkman, Re-1200 flow, column k_r |
| 8.8 | dmRcFive | 0.985 |  | 8.8 | a08_T.csv, TiO2 5 % brinkman, Re-1200 flow, rho_r x cp_r |
| 8.8 | dmMuDFive | 1.134 |  | 8.8 | a08_T.csv, TiO2 5 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmEvDFive | +8.63 to +10.21 |  | 8.8 | a08_T_summary.csv, 5 % brinkman, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpDFive | 1.14 to 1.15 |  | 8.8 | a08_T_summary.csv, 5 % brinkman, columns dP_r_min, dP_r_max |
| 8.8 | dmEwDFiveA | +8.4 |  | 8.8 | a08_T.csv, 5 % brinkman, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFiveB | +7.5 |  | 8.8 | a08_T.csv, 5 % brinkman, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFiveC | +7.0 |  | 8.8 | a08_T.csv, 5 % brinkman, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFiveD | +6.6 |  | 8.8 | a08_T.csv, 5 % brinkman, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFiveE | not solved |  | 8.8 | a08_T.csv, 5 % brinkman, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmMuCFive | 1.536 |  | 8.8 | a08_T.csv, TiO2 5 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmEvCFive | +7.74 to +10.08 |  | 8.8 | a08_T_summary.csv, 5 % kd_agg3, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpCFive | 1.46 to 1.52 |  | 8.8 | a08_T_summary.csv, 5 % kd_agg3, columns dP_r_min, dP_r_max |
| 8.8 | dmEwCFiveA | +4.5 |  | 8.8 | a08_T.csv, 5 % kd_agg3, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCFiveB | +3.3 |  | 8.8 | a08_T.csv, 5 % kd_agg3, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCFiveC | +2.6 |  | 8.8 | a08_T.csv, 5 % kd_agg3, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCFiveD | +2.1 |  | 8.8 | a08_T.csv, 5 % kd_agg3, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCFiveE | not solved |  | 8.8 | a08_T.csv, 5 % kd_agg3, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmKrTen | 1.265 |  | 8.8 | a08_T.csv, TiO2 10 % brinkman, Re-1200 flow, column k_r |
| 8.8 | dmRcTen | 0.970 |  | 8.8 | a08_T.csv, TiO2 10 % brinkman, Re-1200 flow, rho_r x cp_r |
| 8.8 | dmMuDTen | 1.296 |  | 8.8 | a08_T.csv, TiO2 10 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmEvDTen | +17.68 to +21.25 |  | 8.8 | a08_T_summary.csv, 10 % brinkman, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpDTen | 1.31 |  | 8.8 | a08_T_summary.csv, 10 % brinkman, columns dP_r_min, dP_r_max |
| 8.8 | dmEwDTenA | +17.3 |  | 8.8 | a08_T.csv, 10 % brinkman, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTenB | +15.3 |  | 8.8 | a08_T.csv, 10 % brinkman, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTenC | +14.1 |  | 8.8 | a08_T.csv, 10 % brinkman, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTenD | +13.4 |  | 8.8 | a08_T.csv, 10 % brinkman, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDTenE | not solved |  | 8.8 | a08_T.csv, 10 % brinkman, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmMuCTen | 2.81 |  | 8.8 | a08_T.csv, TiO2 10 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmEvCTen | +15.79 to +20.99 |  | 8.8 | a08_T_summary.csv, 10 % kd_agg3, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpCTen | 2.49 to 2.74 |  | 8.8 | a08_T_summary.csv, 10 % kd_agg3, columns dP_r_min, dP_r_max |
| 8.8 | dmEwCTenA | +6.7 | % | 8.8 | a08_T.csv, 10 % kd_agg3, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCTenB | +4.1 |  | 8.8 | a08_T.csv, 10 % kd_agg3, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCTenC | +2.4 |  | 8.8 | a08_T.csv, 10 % kd_agg3, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCTenD | not solved |  | 8.8 | a08_T.csv, 10 % kd_agg3, Re-1600 flow, column dh_eqW (in_range False) |
| 8.8 | dmEwCTenE | not solved |  | 8.8 | a08_T.csv, 10 % kd_agg3, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmKrFifteen | 1.417 |  | 8.8 | a08_T.csv, TiO2 15 % brinkman, Re-1200 flow, column k_r |
| 8.8 | dmRcFifteen | 0.955 |  | 8.8 | a08_T.csv, TiO2 15 % brinkman, Re-1200 flow, rho_r x cp_r |
| 8.8 | dmMuDFifteen | 1.492 |  | 8.8 | a08_T.csv, TiO2 15 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmEvDFifteen | +27.26 to +33.25 | % | 8.8 | a08_T_summary.csv, 15 % brinkman, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpDFifteen | 1.51 |  | 8.8 | a08_T_summary.csv, 15 % brinkman, columns dP_r_min, dP_r_max |
| 8.8 | dmEwDFifteenA | +26.6 |  | 8.8 | a08_T.csv, 15 % brinkman, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFifteenB | +23.5 |  | 8.8 | a08_T.csv, 15 % brinkman, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFifteenC | +21.5 |  | 8.8 | a08_T.csv, 15 % brinkman, Re-1200 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFifteenD | +20.4 |  | 8.8 | a08_T.csv, 15 % brinkman, Re-1600 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwDFifteenE | not solved |  | 8.8 | a08_T.csv, 15 % brinkman, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmMuCFifteen | 7.80 |  | 8.8 | a08_T.csv, TiO2 15 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmEvCFifteen | +24.48 to +32.89 |  | 8.8 | a08_T_summary.csv, 15 % kd_agg3, columns dh_eqV_min, dh_eqV_max (five flows) |
| 8.8 | dmDpCFifteen | 6.45 to 7.50 |  | 8.8 | a08_T_summary.csv, 15 % kd_agg3, columns dP_r_min, dP_r_max |
| 8.8 | dmEwCFifteenA | +2.9 | % | 8.8 | a08_T.csv, 15 % kd_agg3, Re-400 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCFifteenB | −1.6 | % | 8.8 | a08_T.csv, 15 % kd_agg3, Re-800 flow, column dh_eqW (in_range True) |
| 8.8 | dmEwCFifteenC | not solved |  | 8.8 | a08_T.csv, 15 % kd_agg3, Re-1200 flow, column dh_eqW (in_range False) |
| 8.8 | dmEwCFifteenD | not solved |  | 8.8 | a08_T.csv, 15 % kd_agg3, Re-1600 flow, column dh_eqW (in_range False) |
| 8.8 | dmEwCFifteenE | not solved |  | 8.8 | a08_T.csv, 15 % kd_agg3, Re-2000 flow, column dh_eqW (in_range False) |
| 8.8 | dmEvLow | +1.7 |  | not printed | a08_T_summary.csv, 1 % brinkman, dh_eqV_min |
| 8.8 | dmEvHigh | +33 |  | not printed | a08_T_summary.csv, 15 % brinkman, dh_eqV_max |
| 8.8 | dmPerPct | 1.8 |  | not printed | a08_T_summary.csv, 1 and 2 % brinkman, dh_eqV_mean divided by the loading |
| 8.8 | dmGapLow | 0.02 |  | not printed | a08_T.csv, dh_eqV brinkman minus kd_agg3, smallest of 25 cells |
| 8.8 | dmGapHigh | 2.8 | percentage point | 8.8 | a08_T.csv, dh_eqV brinkman minus kd_agg3, largest of 25 cells |
| 8.8 | dmDqLoFifteen | +5.0 |  | not printed | a08_T_summary.csv, 15 % brinkman, dQ_eqV_min |
| 8.8 | dmDqHiFifteen | +7.1 |  | not printed | a08_T_summary.csv, 15 % brinkman, dQ_eqV_max |
| 8.8 | dmHqLow | 3.7 |  | not printed | a08_T_summary.csv, smallest dh_over_dQ_min of the ten fluids |
| 8.8 | dmHqHigh | 5.5 |  | not printed | a08_T_summary.csv, largest dh_over_dQ_max of the ten fluids |
| 8.8 | dmCellsEmpty | 13 |  | not printed | a08_T.csv, rows with in_range False |
| 8.8 | dmCellsAll | 50 |  | not printed | a08_T.csv, rows |
| 8.8 | dmPowerMax | 6.4 |  | not printed | a08_T.csv, largest W_over_water_max of the rows not in range |
| 8.8 | dmEwDFifteenLo | +20.4 |  | 8.8 | a08_T_summary.csv, 15 % brinkman, dh_eqW_min (four flows in range) |
| 8.8 | dmEwDFifteenHi | +26.6 | % | 8.8 | a08_T_summary.csv, 15 % brinkman, dh_eqW_max (four flows in range) |
| 8.8 | dmPchipLow | 0.05 |  | not printed | a08_T_summary.csv, 1 %, column pchip_max_diff (largest of the two rules) |
| 8.8 | dmPchipHigh | 0.25 |  | not printed | a08_T_summary.csv, largest pchip_max_diff of the ten fluids |
| 8.8 | dmAA | 0.8477 |  | not printed | a08_rule.csv, Re-400 flow, column a |
| 8.8 | dmCA | −0.0033 |  | not printed | a08_rule.csv, Re-400 flow, column c_mu15 |
| 8.8 | dmDA | 0.9514 |  | not printed | a08_rule.csv, Re-400 flow, column d_mu15 |
| 8.8 | dmBetaA | 0.1251 |  | not printed | a08_rule.csv, Re-400 flow, column beta_used (segment above) |
| 8.8 | dmMA | 6.93 |  | 8.8 | a08_rule.csv, Re-400 flow, column m_mu15 |
| 8.8 | dmMthreeA | 6.91 |  | not printed | a08_rule.csv, Re-400 flow, column m_mu3 |
| 8.8 | dmCellA | 6.96, 6.93 |  | not printed | a08_breakeven.csv, Re-400 flow, column m (cells bracketed inside the solved range) |
| 8.8 | dmAB | 0.7888 |  | not printed | a08_rule.csv, Re-800 flow, column a |
| 8.8 | dmCB | −0.0079 |  | not printed | a08_rule.csv, Re-800 flow, column c_mu15 |
| 8.8 | dmDB | 0.9103 |  | not printed | a08_rule.csv, Re-800 flow, column d_mu15 |
| 8.8 | dmBetaB | 0.1355 |  | not printed | a08_rule.csv, Re-800 flow, column beta_used (segment above) |
| 8.8 | dmMB | 6.01 |  | not printed | a08_rule.csv, Re-800 flow, column m_mu15 |
| 8.8 | dmMthreeB | 5.99 |  | not printed | a08_rule.csv, Re-800 flow, column m_mu3 |
| 8.8 | dmCellB | 6.01, 5.96 |  | not printed | a08_breakeven.csv, Re-800 flow, column m (cells bracketed inside the solved range) |
| 8.8 | dmAC | 0.7568 |  | not printed | a08_rule.csv, Re-1200 flow, column a |
| 8.8 | dmCC | −0.0132 |  | not printed | a08_rule.csv, Re-1200 flow, column c_mu15 |
| 8.8 | dmDC | 0.8726 |  | not printed | a08_rule.csv, Re-1200 flow, column d_mu15 |
| 8.8 | dmBetaC | 0.1426 |  | not printed | a08_rule.csv, Re-1200 flow, column beta_used (segment above) |
| 8.8 | dmMC | 5.50 |  | not printed | a08_rule.csv, Re-1200 flow, column m_mu15 |
| 8.8 | dmMthreeC | 5.50 |  | not printed | a08_rule.csv, Re-1200 flow, column m_mu3 |
| 8.8 | dmCellC | 5.49, 5.45 |  | not printed | a08_breakeven.csv, Re-1200 flow, column m (cells bracketed inside the solved range) |
| 8.8 | dmAD | 0.7385 |  | not printed | a08_rule.csv, Re-1600 flow, column a |
| 8.8 | dmCD | −0.0189 |  | not printed | a08_rule.csv, Re-1600 flow, column c_mu15 |
| 8.8 | dmDD | 0.8383 |  | not printed | a08_rule.csv, Re-1600 flow, column d_mu15 |
| 8.8 | dmBetaD | 0.1472 |  | not printed | a08_rule.csv, Re-1600 flow, column beta_used (segment above) |
| 8.8 | dmMD | 5.19 |  | not printed | a08_rule.csv, Re-1600 flow, column m_mu15 |
| 8.8 | dmMthreeD | 5.21 |  | not printed | a08_rule.csv, Re-1600 flow, column m_mu3 |
| 8.8 | dmCellD | none in range |  | not printed | a08_breakeven.csv, Re-1600 flow, column m (cells bracketed inside the solved range) |
| 8.8 | dmAE | 0.7266 |  | not printed | a08_rule.csv, Re-2000 flow, column a |
| 8.8 | dmCE | −0.0244 |  | not printed | a08_rule.csv, Re-2000 flow, column c_mu15 |
| 8.8 | dmDE | 0.8080 |  | not printed | a08_rule.csv, Re-2000 flow, column d_mu15 |
| 8.8 | dmBetaE | 0.1472 |  | not printed | a08_rule.csv, Re-2000 flow, column beta_used (segment below (no solved water above Re 2000)) |
| 8.8 | dmME | 5.07 |  | 8.8 | a08_rule.csv, Re-2000 flow, column m_mu15 |
| 8.8 | dmMthreeE | 5.11 |  | not printed | a08_rule.csv, Re-2000 flow, column m_mu3 |
| 8.8 | dmCellE | none in range |  | not printed | a08_breakeven.csv, Re-2000 flow, column m (cells bracketed inside the solved range) |
| 8.8 | dmCellsDirect | 6 |  | not printed | a08_breakeven.csv, cells with a break-even value |
| 8.8 | dmCellsPossible | 15 |  | not printed | a08_breakeven.csv, rows |
| 8.8 | dmCellGap | 0.05 |  | not printed | a08_breakeven.csv column m against a08_rule.csv column m_mu15, largest difference of the six cells, rounded up |
| 8.8 | dmMuGap | 0.04 |  | not printed | a08_rule.csv, largest /m_mu15 - m_mu3/ of the five flows |
| 8.8 | dmAhi | 0.85 |  | not printed | a08_rule.csv, Re-400 flow, column a |
| 8.8 | dmAlo | 0.73 |  | not printed | a08_rule.csv, Re-2000 flow, column a |
| 8.8 | dmChi | −0.003 |  | not printed | a08_rule.csv, Re-400 flow, column c_mu15 |
| 8.8 | dmClo | −0.024 |  | not printed | a08_rule.csv, Re-2000 flow, column c_mu15 |
| 8.8 | dmDhi | 0.95 |  | not printed | a08_rule.csv, Re-400 flow, column d_mu15 |
| 8.8 | dmDlo | 0.81 |  | not printed | a08_rule.csv, Re-2000 flow, column d_mu15 |
| 8.8 | dmBetaLo | 0.125 |  | not printed | a08_rule.csv, Re-400 flow, column beta_used |
| 8.8 | dmBetaHi | 0.147 |  | not printed | a08_rule.csv, Re-2000 flow, column beta_used |
| 8.8 | dmMhi | 6.9 |  | not printed | a08_rule.csv, Re-400 flow, column m_mu15 |
| 8.8 | dmMlo | 5.1 |  | not printed | a08_rule.csv, Re-2000 flow, column m_mu15 |
| 8.8 | dmBlo | 0.27 |  | 8.8 | a06_water_curve.csv, slope of ln h against ln mdot, Re 400 to 800 |
| 8.8 | dmBhi | 0.33 |  | 8.8 | a06_water_curve.csv, slope of ln h against ln mdot, Re 1600 to 2000 |
| 8.8 | dmWhGen | 324.20 |  | not printed | V4 block D, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, column h_W_m2K |
| 8.8 | dmWhK | 348.45 |  | not printed | V4 block D, case D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200, column h_W_m2K |
| 8.8 | dmWhKratio | 1.0748 |  | not printed | ratio of the two values of h above |
| 8.8 | dmWlnHk | 0.07213 |  | not printed | natural logarithm of the ratio above |
| 8.8 | dmWlnK | 0.09531 |  | not printed | natural logarithm of 1.1 |
| 8.8 | dmWa | 0.7568 |  | 8.8 | a08_rule.csv, Re-1200 flow, column a (repeated here from the two runs) |
| 8.8 | dmWhWater | 324.21 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re1200, column h_W_m2K |
| 8.8 | dmWhMu | 322.47 |  | not printed | V4 block D, case D_rig_GEN_k100_mu150_p000_gen_eqQ_Re1200, column h_W_m2K |
| 8.8 | dmWhMuRatio | 0.99466 |  | not printed | ratio of h of the run with 1.5 times the viscosity to the run above, from the two values as printed (two decimals) |
| 8.8 | dmWlnHmu | −0.00535 |  | not printed | natural logarithm of the ratio above as printed (five decimals) |
| 8.8 | dmWlnMu | 0.40547 |  | not printed | natural logarithm of 1.5 |
| 8.8 | dmWc | −0.0132 |  | 8.8 | a08_rule.csv, Re-1200 flow, column c_mu15 (repeated here from the two runs) |
| 8.8 | dmWvdot | 11.9248 |  | not printed | V4 block D, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, mdot_nf / rho_nf, in cm3/s |
| 8.8 | dmWvdotLmin | 0.715 |  | not printed | V4 block D, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, mdot_nf / rho_nf, in L/min |
| 8.8 | dmWdpGen | 22.207 |  | not printed | V4 block D, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, column dP_Pa |
| 8.8 | dmWdpMu | 31.634 |  | not printed | V4 block D, case D_rig_GEN_k100_mu150_p000_gen_eqQ_Re1200, column dP_Pa |
| 8.8 | dmWpGen | 264.81 |  | not printed | V4 block D, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200, column pump_W, in microwatt |
| 8.8 | dmWpMu | 377.22 |  | not printed | V4 block D, case D_rig_GEN_k100_mu150_p000_gen_eqQ_Re1200, column pump_W, in microwatt |
| 8.8 | dmWpRatio | 1.4245 |  | not printed | ratio of the two pumping powers above |
| 8.8 | dmWlnP | 0.35382 |  | not printed | natural logarithm of the ratio above |
| 8.8 | dmWd | 0.8726 |  | 8.8 | a08_rule.csv, Re-1200 flow, column d_mu15 (repeated here from the two runs) |
| 8.8 | dmWhWaterHi | 356.62 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re1600, column h_W_m2K |
| 8.8 | dmWpWater | 264.81 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re1200, column pump_W, in microwatt |
| 8.8 | dmWpWaterHi | 516.66 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re1600, column pump_W, in microwatt |
| 8.8 | dmWhWratio | 1.1000 |  | not printed | ratio of h of water, Re 1600 to Re 1200 |
| 8.8 | dmWpWratio | 1.9511 |  | not printed | ratio of the pumping power of water, Re 1600 to Re 1200 |
| 8.8 | dmWlnHw | 0.09531 |  | not printed | natural logarithm of the printed ratio of h above |
| 8.8 | dmWlnPw | 0.66839 |  | not printed | natural logarithm of the printed ratio of pumping power above |
| 8.8 | dmWbeta | 0.1426 |  | 8.8 | a08_rule.csv, Re-1200 flow, column beta_used (repeated here from the two runs) |
| 8.8 | dmWdoubling | 9 |  | not printed | 2^beta - 1 with beta of the Re-400 flow, a08_rule.csv |
| 8.8 | dmWdoublingHi | 11 |  | not printed | 2^beta - 1 with beta of the Re-2000 flow, a08_rule.csv |
| 8.8 | dmWbetaD | 0.1244 |  | 8.8 | product of beta and d above |
| 8.8 | dmWdenom | 0.1376 |  | 8.8 | beta d minus c, from the values above |
| 8.8 | dmWm | 5.50 |  | 8.8 | a08_rule.csv, Re-1200 flow, column m_mu15 (repeated here from the four exponents) |
| 8.8 | dmWhWaterLo | 285.38 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re800, column h_W_m2K |
| 8.8 | dmWmdotLo | 7.758 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re800, column mdot_nf, in g/s |
| 8.8 | dmWmdot | 11.913 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re1200, column mdot_nf, in g/s |
| 8.8 | dmWmdotHi | 16.083 |  | not printed | V2 block B4, case B4_rig_water_p000_mB_Re1600, column mdot_nf, in g/s |
| 8.8 | dmWbOne | 0.2975 |  | not printed | slope of ln h against ln mdot, water Re 800 to 1200 |
| 8.8 | dmWbTwo | 0.3175 |  | not printed | slope of ln h against ln mdot, water Re 1200 to 1600 |
| 8.8 | dmWb | 0.3075 |  | not printed | mean of the two slopes above (b_at of a08_loading_design_map.py) |
| 8.8 | dmWbOverA | 0.4063 |  | not printed | b divided by a, Re-1200 flow |
| 8.8 | dmWkr | 1.4165 |  | not printed | a08_T.csv, 15 % brinkman, Re-1200 flow, column k_r (V4 block T, case T_rig_TiO2_brk_p150_mB_eqQ_Re1200, k_nf over water's) |
| 8.8 | dmWrhor | 1.4881 |  | not printed | a08_T.csv, 15 % brinkman, Re-1200 flow, column rho_r |
| 8.8 | dmWcpr | 0.6415 |  | not printed | a08_T.csv, 15 % brinkman, Re-1200 flow, column cp_r |
| 8.8 | dmWrc | 0.9546 |  | not printed | product of the density and specific-heat ratios above |
| 8.8 | dmWrcPow | 0.9813 |  | not printed | (rho c_p)_r to the power b/a |
| 8.8 | dmWkeff | 1.390 |  | 8.8 | a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column k_eff |
| 8.8 | dmWbreak | 6.1 |  | 8.8 | a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmWmur | 1.492 |  | 8.8 | a08_T.csv, 15 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmWhNf | 417.88 |  | not printed | V4 block T, case T_rig_TiO2_brk_p150_mB_eqQ_Re1200, column h_W_m2K |
| 8.8 | dmWpNf | 400.17 |  | not printed | V4 block T, case T_rig_TiO2_brk_p150_mB_eqQ_Re1200, column pump_W, in microwatt |
| 8.8 | dmWpNfRatio | 1.5111 |  | not printed | a08_T.csv, 15 % brinkman, Re-1200 flow, column W_r |
| 8.8 | dmWpNfPow | 1.0606 |  | not printed | the pumping-power ratio above to the power beta |
| 8.8 | dmWhWaterAt | 343.9 |  | not printed | a08_T.csv, 15 % brinkman, Re-1200 flow: h / (1 + dh_eqW/100), water at the fluid's pumping power |
| 8.8 | dmWgain | +21.5 | % | 8.8 | a08_T.csv, 15 % brinkman, Re-1200 flow, column dh_eqW |
| 8.8 | dmWmuPowD | 1.42 |  | not printed | mu_r to the power d, from the values above |
| 8.8 | dmClumpMuB | 7.77 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-800 flow, column mu_r |
| 8.8 | dmClumpBreakB | 7.33 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-800 flow, column mu_breakeven_rule |
| 8.8 | dmClumpMuC | 7.80 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmClumpPowerC | 2.1 |  | not printed | a08_T.csv, 15 % kd_agg3, Re-1200 flow, column W_over_water_max |
| 8.8 | dmClumpMuA | 7.71 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-400 flow, column mu_r |
| 8.8 | dmClumpBreakA | 10.1 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-400 flow, column mu_breakeven_rule |
| 8.8 | dmCellsTested | 49 |  | 8.8 | a08_apply_rule.csv, rows with a solved equal-pumping-power result; column agrees is yes in all |
| 8.8 | dmCellsTestedT | 37 |  | not printed | a08_apply_rule.csv, tested rows of block T |
| 8.8 | dmCellsTestedP | 12 |  | not printed | a08_apply_rule.csv, tested rows of the project's fluids at 0.6 % |
| 8.8 | dmRtOneDKeff | 1.023 |  | not printed | a08_apply_rule.csv, TiO2 1 % brinkman, Re-1200 flow, column k_eff |
| 8.8 | dmRtOneDMu | 1.025 |  | not printed | a08_apply_rule.csv, TiO2 1 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmRtOneDBe | 1.135 |  | not printed | a08_apply_rule.csv, TiO2 1 % brinkman, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtOneDSays | yes |  | not printed | a08_apply_rule.csv, TiO2 1 % brinkman, Re-1200 flow, column rule_says |
| 8.8 | dmRtOneDDh | +1.38 |  | not printed | a08_apply_rule.csv, TiO2 1 % brinkman, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtOneCKeff | 1.023 |  | not printed | a08_apply_rule.csv, TiO2 1 % kd_agg3, Re-1200 flow, column k_eff |
| 8.8 | dmRtOneCMu | 1.080 |  | not printed | a08_apply_rule.csv, TiO2 1 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmRtOneCBe | 1.135 |  | not printed | a08_apply_rule.csv, TiO2 1 % kd_agg3, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtOneCSays | yes |  | not printed | a08_apply_rule.csv, TiO2 1 % kd_agg3, Re-1200 flow, column rule_says |
| 8.8 | dmRtOneCDh | +0.65 |  | not printed | a08_apply_rule.csv, TiO2 1 % kd_agg3, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtFiveDKeff | 1.120 |  | not printed | a08_apply_rule.csv, TiO2 5 % brinkman, Re-1200 flow, column k_eff |
| 8.8 | dmRtFiveDMu | 1.134 |  | not printed | a08_apply_rule.csv, TiO2 5 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmRtFiveDBe | 1.87 |  | not printed | a08_apply_rule.csv, TiO2 5 % brinkman, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtFiveDSays | yes |  | not printed | a08_apply_rule.csv, TiO2 5 % brinkman, Re-1200 flow, column rule_says |
| 8.8 | dmRtFiveDDh | +7.0 |  | not printed | a08_apply_rule.csv, TiO2 5 % brinkman, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtFiveCKeff | 1.120 |  | not printed | a08_apply_rule.csv, TiO2 5 % kd_agg3, Re-1200 flow, column k_eff |
| 8.8 | dmRtFiveCMu | 1.536 |  | not printed | a08_apply_rule.csv, TiO2 5 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmRtFiveCBe | 1.87 |  | not printed | a08_apply_rule.csv, TiO2 5 % kd_agg3, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtFiveCSays | yes |  | not printed | a08_apply_rule.csv, TiO2 5 % kd_agg3, Re-1200 flow, column rule_says |
| 8.8 | dmRtFiveCDh | +2.6 |  | not printed | a08_apply_rule.csv, TiO2 5 % kd_agg3, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtTenDKeff | 1.250 |  | not printed | a08_apply_rule.csv, TiO2 10 % brinkman, Re-1200 flow, column k_eff |
| 8.8 | dmRtTenDMu | 1.296 |  | not printed | a08_apply_rule.csv, TiO2 10 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmRtTenDBe | 3.41 |  | not printed | a08_apply_rule.csv, TiO2 10 % brinkman, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtTenDSays | yes |  | not printed | a08_apply_rule.csv, TiO2 10 % brinkman, Re-1200 flow, column rule_says |
| 8.8 | dmRtTenDDh | +14.1 |  | not printed | a08_apply_rule.csv, TiO2 10 % brinkman, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtTenCKeff | 1.250 |  | not printed | a08_apply_rule.csv, TiO2 10 % kd_agg3, Re-1200 flow, column k_eff |
| 8.8 | dmRtTenCMu | 2.81 |  | not printed | a08_apply_rule.csv, TiO2 10 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmRtTenCBe | 3.41 |  | not printed | a08_apply_rule.csv, TiO2 10 % kd_agg3, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtTenCSays | yes |  | not printed | a08_apply_rule.csv, TiO2 10 % kd_agg3, Re-1200 flow, column rule_says |
| 8.8 | dmRtTenCDh | +2.4 |  | not printed | a08_apply_rule.csv, TiO2 10 % kd_agg3, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtFifteenDKeff | 1.390 |  | not printed | a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column k_eff |
| 8.8 | dmRtFifteenDMu | 1.492 |  | not printed | a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column mu_r |
| 8.8 | dmRtFifteenDBe | 6.1 |  | not printed | a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtFifteenDSays | yes |  | not printed | a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column rule_says |
| 8.8 | dmRtFifteenDDh | +21.5 |  | not printed | a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtFifteenCKeff | 1.390 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-1200 flow, column k_eff |
| 8.8 | dmRtFifteenCMu | 7.80 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-1200 flow, column mu_r |
| 8.8 | dmRtFifteenCBe | 6.1 |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtFifteenCSays | no |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-1200 flow, column rule_says |
| 8.8 | dmRtFifteenCDh | not solved |  | not printed | a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtTiAKeff | 1.014 |  | not printed | a08_apply_rule.csv, TiO2_0p6 set A, Re-1200 flow, column k_eff |
| 8.8 | dmRtTiAMu | 1.071 |  | not printed | a08_apply_rule.csv, TiO2_0p6 set A, Re-1200 flow, column mu_r |
| 8.8 | dmRtTiABe | 1.080 |  | 8.8 | a08_apply_rule.csv, TiO2_0p6 set A, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtTiASays | yes |  | not printed | a08_apply_rule.csv, TiO2_0p6 set A, Re-1200 flow, column rule_says |
| 8.8 | dmRtTiADh | +0.08 |  | not printed | a08_apply_rule.csv, TiO2_0p6 set A, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtTiBKeff | 1.014 |  | not printed | a08_apply_rule.csv, TiO2_0p6 set B, Re-1200 flow, column k_eff |
| 8.8 | dmRtTiBMu | 1.015 |  | not printed | a08_apply_rule.csv, TiO2_0p6 set B, Re-1200 flow, column mu_r |
| 8.8 | dmRtTiBBe | 1.079 |  | not printed | a08_apply_rule.csv, TiO2_0p6 set B, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtTiBSays | yes |  | not printed | a08_apply_rule.csv, TiO2_0p6 set B, Re-1200 flow, column rule_says |
| 8.8 | dmRtTiBDh | +0.82 |  | not printed | a08_apply_rule.csv, TiO2_0p6 set B, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtHybAKeff | 1.012 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-1200 flow, column k_eff |
| 8.8 | dmRtHybAMu | 1.070 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-1200 flow, column mu_r |
| 8.8 | dmRtHybABe | 1.066 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtHybASays | no |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-1200 flow, column rule_says |
| 8.8 | dmRtHybADh | −0.09 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtHybBKeff | 1.006 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set B, Re-1200 flow, column k_eff |
| 8.8 | dmRtHybBMu | 1.022 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set B, Re-1200 flow, column mu_r |
| 8.8 | dmRtHybBBe | 1.032 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set B, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtHybBSays | yes |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set B, Re-1200 flow, column rule_says |
| 8.8 | dmRtHybBDh | +0.12 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set B, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtAshAKeff | 1.009 |  | not printed | a08_apply_rule.csv, WA_0p6 set A, Re-1200 flow, column k_eff |
| 8.8 | dmRtAshAMu | 1.070 |  | not printed | a08_apply_rule.csv, WA_0p6 set A, Re-1200 flow, column mu_r |
| 8.8 | dmRtAshABe | 1.051 |  | 8.8 | a08_apply_rule.csv, WA_0p6 set A, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtAshASays | no |  | not printed | a08_apply_rule.csv, WA_0p6 set A, Re-1200 flow, column rule_says |
| 8.8 | dmRtAshADh | −0.26 |  | not printed | a08_apply_rule.csv, WA_0p6 set A, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmRtAshBKeff | 0.998 |  | not printed | a08_apply_rule.csv, WA_0p6 set B, Re-1200 flow, column k_eff |
| 8.8 | dmRtAshBMu | 1.028 |  | not printed | a08_apply_rule.csv, WA_0p6 set B, Re-1200 flow, column mu_r |
| 8.8 | dmRtAshBBe | 0.986 |  | not printed | a08_apply_rule.csv, WA_0p6 set B, Re-1200 flow, column mu_breakeven_rule |
| 8.8 | dmRtAshBSays | no |  | not printed | a08_apply_rule.csv, WA_0p6 set B, Re-1200 flow, column rule_says |
| 8.8 | dmRtAshBDh | −0.57 |  | not printed | a08_apply_rule.csv, WA_0p6 set B, Re-1200 flow, column solved_dh_eqW |
| 8.8 | dmHybADhA | +0.07 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-400 flow, column solved_dh_eqW |
| 8.8 | dmHybABeA | 1.078 |  | not printed | a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-400 flow, column mu_breakeven_rule |
| 8.8 | dmAllowTenLo | 1.6 |  | 8.8 | 1.1 to the power m of the Re-2000 flow, a08_rule.csv column m_mu15 |
| 8.8 | dmAllowTenHi | 1.9 |  | 8.8 | 1.1 to the power m of the Re-400 flow, a08_rule.csv column m_mu15 |
| 8.8 | dmAllowTwentyLo | 2.5 |  | 8.8 | 1.2 to the power m of the Re-2000 flow, a08_rule.csv column m_mu15 |
| 8.8 | dmAllowTwentyHi | 3.5 |  | 8.8 | 1.2 to the power m of the Re-400 flow, a08_rule.csv column m_mu15 |
| 8.8 | dmSetAmu | 1.07 |  | 8.8 | a08_apply_rule.csv, the three fluids at 0.6 % under Set A, column mu_r (all flows) |
| 8.8 | dmProjKeffLo | 0.997 |  | not printed | a08_apply_rule.csv, the project's fluids at 0.6 %, smallest k_eff |
| 8.8 | dmProjKeffHi | 1.015 |  | not printed | a08_apply_rule.csv, the project's fluids at 0.6 %, largest k_eff |
| 8.8 | dmPerKlo | 0.73 |  | 8.8 | a08_rule.csv, Re-2000 flow, column a (per cent of h per 1 % of conductivity) |
| 8.8 | dmPerKhi | 0.85 | % | 8.8 | a08_rule.csv, Re-400 flow, column a (per cent of h per 1 % of conductivity) |
| 8.8 | dmMuFactor | 5.2 |  | not printed | a08_T.csv, 15 %, Re-1200 flow, mu_r of kd_agg3 over mu_r of brinkman |
| 8.8 | dmWhKPct | 7.5 |  | not printed | the ratio of h of Calculation a, minus 1, per cent |
| 8.8 | dmWhMuPct | 0.5 |  | not printed | 1 minus the ratio of h of Calculation c, per cent |
| 8.8 | dmWpPct | 42 |  | not printed | the ratio of pumping power of Calculation d, minus 1, per cent |
| 8.8 | dmWdoublingC | 10 |  | not printed | 2^beta - 1 with beta of the Re-1200 flow, per cent |
| 8.8 | dmLawCells | 18 |  | 8.8 | a06_bases.csv, rows of the basis equal volumetric flow (three fluids, two sets, three flows) |
| 8.8 | dmLawGap | 0.04 | percentage point | 8.8 | a06_bases.csv with a08_rule.csv: largest /100 (k_r^a (rho c_p)_r^b mu_r^c - 1) - dh/, 18 cells (a07_report.txt: 0.043) |
| 8.8 | dmMarginMax | 0.8 |  | not printed | a08_apply_rule.csv, Re-1200 flow, TiO2 and hybrid under Set A: larger /mu_r / mu_breakeven_rule - 1/, per cent |
| 8.8 | dmRhoFifteen | 1.49 |  | not printed | a08_T.csv, 15 % brinkman, Re-1200 flow, column rho_r |
| 8.8 | dmWrFifteen | 1.51 |  | not printed | a08_T.csv, 15 % brinkman, Re-1200 flow, column W_r |
| 8.8 | dmRatioMove | 0.001 |  | not printed | a02_block_M.csv, rows of the ratio to water, column change_pct: largest magnitude 0.00013, below 0.001 |
| 8.8 | dmOnePct | 5.6 | % | 8.8 | 1.01 to the power m of the Re-1200 flow, minus 1, per cent (a08_rule.csv, m_mu15) |
| 8.8 | dmOnePctLo | 5.2 |  | not printed | 1.01 to the power m of the Re-2000 flow, minus 1, per cent (a08_rule.csv, m_mu15) |
| 8.8 | dmOnePctHi | 7.1 |  | not printed | 1.01 to the power m of the Re-400 flow, minus 1, per cent (a08_rule.csv, m_mu15) |
| 8.9 | rgWFlowA | 0.219 |  | not printed | a09_water.csv, Re 400, column cold_L_min |
| 8.9 | rgWFlowB | 0.466 |  | not printed | a09_water.csv, Re 800, column cold_L_min |
| 8.9 | rgWFlowC | 0.715 |  | not printed | a09_water.csv, Re 1200, column cold_L_min |
| 8.9 | rgWFlowD | 0.965 |  | not printed | a09_water.csv, Re 1600, column cold_L_min |
| 8.9 | rgWFlowE | 1.216 |  | not printed | a09_water.csv, Re 2000, column cold_L_min |
| 8.9 | rgWMassA | 3.65 |  | not printed | a09_water.csv, Re 400, column cold_g_s |
| 8.9 | rgWMassB | 7.76 |  | not printed | a09_water.csv, Re 800, column cold_g_s |
| 8.9 | rgWMassC | 11.91 |  | not printed | a09_water.csv, Re 1200, column cold_g_s |
| 8.9 | rgWMassD | 16.08 |  | not printed | a09_water.csv, Re 1600, column cold_g_s |
| 8.9 | rgWMassE | 20.26 |  | not printed | a09_water.csv, Re 2000, column cold_g_s |
| 8.9 | rgWToutA | 34.64 |  | not printed | a09_water.csv, Re 400, column T_out_C |
| 8.9 | rgWToutB | 28.97 |  | not printed | a09_water.csv, Re 800, column T_out_C |
| 8.9 | rgWToutC | 26.86 |  | not printed | a09_water.csv, Re 1200, column T_out_C |
| 8.9 | rgWToutD | 25.75 |  | not printed | a09_water.csv, Re 1600, column T_out_C |
| 8.9 | rgWToutE | 25.07 |  | not printed | a09_water.csv, Re 2000, column T_out_C |
| 8.9 | rgWRiseA | 12.64 |  | not printed | a09_water.csv, Re 400, column dT_c |
| 8.9 | rgWRiseB | 6.97 |  | not printed | a09_water.csv, Re 800, column dT_c |
| 8.9 | rgWRiseC | 4.86 |  | not printed | a09_water.csv, Re 1200, column dT_c |
| 8.9 | rgWRiseD | 3.75 |  | not printed | a09_water.csv, Re 1600, column dT_c |
| 8.9 | rgWRiseE | 3.07 |  | not printed | a09_water.csv, Re 2000, column dT_c |
| 8.9 | rgWThotA | 53.33 |  | not printed | a09_water.csv, Re 400, column T_hw_out_C |
| 8.9 | rgWThotB | 53.07 |  | not printed | a09_water.csv, Re 800, column T_hw_out_C |
| 8.9 | rgWThotC | 52.95 |  | not printed | a09_water.csv, Re 1200, column T_hw_out_C |
| 8.9 | rgWThotD | 52.87 |  | not printed | a09_water.csv, Re 1600, column T_hw_out_C |
| 8.9 | rgWThotE | 52.81 |  | not printed | a09_water.csv, Re 2000, column T_hw_out_C |
| 8.9 | rgWDropA | 1.67 |  | not printed | a09_water.csv, Re 400, column dT_h |
| 8.9 | rgWDropB | 1.93 |  | not printed | a09_water.csv, Re 800, column dT_h |
| 8.9 | rgWDropC | 2.05 |  | not printed | a09_water.csv, Re 1200, column dT_h |
| 8.9 | rgWDropD | 2.13 |  | not printed | a09_water.csv, Re 1600, column dT_h |
| 8.9 | rgWDropE | 2.19 |  | not printed | a09_water.csv, Re 2000, column dT_h |
| 8.9 | rgWTcA | 39.16 |  | not printed | a09_water.csv, Re 400, column T_od_090_C |
| 8.9 | rgWTcB | 35.71 |  | not printed | a09_water.csv, Re 800, column T_od_090_C |
| 8.9 | rgWTcC | 34.02 |  | not printed | a09_water.csv, Re 1200, column T_od_090_C |
| 8.9 | rgWTcD | 32.94 |  | not printed | a09_water.csv, Re 1600, column T_od_090_C |
| 8.9 | rgWTcE | 32.15 |  | not printed | a09_water.csv, Re 2000, column T_od_090_C |
| 8.9 | rgWQA | 192.9 |  | not printed | a09_water.csv, Re 400, column Q_W |
| 8.9 | rgWQB | 226.1 |  | not printed | a09_water.csv, Re 800, column Q_W |
| 8.9 | rgWQC | 242.2 |  | not printed | a09_water.csv, Re 1200, column Q_W |
| 8.9 | rgWQD | 252.4 |  | not printed | a09_water.csv, Re 1600, column Q_W |
| 8.9 | rgWQE | 259.8 |  | not printed | a09_water.csv, Re 2000, column Q_W |
| 8.9 | rgWHtcA | 225.0 |  | not printed | a09_water.csv, Re 400, column h_tc |
| 8.9 | rgWHtcB | 279.6 |  | not printed | a09_water.csv, Re 800, column h_tc |
| 8.9 | rgWHtcC | 319.1 |  | not printed | a09_water.csv, Re 1200, column h_tc |
| 8.9 | rgWHtcD | 352.1 |  | not printed | a09_water.csv, Re 1600, column h_tc |
| 8.9 | rgWHtcE | 381.2 |  | not printed | a09_water.csv, Re 2000, column h_tc |
| 8.9 | rgWNutcA | 5.15 |  | not printed | a09_water.csv, Re 400, column Nu_tc |
| 8.9 | rgWNutcB | 6.45 |  | not printed | a09_water.csv, Re 800, column Nu_tc |
| 8.9 | rgWNutcC | 7.38 |  | not printed | a09_water.csv, Re 1200, column Nu_tc |
| 8.9 | rgWNutcD | 8.16 |  | not printed | a09_water.csv, Re 1600, column Nu_tc |
| 8.9 | rgWNutcE | 8.84 |  | not printed | a09_water.csv, Re 2000, column Nu_tc |
| 8.9 | rgWHA | 232.7 |  | not printed | a09_water.csv, Re 400, column h_area |
| 8.9 | rgWHB | 285.4 |  | not printed | a09_water.csv, Re 800, column h_area |
| 8.9 | rgWHC | 324.2 |  | not printed | a09_water.csv, Re 1200, column h_area |
| 8.9 | rgWHD | 356.6 |  | not printed | a09_water.csv, Re 1600, column h_area |
| 8.9 | rgWHE | 385.1 |  | not printed | a09_water.csv, Re 2000, column h_area |
| 8.9 | rgWNuA | 5.33 |  | not printed | a09_water.csv, Re 400, column Nu_area |
| 8.9 | rgWNuB | 6.58 |  | not printed | a09_water.csv, Re 800, column Nu_area |
| 8.9 | rgWNuC | 7.50 |  | not printed | a09_water.csv, Re 1200, column Nu_area |
| 8.9 | rgWNuD | 8.26 |  | not printed | a09_water.csv, Re 1600, column Nu_area |
| 8.9 | rgWNuE | 8.93 |  | not printed | a09_water.csv, Re 2000, column Nu_area |
| 8.9 | rgWDpA | 5.5 |  | not printed | a09_water.csv, Re 400, column dP_Pa |
| 8.9 | rgWDpB | 13.3 |  | not printed | a09_water.csv, Re 800, column dP_Pa |
| 8.9 | rgWDpC | 22.2 |  | not printed | a09_water.csv, Re 1200, column dP_Pa |
| 8.9 | rgWDpD | 32.1 |  | not printed | a09_water.csv, Re 1600, column dP_Pa |
| 8.9 | rgWDpE | 42.9 |  | not printed | a09_water.csv, Re 2000, column dP_Pa |
| 8.9 | rgWloss | 16.4 |  | not printed | a09_water.csv, column Q_loss_W (the same at the five flows to 0.1 W) |
| 8.9 | rgWhotFlow | 1.82 to 1.83 |  | not printed | a09_water.csv, column hot_L_min, five flows |
| 8.9 | rgToutHi | 34.6 |  | not printed | a09_water.csv, Re 400, column T_out_C |
| 8.9 | rgToutLo | 25.1 |  | not printed | a09_water.csv, Re 2000, column T_out_C |
| 8.9 | rgQlo | 193 |  | not printed | a09_water.csv, Re 400, column Q_W |
| 8.9 | rgQhi | 260 |  | not printed | a09_water.csv, Re 2000, column Q_W |
| 8.9 | rgTcHi | 39 | °C | 8.9 | a09_water.csv, Re 400, column T_od_090_C |
| 8.9 | rgTcLo | 32 |  | 8.9 | a09_water.csv, Re 2000, column T_od_090_C |
| 8.9 | rgDropLo | 1.7 |  | not printed | a09_water.csv, smallest dT_h |
| 8.9 | rgDropHi | 2.2 |  | not printed | a09_water.csv, largest dT_h |
| 8.9 | rgAbsLo | 1.0 |  | not printed | a09_water.csv: 100 x (1 - h_tc/h_area), smallest of five flows (Re 2000), as waTcLo of Section 8.3 |
| 8.9 | rgAbsHi | 3.3 |  | not printed | a09_water.csv: 100 x (1 - h_tc/h_area), largest of five flows (Re 400), as waTcHi of Section 8.3 |
| 8.9 | rgEstTcLo | 46 |  | 8.9 | a09_water.csv, column est_T_od_C, smallest (an estimate) |
| 8.9 | rgEstTcHi | 50 | °C | 8.9 | a09_water.csv, column est_T_od_C, largest (an estimate) |
| 8.9 | rgEstGapLo | 11 |  | not printed | a09_water.csv, est_T_od_C minus T_od_090_C, smallest |
| 8.9 | rgEstGapHi | 14 |  | not printed | a09_water.csv, est_T_od_C minus T_od_090_C, largest |
| 8.9 | rgEstQLo | 1.5 |  | not printed | a09_water.csv, column est_Q_ratio, smallest (an estimate) |
| 8.9 | rgEstQHi | 2.1 |  | not printed | a09_water.csv, column est_Q_ratio, largest (an estimate) |
| 8.9 | rgEstNu | 13 |  | not printed | a09_water.csv, 1 minus the mean of est_Nu_rig_ratio, per cent |
| 8.9 | rgTcPos | 0.90 |  | 8.9 | typed: a09_rig_predictions.py, one_point(): the wall thermocouple at x = 0.90 m |
| 8.9 | rgCkcu | 385 |  | not printed | typed: a09_rig_predictions.py, constant K_CU (copper), W/m K |
| 8.9 | rgCrwall | 3.067\times10^{-5} |  | not printed | ln(16/14) / (2 pi 385 x 1.8), K/W (R_WALL of a09_rig_predictions.py) |
| 8.9 | rgCtod | 35.706 |  | not printed | a09_water.csv, Re 800, column T_od_090_C |
| 8.9 | rgCq | 226.11 |  | not printed | a09_water.csv, Re 800, column Q_W |
| 8.9 | rgCdrop | 0.007 |  | not printed | Q_W times the wall resistance above, K |
| 8.9 | rgCtid | 35.699 |  | not printed | T_od_090_C minus the drop across the copper |
| 8.9 | rgCtin | 22.00 |  | not printed | cold inlet of the rig's conditions, 295.15 K (a09_water.csv: T_out_C minus dT_c) |
| 8.9 | rgCtout | 28.972 |  | not printed | a09_water.csv, Re 800, column T_out_C |
| 8.9 | rgCtb | 25.486 |  | not printed | mean of the cold inlet and outlet above |
| 8.9 | rgCdT | 10.213 |  | not printed | inner-wall temperature at 0.90 m minus the bulk temperature above |
| 8.9 | rgCarea | 0.07917 |  | not printed | pi x 0.014 x 1.8, m2 |
| 8.9 | rgChtc | 279.6 |  | not printed | a09_water.csv, Re 800, column h_tc |
| 8.9 | rgCkb | 0.6070 |  | not printed | a09_water.csv, Re 800, column h_area x 0.014 / Nu_area (conductivity at the bulk temperature) |
| 8.9 | rgCnutc | 6.45 |  | not printed | a09_water.csv, Re 800, column Nu_tc |
| 8.9 | rgCharea | 285.4 |  | not printed | a09_water.csv, Re 800, column h_area |
| 8.9 | rgBflow | 1.45 |  | not printed | a09_band.csv, column flow (input of the uncertainty analysis, ANALYSIS/02, Section 4.4) |
| 8.9 | rgSwide | 0.15 | K | 8.9 | a09_band.csv, column s_K, the larger assumed scatter |
| 8.9 | rgSnarrow | 0.05 |  | 8.9 | a09_band.csv, column s_K, the smaller assumed scatter |
| 8.9 | rgT | 2 |  | not printed | typed: a09_rig_predictions.py, constant T95 (coverage factor of the 95 % band) |
| 8.9 | rgNb | 3 |  | not printed | typed: a09_rig_predictions.py, constant N (blocks of nanofluid, and of water) |
| 8.9 | rgBWDtcA | 12.64 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 400, column dT_c |
| 8.9 | rgBWDtwA | 10.83 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 400, column dT_w |
| 8.9 | rgBWRandA | 2.75 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 400, column random |
| 8.9 | rgBWBiasA | 0.17 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 400, column bias |
| 8.9 | rgBWKA | 1.00 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 400, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBWTotA | 3.27 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 400, column U_Nu |
| 8.9 | rgBWDtcB | 6.97 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 800, column dT_c |
| 8.9 | rgBWDtwB | 10.22 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 800, column dT_w |
| 8.9 | rgBWRandB | 4.08 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 800, column random |
| 8.9 | rgBWBiasB | 0.34 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 800, column bias |
| 8.9 | rgBWKB | 0.89 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 800, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBWTotB | 4.43 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 800, column U_Nu |
| 8.9 | rgBWDtcC | 4.86 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column dT_c |
| 8.9 | rgBWDtwC | 9.59 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column dT_w |
| 8.9 | rgBWRandC | 5.50 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column random |
| 8.9 | rgBWBiasC | 0.51 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column bias |
| 8.9 | rgBWKC | 0.83 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBWTotC | 5.77 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column U_Nu |
| 8.9 | rgBWDtcD | 3.75 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1600, column dT_c |
| 8.9 | rgBWDtwD | 9.06 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1600, column dT_w |
| 8.9 | rgBWRandD | 6.93 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1600, column random |
| 8.9 | rgBWBiasD | 0.69 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1600, column bias |
| 8.9 | rgBWKD | 0.80 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1600, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBWTotD | 7.16 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1600, column U_Nu |
| 8.9 | rgBWDtcE | 3.07 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 2000, column dT_c |
| 8.9 | rgBWDtwE | 8.62 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 2000, column dT_w |
| 8.9 | rgBWRandE | 8.36 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 2000, column random |
| 8.9 | rgBWBiasE | 0.89 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 2000, column bias |
| 8.9 | rgBWKE | 0.78 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 2000, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBWTotE | 8.56 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 2000, column U_Nu |
| 8.9 | rgAvgIndW | 2.705 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K: sqrt(sum(random^2 + flow^2)) / 5 |
| 8.9 | rgAvgComW | 1.035 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K: mean of sqrt(bias^2 + k^2) |
| 8.9 | rgAvgW | 2.90 | % | 8.9 | a09_band_avg.csv, no-gravity model, s 0.15 K, column U_Nu_avg |
| 8.9 | rgAvgMeasW | 2.75 |  | not printed | a09_band_avg.csv, no-gravity model, s 0.15 K, column U_h_avg |
| 8.9 | rgBNDtcA | 18.76 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 400, column dT_c |
| 8.9 | rgBNDtwA | 18.82 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 400, column dT_w |
| 8.9 | rgBNRandA | 0.58 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 400, column random |
| 8.9 | rgBNBiasA | 0.11 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 400, column bias |
| 8.9 | rgBNKA | 1.00 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 400, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBNTotA | 1.86 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 400, column U_Nu |
| 8.9 | rgBNDtcB | 12.01 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 800, column dT_c |
| 8.9 | rgBNDtwB | 20.59 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 800, column dT_w |
| 8.9 | rgBNRandB | 0.76 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 800, column random |
| 8.9 | rgBNBiasB | 0.20 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 800, column bias |
| 8.9 | rgBNKB | 0.89 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 800, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBNTotB | 1.87 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 800, column U_Nu |
| 8.9 | rgBNDtcC | 9.11 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1200, column dT_c |
| 8.9 | rgBNDtwC | 21.07 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1200, column dT_w |
| 8.9 | rgBNRandC | 0.96 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1200, column random |
| 8.9 | rgBNBiasC | 0.27 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1200, column bias |
| 8.9 | rgBNKC | 0.83 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1200, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBNTotC | 1.94 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1200, column U_Nu |
| 8.9 | rgBNDtcD | 7.45 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1600, column dT_c |
| 8.9 | rgBNDtwD | 21.17 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1600, column dT_w |
| 8.9 | rgBNRandD | 1.15 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1600, column random |
| 8.9 | rgBNBiasD | 0.35 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1600, column bias |
| 8.9 | rgBNKD | 0.80 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1600, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBNTotD | 2.04 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 1600, column U_Nu |
| 8.9 | rgBNDtcE | 6.37 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 2000, column dT_c |
| 8.9 | rgBNDtwE | 21.13 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 2000, column dT_w |
| 8.9 | rgBNRandE | 1.33 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 2000, column random |
| 8.9 | rgBNBiasE | 0.43 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 2000, column bias |
| 8.9 | rgBNKE | 0.78 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 2000, column U_Nu and U_h: sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgBNTotE | 2.16 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K, Re 2000, column U_Nu |
| 8.9 | rgAvgIndN | 0.785 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K: sqrt(sum(random^2 + flow^2)) / 5 |
| 8.9 | rgAvgComN | 0.910 |  | not printed | a09_band.csv, self-mixing annulus (estimate), s 0.05 K: mean of sqrt(bias^2 + k^2) |
| 8.9 | rgAvgN | 1.20 | % | 8.9 | a09_band_avg.csv, self-mixing annulus (estimate), s 0.05 K, column U_Nu_avg |
| 8.9 | rgAvgMeasN | 0.83 |  | not printed | a09_band_avg.csv, self-mixing annulus (estimate), s 0.05 K, column U_h_avg |
| 8.9 | rgBandLo | 1.2 |  | 8.9 | a09_band_avg.csv, smallest U_Nu_avg (self-mixing annulus, s 0.05 K) |
| 8.9 | rgBandHi | 2.9 | % | 8.9 | a09_band_avg.csv, largest U_Nu_avg (no-gravity model, s 0.15 K) |
| 8.9 | rgPerFlowLo | 1.86 |  | not printed | a09_band.csv, smallest U_Nu of the twenty rows |
| 8.9 | rgPerFlowHi | 8.56 | % | 8.9 | a09_band.csv, largest U_Nu of the twenty rows |
| 8.9 | rgAvgMidLo | 1.50 |  | not printed | a09_band_avg.csv, no-gravity model with s 0.05 K, column U_Nu_avg |
| 8.9 | rgAvgMidHi | 1.74 |  | not printed | a09_band_avg.csv, self-mixing annulus with s 0.15 K, column U_Nu_avg |
| 8.9 | rgKlo | 0.78 |  | not printed | a09_band.csv, smallest conductivity term, sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgKhi | 1.00 |  | not printed | a09_band.csv, largest conductivity term, sqrt(U_Nu^2 - U_h^2) |
| 8.9 | rgCdtc | 4.864 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column dT_c |
| 8.9 | rgCdtw | 9.593 |  | not printed | a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column dT_w |
| 8.9 | rgCrootN | 0.8165 |  | not printed | sqrt(1/3 + 1/3) |
| 8.9 | rgCinner | 0.2245 |  | not printed | sqrt(1/dT_c^2 + 0.75/dT_w^2) with the two differences above as printed (three decimals), 1/K |
| 8.9 | rgTwoBlocks | 1.22 |  | not printed | sqrt(1/2 + 1/2) / sqrt(1/3 + 1/3): the random term with two blocks against three |
| 8.9 | rgDhTiSixA | +0.97 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, set A, column dh (mean of five flows) |
| 8.9 | rgSnTiSixA | 0.3 to 0.8 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, set A, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhTiSixB | +1.08 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, set B, column dh (mean of five flows) |
| 8.9 | rgSnTiSixB | 0.4 to 0.9 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, set B, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhHybA | +0.78 |  | 8.9 | a09_signal_to_band.csv, hybrid 0.6 %, set A, column dh (mean of five flows) |
| 8.9 | rgSnHybA | 0.3 to 0.7 |  | 8.9 | a09_signal_to_band.csv, hybrid 0.6 %, set A, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhHybB | +0.42 |  | 8.9 | a09_signal_to_band.csv, hybrid 0.6 %, set B, column dh (mean of five flows) |
| 8.9 | rgSnHybB | 0.1 to 0.4 |  | 8.9 | a09_signal_to_band.csv, hybrid 0.6 %, set B, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhAshSixA | +0.60 |  | 8.9 | a09_signal_to_band.csv, palm ash 0.6 %, set A, column dh (mean of five flows) |
| 8.9 | rgSnAshSixA | 0.2 to 0.5 |  | 8.9 | a09_signal_to_band.csv, palm ash 0.6 %, set A, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhAshSixB | −0.23 |  | 8.9 | a09_signal_to_band.csv, palm ash 0.6 %, set B, column dh (mean of five flows) |
| 8.9 | rgSnAshSixB | 0.1 to 0.2 |  | 8.9 | a09_signal_to_band.csv, palm ash 0.6 %, set B, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhTiThreeA | +0.48 |  | not printed | a09_signal_to_band.csv, TiO2 0.3 %, set A, column dh (mean of five flows) |
| 8.9 | rgSnTiThreeA | 0.2 to 0.4 |  | not printed | a09_signal_to_band.csv, TiO2 0.3 %, set A, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhTiThreeB | +0.54 |  | not printed | a09_signal_to_band.csv, TiO2 0.3 %, set B, column dh (mean of five flows) |
| 8.9 | rgSnTiThreeB | 0.2 to 0.4 |  | not printed | a09_signal_to_band.csv, TiO2 0.3 %, set B, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhAshThreeA | +0.30 |  | not printed | a09_signal_to_band.csv, palm ash 0.3 %, set A, column dh (mean of five flows) |
| 8.9 | rgSnAshThreeA | 0.1 to 0.2 |  | not printed | a09_signal_to_band.csv, palm ash 0.3 %, set A, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhAshThreeB | −0.11 |  | not printed | a09_signal_to_band.csv, palm ash 0.3 %, set B, column dh (mean of five flows) |
| 8.9 | rgSnAshThreeB | 0.0 to 0.1 |  | not printed | a09_signal_to_band.csv, palm ash 0.3 %, set B, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhTiOneD | +1.80 |  | 8.9 | a09_signal_to_band.csv, TiO2 1 %, set B, dispersed, column dh (mean of five flows) |
| 8.9 | rgSnTiOneD | 0.6 to 1.5 |  | 8.9 | a09_signal_to_band.csv, TiO2 1 %, set B, dispersed, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhTiOneC | +1.71 |  | 8.9 | a09_signal_to_band.csv, TiO2 1 %, set B, clumped, column dh (mean of five flows) |
| 8.9 | rgSnTiOneC | 0.6 to 1.4 |  | 8.9 | a09_signal_to_band.csv, TiO2 1 %, set B, clumped, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhTiTwoD | +3.62 | % | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B, dispersed, column dh (mean of five flows) |
| 8.9 | rgSnTiTwoD | 1.2 to 3.0 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B, dispersed, column SN_h_wide, SN_h_narrow |
| 8.9 | rgDhTiTwoC | +3.43 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B, clumped, column dh (mean of five flows) |
| 8.9 | rgSnTiTwoC | 1.2 to 2.9 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B, clumped, column SN_h_wide, SN_h_narrow |
| 8.9 | rgSnTwoLo | 1.2 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_h_wide |
| 8.9 | rgSnTwoHi | 3.0 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_h_narrow |
| 8.9 | rgSnOneLo | 0.6 |  | not printed | a09_signal_to_band.csv, TiO2 1 %, set B dispersed, column SN_h_wide |
| 8.9 | rgSnOneHi | 1.5 |  | not printed | a09_signal_to_band.csv, TiO2 1 %, set B dispersed, column SN_h_narrow |
| 8.9 | rgSnSixLo | 0.3 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, sets A and B, smallest SN_h_wide |
| 8.9 | rgSnSixHi | 0.9 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, sets A and B, largest SN_h_narrow |
| 8.9 | rgSnTwoA | 1.25 |  | not printed | a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_h_wide (two decimals) |
| 8.9 | rgDhTwoOne | +3.6 | % | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column dh, one decimal |
| 8.9 | rgDhTwoClumpedOne | +3.4 | % | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B clumped, column dh, one decimal |
| 8.9 | rgSnQTwoLo | 0.3 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_Q_wide |
| 8.9 | rgSnQTwoHi | 1.1 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_Q_narrow |
| 8.9 | rgSixMax | +1.08 | % | 8.9 | a09_signal_to_band.csv, largest dh of the six cases at 0.6 % (TiO2, set B) |
| 8.9 | rgAgreeTiLo | +0.4 |  | not printed | a09_signal_to_band.csv, TiO2 and hybrid at 0.6 %, smallest dh |
| 8.9 | rgAgreeTiHi | +1.1 |  | not printed | a09_signal_to_band.csv, TiO2 and hybrid at 0.6 %, largest dh |
| 8.9 | rgAgreeAshLo | −0.2 |  | not printed | a09_signal_to_band.csv, palm ash at 0.6 %, smallest dh |
| 8.9 | rgAgreeAshHi | +0.6 |  | not printed | a09_signal_to_band.csv, palm ash at 0.6 %, largest dh |
| 8.9 | rgSixAA | 1.05 |  | 8.9 | a07_equal_flow_all.csv, TiO2 0.6 %, set A, Re-400 flow, column dh |
| 8.9 | rgSixAB | 1.00 |  | 8.9 | a07_equal_flow_all.csv, TiO2 0.6 %, set A, Re-800 flow, column dh |
| 8.9 | rgSixAC | 0.96 |  | 8.9 | a07_equal_flow_all.csv, TiO2 0.6 %, set A, Re-1200 flow, column dh |
| 8.9 | rgSixAD | 0.93 |  | 8.9 | a07_equal_flow_all.csv, TiO2 0.6 %, set A, Re-1600 flow, column dh |
| 8.9 | rgSixAE | 0.89 | % | 8.9 | a07_equal_flow_all.csv, TiO2 0.6 %, set A, Re-2000 flow, column dh |
| 8.9 | rgSlope | 1.8 |  | not printed | a09_signal_to_band.csv, straight line through dh of TiO2 at 0.6, 1 and 2 % (set B, dispersed) |
| 8.9 | rgLoadNarrow | 0.66 |  | not printed | narrow band divided by the slope above |
| 8.9 | rgLoadWide | 1.59 |  | not printed | wide band divided by the slope above |
| 8.9 | rgShOutSix | −110 to +64 |  | not printed | a09_sensors.csv, 0.6 %, column dT_out_mK, smallest and largest |
| 8.9 | rgShTcSix | −113 to +23 |  | not printed | a09_sensors.csv, 0.6 %, column dT_od_090_mK, smallest and largest |
| 8.9 | rgShHotSix | −9 to +2 |  | not printed | a09_sensors.csv, 0.6 %, column dT_hw_out_mK, smallest and largest |
| 8.9 | rgOnePtSix | 0.055 |  | not printed | a09_sensors.csv, 0.6 %, largest /one_point_minus_area/ |
| 8.9 | rgShOutOne | +20 to +106 |  | not printed | a09_sensors.csv, TiO2 1 %, column dT_out_mK, smallest and largest |
| 8.9 | rgShTcOne | −111 to −93 |  | not printed | a09_sensors.csv, TiO2 1 %, column dT_od_090_mK, smallest and largest |
| 8.9 | rgShHotOne | −9 to −7 |  | not printed | a09_sensors.csv, TiO2 1 %, column dT_hw_out_mK, smallest and largest |
| 8.9 | rgOnePtOne | 0.044 |  | not printed | a09_sensors.csv, TiO2 1 %, largest /one_point_minus_area/ |
| 8.9 | rgShOutTwo | +40 to +212 |  | not printed | a09_sensors.csv, TiO2 2 %, column dT_out_mK, smallest and largest |
| 8.9 | rgShTcTwo | −220 to −186 |  | not printed | a09_sensors.csv, TiO2 2 %, column dT_od_090_mK, smallest and largest |
| 8.9 | rgShHotTwo | −17 to −14 |  | not printed | a09_sensors.csv, TiO2 2 %, column dT_hw_out_mK, smallest and largest |
| 8.9 | rgOnePtTwo | 0.093 | percentage point | 8.9 | a09_sensors.csv, TiO2 2 %, largest /one_point_minus_area/ |
| 8.9 | rgShMaxSix | 0.11 |  | not printed | a09_sensors.csv, 0.6 % fluids, largest /dT_out_mK/ or /dT_od_090_mK/, in K |
| 8.9 | rgShTwoLo | 0.19 |  | not printed | a09_sensors.csv, TiO2 2 %, smallest /dT_od_090_mK/, in K |
| 8.9 | rgShTwoHi | 0.22 |  | not printed | a09_sensors.csv, TiO2 2 %, largest /dT_od_090_mK/, in K |
| 8.9 | rgTcsTiSixA | −113 to −74 |  | not printed | a09_sensors.csv, TiO2_0p6 A, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsTiSixB | −66 to −60 |  | not printed | a09_sensors.csv, TiO2_0p6 B, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsHybA | −83 to −53 |  | not printed | a09_sensors.csv, HYB_WA_TiO2 A, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsHybB | −23 to −19 |  | not printed | a09_sensors.csv, HYB_WA_TiO2 B, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsAshSixA | −53 to −36 |  | not printed | a09_sensors.csv, WA_0p6 A, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsAshSixB | +20 to +23 |  | not printed | a09_sensors.csv, WA_0p6 B, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsTiOneD | −110 to −99 |  | not printed | a09_sensors.csv, TiO2 1 % brinkman, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsTiOneC | −111 to −93 |  | not printed | a09_sensors.csv, TiO2 1 % kd_agg3, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsTiTwoD | −218 to −197 |  | not printed | a09_sensors.csv, TiO2 2 % brinkman, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgTcsTiTwoC | −220 to −186 |  | not printed | a09_sensors.csv, TiO2 2 % kd_agg3, column dT_od_090_mK, smallest and largest of the flows solved |
| 8.9 | rgMdotTi | 1.020 |  | not printed | a09_sensors.csv, TiO2_0p6 A, column mdot_ratio |
| 8.9 | rgMdotAsh | 1.007 |  | not printed | a09_sensors.csv, WA_0p6 A, column mdot_ratio |
| 8.9 | rgMdotHyb | 1.013 |  | not printed | a09_sensors.csv, HYB_WA_TiO2 A, column mdot_ratio |
| 8.9 | rgMdotOne | 1.033 |  | not printed | a09_sensors.csv, TiO2 1 % brinkman, column mdot_ratio |
| 8.9 | rgMdotTwo | 1.065 |  | not printed | a09_sensors.csv, TiO2 2 % brinkman, column mdot_ratio |
| 8.9 | rgTcCal | 0.2 |  | not printed | typed: CONTEXT/TECHNICAL_BASELINE.md line 216, thermocouple bias after calibration, K (A09 line 184) |
| 8.9 | rgMuA | 1.07 |  | not printed | a06_bases.csv, equal volumetric flow, set A, column mu_ratio (three fluids, three flows) |
| 8.9 | rgMuBlo | 1.01 |  | not printed | a06_bases.csv, equal volumetric flow, set B, smallest mu_ratio (TiO2) |
| 8.9 | rgMuBhi | 1.03 |  | not printed | a06_bases.csv, equal volumetric flow, set B, largest mu_ratio (palm ash) |
| 8.9 | rgPTiRho | 4250 |  | not printed | typed: A09_predictions_for_the_rig.md line 198, TiO2 particle density, kg/m3 |
| 8.9 | rgPTiK | 8.4 |  | not printed | typed: A09_predictions_for_the_rig.md line 198, TiO2 particle conductivity, W/m K |
| 8.9 | rgPTiCp | 686 |  | not printed | typed: A09_predictions_for_the_rig.md line 198, TiO2 particle specific heat, J/kg K |
| 8.9 | rgPAshRho | 2200 | kg/m³ | 8.9 | typed: A09_predictions_for_the_rig.md line 199, palm-ash particle density (placeholder), kg/m3 |
| 8.9 | rgPAshK | 0.5 | W/m·K | 8.9 | typed: A09_predictions_for_the_rig.md line 199, palm-ash particle conductivity (placeholder), W/m K |
| 8.9 | rgPAshCp | 795 |  | not printed | typed: A09_predictions_for_the_rig.md line 199, palm-ash particle specific heat (placeholder), J/kg K |
| 8.9 | rgRotaLo | 0.25 |  | not printed | typed: A09_predictions_for_the_rig.md line 221, shift of the ratio with an unadjusted rotameter, lower value, point |
| 8.9 | rgRotaHi | 0.5 |  | not printed | typed: A09_predictions_for_the_rig.md line 221, shift of the ratio with an unadjusted rotameter, upper value, point |
| 8.9 | rgAbsTiSixA | 0.97 | % | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, set A, column dh (without sign) |
| 8.9 | rgSnSixAW | 0.3 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, set A, column SN_h_wide |
| 8.9 | rgSnSixAN | 0.8 |  | 8.9 | a09_signal_to_band.csv, TiO2 0.6 %, set A, column SN_h_narrow |
| 8.9 | rgAbsTiTwoD | 3.62 |  | 8.9 | a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column dh (without sign) |
| 8.9 | rgTinHot | 55 |  | not printed | a09_water.csv, T_hw_out_C + dT_h: hot inlet of the rig's conditions, deg C |
| 8.9 | rgTinCold | 22 |  | not printed | a09_water.csv, T_out_C - dT_c: cold inlet of the rig's conditions, deg C |
| 8.9 | rgQhTwo | 0.22 to 0.26 |  | not printed | a08_T.csv, TiO2 2 % brinkman (set B, dispersed), five flows at equal volumetric flow: dQ_eqV / dh_eqV, smallest and largest; the reciprocals of dh_over_dQ_max and dh_over_dQ_min of a08_T_summary.csv |
| 8.10 | liMlo | 5.07 |  | not printed | a08_rule.csv, water_Re 2000, column m_mu15 |
| 8.10 | liMhi | 6.93 |  | not printed | a08_rule.csv, water_Re 400, column m_mu15 |
| 8.10 | liAlo | 0.73 |  | 8.10 | a08_rule.csv, water_Re 2000, column a |
| 8.10 | liAhi | 0.85 |  | 8.10 | a08_rule.csv, water_Re 400, column a |
| 8.10 | liClo | −0.003 |  | 8.10 | a08_rule.csv, water_Re 400, column c_mu15 |
| 8.10 | liChi | −0.024 |  | 8.10 | a08_rule.csv, water_Re 2000, column c_mu15 |
| 8.10 | liLawRunsV | 68 |  | 8.10 | a10_law_check.csv, basis 'equal flow', number of rows |
| 8.10 | liLawVlo | −2.02 |  | 8.10 | a10_law_check.csv, basis 'equal flow', min of diff_pts |
| 8.10 | liLawVhi | +0.03 | percentage point | 8.10 | a10_law_check.csv, basis 'equal flow', max of diff_pts |
| 8.10 | liLawRunsR | 30 |  | 8.10 | a10_law_check.csv, basis 'same Re, other conditions', number of rows: the nanofluid runs of the reproduction (blocks S1 and S2) whose flow at the same Re lies inside water's solved range of flows (a10_comparison.py, lines 125 to 135, flag sameRe_in) |
| 8.10 | liLawRunsAll | 50 |  | not printed | a05_channels.csv, 25 rows (five fluids at five Re), in each of the two blocks S1 and S2 (a10_comparison.py, lines 126 to 135); equals the number of rows of a10_equal_lambda.csv |
| 8.10 | liLawRlo | −1.30 |  | 8.10 | a10_law_check.csv, basis 'same Re, other conditions', min of diff_pts |
| 8.10 | liLawRhi | −0.49 | percentage point | 8.10 | a10_law_check.csv, basis 'same Re, other conditions', max of diff_pts |
| 8.10 | liLiuPhi | 5 | % | 8.10 | lit_extracts/a10_published_properties.csv, liu_al_5, column phi_pct |
| 8.10 | liLiuPhiFrac | 0.05 |  | 8.10 | lit_extracts/a10_published_properties.csv, liu_al_5, column phi_pct / 100 |
| 8.10 | liLiuOneMinus | 0.95 |  | 8.10 | lit_extracts/a10_published_properties.csv, liu_al_5, 1 - phi_pct / 100 |
| 8.10 | liLiuKr | 1.2275 |  | 8.10 | a10_published_fluids.csv, liu_al_5, column k_r (= 1 + 4.5503 phi, Liu and Yu 2011 Eq. 4) |
| 8.10 | liLiuMur | 1.1405 |  | 8.10 | a10_published_fluids.csv, liu_al_5, column mu_r (= 1 + 2.5 phi + 6.2 phi^2, Liu and Yu 2011 Eq. 3) |
| 8.10 | liRhoP | 3970 | kg/m³ | 8.10 | lit_extracts/a10_published_properties.csv, liu_al_1, column how: alumina 3970 kg/m3 (Mikkola et al. 2018, Table 1); typed, asserted against the text |
| 8.10 | liCpP | 765 | J/kg·K | 8.10 | lit_extracts/a10_published_properties.csv, liu_al_1, column how: alumina 765 J/kg K (Mikkola et al. 2018, Table 1); typed, asserted against the text |
| 8.10 | liRhoW | 997 | kg/m³ | 8.10 | lit_extracts/a10_published_properties.csv, tav_cuo_5, column how: water 997 kg/m3 (Tavousi 2024, Table 3.2), as a10_comparison.py line 152; typed, asserted against the text |
| 8.10 | liCpW | 4179 | J/kg·K | 8.10 | lit_extracts/a10_published_properties.csv, tav_cuo_5, column how: water 4179 J/kg K (Tavousi 2024, Table 3.2), as a10_comparison.py line 152; typed, asserted against the text |
| 8.10 | liLiuRhor | 1.1491 |  | 8.10 | a10_published_fluids.csv, liu_al_5, column rho_r |
| 8.10 | liLiuRcr | 0.9864 |  | 8.10 | a10_published_fluids.csv, liu_al_5, column rhocp_r |
| 8.10 | liEa | 0.789 |  | 8.10 | a08_rule.csv, water_Re 800, column a |
| 8.10 | liEb | 0.285 |  | 8.10 | a06_water_curve.csv, slope d ln h / d ln mdot of the monotone cubic through water's five flows, at Re 800 (as a10_comparison.py line 49) |
| 8.10 | liEc | −0.0079 |  | 8.10 | a08_rule.csv, water_Re 800, column c_mu15 |
| 8.10 | liEd | 0.910 |  | not printed | a08_rule.csv, water_Re 800, column d_mu15 |
| 8.10 | liEbeta | 0.136 |  | not printed | a08_rule.csv, water_Re 800, column beta_used |
| 8.10 | liEm | 6.01 |  | 8.10 | a08_rule.csv, water_Re 800, column m_mu15 |
| 8.10 | liEba | 0.361 |  | 8.10 | ratio of the two exponents above, b / a, at Re 800 |
| 8.10 | liLiuFk | 1.1755 |  | 8.10 | this script: k_r^a for liu_al_5 at the Re-800 flow |
| 8.10 | liLiuFrc | 0.9961 |  | 8.10 | this script: (rho c_p)_r^b for liu_al_5 at the Re-800 flow |
| 8.10 | liLiuFmu | 0.9990 |  | 8.10 | this script: mu_r^c for liu_al_5 at the Re-800 flow |
| 8.10 | liLiuEqVratio | 1.170 |  | 8.10 | this script: product of the three factors; equals 1 + dh_equal_flow/100 of a10_published_fluids_by_flow.csv, liu_al_5, water_Re 800 |
| 8.10 | liLiuEqV | +17.0 | % | 8.10 | a10_published_fluids_by_flow.csv, liu_al_5, water_Re 800, column dh_equal_flow |
| 8.10 | liLiuKeff | 1.2215 |  | 8.10 | this script: k_r (rho c_p)_r^(b/a) for liu_al_5 at the Re-800 flow (a10_comparison.py line 181) |
| 8.10 | liLiuMuBe | 3.33 |  | 8.10 | this script: k_eff^m for liu_al_5 at the Re-800 flow (a10_comparison.py line 182) |
| 8.10 | liLiuFlowR | 0.9925 |  | 8.10 | this script: mu_r / rho_r for liu_al_5 |
| 8.10 | liLiuHwR | 0.9979 |  | not printed | this script: water's h at that flow over water's h at the Re-800 flow, from the monotone cubic through a06_water_curve.csv (a10_comparison.py lines 70-76) |
| 8.10 | liLiuPropTwo | 1.1699 |  | not printed | this script: k_r^a (rho c_p)_r^b mu_r^c with the exponents interpolated in ln(flow) to the fluid's flow (a10_comparison.py lines 89-92) |
| 8.10 | liEaTwo | 0.7894 |  | not printed | this script: exponent a interpolated in ln(flow) to the fluid's flow at the same Re, mu_r/rho_r times the Re-800 flow, between the Re-400 and Re-800 flows (a08_rule.csv, column a; a10_comparison.py lines 89-92) |
| 8.10 | liEbTwo | 0.2844 |  | not printed | this script: exponent b interpolated in ln(flow) to the fluid's flow at the same Re, mu_r/rho_r times the Re-800 flow, between the Re-400 and Re-800 flows (slope of a06_water_curve.csv; a10_comparison.py lines 89-92) |
| 8.10 | liEcTwo | −0.0079 |  | not printed | this script: exponent c interpolated in ln(flow) to the fluid's flow at the same Re, mu_r/rho_r times the Re-800 flow, between the Re-400 and Re-800 flows (a08_rule.csv, column c_mu15; a10_comparison.py lines 89-92) |
| 8.10 | liLiuSameReRatio | 1.167 |  | not printed | this script: product of the two factors; equals 1 + dh_same_Re/100 of a10_published_fluids_by_flow.csv, liu_al_5, water_Re 800 |
| 8.10 | liLiuSameRe | +16.7 | % | 8.10 | a10_published_fluids_by_flow.csv, liu_al_5, water_Re 800, column dh_same_Re |
| 8.10 | liLiuWr | 1.1271 |  | not printed | this script: mu_r^d, the pumping power of liu_al_5 over water's at the Re-800 flow |
| 8.10 | liLiuWaterGain | 1.0164 |  | not printed | this script: (mu_r^d)^beta, water's h at the fluid's pumping power over water's h at the Re-800 flow |
| 8.10 | liLiuEqWratio | 1.151 |  | not printed | this script: equal-flow ratio over the factor above; equals 1 + dh_equal_power/100 of a10_published_fluids_by_flow.csv, liu_al_5, water_Re 800 |
| 8.10 | liLiuEqW | +15.1 | % | 8.10 | a10_published_fluids_by_flow.csv, liu_al_5, water_Re 800, column dh_equal_power |
| 8.10 | liLiuSameReLo | +14.9 |  | 8.10 | a10_published_fluids.csv, liu_al_5, column sameRe_min |
| 8.10 | liLiuSameReHi | +18.3 | % | 8.10 | a10_published_fluids.csv, liu_al_5, column sameRe_max |
| 8.10 | liLiuRe | 870 |  | 8.10 | lit_extracts/a10_published_gains.csv, liu_5_in, column regime ('laminar Re 870') |
| 8.10 | liLiuD | 1.09 |  | not printed | lit_extracts/a10_published_gains.csv, liu_5_in, column geometry ('heated steel tube 1.09 mm, 306 mm') |
| 8.10 | liLiuIn | 19 | % | 8.10 | lit_extracts/a10_published_gains.csv, liu_5_in, column reported_high_pct |
| 8.10 | liLiuOut | 9 | % | 8.10 | lit_extracts/a10_published_gains.csv, liu_5_out, column reported_high_pct (reported as 'under') |
| 8.10 | liLiuUncLo | 2.2 |  | 8.10 | lit_extracts/a10_published_gains.csv, liu_5_in, column stated_uncertainty ('h 2.2 to 9.6 %') |
| 8.10 | liLiuUncHi | 9.6 | % | 8.10 | lit_extracts/a10_published_gains.csv, liu_5_in, column stated_uncertainty ('h 2.2 to 9.6 %') |
| 8.10 | liLamAll | 50 |  | not printed | a10_equal_lambda.csv, number of rows (nanofluid runs of the reproduction, both blocks) |
| 8.10 | liLamRuns | 32 |  | not printed | a10_equal_lambda.csv, rows with in_range True |
| 8.10 | liLamLo | −1.12 |  | 8.10 | a10_equal_lambda.csv, in_range rows, min of dev_pct |
| 8.10 | liLamHi | +1.47 | % | 8.10 | a10_equal_lambda.csv, in_range rows, max of dev_pct |
| 8.10 | liLamAbs | 1.5 | % | 8.10 | a10_equal_lambda.csv, in_range rows, max of /dev_pct/ |
| 8.10 | liTavRe | 1200 |  | not printed | lit_extracts/a10_published_gains.csv, tav_sio2, column regime ('laminar Re 1200') |
| 8.10 | liTavPhi | 5 |  | not printed | lit_extracts/a10_published_gains.csv, tav_sio2, column phi_pct |
| 8.10 | liTavSiPub | +18.4 |  | not printed | lit_extracts/a10_published_gains.csv, tav_sio2, column reported_low_pct |
| 8.10 | liTavCuPub | +9.8 |  | not printed | lit_extracts/a10_published_gains.csv, tav_cuo, column reported_low_pct |
| 8.10 | liTavSi | +19.1 |  | not printed | a10_tavousi.csv, SiO2, Re 1200, column dNu_fitted_law |
| 8.10 | liTavCu | +10.4 |  | not printed | a10_tavousi.csv, CuO, Re 1200, column dNu_fitted_law |
| 8.10 | liTavGap | 0.7 |  | not printed | a10_tavousi.csv, Re 1200, max of /dNu_fitted_law - printed_dNu/ over SiO2 and CuO |
| 8.10 | liBusTiFivePub | +12 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_tio2_5, column reported_low_pct |
| 8.10 | liBusTiTenPub | +22 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_tio2_10, column reported_low_pct |
| 8.10 | liBusAlPub | +5.16 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_al_188, column reported_low_pct |
| 8.10 | liBusAlPhi | 1.88 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_al_188, column phi_pct |
| 8.10 | liBusTiPhiA | 5 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_tio2_5, column phi_pct |
| 8.10 | liBusTiPhiB | 10 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_tio2_10, column phi_pct |
| 8.10 | liBusPipeUnc | Nu 5 to 8\,\% |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_tio2_5, column stated_uncertainty |
| 8.10 | liBusCoilUnc | Nu 4.6\,\% |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_al_188, column stated_uncertainty |
| 8.10 | liBusPipeGeo | heated copper pipe 7.88\,mm with twisted tape, 1.5\,m |  | not printed | lit_extracts/a10_published_gains.csv, bus_tio2_5, column geometry |
| 8.10 | liBusPipeReg | laminar, Re 400 to 1200 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_tio2_5, column regime |
| 8.10 | liBusCoilGeo | copper double-pipe helical coil, 13.28\,mm |  | not printed | lit_extracts/a10_published_gains.csv, bus_al_188, column geometry |
| 8.10 | liBusAlEqVlo | +3.2 |  | 8.10 | a10_published_fluids.csv, bus_al_188, column eqV_min |
| 8.10 | liBusAlEqVhi | +4.2 | % | 8.10 | a10_published_fluids.csv, bus_al_188, column eqV_max |
| 8.10 | liMitDev | 27 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_al6_dev, column reported_low_pct |
| 8.10 | liMitEnt | 17 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_al6_ent, column reported_low_pct |
| 8.10 | liMitDevR | 1.27 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_al6_dev, 1 + reported_low_pct / 100 |
| 8.10 | liMitEntR | 1.17 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_al6_ent, 1 + reported_low_pct / 100 |
| 8.10 | liMitZrDev | 3 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_zr_dev, column reported_low_pct |
| 8.10 | liMitZrEnt | 2 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_zr_ent, column reported_low_pct |
| 8.10 | liMitPhi | 6 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_al6_dev, column phi_pct |
| 8.10 | liMitZrPhi | 1.32 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_zr_dev, column phi_pct |
| 8.10 | liMitN | 0.66 |  | 8.10 | this script: ln(1.17)/ln(1.27) from the two rows above; a10_report.txt section 5 gives 0.657 |
| 8.10 | liMitNzr | 0.67 |  | 8.10 | this script: ln(1.02)/ln(1.03) from the two zirconia rows; a10_report.txt section 5 gives 0.670 |
| 8.10 | liMitGeo | heated vertical steel tube 4.5\,mm, 1.01\,m |  | not printed | lit_extracts/a10_published_gains.csv, bus_al6_dev, column geometry |
| 8.10 | liMitZrDevR | 1.03 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_zr_dev, 1 + reported_low_pct / 100 |
| 8.10 | liMitZrEntR | 1.02 |  | 8.10 | lit_extracts/a10_published_gains.csv, bus_zr_ent, 1 + reported_low_pct / 100 |
| 8.10 | liMitUnc | 10 | % | 8.10 | lit_extracts/a10_published_gains.csv, bus_al6_dev, column stated_uncertainty |
| 8.10 | liMikPhi | 1.81 | % | 8.10 | lit_extracts/a10_published_properties.csv, mik_sio2_181, column phi_pct |
| 8.10 | liMikPubLo | +12.5 |  | 8.10 | lit_extracts/a10_published_gains.csv, mik_sio2_re, column reported_low_pct |
| 8.10 | liMikPubHi | +20.5 | % | 8.10 | lit_extracts/a10_published_gains.csv, mik_sio2_re, column reported_high_pct |
| 8.10 | liMikPr | 5 | % | 8.10 | lit_extracts/a10_published_gains.csv, mik_all_pr, columns reported_low_pct and reported_high_pct (-5 and 5) |
| 8.10 | liMikUnc | $h$ 1\,\% |  | 8.10 | lit_extracts/a10_published_gains.csv, mik_sio2_re, column stated_uncertainty |
| 8.10 | liMikReLo | 1000 |  | 8.10 | lit_extracts/a10_published_gains.csv, mik_sio2_re, column regime ('Re 1000 to 11000') |
| 8.10 | liMikReHi | 11\,000 |  | 8.10 | lit_extracts/a10_published_gains.csv, mik_sio2_re, column regime ('Re 1000 to 11000') |
| 8.10 | liMikGeo | vertical double pipe, 6\,mm tube, 1.47\,m, counter-flow |  | not printed | lit_extracts/a10_published_gains.csv, mik_sio2_re, column geometry |
| 8.10 | liMikNuLo | +4.5 |  | 8.10 | a10_published_fluids_by_flow.csv, mik_sio2_181, min of dNu_same_Re over the flows in range |
| 8.10 | liMikNuHi | +5.5 | % | 8.10 | a10_published_fluids_by_flow.csv, mik_sio2_181, max of dNu_same_Re over the flows in range |
| 8.10 | liMikEqWlo | −3.5 |  | not printed | a10_published_fluids.csv, mik_sio2_181, column eqW_max |
| 8.10 | liMikEqWhi | −3.8 |  | not printed | a10_published_fluids.csv, mik_sio2_181, column eqW_min |
| 8.10 | liMikAllWlo | −0.1 |  | not printed | a10_published_fluids.csv, the nine rows of Mikkola et al. (2018), max of eqW_max |
| 8.10 | liMikAllWhi | −3.8 |  | not printed | a10_published_fluids.csv, the nine rows of Mikkola et al. (2018), min of eqW_min |
| 8.10 | liMeyAPhi | 0.33 |  | 8.10 | lit_extracts/a10_published_properties.csv, mey_cnt_033, column phi_pct |
| 8.10 | liMeyANuPub | −1.6 |  | 8.10 | lit_extracts/a10_published_gains.csv, mey_033_re, column reported_low_pct |
| 8.10 | liMeyAHPub | −3.3 |  | 8.10 | lit_extracts/a10_published_gains.csv, mey_033_v, column reported_low_pct |
| 8.10 | liMeyAHPubAbs | 3.3 |  | not printed | lit_extracts/a10_published_gains.csv, mey_033_v, column reported_low_pct, magnitude |
| 8.10 | liMeyANuLo | +4.3 |  | 8.10 | a10_published_fluids_by_flow.csv, mey_cnt_033, min of dNu_same_Re over the flows in range |
| 8.10 | liMeyANuHi | +5.1 |  | 8.10 | a10_published_fluids_by_flow.csv, mey_cnt_033, max of dNu_same_Re over the flows in range |
| 8.10 | liMeyAEqVlo | +1.0 |  | 8.10 | a10_published_fluids.csv, mey_cnt_033, column eqV_min |
| 8.10 | liMeyAEqVhi | +1.6 |  | 8.10 | a10_published_fluids.csv, mey_cnt_033, column eqV_max |
| 8.10 | liMeyBPhi | 0.75 | % | 8.10 | lit_extracts/a10_published_properties.csv, mey_cnt_075, column phi_pct |
| 8.10 | liMeyBNuPub | +2.2 | % | 8.10 | lit_extracts/a10_published_gains.csv, mey_075_re, column reported_low_pct |
| 8.10 | liMeyBHPub | −6.6 | % | 8.10 | lit_extracts/a10_published_gains.csv, mey_075_v, column reported_low_pct |
| 8.10 | liMeyBHPubAbs | 6.6 |  | not printed | lit_extracts/a10_published_gains.csv, mey_075_v, column reported_low_pct, magnitude |
| 8.10 | liMeyBNuLo | +9.4 |  | 8.10 | a10_published_fluids_by_flow.csv, mey_cnt_075, min of dNu_same_Re over the flows in range |
| 8.10 | liMeyBNuHi | +10.8 | % | 8.10 | a10_published_fluids_by_flow.csv, mey_cnt_075, max of dNu_same_Re over the flows in range |
| 8.10 | liMeyBEqVlo | +1.5 |  | 8.10 | a10_published_fluids.csv, mey_cnt_075, column eqV_min |
| 8.10 | liMeyBEqVhi | +2.7 | % | 8.10 | a10_published_fluids.csv, mey_cnt_075, column eqV_max |
| 8.10 | liMeyGapLo | 6 |  | not printed | this script: a10_published_fluids_by_flow.csv dNu_same_Re minus lit_extracts/a10_published_gains.csv reported_low_pct, smallest of the two loadings |
| 8.10 | liMeyGapHi | 9 |  | not printed | this script: a10_published_fluids_by_flow.csv dNu_same_Re minus lit_extracts/a10_published_gains.csv reported_low_pct, largest of the two loadings |
| 8.10 | liMeyKcutLo | 1.4 |  | not printed | this script: 100 (k_r^a - 1) for mey_cnt_033 at the Re-2000 flow (a from a08_rule.csv) |
| 8.10 | liMeyKcutHi | 2.8 |  | not printed | this script: 100 (k_r^a - 1) for mey_cnt_075 at the Re-400 flow (a from a08_rule.csv) |
| 8.10 | liMeyOursVlo | 1.0 |  | not printed | a10_published_fluids.csv, mey_cnt_033 and mey_cnt_075, min of eqV_min |
| 8.10 | liMeyOursVhi | 2.7 |  | not printed | a10_published_fluids.csv, mey_cnt_033 and mey_cnt_075, max of eqV_max |
| 8.10 | liMeyEqWlo | −0.5 |  | not printed | a10_published_fluids.csv, mey_cnt_033 and mey_cnt_075, max of eqW_max |
| 8.10 | liMeyEqWhi | −2.9 |  | not printed | a10_published_fluids.csv, mey_cnt_033 and mey_cnt_075, min of eqW_min |
| 8.10 | liMeyUncNu | 2.45 | % | 8.10 | lit_extracts/a10_published_gains.csv, mey_033_re, column stated_uncertainty ('Nu 2.45 %') |
| 8.10 | liMeyUncH | $h$ 1.4 to 2.5\,\% |  | 8.10 | lit_extracts/a10_published_gains.csv, mey_033_v, column stated_uncertainty |
| 8.10 | liMeyD | 5.16 |  | not printed | lit_extracts/a10_published_gains.csv, mey_033_re, column geometry ('heated horizontal copper tube 5.16 mm, 1 m') |
| 8.10 | liMeyGeo | heated horizontal copper tube 5.16\,mm, 1\,m |  | not printed | lit_extracts/a10_published_gains.csv, mey_033_re, column geometry |
| 8.10 | liMeyReLo | 1000 |  | 8.10 | lit_extracts/a10_published_gains.csv, mey_033_v, column regime ('Re 1000 to 8000') |
| 8.10 | liMeyReHi | 8000 |  | 8.10 | lit_extracts/a10_published_gains.csv, mey_033_v, column regime ('Re 1000 to 8000') |
| 8.10 | liMeyRe | 2000 |  | 8.10 | lit_extracts/a10_published_gains.csv, mey_033_re, column regime ('laminar Re 2000') |
| 8.10 | liMeyTubeLo | 10 |  | 8.10 | lit_extracts/meyer_2013.md line 37: nanotube length 10 to 30 micrometres (abstract p. 1; p. 9); typed |
| 8.10 | liMeyTubeHi | 30 |  | 8.10 | lit_extracts/meyer_2013.md line 37: nanotube length 10 to 30 micrometres (abstract p. 1; p. 9); typed |
| 8.10 | liMeyKunc | 5 | % | 8.10 | lit_extracts/meyer_2013.md line 48: conductivity meter, stated uncertainty 5 % (p. 10); typed |
| 8.10 | liDittusMu | −0.4 |  | not printed | exponent of viscosity in h at a fixed velocity from Nu = 0.023 Re^0.8 Pr^0.4 (Bergman et al. 2017, Eq. 8.60): 0.4 - 0.8 |
| 8.10 | liWuTi | +27.65 |  | 8.10 | lit_extracts/a10_published_gains.csv, hyb_tio2, column reported_low_pct |
| 8.10 | liWuSi | +19.53 |  | 8.10 | lit_extracts/a10_published_gains.csv, hyb_sio2, column reported_low_pct |
| 8.10 | liWuMix | +40.25 | % | 8.10 | lit_extracts/a10_published_gains.csv, hyb_mix, column reported_low_pct |
| 8.10 | liWuPhi | 0.20 | % | 8.10 | lit_extracts/a10_published_gains.csv, hyb_tio2, column phi_pct |
| 8.10 | liWuRe | 550 |  | 8.10 | lit_extracts/a10_published_gains.csv, hyb_tio2, column regime ('laminar Re 550') |
| 8.10 | liWuGum | 0.15 |  | not printed | A10_against_the_literature.md Table A10-3a row 9 and lit_extracts/tio2_sio2_hybrid_2026.md section 5: xanthan gum 0.15 wt % (abstract, PDF p. 1); typed |
| 8.10 | liWuUnc | 1.6 | % | 8.10 | A10_against_the_literature.md Table A10-3b row 9 and lit_extracts/tio2_sio2_hybrid_2026.md line 106: 1.60 % (Sec. 2.2.5, PDF p. 8), quantity not named; typed |
| 8.10 | liAlamLo | 5.9 |  | 8.10 | a10_bounds.csv, ZnO 0.1 % in ethylene glycol, column reported ('h x 5.9') |
| 8.10 | liAlamHi | 11.6 |  | 8.10 | a10_bounds.csv, ZnO 0.3 % in ethylene glycol, column reported ('h x 11.6') |
| 8.10 | liAlamPhiLo | 0.1 |  | 8.10 | lit_extracts/a10_published_gains.csv, zno_eg, column phi_pct ('0.1 to 0.3') |
| 8.10 | liAlamPhiHi | 0.3 | % | 8.10 | lit_extracts/a10_published_gains.csv, zno_eg, column phi_pct ('0.1 to 0.3') |
| 8.10 | liAlamRe | 400 |  | 8.10 | lit_extracts/a10_published_gains.csv, zno_eg, column regime ('laminar Re 400') |
| 8.10 | liAlamBoundLo | 11 |  | 8.10 | a10_bounds.csv, ZnO 0.1 % in ethylene glycol, column parallel_bound_k_pct |
| 8.10 | liAlamBoundHi | 33 | % | 8.10 | a10_bounds.csv, ZnO 0.3 % in ethylene glycol, column parallel_bound_k_pct |
| 8.10 | liBoundFacLo | 11 |  | 8.10 | this script: reported gain in h (lit_extracts/a10_published_gains.csv) over the parallel bound on k (a10_bounds.csv), smallest of the three (TiO2 0.20 %) |
| 8.10 | liBoundFacHi | 44 |  | 8.10 | this script: reported gain in h (lit_extracts/a10_published_gains.csv) over the parallel bound on k (a10_bounds.csv), largest of the three (ZnO 0.1 %) |
| 8.10 | liErdZnLo | +19 |  | 8.10 | lit_extracts/a10_published_gains.csv, rad_zno, column reported_low_pct |
| 8.10 | liErdZnHi | +41 |  | 8.10 | lit_extracts/a10_published_gains.csv, rad_zno, column reported_high_pct |
| 8.10 | liErdHyLo | +22 |  | 8.10 | lit_extracts/a10_published_gains.csv, rad_hyb, column reported_low_pct |
| 8.10 | liErdHyHi | +52 | % | 8.10 | lit_extracts/a10_published_gains.csv, rad_hyb, column reported_high_pct |
| 8.10 | liErdPhi | 0.3 | % | 8.10 | lit_extracts/a10_published_gains.csv, rad_zno, column phi_pct |
| 8.10 | liErdUncA | 3.9 |  | 8.10 | A10_against_the_literature.md Table A10-3b row 11 and lit_extracts/experimental_cfd_2026.md line 122: heat transfer rate 3.93 % (Table 7, PDF p. 13); typed |
| 8.10 | liErdUncB | 26 | % | 8.10 | A10_against_the_literature.md Table A10-3b row 11 and lit_extracts/experimental_cfd_2026.md line 123: 26.25 % (Sec. 4, PDF p. 9); typed |
| 8.10 | liTengLo | +33 |  | 8.10 | lit_extracts/a10_published_gains.csv, teng_15, column reported_low_pct |
| 8.10 | liTengHi | +39 | % | 8.10 | lit_extracts/a10_published_gains.csv, teng_15, column reported_high_pct |
| 8.10 | liTengPhi | 1.5 |  | 8.10 | lit_extracts/a10_published_gains.csv, teng_15, column phi_pct ('1.5 wt') |
| 8.10 | liTengUnc | capacity 3.3\,\% |  | 8.10 | lit_extracts/a10_published_gains.csv, teng_15, column stated_uncertainty |
| 8.10 | liLiuGeo | heated steel tube 1.09\,mm, 306\,mm |  | not printed | lit_extracts/a10_published_gains.csv, liu_5_in, column geometry |
| 8.10 | liWuGeo | aluminium minichannel heat sink |  | 8.10 | lit_extracts/a10_published_gains.csv, hyb_tio2, column geometry |
| 8.10 | liAlamGeo | copper coil in a water bath |  | not printed | lit_extracts/a10_published_gains.csv, zno_eg, column geometry |
| 8.10 | liErdGeo | automotive radiator |  | not printed | lit_extracts/a10_published_gains.csv, rad_zno, column geometry |
| 8.10 | liTengGeo | air-cooled exchanger |  | not printed | lit_extracts/a10_published_gains.csv, teng_15, column geometry |
| 8.10 | liBigMin | 19 |  | not printed | lit_extracts/a10_published_gains.csv, rows hyb_*, zno_eg, rad_*, teng_15: min of reported_low_pct (rad_zno, 18.6) |
| 8.10 | liTiThirdLo | +0.3 |  | 8.10 | a06_bases.csv, TiO2, basis 'same Re', solved, both sets, min of dh, divided by 3 (0.2 % against 0.6 %) |
| 8.10 | liTiThirdHi | +0.9 | % | 8.10 | a06_bases.csv, TiO2, basis 'same Re', solved, both sets, max of dh, divided by 3 (0.2 % against 0.6 %) |
| 8.10 | liDutyLo | −0.13 |  | 8.10 | a07_duty.csv, three fluids at 0.6 %, both sets, equal volumetric flow, min of dQ |
| 8.10 | liDutyHi | +0.56 | % | 8.10 | a07_duty.csv, three fluids at 0.6 %, both sets, equal volumetric flow, max of dQ |
| 8.10 | liDutyMlo | −0.31 |  | 8.10 | a06_bases.csv, basis 'equal mass flow', solved, min of dQ |
| 8.10 | liDutyMhi | +0.07 | % | 8.10 | a06_bases.csv, basis 'equal mass flow', solved, max of dQ |
| 8.10 | liHybN | 22 |  | not printed | a07_hybrid.csv, number of rows |
| 8.10 | liHybMax | 0.004 | percentage point | 8.10 | a07_hybrid.csv, max of /hyb_minus_mean_h/ |
| 8.10 | liValMono | 8 |  | 8.10 | A10_against_the_literature.md Table A10-3b row 13; lit_extracts/vallejo_2022.md section 9a (Vallejo et al. 2022, Table 2, p. 4): a mono fluid best in 8 of the 9 laminar studies; typed |
| 8.10 | liValAll | 9 |  | 8.10 | A10_against_the_literature.md Table A10-3b row 13; lit_extracts/vallejo_2022.md section 9a: nine laminar studies; typed |
| 8.10 | liKp | 8.4 |  | not printed | a10_comparison.py line 271: conductivity of TiO2, 8.4 W/m K (the campaign's value); typed |
| 8.10 | liKw | 0.613 |  | not printed | a10_comparison.py line 270: conductivity of water, 0.613 W/m K (Tavousi 2024, Table 3.2); typed |
| 8.10 | liKappa | 13.703 |  | not printed | this script: 8.4 / 0.613 |
| 8.10 | liKappaM | 12.703 |  | not printed | this script: 8.4 / 0.613 - 1 |
| 8.10 | liBoundFacWu | 10.9 |  | not printed | this script: reported gain in h (lit_extracts/a10_published_gains.csv, hyb_tio2) over the parallel bound on k (a10_bounds.csv, TiO2 0.20 %) |
| 8.10 | liPhiB | 0.002 |  | not printed | lit_extracts/a10_published_gains.csv, hyb_tio2, column phi_pct / 100 |
| 8.10 | liMxwNum | 15.754 |  | not printed | this script: numerator of Maxwell's rule for TiO2 at 0.20 % |
| 8.10 | liMxwDen | 15.678 |  | not printed | this script: denominator of Maxwell's rule for TiO2 at 0.20 % |
| 8.10 | liMxw | 1.0049 |  | 8.10 | a10_bounds.csv, TiO2 0.20 % in water, 1 + Maxwell_k_pct / 100 |
| 8.10 | liMxwPct | +0.49 |  | not printed | a10_bounds.csv, TiO2 0.20 % in water, column Maxwell_k_pct |
| 8.10 | liPar | 1.0254 |  | 8.10 | a10_bounds.csv, TiO2 0.20 % in water, 1 + parallel_bound_k_pct / 100 |
| 8.10 | liParPct | +2.54 | % | 8.10 | a10_bounds.csv, TiO2 0.20 % in water, column parallel_bound_k_pct |
| 8.10 | liParRest | 0.998 |  | not printed | this script: 1 - phi for TiO2 at 0.20 % |
| 8.10 | liPubN | 26 |  | 8.10 | a10_published_fluids.csv, rows with kind other than 'modelled' |
| 8.10 | liPubBoth | 10 |  | 8.10 | a10_published_fluids.csv, measured rows with mu_r below breakeven_mu_400 and below breakeven_mu_2000 |
| 8.10 | liPubNeither | 15 |  | 8.10 | a10_published_fluids.csv, measured rows with mu_r above breakeven_mu_400 and above breakeven_mu_2000 |
| 8.10 | liPubSide | one |  | 8.10 | a10_published_fluids.csv, measured rows with mu_r between breakeven_mu_2000 and breakeven_mu_400 (bus_tio2_10) |
| 8.10 | liVisBetween | 12 |  | 8.10 | a10_property_rules.csv, mu_where 'between the two', number of rows |
| 8.10 | liBtAPr | 11.57 |  | not printed | lit_extracts/a10_published_properties.csv, bus_tio2_5, column how (inlet Prandtl number of the nanofluid, p. 519) |
| 8.10 | liBtAPrR | 1.6552 |  | not printed | lit_extracts/a10_published_properties.csv, bus_tio2_5, column Pr_r_printed |
| 8.10 | liBtAKr | 1.12 |  | not printed | lit_extracts/a10_published_properties.csv, bus_tio2_5, column k_r |
| 8.10 | liBtACpr | 0.8470 |  | not printed | a08_T.csv, TiO2 5 %, rule brinkman, water_Re 800, column cp_r (a10_comparison.py line 173) |
| 8.10 | liBtAEqWlo | −0.4 |  | 8.10 | a10_published_fluids.csv, bus_tio2_5, column eqW_max |
| 8.10 | liBtAEqWhi | −2.6 | % | 8.10 | a10_published_fluids.csv, bus_tio2_5, column eqW_min |
| 8.10 | liBtAKgain | 12 |  | not printed | lit_extracts/a10_published_properties.csv, bus_tio2_5, column k_r, as a rise in per cent |
| 8.10 | liBtAMur | 2.19 |  | 8.10 | a10_published_fluids.csv, bus_tio2_5, column mu_r (derived: Pr_r k_r / c_p,r) |
| 8.10 | liBtAMuDisp | 1.13 |  | not printed | a08_T.csv, TiO2 5 %, rule brinkman, Re-1200 flow, column mu_r (the value of the table of Section 8.8, two decimals) |
| 8.10 | liBtAMuClump | 1.54 |  | not printed | a08_T.csv, TiO2 5 %, rule kd_agg3, Re-1200 flow, column mu_r (the value of the table of Section 8.8, two decimals) |
| 8.10 | liBtBKgain | 22 |  | not printed | lit_extracts/a10_published_properties.csv, bus_tio2_10, column k_r, as a rise in per cent |
| 8.10 | liBtBMur | 3.31 |  | not printed | a10_published_fluids.csv, bus_tio2_10, column mu_r (derived: Pr_r k_r / c_p,r) |
| 8.10 | liBtBMuDisp | 1.30 |  | not printed | a08_T.csv, TiO2 10 %, rule brinkman, Re-1200 flow, column mu_r (the value of the table of Section 8.8, two decimals) |
| 8.10 | liBtBMuClump | 2.81 |  | not printed | a08_T.csv, TiO2 10 %, rule kd_agg3, Re-1200 flow, column mu_r (the value of the table of Section 8.8, two decimals) |
| 8.10 | liPrW | 6.99 |  | not printed | lit_extracts/a10_published_properties.csv, bus_tio2_5, column how (inlet Prandtl number of water, p. 519) |
| 8.10 | liTfDispLo | +6.6 |  | not printed | a08_T_summary.csv, TiO2 5 %, rule brinkman, column dh_eqW_min |
| 8.10 | liTfDispHi | +8.4 |  | not printed | a08_T_summary.csv, TiO2 5 %, rule brinkman, column dh_eqW_max |
| 8.10 | liTfClumpLo | +2.1 |  | not printed | a08_T_summary.csv, TiO2 5 %, rule kd_agg3, column dh_eqW_min |
| 8.10 | liTfClumpHi | +4.5 |  | not printed | a08_T_summary.csv, TiO2 5 %, rule kd_agg3, column dh_eqW_max |
| 8.10 | liReMax | 2048 |  | 8.10 | a11_report.txt, section 1: largest tube Reynolds number at the bulk properties over the 413 runs |
| 8.10 | liReOut | 2072 |  | 8.10 | a11_report.txt, section 1: rig water at Re 2000, Reynolds number with the outlet viscosity |
| 8.10 | liReWall | 2414 |  | 8.10 | a11_report.txt, section 1: rig water at Re 2000, Reynolds number with the mean wall viscosity |
| 8.10 | liTauTi | 4.0\times10^{-10} |  | not printed | a11_particles.csv, TiO2 40 nm, column t_p_s |
| 8.10 | liStkTiLo | 7\times10^{-10} |  | 8.10 | a11_particles.csv, TiO2 40 nm, Re 400, column stokes |
| 8.10 | liStkTiHi | 4\times10^{-9} |  | 8.10 | a11_particles.csv, TiO2 40 nm, Re 2000, column stokes |
| 8.10 | liStkAshLo | 5\times10^{-6} |  | 8.10 | a11_particles.csv, palm ash 5 um, Re 400, column stokes |
| 8.10 | liStkAshHi | 8\times10^{-5} |  | 8.10 | a11_particles.csv, palm ash 8 um, Re 2000, column stokes |
| 8.10 | liFallTi | 0.0002 |  | not printed | a11_particles.csv, TiO2 40 nm, Re 400, column fall_mm |
| 8.10 | liFallAlo | 1.3 | mm | 8.10 | a11_particles.csv, palm ash 5 um, Re 400, column fall_mm |
| 8.10 | liFallApct | 9 | % | 8.10 | a11_particles.csv, palm ash 5 um, Re 400, column fall_pct_of_bore |
| 8.10 | liFallAhiRe | 0.23 |  | 8.10 | a11_particles.csv, palm ash 5 um, Re 2000, column fall_mm |
| 8.10 | liFallBlo | 3.3 | mm | 8.10 | a11_particles.csv, palm ash 8 um, Re 400, column fall_mm |
| 8.10 | liFallBpct | 24 | % | 8.10 | a11_particles.csv, palm ash 8 um, Re 400, column fall_pct_of_bore |
| 8.10 | liFallBhiRe | 0.6 | mm | 8.10 | a11_particles.csv, palm ash 8 um, Re 2000, column fall_mm |
| 8.10 | liG | 9.81 |  | not printed | a11_threats.py line 20: g |
| 8.10 | liDm | 0.014 |  | not printed | a11_threats.py line 20: bore of the tube, 0.014 m (PROJECT_FACTS section 4) |
| 8.10 | liDmm | 14 |  | not printed | a11_threats.py line 20: bore of the tube, 0.014 m (PROJECT_FACTS section 4) |
| 8.10 | liLtube | 1.8 |  | not printed | a11_threats.py line 20: heated length, 1.8 m (PROJECT_FACTS section 4) |
| 8.10 | liRhoAsh | 2200 | kg/m³ | 8.10 | a11_threats.py line 57: density assumed for the palm ash in the campaign, 2200 kg/m3; typed |
| 8.10 | liDash | 5 |  | 8.10 | a11_threats.py line 57: particle diameter of the lower cut, 5 micrometres; typed |
| 8.10 | liDashHi | 8 |  | 8.10 | a11_threats.py line 57: particle diameter of the upper cut, 8 micrometres; typed |
| 8.10 | liDti | 40 |  | 8.10 | a11_threats.py line 57: TiO2 particle diameter, 40 nm; typed |
| 8.10 | liRhoWin | 999.6 |  | not printed | this script: density of water at 295.15 K from Alhulaifi (2025) Eq. 5, as a11_threats.py line 31 |
| 8.10 | liMuWin | 9.548 |  | not printed | this script: viscosity of water at 295.15 K from Alhulaifi (2025) Eq. 7, as a11_threats.py line 33, in units of 1e-4 Pa s |
| 8.10 | liVs | 17.1 |  | 8.10 | a11_particles.csv, palm ash 5 um, column settling_um_per_s |
| 8.10 | liVsSI | 1.71 |  | not printed | a11_particles.csv, palm ash 5 um, column settling_um_per_s, in units of 1e-5 m/s |
| 8.10 | liVmean | 0.0237 |  | not printed | a11_particles.csv, palm ash 5 um, Re 400: 1.8 m / residence_s (mean velocity of rig water at Re 400, case B4_rig_water_p000_mB_Re400, column V_mean_m_s) |
| 8.10 | liTres | 75.9 | s | 8.10 | a11_particles.csv, palm ash 5 um, Re 400, column residence_s |
| 8.10 | liFallCalc | 1.30 |  | not printed | a11_particles.csv, palm ash 5 um, Re 400, column fall_mm |
| 8.10 | liFallCalcPct | 9.3 |  | not printed | a11_particles.csv, palm ash 5 um, Re 400, column fall_pct_of_bore |
| 8.10 | liTauAsh | 3.20\times10^{-6} |  | not printed | a11_particles.csv, palm ash 5 um, column t_p_s |
| 8.10 | liStkCalc | 5\times10^{-6} |  | not printed | a11_particles.csv, palm ash 5 um, Re 400, column stokes |
| 8.10 | liGrA | 1.07 |  | 8.10 | a11_buoyancy.csv, Re 400, column GrRe2_tube |
| 8.10 | liGrB | 0.21 |  | not printed | a11_buoyancy.csv, Re 800, column GrRe2_tube |
| 8.10 | liGrC | 0.08 |  | not printed | a11_buoyancy.csv, Re 1200, column GrRe2_tube |
| 8.10 | liGrE | 0.02 |  | 8.10 | a11_buoyancy.csv, Re 2000, column GrRe2_tube |
| 8.10 | liGrAnnLo | 69 |  | 8.10 | a11_buoyancy.csv, min of GrRe2_annulus |
| 8.10 | liGrAnnHi | 82 |  | 8.10 | a11_buoyancy.csv, max of GrRe2_annulus |
| 8.10 | liRaRlo | 0.94 |  | not printed | a11_report.txt, section 3, the four lines 'Gr ratio ... Ra ratio ...' (TiO2 and palm ash at 0.6 %, sets A and B): min of the Ra ratio |
| 8.10 | liRaRhi | 0.99 |  | not printed | a11_report.txt, section 3, the four lines 'Gr ratio ... Ra ratio ...' (TiO2 and palm ash at 0.6 %, sets A and B): max of the Ra ratio |
| 8.10 | liRaQlo | 0.3 |  | 8.10 | a11_report.txt, section 3, the four lines 'Gr ratio ... Ra ratio ...' (TiO2 and palm ash at 0.6 %, sets A and B): smallest loss, Ra^(1/4) ratio minus 1, in per cent |
| 8.10 | liRaQhi | 1.6 | % | 8.10 | a11_report.txt, section 3, the four lines 'Gr ratio ... Ra ratio ...' (TiO2 and palm ash at 0.6 %, sets A and B): largest loss, Ra^(1/4) ratio minus 1, in per cent |
| 8.10 | liKrA | 1.008 |  | 8.10 | a11_report.txt, section 4, TiO2 at 0.6 %: k_r, set A |
| 8.10 | liKrB | 1.015 |  | 8.10 | a11_report.txt, section 4, TiO2 at 0.6 %: k_r, Maxwell (set B) |
| 8.10 | liKrPar | 1.077 |  | 8.10 | a11_report.txt, section 4, TiO2 at 0.6 %: k_r, parallel bound |
| 8.10 | liKhLo | +0.60 |  | 8.10 | a11_report.txt, section 4, TiO2 at 0.6 %: h from conductivity alone, set A, Re-2000 flow |
| 8.10 | liKhHi | +1.23 | % | 8.10 | a11_report.txt, section 4, TiO2 at 0.6 %: h from conductivity alone, Maxwell (set B), Re-400 flow |
| 8.10 | liKhParLo | +5.37 |  | 8.10 | a11_report.txt, section 4, TiO2 at 0.6 %: h from conductivity alone, parallel bound, Re-2000 flow |
| 8.10 | liKhParHi | +6.27 | % | 8.10 | a11_report.txt, section 4, TiO2 at 0.6 %: h from conductivity alone, parallel bound, Re-400 flow |
| 8.10 | liMuRlo | 1.015 |  | 8.10 | a11_report.txt, section 4: viscosity ratio at 0.6 %, Brinkman; the lowest of the candidate rules compared at 0.6 % in Section 2.2.5 of the literature review (LITERATURE/20_EXPANDED_REVIEW.md, lines 548 to 551) |
| 8.10 | liMuRhi | 1.175 |  | 8.10 | a11_report.txt, section 4: viscosity ratio at 0.6 %, the upper value for ordinary oxide dispersions; A11_limits_and_threats.md line 82 names it: the highest of the candidate rules compared at 0.6 % in Section 2.2.5 of the literature review (LITERATURE/20_EXPANDED_REVIEW.md, lines 548 to 551: the rules span 1.015 to 1.175) |
| 8.10 | liMuHabs | 0.39 | % | 8.10 | a11_report.txt, section 4: h at equal flow for mu_r 1.175, Re-2000 flow, magnitude (the largest of the six values) |
| 8.10 | liTiEqVlo | +0.9 |  | not printed | a07_equal_flow_all.csv, TiO2 0.6 %, both sets, five flows, min of dh |
| 8.10 | liTiEqVhi | +1.2 |  | not printed | a07_equal_flow_all.csv, TiO2 0.6 %, both sets, five flows, max of dh |
| 8.11 | suRuns | 413 |  | 8.11 | a02_energy.csv, number of rows (one per run) |
| 8.11 | suEnergy | 0.029 | % | 8.11 | a02_energy.csv, max /imbalance_tube_pct/ |
| 8.11 | suMesh | 0.04 | % | 8.11 | typed: A02_verification.md, 'within about 0.04 % of its mesh-converged value' (0.01 % axial, 0.03 % radial) |
| 8.11 | suFReA | 63.97 |  | not printed | a02_fre.csv, reference water Re 400, fRe_1.2-1.7m |
| 8.11 | suFReB | 63.99 |  | not printed | a02_fre.csv, reference water Re 800, fRe_1.2-1.7m |
| 8.11 | suGap | 0.32 | percentage point | 8.11 | a04_enhancements.csv, Re 2000, max /S1_dNu - published/ |
| 8.11 | suEqLo | −2.1 |  | 8.11 | a04_eq31.csv, block S1, min cfd_vs_eq31_pct |
| 8.11 | suEqHi | +1.5 | % | 8.11 | a04_eq31.csv, block S1, max cfd_vs_eq31_pct |
| 8.11 | suTavSi | 19.1 |  | not printed | a10_tavousi.csv, SiO2, Re 1200, dNu_fitted_law |
| 8.11 | suTavCu | 10.4 |  | not printed | a10_tavousi.csv, CuO, Re 1200, dNu_fitted_law |
| 8.11 | suTavSiPub | 18.4 |  | not printed | a10_tavousi.csv, SiO2, printed_dNu (Tavousi 2024, p. 119) |
| 8.11 | suTavCuPub | 9.8 |  | not printed | a10_tavousi.csv, CuO, printed_dNu (Tavousi 2024, p. 119) |
| 8.11 | suBaseRe | 2.57 | % | 8.11 | a06_bases.csv, TiO2 0.6 %, Set A, Re-1200 flow, same Re, dh |
| 8.11 | suBaseV | 0.96 | % | 8.11 | a06_bases.csv, TiO2 0.6 %, Set A, Re-1200 flow, equal volumetric flow, dh |
| 8.11 | suBaseM | 0.36 | % | 8.11 | a06_bases.csv, TiO2 0.6 %, Set A, Re-1200 flow, equal mass flow, dh |
| 8.11 | suBaseW | 0.08 | % | 8.11 | a06_bases.csv, TiO2 0.6 %, Set A, Re-1200 flow, equal pumping power, dh |
| 8.11 | suTiA | +0.97 |  | 8.11 | a07_equal_flow_all.csv, TiO2 0.6 %, Set A, mean of dh over five flows |
| 8.11 | suTiB | +1.08 | % | 8.11 | a07_equal_flow_all.csv, TiO2 0.6 %, Set B, mean of dh over five flows |
| 8.11 | suAshA | +0.60 |  | 8.11 | a07_equal_flow_all.csv, palm ash 0.6 %, Set A, mean of dh over five flows |
| 8.11 | suAshB | −0.23 | % | 8.11 | a07_equal_flow_all.csv, palm ash 0.6 %, Set B, mean of dh over five flows |
| 8.11 | suHybA | +0.78 |  | 8.11 | a07_equal_flow_all.csv, hybrid 0.6 %, Set A, mean of dh over five flows |
| 8.11 | suHybB | +0.42 | % | 8.11 | a07_equal_flow_all.csv, hybrid 0.6 %, Set B, mean of dh over five flows |
| 8.11 | suHyb | 0.004 | percentage point | 8.11 | a07_hybrid.csv, max /hyb_minus_mean_h/ |
| 8.11 | suMhi | 6.93 |  | 8.11 | a08_rule.csv, Re-400 flow, m_mu15 |
| 8.11 | suMlo | 5.07 |  | 8.11 | a08_rule.csv, Re-2000 flow, m_mu15 |
| 8.11 | suCells | 49 |  | 8.11 | a08_apply_rule.csv, rows with a solved equal-pumping-power result; all agree with the rule |
| 8.11 | suPub | 26 |  | 8.11 | a10_published_fluids.csv, measured fluids |
| 8.11 | suPubYes | 10 |  | 8.11 | a10_published_fluids.csv, favourable at both ends of the flow range |
| 8.11 | suPubNo | 15 |  | not printed | a10_published_fluids.csv, unfavourable at both ends |
| 8.11 | suBandLo | 1.2 |  | 8.11 | a09_band_avg.csv, min U_Nu_avg |
| 8.11 | suBandHi | 2.9 | % | 8.11 | a09_band_avg.csv, max U_Nu_avg |
| 8.11 | suSixLo | 0.3 |  | 8.11 | a09_signal_to_band.csv, TiO2 0.6 %, both sets, min SN_h_wide |
| 8.11 | suSixHi | 0.9 |  | 8.11 | a09_signal_to_band.csv, TiO2 0.6 %, both sets, max SN_h_narrow |
| 8.11 | suTwo | +3.6 |  | not printed | a09_signal_to_band.csv, TiO2 2 %, Set B dispersed, dh |
| 8.11 | suTwoLo | 1.2 |  | not printed | a09_signal_to_band.csv, TiO2 2 %, Set B dispersed, SN_h_wide |
| 8.11 | suTwoHi | 3.0 |  | not printed | a09_signal_to_band.csv, TiO2 2 %, Set B dispersed, SN_h_narrow |
| 8.9 | nvTiAFa | +3.54 |  | 8.9 | v2_t0_estimates.csv: TiO2 2 %, set A, water_Re 400, dh_rule (estimate) |
| 8.9 | nvTiAFb | +3.38 |  | not printed | v2_t0_estimates.csv: TiO2 2 %, set A, water_Re 800, dh_rule (estimate) |
| 8.9 | nvTiAFc | +3.23 |  | not printed | v2_t0_estimates.csv: TiO2 2 %, set A, water_Re 1200, dh_rule (estimate) |
| 8.9 | nvTiAFd | +3.11 |  | not printed | v2_t0_estimates.csv: TiO2 2 %, set A, water_Re 1600, dh_rule (estimate) |
| 8.9 | nvTiAFe | +3.00 |  | 8.9 | v2_t0_estimates.csv: TiO2 2 %, set A, water_Re 2000, dh_rule (estimate) |
| 8.9 | nvTiAFm | +3.25 | % | 8.9, 8.11 | v2_t0_estimates.csv: TiO2 2 %, set A, mean of dh_rule over the five flows (estimate) |
| 8.9 | nvTiAKr | 1.0275 |  | not printed | v2_t0_estimates.csv: TiO2 2 %, set A, k_r at 295.15 K |
| 8.9 | nvTiARc | 1.0472 |  | not printed | v2_t0_estimates.csv: TiO2 2 %, set A, rhocp_r at 295.15 K |
| 8.9 | nvTiAMu | 1.2508 |  | not printed | v2_t0_estimates.csv: TiO2 2 %, set A, mu_r at 295.15 K |
| 8.9 | nvHybAFa | +2.92 |  | 8.9 | v2_t0_estimates.csv: hybrid 2 %, set A, water_Re 400, dh_rule (estimate) |
| 8.9 | nvHybAFb | +2.72 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set A, water_Re 800, dh_rule (estimate) |
| 8.9 | nvHybAFc | +2.53 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set A, water_Re 1200, dh_rule (estimate) |
| 8.9 | nvHybAFd | +2.39 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set A, water_Re 1600, dh_rule (estimate) |
| 8.9 | nvHybAFe | +2.25 |  | 8.9 | v2_t0_estimates.csv: hybrid 2 %, set A, water_Re 2000, dh_rule (estimate) |
| 8.9 | nvHybAFm | +2.56 |  | 8.9 | v2_t0_estimates.csv: hybrid 2 %, set A, mean of dh_rule over the five flows (estimate) |
| 8.9 | nvHybAKr | 1.0275 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set A, k_r at 295.15 K |
| 8.9 | nvHybARc | 1.0242 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set A, rhocp_r at 295.15 K |
| 8.9 | nvHybAMu | 1.2508 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set A, mu_r at 295.15 K |
| 8.9 | nvHybBFa | +1.64 |  | 8.9 | v2_t0_estimates.csv: hybrid 2 %, set B, water_Re 400, dh_rule (estimate) |
| 8.9 | nvHybBFb | +1.45 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set B, water_Re 800, dh_rule (estimate) |
| 8.9 | nvHybBFc | +1.27 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set B, water_Re 1200, dh_rule (estimate) |
| 8.9 | nvHybBFd | +1.14 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set B, water_Re 1600, dh_rule (estimate) |
| 8.9 | nvHybBFe | +1.02 |  | 8.9 | v2_t0_estimates.csv: hybrid 2 %, set B, water_Re 2000, dh_rule (estimate) |
| 8.9 | nvHybBFm | +1.31 |  | 8.9 | v2_t0_estimates.csv: hybrid 2 %, set B, mean of dh_rule over the five flows (estimate) |
| 8.9 | nvHybBKr | 1.0230 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set B, k_r at 295.15 K |
| 8.9 | nvHybBRc | 0.9906 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set B, rhocp_r at 295.15 K |
| 8.9 | nvHybBMu | 1.1392 |  | not printed | v2_t0_estimates.csv: hybrid 2 %, set B, mu_r at 295.15 K |
| 8.9 | nvAshAFa | +2.28 |  | 8.9 | v2_t0_estimates.csv: palm ash 2 %, set A, water_Re 400, dh_rule (estimate) |
| 8.9 | nvAshAFb | +2.05 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set A, water_Re 800, dh_rule (estimate) |
| 8.9 | nvAshAFc | +1.81 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set A, water_Re 1200, dh_rule (estimate) |
| 8.9 | nvAshAFd | +1.64 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set A, water_Re 1600, dh_rule (estimate) |
| 8.9 | nvAshAFe | +1.48 |  | 8.9 | v2_t0_estimates.csv: palm ash 2 %, set A, water_Re 2000, dh_rule (estimate) |
| 8.9 | nvAshAFm | +1.85 |  | 8.9 | v2_t0_estimates.csv: palm ash 2 %, set A, mean of dh_rule over the five flows (estimate) |
| 8.9 | nvAshAKr | 1.0275 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set A, k_r at 295.15 K |
| 8.9 | nvAshARc | 1.0012 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set A, rhocp_r at 295.15 K |
| 8.9 | nvAshAMu | 1.2508 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set A, mu_r at 295.15 K |
| 8.9 | nvAshBFa | −0.71 |  | 8.9 | v2_t0_estimates.csv: palm ash 2 %, set B, water_Re 400, dh_rule (estimate) |
| 8.9 | nvAshBFb | −0.82 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set B, water_Re 800, dh_rule (estimate) |
| 8.9 | nvAshBFc | −0.93 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set B, water_Re 1200, dh_rule (estimate) |
| 8.9 | nvAshBFd | −1.05 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set B, water_Re 1600, dh_rule (estimate) |
| 8.9 | nvAshBFe | −1.18 |  | 8.9 | v2_t0_estimates.csv: palm ash 2 %, set B, water_Re 2000, dh_rule (estimate) |
| 8.9 | nvAshBFm | −0.94 |  | 8.9 | v2_t0_estimates.csv: palm ash 2 %, set B, mean of dh_rule over the five flows (estimate) |
| 8.9 | nvAshBKr | 0.9965 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set B, k_r at 295.15 K |
| 8.9 | nvAshBRc | 0.9872 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set B, rhocp_r at 295.15 K |
| 8.9 | nvAshBMu | 1.2266 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set B, mu_r at 295.15 K |
| 8.9 | nvTiBFa | +3.99 |  | 8.9 | a08_T.csv: TiO2 2 %, brinkman, water_Re 400, dh_eqV (solved, frozen) |
| 8.9 | nvTiBFb | +3.70 |  | not printed | a08_T.csv: TiO2 2 %, brinkman, water_Re 800, dh_eqV (solved, frozen) |
| 8.9 | nvTiBFc | +3.54 |  | not printed | a08_T.csv: TiO2 2 %, brinkman, water_Re 1200, dh_eqV (solved, frozen) |
| 8.9 | nvTiBFd | +3.45 |  | not printed | a08_T.csv: TiO2 2 %, brinkman, water_Re 1600, dh_eqV (solved, frozen) |
| 8.9 | nvTiBFe | +3.40 |  | 8.9 | a08_T.csv: TiO2 2 %, brinkman, water_Re 2000, dh_eqV (solved, frozen) |
| 8.9 | nvTiBFm | +3.62 | % | 8.9, 8.11 | a08_T.csv: TiO2 2 %, brinkman, mean of dh_eqV over the five flows (solved, frozen) |
| 8.9 | nvErrTwo | 0.16 | percentage point | 8.9 | v2_t0_check.csv: TiO2 2 % set B, max /err_rule/ |
| 8.9 | nvErrSix | 0.04 | percentage point | 8.9 | v2_t0_check.csv: all 0.6 % cells, max /err_rule/ |
| 8.9 | nvErrLin | 0.03 |  | not printed | v2_t0_check.csv: TiO2 2 % set B, max /err_linear/ |
| 8.9 | nvAshBLin | −0.79 |  | not printed | v2_t0_estimates.csv: palm ash 2 %, set B, mean of dh_linear (the straight line through 0.3 and 0.6 %) |
| 8.9 | nvAshKpOne | +0.20 |  | 8.9 | rule with ash k_p 1.0 W/m K, palm ash 2 %, set B, mean of five flows (v2_t0_macros.py) |
| 8.9 | nvAshKpOneHalf | +0.98 | % | 8.9 | rule with ash k_p 1.5 W/m K, palm ash 2 %, set B, mean of five flows (v2_t0_macros.py) |
| 8.9 | nvAshRho | 1886 | kg/m³ | 8.9, 8.10 | F-697: the team's flask measurement, 10 Nov 2026 |
| 8.9 | nvStatus | estimated |  | 8.9, 8.11 | version 1 of PREDICTIONS_ADDENDUM_V2.md: estimates; becomes 'solved' with campaign V5 |
| 8.A | zzMdot | 7.758 |  | not printed | a06_water_curve.csv, Re 800, column mdot (kg/s) x 1000 |
| 8.A | zzH | 285.4 |  | not printed | a06_water_curve.csv, Re 800, column h |
| 8.A | zzNu | 6.58 |  | not printed | a06_water_curve.csv, Re 800, column Nu |
| 8.A | zzQ | 226.1 |  | not printed | a06_water_curve.csv, Re 800, column Q |
