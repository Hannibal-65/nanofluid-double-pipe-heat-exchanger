# Predictions for the rig

**What this is:** what the numerical model says the rig should read, fixed before the first nanofluid run.
**For:** the Chapter 9, Chapter 4 and Chapter 3 agents, and the team at the rig.
**Written by:** CH08 agent · **Date:** 30 October 2026 · **Status:** FROZEN (decision D-317)
**→ feeds** Chapter 9 (the comparison), Chapter 4 (§4.2, §4.7), Chapter 3 (§3.13). It is the hand-off of Section 8.9.

**The freeze.** The tables of this file were fixed on 30 October 2026. The SHA-256 of the file is recorded in `LOGS/DECISIONS.md`, D-317. The file is not edited afterwards. Anything learned later goes beside it (Section 7). The rig had run once with water, and a leak was being repaired, when this was written (D-314, 27 October). No reading from that run is on disk, and none entered these tables.

Every number is a prediction of the model, and none is a measurement. Every h and Nu is on the bulk-mean definition unless a row says otherwise. Every change is against water at the same volumetric flow, the basis the rig sets. Set B is a robustness check beside set A. Numbers come from `analysis/scripts/h01_handoffs.py`, which reads the result files and stops if they differ from the finished chapter.

## 1. The prediction

At 0.3 and 0.6 % the model predicts changes in h too small for the rig to resolve, so the expected result of those sessions is "no resolvable change". The largest mean of five flows is +1.08 % (TiO₂ at 0.6 %, set B), and the largest at one flow is +1.18 %. TiO₂ at 2 %, a planned extension, is predicted at +3.4 to +3.6 % under set B and is the case the rig is expected to resolve. Table P-1 gives each fluid against the band of 1.2 to 2.9 %.

**Table P-1. Predicted change in h at equal volumetric flow, mean of the five flows, per cent.** The last two columns set it against the band of Table P-6. A value below 1 cannot be told from no change. The ratios are formed before rounding.

| Fluid | Set A | Set B | Change over band | Reading |
|---|---:|---:|---:|---|
| TiO₂ 0.6 % | +0.97 | +1.08 | 0.33 to 0.89 | inside the band |
| Palm ash 0.6 % | +0.60 | −0.23 | 0.08 to 0.50 | inside the band |
| Hybrid 0.3 + 0.3 % | +0.78 | +0.42 | 0.15 to 0.65 | inside the band |
| TiO₂ 0.3 % | +0.48 | +0.54 | 0.17 to 0.45 | inside the band |
| Palm ash 0.3 % | +0.30 | −0.11 | 0.04 to 0.25 | inside the band |
| TiO₂ 1 %, planned extension | not solved | +1.80 dispersed, +1.71 clumped | 0.59 to 1.50 | inside at the wide end, clear at the narrow end |
| TiO₂ 2 %, planned extension | not solved | +3.62 dispersed, +3.43 clumped | 1.19 to 3.01 | clear of the whole band |

The rig also tests the model on water alone. With hot water in at 55 °C and cold water in at 22 °C, the model puts the cold outlet at 34.64 °C at the lowest flow and 25.07 °C at the highest, the duty at 193 to 260 W, and the copper at the wall thermocouple at 39 to 32 °C (Table P-2). Our runs have no gravity term. If natural convection mixes the hot water in the annulus, an estimate puts the wall thermocouple at 50 to 46 °C instead (Table P-3), so the first water readings show which case the rig is in.

## 2. Water

**Table P-2. Water on the rig's conditions.** Hot water in at 55 °C at an annulus Reynolds number of 800, cold water in at 22 °C, 78 mm outer pipe, 40 mm foam, room at 25 °C. Runs `B4_rig_water_p000_mB_Re400` to `Re2000`. The flow is named after water: the Re-800 flow is the volumetric flow at which water has Re = 800 in the tube.

| Reading | Re-400 flow | Re-800 | Re-1200 | Re-1600 | Re-2000 |
|---|---:|---:|---:|---:|---:|
| Cold flow at 22 °C, L/min | 0.219 | 0.466 | 0.715 | 0.965 | 1.216 |
| Same, mL in a 60 s timed sample | 219 | 466 | 715 | 965 | 1216 |
| Cold flow, g/s | 3.65 | 7.76 | 11.91 | 16.08 | 20.26 |
| Hot flow at 55 °C, L/min | 1.82 | 1.83 | 1.83 | 1.83 | 1.83 |
| Cold outlet (TC-4, mixed), °C | 34.64 | 28.97 | 26.86 | 25.75 | 25.07 |
| TC-4 if it sees the unmixed centreline (a fault), °C | 27.54 | 22.78 | 22.13 | 22.03 | 22.01 |
| Cold-stream rise, K | 12.64 | 6.97 | 4.86 | 3.75 | 3.07 |
| Hot outlet (TC-2), °C | 53.33 | 53.07 | 52.95 | 52.87 | 52.81 |
| Hot-stream drop, K | 1.67 | 1.93 | 2.05 | 2.13 | 2.19 |
| Copper at x = 0.90 m (wall thermocouple), °C | 39.16 | 35.71 | 34.02 | 32.94 | 32.15 |
| Heat to the cold water, W | 192.9 | 226.1 | 242.2 | 252.4 | 259.8 |
| Heat lost through the foam, W | 16.4 | 16.4 | 16.4 | 16.4 | 16.4 |
| h from the wall thermocouple, W/m²K | 225.0 | 279.6 | 319.1 | 352.1 | 381.2 |
| Nu from the wall thermocouple | 5.15 | 6.45 | 7.38 | 8.16 | 8.84 |
| h, mean over the wall, W/m²K | 232.7 | 285.4 | 324.2 | 356.6 | 385.1 |
| Nu, mean over the wall | 5.33 | 6.58 | 7.50 | 8.26 | 8.93 |
| Tube pressure drop, Pa | 5.5 | 13.3 | 22.2 | 32.1 | 42.9 |

Compare the rig with the three rows marked "wall thermocouple". The rig reads one point at x = 0.90 m, measured from the cold inlet, on the outer surface of the copper. The two rows marked "mean over the wall" are the coefficient of Chapter 8. The temperatures and the heat duty assume a mixed cold outlet: the model's outlet temperature is a mass-weighted mean, and laminar flow leaves the tube layered. Without the mixer of Table P-11, TC-4 reads near the row marked "unmixed centreline", which is a fault of the probe and not a result.

**Table P-3. If the annulus mixes itself by natural convection: an estimate from a one-dimensional model, not a CFD result.**

|  | Re-400 flow | Re-800 | Re-1200 | Re-1600 | Re-2000 |
|---|---:|---:|---:|---:|---:|
| Copper at 0.90 m, model without gravity, °C | 39.2 | 35.7 | 34.0 | 32.9 | 32.1 |
| Copper at 0.90 m, self-mixing estimate, °C | 50.2 | 48.6 | 47.6 | 46.9 | 46.3 |
| Heat duty against the model without gravity | 1.48 | 1.72 | 1.87 | 1.99 | 2.08 |
| Cold-stream rise, estimate, K | 18.8 | 12.0 | 9.1 | 7.5 | 6.4 |
| Hot-stream drop, derived from the duty above and the 16.4 W loss, K | 2.41 | 3.23 | 3.74 | 4.11 | 4.41 |
| Nu from the wall thermocouple, against the model | 0.864 | 0.867 | 0.867 | 0.867 | 0.866 |

The two cases lie 11 to 14 K apart at the wall thermocouple, against about 0.2 K for a calibrated thermocouple. The tube-side Nu changes by only about 13 % while the duty changes by 1.48 to 2.08 times, because the tube-side flow is the same in both. Both fluids see the same annulus, so the effect should largely cancel in a ratio to water; what remains was not computed.

**The flows.** The model's flows, Table P-2, are those of `DO_THIS_NOW.md` and D-157. The files in `LAB/`, among them `00_EXPECTED_VALUES.md` and `03_RUN_SHEETS.md`, and the printed Handbook still print the older ladder of 0.229, 0.480, 0.732, 0.984 and 1.236 L/min, which is 1.6 to 4.5 % higher. If the rig runs that ladder, read water from Table P-4. The predicted changes of Table P-5 move by at most 0.005 point on it at 0.3 and 0.6 %, and 0.02 point at TiO₂ 1 and 2 %, so their columns stay as they are. In every case water and the nanofluid run at the same measured flow.

**Table P-4. Water at the older ladder, interpolated between the five solved flows of Table P-2.** Taking out the Re-800 flow and predicting it from the other four misses by 0.12 K at the outlet, 0.04 K at the wall and 0.2 W/m²K in h. † lies 1.6 % above the highest solved flow and is extrapolated.

| At the flow in L/min | 0.229 | 0.480 | 0.732 | 0.984 | 1.236† |
|---|---:|---:|---:|---:|---:|
| Cold outlet (TC-4, mixed), °C | 34.24 | 28.80 | 26.77 | 25.69 | 25.02 |
| Copper at x = 0.90 m, °C | 38.94 | 35.58 | 33.94 | 32.87 | 32.10 |
| Heat to the cold water, W | 195.0 | 227.3 | 243.0 | 253.0 | 260.3 |
| h from the wall thermocouple, W/m²K | 227.7 | 282.2 | 321.5 | 354.4 | 383.3 |
| Nu from the wall thermocouple | 5.21 | 6.51 | 7.44 | 8.21 | 8.89 |

## 3. The change in h at each flow

**Table P-5. Predicted change in h against water at equal volumetric flow, per cent.** Unmarked cells are solved runs. \* is read at water's flow from the same fluid's runs at the same Re, by a shape-preserving cubic in ln h against ln ṁ. \*\* lies outside that fluid's solved range and is the 0.6 % cell multiplied by the ratio of the 0.3 % change to the 0.6 % change at a neighbouring flow (0.47 to 0.50). Means are formed before rounding. Of the 50 cells at 0.3 and 0.6 %, 18 are solved, 27 interpolated and 5 scaled. Interpolation was tested against held-out runs and misses by at most 0.006 point inside the range (A07). The TiO₂ rows at 1 and 2 % are all solved, under set B with two viscosities.

| Fluid | Set | Re-400 flow | Re-800 | Re-1200 | Re-1600 | Re-2000 | Mean of five |
|---|---|---:|---:|---:|---:|---:|---:|
| TiO₂ 0.6 % | A | +1.05 | +1.00\* | +0.96 | +0.93\* | +0.89 | +0.97 |
|  | B | +1.18 | +1.10\* | +1.05 | +1.03\* | +1.01 | +1.08 |
| Palm ash 0.6 % | A | +0.73 | +0.66\* | +0.59 | +0.53\* | +0.49 | +0.60 |
|  | B | −0.20 | −0.21\* | −0.23 | −0.24\* | −0.26 | −0.23 |
| Hybrid 0.3 + 0.3 % | A | +0.89 | +0.83\* | +0.77 | +0.73\* | +0.69 | +0.78 |
|  | B | +0.49 | +0.45\* | +0.41 | +0.39\* | +0.38 | +0.42 |
| TiO₂ 0.3 % | A | +0.52\*\* | +0.50\* | +0.48\* | +0.46\* | +0.44\* | +0.48 |
|  | B | +0.59\* | +0.55\* | +0.53\* | +0.51\*\* | +0.50\*\* | +0.54 |
| Palm ash 0.3 % | A | +0.36\*\* | +0.33\* | +0.30\* | +0.26\* | +0.24\* | +0.30 |
|  | B | −0.09\*\* | −0.10\* | −0.11\* | −0.11\* | −0.12\* | −0.11 |
| TiO₂ 1 %, planned extension | B, dispersed | +1.98 | +1.84 | +1.76 | +1.72 | +1.69 | +1.80 |
|  | B, clumped | +1.96 | +1.78 | +1.67 | +1.59 | +1.53 | +1.71 |
| TiO₂ 2 %, planned extension | B, dispersed | +3.99 | +3.70 | +3.54 | +3.45 | +3.40 | +3.62 |
|  | B, clumped | +3.94 | +3.59 | +3.36 | +3.20 | +3.08 | +3.43 |

The hybrid is 0.3 % TiO₂ and 0.3 % palm ash. In the model it equals the mean of its two parents within 0.004 point. The ash is micron-scale, and the rig's suspension is called a nanofluid only with that qualification. Neither property set uses the particle diameter, so the size of the ash does not enter these numbers; settling, which the model leaves out, depends on it strongly (Table P-10).

The sign for palm ash under set B depends on a placeholder. The particle conductivity is 0.5 W/m·K, and no run varies it. From the conductivity exponent 0.757 of Section 8.5 at the Re-1200 flow, as an estimate and not a solved result, 0.3 W/m·K gives a conductivity ratio of 0.9965 and moves the change in h by −0.18 point, and 2.0 W/m·K gives 1.0086 and +0.73 point. The set B mean of −0.23 % then lies between −0.41 and +0.50 %.

## 4. What the rig can resolve

**Table P-6. The 95 % band on the measured ratio of h to water's, per cent.** Three blocks of nanofluid and three of water. The scatter s of the temperature differences between blocks has not been measured, so 0.05 K and 0.15 K bracket it.

| Annulus | Scatter s, K | Per flow, with the conductivity term, % | Mean of five, measurement alone, % | Mean of five, with the conductivity term, % |
|---|---:|---:|---:|---:|
| Self-mixing annulus (estimate) | 0.05 | 1.86 to 2.16 | 0.83 | 1.20 |
| Model without gravity | 0.05 | 1.99 to 3.36 | 1.21 | 1.50 |
| Self-mixing annulus (estimate) | 0.15 | 2.47 to 4.33 | 1.50 | 1.74 |
| Model without gravity | 0.15 | 3.27 to 8.56 | 2.75 | 2.90 |

The report states the band as 1.2 to 2.9 %: the mean of five flows, with the conductivity term. That term, 0.78 to 1.00 %, is the uncertainty in k_nf/k_w and belongs to a comparison of the measured ratio with a prediction. The measurement of the ratio alone has 0.83 to 2.75 %, and which of the two Chapter 4 prints for the measurement is Chapter 4's choice (correction C-1 of A09). At one flow the band is 1.86 to 8.56 %, so a single flow says little. The random term uses a coverage factor t = 2, which assumes that the scatter is pooled over all the conditions (`ANALYSIS/02_UNCERTAINTY_ON_THE_RATIO.md`). If only one session's blocks were used, with 4 degrees of freedom and t = 2.78, the wide end becomes 3.85 % and clumped TiO₂ at 2 % reaches 0.89 of the band. Chapter 9 replaces this range with one value when s has been measured.

For TiO₂ at 0.6 %, the predicted change is 0.3 to 0.9 of the band over the two property sets (0.4 to 0.9 under set B alone, the figure in `PROJECT_FACTS.md`). For TiO₂ at 2 % under set B it is 1.2 to 3.0 times the band.

## 5. What each sensor should show

**Table P-7. Shift of each reading against water at the same volumetric flow, range over the solved flows, millikelvin.** Annex A gives every solved row.

| Fluid and set | Cold outlet (TC-4), mK | Wall thermocouple, mK | Hot outlet (TC-2), mK |
|---|---:|---:|---:|
| TiO₂ 0.6 %, A | −110 to −36 | −113 to −74 | −9 to −5 |
| TiO₂ 0.6 %, B | +13 to +64 | −66 to −60 | −5 to −5 |
| Palm ash 0.6 %, A | −4 to +3 | −53 to −36 | −4 to −2 |
| Palm ash 0.6 %, B | +9 to +29 | +20 to +23 | +1 to +2 |
| Hybrid, A | −54 to −19 | −83 to −53 | −6 to −4 |
| Hybrid, B | +11 to +46 | −23 to −19 | −2 to −2 |
| TiO₂ 1 %, B (both viscosities) | +20 to +106 | −111 to −93 | −9 to −7 |
| TiO₂ 2 %, B (both viscosities) | +40 to +212 | −220 to −186 | −17 to −14 |

A calibrated thermocouple is good to about 0.2 K, so none of these can be read off one channel on one day. That is why the experiment works in ratios, brackets each nanofluid session with water, and averages over the flows. TC-4 moves in opposite directions under the two sets for TiO₂ at 0.6 % (−110 to −36 mK under set A, +13 to +64 mK under set B), although the two predict nearly the same h, because the heat capacity of the stream differs between them.

**Table P-8. The properties assumed at 22 °C, from the campaign's property module.** A ratio is to water at 22 °C (999.64 kg/m³). The μ/ρ column is the ratio of kinematic viscosities, which the efflux time through a capillary follows (D-052: t_nf/t_w = μ_r/ρ_r). The density column gives the check on a weighed timed sample.

| Fluid | Set | k ratio | μ ratio | ρ ratio | c_p ratio | ρc_p ratio | μ/ρ ratio (efflux time) | Density, g/mL |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| TiO₂ 0.3 % | A | 1.0041 | 1.0344 | 1.0098 | 0.9975 | 1.0072 | 1.0244 | 1.0094 |
|  | B | 1.0073 | 1.0075 | 1.0098 | 0.9894 | 0.9991 | 0.9978 | 1.0094 |
| TiO₂ 0.6 % | A | 1.0082 | 1.0699 | 1.0195 | 0.9950 | 1.0144 | 1.0495 | 1.0191 |
|  | B | 1.0147 | 1.0152 | 1.0195 | 0.9791 | 0.9982 | 0.9957 | 1.0191 |
| Palm ash 0.3 % | A | 1.0041 | 1.0344 | 1.0036 | 0.9976 | 1.0012 | 1.0307 | 1.0032 |
|  | B | 0.9995 | 1.0099 | 1.0036 | 0.9947 | 0.9983 | 1.0063 | 1.0032 |
| Palm ash 0.6 % | A | 1.0082 | 1.0699 | 1.0072 | 0.9951 | 1.0023 | 1.0623 | 1.0068 |
|  | B | 0.9989 | 1.0284 | 1.0072 | 0.9894 | 0.9965 | 1.0210 | 1.0068 |
| Hybrid 0.3 + 0.3 % | A | 1.0082 | 1.0699 | 1.0134 | 0.9951 | 1.0084 | 1.0558 | 1.0130 |
|  | B | 1.0068 | 1.0218 | 1.0134 | 0.9842 | 0.9973 | 1.0083 | 1.0130 |
| TiO₂ 1 % | B, dispersed | 1.0246 | 1.0254 | 1.0325 | 0.9656 | 0.9970 | 0.9932 | 1.0321 |
|  | B, clumped | 1.0246 | 1.0800 | 1.0325 | 0.9656 | 0.9970 | 1.0459 | 1.0321 |
| TiO₂ 2 % | B, dispersed | 1.0495 | 1.0518 | 1.0650 | 0.9333 | 0.9940 | 0.9876 | 1.0646 |
|  | B, clumped | 1.0495 | 1.1711 | 1.0650 | 0.9333 | 0.9940 | 1.0996 | 1.0646 |

Heat transfer and pressure drop cannot separate the two property sets on this rig. The efflux time can: for TiO₂ at 0.6 % it is predicted at 1.049 of water's under set A and 0.996 under set B, and an earlier estimate put the signal of efflux timing at 2.0 to 4.5 times its noise for all three fluids (F-294). This is the one measurement at 0.6 % that is expected to show which set's viscosity the suspension is closer to.

## 6. The rules of the comparison, fixed in advance

The basis is equal measured volumetric flow, set by timed collection, with water and the nanofluid at the same flow within a session. The heat rate is the cold-side one, Q = V̇ (ρc_p) ΔT_c, with ρc_p mixed by volume, which is the same as c_p mixed by mass (F-270). On ρ_nf and a c_p mixed by volume, h comes out 1.6 % higher for TiO₂ at 0.6 %, 0.6 % for palm ash and 1.1 % for the hybrid. That is as large as the signal or larger, so this one reduction is fixed in advance, and the measured h is compared with the predictions of both sets on it. The c_p rule of the reference study stays an open question (Section 8.4).

The wall temperature comes from the thermocouple at x = 0.90 m. In a ratio to water, h from that one point agrees with h from the mean over the wall within 0.055 point for the 0.6 % fluids and within 0.093 point for TiO₂ at 2 %, so the mean-over-the-wall changes of Table P-5 can be compared with the rig's ratio directly.

The headline is the mean of the five flows, because the band is computed for that mean. The change at each flow is reported beside it. D-192 proposed the mean of the Re-800 to Re-1600 flows; it is not used as a headline, and anyone can form it from Table P-5.

**Table P-9. What each outcome will mean, written before the data.** U is the band Chapter 9 states for the mean of five flows, with the conductivity term.

| What Chapter 9 finds | What it means |
|---|---|
| The measured mean lies within U of the prediction under set A or set B | The single-phase model with effective properties is consistent with the rig. At 0.3 and 0.6 % this includes a change that cannot be told from zero, which is the predicted outcome and not a failed experiment |
| It lies above the larger of the two predictions by more than U | Effective properties alone do not describe the suspension. Chapter 2 and Section 8.10 list published gains of that kind and what each study measured |
| It lies below the smaller of the two by more than U | Something the model leaves out costs heat transfer. First candidates: settling or deposits (ash), and a viscosity above both sets, which the efflux time shows |
| TiO₂ at 2 %, if run: within U of +3.4 to +3.6 % (set B) | The rig measures the size of change the model predicts under set B |
| The wall thermocouple on water reads near Table P-2, or near Table P-3 | Which annulus case the rig is in. It sets which end of the band applies, and which water row the absolute comparison uses |

Chapter 9 judges each outcome on the rig's readings and quotes published results beside them.

## 7. What the prediction rests on, and how it is updated

**Table P-10. The inputs, and what replaces each.**

| Input | Value in the prediction | Status | Replaced by |
|---|---|---|---|
| Outer-pipe bore | 78 mm | nominal | calipers at assembly: `TBD` mm |
| Hot inlet, cold inlet | 55 °C, 22 °C | planned | the measured values of each run: `TBD` °C |
| Hot flow | 1.83 L/min (annulus Re 800) | planned | timed collection: `TBD` L/min |
| Loss through the foam | 16.4 W (40 mm foam, deviation D-02; 1.2575 W/m²K to a room at 25 °C) | computed | the measured energy balance: `TBD` W |
| TiO₂ particle | 4250 kg/m³, 8.4 W/m·K, 686 J/kg·K, spheres, 40 nm | textbook values, unverified | the supplier's certificate. A conductivity 10 % higher moves the change in h at 0.6 % by 0.020 point under set B |
| Palm-ash particle | 2200 kg/m³, 0.5 W/m·K, 795 J/kg·K, angular (shape factor 3.7) | placeholder | density by the team's displacement test: `TBD` kg/m³. Conductivity if measured (Section 3) |
| Viscosity of each suspension | Table P-8 | model | efflux time of every batch: `TBD` |
| Annulus | no gravity | assumption | the first water readings (Table P-3) |
| Single phase, no settling | no slip between particle and water | assumption | ash solids sampling in each run. A 5 to 8 µm ash particle falls 9 to 24 % of the bore in one pass at the lowest flow (A11), and more at a larger cut |

The frozen tables are never edited. When the measured inputs are known, one more batch of runs is solved at the as-measured conditions (D-192) and reported beside this file. The reader of Chapter 9 then sees three things: what was predicted beforehand, what the model gives with the measured inputs, and what the rig measured.

**Table P-11. What the prediction asks of the rig (from A09 and `DO_THIS_NOW.md`).**

| Requirement | Grade | Fallback | What the fallback costs |
|---|---|---|---|
| Mixer before TC-4: a strip of sheet about 10 × 70 mm, twisted | MUST | a loosely rolled stainless pot scourer, about SAR 10 | it can trap ash, so rinse and inspect it after each ash session |
| Wall thermocouple on the copper at x = 0.90 m, on the side of the tube | MUST | infer the wall from the hot side | h then varies only through the measured Q: the signal over the band falls to about one third |
| Flow by timed collection at water's volumetric flow | MUST | rotameter float with the density correction | 0.25 to 0.5 point on the ratio if the correction is left out |
| Efflux time of every batch, through a capillary so that viscosity governs the discharge (D-052) | MUST | single timings in place of three | no repeat to show the scatter; with no timing at all, the result at equal pumping power stays a range between the two sets |
| Three blocks of nanofluid bracketed by water | MUST | two blocks | the random term of the band rises by √(3/2) |
| One session at TiO₂ 2 % | SHOULD | TiO₂ at 1 %, or stay at 0.6 % and report "not resolved" | at 1 % the signal is 0.6 to 1.5 of the band, against 1.2 to 3.0 at 2 % |
| Weigh each timed sample | SHOULD | volume only | the density of the batch is no longer tested |
| Ten repeated water blocks at one flow, to measure s | NICE | take s from the water blocks that bracket each session | s rests on fewer repeats |

## 8. How sure this is

The water table and the solved changes are verified solutions of the model on its stated inputs (Section 8.2). The largest open point for the absolute readings is the annulus, since our runs have no gravity term. At the lowest flow the tube itself may also feel buoyancy (Gr/Re² about 1 at the Re-400 flow, A11), so a departure seen only at that flow may be buoyancy in the tube. The ash values are placeholders and the TiO₂ values unverified textbook figures. The band rests on a scatter that has not been measured. Table P-10 names the measurement that replaces each input.

## CORRECTIONS

| # | Where | What it says | Correction | Reasoning |
|---|---|---|---|---|
| C-1 | `LAB/00_EXPECTED_VALUES.md`, `LAB/03_RUN_SHEETS.md`, `CONTEXT/TECHNICAL_BASELINE.md` §2 | flows 0.229 to 1.236 L/min, hot side 2.0 L/min, TC-4 of 30.8 °C at Re 400 | for a comparison, use Tables P-2 and P-4. A correct run at 0.219 L/min should read near 34.6 °C, not 30.8 °C | those files date from 20 September and an annulus coefficient of 80 W/m²K assumed by hand (F-534, F-630). `DO_THIS_NOW.md` says it wins (D-157), and `LAB/PRINTED_HANDBOOK_ERRATA.md` and the run sheets v1.1 carry these tables (D-384) |
| C-2 | `PROJECT_FACTS.md` §4, "0.6 % loading 0.4–0.9" | a single range | it is TiO₂ under set B; over the two sets it is 0.3 to 0.9 | Table P-1 |
| C-3 | Section 8.9 of the chapter, table of requirements, "a funnel and a stopwatch" | a funnel | a capillary (D-052) | the ratio μ_r/ρ_r holds only when viscosity governs the discharge; to be changed at the next edit of the chapter |
| C-4 | Section 8.9 of the chapter, "the rig has not yet run" and "fixed as of this chapter" | true on 11 October | the rig has run once with water (D-314), and the date of the freeze is the date of this file | to be changed at the next edit of the chapter; this agent was asked to write only the hand-offs in this session |

## Open questions

1. Which ladder did the water run use, and what did the wall thermocouple read? The answer picks Table P-2 or P-4, and Table P-2 or P-3. Source: the team's run sheet of that run. `TBD`.
2. D-157 and D-195 are still marked PROPOSED, and the supervisor's answer on the comparison basis is not yet recorded (`OPEN_DECISIONS.md` item 2). The rig sets a volumetric flow either way. The other three bases are in Section 8.6.
3. What ash cut did the team produce? The script's placeholder is 12.5 µm, A11 sizes 5 to 8 µm, and the deviation log says 10 to 15 µm. It does not change Table P-5, and it does change the settling.
4. Is the TiO₂ 2 % session on? (`OPEN_DECISIONS.md` item 5.) The prediction stands either way.

## Annex A. Every solved nanofluid row at equal volumetric flow

The rows behind Tables P-5 and P-7, on the rig's conditions, against water at the same flow. "h, wall mean" is the coefficient of Chapter 8; "h, thermocouple" is the rig's one-point reduction. 38 rows. Sources: `a09_sensors.csv`, `a07_duty.csv`, `a08_T.csv`. The hybrid rows at the Re-2000 flow are the re-solves of block C set against the water of block B4, as in Chapter 8; against block C's own water the wall reading differs by 2 mK.

| Fluid and set | Flow | ṁ, g/s | ṁ ratio | Cold outlet, mK | Wall thermocouple, mK | Hot outlet, mK | h, wall mean, % | h, thermocouple, % | Duty, % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Hybrid, A | Re-1200 | 12.072 | 1.0134 | −28 | −69 | −5 | +0.77 | +0.82 | +0.25 |
| Hybrid, A | Re-2000 | 20.532 | 1.0134 | −19 | −53 | −4 | +0.69 | +0.71 | +0.20 |
| Hybrid, A | Re-400 | 3.699 | 1.0134 | −54 | −83 | −6 | +0.89 | +0.93 | +0.40 |
| Hybrid, B | Re-1200 | 12.072 | 1.0134 | +17 | −23 | −2 | +0.41 | +0.42 | +0.09 |
| Hybrid, B | Re-2000 | 20.532 | 1.0134 | +11 | −19 | −2 | +0.38 | +0.38 | +0.09 |
| Hybrid, B | Re-400 | 3.699 | 1.0134 | +46 | −19 | −2 | +0.49 | +0.48 | +0.10 |
| TiO₂ 0.6 %, A | Re-1200 | 12.145 | 1.0195 | −53 | −91 | −6 | +0.96 | +1.02 | +0.34 |
| TiO₂ 0.6 %, A | Re-2000 | 20.657 | 1.0195 | −36 | −74 | −5 | +0.89 | +0.93 | +0.26 |
| TiO₂ 0.6 %, A | Re-400 | 3.722 | 1.0195 | −110 | −113 | −9 | +1.05 | +1.10 | +0.56 |
| TiO₂ 0.6 %, B | Re-1200 | 12.145 | 1.0195 | +22 | −66 | −5 | +1.05 | +1.06 | +0.26 |
| TiO₂ 0.6 %, B | Re-2000 | 20.657 | 1.0195 | +13 | −60 | −5 | +1.01 | +1.02 | +0.24 |
| TiO₂ 0.6 %, B | Re-400 | 3.722 | 1.0195 | +64 | −60 | −5 | +1.18 | +1.17 | +0.32 |
| Palm ash 0.6 %, A | Re-1200 | 11.998 | 1.0072 | −3 | −47 | −3 | +0.59 | +0.63 | +0.16 |
| Palm ash 0.6 %, A | Re-2000 | 20.407 | 1.0072 | −4 | −36 | −2 | +0.49 | +0.51 | +0.11 |
| Palm ash 0.6 %, A | Re-400 | 3.677 | 1.0072 | +3 | −53 | −4 | +0.73 | +0.75 | +0.25 |
| Palm ash 0.6 %, B | Re-1200 | 11.998 | 1.0072 | +13 | +20 | +2 | −0.23 | −0.22 | −0.08 |
| Palm ash 0.6 %, B | Re-2000 | 20.407 | 1.0072 | +9 | +22 | +1 | −0.26 | −0.26 | −0.06 |
| Palm ash 0.6 %, B | Re-400 | 3.677 | 1.0072 | +29 | +23 | +2 | −0.20 | −0.20 | −0.13 |
| TiO₂ 1 %, B, dispersed | Re-1200 | 12.300 | 1.0325 | +36 | −109 | −8 | +1.76 | +1.78 | +0.43 |
| TiO₂ 1 %, B, dispersed | Re-1600 | 16.606 | 1.0325 | +27 | −105 | −8 | +1.72 | +1.74 | +0.41 |
| TiO₂ 1 %, B, dispersed | Re-2000 | 20.920 | 1.0325 | +21 | −102 | −8 | +1.69 | +1.71 | +0.39 |
| TiO₂ 1 %, B, dispersed | Re-400 | 3.769 | 1.0325 | +106 | −99 | −8 | +1.98 | +1.96 | +0.53 |
| TiO₂ 1 %, B, dispersed | Re-800 | 8.011 | 1.0325 | +55 | −110 | −9 | +1.84 | +1.85 | +0.48 |
| TiO₂ 2 %, B, dispersed | Re-1200 | 12.687 | 1.0650 | +72 | −216 | −16 | +3.54 | +3.58 | +0.86 |
| TiO₂ 2 %, B, dispersed | Re-1600 | 17.129 | 1.0650 | +53 | −209 | −16 | +3.45 | +3.50 | +0.80 |
| TiO₂ 2 %, B, dispersed | Re-2000 | 21.579 | 1.0650 | +42 | −203 | −15 | +3.40 | +3.45 | +0.75 |
| TiO₂ 2 %, B, dispersed | Re-400 | 3.888 | 1.0650 | +212 | −197 | −16 | +3.99 | +3.96 | +1.05 |
| TiO₂ 2 %, B, dispersed | Re-800 | 8.263 | 1.0650 | +109 | −218 | −17 | +3.70 | +3.72 | +0.95 |
| TiO₂ 1 %, B, clumped | Re-1200 | 12.300 | 1.0325 | +35 | −106 | −8 | +1.67 | +1.72 | +0.40 |
| TiO₂ 1 %, B, clumped | Re-1600 | 16.606 | 1.0325 | +26 | −99 | −7 | +1.59 | +1.63 | +0.37 |
| TiO₂ 1 %, B, clumped | Re-2000 | 20.920 | 1.0325 | +20 | −93 | −7 | +1.53 | +1.56 | +0.35 |
| TiO₂ 1 %, B, clumped | Re-400 | 3.769 | 1.0325 | +105 | −100 | −8 | +1.96 | +1.96 | +0.52 |
| TiO₂ 1 %, B, clumped | Re-800 | 8.011 | 1.0325 | +53 | −111 | −8 | +1.78 | +1.83 | +0.46 |
| TiO₂ 2 %, B, clumped | Re-1200 | 12.687 | 1.0650 | +69 | −211 | −15 | +3.36 | +3.46 | +0.80 |
| TiO₂ 2 %, B, clumped | Re-1600 | 17.129 | 1.0650 | +51 | −198 | −14 | +3.20 | +3.28 | +0.73 |
| TiO₂ 2 %, B, clumped | Re-2000 | 21.579 | 1.0650 | +40 | −186 | −14 | +3.08 | +3.14 | +0.67 |
| TiO₂ 2 %, B, clumped | Re-400 | 3.888 | 1.0650 | +210 | −199 | −16 | +3.94 | +3.95 | +1.03 |
| TiO₂ 2 %, B, clumped | Re-800 | 8.263 | 1.0650 | +107 | −220 | −16 | +3.59 | +3.68 | +0.91 |
