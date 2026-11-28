#!/usr/bin/env python3
"""Chapter 4, Version 3: every number that is new or restored in the Version 3 text (CH04 agent, 23 November 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/scripts/v3_numbers.py > REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/generated/v3_numbers_output.txt

Reads (read-only): REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_water.csv (the frozen water predictions on
the rig's conditions, the same file the band script reads). Typed inputs carry their source on the line.
The band at 2 % itself comes from band_at_2pct.py (the writing master's recheck, copied unchanged); this script
recomputes the per-flow terms of its middle TiO2 row for the worked panel and checks them against that output.
"""
import math

import numpy as np
import pandas as pd

W = pd.read_csv("REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_water.csv")
D_I, D_O, L = 0.014, 0.016, 1.8
G = 9.81
T3 = 22.0


def rho_w(T):  # reference study Eq. 5, T in K
    return -3e-3 * T ** 2 + 1.505 * T + 816.781


def cp_w(T):  # Eq. 6
    return -4.63e-5 * T ** 3 + 0.0552 * T ** 2 - 20.86 * T + 6719.637


def mu_w(T):  # Eq. 7
    return 2.414e-5 * 10 ** (247.8 / (T - 140))


def k_w(T):  # Eq. 8
    x = T / 298.15
    return 0.6067 * (-1.26523 + 3.704 * x - 1.43955 * x ** 2)


def say(s=""):
    print(s)


# ---------------------------------------------------------------- 1. the five flows
say("## 1. The five flows (Table 4.2)")
A_bore = math.pi * D_I ** 2 / 4
for _, r in W.iterrows():
    V = r.cold_L_min
    u = V / 1000 / 60 / A_bore
    t = 45 if r.Re == 2000 else 60
    say(f"   Re-{int(r.Re)}: {V:.3f} L/min; sample in {t} s {V * 1000 * t / 60:.0f} mL; bore velocity {u * 1000:.1f} mm/s; time in tube {L / u:.1f} s")
say(f"   water at 22 C: rho {rho_w(295.15):.2f} kg/m3, mu {mu_w(295.15):.4e} Pa s")

# ---------------------------------------------------------------- 2. the ash: flask, settling, excess density
say("\n## 2. Particle density, settling, excess density (Section 4.3)")
m_ash, m_added, rw_flask = 19.3, 9.1, 997.0  # g, g, kg/m3: flask measurement of 10 November (V2 Table 4.3)
disp = m_ash - m_added
rho_p = m_ash * rw_flask / disp
say(f"   displaced {m_ash} - {m_added} = {disp:.1f} g; rho_p = {m_ash} x {rw_flask:.0f} / {disp:.1f} = {rho_p:.1f} kg/m3")
RP = 1886.0
u0 = V0 = W.cold_L_min.iloc[0] / 1000 / 60 / A_bore
tt = L / u0
for d_um in (8, 15):
    d = d_um * 1e-6
    us = (RP - rho_w(295.15)) * G * d ** 2 / (18 * mu_w(295.15))
    fall = us * tt
    say(f"   {d_um} um at {RP:.0f}: u_s = {us:.3e} m/s; in {tt:.1f} s falls {fall * 1000:.2f} mm = {fall / D_I * 100:.1f} % of the bore")
# excess density phi (rho_p - rho_w), and what the flask resolves
FL = math.sqrt(0.02 ** 2 + (0.3 * 2.6e-4 * 100) ** 2 + 0.05 ** 2)  # % of density: 0.02 g on 100 g, 0.3 K at 2.6e-4 /K, 0.05 mL at the mark (V1 4.3.4)
say(f"   flask resolves {FL:.4f} % of density (0.02 %, {0.3 * 2.6e-4 * 100:.4f} %, 0.05 %)")
for name, parts in (("TiO2 2 %", [(0.02, 4250)]), ("palm ash 2 %", [(0.02, RP)]), ("hybrid 1+1 %", [(0.01, 4250), (0.01, RP)])):
    ex = sum(p * (rp - rw_flask) for p, rp in parts)
    say(f"   {name}: excess {ex:.2f} kg/m3 = {ex / 1000:.4f} g/mL = {ex / rw_flask * 100:.3f} % of water; 80 % gate {0.8 * ex / 1000:.4f} g/mL; flask is {FL / (ex / rw_flask * 100) * 100:.1f} % of the excess")
for name, rp in (("TiO2", 4250), ("ash", RP)):
    say(f"   dose {name}: 0.02 x {rp} = {0.02 * rp:.2f} g per litre")

# ---------------------------------------------------------------- 3. predicted differences and the band on absolute h
say("\n## 3. Predicted temperature differences and absolute h (Section 4.7)")
dTc = W.dT_c.values
dTw = W.dT_wall_bulk_tc.values
mdTc = W.est_dT_c.values
mdTw = W.est_T_od_C.values - (T3 + 0.5 * mdTc)
say(f"   no gravity dT_c {np.round(dTc, 2).tolist()}  dT_w {np.round(dTw, 2).tolist()}")
say(f"   mixed      dT_c {np.round(mdTc, 2).tolist()}  dT_w {np.round(mdTw, 2).tolist()}")
dT = 0.2
dc, dw = math.sqrt(2) * dT, math.sqrt(dT ** 2 + dT ** 2 / 2)
say(f"   delta(dT_c) = sqrt2 x 0.2 = {dc:.4f} K; delta(dT_w) = sqrt(0.2^2 + 0.2^2/2) = {dw:.4f} K")
say(f"   bias on dT_c, %: {np.round(100 * dc / dTc, 1).tolist()}; on dT_w: {np.round(100 * dw / dTw, 1).tolist()}")
E_V, E_RC, E_A, E_POS, E_K = 1.0, 0.5, 0.5, 1.0, 1.0  # per cent: Table 4.5 (V2) inputs


def abs_h(s, c, w, i):
    eq = 100 * dc / c[i]
    ew = 100 * dw / w[i]
    sc = 100 * 2 * s / math.sqrt(3) * math.sqrt(1 / c[i] ** 2 + 0.75 / w[i] ** 2)
    eQ = math.sqrt(E_V ** 2 + E_RC ** 2 + eq ** 2)
    eh = math.sqrt(eQ ** 2 + E_A ** 2 + ew ** 2 + E_POS ** 2 + sc ** 2)
    return eq, ew, sc, eQ, eh, math.sqrt(eh ** 2 + E_K ** 2)


for lab, c, w in (("no gravity", dTc, dTw), ("mixed", mdTc, mdTw)):
    lo = [abs_h(0.05, c, w, i)[4] for i in range(5)]
    hi = [abs_h(0.15, c, w, i)[4] for i in range(5)]
    say(f"   h band {lab}: " + ", ".join(f"{a:.1f}-{b:.1f}" for a, b in zip(lo, hi)))
eq, ew, sc, eQ, eh, eN = abs_h(0.05, dTc, dTw, 1)
say(f"   panel Re-800, s 0.05: dTc {eq:.2f} %, dTw {ew:.2f} %, scatter 2 x 0.05/sqrt3 x sqrt(1/{dTc[1]:.3f}^2 + 0.75/{dTw[1]:.3f}^2) = {sc:.2f} %;"
    f" Q {eQ:.2f} %; h {eh:.2f} %; Nu {eN:.2f} %")
say(f"   scatter factor sqrt(1/dTc^2+0.75/dTw^2) at Re-800 = {math.sqrt(1 / dTc[1] ** 2 + 0.75 / dTw[1] ** 2):.4f} per K")

# ---------------------------------------------------------------- 4. the band: per-flow terms of the panel (TiO2 2 %, middle row)
say("\n## 4. The band, middle row, TiO2 2 % (Section 4.10 panel)")
V = W.cold_L_min.values
n = np.gradient(np.log(W.h_tc.values), np.log(V))
say(f"   slope n of ln h on ln V: {np.round(n, 3).tolist()}")
fac = np.sqrt(1 / dTc ** 2 + 0.75 / dTw ** 2)
Ur = 100 * 2 * 0.05 * math.sqrt(2 / 3) * fac
Uf = (1 - n) * math.sqrt(2) * 1.0
say(f"   sqrt(1/dTc^2 + 0.75/dTw^2), per K: {np.round(fac, 4).tolist()}")
say(f"   U_rand = 100 x 2 x 0.05 x sqrt(2/3) x that: {np.round(Ur, 2).tolist()} %")
say(f"   U_flow = (1-n) x sqrt2 x 1 %: {np.round(Uf, 2).tolist()} %")
first = ((Ur ** 2 + Uf ** 2).sum()) / 25
say(f"   (1/25) sum(U_rand^2 + U_flow^2) = {first:.3f}")
bias, prop, temp = 0.362, 0.219, 0.0955  # band_at_2pct output 3.2 to 3.4: TiO2 2 % (larger bias of sets A and B)
com = bias ** 2 + prop ** 2 + temp ** 2
say(f"   common: {bias}^2 + {prop}^2 + {temp}^2 = {com:.4f}")
m1c, m1w = np.mean(1 / dTc), np.mean(1 / dTw)
drift = (100 * 2 * 0.020) ** 2 * (m1c ** 2 + 0.75 * m1w ** 2)
say(f"   drift: (100 x 2 x 0.020)^2 x ({m1c:.4f}^2 + 0.75 x {m1w:.4f}^2) = 16 x {m1c ** 2 + 0.75 * m1w ** 2:.4f} = {drift:.3f}")
um = math.sqrt(first + com + drift)
say(f"   U_mean = sqrt({first:.3f} + {com:.3f} + {drift:.3f}) = {um:.3f} %")
nk = np.array([0.1844, 0.2646, 0.3061, 0.3306, 0.3461])  # slope of ln Nu on ln(Re Pr D/L) of the model, as band_at_2pct.py
kA, kB = 1.0275, 1.0495  # k ratios TiO2 2 %, sets A and B, band_at_2pct.py
spread = abs(kA - kB) * 100
delta = math.hypot(spread, 1.0)
uk = (1 - nk) * delta
say(f"   n_k {nk.tolist()}; spread |{kA} - {kB}| x 100 = {spread:.2f} %; delta sqrt({spread:.2f}^2 + 1^2) = {delta:.3f} %")
say(f"   U_k per flow (1-n_k) x delta: {np.round(uk, 2).tolist()}; mean {uk.mean():.3f} %")
uc = math.hypot(um, uk.mean())
say(f"   U_comp = sqrt({um:.3f}^2 + {uk.mean():.3f}^2) = {uc:.3f} %   (band script: 1.39 and 2.22)")
assert round(um, 2) == 1.39 and round(uc, 2) == 2.22
# the old middle row, for the sentence that compares
say(f"   0.6 % middle row from the same per-flow terms: sqrt({first:.3f} + 0.15^2 + 0.07^2 + 0.10^2 + {drift:.3f}) = {math.sqrt(first + 0.15**2 + 0.07**2 + 0.10**2 + drift):.3f}")

# ---------------------------------------------------------------- 5. the detection limit of a bracket, and a factor against an offset
say("\n## 5. Detection limit and offset in kelvin (Section 4.11)")
for s in (0.05, 0.15):
    say(f"   s {s}: 2 x {s} x sqrt(1/3 + 1/10) = {2 * s * math.sqrt(1 / 3 + 1 / 10) * 1000:.1f} mK")
dT12 = dTc[2]
slc = np.gradient(np.log(dTc), np.log(V))[2]  # local slope of ln dT_c on ln V at the Re-1200 flow, as a05_uncertainty.py
fl = abs(slc) * math.sqrt(2) * 0.01 * dT12
say(f"   flow part: |{slc:.3f}| x sqrt2 x 1 % x {dT12:.3f} K = {fl * 1000:.1f} mK")
for s in (0.05, 0.15):
    b = 2 * s * math.sqrt(1 / 3 + 1 / 10)
    say(f"   limit s {s}: sqrt({b * 1000:.0f}^2 + {fl * 1000:.0f}^2) = {math.hypot(b, fl) * 1000:.0f} mK")
f = (dT12 + 0.1) / dT12
say(f"   factor for a 100 mK offset at the Re-1200 bracket: ({dT12:.3f} + 0.100)/{dT12:.3f} = {f:.4f}; removes dT_c x (f-1): {np.round(dTc * (f - 1) * 1000).tolist()} mK")

# ---------------------------------------------------------------- 6. factor C targets
say("\n## 6. Factor C targets (Section 4.11)")
for i, r in W.iterrows():
    Tb = 273.15 + T3 + r.dT_c / 2
    m = r.cold_g_s / 1000
    mu, cp, k = mu_w(Tb), cp_w(Tb), k_w(Tb)
    Re = 4 * m / (math.pi * D_I * mu)
    Pr = mu * cp / k
    X = Re * Pr * D_I / L
    haus = 3.66 + 0.0668 * X / (1 + 0.04 * X ** (2 / 3))
    st = 1.86 * X ** 0.33
    C = st / r.Nu_tc
    say(f"   Re-{int(r.Re)}: T_b {Tb - 273.15:.2f} C; Re {Re:.0f}, Pr {Pr:.2f}; Re Pr D/L = {Re:.1f} x {Pr:.3f} x {D_I}/{L} = {X:.2f};"
        f" Hausen {haus:.2f}; 1.86 X^0.33 {st:.2f}; predicted Nu(TC-W) {r.Nu_tc:.2f}; C {C:.3f}; Eq.19 form above Hausen by {100 * (st / haus - 1):.1f} %")

# ---------------------------------------------------------------- 7. r = Q_h/Q_c for a mixed and an unmixed outlet
say("\n## 7. The ratio r of the two heat rates (Section 4.9)")
r_mix = (W.Q_W + W.Q_loss_W) / W.Q_W
say(f"   mixed outlet (model, Q_h = Q_c + Q_loss): {np.round(r_mix, 3).tolist()}")
say(f"   Re-400 with 56 % of the rise missed: {r_mix.iloc[0]:.3f}/0.44 = {r_mix.iloc[0] / 0.44:.2f}; Re-2000 with 99 % missed: {r_mix.iloc[4]:.3f}/0.01 = {r_mix.iloc[4] / 0.01:.0f}")

# ---------------------------------------------------------------- 8. the predicted changes against the two bands (check of the common brief's ruling; not printed in Chapter 4)
say("\n## 8. TiO2 2 % predictions against the two bands (check only; Chapter 8 prints them)")
for lab, p in (("set B, frozen", 3.62), ("set A, estimate", 3.25)):
    say(f"   {lab} +{p} %: against 0.81 to 2.84: {p / 2.84:.2f} to {p / 0.81:.2f} times; against 1.91 to 3.32: {p / 3.32:.2f} to {p / 1.91:.2f} times")

# ---------------------------------------------------------------- 9. an offset left uncorrected, on the mean of five (ruling of 23 November)
say("\n## 9. Effect of an uncorrected offset on the mean of five flows (Section 4.11, isothermal rule)")
gd = math.sqrt(np.mean(1 / dTc) ** 2 + 0.75 * np.mean(1 / dTw) ** 2)
say(f"   sqrt(mean(1/dT_c)^2 + 0.75 mean(1/dT_w)^2) = {gd:.4f} per K: {100 * gd * 0.010:.3f} % per 10 mK; {100 * gd * 0.15:.2f} points for 0.15 K")
# checks of the water polynomials against the panel of Section 4.6
Tb = 273.15 + 25.486
say(f"   polynomials at T_b 25.486 C: c_p {cp_w(Tb):.1f}, k {k_w(Tb):.4f}, mu {mu_w(Tb):.4e}; rho at 22 C {rho_w(295.15):.2f}")
say(f"   offset-only example: 55.00 - 0.42 = {55.00 - 0.42:.2f}; two-point {(55.00 - 0.42) * 100 / (99.10 - 0.42):.2f}; difference {(55.00 - 0.42) * 100 / (99.10 - 0.42) - 54.58:.2f} K; gain part {(55.00 - 0.42) * 100 / (99.10 - 0.42) - 55.00:.2f} K")

# ---------------------------------------------------------------- 10. TiO2 2 % band rows unrounded, and the multiples of the two bands (writing master, 24 Nov)
say("\n## 10. TiO2 2 % band, unrounded, and the predicted change as multiples of it")
def band_row(c, w, s, bias):
    Ur_ = 100 * 2 * s * math.sqrt(2 / 3) * np.sqrt(1 / c ** 2 + 0.75 / w ** 2)
    first_ = ((Ur_ ** 2 + Uf ** 2).sum()) / 25
    dr_ = (100 * 2 * 0.020) ** 2 * (np.mean(1 / c) ** 2 + 0.75 * np.mean(1 / w) ** 2)
    um_ = math.sqrt(first_ + bias ** 2 + 0.2187 ** 2 + 0.0955 ** 2 + dr_)
    return um_, math.hypot(um_, uk.mean())
rows = [band_row(mdTc, mdTw, 0.05, 0.083), band_row(dTc, dTw, 0.05, 0.362), band_row(dTc, dTw, 0.15, 0.362)]
for r_ in rows:
    say(f"   alone {r_[0]:.4f}  compared {r_[1]:.4f}")
alone = (min(r[0] for r in rows), max(r[0] for r in rows))
comp = (min(r[1] for r in rows), max(r[1] for r in rows))
say(f"   smallest resolvable {alone[0]:.4f} to {alone[1]:.4f}; comparison {comp[0]:.4f} to {comp[1]:.4f}")
for lab, p_ in (("set B, frozen", 3.62), ("set A, estimate", 3.25)):
    say(f"   {lab} +{p_} %: {p_ / alone[1]:.3g} to {p_ / alone[0]:.3g} times the smallest resolvable change; {p_ / comp[1]:.3g} to {p_ / comp[0]:.3g} times the comparison band")
