# S3: Code, CFD automation, data reduction and number ledgers

Supports Chapter 4 (Section 4.8.6 and the data reduction of Section 4.5), Chapter 8 (Sections 8.1, 8.4, 8.5, 8.7 and the figures), Chapter 9 (the reduction pipeline), Section 7.6 (Table 7.4, the cap-to-probe distance) and Appendix E.

The code is Python, with Fluent journals. Rerunning the solver steps needs ANSYS Fluent and a license, which are not part of this folder. The analysis and reduction scripts need Python 3 with numpy, pandas and matplotlib. Several scripts were written to run from the root of the team's project folder and name paths in that layout in their first lines.

## `cfd_automation/` (Chapter 4, Section 4.8.6; Chapter 8, Section 8.1)

The scripts that set up, solved, checked and collected the 413 runs. They are the files of the third campaign's package, which solved the last 127 runs. The first two campaigns used earlier copies of the same scripts, which are not included. The check scripts compare the Fluent input of later campaigns with the earlier ones: the first campaign's 170 runs were rebuilt with no line different, and 24 of 24 repeated runs matched.

| Path | What it is |
|---|---|
| `scripts/run_case.py` | One case: writes the journal, runs Fluent, makes the passes, reduces the results, applies the automatic checks and writes a summary file |
| `scripts/run_batch.py` | The campaign: the order of the cases and resume after a stop |
| `scripts/cfdpost.py` | Axial and radial profiles and field files from Fluent's exports |
| `scripts/collect_results.py` | Builds `ALL_RESULTS.csv` and the campaign summaries |
| `scripts/04_PROPERTY_CALCULATOR_CORRECTED.py` | Water polynomials, the particles, the reference study's property rules, the annulus flow |
| `scripts/05_PROPERTY_MODELS_V3.py` | Property sets A and B, particle shapes and both specific-heat rules |
| `scripts/06_PROPERTY_MODELS_V4.py` | The hybrid blend, the specific-heat override and constant properties at the inlet |
| `scripts/07_PROPERTY_MODELS_V5.py` | The two viscosity rules of the loading sweep and the generic fluid |
| `scripts/P_mixture_template.jou`, `scripts/probe_p_template.py` | The Fluent journal template of the mixture-model block and the script that automates its probe |
| `scripts/check_twin_journals.py`, `scripts/check_v2_inputs.py` | The offline checks that later campaigns give Fluent the same inputs as earlier ones |
| `scripts/check_docs.py`, `scripts/make_v4_block_docs.py`, `scripts/make_v4_summary.py`, `scripts/sync_deliverables.py` | Helpers of the campaign package: they check and write the per-block result documents, make the comparison tables of the third campaign, and copy the scripts a campaign used |
| `scripts/mesh/make_mesh.py` | Writes the Fluent mesh |
| `scripts/mesh/out/A10_rig.msh`, `A10_alhulaifi.msh` | The two meshes (the rig's geometry and the reference study's). Their MD5 sums are in `campaign/mesh_md5.json` and are checked on every run |
| `campaign/campaign_matrix.csv`, `campaign/campaign_matrix_README.md`, `campaign/make_campaign_matrix_v4.py`, `campaign/mesh_md5.json` | The case table of the third campaign, its column dictionary and its generator |
| `campaign/campaign1_V2_campaign_matrix.csv`, `campaign/campaign2_V3_campaign_matrix.csv` | The case tables of the first and second campaigns (170 and 116 cases) |
| `twin_journals/` | Journals of runs solved in an earlier campaign, used by the twin check |

The case table of the third campaign lists 131 cases. Four mixture-model cases of block P (`P_our_TiO2_mix_p006_mB_Re800`, `P_our_TiO2_mix_p006_mB_Re2000`, `P_our_TiO2_mix_p050_mB_Re800` and `P_our_TiO2_mix_p050_mB_Re2000`) have no row in the run table of 127 runs, so they are not among the 413.

## `chapter4_data_reduction/` (Chapter 4)

| Path | What it is |
|---|---|
| `scripts/a04_reduction.py` | The data-reduction chain of Section 4.5, worked once on predicted values |
| `scripts/a05_uncertainty.py` | The uncertainty on h, Nu and the ratio, term by term (Section 4.6). Its output `generated/a05_report.txt` holds the cap-to-probe heat loss quoted in Table 7.4 (8.8 mK and 3.3 mK bare) |
| `scripts/band_at_2pct.py` | The resolution of the measured ratio at 2 % and 0.6 % (Section 4.7) |
| `scripts/a06_a07_numbers.py`, `scripts/v3_numbers.py` | The numbers of the fluid-preparation and check analyses, and the numbers new or restored in the final version |
| `generated/` | The printed output and tables of those scripts |

## `chapter8_analysis/` and `chapter8_figures/` (Chapter 8)

| Path | What it is |
|---|---|
| `chapter8_analysis/scripts/a01` to `a11` | One script per analysis step: inventory of the runs, verification and the mesh study, the water base case, reproduction of the reference study (the property ratios of Section 8.4 and the Lambda correlation check), what each property does (the fitted constants of Section 8.5), the comparison bases, the project's fluids, the loading and design map, the predictions for the rig, the comparison with the literature, the limits |
| `chapter8_analysis/scripts/h01_handoffs.py` | Generates the run tables of `../S1_run_tables/APPENDIX_CFD_RUN_TABLES.md` |
| `chapter8_analysis/scripts/v2_t0_*.py`, `v3_*.py`, `w01_ledger_refs.py` | The estimates of 14 November 2026, the number macros of later versions and the ledger builder |
| `chapter8_analysis/generated/` | The tables and reports the scripts write (CSV and text). Draft preview images are not included |
| `chapter8_figures/` | The scripts of the printed figures of Chapter 8 |

## `chapter9_data_reduction/` (Chapter 9)

The reduction pipeline written before the run night and tested on synthetic data. The reduction of the real readings is `../S4_rig_readings/asrun.py`.

| Path | What it is |
|---|---|
| `scripts/core.py`, `stages.py`, `props.py`, `schema.py`, `report.py`, `ch09.py` | The pipeline: Chapter 4's equations as functions, the two stages (corrections, then reduction of every session), water properties, the input format, the writers and the single entry command |
| `scripts/run_tests.py`, `make_synthetic.py`, `check_no_synthetic.py` | The tests, the generator of the synthetic test data and the check that no synthetic value reaches the results. The synthetic data files are not included; `make_synthetic.py` makes them again |
| `templates/` | Empty input files in the format the pipeline reads |
| `reference/` | The reference tables the pipeline compares with (predictions, planning bands, particle data, property sets) |
| `INPUT_FORMAT.md` | Every column of every input file, with its unit |

## `number_ledgers/` (Chapters 4, 8 and 9)

Each ledger lists the numbers a chapter prints, one row per number, with the value, the section that prints it and the file or script it comes from.

| Path | Chapter |
|---|---|
| `chapter4_NUMBER_LEDGER.md`, `chapter4_NUMBER_LEDGER_V3.md` | Chapter 4 (the first holds the numbers of the earlier version, the second the numbers new or restored in the final version) |
| `chapter8_NUMBER_LEDGER.md`, `chapter8_NUMBER_LEDGER_V3.md`, `chapter8_csv/` | Chapter 8 (2 244 numbers in the first, the additions of the final version in the second, and the per-section tables the first was merged from) |
| `chapter9_NUMBER_LEDGER_V3.md` | Chapter 9 |

## Note on wording

On 28 November 2026 the word that three reporting scripts (`check_docs.py`, `make_v4_block_docs.py`, `make_v4_summary.py`) write into a table cell with no value yet was renamed to `pending`, and five comments on sizes and sources in `04_PROPERTY_CALCULATOR_CORRECTED.py` and `mesh/make_mesh.py` were reworded. No calculation, input or result was changed.
