
**Group 1 identity and set-up**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `case_id` | text | unique name of the run; also its folder name | yes | yes | yes |
| `status` | text | PASS, FAIL or ERROR after all gates | yes | yes | yes |
| `block` | text | case family within the campaign | yes | yes | yes |
| `block_name` | text | the family's name in words | yes | yes | yes |
| `set` | text | condition set: alhulaifi (reference study), ours, rig | yes | yes | yes |
| `fluid` | text | fluid label | yes | yes | yes |
| `particle` | text | first particle | yes | yes | yes |
| `phi` | - | volume fraction of the first particle | yes | yes | yes |
| `particle2` | text | second particle (hybrid only) | yes | yes | yes |
| `phi2` | - | volume fraction of the second particle | yes | yes | yes |
| `dp_nm` | nm | particle diameter passed to the property module | yes | yes | yes |
| `shape` | text | shape of the first particle (spheres, bricks) | yes | yes | yes |
| `shape2` | text | shape of the second particle |  | yes | yes |
| `prop_model` | text | property set: as_published, model_A (set A), model_B (set B), generic | yes | yes | yes |
| `mu_model_override` | text | V2 only: Brinkman forced on two ash rows | yes | yes | yes |
| `mu_rule_override` | text | V4 block T: brinkman or kd_agg3 |  |  | yes |
| `cp_rule_override` | text | V3 blocks S1/S2: mass or volume |  | yes | yes |
| `hybrid_blend` | text | how the two parents are mixed: total_phi or own_phi |  | yes | yes |
| `k_ratio` | - | V4 block D: imposed k_nf/k_w |  |  | yes |
| `mu_ratio` | - | V4 block D: imposed mu_nf/mu_w |  |  | yes |
| `rho_ratio` | - | V4 block D: imposed rho_nf/rho_w (always 1) |  |  | yes |
| `cp_ratio` | - | V4 block D: imposed cp_nf/cp_w (always 1) |  |  | yes |
| `basefluid` | text | water properties: variable (tables), frozen, frozen_inlet | yes | yes | yes |
| `Re` | - | nominal tube Reynolds number; on equal-flow rows, the water point whose flow is matched | yes | yes | yes |
| `Re_annulus` | - | annulus Reynolds number (800 on every row) | yes | yes | yes |
| `T_nf_in_K` | K | tube-side inlet temperature | yes | yes | yes |
| `T_hw_in_K` | K | hot-water inlet temperature | yes | yes | yes |
| `mesh` | text | mesh file | yes | yes | yes |
| `bore_m` | m | outer-pipe bore (diameter) | yes | yes | yes |
| `outer_wall` | text | outer-wall boundary: adiabatic, or convective with h and T_inf | yes | yes | yes |
| `flow_basis` | text | fixed_Re, equal_volumetric or equal_mass |  | yes | yes |
| `mdot_override_kg_s` | kg/s | imposed tube-side mass flow on equal-flow rows |  | yes | yes |
| `multiphase` | text | V4 block P flag (empty: block P has no rows) |  |  | yes |
| `stability_iters` | - | iterations requested after convergence |  |  | yes |
| `export_tier` | text | S: field every 10th column; F: full field | yes | yes | yes |
| `prop_status` | text | status of the property inputs (published, PLACEHOLDER, ...) | yes | yes | yes |
| `priority` | - | run order priority in the campaign | yes | yes | yes |
| `notes` | text | free-text note written by the matrix generator | yes | yes | yes |
| `summary_json` | text | relative path of the run's summary.json | yes | yes | yes |
| `v2_twin_case_id` | text | the V2 run of the same fluid at fixed Re |  | yes | yes |
| `v3_twin_case_id` | text | the V3 run this V4 row re-solves |  |  | yes |
| `ref_case_id` | text | the water run this row is compared with |  | yes | yes |
| `ref_source` | text | campaign that holds the reference water run |  | yes | yes |
| `water_case_id` | text | pure water at the same set, Re and base-fluid treatment | yes | yes | yes |

**Group 2 properties and flow used in the final pass**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `shape_m` | - | Hamilton-Crosser shape factor | yes | yes | yes |
| `psi` | - | sphericity | yes | yes | yes |
| `k_model` | text | conductivity rule used | yes | yes | yes |
| `mu_model` | text | viscosity rule used | yes | yes | yes |
| `cp_rule` | text | specific-heat rule used | yes | yes | yes |
| `rho_nf` | kg/m3 | density at the solved bulk temperature | yes | yes | yes |
| `cp_nf` | J/kg.K | specific heat at the solved bulk temperature | yes | yes | yes |
| `k_nf` | W/m.K | conductivity at the solved bulk temperature | yes | yes | yes |
| `mu_nf` | Pa.s | viscosity at the solved bulk temperature | yes | yes | yes |
| `k_source` | text | constant, or table read at the solved bulk | yes | yes | yes |
| `mdot_nf` | kg/s | tube-side mass flow | yes | yes | yes |
| `mdot_hw` | kg/s | hot-water mass flow | yes | yes | yes |
| `V_mean_m_s` | m/s | mean tube velocity | yes | yes | yes |
| `Pr` | - | Prandtl number at the solved bulk | yes | yes | yes |
| `Gz` | - | Re.Pr.D/L with the nominal Re (the group of the reference study's Eq. 19) | yes | yes | yes |
| `Re_m_Pr_n` | - | Re^0.6681.Pr^0.3 | yes | yes | yes |
| `Re_check` | - | 4.mdot/(pi.D.mu) at the final-pass properties | yes | yes | yes |
| `Re_actual` | - | the run's own Reynolds number (differs from Re on equal-flow rows) |  | yes | yes |

**Group 3 solver output**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `T_nf_out_K` | K | tube-side outlet temperature (mass-weighted) | yes | yes | yes |
| `T_bulk_nf_K` | K | (T_in + T_out)/2, tube side | yes | yes | yes |
| `T_wall_i_K` | K | area-mean inner-wall temperature | yes | yes | yes |
| `dT_wall_bulk_K` | K | T_wall_i - T_bulk_nf | yes | yes | yes |
| `dT_lm_K` | K | log-mean of the inlet and outlet wall-to-bulk differences | yes | yes | yes |
| `T_hw_out_K` | K | hot-water outlet temperature | yes | yes | yes |
| `T_bulk_hw_K` | K | (T_in + T_out)/2, annulus | yes | yes | yes |
| `T_wall_o_K` | K | area-mean outer surface temperature of the copper tube | yes | yes | yes |
| `T_pvc_K` | K | area-mean temperature of the outer pipe's inner surface | yes | yes | yes |
| `Q_W` | W | heat received by the tube-side fluid through the inner wall | yes | yes | yes |
| `Q_pvc_W` | W | heat lost through the outer wall (0 if adiabatic) | yes | yes | yes |

**Group 4 heat-transfer coefficients (three definitions)**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `h_W_m2K` | W/m2.K | bulk-mean: Q/(A_i (T_wall - T_b)); the primary definition | yes | yes | yes |
| `Nu` | - | h D_i / k_nf, bulk-mean | yes | yes | yes |
| `h_ref_inlet_W_m2K` | W/m2.K | inlet-referenced: Q/(A_i (T_wall - T_in)) | yes | yes | yes |
| `Nu_ref_inlet` | - | inlet-referenced Nusselt number | yes | yes | yes |
| `h_lmtd_W_m2K` | W/m2.K | log-mean: Q/(A_i dT_lm) | yes | yes | yes |
| `Nu_lmtd` | - | log-mean Nusselt number | yes | yes | yes |

**Group 5 hydraulics and exchanger**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `h_o_W_m2K` | W/m2.K | annulus-side coefficient on the tube's outer surface | yes | yes | yes |
| `Nu_o` | - | annulus-side Nusselt number | yes | yes | yes |
| `dP_Pa` | Pa | tube-side pressure drop, inlet to outlet | yes | yes | yes |
| `dP_HP_Pa` | Pa | Hagen-Poiseuille pressure drop at the same flow | yes | yes | yes |
| `dP_over_HP` | - | dP_Pa / dP_HP_Pa | yes | yes | yes |
| `f` | - | Darcy friction factor over the whole tube, entrance included | yes | yes | yes |
| `fRe` | - | f.Re over the whole tube, entrance included (not the developed-flow value) | yes | yes | yes |
| `pump_W` | W | pumping power, dP times volumetric flow | yes | yes | yes |
| `dP_hw_Pa` | Pa | annulus pressure drop | yes | yes | yes |
| `LMTD_K` | K | counter-flow log-mean temperature difference of the exchanger | yes | yes | yes |
| `U_i_W_m2K` | W/m2.K | overall coefficient on the inner area | yes | yes | yes |
| `effectiveness` | - | exchanger effectiveness | yes | yes | yes |
| `NTU` | - | number of transfer units | yes | yes | yes |
| `C_r` | - | capacity-rate ratio | yes | yes | yes |

**Group 6 quality**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `hard_fail` | text | list of failed hard gates (empty on every row) | yes | yes | yes |
| `soft_fail` | text | list of soft flags | yes | yes | yes |
| `passes` | - | number of solver passes | yes | yes | yes |
| `last_shift_K` | K | change of the solved bulk temperature between the last two passes | yes | yes | yes |
| `iter_converged_last` | - | iteration at which the last pass met the residual target | yes | yes | yes |
| `iter_total` | - | iterations over all passes | yes | yes | yes |
| `wall_clock_total_s` | s | solver time over all passes | yes | yes | yes |
| `energy_imbalance_pct` | % | wall heat against mdot.cp.dT, tube side | yes | yes | yes |
| `energy_imbalance_hw_pct` | % | the same on the annulus side | yes | yes | yes |
| `T_out_drift_100it_K` | K | range of the outlet temperature over the last 100 iterations (gate G05) | yes | yes | yes |
| `T_wall_drift_100it_K` | K | range of the inner-wall temperature over the last 100 iterations (gate G21, V4) |  |  | yes |
| `G21_hard` | bool | whether G21 is a hard gate on this row |  |  | yes |
| `stability_iters_ran` | - | stability iterations actually run |  |  | yes |
| `iter_cap_ran` | - | iteration cap in force |  |  | yes |
| `mixture_reported` | text | V4 block P field (empty) |  |  | yes |
| `vof_min` | - | V4 block P field (empty) |  |  | yes |
| `vof_max` | - | V4 block P field (empty) |  |  | yes |
| `vof_max_dev_rel` | - | V4 block P field (empty) |  |  | yes |
| `slip_max_m_s` | m/s | V4 block P field (empty) |  |  | yes |
| `pwl_worst_err` | - | worst fractional error of the property tables in the cells (gate G18) | yes | yes | yes |
| `delta_T_exit_m` | m | thermal boundary-layer thickness at the tube exit | yes | yes | yes |
| `Q_axial_copper_max_W` | W | largest heat flow along the copper wall | yes | yes | yes |
| `field_stride` | - | axial stride of field.csv (10 or 1) | yes | yes | yes |
| `fluent` | text | Fluent version string (parsed in V4 only) | yes | yes | yes |
| `run_case_sha` | text | hash of the run script | yes | yes | yes |

**Group 7 comparisons written by the campaign**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `Nu_hausen` | - | Hausen correlation at the run's Re and Pr | yes | yes | yes |
| `Nu_sieder_tate` | - | Sieder-Tate correlation (reference study's Eq. 19) | yes | yes | yes |
| `Nu_shah` | - | Shah correlation | yes | yes | yes |
| `lmtd_vs_hausen_pct` | % | log-mean Nu against Hausen | yes | yes | yes |
| `lmtd_vs_sieder_tate_pct` | % | log-mean Nu against Sieder-Tate | yes | yes | yes |
| `lmtd_vs_shah_pct` | % | log-mean Nu against Shah | yes | yes | yes |
| `Nu_ratio` | - | Nu / Nu of water_case_id (same Re) | yes | yes | yes |
| `h_ratio` | - | h / h of water_case_id (same Re) | yes | yes | yes |
| `dP_ratio` | - | dP / dP of water_case_id | yes | yes | yes |
| `pump_ratio` | - | pumping power / that of water_case_id | yes | yes | yes |
| `dNu_pct` | % | 100 (Nu_ratio - 1) | yes | yes | yes |
| `dh_pct` | % | 100 (h_ratio - 1) | yes | yes | yes |
| `ddP_pct` | % | 100 (dP_ratio - 1) | yes | yes | yes |

**Group 8 ratios to the reference water run (V3, V4)**

| Column | Unit | Meaning | V2 | V3 | V4 |
|---|---|---|---|---|---|
| `ref_h` | W/m2.K | h of ref_case_id |  | yes | yes |
| `ref_ratio_h` | - | the run's h divided by ref_h |  | yes | yes |
| `ref_Nu` | - | Nu of ref_case_id |  | yes | yes |
| `ref_ratio_Nu` | - | the run's Nu divided by ref_Nu |  | yes | yes |
| `ref_h_ref_inlet` | W/m2.K | h_ref_inlet of ref_case_id |  | yes | yes |
| `ref_ratio_h_ref_inlet` | - | the run's h_ref_inlet divided by ref_h_ref_inlet |  | yes | yes |
| `ref_Nu_ref_inlet` | - | Nu_ref_inlet of ref_case_id |  | yes | yes |
| `ref_ratio_Nu_ref_inlet` | - | the run's Nu_ref_inlet divided by ref_Nu_ref_inlet |  | yes | yes |
| `ref_h_lmtd` | W/m2.K | h_lmtd of ref_case_id |  | yes | yes |
| `ref_ratio_h_lmtd` | - | the run's h_lmtd divided by ref_h_lmtd |  | yes | yes |
| `ref_Nu_lmtd` | - | Nu_lmtd of ref_case_id |  | yes | yes |
| `ref_ratio_Nu_lmtd` | - | the run's Nu_lmtd divided by ref_Nu_lmtd |  | yes | yes |
| `ref_Q` | W | Q of ref_case_id |  | yes | yes |
| `ref_ratio_Q` | - | the run's Q divided by ref_Q |  | yes | yes |
| `ref_dP` | Pa | dP of ref_case_id |  | yes | yes |
| `ref_ratio_dP` | - | the run's dP divided by ref_dP |  | yes | yes |
| `ref_pump` | W | pump of ref_case_id |  | yes | yes |
| `ref_ratio_pump` | - | the run's pump divided by ref_pump |  | yes | yes |
| `ref_T_wall` | K | T_wall of ref_case_id |  | yes | yes |
| `ref_ratio_T_wall` | - | the run's T_wall divided by ref_T_wall |  | yes | yes |
| `ref_mdot` | kg/s | mdot of ref_case_id |  | yes | yes |
| `ref_ratio_mdot` | - | the run's mdot divided by ref_mdot |  | yes | yes |
| `ref_status` | text | status of ref_case_id |  | yes | yes |
