#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
probe_p_template.py  --  NEW in V4.  The block-P probe, automated.
========================================================================
Block P's journal (P_mixture_template.jou) holds TUI chains for Fluent's
mixture model that could not be run on the Mac.  V2's lesson (V2_HANDOFF
s4.3): probe a chain IN THE STATE PRODUCTION WILL USE -- take the real
journal, cut it after the command being probed, run it, read the prompts.
This script does exactly that, one PROBE section at a time.

  python probe_p_template.py --case P_our_TiO2_mix_p006_mB_Re800 --list
  python probe_p_template.py --case P_our_TiO2_mix_p006_mB_Re800 --upto 2
  python probe_p_template.py --case P_our_TiO2_mix_p006_mB_Re800 --upto all --iters 30

  --upto K    run the real pass-1 journal up to the END of PROBE section K,
              then /exit.  Fluent runs with exit-on-error ON, so the first
              wrong answer stops it; the transcript tail is printed.
  --upto all  the whole journal with a short solve (--iters, default 30,
              stability 5): a smoke test of every report, export and marker.

It writes only under <WORK_ROOT>/P_probe/<case_id>/ (never into
RESULTS_TO_BRING_BACK) and it uses ONE Fluent session, so never run it while
a batch is running.  Each probe takes about 30-60 s.

Edit scripts/P_mixture_template.jou between probes (TUI syntax only, never
a value).  When --upto all prints CASE COMPLETE and the property check says
all four columns match set B, block P is ready: run_batch.py --block P.

Standard library only.
========================================================================
"""
import argparse
import importlib.util
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("rc", os.path.join(HERE, "run_case.py"))
rc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rc)

MARK = re.compile(r"^; ---- PROBE (\d+)")


def build(row, iters, stab, workdir):
    tables = {"nf": rc.nf_table(row), "hw": rc.water_table()}
    tables["mix"] = rc.pm.mixture_tables(row)
    T_seed = float(row["T_bulk_seed_K"])
    T_hw_seed = float(row["T_hw_in_K"]) - rc.HW_SEED_DROP_K
    p = rc.props_for(row, T_seed, T_hw_seed)
    flows = rc.flows_for(row, p)
    temps = {"T_nf_out_bf": 2 * T_seed - float(row["T_nf_in_K"]),
             "T_hw_out_bf": 2 * T_hw_seed - float(row["T_hw_in_K"])}
    f = lambda n: os.path.join(workdir, n).replace("\\", "/")
    paths = dict(mesh=os.path.join(rc.MESH_DIR, row["mesh"]), jou=f("probe.jou"),
                 trn=f("probe.trn"), mon=f("monitors.out"), ex_field=f("field.txt"),
                 ex_wall_i=f("wall_inner.txt"), ex_wall_o=f("wall_outer.txt"),
                 ex_axis=f("axis.txt"), ex_props=f("cell_props.txt"), ex_phase=f("p_phase.txt"),
                 outcas=f("probe.cas.h5"))
    body = rc.build_journal_mixture(row, 1, p, flows, temps, tables, paths, iters, stab)
    return body, paths, tables


def sections(lines):
    out = []
    for i, l in enumerate(lines):
        m = MARK.match(l)
        if m:
            out.append((int(m.group(1)), i, l.strip()))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--upto", default=None, help="a PROBE section number, or 'all'")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--iters", type=int, default=30)
    ap.add_argument("--cores", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--fluent")
    a = ap.parse_args(argv)
    rows = {r["case_id"]: r for r in rc.load_rows()}
    if a.case not in rows or (rows[a.case].get("multiphase") or "") != "mixture":
        ap.error("--case must be a block-P (multiphase = mixture) row")
    row = dict(rows[a.case])
    workdir = os.path.join(rc.WORK_ROOT, "P_probe", row["case_id"])
    os.makedirs(workdir, exist_ok=True)
    full = a.upto == "all"
    body, paths, tables = build(row, a.iters if full else 1, 5 if full else 1, workdir)
    lines = body.split("\n")
    secs = sections(lines)
    if a.list or a.upto is None:
        for k, i, text in secs:
            print("  line %3d  %s" % (i + 1, text))
        print("\n%d PROBE sections.  Run with --upto K, then --upto all." % len(secs))
        return 0
    if not full:
        k = int(a.upto)
        nxt = [i for kk, i, _ in secs if kk == k + 1]
        cut = nxt[0] if nxt else len(lines)
        lines = lines[:cut] + ["/exit yes", ""]
    for stale in ("monitors.out", "field.txt", "wall_inner.txt", "wall_outer.txt", "axis.txt",
                  "cell_props.txt", "p_phase.txt", "probe.trn"):
        if os.path.exists(os.path.join(workdir, stale)):
            os.remove(os.path.join(workdir, stale))
    open(paths["jou"], "w", encoding="ascii", newline="\n").write("\n".join(lines))
    print("probe journal: %s  (%d lines, %s)" % (paths["jou"], len(lines),
                                                   "whole journal, short solve" if full
                                                   else "up to the end of PROBE %s" % a.upto))
    exe = rc.find_fluent(a.fluent)
    t0 = time.time()
    try:
        with open(paths["trn"], "w", encoding="utf-8") as fh:
            subprocess.run([exe, "2ddp", "-g", "-t%d" % a.cores, "-i", paths["jou"]],
                           stdout=fh, stderr=subprocess.STDOUT, cwd=workdir, timeout=a.timeout)
    except subprocess.TimeoutExpired:
        print("!! Fluent exceeded %d s -- killed. A prompt is probably waiting for an answer." % a.timeout)
    rc.kill_leftovers()
    txt = open(paths["trn"], encoding="utf-8", errors="replace").read()
    print("Fluent ran %.0f s.  Transcript: %s" % (time.time() - t0, paths["trn"]))
    errs = [l for l in txt.splitlines() if re.match(r"^\s*(Error|Warning)", l)]
    print("\n-- Error / Warning lines (%d) --" % len(errs))
    for l in errs[:20]:
        print("   " + l)
    print("\n-- last 45 transcript lines --")
    for l in txt.splitlines()[-45:]:
        print("   " + l[:160])
    if full:
        ok = "==== CASE COMPLETE ====" in txt
        print("\nCASE COMPLETE marker: %s" % ("FOUND" if ok else "MISSING"))
        chk = rc.check_pwl(paths["ex_props"], tables)
        print("G18 mixture properties vs set B: %s" % (chk if chk else "cell_props.txt not written"))
        print("phase export: %s" % rc.mixture_post(paths["ex_phase"], float(row["phi"])))
        r = rc.parse(paths["trn"])
        print("parsed: T_wall %s  T_nf_out %s  Q_wall %s  P_in %s  mdot_pre %s  iterations %s"
              % (r.get("T_wall"), r.get("T_nf_out"), r.get("Q_wall"), r.get("P_in"),
                 r.get("mdot_pre"), r.get("iterations")))
        missing = [k for k in ("T_wall", "T_wall_o", "T_nf_out", "T_nf_in", "T_hw_out", "T_hw_in",
                               "P_in", "P_out", "U_in", "Q_wall", "area_inner", "mdot_pre")
                   if r.get(k) is None]
        print("parse gaps: %s" % (missing or "none -- every quantity run_case needs was read"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
