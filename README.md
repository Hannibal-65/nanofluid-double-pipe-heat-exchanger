# Digital supplement

**Experimental and Numerical Investigation of Nanofluid Heat Transfer Enhancement in a Double-Pipe Heat Exchanger**

Senior Design Project 2, Department of Mechanical Engineering, Yanbu Industrial College, December 2026

## What this is

This is the digital supplement of the report named above. The report prints the argument, the main tables and the figures it needs. This repository keeps the material behind them: the run tables of all 413 numerical runs and the prediction file fixed on 30 October 2026, the extended literature review and reading log, the scripts that set up and reduce the runs, the readings of the run night of 24 to 25 November 2026 exactly as taken, the drawings, and the photographs that the report prints. Everything here is the team's own work. The published papers and textbooks that the team read are not included. Each folder has its own README that names every file and the chapter and section of the report it supports.

## The six items

The table follows Table E.3 of Appendix E of the report. The last column names the folder.

| Item | Content | Comes from | Folder |
|---|---|---|---|
| S1 | Run tables of all 413 CFD runs | Chapter 8 | `S1_run_tables/` |
| S2 | Extended literature review and the full reading log | Chapter 2 | `S2_literature/` |
| S3 | Code: CFD automation, data reduction and number ledgers | Chapters 4, 8 and 9 | `S3_code/` |
| S4 | The readings of the run night as taken, and their reduction | Chapters 4 and 9 | `S4_rig_readings/` |
| S5 | Drawings as PDF, DXF and STEP | Chapter 3 | `S5_drawings/` |
| S6 | Photographs and videos, only those with consent for any faces | Chapter 6 and the project record | `S6_photographs/` |

## Notes for readers

- Item S6 holds photographs only. It holds no video, and no photograph in which a face can be seen.
- The files are copies of the team's working files, kept as they were when the report was finished. Some carry the team's working notes in their first lines (who wrote the file, for whom, on what date). These do not change any number.
- The checksum of the prediction file and the checksum of the data file of the run night are given in Table E.4 of the report. They can be checked with `shasum -a 256` against `S1_run_tables/PREDICTIONS_FOR_THE_RIG.md` and `S4_rig_readings/input/energy_balance_as_run.csv`.
- The full solver output of each run (journals, monitors, field exports) is not included. It runs to several hundred megabytes per campaign, and every number the report quotes is in the run tables of S1.
