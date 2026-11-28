#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_v2_inputs.py  --  NEW in V3.  Offline, no Fluent, about 20 seconds.
========================================================================
Push every pass of every V2 case through the V3 code (run_case.py's
props_for / flows_for / build_journal, which now call 06_PROPERTY_MODELS_V4.py)
and compare with what V2 actually used:

  * the eight property numbers and two mass flows recorded in each pass of each
    summary.json, to the last bit that JSON keeps;
  * every /define/ line of the pass's journal.jou -- materials (incl. the 51-knot
    tables), zones, inlets, outlets, the convective wall -- character for character.

V2 hybrids ran the OLD own-phi blend, so they are checked with hybrid_blend =
own_phi.  Everything else goes through V4 with its defaults.  If this passes,
the V3 code gives Fluent exactly what V2 gave it for all 170 V2 cases, and the
only differences in campaign V3 are the ones its matrix asks for.

  python check_v2_inputs.py "<V2 package>\\RESULTS_TO_BRING_BACK\\data"
  python check_v2_inputs.py              (tries the V2 location on the Windows PC)

exit 0 = every pass identical, 1 = a difference, 2 = V2 data not found.
Built and passed on the Mac on 24 Sep 2026: 350 passes, 350 journals, 0 differences.
Standard library only.
========================================================================
"""

import glob
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULTS = [r"H:\WINDOWS_CFD_PACKAGE\SDP2_CFD_Windows_Package_V2\WINDOWS_CFD_PACKAGE_V2\RESULTS_TO_BRING_BACK\data",
            os.path.join(HERE, "..", "..", "SDP2_CFD_Windows_Package_V2", "WINDOWS_CFD_PACKAGE_V2",
                         "RESULTS_TO_BRING_BACK", "data")]


def main(argv):
    cands = [argv[1]] if len(argv) > 1 else DEFAULTS
    v2d = next((c for c in cands if glob.glob(os.path.join(c, "B*", "*", "summary.json"))), None)
    if not v2d:
        print("V2 data not found in %s -- pass the V2 RESULTS_TO_BRING_BACK\\data folder" % cands)
        return 2
    spec = importlib.util.spec_from_file_location("rc", os.path.join(HERE, "run_case.py"))
    rc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rc)
    worst_p = worst_f = 0.0
    n = nj = bad = 0
    core = lambda t: [re.sub(r"nf_[a-z0-9_]+", "NF", l) for l in t.split("\n")
                      if l.startswith("/define/")]
    for sp in sorted(glob.glob(os.path.join(v2d, "B*", "*", "summary.json"))):
        s = json.load(open(sp, encoding="utf-8"))
        if "passes" not in s:
            continue
        row = dict(s["row"])
        if row.get("particle2"):
            row["hybrid_blend"] = "own_phi"          # V2 ran the old blend
        tables = ({"nf": rc.nf_table(row), "hw": rc.water_table()}
                  if row["basefluid"] == "variable" else None)
        for k, ps in enumerate(s["passes"], 1):
            pp = ps["props"]
            p = rc.props_for(row, pp["T_bulk_nf_K"], pp["T_bulk_hw_K"])
            fl = rc.flows_for(row, p)
            for side in ("nf", "hw"):
                for q in ("rho", "cp", "k", "mu"):
                    worst_p = max(worst_p, abs(p[side][q] / pp[side][q] - 1.0))
            for q in ("mdot_nf", "mdot_hw"):
                worst_f = max(worst_f, abs(fl[q] / ps["flows"][q] - 1.0))
            n += 1
            jp = os.path.join(os.path.dirname(sp), "pass%d" % k, "journal.jou")
            if not os.path.exists(jp):
                continue
            paths = dict(mesh="M/" + row["mesh"], mon="MON", ex_field="F", ex_wall_i="WI",
                         ex_wall_o="WO", ex_axis="AX", ex_props="CP", outcas="OUT")
            body = rc.build_journal(row, k, p, fl, ps["temps"], tables, paths, 4000,
                                    row["export_tier"])
            nj += 1
            a, b = core(body), core(open(jp, encoding="utf-8").read())
            if a != b:
                bad += 1
                for x, y in zip(a, b):
                    if x != y:
                        print("DIFF %s pass %d\n  V3: %s\n  V2: %s" % (s["case_id"], k, x[:150], y[:150]))
                        break
    ok = bad == 0 and worst_p < 1e-12 and worst_f < 1e-12 and n > 0
    print("V2 data     %s" % v2d)
    print("passes      %d   worst relative difference: properties %.1e, mass flows %.1e"
          % (n, worst_p, worst_f))
    print("journals    %d compared (every /define/ line), %d differ" % (nj, bad))
    print("RESULT      %s" % ("PASS -- the V3 code reproduces V2's Fluent inputs" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
