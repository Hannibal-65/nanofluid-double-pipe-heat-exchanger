#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_v4_summary.py  --  campaign V4 comparison tables.  NEW in V4.
========================================================================
Reads data/ALL_RESULTS.csv (run collect_results.py first) and the V2 / V3
master tables in reference/, and writes into data/:

  V4_REGRESSION.csv      block R against its twins (V2 for R0 and R1, V3 for R2)
  V4_C_CLEANUP.csv       block C: the clean values against V3, V3's pass 1 and V2
  V4_T_LOADING.csv       block T: each TiO2 row against V2 water at the same volumetric
                         flow -- h, Nu, Q, dP, pumping -- and at the same PUMPING POWER
  V4_T_PIVOT.csv         block T: dh and dQ by phi and mu rule at each water flow
  V4_D_DESIGN_MAP.csv    block D: the same, for the generic fluid
  V4_D_WATER_CHECK.csv   block D: the k_r = mu_r = 1 rows against V2 water (0.1 %)
  V4_D_BREAKEVEN.csv     block D: for each k_r and flow, the mu_r at which h at equal
                         pumping power equals water's
  V4_P_TWO_PHASE.csv     block P: the mixture model against its single-phase twin
  V4_EXPECTED_RANGES.csv every row against the 00_PROTOCOL.md s6 sanity windows
  V4_SUMMARY.md          the same tables, readable

  python make_v4_summary.py                 all tables
  python make_v4_summary.py --regression    block R only; exit 0 = all three match their
                                            twins to 0.1 %, 1 = a failure, 2 = not complete

LABELS.  Every h and Nu here is BULK-MEAN (h on T_b = (T_in + T_out)/2) unless a column
says otherwise.  Every T and D enhancement is at EQUAL VOLUMETRIC FLOW (column names end
_eqV) or at EQUAL PUMPING POWER (_eqW).  The equal-pumping comparison interpolates water's
ln h against ln W (W = Vdot dP, the 5 V2 water flows) at the nanofluid's own W; outside
water's range it extrapolates the end segment and says so ("extrap").

The EXPECTED windows are sanity ranges from V3 and the one-line law of F-281:
    h_nf/h_w = k_r^(1-n) (rho cp)_r^n,  n = 0.308,  at equal volumetric flow,
with the ratios at 300 K.  A row outside its window is FLAGGED, never adjusted.

Standard library only.  (07_PROPERTY_MODELS_V5.py is imported for the property ratios;
if it cannot be imported the law columns are left empty and everything else still runs.)
========================================================================
"""

import argparse
import csv
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "RESULTS_TO_BRING_BACK")
if not os.path.isdir(RES) and os.path.isdir(os.path.join(PKG, "data")):
    RES = PKG                           # running from the returned copy (V2 lesson 10)
DATA = os.path.join(RES, "data")


def _ref(name):
    for base in (PKG, RES):
        p = os.path.join(base, "reference", name)
        if os.path.exists(p):
            return p
    return None


_argv = sys.argv
try:
    _spec = importlib.util.spec_from_file_location("pm5", os.path.join(HERE, "07_PROPERTY_MODELS_V5.py"))
    sys.argv = ["x"]
    PM = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(PM)
except Exception as _exc:                                  # noqa: BLE001
    PM = None
    print("  !! 07_PROPERTY_MODELS_V5.py not importable (%s): law columns left empty" % _exc)
finally:
    sys.argv = _argv

TOL_PCT = 0.1                            # 00_PROTOCOL.md s5 and the D water check
N_LAW = 0.308                            # F-281: Nu ~ Gz^n, his exponent
REG_Q = [("h", "h_W_m2K", True), ("Nu", "Nu", True), ("Q", "Q_W", True), ("dP", "dP_Pa", True),
         ("h_ref_inlet", "h_ref_inlet_W_m2K", False), ("Nu_ref_inlet", "Nu_ref_inlet", False),
         ("T_wall_K", "T_wall_i_K", False)]
FLOWS = ("400", "800", "1200", "1600", "2000")

# V3 pass-1 h of the three early-stopped hybrids (F-285), read on the Mac from
# RESULTS_TO_BRING_BACK_V3/data/<E|EM>/<case>/summary.json, passes[0]["h"], 30 Sep 2026.
# Pass 1 converged fully (wall drift 1.2e-4 to 4.4e-6 K per 100 iterations at its end).
V3_PASS1_H = {"E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000": 387.70399878848986,
              "E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000": 386.50364631898714,
              "EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000": 384.775974377166}
# ...and their parent fluids in V3 (same model, basis and flow), for the parents'-mean identity
PARENTS = {"E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000": ("E_rig_TiO2_0p6_p006_mA_eqQ_Re2000",
                                                    "E_rig_WA_0p6_p006_mA_eqQ_Re2000"),
           "E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000": ("E_rig_TiO2_0p6_p006_mB_eqQ_Re2000",
                                                    "E_rig_WA_0p6_p006_mB_eqQ_Re2000"),
           "EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000": ("EM_rig_TiO2_0p6_p006_mB_eqM_Re2000",
                                                     "EM_rig_WA_0p6_p006_mB_eqM_Re2000")}


def F(x):
    try:
        v = float(x)
        return None if v != v else v
    except (TypeError, ValueError):
        return None


def load(path):
    if not path or not os.path.exists(path):
        return None
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def pct(a, b):
    return (a / b - 1.0) * 100.0 if (a is not None and b) else None


def ratio(a, b):
    return (a / b) if (a is not None and b) else None


def write_csv(rows, path, header=None):
    keys = list(header or [])
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=keys or ["empty"], restval="NaN")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("%.10g" % v if isinstance(v, float) else ("NaN" if v is None else v))
                        for k, v in r.items()})


def md_table(rows, cols, fmt=None):
    fmt = fmt or {}
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        cells = []
        for c in cols:
            v = r.get(c)
            if isinstance(v, float):
                cells.append(fmt.get(c, "%.4f") % v)
            else:
                cells.append("pending" if v is None else str(v))
        out.append("| " + " | ".join(cells) + " |")
    if not rows:
        out.append("| " + " | ".join(["pending (no PASS rows yet)"] + [""] * (len(cols) - 1)) + " |")
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------
# property ratios and the one-line law
# ---------------------------------------------------------------------------------------------
def ratios_300(r):
    """k_r, mu_r, rho_r, cp_r at 300 K from the row's own model (07)."""
    if PM is None:
        return None
    try:
        p = PM._row_props(r, 300.0)
    except Exception:                                      # noqa: BLE001
        return None
    return {"k_r": p["k_ratio"], "mu_r": p["mu_ratio"], "rho_r": p["rho_ratio"],
            "cp_r": p["cp_ratio"]}


def law_pct(q):
    if not q:
        return None
    return (q["k_r"] ** (1.0 - N_LAW) * (q["rho_r"] * q["cp_r"]) ** N_LAW - 1.0) * 100.0


# ---------------------------------------------------------------------------------------------
# equal pumping power
# ---------------------------------------------------------------------------------------------
def water_curve(v2):
    """(ln W, ln h, W, h, case) for the five V2 rig water flows, sorted by W."""
    pts = []
    for Re in FLOWS:
        w = v2.get("B4_rig_water_p000_mB_Re%s" % Re)
        if w and F(w.get("pump_W")) and F(w.get("h_W_m2K")):
            W, h = F(w["pump_W"]), F(w["h_W_m2K"])
            pts.append((math.log(W), math.log(h), W, h, w["case_id"]))
    return sorted(pts)


def h_water_at(curve, W):
    """Water's h at pumping power W: ln-ln interpolation; the end segment beyond the range."""
    if len(curve) < 2 or not W or W <= 0:
        return None, "n/a"
    x = math.log(W)
    how = "interp"
    if x < curve[0][0]:
        a, b, how = curve[0], curve[1], "extrap"
    elif x > curve[-1][0]:
        a, b, how = curve[-2], curve[-1], "extrap"
    else:
        a, b = curve[0], curve[1]
        for i in range(len(curve) - 1):
            if curve[i][0] <= x <= curve[i + 1][0]:
                a, b = curve[i], curve[i + 1]
                break
    t = (x - a[0]) / (b[0] - a[0])
    return math.exp(a[1] + t * (b[1] - a[1])), how


# ---------------------------------------------------------------------------------------------
# EXPECTED WINDOWS (00_PROTOCOL.md s6) -- one place, so the protocol and the check agree
# ---------------------------------------------------------------------------------------------
def expected(r, q):
    """(quantity, lo, hi, basis) sanity windows for a row, or []."""
    b = r.get("block")
    out = []
    law = law_pct(q)
    if b == "T" and q:
        mu_r = q["mu_r"]
        if r.get("mu_rule_override") == "brinkman":
            out.append(("dh_pct_eqV", 0.85 * law, 1.35 * law, "law %.2f %%: 0.85-1.35 x law" % law))
        else:
            out.append(("dh_pct_eqV", 0.60 * law - 1.0, 1.35 * law,
                        "law %.2f %% (no mu term): 0.60 x law - 1 to 1.35 x law" % law))
        out.append(("dP_ratio", 0.80 * mu_r, 1.10 * mu_r, "0.80-1.10 x mu_r (%.4f)" % mu_r))
    if b == "D" and q:
        mu_r = q["mu_r"]
        if abs(q["k_r"] - 1.0) < 1e-12 and abs(mu_r - 1.0) < 1e-12:
            out.append(("dh_pct_eqV", -TOL_PCT, TOL_PCT, "water check: 0 +/- %.1f %%" % TOL_PCT))
        else:
            c_mu = {1.0: 0.0, 1.5: 3.0, 3.0: 6.0, 6.0: 9.0}.get(round(mu_r, 6), 9.0)
            out.append(("dh_pct_eqV", 0.85 * law - c_mu - 0.1, 1.35 * law + 0.3,
                        "law %.2f %%: 0.85 x law - %.0f to 1.35 x law (+/-0.1-0.3)" % (law, c_mu)))
        out.append(("dP_ratio", 0.80 * mu_r, 1.10 * mu_r, "0.80-1.10 x mu_r (%.4f)" % mu_r))
    if b == "P":
        out.append(("dh_pct_vs_twin", -0.5, 0.5, "single-phase twin +/- 0.5 % (0.1 % expected)"))
    if b == "C" and r.get("fluid") == "water":
        out.append(("dh_pct_vs_V2", -0.05, 0.05, "V2 water +/- 0.05 %"))
    return out


# ---------------------------------------------------------------------------------------------
def regression(v4, v2, v3):
    rows, worst = [], "PASS"
    for r in [x for x in v4 if x.get("block") == "R"]:
        src = r.get("ref_source")
        t = (v2 if src == "V2" else v3 if src == "V3" else {}).get(r.get("ref_case_id") or "")
        rec = {"case_id": r["case_id"], "twin": "%s %s" % (src, r.get("ref_case_id")),
               "status": r["status"]}
        verdict = "PASS" if (r["status"] == "PASS" and t) else "FAIL"
        for lab, col, hard in REG_Q:
            a, b = F(r.get(col)), (F(t.get(col)) if t else None)
            rec[lab + "_V4"], rec[lab + "_twin"] = a, b
            if lab == "T_wall_K":
                rec["T_wall_diff_K"] = (a - b) if (a is not None and b is not None) else None
                continue
            d = pct(a, b)
            rec[lab + "_diff_pct"] = d
            if hard and (d is None or abs(d) > TOL_PCT):
                verdict = "FAIL"
        rec["verdict"] = verdict
        if verdict == "FAIL":
            worst = "FAIL"
        rows.append(rec)
    if len(rows) < 3 and worst == "PASS":
        worst = "MISSING"
    return rows, worst


def cleanup(v4, v2, v3):
    out = []
    by = {r["case_id"]: r for r in v4}
    cw = by.get("C_rig_water_p000_mB_Re2000")
    w2 = v2.get("B4_rig_water_p000_mB_Re2000")
    hw_c = F(cw["h_W_m2K"]) if (cw and cw.get("status") == "PASS") else None
    hw_2 = F(w2["h_W_m2K"]) if w2 else None
    if cw:
        out.append({"case_id": cw["case_id"], "status": cw["status"], "what": "water, clean",
                    "h_W_m2K": F(cw.get("h_W_m2K")), "wall_drift_K_100it": F(cw.get("T_wall_drift_100it_K")),
                    "iter_total": F(cw.get("iter_total")),
                    "dh_pct_vs_V2": pct(F(cw.get("h_W_m2K")), hw_2),
                    "dNu_pct_vs_V2": pct(F(cw.get("Nu")), F(w2["Nu"]) if w2 else None),
                    "dQ_pct_vs_V2": pct(F(cw.get("Q_W")), F(w2["Q_W"]) if w2 else None),
                    "ddP_pct_vs_V2": pct(F(cw.get("dP_Pa")), F(w2["dP_Pa"]) if w2 else None)})
    for r in [x for x in v4 if x.get("block") == "C" and x.get("fluid") != "water"]:
        t3 = r.get("v3_twin_case_id") or ""
        v3r = v3.get(t3)
        h = F(r.get("h_W_m2K")) if r.get("status") == "PASS" else None
        p1 = V3_PASS1_H.get(t3)
        par = [v3.get(x) for x in PARENTS.get(t3, ())]
        pm_ = (sum(pct(F(x["h_W_m2K"]), hw_2) for x in par) / len(par)) if (par and all(par) and hw_2) else None
        rec = {"case_id": r["case_id"], "status": r["status"], "what": "%s %s" % (r["prop_model"], r.get("flow_basis")),
               "h_W_m2K": h, "wall_drift_K_100it": F(r.get("T_wall_drift_100it_K")),
               "iter_total": F(r.get("iter_total")),
               "dh_pct_vs_C_water": pct(h, hw_c), "dh_pct_vs_V2": pct(h, hw_2),
               "dh_pct_V3_final": pct(F(v3r["h_W_m2K"]) if v3r else None, hw_2),
               "dh_pct_V3_pass1": pct(p1, hw_2),
               "parents_mean_dh_pct_V3": pm_}
        rec["clean_minus_pass1_pts"] = ((rec["dh_pct_vs_V2"] - rec["dh_pct_V3_pass1"])
                                        if (rec["dh_pct_vs_V2"] is not None and rec["dh_pct_V3_pass1"] is not None) else None)
        rec["clean_minus_V3final_pts"] = ((rec["dh_pct_vs_V2"] - rec["dh_pct_V3_final"])
                                          if (rec["dh_pct_vs_V2"] is not None and rec["dh_pct_V3_final"] is not None) else None)
        rec["clean_minus_parents_mean_pts"] = ((rec["dh_pct_vs_V2"] - pm_)
                                               if (rec["dh_pct_vs_V2"] is not None and pm_ is not None) else None)
        rec["dNu_pct_vs_V2"] = pct(F(r.get("Nu")), F(w2["Nu"]) if w2 else None) if h else None
        rec["dQ_pct_vs_V2"] = pct(F(r.get("Q_W")), F(w2["Q_W"]) if w2 else None) if h else None
        rec["ddP_pct_vs_V2"] = pct(F(r.get("dP_Pa")), F(w2["dP_Pa"]) if w2 else None) if h else None
        out.append(rec)
    return out


def flow_rows(v4, v2, block, curve, v4water):
    out = []
    for r in [x for x in v4 if x.get("block") == block and x.get("status") == "PASS"]:
        w = v2.get(r.get("ref_case_id") or "")
        q = ratios_300(r)
        h, Q, dP, W = F(r.get("h_W_m2K")), F(r.get("Q_W")), F(r.get("dP_Pa")), F(r.get("pump_W"))
        hw_at_W, how = h_water_at(curve, W)
        ww = v4water.get(r.get("Re"))
        rec = {"case_id": r["case_id"], "flow": "Re%s water flow" % r.get("Re"),
               "Re_label": r.get("Re"), "Re_actual": F(r.get("Re_actual")),
               "phi": F(r.get("phi")), "mu_rule": r.get("mu_rule_override") or None,
               "k_r": q["k_r"] if q else None, "mu_r": q["mu_r"] if q else None,
               "rho_r": q["rho_r"] if q else None, "cp_r": q["cp_r"] if q else None,
               "water_case": r.get("ref_case_id"),
               "h_W_m2K": h, "dh_pct_eqV": pct(h, F(w["h_W_m2K"]) if w else None),
               "dNu_bulk_pct_eqV": pct(F(r.get("Nu")), F(w["Nu"]) if w else None),
               "dQ_pct_eqV": pct(Q, F(w["Q_W"]) if w else None),
               "dP_ratio": ratio(dP, F(w["dP_Pa"]) if w else None),
               "pump_ratio": ratio(W, F(w["pump_W"]) if w else None),
               "law_dh_pct": law_pct(q),
               "dh_pct_eqW": pct(h, hw_at_W), "eqW_how": how,
               "dh_pct_vs_V4water": pct(h, F(ww["h_W_m2K"]) if ww else None),
               "wall_drift_K_100it": F(r.get("T_wall_drift_100it_K")),
               "G21": ("flag" if (F(r.get("T_wall_drift_100it_K")) or 0) >= 2e-4 else "ok"),
               "prop_status": r.get("prop_status")}
        rec["dh_minus_law_pts"] = ((rec["dh_pct_eqV"] - rec["law_dh_pct"])
                                   if (rec["dh_pct_eqV"] is not None and rec["law_dh_pct"] is not None) else None)
        out.append(rec)
    out.sort(key=lambda x: (x["phi"] or 0.0, x["mu_rule"] or "", x["k_r"] or 0.0, x["mu_r"] or 0.0,
                            int(x["Re_label"] or 0)))
    return out


def t_pivot(T):
    out = []
    keys = sorted({(t["phi"], t["mu_rule"]) for t in T}, key=lambda k: (k[0] or 0, k[1] or ""))
    for phi, rule in keys:
        rec = {"phi_pct": (phi or 0) * 100.0, "mu_rule": rule}
        for Re in FLOWS:
            x = [t for t in T if t["phi"] == phi and t["mu_rule"] == rule and t["Re_label"] == Re]
            rec["dh_eqV_Re%s" % Re] = x[0]["dh_pct_eqV"] if x else None
            rec["dQ_eqV_Re%s" % Re] = x[0]["dQ_pct_eqV"] if x else None
            rec["dh_eqW_Re%s" % Re] = x[0]["dh_pct_eqW"] if x else None
        mus = [t["mu_r"] for t in T if t["phi"] == phi and t["mu_rule"] == rule and t["mu_r"]]
        rec["mu_r"] = mus[0] if mus else None
        out.append(rec)
    return out


def water_check(v4, v2):
    out = []
    for r in [x for x in v4 if x.get("block") == "D" and x.get("k_ratio") == "1"
              and x.get("mu_ratio") == "1"]:
        w = v2.get(r.get("ref_case_id") or "")
        rec = {"case_id": r["case_id"], "status": r["status"], "V2_water": r.get("ref_case_id")}
        verdict = "PASS" if (r["status"] == "PASS" and w) else "FAIL"
        for lab, col in (("h", "h_W_m2K"), ("Nu", "Nu"), ("Q", "Q_W"), ("dP", "dP_Pa")):
            d = pct(F(r.get(col)), F(w[col]) if w else None)
            rec[lab + "_diff_pct"] = d
            if d is None or abs(d) > TOL_PCT:
                verdict = "FAIL"
        rec["wall_drift_K_100it"] = F(r.get("T_wall_drift_100it_K"))
        rec["verdict"] = verdict
        out.append(rec)
    return out


def breakeven(D):
    out = []
    for kr in sorted({d["k_r"] for d in D if d["k_r"] is not None}):
        for Re in FLOWS:
            pts = sorted((d["mu_r"], d["dh_pct_eqW"], d["eqW_how"]) for d in D
                         if d["k_r"] == kr and d["Re_label"] == Re and d["dh_pct_eqW"] is not None)
            rec = {"k_r": kr, "flow": "Re%s water flow" % Re}
            for m, v, how in pts:
                rec["dh_eqW_mu%s" % ("%g" % m)] = v
                rec["how_mu%s" % ("%g" % m)] = how
            be, note = None, ""
            if len(pts) >= 2:
                for (m1, y1, _), (m2, y2, _) in zip(pts, pts[1:]):
                    if y1 == 0.0:
                        be, note = m1, "exact"
                        break
                    if y1 * y2 < 0:
                        t = y1 / (y1 - y2)
                        be = math.exp(math.log(m1) + t * (math.log(m2) - math.log(m1)))
                        note = "interpolated in ln mu_r"
                        break
                if be is None:
                    (m1, y1, _), (m2, y2, _) = pts[-2], pts[-1]
                    if y2 > 0 and y2 < y1:
                        # straight line in ln mu_r through the last two points, to dh_eqW = 0
                        be = math.exp(math.log(m2) + (0.0 - y2) * (math.log(m2) - math.log(m1)) / (y2 - y1))
                        note = "EXTRAPOLATED beyond mu_r %g" % m2
                    elif y2 > 0:
                        note = "> %g (h at equal W does not fall with mu_r here)" % m2
                    else:
                        note = "< %g (below water at every mu_r)" % pts[0][0]
            else:
                note = "pending (fewer than two mu_r values solved)"
            rec["breakeven_mu_r"] = be
            rec["note"] = note
            out.append(rec)
    return out


def two_phase(v4, v2):
    out = []
    for r in [x for x in v4 if x.get("block") == "P"]:
        t = v2.get(r.get("ref_case_id") or "")
        ok = r.get("status") == "PASS"
        out.append({"case_id": r["case_id"], "status": r.get("status"), "twin": r.get("ref_case_id"),
                    "phi": F(r.get("phi")), "Re": r.get("Re"),
                    "dh_pct_vs_twin": pct(F(r.get("h_W_m2K")), F(t["h_W_m2K"]) if t else None) if ok else None,
                    "dNu_pct_vs_twin": pct(F(r.get("Nu")), F(t["Nu"]) if t else None) if ok else None,
                    "dQ_pct_vs_twin": pct(F(r.get("Q_W")), F(t["Q_W"]) if t else None) if ok else None,
                    "ddP_pct_vs_twin": pct(F(r.get("dP_Pa")), F(t["dP_Pa"]) if t else None) if ok else None,
                    "G18_mixture_props_worst": F(r.get("pwl_worst_err")),
                    "vof_min": F(r.get("vof_min")), "vof_max": F(r.get("vof_max")),
                    "vof_max_dev_rel": F(r.get("vof_max_dev_rel")),
                    "slip_max_m_s": F(r.get("slip_max_m_s")),
                    "phase_export": {"True": "reported", "False": "not reported"}.get(
                        str(r.get("mixture_reported")), "pending"),
                    "hard_fail": r.get("hard_fail") or None})
    return out


def ranges(v4, T, D, P, C):
    look = {}
    for x in T + D:
        look[x["case_id"]] = {"dh_pct_eqV": x["dh_pct_eqV"], "dP_ratio": x["dP_ratio"]}
    for x in P:
        look[x["case_id"]] = {"dh_pct_vs_twin": x["dh_pct_vs_twin"]}
    for x in C:
        look[x["case_id"]] = {"dh_pct_vs_V2": x.get("dh_pct_vs_V2")}
    out = []
    for r in v4:
        if r.get("status") != "PASS":
            continue
        for qn, lo, hi, basis in expected(r, ratios_300(r)):
            v = look.get(r["case_id"], {}).get(qn)
            verdict = "pending" if v is None else ("IN" if lo <= v <= hi else "FLAG")
            out.append({"case_id": r["case_id"], "block": r["block"], "quantity": qn,
                        "value": v, "lo": lo, "hi": hi, "window": basis, "verdict": verdict})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--regression", action="store_true")
    a = ap.parse_args(argv)
    v4 = load(os.path.join(DATA, "ALL_RESULTS.csv"))
    v2rows, v3rows = load(_ref("V2_ALL_RESULTS.csv")), load(_ref("V3_ALL_RESULTS.csv"))
    if v2rows is None or v3rows is None:
        print("FATAL: reference/V2_ALL_RESULTS.csv or V3_ALL_RESULTS.csv not found")
        return 2
    if v4 is None:
        print("data/ALL_RESULTS.csv not found -- run collect_results.py first")
        return 2
    v2 = {r["case_id"]: r for r in v2rows}
    v3 = {r["case_id"]: r for r in v3rows}

    reg, verdict = regression(v4, v2, v3)
    write_csv(reg, os.path.join(DATA, "V4_REGRESSION.csv"))
    print("BLOCK R -- regression against the twins (tolerance %.1f %% in h, Nu, Q, dP)" % TOL_PCT)
    for r in reg:
        print("  %-38s %-5s  h %+.5f %%  Nu %+.5f %%  Q %+.5f %%  dP %+.5f %%  T_wall %+.5f K"
              % (r["case_id"], r["verdict"], *(r.get(k) if r.get(k) is not None else float("nan")
                 for k in ("h_diff_pct", "Nu_diff_pct", "Q_diff_pct", "dP_diff_pct", "T_wall_diff_K"))))
    print("  VERDICT: %s" % {"PASS": "all three match their twins -- continue",
                              "FAIL": "HARD STOP (00_PROTOCOL.md s5)",
                              "MISSING": "block R not complete yet"}[verdict])
    if a.regression:
        return {"PASS": 0, "FAIL": 1, "MISSING": 2}[verdict]

    curve = water_curve(v2)
    v4water = {r.get("Re"): r for r in v4 if r.get("block") == "D" and r.get("k_ratio") == "1"
               and r.get("mu_ratio") == "1" and r.get("status") == "PASS"}
    C = cleanup(v4, v2, v3)
    T = flow_rows(v4, v2, "T", curve, v4water)
    TP = t_pivot(T)
    D = flow_rows(v4, v2, "D", curve, v4water)
    DW = water_check(v4, v2)
    DB = breakeven(D)
    P = two_phase(v4, v2)
    X = ranges(v4, T, D, P, C)
    write_csv(C, os.path.join(DATA, "V4_C_CLEANUP.csv"))
    write_csv(T, os.path.join(DATA, "V4_T_LOADING.csv"))
    write_csv(TP, os.path.join(DATA, "V4_T_PIVOT.csv"))
    write_csv(D, os.path.join(DATA, "V4_D_DESIGN_MAP.csv"))
    write_csv(DW, os.path.join(DATA, "V4_D_WATER_CHECK.csv"))
    write_csv(DB, os.path.join(DATA, "V4_D_BREAKEVEN.csv"))
    write_csv(P, os.path.join(DATA, "V4_P_TWO_PHASE.csv"))
    write_csv(X, os.path.join(DATA, "V4_EXPECTED_RANGES.csv"),
              header=["case_id", "block", "quantity", "value", "lo", "hi", "window", "verdict"])

    dpiv = []
    # only the (k_r, mu_r) pairs that were run: mu_r 6.0 exists for k_r 1.2 and 1.4 only
    for kr, mr in sorted({(d["k_r"], d["mu_r"]) for d in D
                          if d["k_r"] is not None and d["mu_r"] is not None}):
        rec = {"k_r": kr, "mu_r": mr}
        for Re in FLOWS:
            x = [d for d in D if d["k_r"] == kr and d["mu_r"] == mr and d["Re_label"] == Re]
            rec["dh_eqV_Re%s" % Re] = x[0]["dh_pct_eqV"] if x else None
            rec["dh_eqW_Re%s" % Re] = x[0]["dh_pct_eqW"] if x else None
        dpiv.append(rec)
    flags = [x for x in X if x["verdict"] == "FLAG"]
    g21 = [x for x in T + D if x["G21"] == "flag"]
    dwv = "PASS" if (DW and all(x["verdict"] == "PASS" for x in DW) and len(DW) == 5) else \
        ("pending" if not DW else "FAIL")
    md = ["# Campaign V4 -- comparison tables (generated by make_v4_summary.py)", "",
          "Do not edit this file: edit the script and re-run it. Every h and Nu is BULK-MEAN. "
          "`eqV` = equal volumetric flow with the V2 water case of that flow; `eqW` = equal pumping "
          "power (water's ln h vs ln W interpolated at the row's own W; `extrap` beyond water's range). "
          "T rows are SENSITIVITY, D rows DESIGN-MAP, P rows ROBUSTNESS-CHECK.", "",
          "## Block R -- regression (%s)" % verdict, "",
          md_table(reg, ["case_id", "twin", "verdict", "h_diff_pct", "Nu_diff_pct", "Q_diff_pct",
                         "dP_diff_pct", "T_wall_diff_K"], {"h_diff_pct": "%+.5f", "Nu_diff_pct": "%+.5f",
                                                          "Q_diff_pct": "%+.5f", "dP_diff_pct": "%+.5f",
                                                          "T_wall_diff_K": "%+.5f"}),
          "", "## Block C -- the stopping rule clean-up (fixed volumetric or mass flow, Re-2000 water flow)", "",
          md_table(C, ["case_id", "status", "what", "wall_drift_K_100it", "dh_pct_vs_C_water",
                       "dh_pct_vs_V2", "dh_pct_V3_final", "dh_pct_V3_pass1", "clean_minus_pass1_pts",
                       "parents_mean_dh_pct_V3", "clean_minus_parents_mean_pts"],
                   {"wall_drift_K_100it": "%.2e"}),
          "", "## Block T -- TiO2 loading, equal volumetric flow (dh, dQ in %; dP and pumping as ratios)", "",
          md_table(TP, ["phi_pct", "mu_rule", "mu_r"] + ["dh_eqV_Re%s" % f for f in FLOWS]
                   + ["dQ_eqV_Re1200", "dh_eqW_Re1200"], {"phi_pct": "%.0f", "mu_r": "%.3f"}),
          "", "### Every T row", "",
          md_table(T, ["case_id", "Re_actual", "mu_r", "dh_pct_eqV", "law_dh_pct", "dQ_pct_eqV",
                       "dP_ratio", "pump_ratio", "dh_pct_eqW", "eqW_how", "G21"],
                   {"Re_actual": "%.1f", "mu_r": "%.3f", "dP_ratio": "%.4f", "pump_ratio": "%.4f"}),
          "", "## Block D -- the design map (GENERIC fluid, rho_r = cp_r = 1)", "",
          "### Water check (k_r = mu_r = 1 against V2 water, %.1f %%): %s" % (TOL_PCT, dwv), "",
          md_table(DW, ["case_id", "verdict", "h_diff_pct", "Nu_diff_pct", "Q_diff_pct", "dP_diff_pct",
                        "wall_drift_K_100it"], {"h_diff_pct": "%+.5f", "Nu_diff_pct": "%+.5f",
                                                "Q_diff_pct": "%+.5f", "dP_diff_pct": "%+.5f",
                                                "wall_drift_K_100it": "%.2e"}),
          "", "### dh at equal volumetric flow and at equal pumping power, by k_r and mu_r (%)", "",
          md_table(dpiv, ["k_r", "mu_r"] + ["dh_eqV_Re%s" % f for f in FLOWS] + ["dh_eqW_Re%s" % f for f in FLOWS],
                   {"k_r": "%.2f", "mu_r": "%.2f"}),
          "", "### Break-even: the mu_r at which h at equal pumping power equals water's", "",
          md_table(DB, ["k_r", "flow", "breakeven_mu_r", "note"], {"k_r": "%.2f", "breakeven_mu_r": "%.3f"}),
          "", "## Block P -- mixture model against its single-phase twin (fixed Re)", "",
          md_table(P, ["case_id", "status", "dh_pct_vs_twin", "dNu_pct_vs_twin", "dQ_pct_vs_twin",
                       "ddP_pct_vs_twin", "G18_mixture_props_worst", "vof_max_dev_rel", "slip_max_m_s",
                       "phase_export"], {"G18_mixture_props_worst": "%.2e", "vof_max_dev_rel": "%.2e",
                                         "slip_max_m_s": "%.2e"}),
          "", "## Sanity windows (00_PROTOCOL.md s6): %d checked, %d FLAGGED" % (len(X), len(flags)), "",
          "A flag is a result outside the window. It is reported, never adjusted.", "",
          md_table(flags, ["case_id", "quantity", "value", "lo", "hi", "window"]),
          "", "## Gate G21 soft flags outside block C: %d rows" % len(g21), "",
          md_table(g21, ["case_id", "wall_drift_K_100it", "dh_pct_eqV"], {"wall_drift_K_100it": "%.2e"}),
          ""]
    open(os.path.join(DATA, "V4_SUMMARY.md"), "w", encoding="utf-8").write("\n".join(md))
    print("wrote V4_REGRESSION / V4_C_CLEANUP / V4_T_LOADING / V4_T_PIVOT / V4_D_DESIGN_MAP / "
          "V4_D_WATER_CHECK / V4_D_BREAKEVEN / V4_P_TWO_PHASE / V4_EXPECTED_RANGES .csv and "
          "V4_SUMMARY.md in %s" % DATA)
    print("  C %d, T %d, D %d (water check %s), P %d rows; %d window flags; %d G21 soft flags"
          % (len(C), len(T), len(D), dwv, len(P), len(flags), len(g21)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
