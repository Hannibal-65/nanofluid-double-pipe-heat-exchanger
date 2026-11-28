#!/usr/bin/env python3
"""Chapter 9 reduction pipeline: the one entry command. Run from the project root:

    python3 REPORT/CHAPTERS/CH09_EXPERIMENTAL_RESULTS/analysis/scripts/ch09.py <command> [options]

Commands
  corrections   compute the four corrections from the calibration and the water session alone; write
                output/CORRECTIONS_RECORD.md and .json with the time of the run
  reduce        reduce every session with the corrections held fixed; REFUSES if the record is missing or stale
  all           corrections (if the record does not exist yet), then reduce
  synthetic     build the synthetic campaign into analysis/synthetic/ and run it into analysis/output_SYNTHETIC/
  test          the two tests of A02_pipeline_and_tests.md (writes analysis/output_SYNTHETIC/tests/)

Options
  --input DIR      real input folder (default analysis/input); with --synthetic, the synthetic folder
  --synthetic      work on SYNTHETIC_*.csv files and write to output_SYNTHETIC/ with SYNTHETIC in every name
  --offset-rule R  corrections: always (default, set 23 Nov 2026: every probe to the mean of the four at the isothermal reading) or threshold (correct only above the detection limit)
  --force          corrections: replace an existing record (the old one is kept, renamed superseded)
"""
import argparse
import datetime as dt
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ANALYSIS = os.path.dirname(HERE)

from core import PipelineError, load_inputs                                    # noqa: E402
from report import pfx, write_corrections, write_outputs                       # noqa: E402
from stages import compute_corrections, reduce_campaign, water_hashes          # noqa: E402


def paths(synthetic, input_dir=None):
    if synthetic:
        return (input_dir or os.path.join(ANALYSIS, "synthetic")), os.path.join(ANALYSIS, "output_SYNTHETIC"), "SYNTHETIC_"
    return (input_dir or os.path.join(ANALYSIS, "input")), os.path.join(ANALYSIS, "output"), ""


def guard_mode(inp, indir, synthetic):
    """Real data never carries the word SYNTHETIC, and a synthetic run reads only SYNTHETIC_ files."""
    if not synthetic:
        for k, df in inp.items():
            for c in df.columns:
                if df[c].dtype == object and df[c].astype(str).str.contains("SYNTHETIC", case=False, na=False).any():
                    raise PipelineError(f"real run refused: the word SYNTHETIC appears in {k}.csv column {c}. "
                                        f"Synthetic data never enter a real run.")
        if "SYNTHETIC" in os.path.abspath(indir).upper():
            raise PipelineError(f"real run refused: the input folder {indir} has SYNTHETIC in its path.")


def load(indir, prefix, synthetic):
    inp = load_inputs(indir, prefix)
    guard_mode(inp, indir, synthetic)
    return inp


def cmd_corrections(args, silent=False):
    indir, outdir, prefix = paths(args.synthetic, args.input)
    os.makedirs(outdir, exist_ok=True)
    inp = load(indir, prefix, args.synthetic)
    jpath = os.path.join(outdir, f"{prefix}CORRECTIONS_RECORD.json")
    if os.path.exists(jpath):
        old = json.load(open(jpath))
        same = old.get("input_hash") == water_hashes(inp)
        if same and not args.force:
            if not silent:
                print(f"Corrections already fixed at {old['time_local']}; inputs unchanged; record not rewritten.")
            return old
        if not args.force:
            raise PipelineError(f"A corrections record from {old['time_local']} exists and the water inputs have changed since. "
                                f"The record is not overwritten silently. If the change is a typing correction to session 1, "
                                f"rerun with --force: the old record is kept as superseded and the new time is stamped.")
        stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        for ext in ("json", "md"):
            src = os.path.join(outdir, f"{prefix}CORRECTIONS_RECORD.{ext}")
            if os.path.exists(src) and args.synthetic:
                os.remove(src)          # a synthetic record is rebuilt freely; a real one is always kept
            elif os.path.exists(src):
                os.rename(src, os.path.join(outdir, f"{prefix}CORRECTIONS_RECORD_superseded_{stamp}.{ext}"))
    rec, dfB, agg = compute_corrections(inp, args.offset_rule)
    mpath, jpath = write_corrections(rec, outdir, args.synthetic)
    print(f"Corrections written: {mpath}")
    return json.load(open(jpath))


def cmd_reduce(args):
    indir, outdir, prefix = paths(args.synthetic, args.input)
    mpath = os.path.join(outdir, f"{prefix}CORRECTIONS_RECORD.md")
    jpath = os.path.join(outdir, f"{prefix}CORRECTIONS_RECORD.json")
    if not (os.path.exists(mpath) and os.path.exists(jpath)):
        raise PipelineError("REFUSED: no corrections record. The four corrections (Section 4.11) must be computed from the calibration "
                            f"and the water session and written to {mpath} before any suspension session is reduced. "
                            "Run the 'corrections' command first.")
    rec = json.load(open(jpath))
    if bool(rec.get("synthetic")) != bool(args.synthetic):
        raise PipelineError("REFUSED: the corrections record and this run differ in SYNTHETIC status.")
    inp = load(indir, prefix, args.synthetic)
    if rec["input_hash"] != water_hashes(inp):
        raise PipelineError("REFUSED: the water inputs (calibration rows, session 1 row, session 1 blocks) have changed since the "
                            f"corrections record of {rec['time_local']} was written. A record cannot be edited by changing its inputs. "
                            "If this is a typing correction, rerun 'corrections --force'; the old record is kept as superseded.")
    res = reduce_campaign(inp, rec, args.synthetic)
    slots = write_outputs(res, rec, outdir, args.synthetic)
    print(f"Reduced {len(res['sessions'])} session(s); {len(slots.items)} slots -> {os.path.join(outdir, prefix + 'slots.json')}")
    return res, rec


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["corrections", "reduce", "all", "synthetic", "test"])
    ap.add_argument("--input")
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--reps", type=int, default=400)
    ap.add_argument("--offset-rule", dest="offset_rule", choices=["always", "threshold"], default="always")
    args = ap.parse_args()
    try:
        if args.command == "corrections":
            cmd_corrections(args)
        elif args.command == "reduce":
            cmd_reduce(args)
        elif args.command == "all":
            cmd_corrections(args)
            cmd_reduce(args)
        elif args.command == "synthetic":
            import make_synthetic
            make_synthetic.build_files(os.path.join(ANALYSIS, "synthetic"), seed=20261123)
            args.synthetic = True
            args.input = None
            args.force = True
            cmd_corrections(args)
            cmd_reduce(args)
        elif args.command == "test":
            import run_tests
            sys.exit(run_tests.main(['--reps', str(args.reps)]))
    except PipelineError as e:
        print(f"\nPIPELINE STOPPED: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
