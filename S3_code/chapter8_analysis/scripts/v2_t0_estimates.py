#!/usr/bin/env python3
"""Version 2, Task 0: estimates of the change in h at the new loadings, for use only if a solved case is late
(Chapter 8 agent, 14 November 2026, before any nanofluid reading exists).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/v2_t0_estimates.py
Reads:  analysis/generated/a07_equal_flow_all.csv (solved and interpolated cells at 0.3 and 0.6 %), a07_gap.csv (the
        exponents of k, rho c_p and mu at each solved flow, from the split of the gap between the two sets),
        a08_T.csv (TiO2 1 to 15 %, solved), the V5 property module (task0/WINDOWS_CFD_PACKAGE_V5/scripts/08_...)
Writes: analysis/generated/v2_t0_estimates.csv, v2_t0_check.csv, v2_t0_report.txt
Two estimators, both tested on the solved TiO2 cases at 1 and 2 % before they are used:
  linear  the line through the 0.3 and 0.6 % cells of a fluid, extended to the new loading (the brief's method)
  rule    ln(h/h_w) = a ln k_r + b ln (rho c_p)_r + c ln mu_r, with a, b, c of each flow, and the property ratios of
          the fluid at the new loading (ash rho_p 1886 kg/m3), at the inlet temperature 295.15 K
"""
import importlib.util
import os
import sys

import numpy as np
import pandas as pd

R = "REPORT/CHAPTERS/CH08_CFD_RESULTS"
G = f"{R}/analysis/generated"
spec = importlib.util.spec_from_file_location("pm6", f"{R}/task0/WINDOWS_CFD_PACKAGE_V5/scripts/08_PROPERTY_MODELS_V6.py")
PM = importlib.util.module_from_spec(spec)
_a, sys.argv = sys.argv, ["x"]
spec.loader.exec_module(PM)
sys.argv = _a
out = []
say = lambda *a: (print(*a), out.append(" ".join(str(x) for x in a)))  # noqa: E731

RES = [400, 800, 1200, 1600, 2000]
# ---------------------------------------------------------------- exponents of each solved flow, from a07_gap
gp = pd.read_csv(f"{G}/a07_gap.csv")
ex = []
for _, r in gp.iterrows():
    ex.append(dict(fluid=r.fluid, water_Re=r.water_Re, a=r.from_k / (100 * np.log(r.kA / r.kB)),
                   b=r.from_cp / (100 * np.log(r.cpA / r.cpB)), c=r.from_mu / (100 * np.log(r.muA / r.muB))))
EX = pd.DataFrame(ex)
say("exponents from the split of the gap (each fluid, solved flows):\n" + EX.round(4).to_string(index=False))
E = EX[EX.fluid == "TiO2"].set_index("water_Re")[["a", "b", "c"]]
E = E.reindex(RES).interpolate(method="index")                  # 800 and 1600 between the solved flows
say("exponents used (TiO2 rows; 800 and 1600 linear between solved flows):\n" + E.round(4).to_string())

T = 295.15
rw, cw, kw, mw = PM.rho_w(T), PM.cp_w(T), PM.k_w(T), PM.mu_w(T)
BASE = dict(set="rig", basefluid="frozen_inlet", T_nf_in_K="295.15", mu_model_override="", mu_rule_override="",
            cp_rule_override="", particle2="", phi2="0", shape2="", hybrid_blend="")


def ratios(fluid, phi, model, rho_ash, mu_rule=""):
    if fluid == "TiO2":
        r = dict(BASE, particle="TiO2", phi=str(phi), dp_nm="40", shape="spheres", mu_rule_override=mu_rule)
    elif fluid == "palm ash":
        r = dict(BASE, particle="PALM_ASH", phi=str(phi), dp_nm="12500", shape="bricks", rho_p_override=rho_ash)
    else:
        r = dict(BASE, particle="PALM_ASH", phi=str(phi / 2), particle2="TiO2", phi2=str(phi / 2), dp_nm="12500",
                 shape="bricks", shape2="spheres", hybrid_blend="total_phi", rho_p_override=rho_ash)
    p = PM._row_props(dict(r, prop_model=model), 0.0)
    return p["k"] / kw, p["rho"] * p["cp"] / (rw * cw), p["mu"] / mw


def rule(fluid, phi, model, rho_ash, Re, mu_rule=""):
    k, rc, m = ratios(fluid, phi, model, rho_ash, mu_rule)
    e = E.loc[Re]
    return 100 * (np.exp(e.a * np.log(k) + e.b * np.log(rc) + e.c * np.log(m)) - 1)


AL = pd.read_csv(f"{G}/a07_equal_flow_all.csv")
cell = lambda fl, ph, st, Re: float(AL[(AL.fluid == fl) & (AL.phi_pct == ph) & (AL.set == st) & (AL.water_Re == Re)].dh.iloc[0])  # noqa: E731

# ---------------------------------------------------------------- test on solved cases
TT = pd.read_csv(f"{G}/a08_T.csv")
chk = []
for ph in (1.0, 2.0):
    for Re in RES:
        s = float(TT[(TT.phi_pct == ph) & (TT.rule == "brinkman") & (TT.water_Re == Re)].dh_eqV.iloc[0])
        lin = cell("TiO2", 0.6, "B", Re) + (ph - 0.6) / 0.3 * (cell("TiO2", 0.6, "B", Re) - cell("TiO2", 0.3, "B", Re))
        ru = rule("TiO2", ph / 100, "model_B", "", Re)
        chk.append(dict(case="TiO2 %.0f %%, set B" % ph, water_Re=Re, solved=s, linear=lin, rule=ru,
                        err_linear=lin - s, err_rule=ru - s))
for fl in ("TiO2", "palm ash", "hybrid"):
    for st, model in (("A", "model_A"), ("B", "model_B")):
        for Re in (400, 1200, 2000):
            s = cell(fl, 0.6, st, Re)
            ru = rule(fl, 0.006, model, "2200", Re)       # the 0.6 % runs used the 2200 placeholder
            chk.append(dict(case="%s 0.6 %%, set %s" % (fl, st), water_Re=Re, solved=s, linear=np.nan, rule=ru,
                            err_linear=np.nan, err_rule=ru - s))
CK = pd.DataFrame(chk)
CK.to_csv(f"{G}/v2_t0_check.csv", index=False)
say("\ntest on solved cases (percentage points):\n" + CK.round(3).to_string(index=False))
say("\nworst |error|: linear %.3f, rule %.3f (TiO2 2 %%); rule on all 0.6 %% cells %.3f" % (
    CK[CK.case.str.contains("2 %")].err_linear.abs().max(), CK[CK.case.str.contains("2 %")].err_rule.abs().max(),
    CK[CK.case.str.contains("0.6")].err_rule.abs().max()))

# ---------------------------------------------------------------- estimates at the new loadings
est = []
for fl, ph, sets in (("palm ash", 0.02, ("A", "B")), ("hybrid", 0.02, ("A", "B")), ("TiO2", 0.02, ("A",))):
    for st in sets:
        model = "model_A" if st == "A" else "model_B"
        k, rc, m = ratios(fl, ph, model, "1886")
        for Re in RES:
            lin = np.nan
            if fl != "hybrid":
                lin = cell(fl, 0.6, st, Re) + (100 * ph - 0.6) / 0.3 * (cell(fl, 0.6, st, Re) - cell(fl, 0.3, st, Re))
            est.append(dict(fluid=fl, phi_pct=100 * ph, set=st, water_Re=Re, k_r=k, rhocp_r=rc, mu_r=m,
                            dh_rule=rule(fl, ph, model, "1886", Re), dh_linear=lin))
ES = pd.DataFrame(est)
ES.to_csv(f"{G}/v2_t0_estimates.csv", index=False)
say("\nestimates at the new loadings (equal volumetric flow, bulk-mean h, %):\n" + ES.round(4).to_string(index=False))
mean = ES.groupby(["fluid", "set"])[["dh_rule", "dh_linear"]].mean()
say("\nmeans of the five flows:\n" + mean.round(2).to_string())
open(f"{G}/v2_t0_report.txt", "w").write("\n".join(out) + "\n")
