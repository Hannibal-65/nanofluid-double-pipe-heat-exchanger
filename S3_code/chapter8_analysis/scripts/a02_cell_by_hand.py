#!/usr/bin/env python3
"""A02, Section 4.8: the steady energy balance of one cell, by hand, against the solved field (CH08 agent, 7 Oct 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a02_cell_by_hand.py

The cell: axial index i = 575, radial index j = 52 of the 1150 x 140 mesh: the last tube-side cell before the copper
wall, at mid-length (Fluent cell (j-1)*1150 + i = 59 225). The case and the method are those of
LATEX/solver/SDP2_Solver_By_Hand.tex, chapter "Cell 59 225, worked completely"; every number is read here from the
raw exported files of that case, none from the document.

Reads (read-only), all under RESULTS_TO_BRING_BACK_FROM_PC_V2/data/production/ours_water_Re800_62C/:
    radial_profiles.csv   the full-resolution radial station at x = 0.900 m (node values of T, u, v)
    field_coarse.csv      node values on every 10th axial column (for the axial gradients)
    axial_profiles.csv    the wall temperature on each of the 1150 wall faces
    summary.json          the constant properties of the run
Balance (first-order upwind for convection, central differences for conduction, axisymmetric areas):
    a_P T_P = a_E T_E + a_W T_W + a_N T_wall + a_S T_S,   a_nb = D_nb + max(-/+F_nb, 0)
"""
import json, os
import numpy as np
import pandas as pd

CASE = "RESULTS_TO_BRING_BACK_FROM_PC_V2/data/production/ours_water_Re800_62C"
L, NX = 1.8, 1150
I, J = 575, 52

rad = pd.read_csv(os.path.join(CASE, "radial_profiles.csv"))
st = rad[(rad.station_x_m.round(3) == 0.9) & (rad.zone.isin(["inner", "wall_i"]))].sort_values("r_m").reset_index(drop=True)
fld = pd.read_csv(os.path.join(CASE, "field_coarse.csv"))
ax = pd.read_csv(os.path.join(CASE, "axial_profiles.csv"))
summ = json.load(open(os.path.join(CASE, "summary.json")))
props = summ["passes"][-1]["props"]["nf"]          # the tube-side fluid's constant properties in the final pass
rho, cp, k = props["rho"], props["cp"], props["k"]

dx = L / NX
x_w, x_e = (I - 1) * dx, I * dx
x_P = 0.5 * (x_w + x_e)
r_nodes = np.sort(st.r_m.unique())
r_n = r_nodes[-1]                     # the wall, 7.000 mm
r_s = r_nodes[-2]                     # the node below it
r_ss = r_nodes[-3]
r_P, r_S = 0.5 * (r_s + r_n), 0.5 * (r_ss + r_s)
print(f"case: {CASE}")
print(f"properties (constant in this run): rho {rho:.4f} kg/m3, cp {cp:.3f} J/kg.K, k {k:.6f} W/m.K")
print(f"cell {(J - 1) * NX + I}: x from {x_w:.9f} to {x_e:.9f} m (centre {x_P:.7f}); r from {r_s * 1e3:.6f} to {r_n * 1e3:.6f} mm")

A_n, A_s = 2 * np.pi * r_n * dx, 2 * np.pi * r_s * dx
A_e = np.pi * (r_n ** 2 - r_s ** 2)
print(f"face areas: north {A_n:.6e}, south {A_s:.6e}, east = west {A_e:.6e} m2")


def node(col, r):
    """Node value at x = 0.900 m and radius r from the full-resolution station."""
    return float(st.loc[(st.r_m - r).abs().idxmin(), col])


def dcol_dx(col, r):
    """Axial gradient at radius r from the two coarse columns that bracket x = 0.9 m."""
    xs = np.sort(fld.x_m.unique())
    xa, xb = xs[xs < 0.9 - 1e-9].max(), xs[xs > 0.9 + 1e-9].min()
    fa = fld[(fld.x_m - xa).abs() < 1e-9]
    fb = fld[(fld.x_m - xb).abs() < 1e-9]
    va = float(fa.loc[(fa.r_m - r).abs().idxmin(), col])
    vb = float(fb.loc[(fb.r_m - r).abs().idxmin(), col])
    return (vb - va) / (xb - xa), xa, xb


def at(col, x, r):
    g, _, _ = dcol_dx(col, r)
    return node(col, r) + g * (x - 0.9)


# face velocities: mean of the two nodes at the ends of the face (the wall node is at rest)
u_e = 0.5 * (at("u_axial_m_s", x_e, r_s) + 0.0)
u_w = 0.5 * (at("u_axial_m_s", x_w, r_s) + 0.0)
v_s = 0.5 * (at("v_radial_m_s", x_w, r_s) + at("v_radial_m_s", x_e, r_s))
F_e, F_w, F_s, F_n = rho * u_e * A_e, rho * u_w * A_e, rho * v_s * A_s, 0.0
D_e = D_w = (k / cp) * A_e / dx
D_n = (k / cp) * A_n / (r_n - r_P)
D_s = (k / cp) * A_s / (r_P - r_S)
a_E, a_W = D_e + max(-F_e, 0), D_w + max(F_w, 0)
a_N, a_S = D_n + max(-F_n, 0), D_s + max(F_s, 0)
a_P = a_E + a_W + a_N + a_S + (F_e - F_w + F_n - F_s)
print(f"mass fluxes [kg/s]: east {F_e:.6e}, west {F_w:.6e}, south {F_s:.6e}, north 0; imbalance {F_e - F_w - F_s:.2e}")
print(f"conductances k A/(cp d) [kg/s]: east = west {D_e:.6e}, north {D_n:.6e}, south {D_s:.6e}")
print(f"coefficients: a_E {a_E:.6e}, a_W {a_W:.6e}, a_N {a_N:.6e}, a_S {a_S:.6e}, a_P {a_P:.9e}")
print(f"share of a_P that is conduction to the wall and to the cell below: {100 * (D_n + D_s) / a_P:.2f} %")


def cell_T(x, r_lo, r_hi):
    """Cell-centre temperature from the node values at the two radii, at axial position x."""
    return 0.5 * (at("T_K", x, r_lo) + at("T_K", x, r_hi))


T_E, T_W = cell_T(x_P + dx, r_s, r_n), cell_T(x_P - dx, r_s, r_n)
T_S = cell_T(x_P, r_ss, r_s)
T_wall = float(np.interp(x_P, ax.x_m, ax.T_wall_K))
T_P_hand = (a_E * T_E + a_W * T_W + a_N * T_wall + a_S * T_S) / a_P
T_P_field = cell_T(x_P, r_s, r_n)
print(f"neighbours [K]: east {T_E:.6f}, west {T_W:.6f}, south {T_S:.6f}, wall face {T_wall:.6f}")
print(f"sum of a_nb T_nb {a_E * T_E + a_W * T_W + a_N * T_wall + a_S * T_S:.9e}")
print(f"T_P by hand        {T_P_hand:.6f} K")
print(f"T_P from the field {T_P_field:.6f} K (mean of the solved node values at the cell's four corners)")
print(f"difference         {1000 * (T_P_hand - T_P_field):+.3f} mK, on a wall-to-cell difference of {1000 * (T_wall - T_P_field):.1f} mK")
T_cond_only = (D_n * T_wall + D_s * T_S) / (D_n + D_s)
print(f"with radial conduction alone the balance gives {T_cond_only:.6f} K ({1000 * (T_cond_only - T_P_field):+.3f} mK from the field)")
