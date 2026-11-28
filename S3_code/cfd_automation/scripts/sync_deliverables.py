#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sync_deliverables.py
========================================================================
Copy every script this campaign used into RESULTS_TO_BRING_BACK/scripts/,
and run the acceptance checklist of 05_DELIVERABLES.md §8.

  python sync_deliverables.py            copy + check
  python sync_deliverables.py --check    check only

The scripts not coming back was the single gap in the previous handover
(01_WHAT_CHANGED_SINCE_V2.md §3). This makes it a command, not a memory.

  Senior Design Project 2, Yanbu Industrial College -- 23 September 2026
========================================================================
"""

import argparse
import csv
import glob
import json
import os
import shutil
import subprocess  # V4: runs check_docs.py as a checklist item
import sys

sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)


def case_path(row, *parts):
    """Locate a case's folder from its `summary_json` column.

    The column is written relative to the results root. Older files wrote it
    relative to the package, so both spellings are accepted -- a stale CSV
    should not make a script look like it found no data."""
    rel = os.path.dirname(row.get("summary_json", "") or "")
    for base in (RES, PKG):
        p = os.path.join(base, rel, *parts)
        if os.path.exists(p):
            return p
    return os.path.join(RES, rel, *parts)

RES = os.path.join(PKG, "RESULTS_TO_BRING_BACK")
DATA = os.path.join(RES, "data")
OUT = os.path.join(RES, "scripts")

# V4: the campaign-V4 script set.  V3-only scripts (make_v3_summary.py, make_v3_block_docs.py,
# V4: the V3 matrix generator, regression_check.py) live in reference/v3_scripts/ and are not run.
SCRIPTS = ["run_case.py", "run_batch.py", "cfdpost.py", "collect_results.py",
           "make_v4_summary.py", "make_v4_block_docs.py", "check_docs.py",  # V4
           "check_twin_journals.py", "check_v2_inputs.py", "probe_p_template.py",  # V4
           "P_mixture_template.jou", "sync_deliverables.py",  # V4: block P's journal template travels too
           "07_PROPERTY_MODELS_V5.py", "06_PROPERTY_MODELS_V4.py", "05_PROPERTY_MODELS_V3.py",  # V4
           "04_PROPERTY_CALCULATOR_CORRECTED.py",  # V3
           os.path.join("mesh", "make_mesh.py")]
BLOCK_DIRS = ["R", "C", "T", "D", "P"]  # V4: data/<block>/<case_id>/ (V3: R H E S1 S2 EM M)
DOCS_V4 = ["07_WHAT_WENT_WRONG.md", "WORK_LOG.md", "DECISIONS.md", "HANDOFF.md",  # V4
           os.path.join("docs", "RESULTS_R_REGRESSION.md"), os.path.join("docs", "RESULTS_C_CLEANUP.md"),  # V4
           os.path.join("docs", "RESULTS_T_TIO2_LOADING.md"), os.path.join("docs", "RESULTS_D_DESIGN_MAP.md"),  # V4
           os.path.join("docs", "RESULTS_P_TWO_PHASE.md")]  # V4: what 00_PROTOCOL.md s12 asks for
REFERENCE_FILES = ["V2_ALL_RESULTS.csv", "V3_ALL_RESULTS.csv", "V3_campaign_matrix.csv",  # V4: so collect,
                   "V2_campaign_matrix.csv"]  # V4: summary and 07 --verify run from the returned folder

README = """# scripts — what ran campaign V4

Copied here by `sync_deliverables.py`. These are the working copies, not rewrites.
Every line changed since campaign V3 carries a `# V4:` comment (`01_WHAT_CHANGED_SINCE_V3.md`).

| script | what it does | run it like |
|---|---|---|
| `run_case.py` | **one case end to end**: properties -> journal -> Fluent -> parse -> three h definitions -> 21 gates -> summary.json + profiles + field | `python run_case.py --case T_rig_TiO2_brk_p010_mB_eqQ_Re400` |
| `run_batch.py` | a block, or the whole campaign, in protocol order. Resumable; a FAIL never stops it | `python run_batch.py --block T` |
| `cfdpost.py` | Fluent exports -> local h(x), Nu(x), both definitions, boundary-layer thickness, radial profiles, field at the case's tier | imported by `run_case.py` |
| `collect_results.py` | rebuilds ALL_RESULTS.csv, CAMPAIGN_SUMMARY.csv, MODEL_COMPARISON.csv, failures.csv (header always) and the ref_* columns | `python collect_results.py` |
| `make_v4_summary.py` | the V4 tables (R, C, T, D, P, sanity windows) as CSV + V4_SUMMARY.md | `python make_v4_summary.py [--regression]` |
| `make_v4_block_docs.py` | the five block documents from the CSVs, with the agent's notes included | `python make_v4_block_docs.py` |
| `check_docs.py` | gates the hand-over: tables, NaN, %%, notes and open questions | `python check_docs.py` (exit 0) |
| `check_twin_journals.py` | offline: V4's pass-1 journals against the V2/V3 twins' | `python check_twin_journals.py` |
| `check_v2_inputs.py` | offline (V3's script): the code reproduces every Fluent input of every V2 case | `python check_v2_inputs.py <V2 data folder>` |
| `probe_p_template.py` | block P: runs the mixture journal section by section to fix its TUI chains | `python probe_p_template.py --case P_... --upto 3` |
| `P_mixture_template.jou` | block P's journal, as text | edited by the probe, never by run_case |
| `sync_deliverables.py` | copies these scripts here and runs the acceptance checklist | `python sync_deliverables.py` |
| `07_PROPERTY_MODELS_V5.py` | 06 plus mu_rule_override, the GENERIC fluid, the mixture particle phase (NEW in V4) | `--verify`, `--case` |
| `06_PROPERTY_MODELS_V4.py`, `05_PROPERTY_MODELS_V3.py`, `04_PROPERTY_CALCULATOR_CORRECTED.py` | byte-identical to V3 | run through `07 --verify` |
| `mesh/make_mesh.py` | writes the Fluent mesh directly | `python make_mesh.py --grid A10 --bore 39` |

## What they assume

* Fluent at `%AWP_ROOT261%\\fluent\\ntbin\\win64\\fluent.exe`, **a terminal opened after the ANSYS
  install** (the variable is invisible to older shells).
* **One Fluent session at a time** — a second is refused by the licence.
* Work files go to `H:/SDP2/CFD/campaign_v4/<block>/<case_id>/`; deliverables to
  `RESULTS_TO_BRING_BACK/data/<block>/<case_id>/`. Change `WORK_ROOT` in `run_case.py` to move them.
* Python 3.14, **standard library only**.

## Fragile bits, worth knowing

1. **TUI prompt chains depend on the model state.** Probe in the state production will use.
   Block P's chains live in `P_mixture_template.jou` for exactly that reason.
2. **Verify piecewise-linear properties at cell centres, not nodes** (V2 D-103). G18 now also
   requires all four property columns.
3. `--repost` rebuilds a case's data from saved Fluent output without re-solving. Use it when a new
   output or gate is added; never to change a result.
4. The property tables are one ~4000-character journal line. Fluent accepts it; do not "tidy" it.
5. A re-run keeps the previous `summary.json` as `summary_superseded_<time>.json`.
"""


def copy():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    # the campaign definition travels with the results
    d = os.path.join(RES, "campaign")  # V3
    os.makedirs(d, exist_ok=True)  # V3
    for f in ("campaign_matrix.csv", "campaign_matrix_README.md", "make_campaign_matrix_v4.py",  # V4
              "mesh_md5.json"):  # V3: the generator and the mesh registry travel with the matrix
        src = os.path.join(PKG, "campaign", f)  # V3
        if os.path.exists(src):  # V3
            shutil.copy2(src, os.path.join(d, f))  # V3
    for f in REFERENCE_FILES:  # V4: collect, summary and 07 --verify need them on the Mac
        src = os.path.join(PKG, "reference", f)  # V4
        if os.path.exists(src):  # V4
            os.makedirs(os.path.join(RES, "reference"), exist_ok=True)  # V4
            shutil.copy2(src, os.path.join(RES, "reference", f))  # V4

    for s in SCRIPTS:
        src = os.path.join(HERE, s)
        if os.path.exists(src):
            dst = os.path.join(OUT, s)  # V4: keep mesh/make_mesh.py under mesh/, as in the package
            os.makedirs(os.path.dirname(dst), exist_ok=True)  # V4
            shutil.copy(src, dst)  # V4
            n += 1
        else:
            print("  !! missing script: %s" % s)
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write(README)
    print("copied %d scripts + README to %s" % (n, OUT))


def check():
    """05_DELIVERABLES.md §8."""
    res = []

    def t(name, ok, detail=""):
        res.append((ok, name, detail))

    allr = os.path.join(DATA, "ALL_RESULTS.csv")
    rows = list(csv.DictReader(open(allr, encoding="utf-8"))) if os.path.exists(allr) else []
    t("ALL_RESULTS.csv exists with rows", bool(rows), "%d rows" % len(rows))
    missing = [r["case_id"] for r in rows
               if not os.path.exists(case_path(r, "summary.json"))]
    t("every row traces to a summary.json", not missing, "%d missing" % len(missing))
    fp = os.path.join(DATA, "failures.csv")  # V3
    t("failures.csv exists WITH a header row", os.path.exists(fp) and os.path.getsize(fp) > 0)  # V3
    t("V4_REGRESSION.csv and V4_SUMMARY.md written (make_v4_summary.py)",  # V4
      os.path.exists(os.path.join(DATA, "V4_REGRESSION.csv"))  # V4
      and os.path.exists(os.path.join(DATA, "V4_SUMMARY.md")))  # V4
    t("MODEL_COMPARISON.csv exists", os.path.exists(os.path.join(DATA, "MODEL_COMPARISON.csv")))
    for s in SCRIPTS:  # V4: every registered script, not a hand-picked six
        t("scripts/%s present" % s.replace(os.sep, "/"), os.path.exists(os.path.join(OUT, s)))  # V4
    here_py = sorted(os.path.relpath(p, HERE) for p in glob.glob(os.path.join(HERE, "*.py"))  # V4
                     + glob.glob(os.path.join(HERE, "*.jou")))  # V4
    unreg = [p for p in here_py if p not in SCRIPTS]  # V4: V3 07 s6 -- a script written during the
    t("every script in the package's scripts/ is registered in SCRIPTS", not unreg,  # V4: campaign
      ", ".join(unreg))  # V4: is exactly what a checklist cannot see; this one can
    bad = []
    for d in [x for b in BLOCK_DIRS for x in glob.glob(os.path.join(DATA, b, "*"))]:  # V4: V4 blocks
        if not os.path.isdir(d) or not os.path.exists(os.path.join(d, "summary.json")):
            continue
        for p in glob.glob(os.path.join(d, "pass*")):
            if not os.path.isdir(p):      # pass1_transcript_ERROR.trn is a file, kept as evidence
                continue
            for f in ("journal.jou", "transcript.trn"):
                if not os.path.exists(os.path.join(p, f)):
                    bad.append(os.path.relpath(p, DATA))
    t("every pass folder has journal + transcript", not bad, "%d missing" % len(bad))
    tierF = []
    for d in [x for b in BLOCK_DIRS for x in glob.glob(os.path.join(DATA, b, "*"))]:  # V4: V4 blocks
        sj = os.path.join(d, "summary.json")
        if not os.path.exists(sj):
            continue
        try:
            s = json.load(open(sj, encoding="utf-8"))
        except ValueError:
            continue
        if s.get("export_tier") == "F":
            fc = os.path.join(d, "field.csv")
            n = sum(1 for _ in open(fc, encoding="utf-8")) if os.path.exists(fc) else 0
            tierF.append((os.path.basename(d), n))
    t("tier-F cases have a full field (>100k rows)",
      all(n > 100000 for _, n in tierF) if tierF else None,
      ", ".join("%s %d" % x for x in tierF[:4]) + (" …" if len(tierF) > 4 else ""))
    for doc in DOCS_V4:  # V4: the V4 return list (00_PROTOCOL.md s12)
        p = os.path.join(RES, doc)
        t("%s written" % doc, os.path.exists(p) and os.path.getsize(p) > 400)
    cd = os.path.join(HERE, "check_docs.py")  # V4: the document gate, run here so it cannot be skipped
    if os.path.exists(cd):  # V4
        rc_ = subprocess.run([sys.executable, cd], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,  # V4
                             text=True, encoding="utf-8", errors="replace").returncode  # V4
        t("check_docs.py exits 0 (tables, NaN, notes, open questions)", rc_ == 0,  # V4
          "exit %d -- run it to see why" % rc_ if rc_ else "")  # V4
    print("\nACCEPTANCE CHECKLIST (00_PROTOCOL.md s12)")  # V4
    for ok, name, detail in res:
        mark = "[ok]  " if ok else ("[TODO]" if ok is None else "[MISS]")
        print("  %s %-46s %s" % (mark, name, detail))
    n_ok = sum(1 for ok, _, _ in res if ok)
    print("  %d / %d checks pass" % (n_ok, len(res)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if not a.check:
        copy()
    check()
