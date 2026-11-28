#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 6 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the Word page with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures."""
"""Figures and numbers of Section 8.8, "Higher loadings and the design map" (section writer W5, 11 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_loading_map.py            (numbers and both figures)
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_loading_map.py --numbers  (numbers only)

Reads:  analysis/generated/a08_T.csv, a08_T_summary.csv, a08_D.csv, a08_rule.csv, a08_breakeven.csv,
        a08_apply_rule.csv, a06_water_curve.csv
        and, for the named runs of the worked calculations only, the run tables of the campaigns
        (V4 blocks D and T, V2 block B4 water), read by named columns.
Writes: chapter/figs/out/fig8_loading.pdf, chapter/figs/out/fig8_map.pdf,
        chapter/num/s8_08.tex, chapter/ledger/s8_08.csv   (number prefix dm)

Every headline value that analysis/A08_loading_and_design_map.md states is asserted here against the result files.
A worked calculation prints rounded inputs; near() asserts that a reader who repeats the arithmetic with the
printed inputs obtains the printed result.
"""
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403

N = Numbers("dm")
V2P = ("SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data/"
       "ALL_RESULTS.csv")
V4P = "RESULTS_TO_BRING_BACK_V4/data/ALL_RESULTS.csv"
RES = (400, 800, 1200, 1600, 2000)
FL = dict(zip(RES, "ABCDE"))                                    # macro letter of each flow
LOADS = (1.0, 2.0, 5.0, 10.0, 15.0)
LW = dict(zip(LOADS, ("One", "Two", "Five", "Ten", "Fifteen")))  # macro word of each loading
RULES = (("brinkman", "D"), ("kd_agg3", "C"))                   # dispersed, clumped


def near(printed, repeated, units=1.0):
    """the arithmetic repeated with the printed inputs lands within `units` of the last printed digit"""
    s = str(printed).replace(r"\ensuremath{-}", "-").replace("+", "")
    nd = len(s.split(".")[1]) if "." in s else 0
    assert abs(float(s) - repeated) <= units * 10 ** (-nd) + 1e-12, (printed, repeated)


def rng(lo, hi, nd=2):
    a, b = f"{lo:.{nd}f}", f"{hi:.{nd}f}"
    return a if a == b else f"{a} to {b}"


# =========================================================================== the result tables of the analysis
TT = pd.read_csv(f"{G}/a08_T.csv")
TS = pd.read_csv(f"{G}/a08_T_summary.csv").set_index(["phi_pct", "rule"])
DD = pd.read_csv(f"{G}/a08_D.csv")
RL = pd.read_csv(f"{G}/a08_rule.csv").set_index("water_Re")
BE = pd.read_csv(f"{G}/a08_breakeven.csv")
AP = pd.read_csv(f"{G}/a08_apply_rule.csv")
WC = pd.read_csv(f"{G}/a06_water_curve.csv").set_index("Re")
cols = ["case_id", "block", "fluid", "Re", "phi", "h_W_m2K", "pump_W", "dP_Pa", "mdot_nf", "rho_nf", "k_nf", "mu_nf",
        "cp_nf"]
V4 = pd.read_csv(V4P, usecols=cols + ["k_ratio", "mu_ratio", "mu_rule_override"]).set_index("case_id")
V2 = pd.read_csv(V2P, usecols=cols).set_index("case_id")
assert (V4.block == "T").sum() == 50 and (V4.block == "D").sum() == 70
N.put("dmRunsT", int((V4.block == "T").sum()), "V4 ALL_RESULTS.csv, rows of block T")
N.put("dmRunsD", int((V4.block == "D").sum()), "V4 ALL_RESULTS.csv, rows of block D")

# =========================================================================== 1. TiO2 from 1 to 15 %
t12 = TT[TT.water_Re == 1200].set_index(["phi_pct", "rule"])
for p in LOADS:
    r = t12.loc[(p, "brinkman")]
    N.put(f"dmKr{LW[p]}", f"{r.k_r:.3f}", f"a08_T.csv, TiO2 {p:g} % brinkman, Re-1200 flow, column k_r")
    N.put(f"dmRc{LW[p]}", f"{r.rho_r * r.cp_r:.3f}",
          f"a08_T.csv, TiO2 {p:g} % brinkman, Re-1200 flow, rho_r x cp_r")
    for rule, tag in RULES:
        s, q = TS.loc[(p, rule)], t12.loc[(p, rule)]
        N.put(f"dmMu{tag}{LW[p]}", f"{q.mu_r:.2f}" if q.mu_r > 2 else f"{q.mu_r:.3f}",
              f"a08_T.csv, TiO2 {p:g} % {rule}, Re-1200 flow, column mu_r")
        N.put(f"dmEv{tag}{LW[p]}", f"{sg(s.dh_eqV_min)} to {sg(s.dh_eqV_max)}",
              f"a08_T_summary.csv, {p:g} % {rule}, columns dh_eqV_min, dh_eqV_max (five flows)")
        N.put(f"dmDp{tag}{LW[p]}", rng(s.dP_r_min, s.dP_r_max),
              f"a08_T_summary.csv, {p:g} % {rule}, columns dP_r_min, dP_r_max")
        for re_ in RES:
            c = TT[(TT.phi_pct == p) & (TT.rule == rule) & (TT.water_Re == re_)].iloc[0]
            nd = 2 if p <= 2 else 1            # A08, Section 3: two decimals up to 2 %, one decimal above
            N.put(f"dmEw{tag}{LW[p]}{FL[re_]}", sg(c.dh_eqW, nd) if c.in_range else "not solved",
                  f"a08_T.csv, {p:g} % {rule}, Re-{re_} flow, column dh_eqW (in_range {bool(c.in_range)})")
# headline values of A08, Section 1 and Table A08-3
assert f"{TS.dh_eqV_min.min():.1f}" == "1.5" and f"{TS.dh_eqV_max.max():.0f}" == "33"
N.put("dmEvLow", sg(TS.loc[(1.0, "brinkman"), "dh_eqV_min"], 1), "a08_T_summary.csv, 1 % brinkman, dh_eqV_min")
N.put("dmEvHigh", sg(TS.loc[(15.0, "brinkman"), "dh_eqV_max"], 0), "a08_T_summary.csv, 15 % brinkman, dh_eqV_max")
assert N.items["dmEvLow"][0] == "+1.7" and N.items["dmEvHigh"][0] == "+33"
per1 = TS.loc[(1.0, "brinkman"), "dh_eqV_mean"] / 1.0
per2 = TS.loc[(2.0, "brinkman"), "dh_eqV_mean"] / 2.0
assert f"{per1:.1f}" == f"{per2:.1f}" == "1.8"
N.put("dmPerPct", f"{per1:.1f}", "a08_T_summary.csv, 1 and 2 % brinkman, dh_eqV_mean divided by the loading")
pv = TT.pivot_table(index=["phi_pct", "water_Re"], columns="rule", values="dh_eqV")
gap = (pv.brinkman - pv.kd_agg3).unstack()
assert [f"{gap.loc[p].min():.2f}" for p in (1.0, 2.0, 15.0)] == ["0.02", "0.05", "0.37"]
assert [f"{gap.loc[p].max():.2f}" for p in (1.0, 2.0, 15.0)] == ["0.16", "0.33", "2.78"]
N.put("dmGapLow", f"{gap.values.min():.2f}", "a08_T.csv, dh_eqV brinkman minus kd_agg3, smallest of 25 cells")
N.put("dmGapHigh", f"{gap.values.max():.1f}", "a08_T.csv, dh_eqV brinkman minus kd_agg3, largest of 25 cells")
N.put("dmDqLoFifteen", sg(TS.loc[(15.0, "brinkman"), "dQ_eqV_min"], 1), "a08_T_summary.csv, 15 % brinkman, dQ_eqV_min")
N.put("dmDqHiFifteen", sg(TS.loc[(15.0, "brinkman"), "dQ_eqV_max"], 1), "a08_T_summary.csv, 15 % brinkman, dQ_eqV_max")
N.put("dmHqLow", f"{TS.dh_over_dQ_min.min():.1f}", "a08_T_summary.csv, smallest dh_over_dQ_min of the ten fluids")
N.put("dmHqHigh", f"{TS.dh_over_dQ_max.max():.1f}", "a08_T_summary.csv, largest dh_over_dQ_max of the ten fluids")
assert N.items["dmHqLow"][0] == "3.7" and N.items["dmHqHigh"][0] == "5.5"
empty = TT[~TT.in_range]
assert len(empty) == 13 and (empty.water_Re == 2000).sum() == 10
assert sorted(zip(empty[empty.water_Re < 2000].phi_pct, empty[empty.water_Re < 2000].water_Re)) == \
    [(10.0, 1600), (15.0, 1200), (15.0, 1600)] and (empty[empty.water_Re < 2000].rule == "kd_agg3").all()
N.put("dmCellsEmpty", len(empty), "a08_T.csv, rows with in_range False")
N.put("dmCellsAll", len(TT), "a08_T.csv, rows")
N.put("dmPowerMax", f"{empty.W_over_water_max.max():.1f}", "a08_T.csv, largest W_over_water_max of the rows not in range")
d15, c15 = TS.loc[(15.0, "brinkman")], TS.loc[(15.0, "kd_agg3")]
N.put("dmEwDFifteenLo", sg(d15.dh_eqW_min, 1), "a08_T_summary.csv, 15 % brinkman, dh_eqW_min (four flows in range)")
N.put("dmEwDFifteenHi", sg(d15.dh_eqW_max, 1), "a08_T_summary.csv, 15 % brinkman, dh_eqW_max (four flows in range)")
assert (N.items["dmEwDFifteenLo"][0], N.items["dmEwDFifteenHi"][0]) == ("+20.4", "+26.6")
assert N.items["dmEwCFifteenA"][0] == "+2.9" and N.items["dmEwCFifteenB"][0] == r"\ensuremath{-}1.6"
assert N.items["dmEwCFifteenC"][0] == N.items["dmEwCFifteenD"][0] == N.items["dmEwCFifteenE"][0] == "not solved"
assert c15.flows_in_range == 2 and TS.loc[(10.0, "kd_agg3"), "flows_in_range"] == 3
assert N.items["dmEwCTenA"][0] == "+6.7"
N.put("dmPchipLow", f"{TS.pchip_max_diff[[(1.0, 'brinkman'), (1.0, 'kd_agg3')]].max():.2f}",
      "a08_T_summary.csv, 1 %, column pchip_max_diff (largest of the two rules)")
N.put("dmPchipHigh", f"{TS.pchip_max_diff.max():.2f}", "a08_T_summary.csv, largest pchip_max_diff of the ten fluids")
assert N.items["dmPchipLow"][0] == "0.05" and N.items["dmPchipHigh"][0] == "0.25"

# =========================================================================== 2. the four exponents, all five flows
assert [f"{RL.m_mu15[r]:.2f}" for r in RES] == ["6.93", "6.01", "5.50", "5.19", "5.07"]
assert [f"{RL.m_mu3[r]:.2f}" for r in RES] == ["6.91", "5.99", "5.50", "5.21", "5.11"]
for re_ in RES:
    r = RL.loc[re_]
    N.put(f"dmA{FL[re_]}", f"{r.a:.4f}", f"a08_rule.csv, Re-{re_} flow, column a")
    N.put(f"dmC{FL[re_]}", fx(r.c_mu15, 4), f"a08_rule.csv, Re-{re_} flow, column c_mu15")
    N.put(f"dmD{FL[re_]}", f"{r.d_mu15:.4f}", f"a08_rule.csv, Re-{re_} flow, column d_mu15")
    N.put(f"dmBeta{FL[re_]}", f"{r.beta_used:.4f}", f"a08_rule.csv, Re-{re_} flow, column beta_used ({r.beta_note})")
    N.put(f"dmM{FL[re_]}", f"{r.m_mu15:.2f}", f"a08_rule.csv, Re-{re_} flow, column m_mu15")
    N.put(f"dmMthree{FL[re_]}", f"{r.m_mu3:.2f}", f"a08_rule.csv, Re-{re_} flow, column m_mu3")
    # the table prints four decimals so that m can be repeated from the printed exponents
    near(N.items[f"dmM{FL[re_]}"][0], round(r.a, 4) / (round(r.beta_used, 4) * round(r.d_mu15, 4) - round(r.c_mu15, 4)))
    cells = BE[(BE.water_Re == re_) & BE.m.notna()]
    N.put(f"dmCell{FL[re_]}", ", ".join(f"{x:.2f}" for x in cells.m) if len(cells) else "none in range",
          f"a08_breakeven.csv, Re-{re_} flow, column m (cells bracketed inside the solved range)")
assert int(BE.mu_breakeven.notna().sum()) == 6 and len(BE) == 15
N.put("dmCellsDirect", int(BE.mu_breakeven.notna().sum()), "a08_breakeven.csv, cells with a break-even value")
N.put("dmCellsPossible", len(BE), "a08_breakeven.csv, rows")
dev = max(abs(c.m - RL.m_mu15[c.water_Re]) for _, c in BE[BE.m.notna()].iterrows())
assert dev < 0.05
N.put("dmCellGap", f"{np.ceil(dev * 100) / 100:.2f}", "a08_breakeven.csv column m against a08_rule.csv column m_mu15, "
      "largest difference of the six cells, rounded up")
N.put("dmMuGap", f"{(RL.m_mu15 - RL.m_mu3).abs().max():.2f}", "a08_rule.csv, largest |m_mu15 - m_mu3| of the five flows")
N.put("dmAhi", f"{RL.a[400]:.2f}", "a08_rule.csv, Re-400 flow, column a")
N.put("dmAlo", f"{RL.a[2000]:.2f}", "a08_rule.csv, Re-2000 flow, column a")
N.put("dmChi", fx(RL.c_mu15[400], 3), "a08_rule.csv, Re-400 flow, column c_mu15")
N.put("dmClo", fx(RL.c_mu15[2000], 3), "a08_rule.csv, Re-2000 flow, column c_mu15")
N.put("dmDhi", f"{RL.d_mu15[400]:.2f}", "a08_rule.csv, Re-400 flow, column d_mu15")
N.put("dmDlo", f"{RL.d_mu15[2000]:.2f}", "a08_rule.csv, Re-2000 flow, column d_mu15")
N.put("dmBetaLo", f"{RL.beta_used[400]:.3f}", "a08_rule.csv, Re-400 flow, column beta_used")
N.put("dmBetaHi", f"{RL.beta_used[2000]:.3f}", "a08_rule.csv, Re-2000 flow, column beta_used")
N.put("dmMhi", f"{RL.m_mu15[400]:.1f}", "a08_rule.csv, Re-400 flow, column m_mu15")
N.put("dmMlo", f"{RL.m_mu15[2000]:.1f}", "a08_rule.csv, Re-2000 flow, column m_mu15")
assert (N.items["dmMhi"][0], N.items["dmMlo"][0]) == ("6.9", "5.1")
# the exponent of the heat capacity of the stream: slope of ln h against ln mass flow on water's own curve,
# as a08_loading_design_map.py takes it (b_at): end segments at the ends, mean of the two adjoining segments inside
lh, lm = np.log(WC.h.values), np.log(WC.mdot.values)
bseg = np.diff(lh) / np.diff(lm)
B = {400: bseg[0], 800: 0.5 * (bseg[0] + bseg[1]), 1200: 0.5 * (bseg[1] + bseg[2]), 1600: 0.5 * (bseg[2] + bseg[3]),
     2000: bseg[3]}
N.put("dmBlo", f"{B[400]:.2f}", "a06_water_curve.csv, slope of ln h against ln mdot, Re 400 to 800")
N.put("dmBhi", f"{B[2000]:.2f}", "a06_water_curve.csv, slope of ln h against ln mdot, Re 1600 to 2000")
assert (N.items["dmBlo"][0], N.items["dmBhi"][0]) == ("0.27", "0.33")

# =========================================================================== 3. worked calculations, Re-1200 flow
g0 = V4.loc["D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200"]
gk = V4.loc["D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200"]
gm = V4.loc["D_rig_GEN_k100_mu150_p000_gen_eqQ_Re1200"]
w8, w12, w16 = (V2.loc[f"B4_rig_water_p000_mB_Re{r}"] for r in (800, 1200, 1600))
assert (g0.k_ratio, g0.mu_ratio, gk.k_ratio, gk.mu_ratio, gm.k_ratio, gm.mu_ratio) == (1.0, 1.0, 1.1, 1.0, 1.0, 1.5)
src0 = "V4 block D, case D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200"
srck = "V4 block D, case D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200"
srcm = "V4 block D, case D_rig_GEN_k100_mu150_p000_gen_eqQ_Re1200"
srcw = "V2 block B4, case B4_rig_water_p000_mB_Re"
# --- a, from two conductivities
a = np.log(gk.h_W_m2K / g0.h_W_m2K) / np.log(1.1)
assert abs(a - RL.a[1200]) < 1e-12
N.put("dmWhGen", f"{g0.h_W_m2K:.2f}", f"{src0}, column h_W_m2K")
N.put("dmWhK", f"{gk.h_W_m2K:.2f}", f"{srck}, column h_W_m2K")
N.put("dmWhKratio", f"{gk.h_W_m2K / g0.h_W_m2K:.4f}", "ratio of the two values of h above")
N.put("dmWlnHk", f"{np.log(gk.h_W_m2K / g0.h_W_m2K):.5f}", "natural logarithm of the ratio above")
N.put("dmWlnK", f"{np.log(1.1):.5f}", "natural logarithm of 1.1")
N.put("dmWa", f"{a:.4f}", "a08_rule.csv, Re-1200 flow, column a (repeated here from the two runs)")
near(N.items["dmWhKratio"][0], round(gk.h_W_m2K, 2) / round(g0.h_W_m2K, 2))
near(N.items["dmWa"][0], round(np.log(gk.h_W_m2K / g0.h_W_m2K), 5) / round(np.log(1.1), 5))
N.put("dmWhWater", f"{w12.h_W_m2K:.2f}", f"{srcw}1200, column h_W_m2K")
# --- c and d, from two viscosities
c = np.log(gm.h_W_m2K / g0.h_W_m2K) / np.log(1.5)
d = np.log(gm.pump_W / g0.pump_W) / np.log(1.5)
assert abs(c - RL.c_mu15[1200]) < 1e-12 and abs(d - RL.d_mu15[1200]) < 1e-12
vdot = g0.mdot_nf / g0.rho_nf
assert abs(g0.dP_Pa * vdot / g0.pump_W - 1) < 1e-6 and abs(gm.dP_Pa * gm.mdot_nf / gm.rho_nf / gm.pump_W - 1) < 1e-6
N.put("dmWhMu", f"{gm.h_W_m2K:.2f}", f"{srcm}, column h_W_m2K")
# The ratio and its logarithm are printed as the two printed values of h (two decimals) give them, 0.99466 and -0.00535,
# so that each printed step repeats on a calculator; with all digits of the run table they are 0.99465 and -0.00536.
# The exponent c is the same to its four decimals either way.
rat_mu = round(gm.h_W_m2K, 2) / round(g0.h_W_m2K, 2)
ln_mu = np.log(round(rat_mu, 5))
assert abs(rat_mu - gm.h_W_m2K / g0.h_W_m2K) < 2e-5 and abs(ln_mu - np.log(gm.h_W_m2K / g0.h_W_m2K)) < 2e-5
N.put("dmWhMuRatio", f"{rat_mu:.5f}", "ratio of h of the run with 1.5 times the viscosity to the run above, from the two values as printed (two decimals)")
N.put("dmWlnHmu", fx(ln_mu, 5), "natural logarithm of the ratio above as printed (five decimals)")
N.put("dmWlnMu", f"{np.log(1.5):.5f}", "natural logarithm of 1.5")
N.put("dmWc", fx(c, 4), "a08_rule.csv, Re-1200 flow, column c_mu15 (repeated here from the two runs)")
assert f"{float(N.items['dmWhMu'][0]) / float(N.items['dmWhGen'][0]):.5f}" == N.items["dmWhMuRatio"][0]
assert fx(np.log(float(N.items["dmWhMuRatio"][0])), 5) == N.items["dmWlnHmu"][0]
assert fx(round(ln_mu, 5) / round(np.log(1.5), 5), 4) == N.items["dmWc"][0]          # the printed chain gives the printed c
N.put("dmWvdot", f"{vdot * 1e6:.4f}", f"{src0}, mdot_nf / rho_nf, in cm3/s")
N.put("dmWvdotLmin", f"{vdot * 6e4:.3f}", f"{src0}, mdot_nf / rho_nf, in L/min")
N.put("dmWdpGen", f"{g0.dP_Pa:.3f}", f"{src0}, column dP_Pa")
N.put("dmWdpMu", f"{gm.dP_Pa:.3f}", f"{srcm}, column dP_Pa")
N.put("dmWpGen", f"{g0.pump_W * 1e6:.2f}", f"{src0}, column pump_W, in microwatt")
N.put("dmWpMu", f"{gm.pump_W * 1e6:.2f}", f"{srcm}, column pump_W, in microwatt")
near(N.items["dmWpGen"][0], round(g0.dP_Pa, 3) * round(vdot * 1e6, 4))
near(N.items["dmWpMu"][0], round(gm.dP_Pa, 3) * round(vdot * 1e6, 4))
N.put("dmWpRatio", f"{gm.pump_W / g0.pump_W:.4f}", "ratio of the two pumping powers above")
N.put("dmWlnP", f"{np.log(gm.pump_W / g0.pump_W):.5f}", "natural logarithm of the ratio above")
N.put("dmWd", f"{d:.4f}", "a08_rule.csv, Re-1200 flow, column d_mu15 (repeated here from the two runs)")
near(N.items["dmWpRatio"][0], round(gm.pump_W * 1e6, 2) / round(g0.pump_W * 1e6, 2))
near(N.items["dmWd"][0], round(np.log(gm.pump_W / g0.pump_W), 5) / round(np.log(1.5), 5))
# --- beta, from two water flows (the segment towards higher pumping power)
beta = np.log(w16.h_W_m2K / w12.h_W_m2K) / np.log(w16.pump_W / w12.pump_W)
assert abs(beta - RL.beta_used[1200]) < 1e-9
N.put("dmWhWaterHi", f"{w16.h_W_m2K:.2f}", f"{srcw}1600, column h_W_m2K")
N.put("dmWpWater", f"{w12.pump_W * 1e6:.2f}", f"{srcw}1200, column pump_W, in microwatt")
N.put("dmWpWaterHi", f"{w16.pump_W * 1e6:.2f}", f"{srcw}1600, column pump_W, in microwatt")
N.put("dmWhWratio", f"{w16.h_W_m2K / w12.h_W_m2K:.4f}", "ratio of h of water, Re 1600 to Re 1200")
N.put("dmWpWratio", f"{w16.pump_W / w12.pump_W:.4f}", "ratio of the pumping power of water, Re 1600 to Re 1200")
N.put("dmWlnHw", f"{np.log(round(w16.h_W_m2K / w12.h_W_m2K, 4)):.5f}", "natural logarithm of the printed ratio of h above")
N.put("dmWlnPw", f"{np.log(round(w16.pump_W / w12.pump_W, 4)):.5f}", "natural logarithm of the printed ratio of pumping power above")
N.put("dmWbeta", f"{beta:.4f}", "a08_rule.csv, Re-1200 flow, column beta_used (repeated here from the two runs)")
near(N.items["dmWpWratio"][0], round(w16.pump_W * 1e6, 2) / round(w12.pump_W * 1e6, 2))
near(N.items["dmWhWratio"][0], round(w16.h_W_m2K, 2) / round(w12.h_W_m2K, 2))
near(N.items["dmWbeta"][0], round(np.log(w16.h_W_m2K / w12.h_W_m2K), 5) / round(np.log(w16.pump_W / w12.pump_W), 5))
N.put("dmWdoubling", f"{100 * (2 ** RL.beta_used[400] - 1):.0f}", "2^beta - 1 with beta of the Re-400 flow, a08_rule.csv")
N.put("dmWdoublingHi", f"{100 * (2 ** RL.beta_used[2000] - 1):.0f}", "2^beta - 1 with beta of the Re-2000 flow, a08_rule.csv")
# --- m at the Re-1200 flow
m = a / (beta * d - c)
assert abs(m - RL.m_mu15[1200]) < 1e-9
N.put("dmWbetaD", f"{beta * d:.4f}", "product of beta and d above")
N.put("dmWdenom", f"{beta * d - c:.4f}", "beta d minus c, from the values above")
N.put("dmWm", f"{m:.2f}", "a08_rule.csv, Re-1200 flow, column m_mu15 (repeated here from the four exponents)")
near(N.items["dmWbetaD"][0], round(beta, 4) * round(d, 4))
near(N.items["dmWdenom"][0], round(beta * d, 4) - round(c, 4))
near(N.items["dmWm"][0], round(a, 4) / round(beta * d - c, 4))
# --- b and k_eff for TiO2 at 15 %
b1 = np.log(w12.h_W_m2K / w8.h_W_m2K) / np.log(w12.mdot_nf / w8.mdot_nf)
b2 = np.log(w16.h_W_m2K / w12.h_W_m2K) / np.log(w16.mdot_nf / w12.mdot_nf)
assert abs(0.5 * (b1 + b2) - B[1200]) < 1e-9
N.put("dmWhWaterLo", f"{w8.h_W_m2K:.2f}", f"{srcw}800, column h_W_m2K")
for nm, w_ in (("Lo", w8), ("", w12), ("Hi", w16)):
    N.put(f"dmWmdot{nm}", f"{w_.mdot_nf * 1e3:.3f}", f"{srcw}{int(w_.Re)}, column mdot_nf, in g/s")
N.put("dmWbOne", f"{b1:.4f}", "slope of ln h against ln mdot, water Re 800 to 1200")
N.put("dmWbTwo", f"{b2:.4f}", "slope of ln h against ln mdot, water Re 1200 to 1600")
N.put("dmWb", f"{B[1200]:.4f}", "mean of the two slopes above (b_at of a08_loading_design_map.py)")
N.put("dmWbOverA", f"{B[1200] / a:.4f}", "b divided by a, Re-1200 flow")
near(N.items["dmWbOne"][0], np.log(round(w12.h_W_m2K, 2) / round(w8.h_W_m2K, 2)) / np.log(round(w12.mdot_nf * 1e3, 3) / round(w8.mdot_nf * 1e3, 3)))
near(N.items["dmWbTwo"][0], np.log(round(w16.h_W_m2K, 2) / round(w12.h_W_m2K, 2)) / np.log(round(w16.mdot_nf * 1e3, 3) / round(w12.mdot_nf * 1e3, 3)))
near(N.items["dmWbOverA"][0], round(B[1200], 4) / round(a, 4))
t15 = TT[(TT.phi_pct == 15.0) & (TT.rule == "brinkman") & (TT.water_Re == 1200)].iloc[0]
r15 = V4.loc[t15.case_id]
ap15 = AP[(AP.fluid == "TiO2 15 % brinkman") & (AP.water_Re == 1200)].iloc[0]
keff = t15.k_r * (t15.rho_r * t15.cp_r) ** (B[1200] / a)
assert abs(keff - ap15.k_eff) < 1e-9
src15 = f"V4 block T, case {t15.case_id}"
N.put("dmWkr", f"{t15.k_r:.4f}", f"a08_T.csv, 15 % brinkman, Re-1200 flow, column k_r ({src15}, k_nf over water's)")
N.put("dmWrhor", f"{t15.rho_r:.4f}", "a08_T.csv, 15 % brinkman, Re-1200 flow, column rho_r")
N.put("dmWcpr", f"{t15.cp_r:.4f}", "a08_T.csv, 15 % brinkman, Re-1200 flow, column cp_r")
N.put("dmWrc", f"{t15.rho_r * t15.cp_r:.4f}", "product of the density and specific-heat ratios above")
N.put("dmWrcPow", f"{(t15.rho_r * t15.cp_r) ** (B[1200] / a):.4f}", "(rho c_p)_r to the power b/a")
N.put("dmWkeff", f"{keff:.3f}", "a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column k_eff")
near(N.items["dmWrc"][0], round(t15.rho_r, 4) * round(t15.cp_r, 4))
near(N.items["dmWrcPow"][0], round(t15.rho_r * t15.cp_r, 4) ** round(B[1200] / a, 4))
near(N.items["dmWkeff"][0], round(t15.k_r, 4) * round((t15.rho_r * t15.cp_r) ** (B[1200] / a), 4))
# --- the rule applied to that run, and the solved result beside it
N.put("dmWbreak", f"{ap15.mu_breakeven_rule:.1f}", "a08_apply_rule.csv, TiO2 15 % brinkman, Re-1200 flow, column mu_breakeven_rule")
near(N.items["dmWbreak"][0], round(keff, 3) ** round(m, 2))
N.put("dmWmur", f"{t15.mu_r:.3f}", "a08_T.csv, 15 % brinkman, Re-1200 flow, column mu_r")
assert ap15.rule_says == "gain" and t15.mu_r < ap15.mu_breakeven_rule
hw_at = t15.h / (1 + t15.dh_eqW / 100)
assert abs(hw_at - w12.h_W_m2K * (r15.pump_W / w12.pump_W) ** beta) < 1e-6      # the Re 1200 to 1600 segment of water
N.put("dmWhNf", f"{r15.h_W_m2K:.2f}", f"{src15}, column h_W_m2K")
N.put("dmWpNf", f"{r15.pump_W * 1e6:.2f}", f"{src15}, column pump_W, in microwatt")
N.put("dmWpNfRatio", f"{r15.pump_W / w12.pump_W:.4f}", "a08_T.csv, 15 % brinkman, Re-1200 flow, column W_r")
N.put("dmWpNfPow", f"{(r15.pump_W / w12.pump_W) ** beta:.4f}", "the pumping-power ratio above to the power beta")
N.put("dmWhWaterAt", f"{hw_at:.1f}", "a08_T.csv, 15 % brinkman, Re-1200 flow: h / (1 + dh_eqW/100), water at the fluid's pumping power")
N.put("dmWgain", sg(t15.dh_eqW, 1), "a08_T.csv, 15 % brinkman, Re-1200 flow, column dh_eqW")
N.put("dmWmuPowD", f"{t15.mu_r ** d:.2f}", "mu_r to the power d, from the values above")
near(N.items["dmWpNfRatio"][0], round(r15.pump_W * 1e6, 2) / round(w12.pump_W * 1e6, 2))
near(N.items["dmWpNfPow"][0], round(r15.pump_W / w12.pump_W, 4) ** round(beta, 4))
near(N.items["dmWhWaterAt"][0], round(w12.h_W_m2K, 2) * round((r15.pump_W / w12.pump_W) ** beta, 4))
near(N.items["dmWgain"][0], 100 * (round(r15.h_W_m2K, 2) / round(hw_at, 1) - 1))
assert N.items["dmWgain"][0] == N.items["dmEwDFifteenC"][0]
# the clumped fluid at 15 %: solved at the Re-800 flow, not solved at the Re-1200 flow
c8 = AP[(AP.fluid == "TiO2 15 % kd_agg3") & (AP.water_Re == 800)].iloc[0]
c12 = AP[(AP.fluid == "TiO2 15 % kd_agg3") & (AP.water_Re == 1200)].iloc[0]
assert c8.rule_says == "no gain" and c8.solved_dh_eqW < 0 and c12.rule_says == "no gain" and c12.solved_dh_eqW != c12.solved_dh_eqW
N.put("dmClumpMuB", f"{c8.mu_r:.2f}", "a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-800 flow, column mu_r")
N.put("dmClumpBreakB", f"{c8.mu_breakeven_rule:.2f}", "a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-800 flow, column mu_breakeven_rule")
N.put("dmClumpMuC", f"{c12.mu_r:.2f}", "a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-1200 flow, column mu_r")
N.put("dmClumpPowerC", f"{TT[(TT.phi_pct == 15.0) & (TT.rule == 'kd_agg3') & (TT.water_Re == 1200)].W_over_water_max.iloc[0]:.1f}",
      "a08_T.csv, 15 % kd_agg3, Re-1200 flow, column W_over_water_max")
c4 = AP[(AP.fluid == "TiO2 15 % kd_agg3") & (AP.water_Re == 400)].iloc[0]
assert c4.rule_says == "gain" and c4.solved_dh_eqW > 0
N.put("dmClumpMuA", f"{c4.mu_r:.2f}", "a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-400 flow, column mu_r")
N.put("dmClumpBreakA", f"{c4.mu_breakeven_rule:.1f}", "a08_apply_rule.csv, TiO2 15 % kd_agg3, Re-400 flow, column mu_breakeven_rule")

# =========================================================================== 4. the rule tested on the solved cases
tested = AP[AP.solved_dh_eqW.notna()]
assert len(tested) == 49 and (tested.agrees == "yes").all()
nT, nP = int(tested.fluid.str.startswith("TiO2 ").sum()), int((~tested.fluid.str.startswith("TiO2 ")).sum())
assert (nT, nP) == (37, 12)
N.put("dmCellsTested", len(tested), "a08_apply_rule.csv, rows with a solved equal-pumping-power result; column agrees is yes in all")
N.put("dmCellsTestedT", nT, "a08_apply_rule.csv, tested rows of block T")
N.put("dmCellsTestedP", nP, "a08_apply_rule.csv, tested rows of the project's fluids at 0.6 %")
ROWS = (("OneD", "TiO2 1 % brinkman"), ("OneC", "TiO2 1 % kd_agg3"), ("FiveD", "TiO2 5 % brinkman"),
        ("FiveC", "TiO2 5 % kd_agg3"), ("TenD", "TiO2 10 % brinkman"), ("TenC", "TiO2 10 % kd_agg3"),
        ("FifteenD", "TiO2 15 % brinkman"), ("FifteenC", "TiO2 15 % kd_agg3"), ("TiA", "TiO2_0p6 set A"),
        ("TiB", "TiO2_0p6 set B"), ("HybA", "HYB_WA_TiO2 set A"), ("HybB", "HYB_WA_TiO2 set B"),
        ("AshA", "WA_0p6 set A"), ("AshB", "WA_0p6 set B"))
a12 = AP[AP.water_Re == 1200].set_index("fluid")


def fbe(v):
    return f"{v:.3f}" if v < 1.2 else (f"{v:.2f}" if v < 5 else f"{v:.1f}")


for tag, fl in ROWS:
    r = a12.loc[fl]
    s = f"a08_apply_rule.csv, {fl}, Re-1200 flow, column "
    N.put(f"dmRt{tag}Keff", f"{r.k_eff:.3f}", s + "k_eff")
    N.put(f"dmRt{tag}Mu", f"{r.mu_r:.3f}" if r.mu_r < 2 else f"{r.mu_r:.2f}", s + "mu_r")
    N.put(f"dmRt{tag}Be", fbe(r.mu_breakeven_rule), s + "mu_breakeven_rule")
    N.put(f"dmRt{tag}Says", "yes" if r.rule_says == "gain" else "no", s + "rule_says")
    nd = 1 if fl.startswith("TiO2 ") and float(fl.split()[1]) > 2 else 2
    N.put(f"dmRt{tag}Dh", sg(r.solved_dh_eqW, nd) if r.solved_dh_eqW == r.solved_dh_eqW else "not solved", s + "solved_dh_eqW")
assert N.items["dmRtFifteenCDh"][0] == "not solved"
# the project's fluids at the other flow solved in range (Re-400 flow): used in the text on the hybrid under Set A
a4 = AP[AP.water_Re == 400].set_index("fluid")
N.put("dmHybADhA", sg(a4.loc["HYB_WA_TiO2 set A", "solved_dh_eqW"]), "a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-400 flow, column solved_dh_eqW")
N.put("dmHybABeA", f"{a4.loc['HYB_WA_TiO2 set A', 'mu_breakeven_rule']:.3f}", "a08_apply_rule.csv, HYB_WA_TiO2 set A, Re-400 flow, column mu_breakeven_rule")
assert a4.loc["HYB_WA_TiO2 set A", "rule_says"] == "gain" and a12.loc["HYB_WA_TiO2 set A", "rule_says"] == "no gain"

# =========================================================================== 5. what the rule means for a designer
for kr, tag in ((1.1, "Ten"), (1.2, "Twenty")):
    N.put(f"dmAllow{tag}Lo", f"{kr ** RL.m_mu15[2000]:.1f}", f"{kr} to the power m of the Re-2000 flow, a08_rule.csv column m_mu15")
    N.put(f"dmAllow{tag}Hi", f"{kr ** RL.m_mu15[400]:.1f}", f"{kr} to the power m of the Re-400 flow, a08_rule.csv column m_mu15")
assert [N.items[k][0] for k in ("dmAllowTenLo", "dmAllowTenHi", "dmAllowTwentyLo", "dmAllowTwentyHi")] == ["1.6", "1.9", "2.5", "3.5"]
sa = AP[AP.fluid.str.endswith("set A")]
assert sa.mu_r.min() > 1.0695 and sa.mu_r.max() < 1.0715
N.put("dmSetAmu", f"{sa.mu_r.mean():.2f}", "a08_apply_rule.csv, the three fluids at 0.6 % under Set A, column mu_r (all flows)")
pk = AP[~AP.fluid.str.startswith("TiO2 ")]
N.put("dmProjKeffLo", f"{pk.k_eff.min():.3f}", "a08_apply_rule.csv, the project's fluids at 0.6 %, smallest k_eff")
N.put("dmProjKeffHi", f"{pk.k_eff.max():.3f}", "a08_apply_rule.csv, the project's fluids at 0.6 %, largest k_eff")
N.put("dmPerKlo", f"{RL.a[2000]:.2f}", "a08_rule.csv, Re-2000 flow, column a (per cent of h per 1 % of conductivity)")
N.put("dmPerKhi", f"{RL.a[400]:.2f}", "a08_rule.csv, Re-400 flow, column a (per cent of h per 1 % of conductivity)")

# =========================================================================== 6. further numbers of the text
N.put("dmMuFactor", f"{t12.loc[(15.0, 'kd_agg3')].mu_r / t12.loc[(15.0, 'brinkman')].mu_r:.1f}",
      "a08_T.csv, 15 %, Re-1200 flow, mu_r of kd_agg3 over mu_r of brinkman")
N.put("dmWhKPct", f"{100 * (gk.h_W_m2K / g0.h_W_m2K - 1):.1f}", "the ratio of h of Calculation a, minus 1, per cent")
N.put("dmWhMuPct", f"{100 * (1 - gm.h_W_m2K / g0.h_W_m2K):.1f}", "1 minus the ratio of h of Calculation c, per cent")
N.put("dmWpPct", f"{100 * (gm.pump_W / g0.pump_W - 1):.0f}", "the ratio of pumping power of Calculation d, minus 1, per cent")
N.put("dmWdoublingC", f"{100 * (2 ** beta - 1):.0f}", "2^beta - 1 with beta of the Re-1200 flow, per cent")
# the law h ~ k^a (rho c_p)^b mu^c against the solved change of the project's fluids at equal volumetric flow
# (the test of analysis A07, Section 5; a07_report.txt gives 0.043 as the largest difference)
BSs = pd.read_csv(f"{G}/a06_bases.csv")
ev = BSs[BSs.basis == "equal volumetric flow"]
law = [100 * (r_.k_ratio ** RL.a[r_.water_Re] * (r_.rho_ratio * r_.cp_ratio) ** B[r_.water_Re]
              * r_.mu_ratio ** RL.c_mu15[r_.water_Re] - 1) - r_.dh for _, r_ in ev.iterrows()]
assert len(law) == 18 and f"{max(abs(x) for x in law):.3f}" == "0.043"
assert any("largest |law - solved|: 0.043" in l for l in open(f"{G}/a07_report.txt"))
N.put("dmLawCells", len(law), "a06_bases.csv, rows of the basis equal volumetric flow (three fluids, two sets, three flows)")
N.put("dmLawGap", f"{max(abs(x) for x in law):.2f}",
      "a06_bases.csv with a08_rule.csv: largest |100 (k_r^a (rho c_p)_r^b mu_r^c - 1) - dh|, 18 cells (a07_report.txt: 0.043)")
tiA, hyA = a12.loc["TiO2_0p6 set A"], a12.loc["HYB_WA_TiO2 set A"]
N.put("dmMarginMax", f"{100 * max(abs(tiA.mu_r / tiA.mu_breakeven_rule - 1), abs(hyA.mu_r / hyA.mu_breakeven_rule - 1)):.1f}",
      "a08_apply_rule.csv, Re-1200 flow, TiO2 and hybrid under Set A: larger |mu_r / mu_breakeven_rule - 1|, per cent")
N.put("dmRhoFifteen", f"{t15.rho_r:.2f}", "a08_T.csv, 15 % brinkman, Re-1200 flow, column rho_r")
N.put("dmWrFifteen", f"{t15.W_r:.2f}", "a08_T.csv, 15 % brinkman, Re-1200 flow, column W_r")
near(N.items["dmWmuPowD"][0], round(t15.mu_r, 3) ** round(d, 4))

bm = pd.read_csv(f"{G}/a02_block_M.csv")
rmove = bm[bm.fluid.str.startswith("ratio")].change_pct.abs().max()
assert rmove < 0.001
N.put("dmRatioMove", "0.001", f"a02_block_M.csv, rows of the ratio to water, column change_pct: largest magnitude {rmove:.5f}, below 0.001")
N.put("dmOnePct", f"{100 * (1.01 ** m - 1):.1f}", "1.01 to the power m of the Re-1200 flow, minus 1, per cent (a08_rule.csv, m_mu15)")
N.put("dmOnePctLo", f"{100 * (1.01 ** RL.m_mu15[2000] - 1):.1f}", "1.01 to the power m of the Re-2000 flow, minus 1, per cent (a08_rule.csv, m_mu15)")
N.put("dmOnePctHi", f"{100 * (1.01 ** RL.m_mu15[400] - 1):.1f}", "1.01 to the power m of the Re-400 flow, minus 1, per cent (a08_rule.csv, m_mu15)")

N.write("s8_08")
if "--numbers" in sys.argv:
    sys.exit(0)

# =========================================================================== Figure: TiO2 from 1 to 15 %
from matplotlib.lines import Line2D  # noqa: E402

GREY = "#4B5563"
fig, axs = plt.subplots(2, 1, figsize=(118 * MM, 132 * MM), sharex=True)     # Word layout: 118 mm wide
fig.subplots_adjust(left=0.115, right=0.975, bottom=0.075, top=0.98, hspace=0.1)
STY = {"brinkman": dict(color=SETB, marker="D", ms=3.6, ls="-", band="#CFE0F6"),
       "kd_agg3": dict(color=GREY, marker="s", ms=3.4, ls=(0, (4, 2)), band="#DADDE2")}
x = np.array(LOADS)
for ax, col, ttl in ((axs[0], "dh_eqV", "equal volumetric flow"), (axs[1], "dh_eqW", "equal pumping power")):
    for rule in ("kd_agg3", "brinkman"):
        st = STY[rule]
        g = TT[(TT.rule == rule) & TT.in_range] if col == "dh_eqW" else TT[TT.rule == rule]
        lo = g.groupby("phi_pct")[col].min().reindex(LOADS).values
        hi = g.groupby("phi_pct")[col].max().reindex(LOADS).values
        top = TT[(TT.rule == rule) & (TT.water_Re == 400)].set_index("phi_pct")[col].reindex(LOADS).values
        assert np.allclose(hi, top)                           # the largest value is always that of the Re-400 flow
        ax.fill_between(x, lo, hi, color=st["band"], lw=0, alpha=0.85, zorder=1)
        ax.plot(x, lo, color=st["color"], lw=0.6, ls=st["ls"], zorder=2)
        ax.plot(x, top, color=st["color"], lw=1.2, ls=st["ls"], marker=st["marker"], ms=st["ms"], mfc=st["color"],
                mec="white", mew=0.5, zorder=3)
    ax.axhline(0, color=INK, lw=0.6, zorder=0)
    ax.set_ylabel(r"change in $h$ against water, \%")
    hgrid(ax)
    ax.text(0.03, 0.955, ttl, transform=ax.transAxes, ha="left", va="top", fontsize=9, color=INK)
axs[0].set_ylim(-1, 39.5)
axs[0].set_yticks([0, 10, 20, 30])
axs[1].set_ylim(-4, 30.5)
axs[1].set_yticks([0, 10, 20])
axs[1].set_xticks(LOADS)
axs[1].set_xticklabels(["1", "2", "5", "10", "15"])
axs[1].set_xlim(0.2, 15.9)
axs[1].set_xlabel(r"TiO$_2$ loading, vol\,\%")
h_ = [Line2D([0], [0], color=SETB, lw=1.2, marker="D", ms=3.6, mec="white", mew=0.5),
      Line2D([0], [0], color=GREY, lw=1.2, ls=(0, (4, 2)), marker="s", ms=3.4, mec="white", mew=0.5)]
axs[0].legend(h_, ["dispersed viscosity (Brinkman)", "clumped viscosity (aggregates)"], loc="upper left",
              bbox_to_anchor=(0.01, 0.885), handlelength=2.6, borderaxespad=0.2, labelspacing=0.3)
axs[0].text(14.4, 35.6, "Re-400 flow", ha="right", va="center", fontsize=9, color=MUTE)
axs[0].annotate("Re-2000 flow", xy=(13.2, 21.3), xytext=(15.4, 13.5), ha="right", va="top", fontsize=9, color=MUTE,
                arrowprops=dict(arrowstyle="-", lw=0.4, color=MUTE, shrinkA=1, shrinkB=1))
axs[0].text(6.6, 4.0, "marked line: lowest flow\nshading: down to the highest flow", ha="left", va="center",
            fontsize=9, color=MUTE, linespacing=1.2)
axs[1].text(14.4, 28.4, "Re-400 flow", ha="right", va="center", fontsize=9, color=MUTE)
axs[1].annotate("Re-1600 flow", xy=(13.2, 17.9), xytext=(15.4, 13.6), ha="right", va="top", fontsize=9, color=MUTE,
                arrowprops=dict(arrowstyle="-", lw=0.4, color=MUTE, shrinkA=1, shrinkB=1))
axs[1].text(10.0, 8.0, "3 of 5 flows\nsolved", ha="center", va="bottom", fontsize=9, color=GREY, linespacing=1.15)
axs[1].text(15.35, 4.2, "2 of 5 flows\nsolved", ha="right", va="bottom", fontsize=9, color=GREY, linespacing=1.15)
axs[1].text(0.75, 25.3, "shading: down to the highest flow\nat which water could be read\nat the fluid's pumping power",
            ha="left", va="top", fontsize=9, color=MUTE, linespacing=1.2)
panel(axs[0], "a", x=-0.085, y=0.95)
panel(axs[1], "b", x=-0.085, y=0.95)
save(fig, "fig8_loading")

# =========================================================================== Figure: the break-even map
FAV, WEDGE = "#E7EEF8", "#C9D8EE"
WB = dict(fc="white", ec="none", alpha=0.8, pad=0.8)
# Word layout: (a) on top with its legend at the right; (b) below with its legend and note at the right
FHM = 168.0
def mbox(x0, y0, w, h):
    return [x0 / 145.0, y0 / FHM, w / 145.0, h / FHM]
fig = plt.figure(figsize=(WIDE, FHM * MM))
ax = fig.add_axes(mbox(15, 87, 74, 77))
kk = np.linspace(0.97, 1.47, 400)
LS = {400: "-", 1200: (0, (5, 1.6, 1, 1.6)), 2000: (0, (4, 2))}
lo, hi = kk ** RL.m_mu15[2000], kk ** RL.m_mu15[400]
ax.fill_between(kk, 0.5, np.minimum(lo, hi), color=FAV, lw=0, zorder=0)
ax.fill_between(kk, np.minimum(lo, hi), np.maximum(lo, hi), color=WEDGE, lw=0, zorder=0)
for re_ in (400, 1200, 2000):
    ax.plot(kk, kk ** RL.m_mu15[re_], color=BRAND, lw=1.0, ls=LS[re_], zorder=1,
            label=r"Re-%d flow: $\mu_r = k_\mathrm{eff}^{\,%.2f}$" % (re_, RL.m_mu15[re_]))
bb = BE[BE.mu_breakeven.notna()]
ax.plot(bb.k_r, bb.mu_breakeven, ls="none", marker="o", ms=4.6, mfc="white", mec=INK, mew=0.9, zorder=4,
        label="generic fluid: break-even\nread between two solved\nviscosities")
for rule, lbl in (("brinkman", r"TiO$_2$ 1 to 15\,\%, dispersed"), ("kd_agg3", r"TiO$_2$ 1 to 15\,\%, clumped")):
    st = STY[rule]
    d_ = AP[(AP.fluid.str.endswith(rule)) & (AP.water_Re == 1200)].copy()
    d_["phi"] = [float(f.split()[1]) for f in d_.fluid]
    d_ = d_.sort_values("phi")
    ax.plot([1.0] + list(d_.k_eff), [1.0] + list(d_.mu_r), color=st["color"], lw=1.0, ls=st["ls"], zorder=2)
    ax.plot(d_.k_eff, d_.mu_r, ls="none", marker=st["marker"], ms=st["ms"] + 0.4, mfc=st["color"], mec="white", mew=0.5,
            zorder=5, label=lbl)
    for _, r_ in d_.iterrows():
        if r_.phi < 5:
            continue
        if rule == "brinkman":
            if r_.phi == 5:                 # Word copy: above the point, clear of the 'area of (b)' label
                ax.text(r_.k_eff, r_.mu_r * 1.06, r"%g\,\%%" % r_.phi, ha="center", va="bottom", fontsize=9, color=SETB)
            else:
                ax.text(r_.k_eff, r_.mu_r / 1.07, r"%g\,\%%" % r_.phi, ha="center", va="top", fontsize=9, color=SETB)
        else:
            if r_.phi == 15:                # Word copy: level with the point, above the Re-1200 line
                ax.text(r_.k_eff + 0.007, r_.mu_r, r"%g\,\%%" % r_.phi, ha="left", va="center", fontsize=9, color=GREY)
            else:
                ax.text(r_.k_eff + 0.008, r_.mu_r / 1.03, r"%g\,\%%" % r_.phi, ha="left", va="top", fontsize=9, color=GREY)
ax.set_yscale("log")
ax.set_xlim(0.985, 1.455)
ax.set_ylim(0.93, 13.5)
ax.set_yticks([1, 1.5, 2, 3, 4, 6, 8, 10])
ax.set_yticklabels(["1", "1.5", "2", "3", "4", "6", "8", "10"])
ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax.set_xlabel(r"effective conductivity ratio, $k_\mathrm{eff} = k_r\,(\rho c_p)_r^{\,b/a}$")
ax.set_ylabel(r"viscosity ratio, $\mu_r$")
ax.text(1.345, 2.05, "outperforms water\nat equal pumping power", fontsize=9, color=BRAND, ha="center", va="center",
        linespacing=1.2)
ax.text(1.1, 4.6, "does not outperform water\nat equal pumping power", fontsize=9, color=MUTE, ha="center",
        va="center", linespacing=1.2)
ax.annotate("clumped, 15\\,\\%%:\n%s\\,\\%% at the Re-400 flow,\n%s\\,\\%% at the Re-800 flow" % (
    N.items["dmEwCFifteenA"][0], N.items["dmEwCFifteenB"][0].replace(r"\ensuremath{-}", "$-$")),
    xy=(1.39, 7.8), xytext=(1.345, 10.2), ha="right", va="center", fontsize=9, color=GREY, linespacing=1.2,
    arrowprops=dict(arrowstyle="-", lw=0.4, color=GREY, shrinkA=2, shrinkB=3))
ax.add_patch(matplotlib.patches.Rectangle((0.9945, 0.99), 0.024, 0.1, fill=False, ec=INK, lw=0.5, zorder=6))
ax.annotate("area of (b)", xy=(1.0185, 0.995), xytext=(1.052, 0.975), fontsize=9, ha="left", va="center", color=MUTE,
            arrowprops=dict(arrowstyle="-", lw=0.4, color=MUTE, shrinkA=1, shrinkB=0))
h_, l_ = ax.get_legend_handles_labels()
ax.legend(h_, l_, loc="upper left", bbox_to_anchor=(1.03, 1.0), handlelength=2.2, handletextpad=0.5, labelspacing=0.5,
          borderaxespad=0, title="break-even at equal\npumping power", title_fontsize=9, alignment="left")
panel(ax, "a", x=-0.1, y=1.01)

axz = fig.add_axes(mbox(15, 17, 74, 54))
kz = np.linspace(0.99, 1.03, 200)
lo, hi = kz ** RL.m_mu15[2000], kz ** RL.m_mu15[400]
axz.fill_between(kz, 0.9, np.minimum(lo, hi), color=FAV, lw=0, zorder=0)
axz.fill_between(kz, np.minimum(lo, hi), np.maximum(lo, hi), color=WEDGE, lw=0, zorder=0)
for re_ in (400, 1200, 2000):
    axz.plot(kz, kz ** RL.m_mu15[re_], color=BRAND, lw=1.0, ls=LS[re_], zorder=1)
PL = {"TiO2_0p6": r"TiO$_2$", "HYB_WA_TiO2": "hybrid", "WA_0p6": "palm ash"}
#        label position (x, y), alignment, and whether a leader is drawn
OFF = {("TiO2_0p6", "A"): ((1.0201, 1.0590), "right", "center", True),
       ("HYB_WA_TiO2", "A"): ((1.0098, 1.0865), "right", "center", True),
       ("WA_0p6", "A"): ((1.0066, 1.0770), "right", "center", True),
       ("TiO2_0p6", "B"): ((1.0140, 1.0115), "center", "top", False),
       ("HYB_WA_TiO2", "B"): ((1.0066, 1.0215), "left", "center", False),
       ("WA_0p6", "B"): ((0.9952, 1.0335), "left", "center", False)}
for fl, r_ in a12.iterrows():
    if fl.startswith("TiO2 "):
        continue
    nm, st_ = fl.split(" set ")
    col, mk = (SETA, "o") if st_ == "A" else (SETB, "D")
    axz.plot([r_.k_eff], [r_.mu_r], ls="none", marker=mk, ms=4.8 if mk == "o" else 4.4, mfc=col, mec="white", mew=0.5,
             zorder=5)
    (tx, ty), ha, va, lead = OFF[(nm, st_)]
    txt = "%s %s\\,\\%%" % (PL[nm], sg(r_.solved_dh_eqW).replace(r"\ensuremath{-}", "$-$"))
    if lead:
        axz.annotate(txt, xy=(r_.k_eff, r_.mu_r), xytext=(tx, ty), ha=ha, va=va, fontsize=9, color=col, zorder=6,
                     bbox=WB, arrowprops=dict(arrowstyle="-", lw=0.4, color=col, shrinkA=1, shrinkB=3))
    else:
        axz.text(tx, ty, txt, ha=ha, va=va, fontsize=9, color=col, zorder=6)
axz.set_xlim(0.9945, 1.0205)
axz.set_ylim(0.99, 1.092)
axz.set_xticks([0.995, 1.0, 1.005, 1.01, 1.015, 1.02])
axz.set_xticklabels(["0.995", "1.000", "1.005", "1.010", "1.015", "1.020"])
axz.set_yticks([1.0, 1.02, 1.04, 1.06, 1.08])
axz.set_xlabel(r"effective conductivity ratio, $k_\mathrm{eff}$")
axz.set_ylabel(r"viscosity ratio, $\mu_r$")
h_ = [Line2D([0], [0], ls="none", marker="o", ms=4.8, mfc=SETA, mec="white", mew=0.5),
      Line2D([0], [0], ls="none", marker="D", ms=4.4, mfc=SETB, mec="white", mew=0.5)]
axz.legend(h_, ["Set A", "Set B"], loc="upper left", bbox_to_anchor=(1.03, 1.0), handletextpad=0.2, borderaxespad=0,
           labelspacing=0.4, title="the project's fluids\nat 0.6\\,\\%", title_fontsize=9, alignment="left")
axz.text(1.03, 0.52, "number beside a fluid:\nsolved change in $h$\nat equal pumping power,\nRe-1200 flow",
         transform=axz.transAxes, ha="left", va="top", fontsize=9, color=MUTE, linespacing=1.2)
panel(axz, "b", x=-0.1, y=1.01)
save(fig, "fig8_map")
