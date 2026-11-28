#!/usr/bin/env python3
"""A03 water baseline for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a03_water.py

Reads (read-only):
    V2 ALL_RESULTS.csv and the run folders of the water runs of blocks B1 (reference study, constant properties at
        the solved bulk), B3 ("ours") and B4 (rig)
    V3 ALL_RESULTS.csv and the run folders of block S1 water (reference study, constant properties at 295.15 K)
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a03_global.csv, a03_development.csv, a03_correlations.csv, a03_resistance.csv, a03_local_<set>_Re<Re>.csv,
    a03_draft_water.png, a03_report.txt
"""
import os
import numpy as np
import pandas as pd

OUT = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
V2D = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data"
V3D = "RESULTS_TO_BRING_BACK_V3/data"
D_I, D_O, L = 0.014, 0.016, 1.8
A_I = np.pi * D_I * L
K_CU = 385.0
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


# water properties: Alhulaifi (2025), Eqs. 5-8 (T in K)
def rho_w(T): return -3e-3 * T ** 2 + 1.505 * T + 816.781
def cp_w(T): return -4.63e-5 * T ** 3 + 0.0552 * T ** 2 - 20.86 * T + 6719.637
def mu_w(T): return 2.414e-5 * 10 ** (247.8 / (T - 140.0))
def k_w(T): return 0.6067 * (-1.26523 + 3.704 * (T / 298.15) - 1.43955 * (T / 298.15) ** 2)


say("check of Eqs. 5-8 at 295.15 K against Table 2 of the reference study (999.641, 4181.029, 9.54776e-4, 0.601102627):")
say(f"   rho {rho_w(295.15):.3f}  cp {cp_w(295.15):.3f}  mu {mu_w(295.15):.6e}  k {k_w(295.15):.9f}")

V2 = pd.read_csv(os.path.join(V2D, "ALL_RESULTS.csv"))
V3 = pd.read_csv(os.path.join(V3D, "ALL_RESULTS.csv"))
SETS = {
    "rig": (V2[(V2.block == "B4") & (V2.fluid == "water")], V2D,
            "rig: 78 mm bore, hot water 328.15 K, outer wall loses heat, properties follow temperature"),
    "ours": (V2[(V2.block.isin(["B2", "B3"])) & (V2.fluid == "water")], V2D,
             "'ours': 78 mm bore, hot water 335.15 K, adiabatic, properties follow temperature"),
    "ref_bulk": (V2[(V2.block == "B1") & (V2.fluid == "water") & (V2.prop_model == "as_published")], V2D,
                 "reference study: 80 mm bore, 335.15 K, adiabatic, properties constant at the solved bulk temperature"),
    "ref_inlet": (V3[(V3.block == "S1") & (V3.fluid == "water")], V3D,
                  "reference study: 80 mm bore, 335.15 K, adiabatic, properties constant at 295.15 K"),
}


def corr(re, pr):
    x = re * pr * D_I / L
    return dict(X=x, sieder_tate=1.86 * x ** 0.33, shah=1.953 * x ** (1 / 3),
                hausen=3.66 + 0.0668 * x / (1 + 0.04 * x ** (2 / 3)))


pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)

# =========================================================================== 1. global quantities
say("\n" + "=" * 100)
say("1. WATER AT FIVE REYNOLDS NUMBERS: the run as a whole")
glob = []
for key, (df, base, label) in SETS.items():
    df = df.drop_duplicates(["Re", "block"]).sort_values(["Re", "block"]).drop_duplicates("Re")
    for _, r in df.iterrows():
        c = corr(r.Re_check, r.Pr)
        glob.append(dict(set=key, case_id=r.case_id, block=r.block, Re=int(r.Re), Re_check=r.Re_check, Pr=r.Pr,
                         flow_L_min_at_22C=r.mdot_nf / rho_w(295.15) * 6e4, mdot=r.mdot_nf, V_mean=r.V_mean_m_s,
                         T_out_C=r.T_nf_out_K - 273.15, dT_c=r.T_nf_out_K - r.T_nf_in_K, T_bulk_C=r.T_bulk_nf_K - 273.15,
                         T_wall_C=r.T_wall_i_K - 273.15, Q=r.Q_W, h=r.h_W_m2K, Nu=r.Nu, Nu_inlet=r.Nu_ref_inlet,
                         Nu_lm=r.Nu_lmtd, dP=r.dP_Pa, pump_mW=1000 * r.pump_W, T_hw_out_C=r.T_hw_out_K - 273.15,
                         h_o=r.h_o_W_m2K, U_i=r.U_i_W_m2K, eff=r.effectiveness, Q_pvc=r.Q_pvc_W,
                         X=c["X"], ST=c["sieder_tate"], Shah=c["shah"], Hausen=c["hausen"],
                         csv_ST=r.Nu_sieder_tate, csv_Shah=r.Nu_shah, csv_Hausen=r.Nu_hausen,
                         Q_axial_copper_max=r.Q_axial_copper_max_W, delta_T_exit_mm=1000 * r.delta_T_exit_m,
                         folder=os.path.join(base, r.block, r.case_id)))
GL = pd.DataFrame(glob)
GL.drop(columns="folder").to_csv(os.path.join(OUT, "a03_global.csv"), index=False)
for key, (_, _, label) in SETS.items():
    g = GL[GL.set == key]
    say(f"\n--- {label}")
    say(g[["Re", "Pr", "flow_L_min_at_22C", "T_out_C", "dT_c", "T_wall_C", "Q", "h", "Nu", "Nu_inlet", "Nu_lm", "dP",
           "h_o", "U_i", "eff"]].to_string(index=False, float_format=lambda x: f"{x:.5g}"))
chk = (GL[["ST", "Shah", "Hausen"]].values / GL[["csv_ST", "csv_Shah", "csv_Hausen"]].values - 1)
say(f"\nmy correlation values against the campaign's columns: largest relative difference {np.abs(chk).max():.2e}")

# =========================================================================== 2. three definitions of Nu
say("\n" + "=" * 100)
say("2. THE THREE DEFINITIONS OF Nu ON THE SAME SOLUTION")
for key in ("rig", "ref_inlet"):
    g = GL[GL.set == key].copy()
    g["inlet_vs_bulk_pct"] = 100 * (g.Nu_inlet / g.Nu - 1)
    g["lm_vs_bulk_pct"] = 100 * (g.Nu_lm / g.Nu - 1)
    g["dT_bulk"] = g.T_wall_C - g.T_bulk_C
    g["dT_inlet"] = g.T_wall_C - (295.15 - 273.15)
    g["dT_lm"] = g.dT_bulk * g.Nu / g.Nu_lm
    say(f"--- {key}")
    say(g[["Re", "Nu", "Nu_inlet", "Nu_lm", "inlet_vs_bulk_pct", "lm_vs_bulk_pct", "dT_bulk", "dT_inlet", "dT_lm"]]
        .to_string(index=False, float_format=lambda x: f"{x:.4g}"))

# =========================================================================== 3. against the correlations
say("\n" + "=" * 100)
say("3. MEAN Nu AGAINST THE THREE LAMINAR CORRELATIONS (reference study's Eqs. 19, 32, 33)")
cr = []
for _, g in GL.iterrows():
    for d, v in (("bulk-mean", g.Nu), ("log-mean", g.Nu_lm), ("inlet", g.Nu_inlet)):
        cr.append(dict(set=g.set, Re=g.Re, definition=d, Nu=v, vs_ST_pct=100 * (v / g.ST - 1),
                       vs_Shah_pct=100 * (v / g.Shah - 1), vs_Hausen_pct=100 * (v / g.Hausen - 1)))
CR = pd.DataFrame(cr)
CR.to_csv(os.path.join(OUT, "a03_correlations.csv"), index=False)
for key in SETS:
    say(f"--- {key}")
    say(CR[(CR.set == key) & (CR.definition != "inlet")].pivot(index="definition", columns="Re",
        values=["vs_ST_pct", "vs_Shah_pct", "vs_Hausen_pct"]).round(1).to_string())
g = GL[GL.set == "ref_inlet"]
say("\nthe correlations against each other, at the reference study's conditions (Pr 6.64):")
say(pd.DataFrame(dict(Re=g.Re, X=g.X.round(2), ST=g.ST.round(3), Shah=g.Shah.round(3), Hausen=g.Hausen.round(3),
                      Shah_over_Hausen_pct=(100 * (g.Shah / g.Hausen - 1)).round(1),
                      Shah_over_ST_pct=(100 * (g.Shah / g.ST - 1)).round(1),
                      ST_over_Hausen_pct=(100 * (g.ST / g.Hausen - 1)).round(1))).to_string(index=False))

# =========================================================================== 4. development along the tube
say("\n" + "=" * 100)
say("4. DEVELOPMENT ALONG THE TUBE (from axial_profiles.csv)")
dev = []
PROF = {}
for _, g in GL.iterrows():
    a = pd.read_csv(os.path.join(g.folder, "axial_profiles.csv"))
    PROF[(g.set, g.Re)] = a
    ucm = a.u_centre_m_s / g.V_mean
    u_end = ucm.iloc[-30:-5].mean()
    # hydrodynamic: first x at which the centreline velocity is within 1 % of 2 u_m (constant properties only)
    xh = a.x_m[ucm >= 0.99 * 2.0].min() if (ucm >= 0.99 * 2.0).any() else np.nan
    # centreline temperature rise relative to the local wall-to-inlet difference
    th_c = (a.T_centre_K - 295.15) / (a.T_wall_K - 295.15)
    xt = a.x_m[th_c >= 0.01].min() if (th_c >= 0.01).any() else np.nan
    k_loc = k_w(a.T_bulk_nf_K) if g.set in ("rig", "ours") else None
    i09 = (a.x_m - 0.90).abs().idxmin()
    mid = a[(a.x_m > 0.1) & (a.x_m < 1.7)]
    dev.append(dict(set=g.set, Re=g.Re, L_h_textbook=0.05 * g.Re * D_I, x_uc_99pct_of_2=xh,
                    uc_over_um_exit=u_end, L_t_textbook=0.05 * g.Re * g.Pr * D_I,
                    x_centre_T_starts=xt, theta_c_exit=th_c.iloc[-5],
                    T_c_exit_minus_in=a.T_centre_K.iloc[-5] - 295.15, delta_T_exit_mm=g.delta_T_exit_mm,
                    Nu_local_0p1m=np.interp(0.1, a.x_m, a.Nu_local), Nu_local_0p9m=np.interp(0.9, a.x_m, a.Nu_local),
                    Nu_local_1p7m=np.interp(1.7, a.x_m, a.Nu_local),
                    T_wall_0p1m_C=np.interp(0.1, a.x_m, a.T_wall_K) - 273.15,
                    T_wall_1p7m_C=np.interp(1.7, a.x_m, a.T_wall_K) - 273.15,
                    T_wall_min_C=a.T_wall_K.min() - 273.15, T_wall_max_C=a.T_wall_K.max() - 273.15,
                    q_0p1m=np.interp(0.1, a.x_m, a.q_wall_W_m2), q_0p9m=np.interp(0.9, a.x_m, a.q_wall_W_m2),
                    q_1p7m=np.interp(1.7, a.x_m, a.q_wall_W_m2),
                    T_od_0p90m_C=np.interp(0.90, a.x_m, a.T_wall_outer_K) - 273.15,
                    T_id_0p90m_C=np.interp(0.90, a.x_m, a.T_wall_K) - 273.15,
                    T_bulk_0p90m_C=np.interp(0.90, a.x_m, a.T_bulk_nf_K) - 273.15,
                    x_Nu_min=a.x_m[a.Nu_local[a.x_m > 0.05].idxmin()], Nu_local_min=a.Nu_local[a.x_m > 0.05].min(),
                    Nu_local_exit=np.interp(1.79, a.x_m, a.Nu_local), q_min=a.q_wall_W_m2[a.x_m > 0.05].min(),
                    visc_factor=(mu_w(g.T_bulk_C + 273.15) / mu_w(g.T_wall_C + 273.15)) ** 0.14,
                    Q_axial_copper_max=g.Q_axial_copper_max, Q=g.Q))
    # save a thinned local profile for the figures
    keep = a.iloc[::10][["x_m", "T_wall_K", "T_bulk_nf_K", "T_centre_K", "q_wall_W_m2", "Nu_local", "u_centre_m_s",
                         "T_wall_outer_K", "T_bulk_hw_K"]]
    keep.to_csv(os.path.join(OUT, f"a03_local_{g.set}_Re{g.Re}.csv"), index=False)
DV = pd.DataFrame(dev)
DV.to_csv(os.path.join(OUT, "a03_development.csv"), index=False)
for key in ("ref_inlet", "rig"):
    d = DV[DV.set == key]
    say(f"--- {key}: hydrodynamic and thermal development")
    say(d[["Re", "L_h_textbook", "x_uc_99pct_of_2", "uc_over_um_exit", "L_t_textbook", "x_centre_T_starts",
           "theta_c_exit", "T_c_exit_minus_in", "delta_T_exit_mm"]].to_string(index=False, float_format=lambda x: f"{x:.4g}"))
    say(f"--- {key}: local Nu, wall temperature and wall heat flux along the tube")
    say(d[["Re", "Nu_local_0p1m", "Nu_local_0p9m", "Nu_local_1p7m", "T_wall_0p1m_C", "T_wall_1p7m_C", "T_wall_min_C",
           "T_wall_max_C", "q_0p1m", "q_0p9m", "q_1p7m"]].to_string(index=False, float_format=lambda x: f"{x:.4g}"))
say("--- where the local Nu is lowest, its value there and at 1.79 m; (mu_bulk/mu_wall)^0.14")
say(DV[["set", "Re", "x_Nu_min", "Nu_local_min", "Nu_local_exit", "q_min", "visc_factor"]]
    .to_string(index=False, float_format=lambda x: f"{x:.4g}"))
d = DV[DV.set == "rig"]
say("--- rig: what a thermocouple on the copper at x = 0.90 m reads, and heat conducted along the copper")
say(d[["Re", "T_od_0p90m_C", "T_id_0p90m_C", "T_bulk_0p90m_C", "Q_axial_copper_max", "Q"]]
    .to_string(index=False, float_format=lambda x: f"{x:.5g}"))

# Nu from one thermocouple at 0.90 m and the inlet-outlet mean bulk (how the rig will reduce it)
say("--- rig: Nu as the rig will reduce it (one wall thermocouple at 0.90 m on the tube's outer surface)")
for _, g in GL[GL.set == "rig"].iterrows():
    t_od = DV[(DV.set == "rig") & (DV.Re == g.Re)].T_od_0p90m_C.iloc[0]
    r_wall = np.log(D_O / D_I) / (2 * np.pi * K_CU * L)
    t_id = t_od - g.Q * r_wall
    h_tc = g.Q / (A_I * (t_id - g.T_bulk_C))
    k_b = g.h * D_I / g.Nu
    say(f"   Re {g.Re}: T_od {t_od:.2f} C, wall resistance drop {g.Q * r_wall * 1000:.1f} mK, h {h_tc:.1f} W/m2K "
        f"({100 * (h_tc / g.h - 1):+.2f} % against the area-mean h {g.h:.1f}), Nu {h_tc * D_I / k_b:.3f} "
        f"(area-mean {g.Nu:.3f})")

# =========================================================================== 5. thermal resistances
say("\n" + "=" * 100)
say("5. WHERE THE THERMAL RESISTANCE SITS (from the mean temperatures of each run)")
rs = []
for key, (df, _, _) in SETS.items():
    if key not in ("rig", "ref_inlet"):
        continue
    for _, r in df.drop_duplicates("Re").sort_values("Re").iterrows():
        ri = (r.T_wall_i_K - r.T_bulk_nf_K) / r.Q_W
        rw = (r.T_wall_o_K - r.T_wall_i_K) / r.Q_W
        ro = (r.T_bulk_hw_K - r.T_wall_o_K) / r.Q_W
        tot = ri + rw + ro
        rs.append(dict(set=key, Re=int(r.Re), R_tube_K_per_W=ri, R_wall=rw, R_annulus=ro, share_tube_pct=100 * ri / tot,
                       share_wall_pct=100 * rw / tot, share_annulus_pct=100 * ro / tot, h_i=r.h_W_m2K, h_o=r.h_o_W_m2K,
                       R_wall_formula=np.log(D_O / D_I) / (2 * np.pi * K_CU * L)))
RS = pd.DataFrame(rs)
RS.to_csv(os.path.join(OUT, "a03_resistance.csv"), index=False)
say(RS.to_string(index=False, float_format=lambda x: f"{x:.4g}"))

# =========================================================================== 6. what letting the properties vary does
say("\n" + "=" * 100)
say("6. WATER PROPERTIES: constant (the reference study's assumption 6) against following temperature")
piv = GL[GL.set.isin(["ref_inlet", "ref_bulk", "ours"])].pivot(index="Re", columns="set", values="Nu")
pivh = GL[GL.set.isin(["ref_inlet", "ref_bulk", "ours"])].pivot(index="Re", columns="set", values="h")
pivp = GL[GL.set.isin(["ref_inlet", "ref_bulk", "ours"])].pivot(index="Re", columns="set", values="dP")
out = pd.DataFrame({"Nu const at 295.15 K": piv.get("ref_inlet"), "Nu const at solved bulk": piv.get("ref_bulk"),
                    "Nu follows T ('ours')": piv.get("ours")})
out["bulk vs inlet %"] = 100 * (out.iloc[:, 1] / out.iloc[:, 0] - 1)
out["variable vs bulk %"] = 100 * (out.iloc[:, 2] / out.iloc[:, 1] - 1)
out["h variable vs bulk %"] = 100 * (pivh.get("ours") / pivh.get("ref_bulk") - 1)
out["dP variable vs bulk %"] = 100 * (pivp.get("ours") / pivp.get("ref_bulk") - 1)
say(out.to_string(float_format=lambda x: f"{x:.4g}"))
say("(the 'ours' set has a 78 mm outer bore against 80 mm; that changes the annulus only)")
for re_ in (800,):
    g = GL[(GL.set == "rig") & (GL.Re == re_)].iloc[0]
    tb, tw = g.T_bulk_C + 273.15, g.T_wall_C + 273.15
    say(f"rig water Re {re_}: bulk {g.T_bulk_C:.2f} C, mean wall {g.T_wall_C:.2f} C; viscosity at the wall is "
        f"{100 * (mu_w(tw) / mu_w(295.15) - 1):+.1f} % of its inlet value and {100 * (mu_w(tw) / mu_w(tb) - 1):+.1f} % "
        f"of its bulk value; conductivity {100 * (k_w(tw) / k_w(tb) - 1):+.2f} % against bulk")

# =========================================================================== 7. draft figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 3, figsize=(15, 4.3))
a = PROF[("rig", 800)]
ax[0].plot(a.x_m, a.T_bulk_hw_K - 273.15, color="0.3", ls="--", label="hot water, bulk")
ax[0].plot(a.x_m, a.T_wall_K - 273.15, color="k", label="inner wall")
ax[0].plot(a.x_m, a.T_bulk_nf_K - 273.15, color="0.3", label="tube water, bulk")
ax[0].plot(a.x_m, a.T_centre_K - 273.15, color="0.6", ls=":", label="tube water, centreline")
ax[0].set_xlabel("distance from the cold inlet x [m]")
ax[0].set_ylabel("temperature [°C]")
ax[0].set_title("(a) Rig water, Re 800: temperatures along the tube", fontsize=10)
ax[0].legend(fontsize=8, frameon=False)
for re_, c in ((400, "0.65"), (800, "0.4"), (2000, "k")):
    a = PROF[("rig", re_)]
    s = a[a.x_m > 0.02]
    ax[1].plot(s.x_m, s.Nu_local, color=c, label=f"Re {re_}")
ax[1].axhline(3.66, color="k", lw=0.6, ls=":")
ax[1].axhline(4.36, color="k", lw=0.6, ls=":")
ax[1].text(1.45, 3.75, "3.66", fontsize=8)
ax[1].text(1.45, 4.45, "4.36", fontsize=8)
ax[1].set_ylim(0, 25)
ax[1].set_xlabel("distance from the cold inlet x [m]")
ax[1].set_ylabel("local Nusselt number")
ax[1].set_title("(b) Rig water: local Nu never reaches a developed value", fontsize=10)
ax[1].legend(fontsize=8, frameon=False)
g = GL[GL.set == "ref_inlet"].sort_values("Re")
ax[2].plot(g.Re, g.Shah, color="0.5", ls="--", label="Shah (Eq. 32)")
ax[2].plot(g.Re, g.ST, color="0.5", ls="-", label="Sieder–Tate (Eq. 19)")
ax[2].plot(g.Re, g.Hausen, color="0.5", ls=":", label="Hausen (Eq. 33)")
ax[2].plot(g.Re, g.Nu, "ks", label="CFD, bulk-mean")
ax[2].plot(g.Re, g.Nu_lm, "s", mfc="white", color="k", label="CFD, log-mean")
ax[2].plot(g.Re, g.Nu_inlet, "^", mfc="white", color="k", label="CFD, inlet-referenced")
ax[2].set_xlabel("Reynolds number")
ax[2].set_ylabel("mean Nusselt number")
ax[2].set_title("(c) Reference-study water: three definitions, three correlations", fontsize=10)
ax[2].legend(fontsize=7.5, frameon=False)
for x in ax:
    x.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "a03_draft_water.png"), dpi=120)

with open(os.path.join(OUT, "a03_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
