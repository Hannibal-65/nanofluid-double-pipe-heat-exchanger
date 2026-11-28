# S1: Run tables of all 413 CFD runs

Supports Chapter 8 (Section 8.1 and Table 8.1, Sections 8.7 and 8.9), Section 4.8.5 (the automatic checks on every run), Chapter 1 (Section 1.5, report map) and Appendix E (Table E.4).

The 413 runs were solved in three campaigns: 170 in the first, 116 in the second and 127 in the third, with 49.9 h of solver time in all. Every run passed its hard checks. The mesh study of 28 runs lies outside the 413.

## Files

| File | What it is | Where the report uses it |
|---|---|---|
| `campaign1_V2_ALL_RESULTS.csv` | One row per run of the first campaign (170 runs): case name, status, block, property set, fluid, loading, flow, mesh, check results and the reduced results | Chapter 8, Table 8.1 and the sections that quote single runs |
| `campaign2_V3_ALL_RESULTS.csv` | The same for the second campaign (116 runs) | Chapter 8 |
| `campaign3_V4_ALL_RESULTS.csv` | The same for the third campaign (127 runs) | Chapter 8 |
| `APPENDIX_CFD_RUN_TABLES.md` | The runs of all three campaigns in readable tables, with the journals and scripts described, the mesh study, and the 20 rows that are not quoted as they stand, each marked with the reason | Section 8.1, Section 8.7, Section 4.8.5 |
| `mesh_study_GRID_RESULTS.csv` | The 26 grid runs of 22 September 2026 (grid series A, B and C). The two further runs of the 28-run mesh study are listed in the appendix file | Section 8.2 |
| `PREDICTIONS_FOR_THE_RIG.md` | The prediction file of 30 October 2026, fixed before the first measurement session on the rig. It is not edited. Its SHA-256 starts with `ce3d3b30fc16` (Table E.4) | Chapter 1 report map, Section 8.9, Chapter 9, Appendix E |
| `PREDICTIONS_ADDENDUM_V2.md` | The estimates of 14 November 2026 for the loadings of the run week (TiO2 2 %, palm ash 2 %, hybrid 1 % + 1 %), fixed before any reading on a suspension | Section 8.9.3 |
| `predictions_tables/a07_equal_flow_all.csv` | Every solved nanofluid row at equal volumetric flow | Section 8.7 |
| `predictions_tables/a09_sensors.csv` | The predicted reading of every sensor at each flow | Section 8.9 |
| `predictions_tables/a09_water.csv` | The model's water runs on the rig's conditions | Section 8.9, Table 8.9 |

## Notes

- h and Nu are on the bulk-mean definition throughout.
- `PREDICTIONS_FOR_THE_RIG.md` is kept byte for byte as it stood on 30 October 2026, because Table E.4 of the report prints its checksum. The cells it leaves open are the measurements that did not exist on that date; the report gives them in Chapter 9.
- The 16 hybrid runs of the first campaign that were superseded by the hybrid runs of the second are kept in the first campaign's table and marked in `APPENDIX_CFD_RUN_TABLES.md`.
- The scripts that produced these tables are in `../S3_code/`.
- `PREDICTIONS_ADDENDUM_V2.md` is the first version of the addendum and holds estimates, not solved values.
- The automatic checks of Section 4.8.5 are gates G01 to G21. Each is defined in `../S3_code/cfd_automation/scripts/run_case.py` (search for `add("G`). In the run tables, the columns `status`, `hard_fail` and `soft_fail` give the outcome of each run. The value of each gate for each run is written to the run's own summary file, which is not included (see the main README).
