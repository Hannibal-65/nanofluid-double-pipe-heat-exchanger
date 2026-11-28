#!/usr/bin/env python3
"""A11 limits and threats: the sizes quoted in the analysis, for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root, after a07 and a08:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a11_threats.py

Reads (read-only): the campaign tables through a06_bases.load_campaigns(); analysis/generated/a08_rule.csv.
Water properties: Alhulaifi (2025), Eqs. 5-8. Particle values: the campaign's inputs (TiO2 4250 kg/m3, 40 nm; palm
ash 2200 kg/m3, cut 5 to 8 micrometres).
Writes REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a11_report.txt and a11_*.csv
"""
import os, sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a06_bases import load_campaigns  # noqa: E402

OUT = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
G, D_I, D_O, L = 9.81, 0.014, 0.016, 1.8
RES = (400, 800, 1200, 1600, 2000)
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


def rho_w(T): return -3e-3 * T ** 2 + 1.505 * T + 816.781
def cp_w(T): return -4.63e-5 * T ** 3 + 0.0552 * T ** 2 - 20.86 * T + 6719.637
def mu_w(T): return 2.414e-5 * 10 ** (247.8 / (T - 140.0))
def k_w(T): return 0.6067 * (-1.26523 + 3.704 * (T / 298.15) - 1.43955 * (T / 298.15) ** 2)
def beta_w(T): return (6e-3 * T - 1.505) / rho_w(T)           # -(1/rho) d rho/dT from Eq. 5


pd.set_option("display.width", 250)
V2, V3, V4 = load_campaigns()
v2i = V2.set_index("case_id")
ALL = pd.concat([V2.assign(c="V2"), V3.assign(c="V3"), V4.assign(c="V4")], ignore_index=True, sort=False)

say("=" * 100)
say("1. IS THE FLOW LAMINAR IN EVERY RUN?")
re_own = ALL.Re_actual.fillna(ALL.Re_check)
say(f"largest tube Reynolds number at the bulk properties over the 413 runs: {re_own.max():.0f} "
    f"({ALL.loc[re_own.idxmax(), 'case_id']}); runs above 2000: {int((re_own > 2000.6).sum())}; above 2100: {int((re_own > 2100).sum())}")
w = v2i.loc["B4_rig_water_p000_mB_Re2000"]
say(f"rig water at Re 2000: Reynolds number with the outlet viscosity "
    f"{w.Re_check * mu_w(w.T_bulk_nf_K) / mu_w(w.T_nf_out_K):.0f}, with the mean wall viscosity "
    f"{w.Re_check * mu_w(w.T_bulk_nf_K) / mu_w(w.T_wall_i_K):.0f}; annulus Reynolds number 800 in every run")

say("\n" + "=" * 100)
say("2. DO THE PARTICLES FOLLOW THE WATER? relaxation time t_p = rho_p d^2 / (18 mu), Stokes number t_p V / D")
rows = []
T22 = 295.15
for name, rho_p, d in (("TiO2, 40 nm", 4250, 40e-9), ("palm ash, 5 um", 2200, 5e-6), ("palm ash, 8 um", 2200, 8e-6),
                       ("palm ash, 15 um (unclassified)", 2200, 15e-6)):
    tp = rho_p * d ** 2 / (18 * mu_w(T22))
    vs = (rho_p - rho_w(T22)) * G * d ** 2 / (18 * mu_w(T22))
    for re_ in (400, 2000):
        ww = v2i.loc[f"B4_rig_water_p000_mB_Re{re_}"]
        V = ww.V_mean_m_s
        rows.append(dict(particle=name, Re=re_, t_p_s=tp, stokes=tp * V / D_I, settling_um_per_s=1e6 * vs,
                         residence_s=L / V, fall_mm=1000 * vs * L / V, fall_pct_of_bore=100 * vs * L / V / D_I))
PT = pd.DataFrame(rows)
PT.to_csv(os.path.join(OUT, "a11_particles.csv"), index=False)
say(PT.to_string(index=False, float_format=lambda x: f"{x:.3g}"))

say("\n" + "=" * 100)
say("3. BUOYANCY: Gr/Re^2 from the solved rig-water runs (no gravity was solved; this sizes what was left out)")
br = []
for re_ in RES:
    ww = v2i.loc[f"B4_rig_water_p000_mB_Re{re_}"]
    Tf = 0.5 * (ww.T_wall_i_K + ww.T_bulk_nf_K)
    nu = mu_w(Tf) / rho_w(Tf)
    dT = ww.T_wall_i_K - ww.T_bulk_nf_K
    gr = G * beta_w(Tf) * dT * D_I ** 3 / nu ** 2
    # annulus: hydraulic diameter 78 - 16 mm, hot bulk against the tube's outer surface
    Dh = 0.078 - D_O
    Tfo = 0.5 * (ww.T_bulk_hw_K + ww.T_wall_o_K)
    nuo = mu_w(Tfo) / rho_w(Tfo)
    dTo = ww.T_bulk_hw_K - ww.T_wall_o_K
    gro = G * beta_w(Tfo) * dTo * Dh ** 3 / nuo ** 2
    br.append(dict(Re=re_, dT_tube_K=dT, Gr_tube=gr, GrRe2_tube=gr / ww.Re_check ** 2, Ra_tube=gr * mu_w(Tf) * cp_w(Tf) / k_w(Tf),
                   dT_annulus_K=dTo, Gr_annulus=gro, GrRe2_annulus=gro / 800 ** 2))
BR = pd.DataFrame(br)
BR.to_csv(os.path.join(OUT, "a11_buoyancy.csv"), index=False)
say(BR.to_string(index=False, float_format=lambda x: f"{x:.4g}"))
say("--- how a nanofluid would change the tube-side Grashof and Rayleigh numbers at the same wall-to-bulk difference")
say("    (Gr ~ rho^2 beta / mu^2, Ra = Gr Pr; beta of the dilute suspension taken as water's)")
for tag, nm in (("TiO2_0p6", "TiO2 0.6 %"), ("WA_0p6", "palm ash 0.6 %")):
    for pm in ("model_A", "model_B"):
        e = V3[(V3.block == "E") & (V3.set == "rig") & (V3.fluid == tag) & (V3.prop_model == pm) & (V3.Re == 1200)].iloc[0]
        ww = v2i.loc["B4_rig_water_p000_mB_Re1200"]
        rr, mr, cr, kr = e.rho_nf / ww.rho_nf, e.mu_nf / ww.mu_nf, e.cp_nf / ww.cp_nf, e.k_nf / ww.k_nf
        gr_r = rr ** 2 / mr ** 2
        ra_r = gr_r * mr * cr / kr
        say(f"    {nm}, set {pm[-1]}: Gr ratio {gr_r:.3f}, Ra ratio {ra_r:.3f}, Ra^(1/4) ratio {ra_r ** 0.25:.4f} "
            f"({100 * (ra_r ** 0.25 - 1):+.2f} %)")

say("\n" + "=" * 100)
say("4. PROPERTY INPUTS: what a different conductivity or viscosity would do to the change in h at equal flow")
RL = pd.read_csv(os.path.join(OUT, "a08_rule.csv")).set_index("water_Re")
phi = 0.006
kp, kw_ = 8.4, k_w(300.0)
maxwell = (kp + 2 * kw_ + 2 * phi * (kp - kw_)) / (kp + 2 * kw_ - phi * (kp - kw_))
cand = {"set A, (1+phi)^1.37": (1 + phi) ** 1.37, "Maxwell (set B)": maxwell,
        "slope 1.69 per unit loading (the regression quoted in finding F-329)": 1 + 1.69 * phi,
        "parallel bound, phi k_p + (1-phi) k_w": (phi * kp + (1 - phi) * kw_) / kw_}
say("TiO2 at 0.6 %: conductivity ratio under different rules, and the h it implies at equal flow (a x ln k_r):")
for nm, kr in cand.items():
    say(f"    {nm:70s} k_r {kr:.4f}  ->  h {100 * RL.loc[400, 'a'] * np.log(kr):+.2f} % (Re-400 flow) to "
        f"{100 * RL.loc[2000, 'a'] * np.log(kr):+.2f} % (Re-2000 flow)")
say("viscosity ratio at 0.6 %: 1.015 (Brinkman), 1.07 (set A), 1.175 (the upper value quoted in finding F-340):")
for mr in (1.015, 1.07, 1.175):
    say(f"    mu_r {mr}: h at equal flow {100 * RL.loc[400, 'c_mu15'] * np.log(mr):+.3f} % (Re-400 flow) to "
        f"{100 * RL.loc[2000, 'c_mu15'] * np.log(mr):+.3f} % (Re-2000 flow); break-even k_eff needed at equal pumping power "
        f"{mr ** (1 / RL.loc[400, 'm_mu15']):.4f} to {mr ** (1 / RL.loc[2000, 'm_mu15']):.4f}")

with open(os.path.join(OUT, "a11_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
