#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
collect_results.py  --  campaign V2, with the campaign-V3 changes marked "# V3:"
========================================================================
Rebuild every master table from the per-case summary.json files.
Idempotent: it never appends, it rebuilds. Run it whenever you like.

  Senior Design Project 2, Yanbu Industrial College -- 23 September 2026
  V3 (24 Sep 2026): reads the V3 blocks (R H E S1 S2 EM M), carries the new matrix
  columns and Re_actual, pairs each case with its ref_case_id (a V3 case, or a
  V2 case from reference/V2_ALL_RESULTS.csv), and writes failures.csv with a
  header row even when there are no failures.
  V4 (30 Sep 2026): every change marked "# V4:".  ref_source is V2 | V3 | V4 (V3 =
  reference/V3_ALL_RESULTS.csv, V4 = this campaign); the V4 matrix columns, the
  stopping rule that ran, gate G21's wall drift and block P's phase numbers travel
  into ALL_RESULTS.csv; MODEL_COMPARISON.csv keeps its header when empty.

WRITES (03_DATA_SPEC.md §5)
  data/ALL_RESULTS.csv        one row per case, every input and output
  data/CAMPAIGN_SUMMARY.csv   the 20 columns a plot needs
  data/MODEL_COMPARISON.csv   ONE ROW PER A/B PAIR -- the analysis table.
                              gap_Nu_pts is the campaign's headline number
  data/failures.csv           every FAIL/ERROR with its gate and reason

Numbers are written with at least 10 significant figures (03_DATA_SPEC §2):
the team rounds when it plots; rounded data cannot be un-rounded.
========================================================================
"""

import csv
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)

# These scripts ship in two places: the package's own scripts/ and the copy
# inside RESULTS_TO_BRING_BACK/scripts/. Resolve the results root for both, so
# the copy cannot silently find no data and report "nothing to do".
RES = os.path.join(PKG, "RESULTS_TO_BRING_BACK")
if not os.path.isdir(RES) and os.path.isdir(os.path.join(PKG, "data")):
    RES = PKG
DATA = os.path.join(RES, "data")
# V3: the V2 results that H, E and R rows are compared against. Looked for beside the package and
# V3: beside the returned results, so the copy in RESULTS_TO_BRING_BACK/scripts works too (V2 lesson 10).
V2_CANDIDATES = [os.path.join(PKG, "reference", "V2_ALL_RESULTS.csv"),  # V3
                 os.path.join(RES, "reference", "V2_ALL_RESULTS.csv")]  # V3
V3_CANDIDATES = [os.path.join(PKG, "reference", "V3_ALL_RESULTS.csv"),  # V4: R2 and C compare with V3
                 os.path.join(RES, "reference", "V3_ALL_RESULTS.csv")]  # V4


def load():
    out = []
    for p in sorted(glob.glob(os.path.join(DATA, "*", "*", "summary.json"))):  # V3: blocks R H E S1 S2 EM M, not B*
        if os.path.basename(os.path.dirname(os.path.dirname(p))) == "grid_check":  # V3: --mesh runs stay out, as in V2
            continue  # V3
        try:
            s = json.load(open(p, encoding="utf-8"))
            s["_path"] = os.path.relpath(p, PKG).replace("\\", "/")
            out.append(s)
        except (OSError, ValueError) as e:
            print("  !! unreadable %s: %s" % (p, e))
    return out


def flat(s):
    row = s.get("row", {})
    base = {"case_id": s.get("case_id"), "status": s.get("status"),
            "block": row.get("block"), "block_name": row.get("block_name"),
            "set": row.get("set"), "fluid": row.get("fluid"),
            "particle": row.get("particle"), "phi": row.get("phi"),
            "particle2": row.get("particle2"), "phi2": row.get("phi2"),
            "dp_nm": row.get("dp_nm"), "shape": row.get("shape"),
            "prop_model": row.get("prop_model"),
            "mu_model_override": row.get("mu_model_override"),
            "basefluid": row.get("basefluid"), "Re": row.get("Re_inner"),
            "Re_annulus": row.get("Re_annulus"), "T_nf_in_K": row.get("T_nf_in_K"),
            "T_hw_in_K": row.get("T_hw_in_K"), "mesh": row.get("mesh"),
            "bore_m": row.get("bore_m"), "outer_wall": row.get("outer_wall"),
            "export_tier": row.get("export_tier"), "prop_status": row.get("prop_status"),
            "priority": row.get("priority"),  # V3
            # V3: the new matrix columns travel with every row
            "hybrid_blend": row.get("hybrid_blend"), "shape2": row.get("shape2"),  # V3
            "cp_rule_override": row.get("cp_rule_override"),  # V3
            "mdot_override_kg_s": row.get("mdot_override_kg_s"), "flow_basis": row.get("flow_basis"),  # V3
            "v2_twin_case_id": row.get("v2_twin_case_id"), "ref_case_id": row.get("ref_case_id"),  # V3
            "ref_source": row.get("ref_source"),  # V3
            "notes": row.get("notes"),  # V3
            # V4: the V4 matrix columns travel with every row
            "mu_rule_override": row.get("mu_rule_override"),  # V4
            "k_ratio": row.get("k_ratio"), "mu_ratio": row.get("mu_ratio"),  # V4: GENERIC (block D)
            "rho_ratio": row.get("rho_ratio"), "cp_ratio": row.get("cp_ratio"),  # V4
            "multiphase": row.get("multiphase"), "stability_iters": row.get("stability_iters"),  # V4
            "v3_twin_case_id": row.get("v3_twin_case_id"),  # V4
            "summary_json": s.get("_path")}
    if s.get("status") == "ERROR":
        base["reason"] = s.get("reason")
        return base
    f, last = s["final"], s["passes"][-1]
    g = {x["id"]: x for x in s["gates"]}
    base.update({
        "hard_fail": " ".join(s.get("hard_fail", [])), "soft_fail": " ".join(s.get("soft_fail", [])),
        "passes": len(s["passes"]), "last_shift_K": last["shift_K"],
        "iter_converged_last": last["iter_converged"], "iter_total": s.get("iter_total"),
        "wall_clock_total_s": s.get("wall_clock_total_s"),
        "shape_m": last["props"]["nf"].get("m"), "psi": last["props"]["nf"].get("psi"),
        "k_model": last["props"]["nf"].get("k_model"),
        "mu_model": last["props"]["nf"].get("mu_model"),
        "cp_rule": last["props"]["nf"].get("cp_rule"),
        "rho_nf": f["rho_nf"], "cp_nf": f["cp_nf"], "k_nf": f["k_nf"], "mu_nf": f["mu_nf"],
        "k_source": f["k_source"],
        "mdot_nf": last["flows"]["mdot_nf"], "mdot_hw": last["flows"]["mdot_hw"],
        "V_mean_m_s": f["V_mean"], "Pr": f["Pr"], "Gz": f["Gz"], "Re_m_Pr_n": f["Re_m_Pr_n"],
        "Re_check": f["Re_check"],
        "Re_actual": f.get("Re_actual", f["Re_check"]),  # V3: Re at the solved bulk (an OUTPUT on fixed-mdot rows)
        "T_nf_out_K": f["T_out"], "T_bulk_nf_K": f["T_bulk"], "T_wall_i_K": f["T_wall"],
        "dT_wall_bulk_K": f["dT_wall_bulk"], "dT_lm_K": f["dT_lm_K"],
        "T_hw_out_K": f["T_hw_out"], "T_bulk_hw_K": f["T_bulk_hw"], "T_wall_o_K": f["T_wall_o"],
        "T_pvc_K": f.get("T_pvc"), "Q_W": f["Q"], "Q_pvc_W": f.get("Q_pvc_W"),
        "h_W_m2K": f["h"], "Nu": f["Nu"],
        "h_ref_inlet_W_m2K": f["h_ref_inlet"], "Nu_ref_inlet": f["Nu_ref_inlet"],
        "h_lmtd_W_m2K": f["h_lmtd"], "Nu_lmtd": f["Nu_lmtd"],
        "h_o_W_m2K": f["h_o"], "Nu_o": f["Nu_o"],
        "dP_Pa": f["dP"], "dP_HP_Pa": f["dP_HP"], "dP_over_HP": f["dP_over_HP"],
        "f": f["f"], "fRe": f["fRe"], "pump_W": f["pump_W"], "dP_hw_Pa": f["dP_hw"],
        "LMTD_K": f["LMTD"], "U_i_W_m2K": f["U_i"], "effectiveness": f["eff"],
        "NTU": f["NTU"], "C_r": f["C_r"],
        "energy_imbalance_pct": f["imbalance_pct"], "energy_imbalance_hw_pct": f["imbalance_hw_pct"],
        "T_out_drift_100it_K": g.get("G05", {}).get("value"),
        "T_wall_drift_100it_K": g.get("G21", {}).get("value"),  # V4: gate G21 (F-285)
        "G21_hard": g.get("G21", {}).get("hard"),  # V4
        "stability_iters_ran": (s.get("stopping_rule") or {}).get("stability_iters"),  # V4: CLI override shows here
        "iter_cap_ran": (s.get("stopping_rule") or {}).get("iter_cap"),  # V4
        "mixture_reported": (s.get("mixture") or {}).get("reported"),  # V4: block P
        "vof_min": (s.get("mixture") or {}).get("vof_min"),  # V4
        "vof_max": (s.get("mixture") or {}).get("vof_max"),  # V4
        "vof_max_dev_rel": (s.get("mixture") or {}).get("vof_max_dev_rel"),  # V4
        "slip_max_m_s": (s.get("mixture") or {}).get("slip_max_m_s"),  # V4
        "pwl_worst_err": (s.get("pwl_check") or {}).get("worst_fractional_error"),
        "delta_T_exit_m": (s.get("local_checks") or {}).get("delta_T_exit_m"),
        "Q_axial_copper_max_W": (s.get("local_checks") or {}).get("Q_axial_copper_max_W"),
        "Nu_hausen": f["Nu_hausen"], "Nu_sieder_tate": f["Nu_sieder_tate"], "Nu_shah": f["Nu_shah"],
        "lmtd_vs_hausen_pct": (f["Nu_lmtd"] / f["Nu_hausen"] - 1) * 100,
        "lmtd_vs_sieder_tate_pct": (f["Nu_lmtd"] / f["Nu_sieder_tate"] - 1) * 100,
        "lmtd_vs_shah_pct": (f["Nu_lmtd"] / f["Nu_shah"] - 1) * 100,
        "field_stride": s.get("field_stride"),
        "fluent": (s.get("provenance") or {}).get("fluent"),
        "run_case_sha": (s.get("provenance") or {}).get("run_case_sha256_16"),
    })
    return base


def water_key(r):
    return (r.get("set"), r.get("Re"), r.get("T_hw_in_K"), r.get("basefluid"),  # V3
            r.get("mesh"), r.get("mdot_override_kg_s") or "")  # V3: never pair across meshes or flow settings


def add_ratios(rows):
    water = {water_key(r): r for r in rows
             if (r.get("particle") in (None, "", "none")) and r.get("status") == "PASS"}
    for r in rows:
        w = water.get(water_key(r))
        for k in ("Nu_ratio", "h_ratio", "dP_ratio", "pump_ratio", "dNu_pct", "dh_pct",
                  "ddP_pct", "water_case_id"):
            r[k] = None
        if not w or r.get("status") != "PASS" or r is w:
            if r is w:
                r.update({"Nu_ratio": 1.0, "h_ratio": 1.0, "dP_ratio": 1.0, "pump_ratio": 1.0,
                          "dNu_pct": 0.0, "dh_pct": 0.0, "ddP_pct": 0.0,
                          "water_case_id": w["case_id"]})
            continue
        r["water_case_id"] = w["case_id"]
        r["Nu_ratio"] = r["Nu"] / w["Nu"]
        r["h_ratio"] = r["h_W_m2K"] / w["h_W_m2K"]
        r["dP_ratio"] = r["dP_Pa"] / w["dP_Pa"]
        r["pump_ratio"] = r["pump_W"] / w["pump_W"]
        r["dNu_pct"] = (r["Nu_ratio"] - 1) * 100
        r["dh_pct"] = (r["h_ratio"] - 1) * 100
        r["ddP_pct"] = (r["dP_ratio"] - 1) * 100


def model_pairs(rows):
    """One row per model_A / model_B pair: same block, set, fluid, phi, shape, Re."""
    key = lambda r: (r.get("block"), r.get("set"), r.get("fluid"), r.get("particle"),
                     r.get("phi"), r.get("shape"), r.get("Re"), r.get("T_hw_in_K"),
                     r.get("mu_model_override"), r.get("mesh"),  # V3
                     r.get("mdot_override_kg_s") or "")  # V3: mesh and flow setting in the pair key
    wat = {r["case_id"]: r for r in rows}
    A = {key(r): r for r in rows if r.get("prop_model") == "model_A" and r.get("status") == "PASS"}
    B = {key(r): r for r in rows if r.get("prop_model") == "model_B" and r.get("status") == "PASS"}
    out = []
    for k in sorted(set(A) & set(B), key=lambda t: tuple(str(x) for x in t)):
        a, b = A[k], B[k]
        row = {"pair_id": "%s__%s" % (a["case_id"], b["case_id"]),
               "block": a["block"], "set": a["set"], "fluid": a["fluid"],
               "particle": a["particle"], "phi": a["phi"], "shape": a["shape"],
               "mu_model_override": a["mu_model_override"],
               "Re_inner": a["Re"], "T_hw_in_K": a["T_hw_in_K"],
               "case_id_A": a["case_id"], "case_id_B": b["case_id"],
               "prop_status": a["prop_status"],
               "Nu_A": a["Nu"], "Nu_B": b["Nu"],
               "dNu_A_pct": a["dNu_pct"], "dNu_B_pct": b["dNu_pct"],
               "h_A": a["h_W_m2K"], "h_B": b["h_W_m2K"],
               "dh_A_pct": a["dh_pct"], "dh_B_pct": b["dh_pct"],
               "dP_A": a["dP_Pa"], "dP_B": b["dP_Pa"],
               "pump_A": a["pump_W"], "pump_B": b["pump_W"],
               "Pr_A": a["Pr"], "Pr_B": b["Pr"],
               "k_nf_A": a["k_nf"], "k_nf_B": b["k_nf"],
               "mu_nf_A": a["mu_nf"], "mu_nf_B": b["mu_nf"],
               "rho_nf_A": a["rho_nf"], "rho_nf_B": b["rho_nf"],
               "cp_nf_A": a["cp_nf"], "cp_nf_B": b["cp_nf"],
               "water_case_id": a["water_case_id"]}
        w = wat.get(a["water_case_id"])
        row.update({"Nu_water": w["Nu"] if w else None,
                    "h_water": w["h_W_m2K"] if w else None,
                    "dP_water": w["dP_Pa"] if w else None,
                    "pump_water": w["pump_W"] if w else None})
        row["gap_Nu_pts"] = ((a["dNu_pct"] - b["dNu_pct"])
                             if (a["dNu_pct"] is not None and b["dNu_pct"] is not None) else None)
        row["gap_h_pts"] = ((a["dh_pct"] - b["dh_pct"])
                            if (a["dh_pct"] is not None and b["dh_pct"] is not None) else None)
        row["dP_ratio_A_over_B"] = a["dP_Pa"] / b["dP_Pa"] if b["dP_Pa"] else None
        row["pump_ratio_A_over_B"] = a["pump_W"] / b["pump_W"] if b["pump_W"] else None
        out.append(row)
    return out


REF_Q = [("h", "h_W_m2K"), ("Nu", "Nu"), ("h_ref_inlet", "h_ref_inlet_W_m2K"),  # V3
         ("Nu_ref_inlet", "Nu_ref_inlet"), ("h_lmtd", "h_lmtd_W_m2K"), ("Nu_lmtd", "Nu_lmtd"),  # V3
         ("Q", "Q_W"), ("dP", "dP_Pa"), ("pump", "pump_W"), ("T_wall", "T_wall_i_K"),  # V3
         ("mdot", "mdot_nf")]  # V3: what is compared against the reference case


def add_refs(rows):  # V3
    """V3: pair every row with its ref_case_id -- R: the identical V2 case (regression);
    H: the V2 hybrid with the old own-phi blend; E / EM: V2 water at the same volumetric
    (E) or mass (EM) flow -- one V2 water case has both, by construction;
    S1/S2: S1 water at the same Re; M: M water on the same mesh."""
    v2 = {}  # V3
    for c in V2_CANDIDATES:  # V3
        if os.path.exists(c):  # V3
            v2 = {r["case_id"]: r for r in csv.DictReader(open(c, newline="", encoding="utf-8"))}  # V3
            break  # V3
    v3csv = {}  # V4: campaign V3's results, for ref_source V3 (R2) -- no longer "this campaign"
    for c in V3_CANDIDATES:  # V4
        if os.path.exists(c):  # V4
            v3csv = {r["case_id"]: r for r in csv.DictReader(open(c, newline="", encoding="utf-8"))}  # V4
            break  # V4
    v3 = {r["case_id"]: r for r in rows}  # V3: (this campaign's rows; ref_source V4 in V4)
    num = lambda x: float(x) if x not in (None, "", "NaN") else None  # V3
    for r in rows:  # V3
        for q, _ in REF_Q:  # V3
            r["ref_" + q] = None  # V3
            r["ref_ratio_" + q] = None  # V3
        r["ref_status"] = None  # V3
        src, rid = r.get("ref_source"), r.get("ref_case_id")  # V3
        ref = ({"V2": v2, "V3": v3csv, "V4": v3}.get(src, {}).get(rid)) if rid else None  # V4: three sources
        if not ref:  # V3
            r["ref_status"] = ("MISSING" if rid else None)  # V3
            continue  # V3
        r["ref_status"] = ref.get("status")  # V3
        if r.get("status") != "PASS":  # V3
            continue  # V3
        for q, col in REF_Q:  # V3
            a, b = num(r.get(col)), num(ref.get(col))  # V3
            r["ref_" + q] = b  # V3
            r["ref_ratio_" + q] = (a / b) if (a is not None and b) else None  # V3


def write(rows, path, fmt="%.12g", header=None):  # V3: header= for a file that must exist even when empty
    if not rows:
        with open(path, "w", encoding="utf-8", newline="") as fh:  # V3: failures.csv gets its header row
            if header:  # V3
                csv.writer(fh).writerow(header)  # V3
        return
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, restval="NaN")
        w.writeheader()
        for r in rows:
            w.writerow({k: (fmt % v if isinstance(v, float) else ("NaN" if v is None else v))
                        for k, v in r.items()})


SUMMARY_COLS = ["case_id", "block", "set", "fluid", "phi", "prop_model", "basefluid",
                "Re", "Nu", "h_W_m2K", "Nu_lmtd", "Nu_ref_inlet", "dP_Pa", "pump_W", "Q_W",
                "T_nf_out_K", "T_wall_i_K", "Pr", "status", "export_tier", "prop_status", "notes"]


def main():
    ss = load()
    rows = [flat(s) for s in ss]
    add_ratios(rows)
    add_refs(rows)  # V3: ratios against each row's reference case
    rows.sort(key=lambda r: (r.get("block") or "", r.get("case_id") or ""))
    write(rows, os.path.join(DATA, "ALL_RESULTS.csv"))
    write([{k: r.get(k) for k in SUMMARY_COLS} for r in rows],
          os.path.join(DATA, "CAMPAIGN_SUMMARY.csv"))
    pairs = model_pairs(rows)
    write(pairs, os.path.join(DATA, "MODEL_COMPARISON.csv"),  # V4: V4 has one A/B pair at most (block C);
          header=["pair_id", "block", "case_id_A", "case_id_B", "gap_Nu_pts", "gap_h_pts"])  # V4: never 0 bytes
    bad = [{"case_id": r["case_id"], "status": r["status"], "block": r.get("block"),
            "hard_fail": r.get("hard_fail"), "soft_fail": r.get("soft_fail"),
            "reason": r.get("reason"), "summary_json": r.get("summary_json")}
           for r in rows if r.get("status") != "PASS"]
    write(bad, os.path.join(DATA, "failures.csv"),  # V3
          header=["case_id", "status", "block", "hard_fail", "soft_fail", "reason",  # V3
                  "summary_json"])  # V3: header even with no failures (V2 shipped 0 bytes)
    n = lambda st: sum(1 for r in rows if r.get("status") == st)
    print("collect_results: %d cases (PASS %d, FAIL %d, ERROR %d) | %d A/B pairs | %d failures"
          % (len(rows), n("PASS"), n("FAIL"), n("ERROR"), len(pairs), len(bad)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
