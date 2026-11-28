# Input format: what to type from the run sheets

**What this is:** the files the reduction pipeline reads (four, and an optional fifth, `iso_record.csv`), every column with its unit, and one filled example row for each. It is written for a person typing from a photographed run sheet (Run Sheets v1.2). The templates are in `analysis/templates/`; copy them to `analysis/input/` and fill the copies. `LAB/03b_CSV_TEMPLATES/` is not used: it predates the method and has no column for the wall thermocouple, the timed sample or the isothermal readings.
**For:** the four team members who type the sheets, and the writing master. **Written by:** the Chapter 9 pipeline agent, 23 November 2026.

## 1. Rules for every cell

1. **Type what is written, raw.** Temperatures are the readings on the sheet before any offset or gain. The pipeline applies Equation (4.2) once. If a sheet value was already corrected by hand, write "corrected by hand" in `notes` and tell the writing master; do not correct it back.
2. **Numbers only.** No unit, no "N/A", no "~", no comma as a decimal mark, no thousands separator. Decimal point.
3. **Empty means not measured.** Never write 0 for a missing value.
4. **One line, one thing.** Do not merge cells, do not add columns, do not rename the first line of a file.
5. **A crossed-out block is typed too**, with `operator_verdict` = REJECT and the reason in `notes`. The pipeline leaves it out and lists it.
6. **Dates** `YYYY-MM-DD`, **times** `HH:MM`, 24 hours.
7. Never write the word SYNTHETIC in a real file; the pipeline refuses to run if it finds it.
8. The pipeline never writes to these files. Fix a typing mistake in the file and rerun; if the mistake is in the calibration or in session 1 after the corrections record exists, the pipeline stops and tells you how to replace the record (the old record is kept).

## 2. `calibration.csv`: one row per probe per calibration event

Source: the two-point calibration (ice slurry and boiling water, Handbook chapter 7). Five probes: TC1, TC2, TC3, TC4 and TCW, so five rows for each event.

| Column | Unit | What to type | Needed |
|---|---|---|---|
| `cal_id` | text | a name for the event, the same on all five rows, for example CAL-1 | yes |
| `date`, `operator` | text | when and who | no |
| `channel` | text | TC1, TC2, TC3, TC4 or TCW | yes |
| `probe_serial` | text | the number on the probe, if any | no |
| `T_ice_read_C` | °C | the probe's reading in stirred ice slurry, mean of minutes 5 to 10 | yes |
| `T_boil_read_C` | °C | the probe's reading in rolling boiling water, mean of minutes 5 to 10 | yes |
| `P_kPa` | kPa | the air pressure on the day, from a weather source, for the boiling point (100 °C plus 0.282 K per kPa above 101.325, Equation (4.4)). The sheets have no field for it. If it was not noted, type 101.3 and write "pressure assumed" in `notes`: the cost is about 0.1 K in gain at most | yes |
| `notes` | text | anything unusual | no |

Example row (an illustration, not a reading):

```
cal_id,date,operator,channel,probe_serial,T_ice_read_C,T_boil_read_C,P_kPa,notes
CAL-1,2026-11-15,Ilyas,TC4,,0.42,99.10,101.3,
```

## 3. `sessions.csv`: one row per session

Source: the session sheet header (the "BEFORE EVERY SESSION" page, parts B and C, and the head of each session sheet), page P2 step 7 for the densities, the hot rotameter curve of the Handbook.

| Column | Unit | What to type | Needed |
|---|---|---|---|
| `session` | 1 to 4 | 1 = pure water, 2 = TiO2, 3 = palm ash, 4 = hybrid (the plan; type the real order if it changed) | yes |
| `date`, `operator` | text | from the sheet head | no |
| `fluid` | text | Water, TiO2, PalmAsh or Hybrid | yes |
| `phi_tio2_pct`, `phi_ash_pct` | % | the loading written on the sheet: TiO2 2 % is `2` and `0`; ash 2 % is `0` and `2`; hybrid 1 % + 1 % is `1` and `1`; water `0` and `0`. If the stock was short and the sheet says another φ, type that | yes |
| `batch_id` | text | the batch label | no |
| `cal_id` | text | the `cal_id` of the calibration that was in use | yes |
| `T_amb_C` | °C | room temperature, from the sheet head | no |
| `sample_point` | text | OUTLET if the timed sample is caught at the cold outlet, INLET if at the inlet. Decides whether the sample temperature is used as a check on mixing | yes |
| `hot_curve_gain`, `hot_curve_offset_L_min` | 1, L/min | the hot rotameter's curve from timed collection: true flow = gain × reading + offset. If there is no curve, type 1 and 0 | yes |
| `iso_TC1_raw_C` to `iso_TCW_raw_C` | °C | **Page 1, section B "Thermocouples", the row "Four-probe agreement": the five readings TC-1, TC-2, TC-3, TC-4, TC-W**, both loops circulating, no heat, five minutes, every session. Raw. Each bulk probe is later set to the mean of the four | yes |
| `iso_sd_TC1_C` to `iso_sd_TCW_C`, `iso_n_samples` | °C, count | the typed fallback, used only when no `iso_record.csv` rows exist for the session: the standard deviation of each probe's readings over the same five minutes (a spreadsheet STDEV of the logger file) and the number of readings. **Not on the sheet.** The pipeline then uses that scatter itself as the noise of the mean, with no division, and flags the session. With neither the record nor these columns, the drift term is the planned 20 mK and is said to be | strongly wanted |
| `wall_check_TC1_raw_C`, `wall_check_TC2_raw_C`, `wall_check_TCW_raw_C` | °C | the wall thermocouple's own check: with the cold pump stopped, TC-W reads the mean of TC-1 and TC-2. Type the three raw readings. **Not on the sheet.** Without them TC-W is set to the mean of the four bulk probes at the section B reading | no |
| `ice_check_channel`, `ice_check_raw_C` | text, °C | section B, row "Ice check, probe": which probe was in ice at the start and its raw reading | yes |
| `ice_check_end_raw_C` | °C | the same probe in fresh ice at the end of the session. **Not on the sheet.** It gives the drift during the session | strongly wanted |
| `density_water_g_mL`, `density_fluid_g_mL` | g/mL | page P2 step 7: the water and the fluid read in the same flask. Water session: leave both empty | suspensions |
| `anything_disturbed` | YES/NO | from the "after" page | no |
| `not_sonicated` | YES/NO | page P2 step 3 | no |
| `notes` | text | | no |

Example row (an illustration, not a reading):

```
session,date,operator,fluid,phi_tio2_pct,phi_ash_pct,batch_id,cal_id,T_amb_C,sample_point,hot_curve_gain,hot_curve_offset_L_min,iso_TC1_raw_C,iso_TC2_raw_C,iso_TC3_raw_C,iso_TC4_raw_C,iso_TCW_raw_C,iso_sd_TC1_C,iso_sd_TC2_C,iso_sd_TC3_C,iso_sd_TC4_C,iso_sd_TCW_C,iso_n_samples,wall_check_TC1_raw_C,wall_check_TC2_raw_C,wall_check_TCW_raw_C,ice_check_channel,ice_check_raw_C,ice_check_end_raw_C,density_water_g_mL,density_fluid_g_mL,anything_disturbed,not_sonicated,notes
2,2026-11-16,Abdullah,TiO2,2,0,B-TiO2-1,CAL-1,25.0,OUTLET,1.00,0.00,25.40,24.70,25.20,25.58,24.90,0.08,0.09,0.07,0.08,0.10,60,,,,TC3,0.21,0.23,0.9978,1.0642,NO,NO,
```

### Page 1, section B, mapped to `sessions.csv`

| What the sheet asks | Where it goes |
|---|---|
| "Four-probe agreement ±0.2 °C", cells TC-1 to TC-W | `iso_TC1_raw_C` to `iso_TCW_raw_C` (raw) |
| "Spread, max − min ≤ 0.4 °C or STOP" | not typed; the pipeline computes the spread and the ±0.2 °C test after Equation (4.2) and fails the session gate if they are exceeded |
| "Ice check, probe" | `ice_check_channel`, `ice_check_raw_C` |
| Section C "calibration offsets and gains in use" | not typed; the pipeline computes them from `calibration.csv` and applies them once. Compare them with the sheet as a check |

**The rule in force (set 23 November 2026):** in every session each bulk probe is set, in kelvin and whatever its size, to the mean of the four bulk probes at that session's section B reading; there is no threshold. A session with no section B reading is corrected only above the detection limit, from the water bracket, and is flagged. The band's drift term comes from the scatter of the section B reading (the `iso_sd` columns) and, where `ice_check_end_raw_C` exists, from the change of the ice reading between start and end.

**The three things the sheets truly lack:** (1) the air pressure of the calibration day (or the date and hour of the calibration, from which a pressure can be read); (2) the temperature of each timed sample; (3) the wall thermocouple read each minute, with the end-of-session ice check. The `iso_sd` columns are not on the sheet either, but come from the logger file.

## 4. `blocks.csv`: one row per logging block (a "Rep" line of the session sheet)

Source: the session sheet. Type one row for every rep line, for the water bracket lines (block 1 to 3) and for the closing bracket on the last session.

| Column | Unit | What to type | Needed |
|---|---|---|---|
| `session` | 1 to 4 | as in `sessions.csv` | yes |
| `block_type` | text | MAIN for the flow ladder; BR_OPEN for the water bracket before dosing (BR-1, BR-2, BR-3); BR_CLOSE for the last bracket (BR-4) | yes |
| `Re_target` | 400, 800, 1200, 1600 or 2000 | the flow named on the sheet ("Re = 1200"); every bracket is 1200 | yes |
| `rep` | 1, 2, 3 ... | the rep number (brackets: block number) | yes |
| `time` | HH:MM | the time column | no |
| `TC1_raw_C` to `TC4_raw_C` | °C | the block's TC-1 to TC-4 readings, raw, the block mean from the logger over the steady stretch | yes |
| `TCW_raw_C` | °C | the TC-W reading of the block, raw: the mean of the readings taken each minute on its own meter during the block | yes |
| `rot_cold_*_L_min`, `rot_hot_*_L_min` | L/min | "Inner rotameter start / mid / end" and "Hot rotameter start / mid / end". The hot ones are used for Q_h (mean of the three). The cold ones are used only if no timed sample was written | hot: yes |
| `V_target_L_min` | L/min | session 1 only: the "set" flow on the sheet (0.219, 0.466, 0.715, 0.965, 1.216). Empty is allowed: the pipeline then uses these five numbers. In sessions 2 to 4 leave empty; the target is water's measured flow | no |
| `sample_mL` | mL | "Timed sample ... mL in 60 s" for this block's flow | yes (see 6) |
| `sample_time_s` | s | the time of the collection, normally 60 (45 at the highest flow if that was used); empty means 60 | no |
| `sample_mass_g` | g | "weighed (SHOULD)": the mass of the same sample. Empty if not weighed. With the mass the flow error is taken as 0.4 % instead of 1 % | no |
| `sample_T_C` | °C | the temperature of the collected sample, read at once. The sheet has no field; if it was not read, leave empty and the pipeline uses TC-3 | no |
| `operator_verdict` | text | ACCEPT, NOTE, INVESTIGATE or REJECT (REJECT for a crossed-out block) | yes |
| `data_file` | text | the logger file name | no |
| `notes` | text | | no |

The printed ΔT_c, ΔT_h and r columns of the sheet are **not typed**; the pipeline computes them. A timed sample is taken once per flow: type the same `sample_mL` on every rep line of that flow, or on the first and leave the others empty (the pipeline copies it to the others and says so).

Example row (water, Re 800, rep 1; an illustration, not a reading):

```
session,block_type,Re_target,rep,time,TC1_raw_C,TC2_raw_C,TC3_raw_C,TC4_raw_C,TCW_raw_C,rot_cold_start_L_min,rot_cold_mid_L_min,rot_cold_end_L_min,rot_hot_start_L_min,rot_hot_mid_L_min,rot_hot_end_L_min,V_target_L_min,sample_mL,sample_time_s,sample_mass_g,sample_T_C,operator_verdict,data_file,notes
1,MAIN,800,1,11:20,55.08,53.12,22.15,29.17,35.82,0.46,0.46,0.47,1.83,1.83,1.83,0.466,466,60,,28.9,ACCEPT,run1_0800.csv,
```

## 4b. `iso_record.csv`: the logged readings of section B (optional, preferred)

One row per logged sample of the five minutes of section B, for every session. **How to export it:** from the UT325F logger file named for that session, copy the rows between the start and end times written on the section B line (about 60 rows at one reading every 5 s) into this file. Keep the raw values, one column per probe; `time` is only for your own reference (seconds or HH:MM:SS). Do not average, filter or delete rows.

| Column | Unit | What to type |
|---|---|---|
| `session` | 1 to 4 | the session |
| `time` | text | the logger's time stamp, optional |
| `TC1_raw_C` to `TC4_raw_C`, `TCW_raw_C` | °C | the five probes' raw readings at that sample |

With a record, the pipeline takes the means from it (the typed `iso_*_raw_C` of that session may be left empty, or typed as a cross-check), estimates the lag-1 autocorrelation ρ of each probe (negative values are set to 0), and uses n_eff = n (1 − ρ)/(1 + ρ) and noise = scatter/√n_eff. A record with fewer than 20 readings uses the scatter itself with no division. Which case applied is written for each session in `slots.json` (`session.iso_noise_case`).

Example rows (an illustration, not readings):

```
session,time,TC1_raw_C,TC2_raw_C,TC3_raw_C,TC4_raw_C,TCW_raw_C
2,0,25.41,24.68,25.22,25.60,24.88
2,5,25.39,24.71,25.19,25.57,24.91
```

## 5. `efflux.csv`: one row per fluid batch (sessions 2 to 4)

Source: the RIG CHECK page, part C, "Efflux record". Optional: without it the viscosity ratio, Re and Pr of that suspension are left out, and nothing else changes.

| Column | Unit | What to type |
|---|---|---|
| `session` | 2 to 4 | the session of the batch |
| `date` | text | |
| `T_water_C`, `T_batch_C` | °C | "T water / batch"; the two within 0.3 K |
| `water_s_1` to `water_s_3` | s | the three water timings after the wetting run |
| `batch_s_1` to `batch_s_3` | s | the three timings of the batch (single timing: type it in `_1` and leave the rest empty) |
| `notes` | text | |

Example row:

```
session,date,T_water_C,T_batch_C,water_s_1,water_s_2,water_s_3,batch_s_1,batch_s_2,batch_s_3,notes
2,2026-11-16,22.0,22.1,100.4,100.1,100.6,99.3,99.0,99.5,
```

## 6. What the pipeline needs most, and what it does without

| If this is missing | What happens |
|---|---|
| `T_boil_read_C` or `T_ice_read_C` of any probe, including TCW | stops: the temperatures cannot be corrected |
| `cal_id` with no calibration rows | stops |
| any `TC*_raw_C` of a block | that block is listed as INCOMPLETE and left out |
| `sample_mL` and `sample_mass_g` of a whole flow | the block uses the cold rotameter mean with a reading error of 2 %, flagged ROTAMETER |
| `rot_hot_*` of a block | the block is left out (Q_h and r need it) |
| the five `iso_*_raw_C` readings of a session | the threshold rule is used for that session on the water bracket's drift, the session is flagged, and its band takes its drift from the neighbouring sessions; the session gate ISO4 is "not checked" |
| `iso_record.csv` rows and the `iso_sd_*` columns | with the record: noise from its autocorrelation. With only the typed scatter: the scatter itself, no division, flagged. With neither: the planned 20 mK, said so |
| `ice_check_*` | the ice gate is "not checked" |
| the water session | stops: the corrections are computed from it |

## 7. Order of work

1. Type `calibration.csv`, `sessions.csv` and `blocks.csv` for **session 1 only**. Run `python3 REPORT/CHAPTERS/CH09_EXPERIMENTAL_RESULTS/analysis/scripts/ch09.py corrections`. This writes `output/CORRECTIONS_RECORD.md` with the time.
2. Type the other sessions as they finish. Run `... ch09.py reduce` (or `all`). It refuses without the record.
3. Open `output/REDUCTION_REPORT.md` and `output/slots.json`.

## Open questions

1. The atmospheric pressure of the calibration day is on no sheet. A reading from a weather source for Yanbu, with its time, closes it. Source: the team.
2. The temperature of the timed sample is on no sheet. A thermometer reading at the collection closes it, and also decides whether the outlet was mixed (the sample is at the mixed outlet temperature; TC-4 should agree). Source: the team.
3. The run sheets print "Mixer before TC-4 seen" as a rig check; Chapter 3 Version 2 records that the rig has no outlet mixer. The pipeline does not depend on it: the evidence of mixing is r and, when `sample_point` is OUTLET, TC-4 minus the sample temperature.
