# S4: The readings of the run night as taken, and their reduction

Supports Chapter 4 (Sections 4.5 and 4.6), Chapter 9, Appendix D (Table D.1) and Appendix E (Table E.4).

The rig ran on the night of 24 to 25 November 2026: 20 readings, of which 15 on water, 3 on TiO2 at 2 % and 2 on TiO2 2 % with palm ash. Each row is the average of readings logged over 2 minutes, taken after the rig had run for 15 minutes at that flow setting. No flow was timed; both flows were set and read on the rotameters. The rig has no wall thermocouple.

## Files

| File | What it is |
|---|---|
| `input/energy_balance_as_run.csv` | The team's file of the run night, as taken. One row per reading, 20 rows. Its SHA-256 is `4177b13671418cc626e9c536235afe10603b0cfa7cd708fc53f9138197e9d998` (Table E.4 prints the first 12 characters). T1 is the hot inlet, T2 the hot outlet, T3 the cold (tube) outlet and T4 the cold (tube) inlet. The temperatures are the corrected ones |
| `input/probe_check.csv` | The team's probe check in ice and boiling water: the two readings and the gain of each probe |
| `asrun.py` | The script that reduces the readings. It reads the file above and the model's predictions, and writes the numbers of Chapter 9 |
| `asrun_numbers.json` | Every number the script prints, as data |
| `ASRUN_RESULTS.md` | The reduction in readable form: the heat balance of each reading, the uncertainty of the balance, the overall coefficient, and the comparison with the model |
| `QUOTED_NUMBERS.md` | The numbers Chapter 9 prints that do not come from the script or the file, each with its source |
| `figdata/` | The data behind the three panels of the Chapter 9 figures (heat balance, overall coefficient measured and modeled, duty ratio) |

## Notes

- The script was written to run from the root of the team's project folder and reads `../reference/` tables and the Chapter 9 pipeline in `../S3_code/chapter9_data_reduction/`. Paths in its first lines show the original layout.
- The hot flow as run was 1.2 L/min against 1.83 L/min in the model, and the hot inlet was 50 to 57 °C against 55 °C. No model run exists at the conditions as run, so the comparison with the model in `ASRUN_RESULTS.md` scales the values of the prediction file. The caveat is stated in that file.
