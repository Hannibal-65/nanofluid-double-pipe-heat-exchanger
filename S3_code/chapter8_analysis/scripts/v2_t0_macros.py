#!/usr/bin/env python3
"""Version 2: the number macros of the predictions at the loadings of Run Sheets v1.2 (Section 8.9), prefix nv.

Run from the project root, after v2_t0_estimates.py:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/v2_t0_macros.py
Reads:  analysis/generated/v2_t0_estimates.csv, v2_t0_check.csv, a08_T.csv; the V5 property module
Writes: chapter/num/s8_12.tex (macros), chapter/ledger/s8_12.csv (macro, value, source)
Version 1 (14 Nov 2026): every value is an estimate of the property rule. When campaign V5 returns, the solved values
replace the estimates here (and the status macro nvStatus changes), with the solve times in draft/PREDICTIONS_ADDENDUM_V2.md.
"""
import importlib.util
import sys

import numpy as np
import pandas as pd

R = "REPORT/CHAPTERS/CH08_CFD_RESULTS"
G = f"{R}/analysis/generated"
ES = pd.read_csv(f"{G}/v2_t0_estimates.csv")
CK = pd.read_csv(f"{G}/v2_t0_check.csv")
TT = pd.read_csv(f"{G}/a08_T.csv")
M, L = [], []


def sg(x, nd=2):
    s = f"{abs(x):.{nd}f}"
    return ("\\ensuremath{-}" if round(x, nd) < 0 else "+") + s


def put(name, val, src):
    M.append(f"\\newcommand{{\\{name}}}{{{val}}}")
    L.append((name, val.replace("\\ensuremath{-}", "-"), src))


FT = dict(zip((400, 800, 1200, 1600, 2000), "abcde"))
TAG = {"TiO2": "Ti", "palm ash": "Ash", "hybrid": "Hyb"}
for (fl, st), g in ES.groupby(["fluid", "set"]):
    t = TAG[fl] + st
    for _, r in g.iterrows():
        put(f"nv{t}F{FT[int(r.water_Re)]}", sg(r.dh_rule), f"v2_t0_estimates.csv: {fl} 2 %, set {st}, water_Re {int(r.water_Re)}, dh_rule (estimate)")
    put(f"nv{t}Fm", sg(g.dh_rule.mean()), f"v2_t0_estimates.csv: {fl} 2 %, set {st}, mean of dh_rule over the five flows (estimate)")
    r0 = g.iloc[0]
    put(f"nv{t}Kr", f"{r0.k_r:.4f}", f"v2_t0_estimates.csv: {fl} 2 %, set {st}, k_r at 295.15 K")
    put(f"nv{t}Rc", f"{r0.rhocp_r:.4f}", f"v2_t0_estimates.csv: {fl} 2 %, set {st}, rhocp_r at 295.15 K")
    put(f"nv{t}Mu", f"{r0.mu_r:.4f}", f"v2_t0_estimates.csv: {fl} 2 %, set {st}, mu_r at 295.15 K")
# TiO2 2 %, set B: solved and frozen (campaign V4)
tb = TT[(TT.phi_pct == 2.0) & (TT.rule == "brinkman")].sort_values("water_Re")
for _, r in tb.iterrows():
    put(f"nvTiBF{FT[int(r.water_Re)]}", sg(r.dh_eqV), f"a08_T.csv: TiO2 2 %, brinkman, water_Re {int(r.water_Re)}, dh_eqV (solved, frozen)")
put("nvTiBFm", sg(tb.dh_eqV.mean()), "a08_T.csv: TiO2 2 %, brinkman, mean of dh_eqV over the five flows (solved, frozen)")
# the test of the rule on solved cases
two = CK[CK.case == "TiO2 2 %, set B"]
put("nvErrTwo", f"{two.err_rule.abs().max():.2f}", "v2_t0_check.csv: TiO2 2 % set B, max |err_rule|")
put("nvErrSix", f"{CK[CK.case.str.contains('0.6')].err_rule.abs().max():.2f}", "v2_t0_check.csv: all 0.6 % cells, max |err_rule|")
put("nvErrLin", f"{two.err_linear.abs().max():.2f}", "v2_t0_check.csv: TiO2 2 % set B, max |err_linear|")
ash_b = ES[(ES.fluid == "palm ash") & (ES.set == "B")]
put("nvAshBLin", sg(ash_b.dh_linear.mean()), "v2_t0_estimates.csv: palm ash 2 %, set B, mean of dh_linear (the straight line through 0.3 and 0.6 %)")
# the ash conductivity placeholder: set B at k_p 1.0 and 1.5 W/m K (same rule)
spec = importlib.util.spec_from_file_location("pm6", f"{R}/task0/WINDOWS_CFD_PACKAGE_V5/scripts/08_PROPERTY_MODELS_V6.py")
PM = importlib.util.module_from_spec(spec)
_a, sys.argv = sys.argv, ["x"]
spec.loader.exec_module(PM)
sys.argv = _a
E = pd.read_csv(f"{G}/a07_gap.csv")
ex = []
for _, r in E[E.fluid == "TiO2"].iterrows():
    ex.append(dict(water_Re=r.water_Re, a=r.from_k / (100 * np.log(r.kA / r.kB)), b=r.from_cp / (100 * np.log(r.cpA / r.cpB)),
                   c=r.from_mu / (100 * np.log(r.muA / r.muB))))
EX = pd.DataFrame(ex).set_index("water_Re").reindex([400, 800, 1200, 1600, 2000]).interpolate(method="index")
T = 295.15
rw, cw, kw, mw = PM.rho_w(T), PM.cp_w(T), PM.k_w(T), PM.mu_w(T)
row = dict(set="rig", basefluid="frozen_inlet", T_nf_in_K="295.15", mu_model_override="", mu_rule_override="", cp_rule_override="",
           particle2="", phi2="0", shape2="", hybrid_blend="", particle="PALM_ASH", phi="0.02", dp_nm="12500", shape="bricks",
           rho_p_override="1886", prop_model="model_B")
P = PM.PARTICLES["PALM_ASH"]
k0 = P["k"]
for kp, name in ((1.0, "nvAshKpOne"), (1.5, "nvAshKpOneHalf")):
    P["k"] = kp
    p = PM._row_props(row, 0.0)
    dh = 100 * (np.exp(EX.a * np.log(p["k"] / kw) + EX.b * np.log(p["rho"] * p["cp"] / (rw * cw)) + EX.c * np.log(p["mu"] / mw)) - 1)
    put(name, sg(dh.mean()), f"rule with ash k_p {kp} W/m K, palm ash 2 %, set B, mean of five flows (v2_t0_macros.py)")
P["k"] = k0
assert P["k"] == 0.5 and P["rho"] == 2200.0
put("nvAshRho", "1886", "F-697: the team's flask measurement, 10 Nov 2026")
put("nvStatus", "estimated", "version 1 of PREDICTIONS_ADDENDUM_V2.md: estimates; becomes 'solved' with campaign V5")
open(f"{R}/chapter/num/s8_12.tex", "w").write("% s8_12.tex: predictions at the loadings of Run Sheets v1.2 (prefix nv), v2_t0_macros.py\n" + "\n".join(M) + "\n")
pd.DataFrame(L, columns=["macro", "value", "source"]).to_csv(f"{R}/chapter/ledger/s8_12.csv", index=False)
print(len(M), "macros"); print("\n".join(M))
