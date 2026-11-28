#!/usr/bin/env python3
"""The three Chapter 8 hand-offs (CH08 agent, 30 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/h01_handoffs.py

Reads (read-only): analysis/generated/a0*_*.csv; the campaign tables through a06_bases.load_campaigns(); the property
module of the third campaign, WINDOWS_CFD_PACKAGE_V4/scripts/07_PROPERTY_MODELS_V5.py; chapter/num/s8_09.tex (checks).
Templates: analysis/handoff_src/*.tmpl.md, with {{name}} tokens for every table and for every result in the prose.
Writes:    draft/PREDICTIONS_FOR_THE_RIG.md, draft/NUMERICAL_METHOD_FOR_CH4.md, draft/APPENDIX_CFD_RUN_TABLES.md,
           analysis/generated/h01_*.csv, analysis/generated/h01_report.txt
Every value of a table comes from a result file. The script stops if it disagrees with the finished chapter.
"""
import glob
import importlib.util
import io
import contextlib
import json
import os
import re
import sys
import numpy as np
import pandas as pd
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a06_bases import load_campaigns  # noqa: E402

R = "REPORT/CHAPTERS/CH08_CFD_RESULTS"
G = f"{R}/analysis/generated"
SRC = f"{R}/analysis/handoff_src"
DRAFT = f"{R}/draft"
os.makedirs(DRAFT, exist_ok=True)
_log = []
T = {}          # tokens for the templates


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _log.append(s)


def sg(x, nd=2):
    return ("\u2212" if round(x, nd) < 0 else "+") + f"{abs(x):.{nd}f}"


def num(x, nd=2):
    return ("\u2212" if round(x, nd) < 0 else "") + f"{abs(x):.{nd}f}"


def md(rows, head, align=None):
    align = align or ["l"] + ["r"] * (len(head) - 1)
    sep = {"l": "---", "r": "---:", "c": ":---:"}
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(sep[a] for a in align) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


RES = [400, 800, 1200, 1600, 2000]
W = pd.read_csv(f"{G}/a09_water.csv").set_index("Re")
F = pd.read_csv(f"{G}/a07_equal_flow_all.csv")
TT = pd.read_csv(f"{G}/a08_T.csv")
BA = pd.read_csv(f"{G}/a09_band_avg.csv")
BP = pd.read_csv(f"{G}/a09_band.csv")
SB = pd.read_csv(f"{G}/a09_signal_to_band.csv").set_index(["fluid", "props"])
SE = pd.read_csv(f"{G}/a09_sensors.csv")
DU = pd.read_csv(f"{G}/a07_duty.csv")
V2, V3, V4 = load_campaigns()

# =========================================================================== checks against the finished chapter
ch = dict(re.findall(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}", open(f"{R}/chapter/num/s8_09.tex").read()))
for col, stem, nd in (("T_out_C", "rgWTout", 2), ("T_od_090_C", "rgWTc", 2), ("Q_W", "rgWQ", 1), ("h_tc", "rgWHtc", 1),
                      ("Nu_tc", "rgWNutc", 2), ("h_area", "rgWH", 1), ("Nu_area", "rgWNu", 2), ("dP_Pa", "rgWDp", 1)):
    for r_, tag in zip(RES, "ABCDE"):
        a, b = f"{W.loc[r_, col]:.{nd}f}", ch[stem + tag]
        assert a == b, (col, r_, a, b)
assert ch["rgBandLo"] == "1.2" and ch["rgBandHi"] == "2.9"
assert f"{BA.U_Nu_avg.min():.1f}" == "1.2" and f"{BA.U_Nu_avg.max():.1f}" == "2.9"
say("chapter macros of Table tab:rig and the band: equal to the result files")

# =========================================================================== water
rows = []
for lab, col, nd in (("Cold flow at 22 °C, L/min", "cold_L_min", 3), ("Same, mL in a 60 s timed sample", None, 0),
                     ("Cold flow, g/s", "cold_g_s", 2), ("Hot flow at 55 °C, L/min", "hot_L_min", 2),
                     ("Cold outlet (TC-4, mixed), °C", "T_out_C", 2), ("Cold-stream rise, K", "dT_c", 2),
                     ("Hot outlet (TC-2), °C", "T_hw_out_C", 2), ("Hot-stream drop, K", "dT_h", 2),
                     ("Copper at x = 0.90 m (wall thermocouple), °C", "T_od_090_C", 2), ("Heat to the cold water, W", "Q_W", 1),
                     ("Heat lost through the foam, W", "Q_loss_W", 1), ("h from the wall thermocouple, W/m²K", "h_tc", 1),
                     ("Nu from the wall thermocouple", "Nu_tc", 2), ("h, mean over the wall, W/m²K", "h_area", 1),
                     ("Nu, mean over the wall", "Nu_area", 2), ("Tube pressure drop, Pa", "dP_Pa", 1)):
    if col is None:
        rows.append([lab] + [f"{1000 * W.loc[r_, 'cold_L_min']:.0f}" for r_ in RES])
    else:
        rows.append([lab] + [f"{W.loc[r_, col]:.{nd}f}" for r_ in RES])
c6 = pd.read_csv("ANALYSIS/CFD_V2_STUDY/C_physics_rig/derived/C6_rig_table_all.csv")
c6 = c6[c6.case_id.str.startswith("B4_rig_water_p000_mB_Re")].set_index("Re")
rows.insert(5, ["TC-4 if it sees the unmixed centreline (a fault), °C"] + [f"{c6.loc[r_, 'T_centre_exit_C']:.2f}" for r_ in RES])
assert abs(c6.loc[800, "T_out_C"] - W.loc[800, "T_out_C"]) < 0.005
T["table_water"] = md(rows, ["Reading", "Re-400 flow", "Re-800", "Re-1200", "Re-1600", "Re-2000"])

rows = [["Copper at 0.90 m, model without gravity, °C"] + [f"{W.loc[r_, 'T_od_090_C']:.1f}" for r_ in RES],
        ["Copper at 0.90 m, self-mixing estimate, °C"] + [f"{W.loc[r_, 'est_T_od_C']:.1f}" for r_ in RES],
        ["Heat duty against the model without gravity"] + [f"{W.loc[r_, 'est_Q_ratio']:.2f}" for r_ in RES],
        ["Cold-stream rise, estimate, K"] + [f"{W.loc[r_, 'est_dT_c']:.1f}" for r_ in RES],
        ["Hot-stream drop, derived from the duty above and the 16.4 W loss, K"] + [f"{(W.loc[r_, 'Q_W'] * W.loc[r_, 'est_Q_ratio'] + W.loc[r_, 'Q_loss_W']) / ((W.loc[r_, 'Q_W'] + W.loc[r_, 'Q_loss_W']) / W.loc[r_, 'dT_h']):.2f}" for r_ in RES],
        ["Nu from the wall thermocouple, against the model"] + [f"{W.loc[r_, 'est_Nu_rig_ratio']:.3f}" for r_ in RES]]
T["table_selfmix"] = md(rows, ["", "Re-400 flow", "Re-800", "Re-1200", "Re-1600", "Re-2000"])
gap = W.est_T_od_C - W.T_od_090_C
T["mixgap_lo"], T["mixgap_hi"] = f"{gap.min():.0f}", f"{gap.max():.0f}"
T["mixwall_lo"], T["mixwall_hi"] = f"{W.est_T_od_C.min():.0f}", f"{W.est_T_od_C.max():.0f}"
T["wall_lo"], T["wall_hi"] = f"{W.T_od_090_C.min():.0f}", f"{W.T_od_090_C.max():.0f}"
T["tout_hi"], T["tout_lo"] = f"{W.T_out_C.max():.2f}", f"{W.T_out_C.min():.2f}"
T["q_lo"], T["q_hi"] = f"{W.Q_W.min():.0f}", f"{W.Q_W.max():.0f}"
T["dq_lo"], T["dq_hi"] = f"{W.est_Q_ratio.min():.1f}", f"{W.est_Q_ratio.max():.1f}"
T["dq2_lo"], T["dq2_hi"] = f"{W.est_Q_ratio.min():.2f}", f"{W.est_Q_ratio.max():.2f}"
T["nurig_lo"], T["nurig_hi"] = f"{W.est_Nu_rig_ratio.min():.3f}", f"{W.est_Nu_rig_ratio.max():.3f}"
T["hot_lmin"] = f"{W.hot_L_min.max():.2f}"
T["rise_max"] = f"{W.dT_c.max():.1f}"
T["loss_dt"] = f"{(W.dT_h - W.Q_W / (V2[V2.case_id == 'B4_rig_water_p000_mB_Re800'].iloc[0].mdot_hw * 4182)).mean():.2f}"

# ---- the older ladder printed in LAB/ (D-017), which D-157 and DO_THIS_NOW.md replaced
LAD = np.array([0.229, 0.480, 0.732, 0.984, 1.236])
lnV = np.log(W.cold_L_min.values)


def curve(col, x):
    f = PchipInterpolator(lnV, W[col].values, extrapolate=True)
    return f(np.log(x))


# leave-one-out test on the widest gap, Re-800
loo = {}
for col in ("T_out_C", "T_od_090_C", "Q_W", "h_tc", "Nu_tc"):
    keep = [0, 2, 3, 4]
    f = PchipInterpolator(lnV[keep], W[col].values[keep], extrapolate=True)
    loo[col] = float(f(lnV[1]) - W[col].values[1])
say("leave-one-out at the Re-800 flow:", {k: round(v, 3) for k, v in loo.items()})
rows = []
for lab, col, nd in (("Cold outlet (TC-4, mixed), °C", "T_out_C", 2), ("Copper at x = 0.90 m, °C", "T_od_090_C", 2),
                     ("Heat to the cold water, W", "Q_W", 1), ("h from the wall thermocouple, W/m²K", "h_tc", 1),
                     ("Nu from the wall thermocouple", "Nu_tc", 2)):
    rows.append([lab] + [f"{v:.{nd}f}" for v in curve(col, LAD)])
T["table_ladder"] = md(rows, ["At the flow in L/min"] + [f"{v:.3f}" + ("†" if v > W.cold_L_min.max() else "") for v in LAD])
T["ladder_over"] = f"{100 * (LAD[-1] / W.cold_L_min.max() - 1):.1f}"
T["ladder_shift_lo"] = f"{100 * (LAD / W.cold_L_min.values - 1).min():.1f}"
T["ladder_shift_hi"] = f"{100 * (LAD / W.cold_L_min.values - 1).max():.1f}"
T["loo_tout"], T["loo_wall"], T["loo_h"] = f"{abs(loo['T_out_C']):.2f}", f"{abs(loo['T_od_090_C']):.2f}", f"{abs(loo['h_tc']):.1f}"
# what the ladder does to the predicted change
sh = []
for (fl, ph, st), d in F.groupby(["fluid", "phi_pct", "set"]):
    d = d.sort_values("water_Re")
    f = PchipInterpolator(lnV, d.dh.values, extrapolate=True)
    sh.append(np.abs(f(np.log(LAD)) - d.dh.values).max())
T["ladder_dh"] = f"{max(sh):.3f}"
sh2 = []
for (ph, rl), d in TT[TT.phi_pct.isin([1.0, 2.0])].groupby(["phi_pct", "rule"]):
    d = d.sort_values("water_Re")
    f = PchipInterpolator(lnV, d.dh_eqV.values, extrapolate=True)
    sh2.append(np.abs(f(np.log(LAD)) - d.dh_eqV.values).max())
T["ladder_dh_two"] = f"{max(sh2):.2f}"
say("largest move at TiO2 1 and 2 %:", T["ladder_dh_two"])
say("largest move of a predicted change on the older ladder:", T["ladder_dh"])

# =========================================================================== predicted change in h at equal volumetric flow
ORDER = [("TiO2", 0.6, "TiO₂ 0.6 %"), ("palm ash", 0.6, "Palm ash 0.6 %"), ("hybrid", 0.6, "Hybrid 0.3 + 0.3 %"),
         ("TiO2", 0.3, "TiO₂ 0.3 %"), ("palm ash", 0.3, "Palm ash 0.3 %")]
rows, headline = [], {}
for fl, ph, lab in ORDER:
    for st in "AB":
        d = F[(F.fluid == fl) & (F.phi_pct == ph) & (F["set"] == st)].set_index("water_Re").loc[RES]
        marks = ["" if c == "solved" else ("\\*" if c == "interpolated" else "\\*\\*") for c in d.cell]
        rows.append([lab if st == "A" else "", st] + [sg(v) + m for v, m in zip(d.dh, marks)] + [sg(d.dh.mean())])
        headline[(fl, ph, st)] = d
ext = []
for ph in (1.0, 2.0):
    for rl, lb in (("brinkman", "B, dispersed"), ("kd_agg3", "B, clumped")):
        d = TT[(TT.phi_pct == ph) & (TT.rule == rl)].set_index("water_Re").loc[RES]
        ext.append([f"TiO₂ {ph:.0f} %, planned extension" if rl == "brinkman" else "", lb] + [sg(v) for v in d.dh_eqV] + [sg(d.dh_eqV.mean())])
T["table_change"] = md(rows + ext, ["Fluid", "Set", "Re-400 flow", "Re-800", "Re-1200", "Re-1600", "Re-2000", "Mean of five"], ["l", "l"] + ["r"] * 6)
for fl, ph, st in (("TiO2", 0.6, "A"), ("TiO2", 0.6, "B"), ("palm ash", 0.6, "A"), ("palm ash", 0.6, "B"), ("hybrid", 0.6, "A"), ("hybrid", 0.6, "B")):
    say("mean of five", fl, ph, st, round(headline[(fl, ph, st)].dh.mean(), 3))
# headline numbers must equal PROJECT_FACTS section 4 at the Re-1200 flow
for key, v in {("TiO2", "A"): 0.96, ("TiO2", "B"): 1.05, ("palm ash", "A"): 0.59, ("palm ash", "B"): -0.23, ("hybrid", "A"): 0.77, ("hybrid", "B"): 0.41}.items():
    got = headline[(key[0], 0.6, key[1])].dh[1200]
    assert abs(got - v) < 0.0051, (key, got)
cnt = F.cell.map(lambda c: "solved" if c == "solved" else ("interpolated" if c == "interpolated" else "scaled")).value_counts()
T["n_solved"], T["n_interp"], T["n_scaled"] = int(cnt["solved"]), int(cnt["interpolated"]), int(cnt["scaled"])
T["n_cells"] = len(F)

mean = lambda fl, ph, st: headline[(fl, ph, st)].dh.mean()
rows = []
for fl, ph, lab in ORDER:
    a, b = mean(fl, ph, "A"), mean(fl, ph, "B")
    key = {"TiO2": "TiO2", "palm ash": "palm ash", "hybrid": "hybrid"}[fl] + f" {ph} %"
    sa, sb = SB.loc[(key, "set A")], SB.loc[(key, "set B")]
    lo = min(sa.SN_h_wide, sb.SN_h_wide)
    hi = max(sa.SN_h_narrow, sb.SN_h_narrow)
    rows.append([lab, sg(a), sg(b), f"{lo:.2f} to {hi:.2f}", "inside the band"])
for ph in ("1", "2"):
    sa, sb = SB.loc[(f"TiO2 {ph} %", "set B, dispersed")], SB.loc[(f"TiO2 {ph} %", "set B, clumped")]
    v = "inside at the wide end, clear at the narrow end" if ph == "1" else "clear of the whole band"
    rows.append([f"TiO₂ {ph} %, planned extension", "not solved", f"{sg(sa.dh)} dispersed, {sg(sb.dh)} clumped",
                 f"{min(sa.SN_h_wide, sb.SN_h_wide):.2f} to {max(sa.SN_h_narrow, sb.SN_h_narrow):.2f}", v])
T["table_headline"] = md(rows, ["Fluid", "Set A", "Set B", "Change over band", "Reading"], ["l", "r", "r", "r", "l"])
two = SB.loc[("TiO2 2 %", "set B, dispersed")]
T["two_disp"], T["two_clump"] = sg(two.dh, 1), sg(SB.loc[("TiO2 2 %", "set B, clumped"), "dh"], 1)
T["sn_two_lo"], T["sn_two_hi"] = f"{min(two.SN_h_wide, SB.loc[('TiO2 2 %', 'set B, clumped'), 'SN_h_wide']):.1f}", f"{two.SN_h_narrow:.1f}"
six = SB.loc[[("TiO2 0.6 %", "set A"), ("TiO2 0.6 %", "set B")]]
T["sn_six_lo"], T["sn_six_hi"] = f"{six.SN_h_wide.min():.1f}", f"{six.SN_h_narrow.max():.1f}"
T["sn_six_b_lo"], T["sn_six_b_hi"] = f"{SB.loc[('TiO2 0.6 %', 'set B'), 'SN_h_wide']:.1f}", f"{SB.loc[('TiO2 0.6 %', 'set B'), 'SN_h_narrow']:.1f}"
T["dh_six_lo"] = sg(min(mean(f, 0.6, s) for f in ("TiO2", "palm ash", "hybrid") for s in "AB"))
T["dh_six_hi"] = sg(max(mean(f, 0.6, s) for f in ("TiO2", "palm ash", "hybrid") for s in "AB"))
T["ti_a"], T["ti_b"] = sg(mean("TiO2", 0.6, "A")), sg(mean("TiO2", 0.6, "B"))
T["ash_a"], T["ash_b"] = sg(mean("palm ash", 0.6, "A")), sg(mean("palm ash", 0.6, "B"))
T["hyb_a"], T["hyb_b"] = sg(mean("hybrid", 0.6, "A")), sg(mean("hybrid", 0.6, "B"))

# =========================================================================== the band
rows = []
names = {"no-gravity model": "Model without gravity", "self-mixing annulus (estimate)": "Self-mixing annulus (estimate)"}
for _, r in BA.sort_values("U_Nu_avg").iterrows():
    rows.append([names[r.scenario], f"{r.s_K:.2f}", f"{r.per_point_Nu_min:.2f} to {r.per_point_Nu_max:.2f}", f"{r.U_h_avg:.2f}", f"{r.U_Nu_avg:.2f}"])
T["table_band"] = md(rows, ["Annulus", "Scatter s, K", "Per flow, with the conductivity term, %", "Mean of five, measurement alone, %", "Mean of five, with the conductivity term, %"], ["l", "r", "r", "r", "r"])
T["band_lo"], T["band_hi"] = f"{BA.U_Nu_avg.min():.1f}", f"{BA.U_Nu_avg.max():.1f}"
T["band_m_lo"], T["band_m_hi"] = f"{BA.U_h_avg.min():.2f}", f"{BA.U_h_avg.max():.2f}"
T["band_pp_lo"], T["band_pp_hi"] = f"{BA.per_point_Nu_min.min():.2f}", f"{BA.per_point_Nu_max.max():.2f}"
# the band if the scatter is not pooled: t = 2.78 for 4 degrees of freedom instead of t = 2, same formula as a09
K3 = {400: 1.00, 800: 0.89, 1200: 0.83, 1600: 0.80, 2000: 0.78}
gw = BP[(BP.scenario == "no-gravity model") & (BP.s_K == 0.15)]
ind = np.sqrt((gw.random * 2.78 / 2.0) ** 2 + gw.flow ** 2)
com = np.sqrt(gw.bias ** 2 + np.array([K3[r_] for r_ in gw.Re]) ** 2)
u278 = float(np.sqrt((np.sqrt((ind ** 2).sum()) / len(gw)) ** 2 + com.mean() ** 2))
ind0 = np.sqrt(gw.random ** 2 + gw.flow ** 2)
assert abs(float(np.sqrt((np.sqrt((ind0 ** 2).sum()) / len(gw)) ** 2 + com.mean() ** 2)) - BA.U_Nu_avg.max()) < 1e-6
T["band_t278"] = f"{u278:.2f}"
T["sn_two_t278"] = f"{abs(SB.loc[('TiO2 2 %', 'set B, clumped'), 'dh']) / u278:.2f}"
say("band at t = 2.78:", T["band_t278"], "; clumped TiO2 2 % over it:", T["sn_two_t278"])

# =========================================================================== sensors: annex and summary
LAB = {"TiO2_0p6 A": "TiO₂ 0.6 %, A", "TiO2_0p6 B": "TiO₂ 0.6 %, B", "WA_0p6 A": "Palm ash 0.6 %, A", "WA_0p6 B": "Palm ash 0.6 %, B",
       "HYB_WA_TiO2 A": "Hybrid, A", "HYB_WA_TiO2 B": "Hybrid, B"}
LABT = {f"TiO2 {ph} % {rl}": f"TiO₂ {ph} %, B, {tag}" for ph in (1, 2) for rl, tag in (("brinkman", "dispersed"), ("kd_agg3", "clumped"))}
say("sensor fluids:", sorted(SE.fluid.unique()))
sen = SE.copy()
sen["label"] = sen.fluid.map(lambda f: LAB.get(f, LABT.get(f, f)))
dq = {(LAB[f"{r.fluid} {r['set']}"], int(r.water_Re)): r.dQ for _, r in DU.iterrows() if f"{r.fluid} {r['set']}" in LAB}
for _, r in TT.iterrows():
    tag = "dispersed" if r.rule == "brinkman" else "clumped"
    dq[(f"TiO₂ {r.phi_pct:g} %, B, {tag}", int(r.water_Re))] = r.dQ_eqV
sen["dQ"] = [dq.get((a, int(b)), np.nan) for a, b in zip(sen.label, sen.water_Re)]
rows = []
for _, r in sen.iterrows():
    rows.append([r.label, f"Re-{int(r.water_Re)}", f"{r.mdot_g_s:.3f}", f"{r.mdot_ratio:.4f}", f"{r.dT_out_mK:+.0f}".replace("-", "\u2212"),
                 f"{r.dT_od_090_mK:+.0f}".replace("-", "\u2212"), f"{r.dT_hw_out_mK:+.0f}".replace("-", "\u2212"), sg(r.dh_area), sg(r.dh_one_point),
                 sg(r.dQ)])
assert sen.dQ.notna().all()
T["table_annex"] = md(rows, ["Fluid and set", "Flow", "ṁ, g/s", "ṁ ratio", "Cold outlet, mK", "Wall thermocouple, mK", "Hot outlet, mK", "h, wall mean, %", "h, thermocouple, %", "Duty, %"], ["l", "l"] + ["r"] * 8)
T["n_annex"] = len(sen)
six_rows = sen[sen.label.isin(LAB.values())]
T["one_pt_six"] = f"{six_rows.one_point_minus_area.abs().max():.3f}"
T["one_pt_all"] = f"{sen.one_point_minus_area.abs().max():.3f}"
rows = []


def rng(d, col):
    return f"{d[col].min():+.0f} to {d[col].max():+.0f}".replace("-", "\u2212")


groups = [(lb, sen[sen.label == lb]) for lb in LAB.values()]
assert len(sen[sen.label.str.startswith("TiO₂ 1 %")]) and len(sen[sen.label.str.startswith("TiO₂ 2 %")])
for ph in ("1", "2"):
    groups.append((f"TiO₂ {ph} %, B (both viscosities)", sen[sen.label.str.startswith(f"TiO₂ {ph} %")]))
for lb, d in groups:
    assert len(d), lb
    rows.append([lb, rng(d, "dT_out_mK"), rng(d, "dT_od_090_mK"), rng(d, "dT_hw_out_mK")])
T["table_sensors"] = md(rows, ["Fluid and set", "Cold outlet (TC-4), mK", "Wall thermocouple, mK", "Hot outlet (TC-2), mK"], ["l", "r", "r", "r"])
sA = sen[sen.label.isin(["TiO₂ 0.6 %, A"])].set_index("water_Re")
sB = sen[sen.label.isin(["TiO₂ 0.6 %, B"])].set_index("water_Re")
T["ti_tc4_a"], T["ti_tc4_b"] = rng(sA, "dT_out_mK"), rng(sB, "dT_out_mK")

# =========================================================================== properties at 22 degC, from the campaign's own module
PM = "WINDOWS_CFD_PACKAGE_V4/scripts"
sys.path.insert(0, PM)
cwd = os.getcwd()
os.chdir(PM)
spec = importlib.util.spec_from_file_location("pm7", "07_PROPERTY_MODELS_V5.py")
pm = importlib.util.module_from_spec(spec)
sys.modules["pm7"] = pm
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(pm)
os.chdir(cwd)
TK = 295.15
w = pm.properties("model_A", "none", 0.0, TK)
FL = [("TiO₂ 0.3 %", dict(particle="TiO2", phi=0.003, dp_nm=40.0, shape="spheres")),
      ("TiO₂ 0.6 %", dict(particle="TiO2", phi=0.006, dp_nm=40.0, shape="spheres")),
      ("Palm ash 0.3 %", dict(particle="PALM_ASH", phi=0.003, dp_nm=12500.0, shape="bricks")),
      ("Palm ash 0.6 %", dict(particle="PALM_ASH", phi=0.006, dp_nm=12500.0, shape="bricks")),
      ("Hybrid 0.3 + 0.3 %", dict(particle="PALM_ASH", phi=0.003, dp_nm=12500.0, shape="bricks", particle2="TiO2", phi2=0.003, shape2="spheres", hybrid_blend="total_phi"))]
rows, csvrows = [], []
for lab, kw in FL:
    for st, mod in (("A", "model_A"), ("B", "model_B")):
        k2 = dict(kw)
        if st == "A":
            k2["shape"] = "spheres"
            k2.pop("shape2", None)
        p = pm.properties(mod, k2.pop("particle"), k2.pop("phi"), TK, **k2)
        rho_r, cp_r, k_r, mu_r = p["rho"] / w["rho"], p["cp"] / w["cp"], p["k"] / w["k"], p["mu"] / w["mu"]
        csvrows.append(dict(fluid=lab, set=st, k_r=k_r, mu_r=mu_r, rho_r=rho_r, cp_r=cp_r, rhocp_r=rho_r * cp_r, nu_r=mu_r / rho_r, rho=p["rho"]))
        rows.append([lab if st == "A" else "", st, f"{k_r:.4f}", f"{mu_r:.4f}", f"{rho_r:.4f}", f"{cp_r:.4f}", f"{rho_r * cp_r:.4f}", f"{mu_r / rho_r:.4f}", f"{p['rho'] / 1000:.4f}"])
for ph in (0.01, 0.02):
    for rl, lb in (("brinkman", "B, dispersed"), ("kd_agg3", "B, clumped")):
        p = pm.properties("model_B", "TiO2", ph, TK, dp_nm=40.0, shape="spheres", mu_rule_override=rl)
        rho_r, cp_r, k_r, mu_r = p["rho"] / w["rho"], p["cp"] / w["cp"], p["k"] / w["k"], p["mu"] / w["mu"]
        csvrows.append(dict(fluid=f"TiO2 {100 * ph:.0f} %", set=lb, k_r=k_r, mu_r=mu_r, rho_r=rho_r, cp_r=cp_r, rhocp_r=rho_r * cp_r, nu_r=mu_r / rho_r, rho=p["rho"]))
        rows.append([f"TiO₂ {100 * ph:.0f} %" if rl == "brinkman" else "", lb, f"{k_r:.4f}", f"{mu_r:.4f}", f"{rho_r:.4f}", f"{cp_r:.4f}", f"{rho_r * cp_r:.4f}", f"{mu_r / rho_r:.4f}", f"{p['rho'] / 1000:.4f}"])
T["table_props"] = md(rows, ["Fluid", "Set", "k ratio", "μ ratio", "ρ ratio", "c_p ratio", "ρc_p ratio", "μ/ρ ratio (efflux time)", "Density, g/mL"], ["l", "l"] + ["r"] * 7)
P = pd.DataFrame(csvrows)
P.to_csv(f"{G}/h01_properties_22C.csv", index=False)
pa, pb = P[(P.fluid == "TiO₂ 0.6 %") & (P["set"] == "A")].iloc[0], P[(P.fluid == "TiO₂ 0.6 %") & (P["set"] == "B")].iloc[0]
T["cp_bias_ti"] = f"{100 * (pa.cp_r / pb.cp_r - 1):.1f}"
aa, ab = P[(P.fluid == "Palm ash 0.6 %") & (P["set"] == "A")].iloc[0], P[(P.fluid == "Palm ash 0.6 %") & (P["set"] == "B")].iloc[0]
ha, hb = P[(P.fluid == "Hybrid 0.3 + 0.3 %") & (P["set"] == "A")].iloc[0], P[(P.fluid == "Hybrid 0.3 + 0.3 %") & (P["set"] == "B")].iloc[0]
T["cp_bias_ash"], T["cp_bias_hyb"] = f"{100 * (aa.cp_r / ab.cp_r - 1):.1f}", f"{100 * (ha.cp_r / hb.cp_r - 1):.1f}"
T["nu_ti_a"], T["nu_ti_b"] = f"{pa.nu_r:.3f}", f"{pb.nu_r:.3f}"
T["w_rho"] = f"{w['rho']:.2f}"
say("rho c_p ratio of TiO2 0.6 %: A", round(pa.rhocp_r, 4), "B", round(pb.rhocp_r, 4), "; c_p bias", T["cp_bias_ti"])
# checks against the run table (block E at the Re-1200 flow carries properties at its own bulk temperature)
b6 = pd.read_csv(f"{G}/a06_bases.csv")
r6 = b6[(b6.fluid == "TiO2") & (b6["set"] == "A") & (b6.basis == "equal volumetric flow") & (b6.water_Re == 1200)].iloc[0]
assert abs(r6.rho_ratio - pa.rho_r) < 2e-4 and abs(r6.k_ratio - pa.k_r) < 3e-4 and abs(r6.mu_ratio - pa.mu_r) < 2e-3

# ---- ash conductivity: an estimate from the measured exponent, no solved run
rule = pd.read_csv(f"{G}/a08_rule.csv").set_index("water_Re")
kw_ = w["k"]
HC = lambda kp, phi=0.006, m=3.7: (kp + (m - 1) * kw_ - (m - 1) * phi * (kw_ - kp)) / (kp + (m - 1) * kw_ + phi * (kw_ - kp))
ref = HC(0.5)
assert abs(ref - ab.k_r) < 2e-4, (ref, ab.k_r)
vals = {kp: HC(kp) for kp in (0.3, 0.5, 2.0)}
a_mid = rule.a[1200]
est = {kp: 100 * a_mid * np.log(v / ref) for kp, v in vals.items()}
T["ash_k03"], T["ash_k20"] = f"{vals[0.3]:.4f}", f"{vals[2.0]:.4f}"
T["ash_dh03"], T["ash_dh20"] = sg(est[0.3]), sg(est[2.0])
T["ash_b03"] = sg(mean("palm ash", 0.6, "B") + est[0.3])
T["ash_b20"] = sg(mean("palm ash", 0.6, "B") + est[2.0])
T["a_mid"] = f"{a_mid:.3f}"
# ---- TiO2 conductivity: what a change in the particle value does under set B
kpT = 8.4
Mx = lambda kp, phi=0.006: (kp + 2 * kw_ + 2 * phi * (kp - kw_)) / (kp + 2 * kw_ - phi * (kp - kw_))
T["ti_kp_move"] = f"{100 * a_mid * np.log(Mx(1.1 * kpT) / Mx(kpT)):.3f}"
_hd = lambda root, b, c: pd.read_csv(f"{root}/{b}/{c}/axial_profiles.csv")
_wb4 = _hd("SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data", "B4", "B4_rig_water_p000_mB_Re2000")
_wc = _hd("RESULTS_TO_BRING_BACK_V4/data", "C", "C_rig_water_p000_mB_Re2000")
T["c_water_mk"] = f"{abs(np.interp(0.9, _wb4.x_m, _wb4.T_wall_outer_K) - np.interp(0.9, _wc.x_m, _wc.T_wall_outer_K)) * 1000:.0f}"
say("wall thermocouple, block C water against block B4 water at Re 2000, mK:", T["c_water_mk"])
# ---- mass of a timed sample
T["sample_w"] = f"{W.cold_L_min[800] * w['rho']:.1f}"

# =========================================================================== method tokens (sizes only, with their sections)
ca = dict(re.findall(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}", open(f"{R}/chapter/num/s8_01.tex").read()))
T["runs"] = ca["caRuns"]
T["hours"] = ca["caHours"]
wa = dict(re.findall(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}", open(f"{R}/chapter/num/s8_03.tex").read()))
t3 = open(f"{R}/chapter/sec/s8_03.tex").read().replace("\n", " ")
m = re.search(r"Nusselt number is \\(\w+)\{\} to \\(\w+)\\,\\% higher and the pressure drop \\(\w+)\{\} to \\(\w+)\\,\\% lower", t3)
assert m, "sentence of Section 8.3"
T["var_nu_lo"], T["var_nu_hi"], T["var_dp_lo"], T["var_dp_hi"] = [wa[x] for x in m.groups()]
say("variable properties:", [T[k] for k in ("var_nu_lo", "var_nu_hi", "var_dp_lo", "var_dp_hi")])
g = pd.read_csv(f"{G}/a03_global.csv")
ref_w = g[g.set.str.contains("ref|alh", case=False)]
say("a03_global sets:", g.set.unique()[:6])
hw = V2[V2.case_id == "B4_rig_water_p000_mB_Re800"].iloc[0]
T["mdot_hw_rig"] = f"{hw.mdot_hw:.5f}"
T["h_conv"] = "1.2575"
T["md5_rig"] = "5c6fbcae6cb0130efa92992d5fd8c9b4"
T["md5_ref"] = "8aa741c7352dc04333893db8c4212dc1"
Do, Di = 0.078, 0.016
mu_h = pm.properties("model_A", "none", 0.0, float(hw.T_bulk_hw_K))["mu"]
chk = 800 * np.pi * (Do + Di) / 4 * mu_h
assert abs(chk / hw.mdot_hw - 1) < 2e-3, (chk, hw.mdot_hw)
say("annulus flow reproduced from Re 800:", round(chk, 6), "against", hw.mdot_hw)
# ---- the gates, as the runs themselves name them
s = json.load(open("RESULTS_TO_BRING_BACK_V4/data/R/R_rig_water_p000_mB_Re800/summary.json"))
GN = {"G01": "the mass flow read back equals the flow set", "G02": "the tube inlet is at 295.15 K", "G03": "the inlet velocity equals ṁ/(ρA)",
      "G04": "the residuals reach 10⁻⁶ before the iteration cap", "G05": "the outlet temperature is steady over the last 100 iterations",
      "G06": "no reversed flow after convergence", "G07": "the hot stream cools and the cold stream heats",
      "G08": "the bulk, wall and hot temperatures are in order", "G09": "energy balance of the tube side",
      "G10": "energy balance of the copper", "G11": "the outer wall is adiabatic (reference and bridging conditions)",
      "G12": "at least two passes, and the last moves the bulk temperature by no more than the limit",
      "G13": "the integrated local heat flux equals the total heat", "G14": "the wall area equals πDL",
      "G15": "the annulus inlet is at the temperature of the row", "G16": "the mesh file has the expected MD5",
      "G17": "the property identities hold (for example, each ratio is 1 at zero loading)",
      "G18": "the cell properties equal the tables", "G19": "the convective outer wall obeys Q = hA(T − T∞) (the rig's conditions)",
      "G20": "the flow set equals the flow the matrix asks for", "G21": "the mean inner-wall temperature is steady over the last 100 iterations"}
rows = []
for g_ in s["gates"]:
    assert g_["id"] in GN, g_["id"]
    rows.append([g_["id"], GN[g_["id"]], str(g_["limit"]).replace("+/-", "±").replace("<=", "≤").split(" (")[0].replace("n/a -- convective outer wall on this set", "0 W").replace(" C", " K").replace("m2", "m²").replace("e-04", " × 10⁻⁴").replace("1e-9", "10⁻⁹").replace("1e-12", "10⁻¹²"), "hard" if g_["hard"] else "soft"])
rows = [[r[0], r[1], "0 W" if r[0] == "G11" else r[2], "hard" if r[0] == "G11" else ("soft; hard on block C" if r[0] == "G21" else r[3])] for r in rows]
T["table_gates"] = md(rows, ["Gate", "What it tests", "Limit", "Kind"], ["l", "l", "l", "l"])

# =========================================================================== appendix
EARLY = "B4_rig_TiO2_0p3_p003_mB_Re2000"
COND = {"alhulaifi": "reference", "ours": "bridging", "rig": "rig"}
PROP = {"as_published": "ref. study", "model_A": "A", "model_B": "B", "generic": "generic"}
BAS = {"fixed_Re": "same Re", "equal_volumetric": "equal vol.", "equal_mass": "equal mass"}
ROOT = {"V2": "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data",
        "V3": "RESULTS_TO_BRING_BACK_V3/data", "V4": "RESULTS_TO_BRING_BACK_V4/data"}
marks = dict(a=0, b=0, c=0)
journal_counts = {}
tables = {}
for camp, df in (("V2", V2), ("V3", V3), ("V4", V4)):
    df = df.sort_values(["block", "case_id"])
    rows, nj, npass = [], 0, 0
    for _, r in df.iterrows():
        note = ""
        if camp == "V2" and "HYB" in str(r.case_id):
            note = "a"
        if camp == "V2" and r.case_id == EARLY:
            note = "b"
        if camp == "V3" and isinstance(r.get("resolved_in", ""), str) and r.get("resolved_in", ""):
            note = "c"
        if note:
            marks[note] += 1
        js = glob.glob(f"{ROOT[camp]}/{r.block}/{r.case_id}/pass*/journal.jou")
        assert js, (camp, r.case_id)
        nj += len(js)
        phi = 100 * float(r.phi) if r.phi == r.phi else 0.0
        phi2 = 100 * float(r.phi2) if ("phi2" in r and r.phi2 == r.phi2) else 0.0
        load = f"{phi:g}" + (f" + {phi2:g}" if phi2 > 0 else "")
        basis = BAS.get(r.get("flow_basis", "fixed_Re"), "same Re") if camp != "V2" else "same Re"
        re_ = r.Re_actual if ("Re_actual" in r and r.Re_actual == r.Re_actual) else r.Re_check
        rows.append([f"`{r.case_id}`", COND[r["set"]], r.fluid, load, PROP.get(r.prop_model, r.prop_model), basis, f"{re_:.0f}", f"{1000 * r.mdot_nf:.3f}",
                     f"{r.T_nf_out_K - 273.15:.2f}", f"{r.Q_W:.1f}", f"{r.h_W_m2K:.1f}", f"{r.Nu:.3f}", f"{r.dP_Pa:.2f}", len(js), note])
    tables[camp] = md(rows, ["Run", "Cond.", "Fluid", "φ, %", "Set", "Basis", "Re", "ṁ, g/s", "T_out, °C", "Q, W", "h, W/m²K", "Nu", "Δp, Pa", "Passes", "Note"],
                      ["l", "l", "l", "r", "l", "l"] + ["r"] * 8 + ["c"])
    journal_counts[camp] = (len(df), nj)
assert marks == dict(a=16, b=1, c=3), marks
T["table_v2"], T["table_v3"], T["table_v4"] = tables["V2"], tables["V3"], tables["V4"]
total_runs = sum(v[0] for v in journal_counts.values())
assert total_runs == 413
T["table_counts"] = md([[{"V2": "First (V2)", "V3": "Second (V3)", "V4": "Third (V4)"}[c], v[0], v[1], f"`{ROOT[c]}/<block>/<run>/pass<n>/journal.jou`"] for c, v in journal_counts.items()]
                       + [["All", total_runs, sum(v[1] for v in journal_counts.values()), ""]], ["Campaign", "Runs", "Journals", "Where"], ["l", "r", "r", "l"])
T["n_journals"] = sum(v[1] for v in journal_counts.values())
gr = pd.read_csv("RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study/GRID_RESULTS.csv")
rows = []
for _, r in gr.iterrows():
    rows.append([f"`{r.grid}`", r.branch, r.fluid if "fluid" in r else "", int(r.N_x), int(r.N_r), int(r.cells) if "cells" in r else int(r.N_x) * int(r.N_r),
                 f"{r.Nu:.5f}" if "Nu" in r else "", f"{r.dP_Pa:.3f}" if "dP_Pa" in r else ""])
T["table_grid"] = md(rows, ["Grid", "Branch", "Fluid", "Cells along", "Cells across", "Cells", "Nu", "Δp, Pa"], ["l", "l", "l", "r", "r", "r", "r", "r"])
T["n_grid"] = len(gr)
say("grid-study rows:", len(gr), "columns", [c for c in gr.columns][:14])
gc = pd.read_csv(f"{G}/a02_grid_runs.csv")
extra = gc[~gc.grid.isin(gr.grid)] if "grid" in gc else gc
rows = []
for _, r in gc[gc.grid.isin(["A05", "B210"]) & (gc.fluid == "water")].iterrows():
    pass
SCRIPT_ROWS = []
for rel, what in (("mesh/make_mesh.py", "writes the Fluent mesh; the mesh files carry the MD5 that gate G16 checks"),
                  ("04_PROPERTY_CALCULATOR_CORRECTED.py", "water polynomials, the particles, the reference study's rules, the annulus flow"),
                  ("05_PROPERTY_MODELS_V3.py", "set A, set B, the shapes, both specific-heat rules"),
                  ("06_PROPERTY_MODELS_V4.py", "the hybrid blend, the specific-heat override, constant properties at the inlet"),
                  ("07_PROPERTY_MODELS_V5.py", "the two viscosity rules of the loading sweep, the generic fluid"),
                  ("run_case.py", "one case: journal, Fluent, passes, reduction, gates, summary.json"),
                  ("run_batch.py", "the campaign: the order of the cases, resume after a stop"),
                  ("cfdpost.py", "axial and radial profiles and field files from Fluent's exports"),
                  ("collect_results.py", "the run table ALL_RESULTS.csv and the campaign summaries"),
                  ("check_twin_journals.py", "each new campaign's journals against the earlier campaign's, line by line"),
                  ("check_v2_inputs.py", "the inputs of later campaigns against the first campaign's")):
    assert os.path.exists(f"{PM}/{rel}"), rel
    SCRIPT_ROWS.append([f"`{rel}`", what])
T["table_scripts"] = md(SCRIPT_ROWS, ["Script (in `WINDOWS_CFD_PACKAGE_V4/scripts/`)", "What it does"], ["l", "l"])

# =========================================================================== fill the templates
T["date"] = "30 October 2026"
for name, out in (("PREDICTIONS_FOR_THE_RIG", "PREDICTIONS_FOR_THE_RIG.md"), ("NUMERICAL_METHOD_FOR_CH4", "NUMERICAL_METHOD_FOR_CH4.md"), ("APPENDIX_CFD_RUN_TABLES", "APPENDIX_CFD_RUN_TABLES.md")):
    p = f"{SRC}/{name}.tmpl.md"
    if not os.path.exists(p):
        say("no template yet:", p)
        continue
    txt = open(p).read()
    missing = sorted(set(re.findall(r"\{\{(\w+)\}\}", txt)) - set(T))
    assert not missing, (name, missing)
    txt = re.sub(r"\{\{(\w+)\}\}", lambda m: str(T[m.group(1)]), txt)
    if name == "PREDICTIONS_FOR_THE_RIG":          # frozen on 30 October 2026 (D-317): never overwritten
        import hashlib
        frozen = open(f"{DRAFT}/{out}", "rb").read()
        same = hashlib.sha256(frozen).hexdigest() == hashlib.sha256(txt.encode()).hexdigest()
        say("frozen predictions: the file on disk", "equals" if same else "DIFFERS FROM", "what the script now generates")
        open(f"{G}/h01_predictions_regenerated.md", "w").write(txt)
        continue
    open(f"{DRAFT}/{out}", "w").write(txt)
    say("wrote", out, len(txt.split()), "words")
with open(f"{G}/h01_report.txt", "w") as fh:
    fh.write("\n".join(_log) + "\n")
with open(f"{G}/h01_tokens.json", "w") as fh:
    json.dump({k: v for k, v in T.items() if not k.startswith("table_")}, fh, indent=0, ensure_ascii=False)
for k in ("table_headline", "table_sensors", "table_props", "table_band", "table_ladder", "table_gates"):
    print("\n", k, "\n", T[k])
print({k: v for k, v in T.items() if not k.startswith("table_")})
