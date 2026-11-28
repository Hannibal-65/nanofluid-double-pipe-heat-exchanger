#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_twin_journals.py  --  NEW in V4.  Offline, no Fluent, a few seconds.
========================================================================
The V3 lesson made portable: prove, before any solve, that the V4 code hands
Fluent exactly the inputs of the V2/V3 case each V4 row is compared with.
The twins' own pass-1 journals ship in ../reference/twin_journals/, so this
needs neither the V2 nor the V3 folder on the PC.

For each check, the V4 pass-1 journal is built in memory (run_case.py's own
functions, as --dry-run does) and compared line by line with the twin's:

  R0 R1 R2, C (4 rows)  IDENTICAL except: comment lines, file paths, the nf
                        material's name, and the two /solve/iterate lines
                        (V4: cap 6000 then the row's stability run; V2/V3:
                        4000 then 100).  Nothing else may differ.
  D water rows (5)      identical to V2 water's pass-1 journal except, in
                        addition, the nanofluid mass flow -- which must equal
                        V2 water's FINAL-pass (pass-2) flow string.
  T brinkman 1/2/5 %    the nanofluid material line equals V2's model-B TiO2
                        at that phi (set 'ours', Re 800) character for
                        character; T kd_agg3 rows equal their brinkman
                        partner in rho, cp and k, and their mu table is water
                        x kd_agg3(phi) at every knot.
  P (4 rows)            the hot-water material, both mass flows and both
                        backflow temperatures equal the single-phase twin's
                        pass 1; the mixture's four rules rebuild the twin's
                        nanofluid tables (07's CHECK 7, repeated per row).

  python check_twin_journals.py        exit 0 = PASS, 1 = a difference

Built and passed on the Mac on 30 Sep 2026.  Standard library only.
========================================================================
"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
TWIN = os.path.join(PKG, "reference", "twin_journals")
_spec = importlib.util.spec_from_file_location("rc", os.path.join(HERE, "run_case.py"))
rc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rc)
pm = rc.pm

PATHS = dict(mesh="MESH", jou="J", trn="T", mon="MON", ex_field="F", ex_wall_i="WI",
             ex_wall_o="WO", ex_axis="AX", ex_props="CP", ex_phase="PH", outcas="OUT")


def pass1(row):
    """The pass-1 journal exactly as run_case.py main() + run_pass() would write it."""
    tables = {"nf": rc.nf_table(row), "hw": rc.water_table()} if row["basefluid"] == "variable" else None
    if (row.get("multiphase") or "") == "mixture":
        tables["mix"] = pm.mixture_tables(row)
    T_seed = float(row["T_bulk_seed_K"])
    T_hw_seed = float(row["T_hw_in_K"]) - rc.HW_SEED_DROP_K
    p = rc.props_for(row, T_seed, T_hw_seed)
    flows = rc.flows_for(row, p)
    temps = {"T_nf_out_bf": 2 * T_seed - float(row["T_nf_in_K"]),
             "T_hw_out_bf": 2 * T_hw_seed - float(row["T_hw_in_K"])}
    stab = int(row.get("stability_iters") or rc.STAB_DEFAULT)
    if (row.get("multiphase") or "") == "mixture":
        return rc.build_journal_mixture(row, 1, p, flows, temps, tables, PATHS, rc.ITER_CAP, stab), stab
    return rc.build_journal(row, 1, p, flows, temps, tables, PATHS, rc.ITER_CAP,
                            row["export_tier"], stab=stab), stab


def norm(text):
    """Non-comment lines, with quoted paths and the nf material name neutralised."""
    out = []
    for l in text.split("\n"):
        if not l.strip() or l.startswith(";"):
            continue
        l = re.sub(r'"[^"]*"', '"PATH"', l)
        l = re.sub(r"\bnf_(?!inlet\b|outlet\b)[a-z0-9_]+", "NF", l)   # the material, not the zones
        out.append(l)
    return out


def twin(src, cid, npass=1):
    p = os.path.join(TWIN, "%s__%s__pass%d.jou" % (src, cid, npass))
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None


def line_with(lines, start):
    return [l for l in lines if l.startswith(start)]


def pwl_values(line, which):
    """The numbers of the which-th piecewise-linear table on a change-create line."""
    parts = line.split("piecewise-linear ")[which + 1].split()
    n = int(parts[0])
    return [(float(parts[1 + 2 * i]), float(parts[2 + 2 * i])) for i in range(n)]


def compare_identical(v4, tw, stab, allow_nf_mdot=False):
    a, b = norm(v4), norm(tw)
    it_a = [l for l in a if l.startswith("/solve/iterate")]
    it_b = [l for l in b if l.startswith("/solve/iterate")]
    msgs = []
    if it_a != ["/solve/iterate %d" % rc.ITER_CAP, "/solve/iterate %d" % stab]:
        msgs.append("V4 iterate lines %s" % it_a)
    if it_b != ["/solve/iterate 4000", "/solve/iterate 100"]:
        msgs.append("twin iterate lines %s" % it_b)
    a = [l for l in a if not l.startswith("/solve/iterate")]
    b = [l for l in b if not l.startswith("/solve/iterate")]
    if len(a) != len(b):
        msgs.append("line count %d vs %d" % (len(a), len(b)))
    for x, y in zip(a, b):
        if x != y:
            if allow_nf_mdot and x.startswith("/define/boundary-conditions/mass-flow-inlet nf_inlet") \
                    and y.startswith("/define/boundary-conditions/mass-flow-inlet nf_inlet"):
                continue
            msgs.append("DIFF\n      V4:   %s\n      twin: %s" % (x[:140], y[:140]))
            break
    return msgs


def main():
    rows = {r["case_id"]: r for r in rc.load_rows()}
    results = []

    def rec(name, msgs):
        results.append((name, not msgs))
        print("  [%s] %s" % ("PASS" if not msgs else "FAIL", name))
        for m in msgs[:3]:
            print("      " + m)

    print("=" * 96)
    print("check_twin_journals.py -- V4 pass-1 journals against their V2/V3 twins")
    print("=" * 96)
    print("\nR and C rows: identical apart from comments, paths, the nf name and the iterate lines")
    for cid, r in rows.items():
        if r["block"] not in ("R", "C"):
            continue
        src, tid = ("V3", r["v3_twin_case_id"]) if r.get("v3_twin_case_id") else ("V2", r["v2_twin_case_id"])
        tw = twin(src, tid)
        if tw is None:
            rec("%s vs %s %s" % (cid, src, tid), ["twin journal missing"])
            continue
        body, stab = pass1(r)
        rec("%-42s vs %s %s (stability %d)" % (cid, src, tid, stab), compare_identical(body, tw, stab))

    print("\nD water rows: identical to V2 water's pass 1, except the nf flow = V2's FINAL-pass flow")
    for cid, r in rows.items():
        if r["block"] != "D" or r.get("k_ratio") != "1" or r.get("mu_ratio") != "1":
            continue
        tid = r["v2_twin_case_id"]
        tw1, tw2 = twin("V2", tid, 1), twin("V2", tid, 2)
        if tw1 is None or tw2 is None:
            rec("%s vs V2 %s" % (cid, tid), ["twin journal missing"])
            continue
        body, stab = pass1(r)
        msgs = compare_identical(body, tw1, stab, allow_nf_mdot=True)
        f4 = line_with(norm(body), "/define/boundary-conditions/mass-flow-inlet nf_inlet")
        f2 = line_with(norm(tw2), "/define/boundary-conditions/mass-flow-inlet nf_inlet")
        if f4 != f2:
            msgs.append("nf flow %s vs V2 pass 2 %s" % (f4, f2))
        rec("%-42s vs V2 %s" % (cid, tid), msgs)

    print("\nT rows: the nanofluid material against V2's model-B TiO2; kd_agg3 changes mu only")
    t_twins = {"0.01": "B3_our_TiO2_phi1_p010_mB_Re800", "0.02": "B3_our_TiO2_phi2_p020_mB_Re800",
               "0.05": "B3_our_TiO2_phi5_p050_mB_Re800"}
    brk_mat = {}
    for cid, r in rows.items():
        if r["block"] != "T" or r["Re_inner"] != "800":
            continue
        body, _ = pass1(r)
        mat = line_with(norm(body), "/define/materials/change-create air NF")
        if r["mu_rule_override"] == "brinkman":
            brk_mat[r["phi"]] = mat[0]
            if r["phi"] in t_twins:
                tw = twin("V2", t_twins[r["phi"]])
                tmat = line_with(norm(tw), "/define/materials/change-create air NF") if tw else []
                rec("%-42s material == V2 %s" % (cid, t_twins[r["phi"]]),
                    [] if (tmat and mat == tmat) else ["material line differs"])
    for cid, r in rows.items():
        if r["block"] != "T" or r["Re_inner"] != "800" or r["mu_rule_override"] != "kd_agg3":
            continue
        body, _ = pass1(r)
        mat = line_with(norm(body), "/define/materials/change-create air NF")[0]
        bm = brk_mat[r["phi"]]
        msgs = []
        for i, q in enumerate(("rho", "cp", "k")):
            if pwl_values(mat, i) != pwl_values(bm, i):
                msgs.append("%s table differs from the brinkman row" % q)
        mu = pwl_values(mat, 3)
        want = pm.kd_agg3(float(r["phi"]))
        worst = max(abs(v / (pm.mu_w(T) * want) - 1.0) for T, v in mu)
        if worst > 5e-10:
            msgs.append("mu table off water x kd_agg3 by %.1e" % worst)
        rec("%-42s rho/cp/k = brinkman's, mu = water x %.6f (worst %.1e)" % (cid, want, worst), msgs)

    print("\nP rows: hot water, flows and backflow temperatures = the single-phase twin's pass 1")
    for cid, r in rows.items():
        if r["block"] != "P":
            continue
        tw = twin("V2", r["v2_twin_case_id"])
        if tw is None:
            rec("%s vs V2 %s" % (cid, r["v2_twin_case_id"]), ["twin journal missing"])
            continue
        body, _ = pass1(r)
        a, b = norm(body), norm(tw)
        msgs = []
        if line_with(a, "/define/materials/change-create air hot_water") != \
                line_with(b, "/define/materials/change-create air hot_water"):
            msgs.append("hot_water material differs")
        m = re.search(r"single-phase twin's flow, ([0-9.]+) kg/s", body)
        tf = re.search(r"mass-flow-inlet nf_inlet yes yes no ([0-9.]+)", tw)
        if not (m and tf and m.group(1) == tf.group(1)):
            msgs.append("nf flow %s vs twin %s" % (m and m.group(1), tf and tf.group(1)))
        hw4 = re.search(r"hw_inlet phase-1 yes no ([0-9.]+)", body)
        hw2 = re.search(r"mass-flow-inlet hw_inlet yes yes no ([0-9.]+)", tw)
        if not (hw4 and hw2 and hw4.group(1) == hw2.group(1)):
            msgs.append("hw flow %s vs twin %s" % (hw4 and hw4.group(1), hw2 and hw2.group(1)))
        for z in ("nf_outlet", "hw_outlet"):
            v4 = re.search(z + r" mixture yes no 0 no ([0-9.]+)", body)
            v2 = re.search(r"pressure-outlet " + z + r" yes no 0 no ([0-9.]+)", tw)
            if not (v4 and v2 and v4.group(1) == v2.group(1)):
                msgs.append("%s backflow T %s vs twin %s" % (z, v4 and v4.group(1), v2 and v2.group(1)))
        nf_tw = line_with(b, "/define/materials/change-create air NF")[0]
        mt = pm.mixture_tables(r)
        phi = mt["phi"]
        worst = 0.0
        for i, q in enumerate(("rho", "cp", "k", "mu")):
            for (T, v) in pwl_values(nf_tw, i):
                prim = {"rho": pm.rho_w(T), "cp": pm.cp_w(T), "k": pm.k_w(T), "mu": pm.mu_w(T)}
                part = {"rho": mt["rho"], "cp": mt["cp"],
                        "k": dict(mt["k"])[T], "mu": dict(mt["mu"])[T]}
                worst = max(worst, abs(pm.mixture_rules(phi, prim, part)[q] / v - 1.0))
        if worst > 5e-9:
            msgs.append("mixture rules vs the twin's nf tables: worst %.1e" % worst)
        rec("%-42s vs V2 %s (mixture vs twin tables %.1e, journal rounding)"
            % (cid, r["v2_twin_case_id"], worst), msgs)

    n_ok = sum(1 for _, ok in results if ok)
    print("\n%d / %d checks passed" % (n_ok, len(results)))
    print("RESULT      %s" % ("PASS -- V4 gives Fluent its twins' inputs wherever it should"
                              if n_ok == len(results) and results else "FAIL"))
    return 0 if (n_ok == len(results) and results) else 1


if __name__ == "__main__":
    sys.exit(main())
