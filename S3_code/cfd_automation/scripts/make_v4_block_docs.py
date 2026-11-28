#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_v4_block_docs.py  --  campaign V4.  NEW in V4 (V3's make_v3_block_docs.py, generalised).
========================================================================
Writes RESULTS_TO_BRING_BACK/docs/RESULTS_<BLOCK>.md, one per block, with
every table computed from the CSVs:

  python make_v4_block_docs.py            every block that has data
  python make_v4_block_docs.py --block T  just one

Two traps, both of which have bitten this project (V2 lesson 11, V3 D-203):
  * a table typed by hand drifts from the data;
  * a document a script overwrites loses anything typed into it.
So the NUMBERS come from here, and YOUR WORDS go in docs/notes/<BLOCK>_NOTES.md,
which this script includes verbatim and never writes.  Each notes file must
have an "## Open questions" section; check_docs.py fails a document without one.

No percent-operator formatting of prose anywhere in this file (V3 07 s2: the
percent-star and double-percent traps); numbers are formatted with format().

Standard library only.
========================================================================
"""
import argparse
import csv
import json
import os
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "RESULTS_TO_BRING_BACK")
if not os.path.isdir(RES) and os.path.isdir(os.path.join(PKG, "data")):
    RES = PKG                      # running from the copy inside the deliverable
DATA = os.path.join(RES, "data")
DOCS = os.path.join(RES, "docs")
NOTES = os.path.join(DOCS, "notes")
MATRIX = [os.path.join(PKG, "campaign", "campaign_matrix.csv"),
          os.path.join(RES, "campaign", "campaign_matrix.csv")]

BLOCKS = {
    "R": ("RESULTS_R_REGRESSION.md", "regression against V2 and V3",
          "Does the V4 code still produce V2's and V3's numbers? This is the hard stop: if R fails, "
          "every later case inherits the difference."),
    "C": ("RESULTS_C_CLEANUP.md", "the stopping-rule clean-up (F-285)",
          "What are the converged values of the three V3 hybrid rows that stopped early at the "
          "Re-2000 water flow, and of the water they are compared with?"),
    "T": ("RESULTS_T_TIO2_LOADING.md", "TiO2 loading sweep, 1 to 15 %",
          "How much h, heat duty and pressure drop does TiO2 at 1, 2, 5, 10 and 15 % give at the rig's "
          "flows, dispersed (Brinkman) and aggregated (kd_agg3)? Is 1-2 % worth buying for the rig?"),
    "D": ("RESULTS_D_DESIGN_MAP.md", "design map for a generic nanofluid",
          "Which combinations of conductivity rise and viscosity rise beat water at the same pumping "
          "power in this exchanger?"),
    "P": ("RESULTS_P_TWO_PHASE.md", "two-phase (mixture model) check",
          "With its mixture properties matched to set B, does Fluent's mixture model give the "
          "single-phase answer?"),
}
LABELS = ("Every h and Nu is BULK-MEAN (T_b = (T_in + T_out)/2). eqV = equal volumetric flow with "
          "the V2 water case of that flow; eqW = equal pumping power (water's ln h against ln W "
          "interpolated at the row's own W; extrap = beyond water's range).")


def rows(name):
    p = os.path.join(DATA, name)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def matrix_rows():
    for p in MATRIX:
        if os.path.exists(p):
            with open(p, encoding="utf-8", newline="") as fh:
                return list(csv.DictReader(fh))
    return []


def F(r, k, d=None):
    v = r.get(k)
    if v in (None, "", "NaN", "nan"):
        return d
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def fmt(v, spec):
    """A number for a table cell; pending when missing (never NaN)."""
    if v is None:
        return "pending"
    try:
        return format(float(v), spec)
    except (TypeError, ValueError):
        return str(v)


def table(recs, cols):
    """cols = [(header, key, spec or None)]"""
    out = ["| " + " | ".join(c[0] for c in cols) + " |", "|" + "---|" * len(cols)]
    if not recs:
        out.append("| pending: no rows yet |" + " |" * (len(cols) - 1))
        return out
    for r in recs:
        cells = []
        for _, key, spec in cols:
            v = r.get(key)
            if spec:
                cells.append(fmt(F(r, key), spec))
            else:
                cells.append("pending" if v in (None, "", "NaN") else str(v))
        out.append("| " + " | ".join(cells) + " |")
    return out


def summary_of(r):
    p = r.get("summary_json", "") or ""
    for base in (RES, PKG):
        q = os.path.join(base, p)
        if p and os.path.exists(q):
            return json.load(open(q, encoding="utf-8"))
    return None


def gate_report(block_rows):
    """Every gate outcome across a block, counted. N/A is never 'passed'."""
    passed, na, failed, warned = {}, {}, [], []
    for r in block_rows:
        j = summary_of(r)
        if not j:
            continue
        for g in j.get("gates", []):
            key = g["id"] + " " + g["name"]
            if g.get("na"):
                na[key] = na.get(key, 0) + 1
            elif g.get("pass"):
                passed[key] = passed.get(key, 0) + 1
            elif g.get("hard"):
                failed.append((r["case_id"], key, g.get("value")))
            else:
                warned.append((r["case_id"], key, g.get("value")))
    out = ["| gate | outcome |", "|---|---|"]
    for k in sorted(passed):
        out.append("| " + k + " | pass on " + str(passed[k]) + " cases |")
    for k in sorted(na):
        out.append("| " + k + " | **N/A** on " + str(na[k]) + " cases (never recorded as passed) |")
    for cid, k, v in failed:
        out.append("| " + k + " | **FAIL** (hard) on `" + cid + "`, value " + str(v) + " |")
    soft = {}
    for cid, k, v in warned:
        soft.setdefault(k, []).append(cid + " (" + fmt(v, ".2e") + ")")
    for k in sorted(soft):
        out.append("| " + k + " | soft flag on " + str(len(soft[k])) + " cases: "
                   + ", ".join("`" + x.split(" (")[0] + "` (" + x.split(" (")[1] for x in soft[k]) + " |")
    if len(out) == 2:
        out.append("| pending | no summary.json read yet |")
    return out


def head(block, blk, planned):
    fname, title, question = BLOCKS[block]
    n_run = len(blk)
    npass = sum(1 for r in blk if r.get("status") == "PASS")
    nbad = n_run - npass
    secs = sum(F(r, "wall_clock_total_s", 0.0) for r in blk)
    st = sorted({r.get("prop_status") or "" for r in blk})
    ran = {r["case_id"] for r in blk}
    cut = [m["case_id"] for m in planned if m["case_id"] not in ran]
    return [
        "# RESULTS -- block " + block + ": " + title, "",
        "**" + question + "**", "",
        "Generated by `scripts/make_v4_block_docs.py` from the campaign CSVs. Do not hand-edit it: "
        "the agent's own words are in `docs/notes/" + block + "_NOTES.md`, included at the end.", "",
        LABELS, "",
        "| | |", "|---|---|",
        "| cases planned / run / PASS / not PASS | " + " / ".join(str(x) for x in (len(planned), n_run, npass, nbad)) + " |",
        "| solver time | " + fmt(secs / 3600.0, ".2f") + " h (" + fmt(secs / max(1, n_run), ".0f") + " s mean) |",
        "| property status | " + (", ".join("`" + s + "`" for s in st if s) or "pending") + " |",
        "| not run (cut or pending) | " + (str(len(cut)) + ": " + ", ".join("`" + c + "`" for c in cut[:8])
                                         + (" ..." if len(cut) > 8 else "") if cut else "none") + " |", "",
    ]


def flags_for(block):
    fl = [x for x in rows("V4_EXPECTED_RANGES.csv") if x.get("block") == block]
    bad = [x for x in fl if x.get("verdict") == "FLAG"]
    out = ["## Sanity windows (00_PROTOCOL.md s6)", "",
           str(len(fl)) + " checks on this block, " + str(len(bad)) + " outside their window. A flag is "
           "reported, never adjusted.", ""]
    if bad:
        out += table(bad, [("case", "case_id", None), ("quantity", "quantity", None),
                           ("value", "value", ".4f"), ("lo", "lo", ".4f"), ("hi", "hi", ".4f"),
                           ("window", "window", None)])
        out.append("")
    return out


def notes(block):
    p = os.path.join(NOTES, block + "_NOTES.md")
    out = ["## The agent's notes (docs/notes/" + block + "_NOTES.md, verbatim)", ""]
    if os.path.exists(p) and open(p, encoding="utf-8").read().strip():
        out.append(open(p, encoding="utf-8").read().strip())
    else:
        out.append("pending: the notes file docs/notes/" + block + "_NOTES.md has not been written. "
                   "It must hold what was flagged, what was decided, and an Open questions section.")
    out.append("")
    return out


# ----------------------------------------------------------------------
def body_R():
    reg = rows("V4_REGRESSION.csv")
    verdict = "PASS" if (len(reg) == 3 and all(r.get("verdict") == "PASS" for r in reg)) else \
        ("FAIL" if any(r.get("verdict") == "FAIL" for r in reg) else "pending (incomplete)")
    return ["## The verdict: " + verdict, "",
            "Tolerance 0.1 % in h, Nu, Q and dP. The V4 journals differ from the twins' only in the "
            "iteration cap (6000) and the stability run (300), so agreement to about 1e-4 % is expected, "
            "not bit-exactness.", ""] + \
        table(reg, [("case", "case_id", None), ("twin", "twin", None), ("verdict", "verdict", None),
                    ("h diff %", "h_diff_pct", "+.5f"), ("Nu diff %", "Nu_diff_pct", "+.5f"),
                    ("Q diff %", "Q_diff_pct", "+.5f"), ("dP diff %", "dP_diff_pct", "+.5f"),
                    ("T_wall diff K", "T_wall_diff_K", "+.5f")]) + ["", "Absolute values:", ""] + \
        table(reg, [("case", "case_id", None), ("h V4", "h_V4", ".4f"), ("h twin", "h_twin", ".4f"),
                    ("Nu V4", "Nu_V4", ".6f"), ("Nu twin", "Nu_twin", ".6f"), ("Q V4 W", "Q_V4", ".4f"),
                    ("Q twin W", "Q_twin", ".4f"), ("dP V4 Pa", "dP_V4", ".4f"), ("dP twin Pa", "dP_twin", ".4f")]) + [""]


def body_C():
    c = rows("V4_C_CLEANUP.csv")
    return ["## The clean values", "",
            "Stability run 3000 iterations, gate G21 (inner-wall drift < 2e-4 K per 100 iterations) HARD. "
            "dh in %, BULK-MEAN, at the flow basis of the V3 row (eqQ = equal volumetric, eqM = equal "
            "mass flow). The V3 pass-1 values are the ones D-193 said to use meanwhile (+0.688 / +0.377 "
            "/ -0.072).", ""] + \
        table(c, [("case", "case_id", None), ("status", "status", None), ("what", "what", None),
                  ("wall drift K/100 it", "wall_drift_K_100it", ".2e"),
                  ("dh vs C water", "dh_pct_vs_C_water", "+.4f"), ("dh vs V2 water", "dh_pct_vs_V2", "+.4f"),
                  ("V3 final", "dh_pct_V3_final", "+.4f"), ("V3 pass 1", "dh_pct_V3_pass1", "+.4f"),
                  ("clean - pass 1 (pts)", "clean_minus_pass1_pts", "+.4f"),
                  ("parents' mean (V3)", "parents_mean_dh_pct_V3", "+.4f"),
                  ("clean - parents (pts)", "clean_minus_parents_mean_pts", "+.4f")]) + \
        ["", "The water row's own comparison with V2 (dh, dNu, dQ, ddP in %):", ""] + \
        table([x for x in c if x.get("what") == "water, clean"],
              [("case", "case_id", None), ("dh", "dh_pct_vs_V2", "+.5f"), ("dNu", "dNu_pct_vs_V2", "+.5f"),
               ("dQ", "dQ_pct_vs_V2", "+.5f"), ("ddP", "ddP_pct_vs_V2", "+.5f"),
               ("wall drift K/100 it", "wall_drift_K_100it", ".2e")]) + [""]


def body_T():
    piv = rows("V4_T_PIVOT.csv")
    t = rows("V4_T_LOADING.csv")
    fl = ("400", "800", "1200", "1600", "2000")
    return ["## dh at equal volumetric flow, by loading, viscosity rule and water flow (%)", "",
            "SENSITIVITY: TiO2's properties are placeholders and the viscosity rule is an assumption.", ""] + \
        table(piv, [("phi %", "phi_pct", ".0f"), ("mu rule", "mu_rule", None), ("mu_r", "mu_r", ".3f")]
              + [("Re" + f + " flow", "dh_eqV_Re" + f, "+.3f") for f in fl]) + \
        ["", "## Heat duty and pumping at the rig's middle flow (the Re-1200 water flow)", ""] + \
        table(piv, [("phi %", "phi_pct", ".0f"), ("mu rule", "mu_rule", None),
                    ("dh eqV %", "dh_eqV_Re1200", "+.3f"), ("dQ eqV %", "dQ_eqV_Re1200", "+.3f"),
                    ("dh eqW %", "dh_eqW_Re1200", "+.3f")]) + \
        ["", "## Every row", ""] + \
        table(t, [("case", "case_id", None), ("Re_actual", "Re_actual", ".1f"), ("mu_r", "mu_r", ".3f"),
                  ("dh eqV %", "dh_pct_eqV", "+.3f"), ("law %", "law_dh_pct", "+.3f"),
                  ("dQ eqV %", "dQ_pct_eqV", "+.3f"), ("dP ratio", "dP_ratio", ".4f"),
                  ("pump ratio", "pump_ratio", ".4f"), ("dh eqW %", "dh_pct_eqW", "+.3f"),
                  ("eqW", "eqW_how", None), ("G21", "G21", None)]) + [""]


def body_D():
    wc = rows("V4_D_WATER_CHECK.csv")
    dm = rows("V4_D_DESIGN_MAP.csv")
    be = rows("V4_D_BREAKEVEN.csv")
    ok = "PASS" if (len(wc) == 5 and all(x.get("verdict") == "PASS" for x in wc)) else \
        ("FAIL" if any(x.get("verdict") == "FAIL" for x in wc) else "pending (incomplete)")
    return ["## The built-in water check: " + ok, "",
            "GENERIC(1, 1, 1, 1) is water exactly. The five rows must reproduce V2 water to 0.1 % in h, "
            "Nu, Q and dP.", ""] + \
        table(wc, [("case", "case_id", None), ("verdict", "verdict", None), ("h %", "h_diff_pct", "+.5f"),
                   ("Nu %", "Nu_diff_pct", "+.5f"), ("Q %", "Q_diff_pct", "+.5f"), ("dP %", "dP_diff_pct", "+.5f"),
                   ("wall drift K/100 it", "wall_drift_K_100it", ".2e")]) + \
        ["", "## Break-even viscosity ratio", "",
         "For each k_r and water flow: the mu_r at which h at equal pumping power equals water's. "
         "Interpolated in ln mu_r between the solved mu_r; EXTRAPOLATED when not bracketed.", ""] + \
        table(be, [("k_r", "k_r", ".2f"), ("flow", "flow", None), ("break-even mu_r", "breakeven_mu_r", ".3f"),
                   ("note", "note", None)]) + \
        ["", "## Every row (DESIGN-MAP)", ""] + \
        table(dm, [("case", "case_id", None), ("k_r", "k_r", ".2f"), ("mu_r", "mu_r", ".2f"),
                   ("Re_actual", "Re_actual", ".1f"), ("dh eqV %", "dh_pct_eqV", "+.3f"),
                   ("law %", "law_dh_pct", "+.3f"), ("dQ eqV %", "dQ_pct_eqV", "+.3f"),
                   ("dP ratio", "dP_ratio", ".4f"), ("dh eqW %", "dh_pct_eqW", "+.3f"),
                   ("eqW", "eqW_how", None), ("G21", "G21", None)]) + [""]


def body_P():
    p = rows("V4_P_TWO_PHASE.csv")
    return ["## Mixture model against its single-phase twin (fixed Re, set ours)", "",
            "ROBUSTNESS-CHECK. The particle phase carries EFFECTIVE k and mu so the mixture equals set B; "
            "G18 is the check that Fluent mixed them that way. At 40 nm and with gravity off the slip is "
            "expected to be negligible, so the expected answer is the twin's (00_PROTOCOL.md s6).", ""] + \
        table(p, [("case", "case_id", None), ("status", "status", None), ("twin", "twin", None),
                  ("dh %", "dh_pct_vs_twin", "+.4f"), ("dNu %", "dNu_pct_vs_twin", "+.4f"),
                  ("dQ %", "dQ_pct_vs_twin", "+.4f"), ("ddP %", "ddP_pct_vs_twin", "+.4f"),
                  ("G18 worst", "G18_mixture_props_worst", ".2e"),
                  ("vof max dev", "vof_max_dev_rel", ".2e"), ("slip max m/s", "slip_max_m_s", ".2e"),
                  ("phase export", "phase_export", None)]) + [""]


BODY = {"R": body_R, "C": body_C, "T": body_T, "D": body_D, "P": body_P}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--block", choices=sorted(BLOCKS))
    a = ap.parse_args(argv)
    allr = rows("ALL_RESULTS.csv")
    mat = matrix_rows()
    os.makedirs(DOCS, exist_ok=True)
    os.makedirs(NOTES, exist_ok=True)
    wrote = []
    for b in ([a.block] if a.block else list(BLOCKS)):
        blk = [r for r in allr if r.get("block") == b]
        planned = [m for m in mat if m.get("block") == b]
        if not blk:
            print("  block " + b + ": no rows in ALL_RESULTS.csv -- no document")
            continue
        d = head(b, blk, planned) + ["## Gates", ""] + gate_report(blk) + [""] + BODY[b]() + \
            flags_for(b) + notes(b)
        path = os.path.join(DOCS, BLOCKS[b][0])
        open(path, "w", encoding="utf-8").write("\n".join(d) + "\n")
        wrote.append(BLOCKS[b][0])
    print("wrote " + (", ".join(wrote) if wrote else "nothing") + " in " + DOCS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
