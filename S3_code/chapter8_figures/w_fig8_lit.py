#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 6 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the Word page with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures."""
"""Figure and numbers of Section 8.10 (discussion against the literature, limits of the model). Writer W6, 11 Oct 2026.

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_lit.py
Reads (read-only):
    analysis/generated/   a06_bases.csv, a06_water_curve.csv, a07_duty.csv, a07_equal_flow_all.csv, a07_hybrid.csv,
                          a08_rule.csv, a08_T.csv, a08_T_summary.csv, a10_bounds.csv, a10_equal_lambda.csv,
                          a10_law_check.csv, a10_property_rules.csv, a10_published_fluids.csv,
                          a10_published_fluids_by_flow.csv, a10_tavousi.csv, a11_buoyancy.csv, a11_particles.csv,
                          a11_report.txt
    analysis/lit_extracts/  a10_published_properties.csv, a10_published_gains.csv   (typed from the held PDFs, with pages)
Writes:
    chapter/figs/out/fig8_lit.pdf (and a preview), chapter/num/s8_10.tex, chapter/ledger/s8_10.csv

The script repeats the reduced law of analysis/scripts/a10_comparison.py (function predict) for ONE published fluid,
so that the worked calculation can show every factor, and asserts that it returns the values of the analysis output.
Nothing here is a further CFD result.
"""
import re
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402

LIT = f"{A}/lit_extracts"
N = Numbers("li")
RES = [400, 800, 1200, 1600, 2000]


def near(x, y, tol):
    return abs(x - y) <= tol


def tex(s):
    """a text cell of the published-value tables as LaTeX"""
    for a_, b_ in (("%", r"\,\%"), ("Al2O3", r"Al$_2$O$_3$"), ("TiO2", r"TiO$_2$"), ("SiO2", r"SiO$_2$"), ("ZrO2", r"ZrO$_2$")):
        s = s.replace(a_, b_)
    return re.sub(r"(\d) (mm|m)\b", r"\1\\,\2", s)


def sci(x, nd=1):
    """x as m x 10^e for math mode"""
    e = int(np.floor(np.log10(abs(x))))
    m = x / 10 ** e
    if f"{m:.{nd}f}" == "10." + "0" * nd:
        m, e = 1.0, e + 1
    return r"%s\times10^{%d}" % (f"{m:.{nd}f}", e)


# =========================================================================== the files
rule = pd.read_csv(f"{G}/a08_rule.csv").set_index("water_Re")
wc = pd.read_csv(f"{G}/a06_water_curve.csv").set_index("Re")
PF = pd.read_csv(f"{G}/a10_published_fluids.csv").set_index("key")
BF = pd.read_csv(f"{G}/a10_published_fluids_by_flow.csv").set_index(["key", "water_Re"])
EL = pd.read_csv(f"{G}/a10_equal_lambda.csv")
TV = pd.read_csv(f"{G}/a10_tavousi.csv")
LC = pd.read_csv(f"{G}/a10_law_check.csv")
BD = pd.read_csv(f"{G}/a10_bounds.csv")
PR = pd.read_csv(f"{G}/a10_property_rules.csv")
B6 = pd.read_csv(f"{G}/a06_bases.csv")
D7 = pd.read_csv(f"{G}/a07_duty.csv")
H7 = pd.read_csv(f"{G}/a07_hybrid.csv")
T8 = pd.read_csv(f"{G}/a08_T.csv")
TS = pd.read_csv(f"{G}/a08_T_summary.csv").set_index(["phi_pct", "rule"])
PT = pd.read_csv(f"{G}/a11_particles.csv").set_index(["particle", "Re"])
BU = pd.read_csv(f"{G}/a11_buoyancy.csv").set_index("Re")
A11 = open(f"{G}/a11_report.txt").read()
PP = pd.read_csv(f"{LIT}/a10_published_properties.csv").set_index("key")
PG = pd.read_csv(f"{LIT}/a10_published_gains.csv").set_index("key")

SRC_F = "a10_published_fluids.csv"
SRC_BF = "a10_published_fluids_by_flow.csv"
SRC_PP = "lit_extracts/a10_published_properties.csv"
SRC_PG = "lit_extracts/a10_published_gains.csv"

# =========================================================================== the exponents the runs measured
ln_m, ln_h, ln_W = np.log(wc.mdot.values), np.log(wc.h.values), np.log(wc.W.values)
h_of_m = PchipInterpolator(ln_m, ln_h)
b_at = dict(zip(RES, h_of_m.derivative()(ln_m)))          # d ln h / d ln flow on water's own curve
EXPO = {Re: dict(a=rule.a[Re], b=b_at[Re], c=rule.c_mu15[Re], d=rule.d_mu15[Re], beta=rule.beta_used[Re],
                 m=rule.m_mu15[Re]) for Re in RES}
assert near(EXPO[400]["m"], 6.93, 0.005) and near(EXPO[2000]["m"], 5.07, 0.005)        # A08, PROJECT_FACTS
assert near(EXPO[400]["a"], 0.848, 0.0005) and near(EXPO[2000]["a"], 0.727, 0.0005)    # Table A10-1
N.put("liMlo", f"{EXPO[2000]['m']:.2f}", "a08_rule.csv, water_Re 2000, column m_mu15")
N.put("liMhi", f"{EXPO[400]['m']:.2f}", "a08_rule.csv, water_Re 400, column m_mu15")
N.put("liAlo", f"{EXPO[2000]['a']:.2f}", "a08_rule.csv, water_Re 2000, column a")
N.put("liAhi", f"{EXPO[400]['a']:.2f}", "a08_rule.csv, water_Re 400, column a")
N.put("liClo", fx(rule.c_mu15[400], 3), "a08_rule.csv, water_Re 400, column c_mu15")
N.put("liChi", fx(rule.c_mu15[2000], 3), "a08_rule.csv, water_Re 2000, column c_mu15")

# =========================================================================== the law against solved runs
g = {b_: x for b_, x in LC.groupby("basis")}
rms = lambda x: float(np.sqrt((x ** 2).mean()))
eq = g["equal flow"]
assert len(eq) == 68 and near(eq.diff_pts.min(), -2.02, 0.005) and near(rms(eq.diff_pts), 0.58, 0.005)
N.put("liLawRunsV", len(eq), "a10_law_check.csv, basis 'equal flow', number of rows")
N.put("liLawVlo", fx(eq.diff_pts.min(), 2), "a10_law_check.csv, basis 'equal flow', min of diff_pts")
N.put("liLawVhi", sg(eq.diff_pts.max(), 2), "a10_law_check.csv, basis 'equal flow', max of diff_pts")
ew = g["equal power"]
assert len(ew) == 49 and near(rms(ew.diff_pts), 0.17, 0.005)
sr = g["same Re, other conditions"]
assert len(sr) == 30 and near(sr.diff_pts.min(), -1.30, 0.005)
N.put("liLawRunsR", len(sr), "a10_law_check.csv, basis 'same Re, other conditions', number of rows: the nanofluid runs of the "
      "reproduction (blocks S1 and S2) whose flow at the same Re lies inside water's solved range of flows (a10_comparison.py, "
      "lines 125 to 135, flag sameRe_in)")
# those 30 are the part of the 50 nanofluid runs of Section 8.4 (five fluids, five Re, two blocks) for which the law has a
# value: a fluid at water's Re runs at mu_r/rho_r times water's flow, and beyond water's Re-2000 flow nothing is solved
n_ref = 2 * len(pd.read_csv(f"{G}/a05_channels.csv", usecols=["Re", "fluid"]))
assert n_ref == len(EL) == 50 and sr["set"].str.contains(" S1 ").sum() == sr["set"].str.contains(" S2 ").sum() == 15
assert sr.groupby("water_Re").size().to_dict() == {400: 10, 800: 10, 1200: 8, 1600: 2}
N.put("liLawRunsAll", n_ref, "a05_channels.csv, 25 rows (five fluids at five Re), in each of the two blocks S1 and S2 "
      "(a10_comparison.py, lines 126 to 135); equals the number of rows of a10_equal_lambda.csv")
N.put("liLawRlo", fx(sr.diff_pts.min(), 2), "a10_law_check.csv, basis 'same Re, other conditions', min of diff_pts")
N.put("liLawRhi", fx(sr.diff_pts.max(), 2), "a10_law_check.csv, basis 'same Re, other conditions', max of diff_pts")
low = LC[LC.solved.abs() < 12]
assert len(low) == 114
worst = LC.loc[LC.diff_pts.abs().idxmax()]
assert "15 % kd_agg3" in worst["set"]

# =========================================================================== one published fluid through the law
KEY, RE = "liu_al_5", 800
p = PP.loc[KEY]
assert "1 + 4.5503 phi" in PP.loc["liu_al_1", "how"] and "1 + 2.5 phi + 6.2 phi^2" in PP.loc["liu_al_1", "how"]
assert "3970 kg/m3 and 765 J/kg K" in PP.loc["liu_al_1", "how"]
phi = p.phi_pct / 100
RHO_P, CP_P = 3970.0, 765.0        # alumina, Mikkola et al. (2018) Table 1, as written in the 'how' column of liu_al_1
RHO_W, CP_W = 997.0, 4179.0        # water, as used by a10_comparison.py line 152 (Tavousi 2024, Table 3.2)
assert "997 kg/m3, 4179 J/kg K" in PP.loc["tav_cuo_5", "how"]
k_r = 1 + 4.5503 * phi
mu_r = 1 + 2.5 * phi + 6.2 * phi ** 2
rho_r = 1 + phi * (RHO_P / RHO_W - 1)
rc_r = (1 - phi) + phi * RHO_P * CP_P / (RHO_W * CP_W)
f_ = PF.loc[KEY]
assert near(k_r, f_.k_r, 1e-9) and near(mu_r, f_.mu_r, 1e-9) and near(rho_r, f_.rho_r, 1e-9) and near(rc_r, f_.rhocp_r, 1e-9)
e = EXPO[RE]
i = RES.index(RE)
fk, frc, fmu = k_r ** e["a"], rc_r ** e["b"], mu_r ** e["c"]
eqV = fk * frc * fmu
assert near(100 * (eqV - 1), BF.loc[(KEY, RE), "dh_equal_flow"], 1e-7)
keff = k_r * rc_r ** (e["b"] / e["a"])
mube = keff ** e["m"]
flow_r = mu_r / rho_r
lf2 = ln_m[i] + np.log(flow_r)
hw_r = float(np.exp(h_of_m(lf2) - ln_h[i]))
ex2 = {n_: float(np.interp(lf2, ln_m, [EXPO[R_][n_] for R_ in RES])) for n_ in "abc"}
prop2 = k_r ** ex2["a"] * rc_r ** ex2["b"] * mu_r ** ex2["c"]
sameRe = hw_r * prop2
assert near(100 * (sameRe - 1), BF.loc[(KEY, RE), "dh_same_Re"], 1e-7)
W_r = mu_r ** e["d"]
water_gain = W_r ** e["beta"]
eqW = eqV / water_gain
assert near(100 * (eqW - 1), BF.loc[(KEY, RE), "dh_equal_power"], 1e-7)
assert near(100 * (sameRe - 1), 16.7, 0.05)                         # A10, Section 4.3
src_law = "a08_rule.csv, water_Re 800"
N.put("liLiuPhi", f"{p.phi_pct:.0f}", f"{SRC_PP}, liu_al_5, column phi_pct")
N.put("liLiuPhiFrac", f"{phi:.2f}", f"{SRC_PP}, liu_al_5, column phi_pct / 100")
N.put("liLiuOneMinus", f"{1 - phi:.2f}", f"{SRC_PP}, liu_al_5, 1 - phi_pct / 100")
N.put("liLiuKr", f"{k_r:.4f}", f"{SRC_F}, liu_al_5, column k_r (= 1 + 4.5503 phi, Liu and Yu 2011 Eq. 4)")
N.put("liLiuMur", f"{mu_r:.4f}", f"{SRC_F}, liu_al_5, column mu_r (= 1 + 2.5 phi + 6.2 phi^2, Liu and Yu 2011 Eq. 3)")
N.put("liRhoP", f"{RHO_P:.0f}", f"{SRC_PP}, liu_al_1, column how: alumina 3970 kg/m3 (Mikkola et al. 2018, Table 1); typed, asserted against the text")
N.put("liCpP", f"{CP_P:.0f}", f"{SRC_PP}, liu_al_1, column how: alumina 765 J/kg K (Mikkola et al. 2018, Table 1); typed, asserted against the text")
N.put("liRhoW", f"{RHO_W:.0f}", f"{SRC_PP}, tav_cuo_5, column how: water 997 kg/m3 (Tavousi 2024, Table 3.2), as a10_comparison.py line 152; typed, asserted against the text")
N.put("liCpW", f"{CP_W:.0f}", f"{SRC_PP}, tav_cuo_5, column how: water 4179 J/kg K (Tavousi 2024, Table 3.2), as a10_comparison.py line 152; typed, asserted against the text")
N.put("liLiuRhor", f"{rho_r:.4f}", f"{SRC_F}, liu_al_5, column rho_r")
N.put("liLiuRcr", f"{rc_r:.4f}", f"{SRC_F}, liu_al_5, column rhocp_r")
N.put("liEa", f"{e['a']:.3f}", f"{src_law}, column a")
N.put("liEb", f"{e['b']:.3f}", "a06_water_curve.csv, slope d ln h / d ln mdot of the monotone cubic through water's five flows, at Re 800 (as a10_comparison.py line 49)")
N.put("liEc", fx(e["c"], 4), f"{src_law}, column c_mu15")
N.put("liEd", f"{e['d']:.3f}", f"{src_law}, column d_mu15")
N.put("liEbeta", f"{e['beta']:.3f}", f"{src_law}, column beta_used")
N.put("liEm", f"{e['m']:.2f}", f"{src_law}, column m_mu15")
N.put("liEba", f"{e['b'] / e['a']:.3f}", "ratio of the two exponents above, b / a, at Re 800")
N.put("liLiuFk", f"{fk:.4f}", "this script: k_r^a for liu_al_5 at the Re-800 flow")
N.put("liLiuFrc", f"{frc:.4f}", "this script: (rho c_p)_r^b for liu_al_5 at the Re-800 flow")
N.put("liLiuFmu", f"{fmu:.4f}", "this script: mu_r^c for liu_al_5 at the Re-800 flow")
N.put("liLiuEqVratio", f"{eqV:.3f}", f"this script: product of the three factors; equals 1 + dh_equal_flow/100 of {SRC_BF}, liu_al_5, water_Re 800")
N.put("liLiuEqV", sg(100 * (eqV - 1), 1), f"{SRC_BF}, liu_al_5, water_Re 800, column dh_equal_flow")
N.put("liLiuKeff", f"{keff:.4f}", "this script: k_r (rho c_p)_r^(b/a) for liu_al_5 at the Re-800 flow (a10_comparison.py line 181)")
N.put("liLiuMuBe", f"{mube:.2f}", "this script: k_eff^m for liu_al_5 at the Re-800 flow (a10_comparison.py line 182)")
N.put("liLiuFlowR", f"{flow_r:.4f}", "this script: mu_r / rho_r for liu_al_5")
N.put("liLiuHwR", f"{hw_r:.4f}", "this script: water's h at that flow over water's h at the Re-800 flow, from the monotone cubic through a06_water_curve.csv (a10_comparison.py lines 70-76)")
N.put("liLiuPropTwo", f"{prop2:.4f}", "this script: k_r^a (rho c_p)_r^b mu_r^c with the exponents interpolated in ln(flow) to the fluid's flow (a10_comparison.py lines 89-92)")
src_two = ("this script: exponent %s interpolated in ln(flow) to the fluid's flow at the same Re, mu_r/rho_r times the Re-800 flow, "
           "between the Re-400 and Re-800 flows (%s; a10_comparison.py lines 89-92)")
assert ln_m[0] < lf2 < ln_m[1]
N.put("liEaTwo", f"{ex2['a']:.4f}", src_two % ("a", "a08_rule.csv, column a"))
N.put("liEbTwo", f"{ex2['b']:.4f}", src_two % ("b", "slope of a06_water_curve.csv"))
N.put("liEcTwo", fx(ex2["c"], 4), src_two % ("c", "a08_rule.csv, column c_mu15"))
# the printed property ratios and the printed exponents give the printed factor, and the printed factors the printed ratio
shown2 = round(k_r, 4) ** round(ex2["a"], 4) * round(rc_r, 4) ** round(ex2["b"], 4) * round(mu_r, 4) ** round(ex2["c"], 4)
assert f"{shown2:.4f}" == f"{prop2:.4f}" == "1.1699" and f"{round(hw_r, 4) * round(prop2, 4):.3f}" == f"{sameRe:.3f}"
N.put("liLiuSameReRatio", f"{sameRe:.3f}", f"this script: product of the two factors; equals 1 + dh_same_Re/100 of {SRC_BF}, liu_al_5, water_Re 800")
N.put("liLiuSameRe", sg(100 * (sameRe - 1), 1), f"{SRC_BF}, liu_al_5, water_Re 800, column dh_same_Re")
N.put("liLiuWr", f"{W_r:.4f}", "this script: mu_r^d, the pumping power of liu_al_5 over water's at the Re-800 flow")
N.put("liLiuWaterGain", f"{water_gain:.4f}", "this script: (mu_r^d)^beta, water's h at the fluid's pumping power over water's h at the Re-800 flow")
N.put("liLiuEqWratio", f"{eqW:.3f}", f"this script: equal-flow ratio over the factor above; equals 1 + dh_equal_power/100 of {SRC_BF}, liu_al_5, water_Re 800")
N.put("liLiuEqW", sg(100 * (eqW - 1), 1), f"{SRC_BF}, liu_al_5, water_Re 800, column dh_equal_power")
N.put("liLiuSameReLo", sg(f_.sameRe_min, 1), f"{SRC_F}, liu_al_5, column sameRe_min")
N.put("liLiuSameReHi", sg(f_.sameRe_max, 1), f"{SRC_F}, liu_al_5, column sameRe_max")
assert int(f_.sameRe_flows_in_range) == 5
# what Liu and Yu report
assert "Re 870" in PG.loc["liu_5_in", "regime"] and "1.09 mm" in PG.loc["liu_5_in", "geometry"]
N.put("liLiuRe", "870", f"{SRC_PG}, liu_5_in, column regime ('laminar Re 870')")
N.put("liLiuD", "1.09", f"{SRC_PG}, liu_5_in, column geometry ('heated steel tube 1.09 mm, 306 mm')")
N.put("liLiuIn", f"{PG.loc['liu_5_in', 'reported_high_pct']:.0f}", f"{SRC_PG}, liu_5_in, column reported_high_pct")
N.put("liLiuOut", f"{PG.loc['liu_5_out', 'reported_high_pct']:.0f}", f"{SRC_PG}, liu_5_out, column reported_high_pct (reported as 'under')")
assert PG.loc["liu_5_in", "stated_uncertainty"] == "h 2.2 to 9.6 %"
N.put("liLiuUncLo", "2.2", f"{SRC_PG}, liu_5_in, column stated_uncertainty ('h 2.2 to 9.6 %')")
N.put("liLiuUncHi", "9.6", f"{SRC_PG}, liu_5_in, column stated_uncertainty ('h 2.2 to 9.6 %')")


# =========================================================================== equal lambda (the reference study's parameter)
eli = EL[EL.in_range]
assert len(EL) == 50 and len(eli) == 32
assert near(eli.dev_pct.min(), -1.12, 0.005) and near(eli.dev_pct.max(), 1.47, 0.005)       # Table A10-5
N.put("liLamAll", len(EL), "a10_equal_lambda.csv, number of rows (nanofluid runs of the reproduction, both blocks)")
N.put("liLamRuns", len(eli), "a10_equal_lambda.csv, rows with in_range True")
N.put("liLamLo", fx(eli.dev_pct.min(), 2), "a10_equal_lambda.csv, in_range rows, min of dev_pct")
N.put("liLamHi", sg(eli.dev_pct.max(), 2), "a10_equal_lambda.csv, in_range rows, max of dev_pct")
N.put("liLamAbs", f"{eli.dev_pct.abs().max():.1f}", "a10_equal_lambda.csv, in_range rows, max of |dev_pct|")

# =========================================================================== Tavousi (2024): the comparison of Section 8.4
tv = TV[TV.Re == 1200].set_index("fluid")
assert near(tv.dNu_fitted_law["SiO2"], 19.1, 0.05) and near(tv.dNu_fitted_law["CuO"], 10.4, 0.05)
assert "Re 1200" in PG.loc["tav_sio2", "regime"]
N.put("liTavRe", "1200", f"{SRC_PG}, tav_sio2, column regime ('laminar Re 1200')")
N.put("liTavPhi", f"{float(PG.loc['tav_sio2', 'phi_pct']):.0f}", f"{SRC_PG}, tav_sio2, column phi_pct")
N.put("liTavSiPub", sg(PG.loc["tav_sio2", "reported_low_pct"], 1), f"{SRC_PG}, tav_sio2, column reported_low_pct")
N.put("liTavCuPub", sg(PG.loc["tav_cuo", "reported_low_pct"], 1), f"{SRC_PG}, tav_cuo, column reported_low_pct")
N.put("liTavSi", sg(tv.dNu_fitted_law["SiO2"], 1), "a10_tavousi.csv, SiO2, Re 1200, column dNu_fitted_law")
N.put("liTavCu", sg(tv.dNu_fitted_law["CuO"], 1), "a10_tavousi.csv, CuO, Re 1200, column dNu_fitted_law")
tgap = max(abs(tv.dNu_fitted_law[f_] - tv.printed_dNu[f_]) for f_ in ("SiO2", "CuO"))
assert near(tgap, 0.67, 0.005)                                                              # A10 section 1: "within 0.7 point"
N.put("liTavGap", f"{tgap:.1f}", "a10_tavousi.csv, Re 1200, max of |dNu_fitted_law - printed_dNu| over SiO2 and CuO")

# =========================================================================== Buschmann et al. (2018)
for k_, tag in (("bus_tio2_5", "BusTiFive"), ("bus_tio2_10", "BusTiTen"), ("bus_al_188", "BusAl")):
    N.put(f"li{tag}Pub", sg(PG.loc[k_, "reported_low_pct"], 2 if k_ == "bus_al_188" else 0),
          f"{SRC_PG}, {k_}, column reported_low_pct")
N.put("liBusAlPhi", f"{float(PG.loc['bus_al_188', 'phi_pct']):.2f}", f"{SRC_PG}, bus_al_188, column phi_pct")
N.put("liBusTiPhiA", f"{float(PG.loc['bus_tio2_5', 'phi_pct']):.0f}", f"{SRC_PG}, bus_tio2_5, column phi_pct")
N.put("liBusTiPhiB", f"{float(PG.loc['bus_tio2_10', 'phi_pct']):.0f}", f"{SRC_PG}, bus_tio2_10, column phi_pct")
assert PG.loc["bus_tio2_5", "stated_uncertainty"] == "Nu 5 to 8 %" and PG.loc["bus_al_188", "stated_uncertainty"] == "Nu 4.6 %"
N.put("liBusPipeUnc", r"Nu 5 to 8\,\%", f"{SRC_PG}, bus_tio2_5, column stated_uncertainty")
N.put("liBusCoilUnc", r"Nu 4.6\,\%", f"{SRC_PG}, bus_al_188, column stated_uncertainty")
N.put("liBusPipeGeo", tex(PG.loc["bus_tio2_5", "geometry"]), f"{SRC_PG}, bus_tio2_5, column geometry")
N.put("liBusPipeReg", tex(PG.loc["bus_tio2_5", "regime"]).replace("laminar ", "laminar, "), f"{SRC_PG}, bus_tio2_5, column regime")
N.put("liBusCoilGeo", tex(PG.loc["bus_al_188", "geometry"]), f"{SRC_PG}, bus_al_188, column geometry")
a188 = PF.loc["bus_al_188"]
N.put("liBusAlEqVlo", sg(a188.eqV_min, 1), f"{SRC_F}, bus_al_188, column eqV_min")
N.put("liBusAlEqVhi", sg(a188.eqV_max, 1), f"{SRC_F}, bus_al_188, column eqV_max")
# the heated tube of 4.5 mm (results of Rea et al., as reported by Buschmann et al. 2018)
dev, ent = PG.loc["bus_al6_dev", "reported_low_pct"], PG.loc["bus_al6_ent", "reported_low_pct"]
zdev, zent = PG.loc["bus_zr_dev", "reported_low_pct"], PG.loc["bus_zr_ent", "reported_low_pct"]
n_al = np.log(1 + ent / 100) / np.log(1 + dev / 100)
n_zr = np.log(1 + zent / 100) / np.log(1 + zdev / 100)
assert near(n_al, 0.657, 0.0005) and near(n_zr, 0.670, 0.0005)                              # a10_report.txt, section 5
N.put("liMitDev", f"{dev:.0f}", f"{SRC_PG}, bus_al6_dev, column reported_low_pct")
N.put("liMitEnt", f"{ent:.0f}", f"{SRC_PG}, bus_al6_ent, column reported_low_pct")
N.put("liMitDevR", f"{1 + dev / 100:.2f}", f"{SRC_PG}, bus_al6_dev, 1 + reported_low_pct / 100")
N.put("liMitEntR", f"{1 + ent / 100:.2f}", f"{SRC_PG}, bus_al6_ent, 1 + reported_low_pct / 100")
N.put("liMitZrDev", f"{zdev:.0f}", f"{SRC_PG}, bus_zr_dev, column reported_low_pct")
N.put("liMitZrEnt", f"{zent:.0f}", f"{SRC_PG}, bus_zr_ent, column reported_low_pct")
N.put("liMitPhi", f"{float(PG.loc['bus_al6_dev', 'phi_pct']):.0f}", f"{SRC_PG}, bus_al6_dev, column phi_pct")
N.put("liMitZrPhi", f"{float(PG.loc['bus_zr_dev', 'phi_pct']):.2f}", f"{SRC_PG}, bus_zr_dev, column phi_pct")
N.put("liMitN", f"{n_al:.2f}", "this script: ln(1.17)/ln(1.27) from the two rows above; a10_report.txt section 5 gives 0.657")
N.put("liMitNzr", f"{n_zr:.2f}", "this script: ln(1.02)/ln(1.03) from the two zirconia rows; a10_report.txt section 5 gives 0.670")
N.put("liMitGeo", tex(PG.loc["bus_al6_dev", "geometry"]), f"{SRC_PG}, bus_al6_dev, column geometry")
N.put("liMitZrDevR", f"{1 + zdev / 100:.2f}", f"{SRC_PG}, bus_zr_dev, 1 + reported_low_pct / 100")
N.put("liMitZrEntR", f"{1 + zent / 100:.2f}", f"{SRC_PG}, bus_zr_ent, 1 + reported_low_pct / 100")
assert PG.loc["bus_al6_dev", "stated_uncertainty"] == "10 %"
N.put("liMitUnc", "10", f"{SRC_PG}, bus_al6_dev, column stated_uncertainty")

# =========================================================================== Mikkola et al. (2018)
ms = PF.loc["mik_sio2_181"]
bms = BF.loc["mik_sio2_181"]
nu_ms = bms.dNu_same_Re.dropna()
assert near(nu_ms.min(), 4.5, 0.05) and near(nu_ms.max(), 5.5, 0.05)                        # Table A10-3b row 6
N.put("liMikPhi", f"{PP.loc['mik_sio2_181', 'phi_pct']:.2f}", f"{SRC_PP}, mik_sio2_181, column phi_pct")
N.put("liMikPubLo", sg(PG.loc["mik_sio2_re", "reported_low_pct"], 1), f"{SRC_PG}, mik_sio2_re, column reported_low_pct")
N.put("liMikPubHi", sg(PG.loc["mik_sio2_re", "reported_high_pct"], 1), f"{SRC_PG}, mik_sio2_re, column reported_high_pct")
assert PG.loc["mik_all_pr", "reported_high_pct"] == 5 and PG.loc["mik_all_pr", "reported_low_pct"] == -5
N.put("liMikPr", f"{PG.loc['mik_all_pr', 'reported_high_pct']:.0f}", f"{SRC_PG}, mik_all_pr, columns reported_low_pct and reported_high_pct (-5 and 5)")
assert PG.loc["mik_sio2_re", "stated_uncertainty"] == "h 1 %"
N.put("liMikUnc", r"$h$ 1\,\%", f"{SRC_PG}, mik_sio2_re, column stated_uncertainty")
assert PG.loc["mik_sio2_re", "regime"] == "Re 1000 to 11000"
N.put("liMikReLo", "1000", f"{SRC_PG}, mik_sio2_re, column regime ('Re 1000 to 11000')")
N.put("liMikReHi", r"11\,000", f"{SRC_PG}, mik_sio2_re, column regime ('Re 1000 to 11000')")
N.put("liMikGeo", tex(PG.loc["mik_sio2_re", "geometry"]), f"{SRC_PG}, mik_sio2_re, column geometry")
N.put("liMikNuLo", sg(nu_ms.min(), 1), f"{SRC_BF}, mik_sio2_181, min of dNu_same_Re over the flows in range")
N.put("liMikNuHi", sg(nu_ms.max(), 1), f"{SRC_BF}, mik_sio2_181, max of dNu_same_Re over the flows in range")
N.put("liMikEqWlo", fx(ms.eqW_max, 1), f"{SRC_F}, mik_sio2_181, column eqW_max")
N.put("liMikEqWhi", fx(ms.eqW_min, 1), f"{SRC_F}, mik_sio2_181, column eqW_min")
mik = PF[PF.index.str.startswith("mik_")]
assert len(mik) == 9 and (mik.eqW_max < 0).all()
N.put("liMikAllWlo", fx(mik.eqW_max.max(), 1), f"{SRC_F}, the nine rows of Mikkola et al. (2018), max of eqW_max")
N.put("liMikAllWhi", fx(mik.eqW_min.min(), 1), f"{SRC_F}, the nine rows of Mikkola et al. (2018), min of eqW_min")

# =========================================================================== Meyer et al. (2013)
gaps, kcut = [], []
for k_, tag, kre, kv in (("mey_cnt_033", "MeyA", "mey_033_re", "mey_033_v"), ("mey_cnt_075", "MeyB", "mey_075_re", "mey_075_v")):
    f_ = PF.loc[k_]
    nu_ = BF.loc[k_].dNu_same_Re.dropna()
    N.put(f"li{tag}Phi", f"{PP.loc[k_, 'phi_pct']:.2f}", f"{SRC_PP}, {k_}, column phi_pct")
    N.put(f"li{tag}NuPub", sg(PG.loc[kre, "reported_low_pct"], 1), f"{SRC_PG}, {kre}, column reported_low_pct")
    N.put(f"li{tag}HPub", fx(PG.loc[kv, "reported_low_pct"], 1), f"{SRC_PG}, {kv}, column reported_low_pct")
    N.put(f"li{tag}HPubAbs", f"{abs(PG.loc[kv, 'reported_low_pct']):.1f}", f"{SRC_PG}, {kv}, column reported_low_pct, magnitude")
    N.put(f"li{tag}NuLo", sg(nu_.min(), 1), f"{SRC_BF}, {k_}, min of dNu_same_Re over the flows in range")
    N.put(f"li{tag}NuHi", sg(nu_.max(), 1), f"{SRC_BF}, {k_}, max of dNu_same_Re over the flows in range")
    N.put(f"li{tag}EqVlo", sg(f_.eqV_min, 1), f"{SRC_F}, {k_}, column eqV_min")
    N.put(f"li{tag}EqVhi", sg(f_.eqV_max, 1), f"{SRC_F}, {k_}, column eqV_max")
    gaps += [nu_.min() - PG.loc[kre, "reported_low_pct"], nu_.max() - PG.loc[kre, "reported_low_pct"]]
    kcut += [100 * (f_.k_r ** EXPO[R_]["a"] - 1) for R_ in (400, 2000)]
assert near(min(gaps), 5.9, 0.05) and near(max(gaps), 8.6, 0.05)                           # "6 to 9 points", A10 section 1
N.put("liMeyGapLo", f"{min(gaps):.0f}", f"this script: {SRC_BF} dNu_same_Re minus {SRC_PG} reported_low_pct, smallest of the two loadings")
N.put("liMeyGapHi", f"{max(gaps):.0f}", f"this script: {SRC_BF} dNu_same_Re minus {SRC_PG} reported_low_pct, largest of the two loadings")
N.put("liMeyKcutLo", f"{min(kcut):.1f}", "this script: 100 (k_r^a - 1) for mey_cnt_033 at the Re-2000 flow (a from a08_rule.csv)")
N.put("liMeyKcutHi", f"{max(kcut):.1f}", "this script: 100 (k_r^a - 1) for mey_cnt_075 at the Re-400 flow (a from a08_rule.csv)")
mey = PF.loc[["mey_cnt_033", "mey_cnt_075"]]
N.put("liMeyOursVlo", f"{mey.eqV_min.min():.1f}", f"{SRC_F}, mey_cnt_033 and mey_cnt_075, min of eqV_min")
N.put("liMeyOursVhi", f"{mey.eqV_max.max():.1f}", f"{SRC_F}, mey_cnt_033 and mey_cnt_075, max of eqV_max")
assert near(mey.eqW_max.max(), -0.5, 0.05) and near(mey.eqW_min.min(), -2.9, 0.05)
N.put("liMeyEqWlo", fx(mey.eqW_max.max(), 1), f"{SRC_F}, mey_cnt_033 and mey_cnt_075, max of eqW_max")
N.put("liMeyEqWhi", fx(mey.eqW_min.min(), 1), f"{SRC_F}, mey_cnt_033 and mey_cnt_075, min of eqW_min")
assert PG.loc["mey_033_re", "stated_uncertainty"] == "Nu 2.45 %" and PG.loc["mey_033_v", "stated_uncertainty"] == "h 1.4 to 2.5 %"
N.put("liMeyUncNu", "2.45", f"{SRC_PG}, mey_033_re, column stated_uncertainty ('Nu 2.45 %')")
N.put("liMeyUncH", r"$h$ 1.4 to 2.5\,\%", f"{SRC_PG}, mey_033_v, column stated_uncertainty")
assert "5.16 mm" in PG.loc["mey_033_re", "geometry"] and PG.loc["mey_033_v", "regime"] == "Re 1000 to 8000"
N.put("liMeyD", "5.16", f"{SRC_PG}, mey_033_re, column geometry ('heated horizontal copper tube 5.16 mm, 1 m')")
N.put("liMeyGeo", tex(PG.loc["mey_033_re", "geometry"]), f"{SRC_PG}, mey_033_re, column geometry")
N.put("liMeyReLo", "1000", f"{SRC_PG}, mey_033_v, column regime ('Re 1000 to 8000')")
N.put("liMeyReHi", "8000", f"{SRC_PG}, mey_033_v, column regime ('Re 1000 to 8000')")
N.put("liMeyRe", "2000", f"{SRC_PG}, mey_033_re, column regime ('laminar Re 2000')")
assert "Re 2000" in PG.loc["mey_033_re", "regime"]
N.put("liMeyTubeLo", "10", "lit_extracts/meyer_2013.md line 37: nanotube length 10 to 30 micrometres (abstract p. 1; p. 9); typed")
N.put("liMeyTubeHi", "30", "lit_extracts/meyer_2013.md line 37: nanotube length 10 to 30 micrometres (abstract p. 1; p. 9); typed")
N.put("liMeyKunc", "5", "lit_extracts/meyer_2013.md line 48: conductivity meter, stated uncertainty 5 % (p. 10); typed")
N.put("liDittusMu", fx(0.4 - 0.8, 1), "exponent of viscosity in h at a fixed velocity from Nu = 0.023 Re^0.8 Pr^0.4 (Bergman et al. 2017, Eq. 8.60): 0.4 - 0.8")

# =========================================================================== gains that properties cannot give
wu = PG.loc[["hyb_tio2", "hyb_sio2", "hyb_mix"]]
assert list(wu.reported_low_pct) == [27.65, 19.53, 40.25] and "Re 550" in PG.loc["hyb_tio2", "regime"]
N.put("liWuTi", sg(PG.loc["hyb_tio2", "reported_low_pct"], 2), f"{SRC_PG}, hyb_tio2, column reported_low_pct")
N.put("liWuSi", sg(PG.loc["hyb_sio2", "reported_low_pct"], 2), f"{SRC_PG}, hyb_sio2, column reported_low_pct")
N.put("liWuMix", sg(PG.loc["hyb_mix", "reported_low_pct"], 2), f"{SRC_PG}, hyb_mix, column reported_low_pct")
N.put("liWuPhi", f"{float(PG.loc['hyb_tio2', 'phi_pct']):.2f}", f"{SRC_PG}, hyb_tio2, column phi_pct")
N.put("liWuRe", "550", f"{SRC_PG}, hyb_tio2, column regime ('laminar Re 550')")
N.put("liWuGum", "0.15", "A10_against_the_literature.md Table A10-3a row 9 and lit_extracts/tio2_sio2_hybrid_2026.md section 5: xanthan gum 0.15 wt % (abstract, PDF p. 1); typed")
N.put("liWuUnc", "1.6", "A10_against_the_literature.md Table A10-3b row 9 and lit_extracts/tio2_sio2_hybrid_2026.md line 106: 1.60 % (Sec. 2.2.5, PDF p. 8), quantity not named; typed")
bd = BD.set_index("fluid")
bw, ba1, ba3, bo = (bd.loc[x] for x in ("TiO2 0.20 % in water (Wu et al. 2026)", "ZnO 0.1 % in ethylene glycol (Alam et al. 2022)",
                                        "ZnO 0.3 % in ethylene glycol (Alam et al. 2022)", "TiO2 0.6 % in water (ours)"))
assert bw.reported == "h +27.65 %" and ba1.reported == "h x 5.9" and ba3.reported == "h x 11.6"
N.put("liAlamLo", "5.9", "a10_bounds.csv, ZnO 0.1 % in ethylene glycol, column reported ('h x 5.9')")
N.put("liAlamHi", "11.6", "a10_bounds.csv, ZnO 0.3 % in ethylene glycol, column reported ('h x 11.6')")
assert PG.loc["zno_eg", "phi_pct"] == "0.1 to 0.3" and "Re 400" in PG.loc["zno_eg", "regime"]
N.put("liAlamPhiLo", "0.1", f"{SRC_PG}, zno_eg, column phi_pct ('0.1 to 0.3')")
N.put("liAlamPhiHi", "0.3", f"{SRC_PG}, zno_eg, column phi_pct ('0.1 to 0.3')")
N.put("liAlamRe", "400", f"{SRC_PG}, zno_eg, column regime ('laminar Re 400')")
N.put("liAlamBoundLo", f"{ba1.parallel_bound_k_pct:.0f}", "a10_bounds.csv, ZnO 0.1 % in ethylene glycol, column parallel_bound_k_pct")
N.put("liAlamBoundHi", f"{ba3.parallel_bound_k_pct:.0f}", "a10_bounds.csv, ZnO 0.3 % in ethylene glycol, column parallel_bound_k_pct")
fac = [PG.loc["hyb_tio2", "reported_low_pct"] / bw.parallel_bound_k_pct, PG.loc["zno_eg", "reported_low_pct"] / ba1.parallel_bound_k_pct,
       PG.loc["zno_eg", "reported_high_pct"] / ba3.parallel_bound_k_pct]
assert min(fac) > 10                                                                        # A10 section 5.3: "a factor of 10 or more"
N.put("liBoundFacLo", f"{min(fac):.0f}", f"this script: reported gain in h ({SRC_PG}) over the parallel bound on k (a10_bounds.csv), smallest of the three (TiO2 0.20 %)")
N.put("liBoundFacHi", f"{max(fac):.0f}", f"this script: reported gain in h ({SRC_PG}) over the parallel bound on k (a10_bounds.csv), largest of the three (ZnO 0.1 %)")
N.put("liErdZnLo", sg(PG.loc["rad_zno", "reported_low_pct"], 0), f"{SRC_PG}, rad_zno, column reported_low_pct")
N.put("liErdZnHi", sg(PG.loc["rad_zno", "reported_high_pct"], 0), f"{SRC_PG}, rad_zno, column reported_high_pct")
N.put("liErdHyLo", sg(PG.loc["rad_hyb", "reported_low_pct"], 0), f"{SRC_PG}, rad_hyb, column reported_low_pct")
N.put("liErdHyHi", sg(PG.loc["rad_hyb", "reported_high_pct"], 0), f"{SRC_PG}, rad_hyb, column reported_high_pct")
N.put("liErdPhi", f"{float(PG.loc['rad_zno', 'phi_pct']):.1f}", f"{SRC_PG}, rad_zno, column phi_pct")
N.put("liErdUncA", "3.9", "A10_against_the_literature.md Table A10-3b row 11 and lit_extracts/experimental_cfd_2026.md line 122: heat transfer rate 3.93 % (Table 7, PDF p. 13); typed")
N.put("liErdUncB", "26", "A10_against_the_literature.md Table A10-3b row 11 and lit_extracts/experimental_cfd_2026.md line 123: 26.25 % (Sec. 4, PDF p. 9); typed")
N.put("liTengLo", sg(PG.loc["teng_15", "reported_low_pct"], 0), f"{SRC_PG}, teng_15, column reported_low_pct")
N.put("liTengHi", sg(PG.loc["teng_15", "reported_high_pct"], 0), f"{SRC_PG}, teng_15, column reported_high_pct")
assert PG.loc["teng_15", "phi_pct"] == "1.5 wt" and PG.loc["teng_15", "stated_uncertainty"] == "capacity 3.3 %"
N.put("liTengPhi", "1.5", f"{SRC_PG}, teng_15, column phi_pct ('1.5 wt')")
N.put("liTengUnc", r"capacity 3.3\,\%", f"{SRC_PG}, teng_15, column stated_uncertainty")
for key_, tag in (("liu_5_in", "Liu"), ("hyb_tio2", "Wu"), ("zno_eg", "Alam"), ("rad_zno", "Erd"), ("teng_15", "Teng")):
    N.put(f"li{tag}Geo", tex(PG.loc[key_, "geometry"]), f"{SRC_PG}, {key_}, column geometry")
big = [PG.loc[k_, "reported_low_pct"] for k_ in ("hyb_tio2", "hyb_sio2", "hyb_mix", "zno_eg", "rad_zno", "rad_hyb", "teng_15")]
N.put("liBigMin", f"{min(big):.0f}", f"{SRC_PG}, rows hyb_*, zno_eg, rad_*, teng_15: min of reported_low_pct (rad_zno, 18.6)")
# ours, for the same quantities
t6 = B6[(B6.fluid == "TiO2") & (B6.basis == "same Re") & (B6.solved == "yes")]
assert len(t6) == 10
assert near(t6.dh.min() / 3, 0.29, 0.005) and near(t6.dh.max() / 3, 0.87, 0.005)            # a10_report.txt, section 6
N.put("liTiThirdLo", sg(t6.dh.min() / 3, 1), "a06_bases.csv, TiO2, basis 'same Re', solved, both sets, min of dh, divided by 3 (0.2 % against 0.6 %)")
N.put("liTiThirdHi", sg(t6.dh.max() / 3, 1), "a06_bases.csv, TiO2, basis 'same Re', solved, both sets, max of dh, divided by 3 (0.2 % against 0.6 %)")
assert len(D7) == 18 and near(D7.dQ.min(), -0.13, 0.005) and near(D7.dQ.max(), 0.56, 0.005)
N.put("liDutyLo", fx(D7.dQ.min(), 2), "a07_duty.csv, three fluids at 0.6 %, both sets, equal volumetric flow, min of dQ")
N.put("liDutyHi", sg(D7.dQ.max(), 2), "a07_duty.csv, three fluids at 0.6 %, both sets, equal volumetric flow, max of dQ")
em = B6[(B6.basis == "equal mass flow") & (B6.solved == "yes")]
assert near(em.dQ.min(), -0.31, 0.005) and near(em.dQ.max(), 0.07, 0.005)
N.put("liDutyMlo", fx(em.dQ.min(), 2), "a06_bases.csv, basis 'equal mass flow', solved, min of dQ")
N.put("liDutyMhi", sg(em.dQ.max(), 2), "a06_bases.csv, basis 'equal mass flow', solved, max of dQ")
assert len(H7) == 22 and near(H7.hyb_minus_mean_h.abs().max(), 0.0038, 0.00005)
N.put("liHybN", len(H7), "a07_hybrid.csv, number of rows")
N.put("liHybMax", f"{H7.hyb_minus_mean_h.abs().max():.3f}", "a07_hybrid.csv, max of |hyb_minus_mean_h|")
N.put("liValMono", "8", "A10_against_the_literature.md Table A10-3b row 13; lit_extracts/vallejo_2022.md section 9a (Vallejo et al. 2022, Table 2, p. 4): a mono fluid best in 8 of the 9 laminar studies; typed")
N.put("liValAll", "9", "A10_against_the_literature.md Table A10-3b row 13; lit_extracts/vallejo_2022.md section 9a: nine laminar studies; typed")

# =========================================================================== Maxwell's value and the upper bound, TiO2 at 0.2 %
K_P, K_W = 8.4, 0.613              # TiO2 (the campaign's value) and water (Tavousi 2024, Table 3.2): a10_comparison.py lines 270-271
phb = float(PG.loc["hyb_tio2", "phi_pct"]) / 100
kap = K_P / K_W
mxw = (kap + 2 + 2 * phb * (kap - 1)) / (kap + 2 - phb * (kap - 1))
par = phb * kap + (1 - phb)
assert near(100 * (mxw - 1), bw.Maxwell_k_pct, 1e-9) and near(100 * (par - 1), bw.parallel_bound_k_pct, 1e-9)
N.put("liKp", f"{K_P:.1f}", "a10_comparison.py line 271: conductivity of TiO2, 8.4 W/m K (the campaign's value); typed")
N.put("liKw", f"{K_W:.3f}", "a10_comparison.py line 270: conductivity of water, 0.613 W/m K (Tavousi 2024, Table 3.2); typed")
N.put("liKappa", f"{kap:.3f}", "this script: 8.4 / 0.613")
N.put("liKappaM", f"{kap - 1:.3f}", "this script: 8.4 / 0.613 - 1")
N.put("liBoundFacWu", f"{PG.loc['hyb_tio2', 'reported_low_pct'] / bw.parallel_bound_k_pct:.1f}", f"this script: reported gain in h ({SRC_PG}, hyb_tio2) over the parallel bound on k (a10_bounds.csv, TiO2 0.20 %)")
N.put("liPhiB", f"{phb:.3f}", f"{SRC_PG}, hyb_tio2, column phi_pct / 100")
N.put("liMxwNum", f"{kap + 2 + 2 * phb * (kap - 1):.3f}", "this script: numerator of Maxwell's rule for TiO2 at 0.20 %")
N.put("liMxwDen", f"{kap + 2 - phb * (kap - 1):.3f}", "this script: denominator of Maxwell's rule for TiO2 at 0.20 %")
N.put("liMxw", f"{mxw:.4f}", "a10_bounds.csv, TiO2 0.20 % in water, 1 + Maxwell_k_pct / 100")
N.put("liMxwPct", sg(bw.Maxwell_k_pct, 2), "a10_bounds.csv, TiO2 0.20 % in water, column Maxwell_k_pct")
N.put("liPar", f"{par:.4f}", "a10_bounds.csv, TiO2 0.20 % in water, 1 + parallel_bound_k_pct / 100")
N.put("liParPct", sg(bw.parallel_bound_k_pct, 2), "a10_bounds.csv, TiO2 0.20 % in water, column parallel_bound_k_pct")
N.put("liParRest", f"{1 - phb:.3f}", "this script: 1 - phi for TiO2 at 0.20 %")

# =========================================================================== the 26 measured fluids on the break-even map
meas = PF[PF.kind != "modelled"].copy()
meas["fav_lo"] = meas.mu_r < meas.breakeven_mu_400          # on the favourable side of the rule at the Re-400 flow
meas["fav_hi"] = meas.mu_r < meas.breakeven_mu_2000         # and at the Re-2000 flow
both, neither, side = meas.fav_lo & meas.fav_hi, ~meas.fav_lo & ~meas.fav_hi, meas.fav_lo != meas.fav_hi
assert (len(meas), int(both.sum()), int(neither.sum()), int(side.sum())) == (26, 10, 15, 1) and list(meas.index[side]) == ["bus_tio2_10"]
N.put("liPubN", len(meas), f"{SRC_F}, rows with kind other than 'modelled'")
N.put("liPubBoth", int(both.sum()), f"{SRC_F}, measured rows with mu_r below breakeven_mu_400 and below breakeven_mu_2000")
N.put("liPubNeither", int(neither.sum()), f"{SRC_F}, measured rows with mu_r above breakeven_mu_400 and above breakeven_mu_2000")
N.put("liPubSide", {1: "one"}[int(side.sum())], f"{SRC_F}, measured rows with mu_r between breakeven_mu_2000 and breakeven_mu_400 (bus_tio2_10)")
vc = PR.mu_where.value_counts()
assert (vc["between the two"], vc["above set A"], vc["below Brinkman"]) == (12, 11, 3)
N.put("liVisBetween", int(vc["between the two"]), "a10_property_rules.csv, mu_where 'between the two', number of rows")
# the two TiO2 fluids (results of Buschmann 2017, as reported by Buschmann et al. 2018)
how5, how10 = PP.loc["bus_tio2_5", "how"], PP.loc["bus_tio2_10", "how"]
assert "11.57 and 6.99" in how5 and "13.87 and 6.99" in how10
Tt = T8[(T8.rule == "brinkman") & (T8.water_Re == 800)].set_index("phi_pct")
# the viscosity ratios of the two rules are quoted from the source of the table of Section 8.8 (fig8_loading_map.py, macros
# dmMuD.., dmMuC..: a08_T.csv at the Re-1200 flow), rounded to the two decimals of the measured ratios beside them
T12 = T8[T8.water_Re == 1200].set_index(["phi_pct", "rule"]).mu_r
assert [f"{T12[k_]:.3f}" for k_ in ((5.0, "kd_agg3"), (10.0, "kd_agg3"), (5.0, "brinkman"), (10.0, "brinkman"))] == \
    ["1.536", "2.807", "1.134", "1.296"]                    # the table of Section 8.8 prints 1.536, 2.81, 1.134, 1.296
for k_, tag, pr_ in (("bus_tio2_5", "BtA", "11.57"), ("bus_tio2_10", "BtB", "13.87")):
    f_, phi_ = PF.loc[k_], PP.loc[k_, "phi_pct"]
    assert near(float(pr_) / 6.99, PP.loc[k_, "Pr_r_printed"], 5e-5)
    assert near(PP.loc[k_, "Pr_r_printed"] * f_.k_r / Tt.cp_r[phi_], f_.mu_r, 1e-9)
    if tag == "BtA":                       # the worked calculation and the equal-pumping-power values are given for 5 % only
        N.put(f"li{tag}Pr", pr_, f"{SRC_PP}, {k_}, column how (inlet Prandtl number of the nanofluid, p. 519)")
        N.put(f"li{tag}PrR", f"{PP.loc[k_, 'Pr_r_printed']:.4f}", f"{SRC_PP}, {k_}, column Pr_r_printed")
        N.put(f"li{tag}Kr", f"{f_.k_r:.2f}", f"{SRC_PP}, {k_}, column k_r")
        N.put(f"li{tag}Cpr", f"{Tt.cp_r[phi_]:.4f}", f"a08_T.csv, TiO2 {phi_:.0f} %, rule brinkman, water_Re 800, column cp_r (a10_comparison.py line 173)")
        N.put(f"li{tag}EqWlo", fx(f_.eqW_max, 1), f"{SRC_F}, {k_}, column eqW_max")
        N.put(f"li{tag}EqWhi", fx(f_.eqW_min, 1), f"{SRC_F}, {k_}, column eqW_min")
    N.put(f"li{tag}Kgain", f"{100 * (f_.k_r - 1):.0f}", f"{SRC_PP}, {k_}, column k_r, as a rise in per cent")
    N.put(f"li{tag}Mur", f"{f_.mu_r:.2f}", f"{SRC_F}, {k_}, column mu_r (derived: Pr_r k_r / c_p,r)")
    N.put(f"li{tag}MuDisp", f"{T12[(phi_, 'brinkman')]:.2f}", f"a08_T.csv, TiO2 {phi_:.0f} %, rule brinkman, Re-1200 flow, column mu_r (the value of the table of Section 8.8, two decimals)")
    N.put(f"li{tag}MuClump", f"{T12[(phi_, 'kd_agg3')]:.2f}", f"a08_T.csv, TiO2 {phi_:.0f} %, rule kd_agg3, Re-1200 flow, column mu_r (the value of the table of Section 8.8, two decimals)")
N.put("liPrW", "6.99", f"{SRC_PP}, bus_tio2_5, column how (inlet Prandtl number of water, p. 519)")
assert [N.items[k_][0] for k_ in ("liBtAMuClump", "liBtBMuClump", "liBtAMuDisp", "liBtBMuDisp")] == ["1.54", "2.81", "1.13", "1.30"]
N.put("liTfDispLo", sg(TS.loc[(5.0, "brinkman"), "dh_eqW_min"], 1), "a08_T_summary.csv, TiO2 5 %, rule brinkman, column dh_eqW_min")
N.put("liTfDispHi", sg(TS.loc[(5.0, "brinkman"), "dh_eqW_max"], 1), "a08_T_summary.csv, TiO2 5 %, rule brinkman, column dh_eqW_max")
N.put("liTfClumpLo", sg(TS.loc[(5.0, "kd_agg3"), "dh_eqW_min"], 1), "a08_T_summary.csv, TiO2 5 %, rule kd_agg3, column dh_eqW_min")
N.put("liTfClumpHi", sg(TS.loc[(5.0, "kd_agg3"), "dh_eqW_max"], 1), "a08_T_summary.csv, TiO2 5 %, rule kd_agg3, column dh_eqW_max")
al = meas[meas.index.str.startswith(("bus_al", "liu_al"))]

# =========================================================================== limits of the model (A11)
def grab(pattern, n=1):
    m_ = re.search(pattern, A11)
    assert m_, pattern
    return [float(x) for x in m_.groups()] if n > 1 else float(m_.group(1))


re_max = grab(r"largest tube Reynolds number at the bulk properties over the 413 runs: (\d+)")
re_out, re_wall = grab(r"Reynolds number with the outlet viscosity (\d+), with the mean wall viscosity (\d+)", 2)
assert (re_max, re_out, re_wall) == (2048, 2072, 2414)                                      # Table A11-1 row 6
src11 = "a11_report.txt, section 1"
N.put("liReMax", f"{re_max:.0f}", f"{src11}: largest tube Reynolds number at the bulk properties over the 413 runs")
N.put("liReOut", f"{re_out:.0f}", f"{src11}: rig water at Re 2000, Reynolds number with the outlet viscosity")
N.put("liReWall", f"{re_wall:.0f}", f"{src11}: rig water at Re 2000, Reynolds number with the mean wall viscosity")
# particles
ti4, ti20 = PT.loc[("TiO2, 40 nm", 400)], PT.loc[("TiO2, 40 nm", 2000)]
a5lo, a5hi = PT.loc[("palm ash, 5 um", 400)], PT.loc[("palm ash, 5 um", 2000)]
a8lo, a8hi = PT.loc[("palm ash, 8 um", 400)], PT.loc[("palm ash, 8 um", 2000)]
srcp = "a11_particles.csv"
N.put("liTauTi", sci(ti4.t_p_s), f"{srcp}, TiO2 40 nm, column t_p_s")
N.put("liStkTiLo", sci(ti4.stokes, 0), f"{srcp}, TiO2 40 nm, Re 400, column stokes")
N.put("liStkTiHi", sci(ti20.stokes, 0), f"{srcp}, TiO2 40 nm, Re 2000, column stokes")
N.put("liStkAshLo", sci(a5lo.stokes, 0), f"{srcp}, palm ash 5 um, Re 400, column stokes")
N.put("liStkAshHi", sci(a8hi.stokes, 0), f"{srcp}, palm ash 8 um, Re 2000, column stokes")
N.put("liFallTi", f"{ti4.fall_mm:.4f}", f"{srcp}, TiO2 40 nm, Re 400, column fall_mm")
N.put("liFallAlo", f"{a5lo.fall_mm:.1f}", f"{srcp}, palm ash 5 um, Re 400, column fall_mm")
N.put("liFallApct", f"{a5lo.fall_pct_of_bore:.0f}", f"{srcp}, palm ash 5 um, Re 400, column fall_pct_of_bore")
N.put("liFallAhiRe", f"{a5hi.fall_mm:.2f}", f"{srcp}, palm ash 5 um, Re 2000, column fall_mm")
N.put("liFallBlo", f"{a8lo.fall_mm:.1f}", f"{srcp}, palm ash 8 um, Re 400, column fall_mm")
N.put("liFallBpct", f"{a8lo.fall_pct_of_bore:.0f}", f"{srcp}, palm ash 8 um, Re 400, column fall_pct_of_bore")
N.put("liFallBhiRe", f"{a8hi.fall_mm:.1f}", f"{srcp}, palm ash 8 um, Re 2000, column fall_mm")
# the settling calculation, 5 um ash at Re 400, with the inputs of a11_threats.py
G_, D_I, L_T, T_IN = 9.81, 0.014, 1.8, 295.15
RHO_ASH, D_ASH = 2200.0, 5e-6
rho_w22 = -3e-3 * T_IN ** 2 + 1.505 * T_IN + 816.781              # Alhulaifi (2025), Eq. 5
mu_w22 = 2.414e-5 * 10 ** (247.8 / (T_IN - 140.0))                # Alhulaifi (2025), Eq. 7
vs = (RHO_ASH - rho_w22) * G_ * D_ASH ** 2 / (18 * mu_w22)
V400 = L_T / a5lo.residence_s
tp = RHO_ASH * D_ASH ** 2 / (18 * mu_w22)
assert near(1e6 * vs, a5lo.settling_um_per_s, 1e-6) and near(tp, a5lo.t_p_s, 1e-15) and near(tp * V400 / D_I, a5lo.stokes, 1e-12)
assert near(1000 * vs * a5lo.residence_s, a5lo.fall_mm, 1e-9)
src_in = "a11_threats.py"
N.put("liG", f"{G_:.2f}", f"{src_in} line 20: g")
N.put("liDm", f"{D_I:.3f}", f"{src_in} line 20: bore of the tube, 0.014 m (PROJECT_FACTS section 4)")
N.put("liDmm", f"{1000 * D_I:.0f}", f"{src_in} line 20: bore of the tube, 0.014 m (PROJECT_FACTS section 4)")
N.put("liLtube", f"{L_T:.1f}", f"{src_in} line 20: heated length, 1.8 m (PROJECT_FACTS section 4)")
N.put("liRhoAsh", f"{RHO_ASH:.0f}", f"{src_in} line 57: density assumed for the palm ash in the campaign, 2200 kg/m3; typed")
N.put("liDash", f"{1e6 * D_ASH:.0f}", f"{src_in} line 57: particle diameter of the lower cut, 5 micrometres; typed")
N.put("liDashHi", "8", f"{src_in} line 57: particle diameter of the upper cut, 8 micrometres; typed")
N.put("liDti", "40", f"{src_in} line 57: TiO2 particle diameter, 40 nm; typed")
N.put("liRhoWin", f"{rho_w22:.1f}", f"this script: density of water at 295.15 K from Alhulaifi (2025) Eq. 5, as {src_in} line 31")
N.put("liMuWin", "%.3f" % (1e4 * mu_w22), f"this script: viscosity of water at 295.15 K from Alhulaifi (2025) Eq. 7, as {src_in} line 33, in units of 1e-4 Pa s")
N.put("liVs", f"{1e6 * vs:.1f}", f"{srcp}, palm ash 5 um, column settling_um_per_s")
N.put("liVsSI", "%.2f" % (1e5 * vs), f"{srcp}, palm ash 5 um, column settling_um_per_s, in units of 1e-5 m/s")
N.put("liVmean", f"{V400:.4f}", f"{srcp}, palm ash 5 um, Re 400: 1.8 m / residence_s (mean velocity of rig water at Re 400, case B4_rig_water_p000_mB_Re400, column V_mean_m_s)")
N.put("liTres", f"{a5lo.residence_s:.1f}", f"{srcp}, palm ash 5 um, Re 400, column residence_s")
N.put("liFallCalc", f"{a5lo.fall_mm:.2f}", f"{srcp}, palm ash 5 um, Re 400, column fall_mm")
N.put("liFallCalcPct", f"{a5lo.fall_pct_of_bore:.1f}", f"{srcp}, palm ash 5 um, Re 400, column fall_pct_of_bore")
N.put("liTauAsh", sci(a5lo.t_p_s, 2), f"{srcp}, palm ash 5 um, column t_p_s")
N.put("liStkCalc", sci(a5lo.stokes, 0), f"{srcp}, palm ash 5 um, Re 400, column stokes")
# buoyancy
assert near(BU.GrRe2_tube[400], 1.07, 0.005) and near(BU.GrRe2_annulus.min(), 69, 0.5) and near(BU.GrRe2_annulus.max(), 82, 0.5)
for R_, tag in ((400, "A"), (800, "B"), (1200, "C"), (2000, "E")):
    N.put(f"liGr{tag}", f"{BU.GrRe2_tube[R_]:.2f}", f"a11_buoyancy.csv, Re {R_}, column GrRe2_tube")
N.put("liGrAnnLo", f"{BU.GrRe2_annulus.min():.0f}", "a11_buoyancy.csv, min of GrRe2_annulus")
N.put("liGrAnnHi", f"{BU.GrRe2_annulus.max():.0f}", "a11_buoyancy.csv, max of GrRe2_annulus")
ra = re.findall(r"(TiO2|palm ash) 0\.6 %, set ([AB]): Gr ratio ([\d.]+), Ra ratio ([\d.]+), Ra\^\(1/4\) ratio ([\d.]+) \(([+-][\d.]+) %\)", A11)
assert len(ra) == 4
ra_r = [float(x[3]) for x in ra]
ra_q = [float(x[5]) for x in ra]
assert near(min(ra_q), -1.64, 0.005) and near(max(ra_q), -0.30, 0.005)                      # Table A11-4
src11b = "a11_report.txt, section 3, the four lines 'Gr ratio ... Ra ratio ...' (TiO2 and palm ash at 0.6 %, sets A and B)"
N.put("liRaRlo", f"{min(ra_r):.2f}", f"{src11b}: min of the Ra ratio")
N.put("liRaRhi", f"{max(ra_r):.2f}", f"{src11b}: max of the Ra ratio")
N.put("liRaQlo", f"{abs(max(ra_q)):.1f}", f"{src11b}: smallest loss, Ra^(1/4) ratio minus 1, in per cent")
N.put("liRaQhi", f"{abs(min(ra_q)):.1f}", f"{src11b}: largest loss, Ra^(1/4) ratio minus 1, in per cent")
# property inputs
kA = grab(r"set A, \(1\+phi\)\^1\.37\s+k_r ([\d.]+)")
kA_h = grab(r"set A, \(1\+phi\)\^1\.37\s+k_r [\d.]+\s+->\s+h ([+-][\d.]+) % \(Re-400 flow\) to ([+-][\d.]+) %", 2)
kM = grab(r"Maxwell \(set B\)\s+k_r ([\d.]+)")
kM_h = grab(r"Maxwell \(set B\)\s+k_r [\d.]+\s+->\s+h ([+-][\d.]+) % \(Re-400 flow\) to ([+-][\d.]+) %", 2)
kP = grab(r"parallel bound, phi k_p \+ \(1-phi\) k_w\s+k_r ([\d.]+)")
kP_h = grab(r"parallel bound, phi k_p \+ \(1-phi\) k_w\s+k_r [\d.]+\s+->\s+h ([+-][\d.]+) % \(Re-400 flow\) to ([+-][\d.]+) %", 2)
assert (kA, kM, kP) == (1.0082, 1.0147, 1.0767) and kA_h == [0.69, 0.60] and kM_h == [1.23, 1.06] and kP_h == [6.27, 5.37]
src11c = "a11_report.txt, section 4, TiO2 at 0.6 %"
N.put("liKrA", f"{kA:.3f}", f"{src11c}: k_r, set A")
N.put("liKrB", f"{kM:.3f}", f"{src11c}: k_r, Maxwell (set B)")
N.put("liKrPar", f"{kP:.3f}", f"{src11c}: k_r, parallel bound")
N.put("liKhLo", sg(min(kA_h), 2), f"{src11c}: h from conductivity alone, set A, Re-2000 flow")
N.put("liKhHi", sg(max(kM_h), 2), f"{src11c}: h from conductivity alone, Maxwell (set B), Re-400 flow")
N.put("liKhParLo", sg(min(kP_h), 2), f"{src11c}: h from conductivity alone, parallel bound, Re-2000 flow")
N.put("liKhParHi", sg(max(kP_h), 2), f"{src11c}: h from conductivity alone, parallel bound, Re-400 flow")
mu_lines = re.findall(r"mu_r ([\d.]+): h at equal flow ([+-][\d.]+) % \(Re-400 flow\) to ([+-][\d.]+) % \(Re-2000 flow\); break-even k_eff "
                      r"needed at equal pumping power ([\d.]+) to ([\d.]+)", A11)
assert [x[0] for x in mu_lines] == ["1.015", "1.07", "1.175"]
N.put("liMuRlo", mu_lines[0][0], "a11_report.txt, section 4: viscosity ratio at 0.6 %, Brinkman; the lowest of the candidate rules compared "
      "at 0.6 % in Section 2.2.5 of the literature review (LITERATURE/20_EXPANDED_REVIEW.md, lines 548 to 551)")
N.put("liMuRhi", mu_lines[2][0], "a11_report.txt, section 4: viscosity ratio at 0.6 %, the upper value for ordinary oxide dispersions; "
      "A11_limits_and_threats.md line 82 names it: the highest of the candidate rules compared at 0.6 % in Section 2.2.5 of the "
      "literature review (LITERATURE/20_EXPANDED_REVIEW.md, lines 548 to 551: the rules span 1.015 to 1.175)")
N.put("liMuHabs", f"{abs(float(mu_lines[2][2])):.2f}", "a11_report.txt, section 4: h at equal flow for mu_r 1.175, Re-2000 flow, magnitude (the largest of the six values)")
assert max(abs(float(x[i_])) for x in mu_lines for i_ in (1, 2)) == abs(float(mu_lines[2][2]))
E7 = pd.read_csv(f"{G}/a07_equal_flow_all.csv")
ti6 = E7[(E7.fluid == "TiO2") & (E7.phi_pct == 0.6)]
assert len(ti6) == 10
N.put("liTiEqVlo", sg(ti6.dh.min(), 1), "a07_equal_flow_all.csv, TiO2 0.6 %, both sets, five flows, min of dh")
N.put("liTiEqVhi", sg(ti6.dh.max(), 1), "a07_equal_flow_all.csv, TiO2 0.6 %, both sets, five flows, max of dh")

N.write("s8_10")
if "--numbers" in sys.argv:
    sys.exit(0)

# =========================================================================== Figure 8.x: beside published work
# Word layout: (a) above (b); (a) square with its legend and note at the right, (b) across the text width
FHL = 194.0
def lbox(x0, y0, w, h):
    return [x0 / 145.0, y0 / FHL, w / 145.0, h / FHL]
fig = plt.figure(figsize=(WIDE, FHL * MM))

# ---- (a) reported against this model, for the studies that can be compared
ax = fig.add_axes(lbox(15, 114, 77, 77))
lo_, hi_ = -9.5, 25.5
ax.plot([lo_, hi_], [lo_, hi_], color=MUTE, lw=0.7, ls=(0, (4, 2)), zorder=1)
ax.axhline(0, color=HAIR, lw=0.6, zorder=0)
ax.axvline(0, color=HAIR, lw=0.6, zorder=0)
C_RE, C_PR, C_V = BRAND, AMBER, VIOLET
kw_re = dict(ls="none", marker="o", ms=4.6, mfc=C_RE, mec="white", mew=0.6, zorder=5)
kw_pr = dict(ls="none", marker="D", ms=4.2, mfc=C_PR, mec="white", mew=0.6, zorder=5)
kw_v = dict(ls="none", marker="s", ms=4.3, mfc=C_V, mec="white", mew=0.6, zorder=5)


def bar(x0, x1, y0, y1, col):
    ax.plot([x0, x1], [y0, y1], color=col, lw=1.0, solid_capstyle="butt", zorder=4)


# equal Re and Pr: the reported gain in h equals the measured gain in k; ours is the gain in k within the equal-lambda margin
dl, dh_ = eli.dev_pct.min() / 100, eli.dev_pct.max() / 100
for k_ in ("bus_tio2_5", "bus_tio2_10", "bus_al_188"):
    y = PG.loc[k_, "reported_low_pct"]
    kr = 1 + y / 100
    bar(100 * (kr * (1 + dl) - 1), 100 * (kr * (1 + dh_) - 1), y, y, C_PR)
    ax.plot([y], [y], **kw_pr)
bar(100 * dl, 100 * dh_, 0, 0, C_PR)
bar(0, 0, PG.loc["mik_all_pr", "reported_low_pct"], PG.loc["mik_all_pr", "reported_high_pct"], C_PR)
ax.plot([0], [0], **kw_pr)
# same Re
for fl, key in (("SiO2", "tav_sio2"), ("CuO", "tav_cuo")):
    ax.plot([tv.dNu_fitted_law[fl]], [PG.loc[key, "reported_low_pct"]], **{**kw_re, "mfc": "white", "mec": C_RE, "mew": 1.0})
xl = BF.loc[("liu_al_5", 800), "dh_same_Re"]
bar(PF.loc["liu_al_5", "sameRe_min"], PF.loc["liu_al_5", "sameRe_max"], 14, 14, C_RE)
bar(xl, xl, PG.loc["liu_5_out", "reported_high_pct"], PG.loc["liu_5_in", "reported_high_pct"], C_RE)
ax.plot([xl], [14], **kw_re)
xm = 0.5 * (nu_ms.min() + nu_ms.max())
ym = 0.5 * (PG.loc["mik_sio2_re", "reported_low_pct"] + PG.loc["mik_sio2_re", "reported_high_pct"])
bar(nu_ms.min(), nu_ms.max(), ym, ym, C_RE)
bar(xm, xm, PG.loc["mik_sio2_re", "reported_low_pct"], PG.loc["mik_sio2_re", "reported_high_pct"], C_RE)
ax.plot([xm], [ym], **kw_re)
for k_, kre, kv in (("mey_cnt_033", "mey_033_re", "mey_033_v"), ("mey_cnt_075", "mey_075_re", "mey_075_v")):
    nu_ = BF.loc[k_].dNu_same_Re.dropna()
    y = PG.loc[kre, "reported_low_pct"]
    bar(nu_.min(), nu_.max(), y, y, C_RE)
    ax.plot([0.5 * (nu_.min() + nu_.max())], [y], **kw_re)
    y = PG.loc[kv, "reported_low_pct"]
    bar(PF.loc[k_, "eqV_min"], PF.loc[k_, "eqV_max"], y, y, C_V)
    ax.plot([0.5 * (PF.loc[k_, "eqV_min"] + PF.loc[k_, "eqV_max"])], [y], **kw_v)
fs = 9
ax.text(19.7, 17.6, "Tavousi (CFD),\nSiO$_2$ 5\\,\\%", fontsize=fs, ha="left", va="top", linespacing=1.1)
ax.annotate("Tavousi (CFD),\nCuO 5\\,\\%", xy=(tv.dNu_fitted_law["CuO"], PG.loc["tav_cuo", "reported_low_pct"]),
            xytext=(11.2, 8.4), fontsize=fs, ha="left", va="top", linespacing=1.1,
            arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=0.5, shrinkB=2.5))
ax.text(20.7, 23.0, "TiO$_2$ 10\\,\\%", fontsize=fs, ha="right", va="bottom")
ax.text(9.6, 11.4, "TiO$_2$ 5\\,\\%", fontsize=fs, ha="right", va="center")
ax.text(3.6, 6.4, "Al$_2$O$_3$ 1.88\\,\\%", fontsize=fs, ha="right", va="bottom")
ax.text(-0.8, 3.6, "nine fluids,\nMikkola et al.", fontsize=fs, ha="right", va="top", linespacing=1.1)
ax.text(17.8, 13.1, "Al$_2$O$_3$ 5\\,\\%,\nLiu and Yu:\nentrance to exit", fontsize=fs, ha="left", va="top", linespacing=1.1)
ax.text(5.9, 21.6, "SiO$_2$ 1.81\\,\\%,\nMikkola et al.", fontsize=fs, ha="left", va="top", linespacing=1.1)
ax.text(11.4, 3.2, "nanotubes 0.75\\,\\%,\nMeyer et al.", fontsize=fs, ha="left", va="top", linespacing=1.1)
ax.text(5.7, -1.7, "nanotubes 0.33\\,\\%", fontsize=fs, ha="left", va="center")
ax.text(2.3, -3.3, "0.33\\,\\%", fontsize=fs, ha="left", va="center")
ax.text(3.3, -6.6, "0.75\\,\\%, Meyer et al.", fontsize=fs, ha="left", va="center")
ax.text(-6.7, -5.5, "1:1", fontsize=fs, color=MUTE, ha="center", va="center", rotation=45)
ax.text(1.04, 0.22, "below the line:\nthe study reports less\nthan this model gives", transform=ax.transAxes, fontsize=9,
        color=MUTE, ha="left", va="top", linespacing=1.2)
ax.set_xlim(lo_, hi_)
ax.set_ylim(lo_, hi_)
ax.set_xticks([-5, 0, 5, 10, 15, 20, 25])
ax.set_yticks([-5, 0, 5, 10, 15, 20, 25])
ax.set_aspect("equal", adjustable="box")
ax.set_xlabel(r"this model: the same fluid in our exchanger, \%")
ax.set_ylabel(r"reported change against the base fluid, \%")
hd = [Line2D([0], [0], **{k__: v__ for k__, v__ in kw_re.items() if k__ != "zorder"}),
      Line2D([0], [0], **{k__: v__ for k__, v__ in kw_pr.items() if k__ != "zorder"}),
      Line2D([0], [0], **{k__: v__ for k__, v__ in kw_v.items() if k__ != "zorder"})]
ax.legend(hd, ["same Re", "equal Re and Pr", "same velocity"], loc="upper left", bbox_to_anchor=(1.04, 1.0), handletextpad=0.3,
          borderaxespad=0.0, labelspacing=0.4, title="basis of the study", title_fontsize=9, alignment="left")
panel(ax, "a", x=-0.13, y=1.0)

# ---- (b) the measured fluids on the break-even map
ax = fig.add_axes(lbox(15, 27, 128, 66))
kk = np.linspace(0.95, 1.34, 300)
lo, hi = kk ** EXPO[2000]["m"], kk ** EXPO[400]["m"]
ax.fill_between(kk, 0.5, np.minimum(lo, hi), color="#E4F2EC", lw=0, zorder=0)
ax.fill_between(kk, np.minimum(lo, hi), np.maximum(lo, hi), color="#C9E6DA", lw=0, zorder=0)
ax.plot(kk, hi, color=PUB, lw=1.0, zorder=1)
ax.plot(kk, lo, color=PUB, lw=1.0, ls=(0, (4, 2)), zorder=1)
meas["x"] = 0.5 * (meas.k_eff_400 + meas.k_eff_2000)
fam = [("alumina", meas.fluid == "Al2O3", "^", BRAND, 4.6, r"Al$_2$O$_3$ (12 fluids)"),
       ("soft", meas.fluid.isin(["SiO2", "micelle"]) | meas.fluid.str.startswith("polystyrene"), "o", SETA, 4.2,
        r"SiO$_2$, polystyrene, micelles (7)"),
       ("cnt", meas.fluid == "MWCNT", "X", VIOLET, 4.6, "carbon nanotubes (5)"),
       ("tio2", meas.fluid == "TiO2", "*", AMBER, 6.6, r"TiO$_2$ (2)")]
assert [int(m_.sum()) for _, m_, *_ in fam] == [12, 7, 5, 2]
hb, lb = [], []
for _, m_, mkr, col, ms_, lbl in fam:
    for k_, r_ in meas[m_].iterrows():
        if r_.fav_lo != r_.fav_hi:           # better than water at one end of the flow range only: half-filled
            ax.plot([r_.x], [r_.mu_r], ls="none", marker=mkr, ms=ms_, mfc="white", mec=col, mew=0.9, zorder=5)
            half = ax.plot([r_.x], [r_.mu_r], ls="none", marker=mkr, ms=ms_, mfc=col, mec=col, mew=0.9, zorder=6)[0]
            half.set_clip_path(Rectangle((0.9, 0.5), r_.x - 0.9, 9.0, transform=ax.transData))
            continue
        ax.plot([r_.x], [r_.mu_r], ls="none", marker=mkr, ms=ms_, mfc=col if r_.fav_lo else "white", mec=col, mew=0.9, zorder=5)
    hb.append(Line2D([0], [0], ls="none", marker=mkr, ms=ms_, mfc="white", mec=col, mew=0.9))
    lb.append(lbl)
ax.set_yscale("log")
ax.set_xlim(0.972, 1.268)
ax.set_ylim(0.985, 4.4)
ax.set_yticks([1, 1.2, 1.5, 2, 3, 4])
ax.set_yticklabels(["1", "1.2", "1.5", "2", "3", "4"])
ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax.set_xlabel(r"effective conductivity ratio, $k_\mathrm{eff} = k_r\,(\rho c_p)_r^{\,b/a}$")
ax.set_ylabel(r"viscosity ratio, $\mu_r$")
leg1 = ax.legend(hb, lb, loc="upper left", bbox_to_anchor=(0.0, 1.0), handletextpad=0.3, borderaxespad=0.15, labelspacing=0.34,
                 title="fluids with measured properties", title_fontsize=9, alignment="left", ncol=2, columnspacing=1.2)
ax.add_artist(leg1)
ax.text(0.5, -0.255, "filled: better than water at both ends of the flow range;\nhalf-filled: at the Re-400 flow only; open: at neither end",
        transform=ax.transAxes, fontsize=9, color=MUTE, ha="center", va="top", linespacing=1.2)
ax.text(1.212, 1.42, "better than water\nat equal pumping power", fontsize=9, color=PUB, ha="center", va="center", linespacing=1.15)
ax.text(1.02, 1.8, "worse than water\nat equal pumping power", fontsize=9, color=MUTE, ha="center", va="center", linespacing=1.15)
ax.text(1.10, 2.62, r"break-even, Re-400 flow:" "\n" r"$\mu_r=k_\mathrm{eff}^{\,%s}$" % f"{EXPO[400]['m']:.2f}", fontsize=9,
        color=PUB, ha="right", va="center", linespacing=1.2)
ax.text(1.205, 2.05, r"Re-2000 flow:" "\n" r"$\mu_r=k_\mathrm{eff}^{\,%s}$" % f"{EXPO[2000]['m']:.2f}", fontsize=9,
        color=PUB, ha="left", va="center", linespacing=1.2)
t5, t10 = meas.loc["bus_tio2_5"], meas.loc["bus_tio2_10"]
ax.text(t5.x - 0.009, t5.mu_r, r"TiO$_2$ 5\,\%", fontsize=9, ha="right", va="center")
ax.text(t10.x + 0.006, t10.mu_r, r"TiO$_2$ 10\,\%", fontsize=9, ha="left", va="center")
l5 = meas.loc["liu_al_5"]
ax.text(l5.x - 0.006, l5.mu_r * 1.04, r"Al$_2$O$_3$ 5\,\%, Liu and Yu", fontsize=9, ha="center", va="bottom")
panel(ax, "b", x=-0.085, y=1.02)
save(fig, "fig8_lit")
