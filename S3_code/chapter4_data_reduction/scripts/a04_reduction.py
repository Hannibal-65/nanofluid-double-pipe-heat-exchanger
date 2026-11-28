#!/usr/bin/env python3
"""A04: the data-reduction chain of Chapter 4, worked once on PREDICTED values (no measurement exists).

Run from the project root:
    python3 REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/scripts/a04_reduction.py

Reads (read-only):
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_water.csv     predicted water, Table P-2
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_sensors.csv   predicted shifts, Annex A
    WINDOWS_CFD_PACKAGE_V4/scripts/04_PROPERTY_CALCULATOR_CORRECTED.py    the campaign's water properties
Writes:
    REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/generated/a04_report.txt
"""
import importlib.util
import math
import os

import pandas as pd

G8 = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
OUT = "REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/generated"
os.makedirs(OUT, exist_ok=True)
lines = []


def say(s=""):
    print(s)
    lines.append(s)


spec = importlib.util.spec_from_file_location(
    "props", "WINDOWS_CFD_PACKAGE_V4/scripts/04_PROPERTY_CALCULATOR_CORRECTED.py")
props = importlib.util.module_from_spec(spec)
spec.loader.exec_module(props)
rho_w, cp_w, k_w, mu_w = props.rho_water, props.cp_water, props.k_water, props.mu_water

D_I, D_O, L, K_CU = 0.014, 0.016, 1.8, 385.0
A_I = math.pi * D_I * L
A_O = math.pi * D_O * L
R_WALL = math.log(D_O / D_I) / (2 * math.pi * K_CU * L)
W = pd.read_csv(f"{G8}/a09_water.csv").set_index("Re")
S = pd.read_csv(f"{G8}/a09_sensors.csv")

say("A04: reduction chain on PREDICTED values. None of these numbers is a reading.")
say(f"A_i = pi D_i L = {A_I:.5f} m2; A_o = {A_O:.5f} m2; R_wall = {R_WALL:.3e} K/W")

# ------------------------------------------------------------------ worked example: water, Re-800 flow
w = W.loc[800]
T1, T2 = 55.0, w.T_hw_out_C
T3, T4 = 22.0, w.T_out_C
TW = w.T_od_090_C
Vc, Vh = w.cold_L_min, w.hot_L_min
say("\n1. Readings (predicted water, Re-800 flow)")
say(f"   T1 {T1:.2f}  T2 {T2:.2f}  T3 {T3:.2f}  T4 {T4:.2f}  TW {TW:.2f} C; cold {Vc:.3f} L/min at 22 C; hot {Vh:.3f} L/min at 55 C")

dTc = T4 - T3
T_b = 0.5 * (T3 + T4)
Tb_K = T_b + 273.15
rho_in = rho_w(295.15)
m = rho_in * Vc / 6e4
cp = cp_w(Tb_K)
Qc = m * cp * dTc
say("\n2. Cold-side heat rate")
say(f"   rho(22 C) = {rho_in:.2f} kg/m3; mdot = rho V = {rho_in:.2f} x {Vc:.4f}/60000 = {1000*m:.3f} g/s")
say(f"   T_b = ({T3:.2f}+{T4:.2f})/2 = {T_b:.3f} C; cp(T_b) = {cp:.1f} J/kgK; dT_c = {dTc:.3f} K")
say(f"   Q_c = mdot cp dT_c = {Qc:.1f} W   (P-2 prints {w.Q_W:.1f} W)")

rho_h = rho_w(328.15)
mh = rho_h * Vh / 6e4
Tbh_K = 0.5 * (T1 + T2) + 273.15
cph = cp_w(Tbh_K)
dTh = T1 - T2
Qh = mh * cph * dTh
QL = w.Q_loss_W
eps_raw = 100 * abs(Qh - Qc) / (0.5 * (Qh + Qc))
eps_cor = 100 * abs(Qh - Qc - QL) / (0.5 * (Qh + Qc))
r = Qh / Qc
say("\n3. Hot side and the energy check")
say(f"   mdot_h = {1000*mh:.3f} g/s; cp = {cph:.1f}; dT_h = {dTh:.3f} K; Q_h = {Qh:.1f} W; r = Q_h/Q_c = {r:.3f}")
say(f"   raw eps = {eps_raw:.1f} %; Q_h - Q_c = {Qh-Qc:.1f} W; loss-aware eps with Q_loss {QL:.1f} W = {eps_cor:.1f} %")

dTw = TW - T_b
wall_drop = Qc * R_WALL
h = Qc / (A_I * (dTw - wall_drop))
k = k_w(Tb_K)
mu = mu_w(Tb_K)
Nu = h * D_I / k
Re = 4 * m / (math.pi * D_I * mu)
Pr = mu * cp / k
say("\n4. Coefficient, Nusselt, Reynolds, Prandtl")
say(f"   T_w - T_b = {TW:.3f} - {T_b:.3f} = {dTw:.3f} K; copper drop Q R_wall = {1000*wall_drop:.1f} mK")
say(f"   h = Q_c/[A_i (T_w - T_b)] = {h:.1f} W/m2K   (P-2 prints {w.h_tc:.1f})")
say(f"   k(T_b) = {k:.4f} W/mK; Nu = h D/k = {Nu:.2f}   (P-2 prints {w.Nu_tc:.2f})")
say(f"   mu(T_b) = {mu:.3e} Pa s; Re = 4 mdot/(pi D mu) = {Re:.0f}; Pr = {Pr:.2f}")

dT1 = T1 - T4
dT2 = T2 - T3
lm = (dT2 - dT1) / math.log(dT2 / dT1)
U = Qc / (A_I * lm)
ho_from_wall = Qc / (A_O * (0.5 * (T1 + T2) - TW))
ua_res = 1 / (U * A_I) - 1 / (h * A_I) - R_WALL
ho_from_res = 1 / (ua_res * A_O)
say("\n5. Cross-checks")
say(f"   LMTD: dT1 = {dT1:.2f}, dT2 = {dT2:.2f}, dT_lm = {lm:.2f} K; U (on A_i) = {U:.1f} W/m2K")
say(f"   h_o from the wall reading = {ho_from_wall:.1f} W/m2K; from the resistance balance = {ho_from_res:.1f} W/m2K")

# ------------------------------------------------------------------ the ratio: TiO2 0.6 %, set B, Re-1200 flow
w12 = W.loc[1200]
row = S[(S.fluid.str.contains("TiO2")) & (S.fluid.str.endswith("B")) & (S.water_Re == 1200) & (S.mdot_ratio.between(1.019, 1.020))]
row = row.iloc[0]
TiO2_rc = 0.9982
T4w, TWw = w12.T_out_C, w12.T_od_090_C
T4n, TWn = T4w + row.dT_out_mK / 1000, TWw + row.dT_od_090_mK / 1000
dTcw, dTcn = T4w - 22.0, T4n - 22.0
dTww = TWw - 0.5 * (22.0 + T4w)
dTwn = TWn - 0.5 * (22.0 + T4n)
Rat = TiO2_rc * (dTcn / dTcw) * (dTww / dTwn)
say("\n6. The ratio, predicted TiO2 0.6 % against water, set B, Re-1200 flow, equal volumetric flow")
say(f"   fluid label in file: {row.fluid}; shifts: TC-4 {row.dT_out_mK:+.0f} mK, TC-W {row.dT_od_090_mK:+.0f} mK")
say(f"   water: dT_c {dTcw:.3f}, T_w-T_b {dTww:.3f} K; nanofluid: dT_c {dTcn:.3f}, T_w-T_b {dTwn:.3f} K")
say(f"   R = (rho cp ratio {TiO2_rc}) x ({dTcn:.3f}/{dTcw:.3f}) x ({dTww:.3f}/{dTwn:.3f}) = {Rat:.5f}, a change of {100*(Rat-1):+.2f} %")
say(f"   Annex A prints {row.dh_one_point:+.2f} %")

# ------------------------------------------------------------------ the water curve at the measured flow
say("\n7. Water's h at the nanofluid's measured flow (D-279)")
Vs = W.cold_L_min.values
hs = W.h_tc.values
for i in range(4):
    n = math.log(hs[i + 1] / hs[i]) / math.log(Vs[i + 1] / Vs[i])
    say(f"   slope n between {Vs[i]:.3f} and {Vs[i+1]:.3f} L/min: {n:.3f}")
n12 = 0.5 * (math.log(hs[2] / hs[1]) / math.log(Vs[2] / Vs[1]) + math.log(hs[3] / hs[2]) / math.log(Vs[3] / Vs[2]))
Vn = Vs[2] * 1.02
hw_at = hs[2] * (Vn / Vs[2]) ** n12
say(f"   example: water {Vs[2]:.3f} L/min, h {hs[2]:.1f}; nanofluid timed 2 % high, {Vn:.3f} L/min")
say(f"   n near this flow {n12:.3f}; h_w at {Vn:.3f} = {hs[2]:.1f} x 1.02^{n12:.3f} = {hw_at:.1f} W/m2K, {100*(hw_at/hs[2]-1):+.2f} %")

with open(f"{OUT}/a04_report.txt", "w") as f:
    f.write("\n".join(lines) + "\n")
