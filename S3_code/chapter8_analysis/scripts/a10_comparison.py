#!/usr/bin/env python3
"""A10 our predictions beside published results, for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a10_comparison.py

Reads (read-only):
    analysis/generated/  a04_eq31.csv, a05_fit.csv, a05_channels.csv, a05_pr_exponent.csv, a06_water_curve.csv,
                         a06_bases.csv, a06_tio2_5pct.csv, a07_duty.csv, a07_hybrid.csv, a08_T.csv, a08_D.csv,
                         a08_rule.csv
    analysis/lit_extracts/  a10_published_properties.csv, a10_published_gains.csv
        (typed from the held PDFs, each row with its page; every value was found in the PDF text on 7 Oct 2026)
The published fluids are put into OUR exchanger: their property ratios go through a reduced law whose exponents
were measured by the solved runs (block D and water's own curve), and the law is first checked against the solved
runs it did not use (block T, 50 runs; the project's fluids). Nothing here is a new CFD result.
Equal pumping power follows decision D-231, and no value is given outside water's solved range.
Writes into analysis/generated/:
    a10_law_check.csv, a10_published_fluids.csv, a10_equal_lambda.csv, a10_tavousi.csv, a10_property_rules.csv,
    a10_bounds.csv, a10_published_fluids_by_flow.csv, a10_alhulaifi_2024b.csv,
    a10_report.txt
"""
import os
import numpy as np
import pandas as pd
from scipy.interpolate import PchipInterpolator

A = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis"
G = f"{A}/generated"
LIT = f"{A}/lit_extracts"
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 300)
pd.set_option("display.max_columns", 40)
RES = np.array([400, 800, 1200, 1600, 2000])

# =========================================================================== 0. the exponents the runs measured
rule = pd.read_csv(f"{G}/a08_rule.csv").set_index("water_Re")
wc = pd.read_csv(f"{G}/a06_water_curve.csv").set_index("Re")
ln_m, ln_h, ln_W = np.log(wc.mdot.values), np.log(wc.h.values), np.log(wc.W.values)
h_of_m = PchipInterpolator(ln_m, ln_h)
b_at = h_of_m.derivative()(ln_m)                      # d ln h / d ln flow on water's own curve
EXP = pd.DataFrame({"a": rule.a.values, "b": b_at, "c15": rule.c_mu15.values, "c3": rule.c_mu3.values,
                    "d15": rule.d_mu15.values, "d3": rule.d_mu3.values, "beta": rule.beta_used.values,
                    "m": rule.m_mu15.values}, index=RES)
say("0. EXPONENTS MEASURED BY THE RUNS (rig conditions), per water flow")
say(EXP.round(4).to_string())


def expo(name, lnflow):
    """exponent at a flow, linear in ln(flow) between water's five flows, held constant outside them"""
    return float(np.interp(lnflow, ln_m, EXP[name].values))


def mu_blend(lo, hi, mu_r):
    """block D solved viscosity ratios 1.5 and 3: use the 1.5 value up to 1.5, blend in ln(mu) to 3, hold beyond"""
    if mu_r <= 1.5:
        return lo
    t = min(1.0, (np.log(mu_r) - np.log(1.5)) / (np.log(3.0) - np.log(1.5)))
    return lo + t * (hi - lo)


def ln_h_water(lnflow):
    """ln h of water at a flow; beyond the solved flows continue with the end slope (flagged by the caller)"""
    if lnflow > ln_m[-1]:
        return ln_h[-1] + b_at[-1] * (lnflow - ln_m[-1])
    if lnflow < ln_m[0]:
        return ln_h[0] + b_at[0] * (lnflow - ln_m[0])
    return float(h_of_m(lnflow))


def predict(k_r, mu_r, rho_r, cp_r, Re):
    """change in h, per cent, of a fluid with these property ratios in our exchanger at water's flow Re:
    at equal volumetric flow, at the same Re and at equal pumping power (None outside water's solved range)"""
    i = int(np.where(RES == Re)[0][0])
    lf = ln_m[i]
    rc = rho_r * cp_r
    c = mu_blend(EXP.c15[Re], EXP.c3[Re], mu_r)
    d = mu_blend(EXP.d15[Re], EXP.d3[Re], mu_r)
    eqV = EXP.a[Re] * np.log(k_r) + EXP.b[Re] * np.log(rc) + c * np.log(mu_r)
    # same Re: the fluid runs at mu_r/rho_r times water's volumetric flow
    lf2 = lf + np.log(mu_r / rho_r)
    c2 = mu_blend(expo("c15", lf2), expo("c3", lf2), mu_r)
    sameRe = (ln_h_water(lf2) - ln_h[i]) + expo("a", lf2) * np.log(k_r) + expo("b", lf2) * np.log(rc) \
        + c2 * np.log(mu_r)
    sameRe_in = lf2 <= ln_m[-1] + 1e-9
    # equal pumping power (D-231): water's h at the fluid's pumping power, W_r = mu_r^d at equal flow
    lnW = ln_W[i] + d * np.log(mu_r)
    eqW = eqV - EXP.beta[Re] * d * np.log(mu_r) if lnW <= ln_W[-1] + 1e-9 else np.nan
    pc = lambda v: 100 * (np.exp(v) - 1)
    return pc(eqV), pc(sameRe), bool(sameRe_in), (pc(eqW) if eqW == eqW else np.nan)


# =========================================================================== 1. check the law on solved runs
say("\n1. THE REDUCED LAW AGAINST SOLVED RUNS IT DID NOT USE")
T = pd.read_csv(f"{G}/a08_T.csv")
rows = []
for _, r in T.iterrows():
    eV, sR, _, eW = predict(r.k_r, r.mu_r, r.rho_r, r.cp_r, int(r.water_Re))
    rows.append(dict(set="block T TiO2 %g %% %s" % (r.phi_pct, r.rule), water_Re=int(r.water_Re), basis="equal flow",
                     k_r=r.k_r, mu_r=r.mu_r, solved=r.dh_eqV, law=eV))
    if bool(r.in_range) and eW == eW and r.dh_eqW == r.dh_eqW:
        rows.append(dict(set="block T TiO2 %g %% %s" % (r.phi_pct, r.rule), water_Re=int(r.water_Re),
                         basis="equal power", k_r=r.k_r, mu_r=r.mu_r, solved=r.dh_eqW, law=eW))
B = pd.read_csv(f"{G}/a06_bases.csv")
for _, r in B[B.solved == "yes"].iterrows():
    eV, sR, sin, eW = predict(r.k_ratio, r.mu_ratio, r.rho_ratio, r.cp_ratio, int(r.water_Re))
    lab = "project %s set %s" % (r.fluid, r["set"])
    if r.basis == "equal volumetric flow":
        rows.append(dict(set=lab, water_Re=int(r.water_Re), basis="equal flow", k_r=r.k_ratio, mu_r=r.mu_ratio,
                         solved=r.dh, law=eV))
    elif r.basis == "same Re" and sin:
        rows.append(dict(set=lab, water_Re=int(r.water_Re), basis="same Re", k_r=r.k_ratio, mu_r=r.mu_ratio,
                         solved=r.dh, law=sR))
    elif r.basis == "equal pumping power" and eW == eW:
        rows.append(dict(set=lab, water_Re=int(r.water_Re), basis="equal power", k_r=r.k_ratio, mu_r=r.mu_ratio,
                         solved=r.dh, law=eW))
# the same-Re route on the other two condition sets (reference study's fluids at 5 %; TiO2 5 % on "ours")
ch_ = pd.read_csv(f"{G}/a05_channels.csv")
en_ = pd.read_csv(f"{G}/a04_enhancements.csv").set_index(["Re", "fluid"])
pr_ = pd.read_csv(f"{G}/a04_properties.csv").set_index("fluid")
for _, r in ch_.iterrows():
    for blk, cp_r, col in (("S1", r.cp_ratio, "S1_dh"), ("S2", pr_.cp_vol_ratio[r.fluid], "S2_dh")):
        eV, sR, sin, eW = predict(r.k_ratio, r.mu_ratio, r.rho_ratio, cp_r, int(r.Re))
        if sin:
            rows.append(dict(set="reference study %s %s 5 %%" % (blk, r.fluid), water_Re=int(r.Re),
                             basis="same Re, other conditions", k_r=r.k_ratio, mu_r=r.mu_ratio,
                             solved=en_.loc[(r.Re, r.fluid), col], law=sR))
chk = pd.DataFrame(rows)
chk["diff_pts"] = chk.law - chk.solved
chk.to_csv(f"{G}/a10_law_check.csv", index=False)
for bas, g in chk.groupby("basis"):
    big = g.loc[g.diff_pts.abs().idxmax()]
    say(f"   {bas:12s} {len(g):3d} runs: law minus solved {g.diff_pts.min():+.2f} to {g.diff_pts.max():+.2f} point, "
        f"rms {np.sqrt((g.diff_pts**2).mean()):.2f}; solved values span {g.solved.min():+.1f} to {g.solved.max():+.1f} %;"
        f" worst at {big['set']} Re {big.water_Re}")
low = chk[chk.solved.abs() < 12]
say(f"   runs with a solved change below 12 % ({len(low)}): law minus solved {low.diff_pts.min():+.2f} to "
    f"{low.diff_pts.max():+.2f} point, rms {np.sqrt((low.diff_pts**2).mean()):.2f}")
LAW_RMS = {b: float(np.sqrt((g.diff_pts**2).mean())) for b, g in chk.groupby("basis")}

# =========================================================================== 2. the published fluids in our exchanger
say("\n2. PUBLISHED FLUIDS (their property ratios) IN OUR EXCHANGER")
P = pd.read_csv(f"{LIT}/a10_published_properties.csv")
RHO_W, CP_W = 997.0, 4179.0            # water as printed in Tavousi (2024) Table 3.2; ratios are insensitive to it
AL = dict(rho=3970.0, cp=765.0)        # alumina as printed in Mikkola et al. (2018) Table 1


def mix(phi_pct, part):
    f = phi_pct / 100
    rho_r = 1 + f * (part["rho"] / RHO_W - 1)
    rc_r = (1 - f) + f * part["rho"] * part["cp"] / (RHO_W * CP_W)
    return rho_r, rc_r / rho_r


Tt = T[(T.rule == "brinkman") & (T.water_Re == 800)].set_index("phi_pct")
out = []
for _, r in P.iterrows():
    k_r, mu_r, rho_r, cp_r = r.k_r, r.mu_r, r.rho_r, r.cp_r
    f = r.phi_pct / 100
    if r.key.startswith("liu_"):
        k_r, mu_r = 1 + 4.5503 * f, 1 + 2.5 * f + 6.2 * f * f
    if r.fluid == "Al2O3" and not (rho_r == rho_r):
        rho_r, cp_r = mix(r.phi_pct, AL)
    if r.key.startswith("bus_tio2"):
        rho_r, cp_r = float(Tt.rho_r[r.phi_pct]), float(Tt.cp_r[r.phi_pct])
        mu_r = r.Pr_r_printed * k_r / cp_r
    rc = rho_r * cp_r
    res = {Re: predict(k_r, mu_r, rho_r, cp_r, int(Re)) for Re in RES}
    eV = np.array([res[Re][0] for Re in RES])
    sR = np.array([res[Re][1] for Re in RES])
    sin = np.array([res[Re][2] for Re in RES])
    eW = np.array([res[Re][3] for Re in RES])
    keff = {Re: k_r * rc ** (EXP.b[Re] / EXP.a[Re]) for Re in RES}
    be = {Re: keff[Re] ** EXP.m[Re] for Re in RES}
    inD = (0.975 <= k_r <= 1.42) and (mu_r <= 3.05)
    out.append(dict(key=r.key, study=r.study, fluid=r.fluid, phi_pct=r.phi_pct, kind=r.kind, k_r=k_r, mu_r=mu_r,
                    rho_r=rho_r, cp_r=cp_r, rhocp_r=rc, Pr_r=mu_r * cp_r / k_r,
                    k_eff_400=keff[400], k_eff_2000=keff[2000], breakeven_mu_400=be[400], breakeven_mu_2000=be[2000],
                    pays_at_400=mu_r < be[400], pays_at_2000=mu_r < be[2000],
                    eqV_min=eV.min(), eqV_max=eV.max(),
                    sameRe_min=np.nanmin(np.where(sin, sR, np.nan)) if sin.any() else np.nan,
                    sameRe_max=np.nanmax(np.where(sin, sR, np.nan)) if sin.any() else np.nan,
                    sameRe_flows_in_range=int(sin.sum()),
                    eqW_min=np.nanmin(eW) if (eW == eW).any() else np.nan,
                    eqW_max=np.nanmax(eW) if (eW == eW).any() else np.nan,
                    eqW_flows_in_range=int((eW == eW).sum()), inside_block_D_range=inD))
PF = pd.DataFrame(out)
PF.to_csv(f"{G}/a10_published_fluids.csv", index=False)
byflow = []
for _, r in PF.iterrows():
    for Re in RES:
        eV, sR, sin, eW = predict(r.k_r, r.mu_r, r.rho_r, r.cp_r, int(Re))
        byflow.append(dict(key=r.key, water_Re=int(Re), dh_equal_flow=eV, dh_same_Re=sR if sin else np.nan,
                           dNu_same_Re=100 * ((1 + sR / 100) / r.k_r - 1) if sin else np.nan,
                           dh_equal_power=eW))
BF = pd.DataFrame(byflow)
BF.to_csv(f"{G}/a10_published_fluids_by_flow.csv", index=False)
show = PF[["key", "phi_pct", "k_r", "mu_r", "rhocp_r", "Pr_r", "breakeven_mu_400", "breakeven_mu_2000", "pays_at_400",
           "pays_at_2000", "eqV_min", "eqV_max", "sameRe_min", "sameRe_max", "sameRe_flows_in_range", "eqW_min",
           "eqW_max", "eqW_flows_in_range", "inside_block_D_range"]]
say(show.round(3).to_string())
meas = PF[PF.kind != "modelled"]
say(f"\n   measured fluids: {len(meas)}; pay at equal pumping power at the Re-400 flow: {int(meas.pays_at_400.sum())}, "
    f"at the Re-2000 flow: {int(meas.pays_at_2000.sum())}")
say("   those that pay at both ends:", ", ".join(meas[meas.pays_at_400 & meas.pays_at_2000].key))
say("   those that pay at neither end:", ", ".join(meas[~meas.pays_at_400 & ~meas.pays_at_2000].key))
say("   those that change side with the flow:", ", ".join(meas[meas.pays_at_400 != meas.pays_at_2000].key))

# =========================================================================== 3. equal Lambda: the similarity statement
say("\n3. AT EQUAL LAMBDA (the reference study's own parameter): nanofluid Nu against water's own curve")
E = pd.read_csv(f"{G}/a04_eq31.csv")
w = E[(E.fluid == "water")].sort_values("Lambda")
fw = PchipInterpolator(np.log(w.Lambda.values), np.log(w.Nu_cfd.values))
rows = []
for _, r in E[E.fluid != "water"].iterrows():
    inr = w.Lambda.min() <= r.Lambda <= w.Lambda.max()
    nu_w = float(np.exp(fw(np.log(r.Lambda)))) if inr else np.nan
    rows.append(dict(block=r.block, fluid=r.fluid, Re=r.Re, Lambda=r.Lambda, Nu=r.Nu_cfd, Nu_water_same_Lambda=nu_w,
                     dev_pct=100 * (r.Nu_cfd / nu_w - 1) if inr else np.nan, in_range=inr))
EL = pd.DataFrame(rows)
EL.to_csv(f"{G}/a10_equal_lambda.csv", index=False)
say(f"   water's Lambda spans {w.Lambda.min():.3f} to {w.Lambda.max():.3f}")
for blk, g in EL.groupby("block"):
    gi = g[g.in_range]
    say(f"   {blk}: {len(gi)} of {len(g)} nanofluid runs inside water's range; Nu differs from water's at the same "
        f"Lambda by {gi.dev_pct.min():+.2f} to {gi.dev_pct.max():+.2f} %, rms {np.sqrt((gi.dev_pct**2).mean()):.2f} %")
    say("      by fluid:", "; ".join(f"{fl} {x.dev_pct.min():+.2f} to {x.dev_pct.max():+.2f}"
                                     for fl, x in gi.groupby("fluid")))
say("   so the gain in h at equal Lambda equals the gain in k within that margin (h = Nu k / D).")

# =========================================================================== 4. Tavousi (2024): same geometry
say("\n4. TAVOUSI (2024), SAME GEOMETRY, phi 5 %, Re 1200, same Re: his property table through our fitted law")
fit = pd.read_csv(f"{G}/a05_fit.csv").set_index("Re")
ch = pd.read_csv(f"{G}/a05_channels.csv")
pe = pd.read_csv(f"{G}/a05_pr_exponent.csv")
cu = ch[(ch.Re == 400) & (ch.fluid == "Cu")].iloc[0]
Pr_w = pe[(pe.Re == 400) & (pe.fluid == "Cu")].Pr_S1.iloc[0] / (cu.mu_ratio * cu.cp_ratio / cu.k_ratio)
xs = np.log(np.r_[pe.Pr_S1.values, pe.Pr_S2.values] / Pr_w)
say(f"   the law of A05 was fitted for Pr ratios {np.exp(xs.min()):.3f} to {np.exp(xs.max()):.3f} "
    f"and k ratios {ch.k_ratio.min():.3f} to {ch.k_ratio.max():.3f}")
printed = {"tav_sio2_5": 18.4, "tav_cuo_5": 9.8}
rows = []
for _, r in PF[PF.key.str.startswith("tav_")].iterrows():
    x, y = np.log(r.Pr_r), np.log(r.k_r)
    for Re in RES:
        c_ = fit.loc[Re]
        dNu = 100 * (np.exp(c_.a * x + c_.b * x * x + c_.m * y) - 1)
        eV, sR, sin, eW = predict(r.k_r, r.mu_r, r.rho_r, r.cp_r, int(Re))
        rows.append(dict(key=r.key, fluid=r.fluid, Re=Re, Pr_r=r.Pr_r, k_r=r.k_r, V_ratio=r.mu_r / r.rho_r,
                         dNu_fitted_law=dNu, dh_fitted_law=100 * ((1 + dNu / 100) * r.k_r - 1),
                         dNu_rig_law=100 * ((1 + sR / 100) / r.k_r - 1) if sin else np.nan,
                         dP_same_Re_pct=100 * (r.mu_r ** 2 / r.rho_r - 1),
                         printed_dNu=printed.get(r.key, np.nan) if Re == 1200 else np.nan))
TV = pd.DataFrame(rows)
TV.to_csv(f"{G}/a10_tavousi.csv", index=False)
say(TV[TV.Re == 1200].round(3).to_string())
say("   all five Re, fitted law, dNu %:")
say(TV.pivot(index="fluid", columns="Re", values="dNu_fitted_law").round(2).to_string())

# =========================================================================== 5. property rules against measured values
say("\n5. THE TWO PROPERTY SETS AGAINST THE MEASURED RATIOS IN THE HELD PAPERS")
K_W = 0.613                                        # water, Tavousi Table 3.2
KP = {"Al2O3": 36.0, "SiO2": 1.38, "TiO2": 8.4}    # Mikkola Table 1 (alumina, silica); project value (TiO2)
rows = []
for _, r in meas.iterrows():
    f = r.phi_pct / 100
    kA, muA, muB = (1 + f) ** 1.37, (1 + f) ** 11.3, (1 - f) ** -2.5
    kap = KP.get(r.fluid, np.nan) / K_W
    kB = (kap + 2 + 2 * f * (kap - 1)) / (kap + 2 - f * (kap - 1)) if kap == kap else np.nan
    rows.append(dict(key=r.key, fluid=r.fluid, phi_pct=r.phi_pct, k_measured=r.k_r, k_setA=kA, k_Maxwell=kB,
                     mu_measured=r.mu_r, mu_setA=muA, mu_Brinkman=muB,
                     mu_where=("below Brinkman" if r.mu_r < muB else "between the two" if r.mu_r <= muA
                               else "above set A")))
PR = pd.DataFrame(rows)
PR.to_csv(f"{G}/a10_property_rules.csv", index=False)
say(PR.round(4).to_string())
say("   viscosity:", PR.mu_where.value_counts().to_dict())
sph = PR[PR.fluid.isin(["Al2O3", "SiO2", "TiO2"])]
say(f"   conductivity, {len(sph)} oxide fluids: measured minus set A {100*(sph.k_measured-sph.k_setA).min():+.1f} to "
    f"{100*(sph.k_measured-sph.k_setA).max():+.1f} points; measured minus Maxwell "
    f"{100*(sph.k_measured-sph.k_Maxwell).min():+.1f} to {100*(sph.k_measured-sph.k_Maxwell).max():+.1f} points")
say("   our set B for TiO2 (block T): k ratio %.4f at 5 %% and %.4f at 10 %%; measured 1.12 and 1.22"
    % (Tt.k_r[5.0], Tt.k_r[10.0]))
say("   exponent of k implied by Buschmann's printed entrance and developed gains: alumina "
    "%.3f, zirconia %.3f; ours %.3f (Re-2000 flow) to %.3f (Re-400 flow)"
    % (np.log(1.17) / np.log(1.27), np.log(1.02) / np.log(1.03), EXP.a[2000], EXP.a[400]))

# =========================================================================== 6. what effective properties can deliver
say("\n6. REPORTED GAINS BESIDE WHAT ANY EFFECTIVE CONDUCTIVITY CAN DELIVER")
Gn = pd.read_csv(f"{LIT}/a10_published_gains.csv")
t6 = B[(B.fluid == "TiO2") & (B.basis == "same Re") & (B.solved == "yes")]
sA, sB = t6[t6["set"] == "A"].dh, t6[t6["set"] == "B"].dh
say(f"   our TiO2 0.6 % at the same Re, solved: set A {sA.min():+.2f} to {sA.max():+.2f} %, set B {sB.min():+.2f} to "
    f"{sB.max():+.2f} %; one third of it, for 0.2 %: set A {sA.min()/3:+.2f} to {sA.max()/3:+.2f} %, "
    f"set B {sB.min()/3:+.2f} to {sB.max()/3:+.2f} %")


def bounds(phi_pct, kp, kf):
    f = phi_pct / 100
    kap = kp / kf
    return (kap + 2 + 2 * f * (kap - 1)) / (kap + 2 - f * (kap - 1)), f * kap + (1 - f)


rows = []
for lab, phi, kp, kf, rep in (("TiO2 0.20 % in water (Wu et al. 2026)", 0.20, 8.4, K_W, "h +27.65 %"),
                              ("ZnO 0.1 % in ethylene glycol (Alam et al. 2022)", 0.1, 29.0, 0.26, "h x 5.9"),
                              ("ZnO 0.3 % in ethylene glycol (Alam et al. 2022)", 0.3, 29.0, 0.26, "h x 11.6"),
                              ("TiO2 0.6 % in water (ours)", 0.6, 8.4, K_W, "")):
    mx, par = bounds(phi, kp, kf)
    rows.append(dict(fluid=lab, Maxwell_k_pct=100 * (mx - 1), parallel_bound_k_pct=100 * (par - 1), reported=rep))
BD = pd.DataFrame(rows)
BD.to_csv(f"{G}/a10_bounds.csv", index=False)
say(BD.round(2).to_string())
D7 = pd.read_csv(f"{G}/a07_duty.csv")
say(f"   our duty at equal volumetric flow, 0.6 % fluids, both sets: {D7.dQ.min():+.2f} to {D7.dQ.max():+.2f} %")
em = B[(B.basis == "equal mass flow") & (B.solved == "yes")]
say(f"   our duty at equal mass flow, 0.6 % fluids, both sets: {em.dQ.min():+.2f} to {em.dQ.max():+.2f} %; "
    f"h {em.dh.min():+.2f} to {em.dh.max():+.2f} %")
H = pd.read_csv(f"{G}/a07_hybrid.csv")
say(f"   our hybrid minus the mean of its parents, h, {len(H)} rows: largest {H.hyb_minus_mean_h.abs().max():.4f} point")
say("   by flow, selected published fluids (h at equal flow / h at same Re / Nu at same Re / h at equal power, %):")
say(BF[BF.key.isin(["liu_al_5", "mik_sio2_181", "mik_al_10", "mey_cnt_033", "mey_cnt_075", "bus_tio2_5",
                    "bus_tio2_10", "bus_al_188"])].round(2).to_string())
t5 = pd.read_csv(f"{G}/a06_tio2_5pct.csv")
say("   our TiO2 5 % ('ours' conditions, Re 800):")
say(t5[["set", "basis", "dh", "dNu", "k_ratio", "mu_ratio"]].round(2).to_string())
t5r = T[(T.phi_pct.isin([5.0, 10.0]))]
say("   our TiO2 5 and 10 % on the rig (block T), equal flow and equal power, by rule:")
say(t5r.groupby(["phi_pct", "rule"]).agg(k_r=("k_r", "mean"), mu_r=("mu_r", "mean"), eqV_min=("dh_eqV", "min"),
                                         eqV_max=("dh_eqV", "max"), eqW_min=("dh_eqW", "min"),
                                         eqW_max=("dh_eqW", "max")).round(3).to_string())

# =========================================================================== 7. Alhulaifi (2024b): its conductivity
say("\n7. ALHULAIFI (2024b), TURBULENT TiO2: printed conductivities against the ratio form of set A")
K24 = {0.0: 0.606226774, 0.2: 0.623608995, 0.4: 0.625314903, 0.6: 0.627022068}   # Tables 2 and 3, pp. 5 and 7
rows = []
for phi, rep in ((0.2, 1.9), (0.4, 2.7), (0.6, 3.5)):
    kr = K24[phi] / K24[0.0]
    ka = (1 + phi / 100) ** 1.37
    rows.append(dict(phi_pct=phi, k_ratio_printed=kr, k_ratio_setA=ka, offset_pts=100 * (kr - ka), reported_dh=rep))
A24 = pd.DataFrame(rows)
A24.to_csv(f"{G}/a10_alhulaifi_2024b.csv", index=False)
say(A24.round(4).to_string())
say(f"   the printed ratios exceed the ratio form by {A24.offset_pts.min():.2f} to {A24.offset_pts.max():.2f} points "
    f"at every loading; rise in k from 0.2 to 0.6 %: printed {100*(A24.k_ratio_printed.iloc[-1]-A24.k_ratio_printed.iloc[0]):.2f} "
    f"points, ratio form {100*(A24.k_ratio_setA.iloc[-1]-A24.k_ratio_setA.iloc[0]):.2f} points")

with open(f"{G}/a10_report.txt", "w") as fh:
    fh.write("\n".join(_lines) + "\n")
