#!/usr/bin/env python3
"""Numbers for A02, A03, A06 and A07. Run from the project root.

Reads (read-only):
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_water.csv        predicted water, Table P-2
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a07_equal_flow_all.csv
    WINDOWS_CFD_PACKAGE_V4/scripts/04_PROPERTY_CALCULATOR_CORRECTED.py       the campaign's water properties
Typed inputs, with sources:
    particle properties: PREDICTIONS_FOR_THE_RIG.md Table P-10 (TiO2 textbook values; ash placeholder)
    session clock: Lab Handbook Table 2.1 (settle 15, watch 6, log 3 x 6); matrix: SEM2_SCOPE.md section 2
    Hausen and Sieder-Tate forms: Chapter 2 Eqs. (2.5), (2.7); Alhulaifi (2025) Eq. 19
Writes:
    REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/generated/a06_a07_report.txt
"""
import importlib.util
import math
import os

import pandas as pd

G8 = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
OUT = "REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/generated"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


spec = importlib.util.spec_from_file_location(
    "props", "WINDOWS_CFD_PACKAGE_V4/scripts/04_PROPERTY_CALCULATOR_CORRECTED.py")
props = importlib.util.module_from_spec(spec)
spec.loader.exec_module(props)
rho_w, cp_w, k_w, mu_w = props.rho_water, props.cp_water, props.k_water, props.mu_water
W = pd.read_csv(f"{G8}/a09_water.csv")
D, L = 0.014, 1.8

say("1. Blocks in the matrix (SEM2_SCOPE section 2) and brackets (D-086: three blocks each)")
matrix = 22 + 5 * 15
say(f"   water 3 x 4 + 10 = 22; five suspensions 15 each; matrix {matrix}; four brackets x 3 = 12; total {matrix+12}")

say("\n2. Flow ladder: velocity and residence time")
for _, r in W.iterrows():
    v = r.cold_L_min / 6e4 / (math.pi * D ** 2 / 4)
    say(f"   Re-{int(r.Re)} flow: {r.cold_L_min:.3f} L/min, {1000*v:.1f} mm/s, residence {L/v:.0f} s")

say("\n3. Correlation targets for water at the predicted bulk temperatures, and predicted C")
for _, r in W.iterrows():
    Tb = 295.15 + 0.5 * r.dT_c
    Tw = r.T_od_090_C + 273.15
    m = r.cold_g_s / 1000
    mu, k, cp = mu_w(Tb), k_w(Tb), cp_w(Tb)
    Re = 4 * m / (math.pi * D * mu)
    Pr = mu * cp / k
    x = Re * Pr * D / L
    H = 3.66 + 0.0668 * x / (1 + 0.04 * x ** (2 / 3))
    ST = 1.86 * x ** 0.33  # Alhulaifi (2025) Eq. 19 as printed
    say(f"   Re-{int(r.Re)} flow: Re {Re:.0f}, Pr {Pr:.2f}, Re Pr D/L {x:.1f}; Hausen {H:.2f}, Eq. 19 form {ST:.2f}; predicted Nu(TC) {r.Nu_tc:.2f}; C {H/r.Nu_tc:.3f}, {ST/r.Nu_tc:.3f}")

say("\n4. Doses per litre of loop; at the placeholder 8.15 L")
for name, rp in (("TiO2", 4250), ("palm ash at 2200", 2200), ("palm ash at 1900", 1900), ("palm ash at 2600", 2600)):
    for phi in (0.003, 0.006):
        say(f"   {name:18s} phi {100*phi:.1f} %: {phi*rp:.2f} g/L; {phi*8.15*rp:.1f} g at 8.15 L")

say("\n5. Excess density, against what the flask can see")
rw = rho_w(295.15)
for name, rp, phi in (("TiO2 0.3", 4250, .003), ("TiO2 0.6", 4250, .006), ("ash 0.3", 2200, .003), ("ash 0.6", 2200, .006)):
    ex = phi * (rp / rw - 1)
    say(f"   {name}: excess {100*ex:.3f} %; a third of the solids lost moves density {100*ex/3:.3f} %")
ex = 0.003 * (4250 / rw - 1) + 0.003 * (2200 / rw - 1)
say(f"   hybrid: excess {100*ex:.3f} %")
dm = 0.02 / 100
dT = 0.3 * 2.6e-4
dV = 0.05 / 100
u = math.sqrt(dm ** 2 + dT ** 2 + dV ** 2)
say(f"   flask, 100 g, +/-0.02 g; +/-0.3 K at 2.6e-4 /K; meniscus +/-0.05 mL: combined {100*u:.3f} % of density")

say("\n6. Solids sample: 50 mL at phi, 0.01 g balance")
for phi, rp in ((0.003, 2200), (0.006, 2200)):
    m = phi * 50 * rp / 1000
    say(f"   phi {100*phi:.1f} %: {m:.2f} g dry; +/-0.02 g is {100*0.02/m:.1f} %")
say("   SHMP, level teaspoon per 10 L, taken as 5 g: 25 mg in 50 mL before washing it out")

say("\n7. Stokes settling (Chapter 2 Eq. 2.24), water at 22 C, against the bore")
mu22, r22 = mu_w(295.15), rw
for d_um in (5, 8, 10, 15):
    for rp in (2200,):
        u_s = 9.81 * (rp - r22) * (d_um * 1e-6) ** 2 / (18 * mu22)
        vlow = W.cold_L_min.iloc[0] / 6e4 / (math.pi * D ** 2 / 4)
        t = L / vlow
        say(f"   {d_um} um, rho_p {rp}: {1000*u_s*1000:.1f} um/s... {u_s*1e3:.4f} mm/s; falls {u_s*t*1000:.1f} mm in {t:.0f} s, {100*u_s*t/D:.0f} % of the bore")

say("\n8. Session clock with all flows set by timed collection (Handbook Table 2.1, unchanged steps)")
say("   per flow 15 + 6 + 18 + 5 = 44 min; four flows 176 min; lowest flow 60 min; set-up 90 min; shutdown 20 min")
s = 25 + 20 + 5 + 35 + 5 + 4 * 44 + 60 + 20
say(f"   total {s} min = {s/60:.1f} h; session 1 adds 7 x 6 = 42 min; bracket session adds 20 min, dosing 30 min")
print()

say("\n9. Predicted equal-volume against equal-mass, from A07's table (bulk-mean h, per cent)")
d = pd.read_csv(f"{G8}/a07_equal_flow_all.csv")
for fl in d.fluid.unique():
    g = d[(d.fluid == fl) & (d.phi_pct == 0.6) & (d.water_Re == 1200)]
    if len(g):
        say(f"   {fl} 0.6: " + "; ".join(f"set {x.set} eq-vol {x.dh:+.2f}, mass ratio {x.mdot_ratio:.4f}" for x in g.itertuples()))

say("\n10. TC-W bond: how far a bond could pull the reading toward the hot water, and what separates it from self-mixing")
for frac in (0.02, 0.05, 0.10):
    r = W.iloc[0]
    pull = frac * (54.2 - r.T_od_090_C)
    say(f"   lowest flow: {100*frac:.0f} % pull = {pull:.2f} K on TC-W, {100*pull/r.dT_wall_bulk_tc:.0f} % on h, against the 11 K of the self-mixing case; cold rise stays {r.dT_c:.2f} K")

os.makedirs(OUT, exist_ok=True)
with open(f"{OUT}/a06_a07_report.txt", "w") as f:
    f.write("\n".join(lines) + "\n")
