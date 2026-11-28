#!/usr/bin/env python3
"""A09 predictions for the rig, for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root, after a03, a07 and a08:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a09_rig_predictions.py

Reads (read-only):
    the campaign tables through a06_bases.load_campaigns(); axial_profiles.csv of rig water (V2 B4) and of the
    equal-volumetric-flow runs (V3 E, V4 C, V4 T)
    analysis/generated/a07_equal_flow_all.csv, a08_T.csv          (signals)
    ANALYSIS/CFD_V2_STUDY/C_physics_rig/derived/C3_conjugate_1d_buoyant_annulus.csv   (an ESTIMATE of a self-mixing
        annulus, from a one-dimensional model; not a CFD result)
Uncertainty inputs typed here from ANALYSIS/02_UNCERTAINTY_ON_THE_RATIO.md, Section 4.4 (measured-wall budget):
    flow term 1.45 %; bias residual 0.26 / 0.53 / 0.80 / 1.09 / 1.41 % at dT_c 8.29 / 4.45 / 3.08 / 2.37 / 1.93 K;
    k term for a Nu comparison 1.00 / 0.89 / 0.83 / 0.80 / 0.78 %
and the random term of the results course's Eq. (8.1): 100 t s sqrt(1/n_nf + 1/n_w) sqrt(1/dT_c^2 + 0.75/dT_w^2),
    t = 2, n = 3 blocks each, s = 0.05 or 0.15 K (s has not been measured yet).
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a09_water.csv, a09_band.csv, a09_band_avg.csv, a09_signal_to_band.csv, a09_sensors.csv, a09_draft_rig.png,
    a09_report.txt
"""
import os, sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a06_bases import load_campaigns  # noqa: E402

OUT = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
V2D = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data"
V3D, V4D = "RESULTS_TO_BRING_BACK_V3/data", "RESULTS_TO_BRING_BACK_V4/data"
D_I, D_O, L, K_CU = 0.014, 0.016, 1.8, 385.0
A_I = np.pi * D_I * L
R_WALL = np.log(D_O / D_I) / (2 * np.pi * K_CU * L)
RES = (400, 800, 1200, 1600, 2000)
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


def rho_w(T): return -3e-3 * T ** 2 + 1.505 * T + 816.781


pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)
V2, V3, V4 = load_campaigns()
v2i = V2.set_index("case_id")


def one_point(folder, row):
    """h and the copper temperature as the rig reduces them: one thermocouple on the tube's outer surface at 0.900 m,
    bulk = mean of inlet and outlet."""
    a = pd.read_csv(os.path.join(folder, "axial_profiles.csv"))
    t_od = float(np.interp(0.90, a.x_m, a.T_wall_outer_K))
    t_id = t_od - row.Q_W * R_WALL
    tb = 0.5 * (row.T_nf_in_K + row.T_nf_out_K)
    return t_od, row.Q_W / (A_I * (t_id - tb)), t_od - tb


# =========================================================================== 1. water
say("=" * 100)
say("1. WATER ON THE RIG AS THE MODEL PREDICTS IT (no gravity): hot water in at 55 C and Re 800, cold water in at 22 C")
bz = pd.read_csv("ANALYSIS/CFD_V2_STUDY/C_physics_rig/derived/C3_conjugate_1d_buoyant_annulus.csv").set_index("Re")
wr = []
WTC = {}
for re_ in RES:
    w = v2i.loc[f"B4_rig_water_p000_mB_Re{re_}"]
    t_od, h_tc, dTw = one_point(os.path.join(V2D, "B4", w.name), w)
    WTC[re_] = (t_od, h_tc, dTw)
    k_b = w.h_W_m2K * D_I / w.Nu
    wr.append(dict(Re=re_, cold_L_min=w.mdot_nf / rho_w(295.15) * 6e4, cold_g_s=1000 * w.mdot_nf,
                   hot_L_min=w.mdot_hw / rho_w(328.15) * 6e4, T_out_C=w.T_nf_out_K - 273.15,
                   dT_c=w.T_nf_out_K - w.T_nf_in_K, T_hw_out_C=w.T_hw_out_K - 273.15, dT_h=w.T_hw_in_K - w.T_hw_out_K,
                   T_od_090_C=t_od - 273.15, Q_W=w.Q_W, Q_loss_W=abs(w.Q_pvc_W), h_area=w.h_W_m2K, Nu_area=w.Nu,
                   h_tc=h_tc, Nu_tc=h_tc * D_I / k_b, dP_Pa=w.dP_Pa, dT_wall_bulk_tc=dTw,
                   est_Q_ratio=bz.loc[re_, "Q_ratio_scen"], est_dT_c=bz.loc[re_, "dTc_scen_applied"],
                   est_T_od_C=bz.loc[re_, "Tod_mid_scen_applied_C"], est_Nu_rig_ratio=bz.loc[re_, "Nurig_ratio_scen"]))
WR = pd.DataFrame(wr)
WR.to_csv(os.path.join(OUT, "a09_water.csv"), index=False)
say(WR[["Re", "cold_L_min", "cold_g_s", "hot_L_min", "T_out_C", "dT_c", "T_hw_out_C", "dT_h", "T_od_090_C", "Q_W",
        "Q_loss_W", "h_area", "Nu_area", "h_tc", "Nu_tc", "dP_Pa"]].to_string(index=False, float_format=lambda x: f"{x:.4g}"))
say("\n--- if the annulus mixes itself by natural convection (a one-dimensional ESTIMATE, not a CFD result):")
say(WR[["Re", "est_Q_ratio", "est_dT_c", "est_T_od_C", "est_Nu_rig_ratio"]].to_string(index=False, float_format=lambda x: f"{x:.4g}"))

# =========================================================================== 2. the band
say("\n" + "=" * 100)
say("2. THE 95 % BAND ON THE MEASURED RATIO h_nf/h_w (wall thermocouple fitted)")
F_DTC = dict(zip(RES, (8.29, 4.45, 3.08, 2.37, 1.93)))
F_BIAS = dict(zip(RES, (0.26, 0.53, 0.80, 1.09, 1.41)))
F_K3 = dict(zip(RES, (1.00, 0.89, 0.83, 0.80, 0.78)))
FLOW = 1.45
T95, N = 2.0, 3
bd = []
for re_ in RES:
    w = WR[WR.Re == re_].iloc[0]
    scen = {"no-gravity model": (w.dT_c, w.dT_wall_bulk_tc),
            "self-mixing annulus (estimate)": (w.est_dT_c, (w.est_T_od_C + 273.15) - (295.15 + 0.5 * w.est_dT_c))}
    for sc, (dtc, dtw) in scen.items():
        for s in (0.05, 0.15):
            rand = 100 * T95 * s * np.sqrt(2 / N) * np.sqrt(1 / dtc ** 2 + 0.75 / dtw ** 2)
            bias = F_BIAS[re_] * F_DTC[re_] / dtc
            uh = np.sqrt(rand ** 2 + FLOW ** 2 + bias ** 2)
            uq = np.sqrt((100 * T95 * s * np.sqrt(2 / N) / dtc) ** 2 + FLOW ** 2 + bias ** 2)
            bd.append(dict(Re=re_, scenario=sc, s_K=s, dT_c=dtc, dT_w=dtw, random=rand, flow=FLOW, bias=bias, U_h=uh,
                           U_Nu=np.sqrt(uh ** 2 + F_K3[re_] ** 2), U_Q=uq))
BD = pd.DataFrame(bd)
BD.to_csv(os.path.join(OUT, "a09_band.csv"), index=False)
say(BD.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
av = []
for (sc, s), g in BD.groupby(["scenario", "s_K"]):
    def avg(col_total, extra=None):
        ind = np.sqrt(g.random ** 2 + g.flow ** 2) if col_total != "U_Q" else np.sqrt(g.U_Q ** 2 - g.bias ** 2)
        com = g.bias if extra is None else np.sqrt(g.bias ** 2 + extra ** 2)
        return float(np.sqrt((np.sqrt((ind ** 2).sum()) / len(g)) ** 2 + com.mean() ** 2))
    k3 = np.array([F_K3[r] for r in g.Re])
    av.append(dict(scenario=sc, s_K=s, per_point_min=g.U_h.min(), per_point_max=g.U_h.max(), U_h_avg=avg("U_h"),
                   U_Nu_avg=avg("U_Nu", k3), per_point_Nu_min=g.U_Nu.min(), per_point_Nu_max=g.U_Nu.max(),
                   U_Q_avg=avg("U_Q")))
AV = pd.DataFrame(av)
AV.to_csv(os.path.join(OUT, "a09_band_avg.csv"), index=False)
say("\n--- per point (lowest and highest over the five flows) and averaged over the five flows")
say(AV.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
NARROW = AV[(AV.scenario.str.startswith("self")) & (AV.s_K == 0.05)].iloc[0]
WIDE = AV[(AV.scenario.str.startswith("no-g")) & (AV.s_K == 0.15)].iloc[0]
say(f"\nnarrow end (self-mixing annulus, s 0.05 K): h ratio {NARROW.U_h_avg:.2f} %, with the k term {NARROW.U_Nu_avg:.2f} %; "
    f"wide end (no-gravity model, s 0.15 K): h ratio {WIDE.U_h_avg:.2f} %, with the k term {WIDE.U_Nu_avg:.2f} %")
say("(supervisor brief v2 and PROJECT_FACTS: per point 1.86 to 8.56 %, averaged 1.20 to 2.90 %)")

# =========================================================================== 3. signal against band
say("\n" + "=" * 100)
say("3. PREDICTED CHANGE IN h AT WATER'S VOLUMETRIC FLOW (mean of the five flows) AGAINST THE AVERAGED BAND")
AL = pd.read_csv(os.path.join(OUT, "a07_equal_flow_all.csv"))
TT = pd.read_csv(os.path.join(OUT, "a08_T.csv"))
sig = []
for (name, phi, st), g in AL.groupby(["fluid", "phi_pct", "set"]):
    sig.append(dict(fluid=f"{name} {phi:g} %", props=f"set {st}", dh=g.dh.mean(), dQ=g.dQ.mean()))
for (phi, rule), g in TT.groupby(["phi_pct", "rule"]):
    sig.append(dict(fluid=f"TiO2 {phi:g} %", props="set B, " + ("dispersed" if rule == "brinkman" else "clumped"),
                    dh=g.dh_eqV.mean(), dQ=g.dQ_eqV.mean()))
SG = pd.DataFrame(sig)
for nm, b in (("narrow", NARROW), ("wide", WIDE)):
    SG[f"SN_h_{nm}"] = SG.dh.abs() / (b.U_Nu_avg)
    SG[f"SN_h_only_{nm}"] = SG.dh.abs() / (b.U_h_avg)
    SG[f"SN_Q_{nm}"] = SG.dQ.abs() / b.U_Q_avg
SG.to_csv(os.path.join(OUT, "a09_signal_to_band.csv"), index=False)
say(SG.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
say("(SN_h_* divides by the band that includes the k term, as the brief does; SN_h_only_* by the band on h alone)")
t = SG[SG.fluid.str.startswith("TiO2") & SG.props.str.contains("set B")]
slope = np.polyfit([0.6, 1, 2], [SG[(SG.fluid == "TiO2 0.6 %") & (SG.props == "set B")].dh.iloc[0],
                                 SG[(SG.fluid == "TiO2 1 %") & SG.props.str.contains("dispersed")].dh.iloc[0],
                                 SG[(SG.fluid == "TiO2 2 %") & SG.props.str.contains("dispersed")].dh.iloc[0]], 1)[0]
say(f"dispersed TiO2: about {slope:.2f} % of h per 1 % of loading; loading for signal = band: "
    f"{NARROW.U_Nu_avg / slope:.2f} % (narrow) to {WIDE.U_Nu_avg / slope:.2f} % (wide); for twice the band: "
    f"{2 * NARROW.U_Nu_avg / slope:.2f} to {2 * WIDE.U_Nu_avg / slope:.2f} %")

# =========================================================================== 4. what the sensors would see
say("\n" + "=" * 100)
say("4. WHAT THE INSTRUMENTS WOULD SEE: shift of each reading against water at the same volumetric flow")
sen = []
cases = [(V3D, r) for _, r in V3[(V3.block == "E") & (V3.set == "rig")].iterrows()]
cases += [(V4D, r) for _, r in V4[(V4.block == "T") & (V4.phi.isin([0.01, 0.02]))].iterrows()]
v4i = V4.set_index("case_id")
for base, r in cases:
    re_ = int(r.Re)
    w = v2i.loc[f"B4_rig_water_p000_mB_Re{re_}"]
    cid, blk, b = r.case_id, r.block, base
    if isinstance(r.get("resolved_in"), str) and r.resolved_in:
        cid, blk, b = r.resolved_in, "C", V4D
    t_od, h_tc, _ = one_point(os.path.join(b, blk, cid), r)
    t_od_w, h_tc_w, _ = WTC[re_]
    label = (f"{r.fluid} {r.prop_model[-1]}" if r.block == "E" else f"TiO2 {100 * r.phi:g} % {r.mu_rule_override}")
    sen.append(dict(fluid=label, water_Re=re_, dT_out_mK=1000 * (r.T_nf_out_K - w.T_nf_out_K),
                    dT_od_090_mK=1000 * (t_od - t_od_w), dT_hw_out_mK=1000 * (r.T_hw_out_K - w.T_hw_out_K),
                    dh_area=100 * (r.h_W_m2K / w.h_W_m2K - 1), dh_one_point=100 * (h_tc / h_tc_w - 1),
                    mdot_g_s=1000 * r.mdot_nf, mdot_ratio=r.mdot_nf / w.mdot_nf))
SE = pd.DataFrame(sen)
SE["one_point_minus_area"] = SE.dh_one_point - SE.dh_area
SE.to_csv(os.path.join(OUT, "a09_sensors.csv"), index=False)
say(SE.to_string(index=False, float_format=lambda x: f"{x:+.3f}"))
e6 = SE[~SE.fluid.str.startswith("TiO2 1 %") & ~SE.fluid.str.startswith("TiO2 2 %")]
say(f"0.6 % fluids: outlet shift {e6.dT_out_mK.min():+.0f} to {e6.dT_out_mK.max():+.0f} mK; wall thermocouple shift "
    f"{e6.dT_od_090_mK.min():+.0f} to {e6.dT_od_090_mK.max():+.0f} mK; one-point h ratio minus area-mean h ratio "
    f"{e6.one_point_minus_area.min():+.3f} to {e6.one_point_minus_area.max():+.3f} point")
e2 = SE[SE.fluid.str.startswith("TiO2 2 %")]
say(f"TiO2 2 %: outlet shift {e2.dT_out_mK.min():+.0f} to {e2.dT_out_mK.max():+.0f} mK; wall thermocouple shift "
    f"{e2.dT_od_090_mK.min():+.0f} to {e2.dT_od_090_mK.max():+.0f} mK; one-point minus area-mean "
    f"{e2.one_point_minus_area.min():+.3f} to {e2.one_point_minus_area.max():+.3f} point")

# =========================================================================== 5. draft figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(12, 4.3))
g = BD[(BD.scenario.str.startswith("no-g")) & (BD.s_K == 0.15)]
g2 = BD[(BD.scenario.str.startswith("self")) & (BD.s_K == 0.05)]
ax[0].fill_between(g.Re, g2.U_Nu.values, g.U_Nu.values, color="0.85", label="95 % band at one flow (best to worst case)")
ax[0].axhline(WIDE.U_Nu_avg, color="k", ls="--", lw=0.8)
ax[0].axhline(NARROW.U_Nu_avg, color="k", ls="--", lw=0.8)
ax[0].text(410, WIDE.U_Nu_avg + 0.12, f"averaged over five flows: {WIDE.U_Nu_avg:.2f} %", fontsize=8)
ax[0].text(410, NARROW.U_Nu_avg + 0.12, f"averaged over five flows: {NARROW.U_Nu_avg:.2f} %", fontsize=8)
for (name, st, mk) in (("TiO2", "B", "D"), ("palm ash", "A", "o"), ("hybrid", "A", "s")):
    s_ = AL[(AL.fluid == name) & (AL.phi_pct == 0.6) & (AL.set == st)].sort_values("water_Re")
    ax[0].plot(s_.water_Re, s_.dh.abs(), mk + "-", color="k", ms=4, lw=0.8, label=f"{name} 0.6 %, set {st}")
ax[0].set_xlabel("water flow, named by water's Re")
ax[0].set_ylabel("predicted change in h, or band [%]")
ax[0].set_xticks(RES)
ax[0].legend(fontsize=7.5, frameon=False, loc="upper left")
ax[0].set_title("(a) At 0.6 % every prediction lies inside the band", fontsize=10)
phis = [0.6, 1, 2, 5]
disp = [SG[(SG.fluid == "TiO2 0.6 %") & (SG.props == "set B")].dh.iloc[0]] + \
       [SG[(SG.fluid == f"TiO2 {p:g} %") & SG.props.str.contains("dispersed")].dh.iloc[0] for p in (1, 2, 5)]
clmp = [np.nan] + [SG[(SG.fluid == f"TiO2 {p:g} %") & SG.props.str.contains("clumped")].dh.iloc[0] for p in (1, 2, 5)]
ax[1].axhspan(0, NARROW.U_Nu_avg, color="0.8")
ax[1].axhspan(NARROW.U_Nu_avg, WIDE.U_Nu_avg, color="0.92")
ax[1].plot(phis, disp, "o-", color="k", label="dispersed")
ax[1].plot(phis, clmp, "s--", color="0.4", label="clumped")
for p, v in zip(phis, disp):
    ax[1].text(p + 0.08, v - 0.5, f"{v:.2f}", fontsize=8)
ax[1].set_xlabel("TiO₂ volume fraction [%]")
ax[1].set_ylabel("change in h averaged over five flows [%]")
ax[1].set_title("(b) 2 % TiO₂ is the lowest loading above the whole band", fontsize=10)
ax[1].legend(fontsize=8, frameon=False)
for a_ in ax:
    a_.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "a09_draft_rig.png"), dpi=120)

with open(os.path.join(OUT, "a09_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
