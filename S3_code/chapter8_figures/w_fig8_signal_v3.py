#!/usr/bin/env python3
"""VERSION 3 COPY (24 Nov 2026) of w_fig8_signal.py: the bands drawn are Chapter 4's (Section 4.10, ruling D-418),
read from analysis/generated/v3_band_per_flow_ch4.csv and chapter/num/s8_13.tex (written by
analysis/scripts/v3_band_macros.py); panel (b) adds the two bands of TiO2 at 2 % and the Set A estimate.
CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 6 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the Word page with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures."""
"""Figure and numbers of Section 8.9, "Predictions for the experiment" (section writer W5, 11 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_signal.py            (numbers and the figure)
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_signal.py --numbers  (numbers only)

Reads:  analysis/generated/a09_water.csv, a09_band.csv, a09_band_avg.csv, a09_signal_to_band.csv, a09_sensors.csv,
        a09_report.txt (one line, asserted), a07_equal_flow_all.csv, a06_bases.csv
Writes: chapter/figs/out/fig8_signal.pdf, chapter/num/s8_09.tex, chapter/ledger/s8_09.csv   (number prefix rg)

No experimental value appears: the rig has not run. Every number is a prediction of the model or an input of the
uncertainty analysis as analysis/A09_predictions_for_the_rig.md uses it. Values that exist only in prose or as a
constant of the analysis script are entered with the word "typed" at the start of their source.
A worked calculation prints rounded inputs; near() asserts that a reader who repeats the arithmetic with the
printed inputs obtains the printed result.
"""
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403

N = Numbers("rg")
RES = (400, 800, 1200, 1600, 2000)
FL = dict(zip(RES, "ABCDE"))


def near(printed, repeated, units=1.0):
    """the arithmetic repeated with the printed inputs lands within `units` of the last printed digit"""
    s = str(printed).replace(r"\ensuremath{-}", "-").replace("+", "")
    nd = len(s.split(".")[1]) if "." in s else 0
    assert abs(float(s) - repeated) <= units * 10 ** (-nd) + 1e-12, (printed, repeated)


def val(name):
    return float(N.items[name][0].replace(r"\ensuremath{-}", "-").replace("+", ""))


W = pd.read_csv(f"{G}/a09_water.csv").set_index("Re")
BD = pd.read_csv(f"{G}/a09_band.csv")
AV = pd.read_csv(f"{G}/a09_band_avg.csv")
SG = pd.read_csv(f"{G}/a09_signal_to_band.csv").set_index(["fluid", "props"])
SE = pd.read_csv(f"{G}/a09_sensors.csv")
AL = pd.read_csv(f"{G}/a07_equal_flow_all.csv")
BS = pd.read_csv(f"{G}/a06_bases.csv")

# =========================================================================== 1. water on the first day
ROWS = (("Flow", "cold_L_min", 3), ("Mass", "cold_g_s", 2), ("Tout", "T_out_C", 2), ("Rise", "dT_c", 2),
        ("Thot", "T_hw_out_C", 2), ("Drop", "dT_h", 2), ("Tc", "T_od_090_C", 2), ("Q", "Q_W", 1), ("Htc", "h_tc", 1),
        ("Nutc", "Nu_tc", 2), ("H", "h_area", 1), ("Nu", "Nu_area", 2), ("Dp", "dP_Pa", 1))
for tag, col, nd in ROWS:
    for re_ in RES:
        N.put(f"rgW{tag}{FL[re_]}", f"{W.loc[re_, col]:.{nd}f}", f"a09_water.csv, Re {re_}, column {col}")
assert [N.items[f"rgWTout{c}"][0] for c in "AE"] == ["34.64", "25.07"]
assert [N.items[f"rgWTc{c}"][0] for c in "AE"] == ["39.16", "32.15"]
assert [f"{W.Q_W[r]:.0f}" for r in (400, 2000)] == ["193", "260"]
N.put("rgWloss", f"{W.Q_loss_W.mean():.1f}", "a09_water.csv, column Q_loss_W (the same at the five flows to 0.1 W)")
assert W.Q_loss_W.max() - W.Q_loss_W.min() < 0.01
N.put("rgWhotFlow", f"{W.hot_L_min.min():.2f} to {W.hot_L_min.max():.2f}", "a09_water.csv, column hot_L_min, five flows")
N.put("rgToutHi", f"{W.T_out_C[400]:.1f}", "a09_water.csv, Re 400, column T_out_C")
N.put("rgToutLo", f"{W.T_out_C[2000]:.1f}", "a09_water.csv, Re 2000, column T_out_C")
N.put("rgQlo", f"{W.Q_W[400]:.0f}", "a09_water.csv, Re 400, column Q_W")
N.put("rgQhi", f"{W.Q_W[2000]:.0f}", "a09_water.csv, Re 2000, column Q_W")
N.put("rgTcHi", f"{W.T_od_090_C[400]:.0f}", "a09_water.csv, Re 400, column T_od_090_C")
N.put("rgTcLo", f"{W.T_od_090_C[2000]:.0f}", "a09_water.csv, Re 2000, column T_od_090_C")
N.put("rgDropLo", f"{W.dT_h.min():.1f}", "a09_water.csv, smallest dT_h")
N.put("rgDropHi", f"{W.dT_h.max():.1f}", "a09_water.csv, largest dT_h")
# how far h from the single thermocouple lies below the area-mean h: the definition of Section 8.3 (waTcLo, waTcHi in
# fig8_water.py) and of A03, Table of the one-point reading (-3.3 % at Re 400), so that the two sections print one value
absd = 100 * (1 - W.h_tc / W.h_area)
N.put("rgAbsLo", f"{absd.min():.1f}", "a09_water.csv: 100 x (1 - h_tc/h_area), smallest of five flows (Re 2000), as waTcLo of Section 8.3")
N.put("rgAbsHi", f"{absd.max():.1f}", "a09_water.csv: 100 x (1 - h_tc/h_area), largest of five flows (Re 400), as waTcHi of Section 8.3")
assert (N.items["rgAbsLo"][0], N.items["rgAbsHi"][0]) == ("1.0", "3.3") and absd.idxmax() == 400 and absd.idxmin() == 2000
# the estimate of an annulus that mixes itself (one-dimensional model, not a solved case)
N.put("rgEstTcLo", f"{W.est_T_od_C.min():.0f}", "a09_water.csv, column est_T_od_C, smallest (an estimate)")
N.put("rgEstTcHi", f"{W.est_T_od_C.max():.0f}", "a09_water.csv, column est_T_od_C, largest (an estimate)")
gapk = W.est_T_od_C - W.T_od_090_C
N.put("rgEstGapLo", f"{gapk.min():.0f}", "a09_water.csv, est_T_od_C minus T_od_090_C, smallest")
N.put("rgEstGapHi", f"{gapk.max():.0f}", "a09_water.csv, est_T_od_C minus T_od_090_C, largest")
N.put("rgEstQLo", f"{W.est_Q_ratio.min():.1f}", "a09_water.csv, column est_Q_ratio, smallest (an estimate)")
N.put("rgEstQHi", f"{W.est_Q_ratio.max():.1f}", "a09_water.csv, column est_Q_ratio, largest (an estimate)")
assert [N.items[k][0] for k in ("rgEstTcLo", "rgEstTcHi", "rgEstGapLo", "rgEstGapHi", "rgEstQLo", "rgEstQHi")] == \
    ["46", "50", "11", "14", "1.5", "2.1"]
N.put("rgEstNu", f"{100 * (1 - W.est_Nu_rig_ratio.mean()):.0f}", "a09_water.csv, 1 minus the mean of est_Nu_rig_ratio, per cent")
assert N.items["rgEstNu"][0] == "13"

# --- worked calculation: the wall-thermocouple reading of the first water run, Re 800
D_I, D_O, LEN, K_CU = 0.014, 0.016, 1.8, 385.0          # the constants of a09_rig_predictions.py
w = W.loc[800]
r_wall = np.log(D_O / D_I) / (2 * np.pi * K_CU * LEN)
area = np.pi * D_I * LEN
t_in = 295.15 - 273.15
t_id = w.T_od_090_C - w.Q_W * r_wall
t_b = 0.5 * (t_in + w.T_out_C)
h_tc = w.Q_W / (area * (t_id - t_b))
assert abs(h_tc - w.h_tc) < 1e-6 and abs(t_in + w.dT_c - w.T_out_C) < 1e-9
k_b = w.h_area * D_I / w.Nu_area
assert abs(h_tc * D_I / k_b - w.Nu_tc) < 1e-9
srcw = "a09_water.csv, Re 800, column "
N.put("rgTcPos", "0.90", "typed: a09_rig_predictions.py, one_point(): the wall thermocouple at x = 0.90 m")
N.put("rgCkcu", f"{K_CU:.0f}", "typed: a09_rig_predictions.py, constant K_CU (copper), W/m K")
N.put("rgCrwall", r"%.3f\times10^{-5}" % (r_wall * 1e5), "ln(16/14) / (2 pi 385 x 1.8), K/W (R_WALL of a09_rig_predictions.py)")
N.put("rgCtod", f"{w.T_od_090_C:.3f}", srcw + "T_od_090_C")
N.put("rgCq", f"{w.Q_W:.2f}", srcw + "Q_W")
N.put("rgCdrop", f"{w.Q_W * r_wall:.3f}", "Q_W times the wall resistance above, K")
N.put("rgCtid", f"{t_id:.3f}", "T_od_090_C minus the drop across the copper")
N.put("rgCtin", f"{t_in:.2f}", "cold inlet of the rig's conditions, 295.15 K (a09_water.csv: T_out_C minus dT_c)")
N.put("rgCtout", f"{w.T_out_C:.3f}", srcw + "T_out_C")
N.put("rgCtb", f"{t_b:.3f}", "mean of the cold inlet and outlet above")
N.put("rgCdT", f"{t_id - t_b:.3f}", "inner-wall temperature at 0.90 m minus the bulk temperature above")
N.put("rgCarea", f"{area:.5f}", "pi x 0.014 x 1.8, m2")
N.put("rgChtc", f"{h_tc:.1f}", srcw + "h_tc")
N.put("rgCkb", f"{k_b:.4f}", srcw + "h_area x 0.014 / Nu_area (conductivity at the bulk temperature)")
N.put("rgCnutc", f"{w.Nu_tc:.2f}", srcw + "Nu_tc")
N.put("rgCharea", f"{w.h_area:.1f}", srcw + "h_area")
near(N.items["rgCdrop"][0], round(w.Q_W, 2) * round(r_wall * 1e5, 3) * 1e-5)
near(N.items["rgCtid"][0], round(w.T_od_090_C, 3) - round(w.Q_W * r_wall, 3))
near(N.items["rgCtb"][0], 0.5 * (t_in + round(w.T_out_C, 3)))
near(N.items["rgCdT"][0], round(t_id, 3) - round(t_b, 3))
near(N.items["rgChtc"][0], round(w.Q_W, 2) / (round(area, 5) * round(t_id - t_b, 3)))
near(N.items["rgCnutc"][0], round(h_tc, 1) * D_I / round(k_b, 4))

# =========================================================================== 2. the band
WIDE_C = ("no-gravity model", 0.15)
NARROW_C = ("self-mixing annulus (estimate)", 0.05)
BD["k"] = np.sqrt(BD.U_Nu ** 2 - BD.U_h ** 2)
assert [f"{x:.2f}" for x in BD[(BD.scenario == WIDE_C[0]) & (BD.s_K == WIDE_C[1])].sort_values("Re").k] == \
    ["1.00", "0.89", "0.83", "0.80", "0.78"]             # the conductivity term of the uncertainty analysis
assert BD.flow.nunique() == 1
N.put("rgBflow", f"{BD.flow.iloc[0]:.2f}", "a09_band.csv, column flow (input of the uncertainty analysis, ANALYSIS/02, Section 4.4)")
N.put("rgSwide", f"{WIDE_C[1]:.2f}", "a09_band.csv, column s_K, the larger assumed scatter")
N.put("rgSnarrow", f"{NARROW_C[1]:.2f}", "a09_band.csv, column s_K, the smaller assumed scatter")
N.put("rgT", "2", "typed: a09_rig_predictions.py, constant T95 (coverage factor of the 95 % band)")
N.put("rgNb", "3", "typed: a09_rig_predictions.py, constant N (blocks of nanofluid, and of water)")
parts = {}
for tag, (sc, s_) in (("W", WIDE_C), ("N", NARROW_C)):
    g = BD[(BD.scenario == sc) & (BD.s_K == s_)].set_index("Re").loc[list(RES)]
    for re_ in RES:
        r = g.loc[re_]
        src = f"a09_band.csv, {sc}, s {s_} K, Re {re_}, column "
        N.put(f"rgB{tag}Dtc{FL[re_]}", f"{r.dT_c:.2f}", src + "dT_c")
        N.put(f"rgB{tag}Dtw{FL[re_]}", f"{r.dT_w:.2f}", src + "dT_w")
        N.put(f"rgB{tag}Rand{FL[re_]}", f"{r['random']:.2f}", src + "random")
        N.put(f"rgB{tag}Bias{FL[re_]}", f"{r.bias:.2f}", src + "bias")
        N.put(f"rgB{tag}K{FL[re_]}", f"{r.k:.2f}", src + "U_Nu and U_h: sqrt(U_Nu^2 - U_h^2)")
        N.put(f"rgB{tag}Tot{FL[re_]}", f"{r.U_Nu:.2f}", src + "U_Nu")
        near(N.items[f"rgB{tag}Tot{FL[re_]}"][0],
             np.sqrt(round(r["random"], 2) ** 2 + round(r.flow, 2) ** 2 + round(r.bias, 2) ** 2 + round(r.k, 2) ** 2))
    ind = np.sqrt((g["random"] ** 2 + g.flow ** 2).sum()) / len(g)
    com = np.sqrt(g.bias ** 2 + g.k ** 2).mean()
    tot = np.sqrt(ind ** 2 + com ** 2)
    a = AV[(AV.scenario == sc) & (AV.s_K == s_)].iloc[0]
    assert abs(tot - a.U_Nu_avg) < 1e-9
    parts[tag] = (ind, com, tot, a)
    N.put(f"rgAvgInd{tag}", f"{ind:.3f}", f"a09_band.csv, {sc}, s {s_} K: sqrt(sum(random^2 + flow^2)) / 5")
    N.put(f"rgAvgCom{tag}", f"{com:.3f}", f"a09_band.csv, {sc}, s {s_} K: mean of sqrt(bias^2 + k^2)")
    N.put(f"rgAvg{tag}", f"{tot:.2f}", f"a09_band_avg.csv, {sc}, s {s_} K, column U_Nu_avg")
    N.put(f"rgAvgMeas{tag}", f"{a.U_h_avg:.2f}", f"a09_band_avg.csv, {sc}, s {s_} K, column U_h_avg")
    near(N.items[f"rgAvg{tag}"][0], np.sqrt(round(ind, 3) ** 2 + round(com, 3) ** 2))
    rs = np.sqrt(sum(val(f"rgB{tag}Rand{c}") ** 2 + val("rgBflow") ** 2 for c in "ABCDE")) / 5
    cm = np.mean([np.sqrt(val(f"rgB{tag}Bias{c}") ** 2 + val(f"rgB{tag}K{c}") ** 2) for c in "ABCDE"])
    near(N.items[f"rgAvgInd{tag}"][0], rs, 5)                 # from the two-decimal entries of the table
    near(N.items[f"rgAvgCom{tag}"][0], cm, 5)
band_lo, band_hi = AV.U_Nu_avg.min(), AV.U_Nu_avg.max()
assert abs(band_lo - parts["N"][2]) < 1e-9 and abs(band_hi - parts["W"][2]) < 1e-9
N.put("rgBandLo", f"{band_lo:.1f}", "a09_band_avg.csv, smallest U_Nu_avg (self-mixing annulus, s 0.05 K)")
N.put("rgBandHi", f"{band_hi:.1f}", "a09_band_avg.csv, largest U_Nu_avg (no-gravity model, s 0.15 K)")
assert (N.items["rgBandLo"][0], N.items["rgBandHi"][0]) == ("1.2", "2.9")      # the band the chapter states
assert (N.items["rgAvgN"][0], N.items["rgAvgW"][0]) == ("1.20", "2.90")
N.put("rgPerFlowLo", f"{BD.U_Nu.min():.2f}", "a09_band.csv, smallest U_Nu of the twenty rows")
N.put("rgPerFlowHi", f"{BD.U_Nu.max():.2f}", "a09_band.csv, largest U_Nu of the twenty rows")
assert (N.items["rgPerFlowLo"][0], N.items["rgPerFlowHi"][0]) == ("1.86", "8.56")
mid = AV[~((AV.scenario == WIDE_C[0]) & (AV.s_K == WIDE_C[1])) & ~((AV.scenario == NARROW_C[0]) & (AV.s_K == NARROW_C[1]))]
N.put("rgAvgMidLo", f"{mid.U_Nu_avg.min():.2f}", "a09_band_avg.csv, no-gravity model with s 0.05 K, column U_Nu_avg")
N.put("rgAvgMidHi", f"{mid.U_Nu_avg.max():.2f}", "a09_band_avg.csv, self-mixing annulus with s 0.15 K, column U_Nu_avg")
N.put("rgKlo", f"{BD.k.min():.2f}", "a09_band.csv, smallest conductivity term, sqrt(U_Nu^2 - U_h^2)")
N.put("rgKhi", f"{BD.k.max():.2f}", "a09_band.csv, largest conductivity term, sqrt(U_Nu^2 - U_h^2)")
# --- worked calculation: the band at the Re-1200 flow, widest case
r = BD[(BD.scenario == WIDE_C[0]) & (BD.s_K == WIDE_C[1]) & (BD.Re == 1200)].iloc[0]
root_n = np.sqrt(2 / 3)
inner = np.sqrt(1 / r.dT_c ** 2 + 0.75 / r.dT_w ** 2)
assert abs(100 * 2 * 0.15 * root_n * inner - r["random"]) < 1e-9
N.put("rgCdtc", f"{r.dT_c:.3f}", "a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column dT_c")
N.put("rgCdtw", f"{r.dT_w:.3f}", "a09_band.csv, no-gravity model, s 0.15 K, Re 1200, column dT_w")
N.put("rgCrootN", f"{root_n:.4f}", "sqrt(1/3 + 1/3)")
# the root is printed as the two differences above give it with their three printed decimals (0.2245; with all digits
# of a09_band.csv it is 0.22455), so that each printed step of the worked calculation repeats on a calculator
inner_p = np.sqrt(1 / round(r.dT_c, 3) ** 2 + 0.75 / round(r.dT_w, 3) ** 2)
N.put("rgCinner", f"{inner_p:.4f}", "sqrt(1/dT_c^2 + 0.75/dT_w^2) with the two differences above as printed (three decimals), 1/K")
assert abs(inner_p - inner) < 5e-5
assert f"{val('rgCrootN'):.4f}" == f"{np.sqrt(1 / 3 + 1 / 3):.4f}"
assert f"{np.sqrt(1 / val('rgCdtc') ** 2 + 0.75 / val('rgCdtw') ** 2):.4f}" == N.items["rgCinner"][0]
assert f"{100 * val('rgT') * val('rgSwide') * val('rgCrootN') * val('rgCinner'):.2f}" == N.items["rgBWRandC"][0] == f"{r['random']:.2f}"
N.put("rgTwoBlocks", f"{np.sqrt(1 / 2 + 1 / 2) / np.sqrt(1 / 3 + 1 / 3):.2f}", "sqrt(1/2 + 1/2) / sqrt(1/3 + 1/3): the random term with two blocks against three")

# =========================================================================== 3. the predicted changes and the band
FLU = (("TiSixA", "TiO2 0.6 %", "set A"), ("TiSixB", "TiO2 0.6 %", "set B"), ("HybA", "hybrid 0.6 %", "set A"),
       ("HybB", "hybrid 0.6 %", "set B"), ("AshSixA", "palm ash 0.6 %", "set A"), ("AshSixB", "palm ash 0.6 %", "set B"),
       ("TiThreeA", "TiO2 0.3 %", "set A"), ("TiThreeB", "TiO2 0.3 %", "set B"), ("AshThreeA", "palm ash 0.3 %", "set A"),
       ("AshThreeB", "palm ash 0.3 %", "set B"), ("TiOneD", "TiO2 1 %", "set B, dispersed"),
       ("TiOneC", "TiO2 1 %", "set B, clumped"), ("TiTwoD", "TiO2 2 %", "set B, dispersed"),
       ("TiTwoC", "TiO2 2 %", "set B, clumped"))
for tag, fl, pr in FLU:
    r = SG.loc[(fl, pr)]
    src = f"a09_signal_to_band.csv, {fl}, {pr}, column "
    N.put(f"rgDh{tag}", sg(r.dh), src + "dh (mean of five flows)")
    N.put(f"rgSn{tag}", f"{r.SN_h_wide:.1f} to {r.SN_h_narrow:.1f}", src + "SN_h_wide, SN_h_narrow")
    near(f"{r.SN_h_wide:.1f}", abs(round(r.dh, 2)) / 2.90)
    near(f"{r.SN_h_narrow:.1f}", abs(round(r.dh, 2)) / 1.20)
two = SG.loc[("TiO2 2 %", "set B, dispersed")]
N.put("rgSnTwoLo", f"{two.SN_h_wide:.1f}", "a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_h_wide")
N.put("rgSnTwoHi", f"{two.SN_h_narrow:.1f}", "a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_h_narrow")
assert (N.items["rgSnTwoLo"][0], N.items["rgSnTwoHi"][0]) == ("1.2", "3.0")
one = SG.loc[("TiO2 1 %", "set B, dispersed")]
N.put("rgSnOneLo", f"{one.SN_h_wide:.1f}", "a09_signal_to_band.csv, TiO2 1 %, set B dispersed, column SN_h_wide")
N.put("rgSnOneHi", f"{one.SN_h_narrow:.1f}", "a09_signal_to_band.csv, TiO2 1 %, set B dispersed, column SN_h_narrow")
assert (N.items["rgSnOneLo"][0], N.items["rgSnOneHi"][0]) == ("0.6", "1.5")
six = SG.loc[[("TiO2 0.6 %", "set A"), ("TiO2 0.6 %", "set B")]]
N.put("rgSnSixLo", f"{six.SN_h_wide.min():.1f}", "a09_signal_to_band.csv, TiO2 0.6 %, sets A and B, smallest SN_h_wide")
N.put("rgSnSixHi", f"{six.SN_h_narrow.max():.1f}", "a09_signal_to_band.csv, TiO2 0.6 %, sets A and B, largest SN_h_narrow")
assert (N.items["rgSnSixLo"][0], N.items["rgSnSixHi"][0]) == ("0.3", "0.9")
N.put("rgSnTwoA", f"{two.SN_h_wide:.2f}", "a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_h_wide (two decimals)")
N.put("rgDhTwoOne", sg(two.dh, 1), "a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column dh, one decimal")
N.put("rgDhTwoClumpedOne", sg(SG.loc[("TiO2 2 %", "set B, clumped"), "dh"], 1), "a09_signal_to_band.csv, TiO2 2 %, set B clumped, column dh, one decimal")
N.put("rgSnQTwoLo", f"{two.SN_Q_wide:.1f}", "a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_Q_wide")
N.put("rgSnQTwoHi", f"{two.SN_Q_narrow:.1f}", "a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column SN_Q_narrow")
m6 = SG[[f.endswith("0.6 %") for f in SG.index.get_level_values(0)]]
N.put("rgSixMax", sg(m6.dh.max()), "a09_signal_to_band.csv, largest dh of the six cases at 0.6 % (TiO2, set B)")
assert N.items["rgSixMax"][0] == "+1.08"
th = m6[[not f.startswith("palm") for f in m6.index.get_level_values(0)]]
pa = m6[[f.startswith("palm") for f in m6.index.get_level_values(0)]]
N.put("rgAgreeTiLo", sg(th.dh.min(), 1), "a09_signal_to_band.csv, TiO2 and hybrid at 0.6 %, smallest dh")
N.put("rgAgreeTiHi", sg(th.dh.max(), 1), "a09_signal_to_band.csv, TiO2 and hybrid at 0.6 %, largest dh")
N.put("rgAgreeAshLo", sg(pa.dh.min(), 1), "a09_signal_to_band.csv, palm ash at 0.6 %, smallest dh")
N.put("rgAgreeAshHi", sg(pa.dh.max(), 1), "a09_signal_to_band.csv, palm ash at 0.6 %, largest dh")
# the five flows behind one mean (worked calculation), TiO2 0.6 % under Set A
s6 = AL[(AL.fluid == "TiO2") & (AL.phi_pct == 0.6) & (AL.set == "A")].set_index("water_Re").dh
for re_ in RES:
    N.put(f"rgSixA{FL[re_]}", f"{s6[re_]:.2f}", f"a07_equal_flow_all.csv, TiO2 0.6 %, set A, Re-{re_} flow, column dh")
near(N.items["rgDhTiSixA"][0], np.mean([val(f"rgSixA{c}") for c in "ABCDE"]))
# loading at which the predicted change equals the band, as a09_rig_predictions.py computes it
slope = np.polyfit([0.6, 1, 2], [SG.loc[("TiO2 0.6 %", "set B"), "dh"], one.dh, two.dh], 1)[0]
N.put("rgSlope", f"{slope:.1f}", "a09_signal_to_band.csv, straight line through dh of TiO2 at 0.6, 1 and 2 % (set B, dispersed)")
N.put("rgLoadNarrow", f"{band_lo / slope:.2f}", "narrow band divided by the slope above")
N.put("rgLoadWide", f"{band_hi / slope:.2f}", "wide band divided by the slope above")
line = [l for l in open(f"{G}/a09_report.txt") if "loading for signal = band" in l][0]
assert f"{N.items['rgLoadNarrow'][0]} % (narrow) to {N.items['rgLoadWide'][0]} % (wide)" in line

# =========================================================================== 4. what the instruments would see
SE["grp"] = ["TiO2 2 %" if f.startswith("TiO2 2 %") else ("TiO2 1 %" if f.startswith("TiO2 1 %") else "0.6 %") for f in SE.fluid]
for grp, tag in (("0.6 %", "Six"), ("TiO2 1 %", "One"), ("TiO2 2 %", "Two")):
    g = SE[SE.grp == grp]
    for col, ctag in (("dT_out_mK", "Out"), ("dT_od_090_mK", "Tc"), ("dT_hw_out_mK", "Hot")):
        N.put(f"rgSh{ctag}{tag}", f"{sg(g[col].min(), 0)} to {sg(g[col].max(), 0)}", f"a09_sensors.csv, {grp}, column {col}, smallest and largest")
    N.put(f"rgOnePt{tag}", f"{g.one_point_minus_area.abs().max():.3f}", f"a09_sensors.csv, {grp}, largest |one_point_minus_area|")
assert N.items["rgShOutSix"][0] == r"\ensuremath{-}110 to +64" and N.items["rgShTcSix"][0] == r"\ensuremath{-}113 to +23"
assert N.items["rgShTcTwo"][0] == r"\ensuremath{-}220 to \ensuremath{-}186"
assert (N.items["rgOnePtSix"][0], N.items["rgOnePtTwo"][0]) == ("0.055", "0.093")
g6 = SE[SE.grp == "0.6 %"]
N.put("rgShMaxSix", f"{max(g6.dT_out_mK.abs().max(), g6.dT_od_090_mK.abs().max()) / 1000:.2f}", "a09_sensors.csv, 0.6 % fluids, largest |dT_out_mK| or |dT_od_090_mK|, in K")
g2 = SE[SE.grp == "TiO2 2 %"]
N.put("rgShTwoLo", f"{g2.dT_od_090_mK.abs().min() / 1000:.2f}", "a09_sensors.csv, TiO2 2 %, smallest |dT_od_090_mK|, in K")
N.put("rgShTwoHi", f"{g2.dT_od_090_mK.abs().max() / 1000:.2f}", "a09_sensors.csv, TiO2 2 %, largest |dT_od_090_mK|, in K")
SENS = (("TiSixA", "TiO2_0p6 A"), ("TiSixB", "TiO2_0p6 B"), ("HybA", "HYB_WA_TiO2 A"), ("HybB", "HYB_WA_TiO2 B"),
        ("AshSixA", "WA_0p6 A"), ("AshSixB", "WA_0p6 B"), ("TiOneD", "TiO2 1 % brinkman"), ("TiOneC", "TiO2 1 % kd_agg3"),
        ("TiTwoD", "TiO2 2 % brinkman"), ("TiTwoC", "TiO2 2 % kd_agg3"))
for tag, fl in SENS:
    g = SE[SE.fluid == fl]
    N.put(f"rgTcs{tag}", f"{sg(g.dT_od_090_mK.min(), 0)} to {sg(g.dT_od_090_mK.max(), 0)}", f"a09_sensors.csv, {fl}, column dT_od_090_mK, smallest and largest of the flows solved")
for tag, fl in (("Ti", "TiO2_0p6 A"), ("Ash", "WA_0p6 A"), ("Hyb", "HYB_WA_TiO2 A"), ("One", "TiO2 1 % brinkman"), ("Two", "TiO2 2 % brinkman")):
    N.put(f"rgMdot{tag}", f"{SE[SE.fluid == fl].mdot_ratio.mean():.3f}", f"a09_sensors.csv, {fl}, column mdot_ratio")
assert [N.items[f"rgMdot{t}"][0] for t in ("Ti", "Ash", "Hyb", "One", "Two")] == ["1.020", "1.007", "1.013", "1.033", "1.065"]
N.put("rgTcCal", "0.2", "typed: CONTEXT/TECHNICAL_BASELINE.md line 216, thermocouple bias after calibration, K (A09 line 184)")

# =========================================================================== 5. the inputs of the frozen prediction
ev = BS[BS.basis == "equal volumetric flow"]
mA, mB = ev[ev.set == "A"].mu_ratio, ev[ev.set == "B"].mu_ratio
assert f"{mA.min():.2f}" == f"{mA.max():.2f}" == "1.07"
N.put("rgMuA", f"{mA.mean():.2f}", "a06_bases.csv, equal volumetric flow, set A, column mu_ratio (three fluids, three flows)")
N.put("rgMuBlo", f"{mB.min():.2f}", "a06_bases.csv, equal volumetric flow, set B, smallest mu_ratio (TiO2)")
N.put("rgMuBhi", f"{mB.max():.2f}", "a06_bases.csv, equal volumetric flow, set B, largest mu_ratio (palm ash)")
N.put("rgPTiRho", "4250", "typed: A09_predictions_for_the_rig.md line 198, TiO2 particle density, kg/m3")
N.put("rgPTiK", "8.4", "typed: A09_predictions_for_the_rig.md line 198, TiO2 particle conductivity, W/m K")
N.put("rgPTiCp", "686", "typed: A09_predictions_for_the_rig.md line 198, TiO2 particle specific heat, J/kg K")
N.put("rgPAshRho", "2200", "typed: A09_predictions_for_the_rig.md line 199, palm-ash particle density (placeholder), kg/m3")
N.put("rgPAshK", "0.5", "typed: A09_predictions_for_the_rig.md line 199, palm-ash particle conductivity (placeholder), W/m K")
N.put("rgPAshCp", "795", "typed: A09_predictions_for_the_rig.md line 199, palm-ash particle specific heat (placeholder), J/kg K")
N.put("rgRotaLo", "0.25", "typed: A09_predictions_for_the_rig.md line 221, shift of the ratio with an unadjusted rotameter, lower value, point")
N.put("rgRotaHi", "0.5", "typed: A09_predictions_for_the_rig.md line 221, shift of the ratio with an unadjusted rotameter, upper value, point")

# =========================================================================== 6. further numbers of the text
sA = SG.loc[("TiO2 0.6 %", "set A")]
N.put("rgAbsTiSixA", f"{sA.dh:.2f}", "a09_signal_to_band.csv, TiO2 0.6 %, set A, column dh (without sign)")
N.put("rgSnSixAW", f"{sA.SN_h_wide:.1f}", "a09_signal_to_band.csv, TiO2 0.6 %, set A, column SN_h_wide")
N.put("rgSnSixAN", f"{sA.SN_h_narrow:.1f}", "a09_signal_to_band.csv, TiO2 0.6 %, set A, column SN_h_narrow")
N.put("rgAbsTiTwoD", f"{two.dh:.2f}", "a09_signal_to_band.csv, TiO2 2 %, set B dispersed, column dh (without sign)")
near(N.items["rgSnSixAW"][0], val("rgAbsTiSixA") / val("rgAvgW"))
near(N.items["rgSnSixAN"][0], val("rgAbsTiSixA") / val("rgAvgN"))
near(N.items["rgSnTwoLo"][0], val("rgAbsTiTwoD") / val("rgAvgW"))
near(N.items["rgSnTwoHi"][0], val("rgAbsTiTwoD") / val("rgAvgN"))
t_hot = (W.T_hw_out_C + W.dT_h)
t_cold = (W.T_out_C - W.dT_c)
assert abs(t_hot - 55).max() < 1e-6 and abs(t_cold - 22).max() < 1e-6
N.put("rgTinHot", f"{t_hot.mean():.0f}", "a09_water.csv, T_hw_out_C + dT_h: hot inlet of the rig's conditions, deg C")
N.put("rgTinCold", f"{t_cold.mean():.0f}", "a09_water.csv, T_out_C - dT_c: cold inlet of the rig's conditions, deg C")
TS8 = pd.read_csv(f"{G}/a08_T_summary.csv").set_index(["phi_pct", "rule"])
q2 = TS8.loc[(2.0, "brinkman")]
# the change in duty as a share of the change in h, the way round in which Section 8.7 states it (0.20 to 0.53 at 0.6 %)
T8 = pd.read_csv(f"{G}/a08_T.csv")
t2 = T8[(T8.phi_pct == 2.0) & (T8.rule == "brinkman")]
qh2 = t2.dQ_eqV / t2.dh_eqV
assert len(t2) == 5 and abs(qh2.min() - 1 / q2.dh_over_dQ_max) < 1e-12 and abs(qh2.max() - 1 / q2.dh_over_dQ_min) < 1e-12
N.put("rgQhTwo", f"{qh2.min():.2f} to {qh2.max():.2f}", "a08_T.csv, TiO2 2 % brinkman (set B, dispersed), five flows at equal volumetric "
      "flow: dQ_eqV / dh_eqV, smallest and largest; the reciprocals of dh_over_dQ_max and dh_over_dQ_min of a08_T_summary.csv")
assert N.items["rgQhTwo"][0] == "0.22 to 0.26"

N.write("s8_09")
if "--numbers" in sys.argv:
    sys.exit(0)

# =========================================================================== Figure: signal against resolution
from matplotlib.lines import Line2D  # noqa: E402
import re as _re  # noqa: E402
_CH = "REPORT/CHAPTERS/CH08_CFD_RESULTS"
VT = {m.group(1): m.group(2) for m in (_re.match(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}", l)
                                        for l in open(f"{_CH}/chapter/num/s8_13.tex")) if m}
PF = pd.read_csv(f"{_CH}/analysis/generated/v3_band_per_flow_ch4.csv")
band_lo, band_hi = float(VT["vtPlanLo"]), float(VT["vtPlanHi"])          # comparison band at 0.6 %, Section 4.10
f_lo, f_hi = float(VT["vtFirstLo"]), float(VT["vtFirstHi"])              # smallest resolvable change
t_lo, t_hi = float(VT["vtCompTiLo"]), float(VT["vtCompTiHi"])            # comparison band, TiO2 2 %
NV = {m.group(1): m.group(2) for m in (_re.match(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}", l)
                                        for l in open(f"{_CH}/chapter/num/s8_12.tex")) if m}
ti2A = float(NV["nvTiAFm"].replace("+", ""))

GREY = "#4B5563"
# Word layout: (a) above (b), each across the text width
FHS = 76.0
def sbox(x0, y0, w, h):
    return [x0 / 145.0, y0 / FHS, w / 145.0, h / FHS]

# ---- (a) the band at each flow, and the predictions at 0.6 % (magnitudes, on a logarithmic axis)
fig = plt.figure(figsize=(WIDE, FHS * MM))   # Version 3: panel (b) only; the per-flow band is Chapter 4's
if False:  # Version 3: panel (a), the band at one flow, left out (Chapter 4, Section 4.10, owns it)
    ax = fig.add_axes(sbox(15, 73, 128, 47))
    gw = PF[(PF.scenario == "no-gravity") & (PF.s_K == 0.15)].sort_values("Re")
    gn = PF[(PF.scenario == "self-mixing") & (PF.s_K == 0.05)].sort_values("Re")
    assert f"{gn.U.min():.1f}" == VT["vtSingleSixLo"] and f"{gw.U.max():.1f}" == VT["vtSingleSixHi"]
    ax.fill_between(gw.Re, gn.U.values, gw.U.values, color="#E2E5EA", lw=0, zorder=0)
    ax.plot(gw.Re, gw.U, color=MUTE, lw=0.8, zorder=1)
    ax.plot(gn.Re, gn.U, color=MUTE, lw=0.8, zorder=1)
    for v in (band_lo, band_hi):
        ax.plot([400, 2000], [v, v], color=INK, lw=0.7, ls=(0, (3, 2)), zorder=2)
    ax.text(1990, band_hi * 1.04, r"mean of five flows, widest case: %.1f\,\%%" % band_hi, ha="right", va="bottom", fontsize=9)
    ax.text(1990, band_lo * 1.04, r"mean of five flows, narrowest case: %.1f\,\%%" % band_lo, ha="right", va="bottom", fontsize=9)
    ax.text(1990, 14.0, "comparison band at one flow, between\nthe narrowest and the widest case", ha="right", va="center", fontsize=9,
            color=MUTE, linespacing=1.2)
    SOLVED = (400, 1200, 2000)
    # Set B is an outlined line with a white core, so that the sets differ in grey; the line style keeps naming the
    # fluid, as the caption says (TiO2 solid, palm ash dashed)
    import matplotlib.patheffects as pe  # noqa: E402
    CASE_B = dict(color="white", path_effects=[pe.Stroke(linewidth=1.5, foreground=SETB), pe.Normal()])
    for name, ls_ in (("TiO2", "-"), ("palm ash", (0, (4, 2)))):
        for st, col, mk, ms in (("A", SETA, "o", 3.9), ("B", SETB, "D", 3.5)):
            d = AL[(AL.fluid == name) & (AL.phi_pct == 0.6) & (AL.set == st)].sort_values("water_Re")
            assert list(d[d.cell == "solved"].water_Re) == list(SOLVED)
            ax.plot(d.water_Re, d.dh.abs(), ls=ls_, zorder=3, **(dict(color=col, lw=1.0) if st == "A" else dict(lw=0.5, **CASE_B)))
            for _, r_ in d.iterrows():
                ax.plot([r_.water_Re], [abs(r_.dh)], ls="none", marker=mk, ms=ms, mfc=col if r_.cell == "solved" else "white",
                        mec="white" if r_.cell == "solved" else col, mew=0.5 if r_.cell == "solved" else 0.9, zorder=4)
    gl = lambda nm, st: abs(AL[(AL.fluid == nm) & (AL.phi_pct == 0.6) & (AL.set == st) & (AL.water_Re == 2000)].dh.iloc[0])
    ax.text(2075, np.sqrt(gl("TiO2", "A") * gl("TiO2", "B")), r"TiO$_2$", ha="left", va="center", fontsize=9)
    ax.text(2075, gl("palm ash", "A"), "palm ash", ha="left", va="center", fontsize=9)
    ax.text(2075, gl("palm ash", "B"), "palm ash,\na decrease", ha="left", va="center", fontsize=9, linespacing=1.1)
    ax.set_yscale("log")
    ax.set_xlim(290, 2420)
    ax.set_ylim(0.13, 30)
    ax.set_xticks(RES)
    ax.set_xticklabels([f"Re-{r}" for r in RES])
    ax.set_yticks([0.2, 0.5, 1, 2, 5, 10])
    ax.set_yticklabels(["0.2", "0.5", "1", "2", "5", "10"])
    ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xlabel("volumetric flow, named by the Reynolds number of water at that flow")
    ax.set_ylabel("size of the predicted change\n" + r"in $h$, or band, \%", linespacing=1.15)
    hgrid(ax)
    h_ = [Line2D([0], [0], color=SETA, lw=1.0, marker="o", ms=3.9, mec="white", mew=0.5),
          (Line2D([0], [0], lw=0.5, **CASE_B), Line2D([0], [0], ls="none", marker="D", ms=3.5, mfc=SETB, mec="white", mew=0.5)),
          Line2D([0], [0], ls="none", marker="o", ms=3.9, mfc="white", mec=INK, mew=0.9)]
    ax.legend(h_, ["Set A, 0.6\\,\\%", "Set B, 0.6\\,\\%", "interpolated between solved flows"], loc="upper left",
              bbox_to_anchor=(0.015, 0.99), handlelength=2.2, borderaxespad=0, labelspacing=0.32)
    panel(ax, "a", x=-0.085, y=1.0)

# ---- (b) the predicted change against the loading, on the band averaged over five flows
import matplotlib.patheffects as pe  # noqa: E402
CASE_B = dict(color="white", path_effects=[pe.Stroke(linewidth=1.5, foreground=SETB), pe.Normal()])
ax = fig.add_axes(sbox(15, 11, 128, 58))
# Draft 2 (25 Nov 2026): only the smallest resolvable change (Section 4.7) is drawn; the comparison bands left.
ax.fill_between([-0.05, 2.55], f_lo, f_hi, color=WASH, lw=0, zorder=0)
for v in (f_lo, f_hi):
    ax.plot([-0.05, 2.55], [v, v], color=INK, lw=0.7, ls=(0, (3, 2)), zorder=1)
ax.plot([2], [ti2A], ls="none", marker="^", ms=4.6, mfc="white", mec=SETA, mew=0.9, zorder=6)
ax.axhline(0, color=INK, lw=0.6, zorder=1)
gdh = lambda fl, pr: SG.loc[(fl, pr), "dh"]
xb = [0, 0.3, 0.6, 1, 2]
yb = [0, gdh("TiO2 0.3 %", "set B"), gdh("TiO2 0.6 %", "set B"), gdh("TiO2 1 %", "set B, dispersed"), gdh("TiO2 2 %", "set B, dispersed")]
ax.plot(xb, yb, lw=0.55, zorder=3, **{**CASE_B, "path_effects": [pe.Stroke(linewidth=1.65, foreground=SETB), pe.Normal()]})
ax.plot(xb[2:], yb[2:], ls="none", marker="D", ms=3.7, mfc=SETB, mec="white", mew=0.5, zorder=5)
ax.plot([0.3], [yb[1]], ls="none", marker="D", ms=3.5, mfc="white", mec=SETB, mew=0.9, zorder=5)
xa = [0, 0.3, 0.6]
ya = [0, gdh("TiO2 0.3 %", "set A"), gdh("TiO2 0.6 %", "set A")]
ax.plot(xa, ya, color=SETA, lw=1.1, zorder=3)
ax.plot([0.6], [ya[2]], ls="none", marker="o", ms=4.0, mfc=SETA, mec="white", mew=0.5, zorder=6)
ax.plot([0.3], [ya[1]], ls="none", marker="o", ms=3.7, mfc="white", mec=SETA, mew=0.9, zorder=6)
yc = [gdh("TiO2 1 %", "set B, clumped"), gdh("TiO2 2 %", "set B, clumped")]
ax.plot([1, 2], yc, ls="none", marker="s", ms=3.5, mfc=GREY, mec="white", mew=0.5, zorder=4)
for nm, dx in (("palm ash 0.6 %", -0.085), ("hybrid 0.6 %", 0.085)):
    for st, col, mk, ms in (("set A", SETA, "o", 4.0), ("set B", SETB, "D", 3.7)):
        ax.plot([0.6 + dx], [gdh(nm, st)], ls="none", marker=mk, ms=ms, mfc=col, mec="white", mew=0.5, zorder=6)
ax.text(0.6 - 0.085, gdh("palm ash 0.6 %", "set B") - 0.17, "palm ash", ha="center", va="top", fontsize=9)
ax.text(0.6 + 0.12, gdh("hybrid 0.6 %", "set B"), "hybrid", ha="left", va="center", fontsize=9)
ax.annotate(r"TiO$_2$", xy=(0.6, yb[2] + 0.08), xytext=(0.47, 1.62), ha="center", va="bottom", fontsize=9,
            arrowprops=dict(arrowstyle="-", lw=0.4, color=INK, shrinkA=1, shrinkB=2))
ax.text(2.50, 5.05, r"TiO$_2$ 2\,\%%: %s\,\%% (Set B), %s\,\%% (Set A, estimated)" % (sg(yb[4]), NV["nvTiAFm"]), ha="right", va="top", fontsize=9, color=INK)
ax.set_xlim(-0.05, 2.55)
ax.set_ylim(-0.75, 5.25)
ax.set_xticks([0, 0.3, 0.6, 1, 2])
ax.set_xticklabels(["0", "0.3", "0.6", "1", "2"])
ax.set_yticks([0, 1, 2, 3, 4])
ax.set_xlabel(r"particle loading, vol\,\%")
ax.set_ylabel(r"predicted change in $h$, \%")
ax.text(2.50, f_lo + 0.08, "smallest change from water\na later campaign could\nresolve (Section 4.7)", ha="right", va="bottom", fontsize=8, color=MUTE, linespacing=1.1)
h_ = [Line2D([0], [0], color=SETA, lw=1.1, marker="o", ms=4.0, mec="white", mew=0.5),
      (Line2D([0], [0], lw=0.55, **{**CASE_B, "path_effects": [pe.Stroke(linewidth=1.65, foreground=SETB), pe.Normal()]}),
       Line2D([0], [0], ls="none", marker="D", ms=3.7, mfc=SETB, mec="white", mew=0.5)),
      Line2D([0], [0], ls="none", marker="s", ms=3.5, mfc=GREY, mec="white", mew=0.5),
      Line2D([0], [0], ls="none", marker="o", ms=3.7, mfc="white", mec=INK, mew=0.9),
      Line2D([0], [0], ls="none", marker="^", ms=4.6, mfc="white", mec=SETA, mew=0.9)]
ax.legend(h_, ["Set A", "Set B", "Set B, clumped viscosity", "interpolated", "Set A, estimated"], loc="upper left",
          bbox_to_anchor=(0.015, 0.99), handlelength=2.2, borderaxespad=0, labelspacing=0.32)

save(fig, "fig8_signal")
