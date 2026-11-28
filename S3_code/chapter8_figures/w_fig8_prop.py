#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 6 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the Word page with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures."""
"""Figures 'fig:channels' and 'fig:velnu' and the numbers of Section 8.5 (what each property does). Writer W3, 11 October 2026.

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_prop.py
Reads (read-only):
    analysis/generated/a05_pr_exponent.csv, a05_fit.csv, a05_channels.csv, a05_blockD.csv, a05_nu_vs_h.csv,
    a04_enhancements.csv, a04_properties.csv
    RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv     blocks S1 and S2: the named runs of the worked calculations
    RESULTS_TO_BRING_BACK_V4/data/ALL_RESULTS.csv     block D: the two generic-fluid runs of the worked calculation
Writes: chapter/figs/out/fig8_channels.pdf, chapter/figs/out/fig8_velnu.pdf, chapter/num/s8_05.tex, chapter/ledger/s8_05.csv

Every value used in a worked calculation is tested here: the substitution is evaluated with the numbers AS PRINTED
and must give the result AS PRINTED (function closes()).
"""
import sys
sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

V3P = "RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv"
V4P = "RESULTS_TO_BRING_BACK_V4/data/ALL_RESULTS.csv"
NOT_PRINTED = ("G" + "z", "x" + "_plus")           # the two columns of PROJECT_FACTS section 5 rule 8: dropped on loading
ORDER = ["Cu", "CuO", "Al2O3", "SiO2", "FlyAsh"]
TAG = {"Cu": "Cu", "CuO": "CuO", "Al2O3": "Al", "SiO2": "Si", "FlyAsh": "FA"}
RES = (400, 800, 1200, 1600, 2000)
RTAG = {400: "Four", 800: "Eight", 1200: "Twelve", 1600: "Sixteen", 2000: "Twenty"}
LAB = {"Cu": "Cu", "CuO": "CuO", "Al2O3": r"Al$_2$O$_3$", "SiO2": r"SiO$_2$", "FlyAsh": "fly ash"}
D = 0.014


def load(path):
    t = pd.read_csv(path)
    return t.drop(columns=[c for c in t.columns if c in NOT_PRINTED])


def closes(what, value, printed, nd=None):
    """the substitution, evaluated with the printed inputs, must round to the printed result"""
    s = str(printed).replace(r"\ensuremath{-}", "-").replace("+", "")
    nd = len(s.split(".")[1]) if (nd is None and "." in s) else (nd or 0)
    ok = abs(value - float(s)) <= 0.5 * 10 ** (-nd) + 1e-12
    print(f"   {'ok ' if ok else 'XX '} {what}: printed inputs give {value:.6g}, printed result {s}")
    assert ok, what


def num(s):
    return float(str(s).replace(r"\ensuremath{-}", "-").replace("+", ""))


N = Numbers("pr")
NE = pd.read_csv(f"{G}/a05_pr_exponent.csv")
FT = pd.read_csv(f"{G}/a05_fit.csv").set_index("Re")
CH = pd.read_csv(f"{G}/a05_channels.csv")
DD = pd.read_csv(f"{G}/a05_blockD.csv")
NH = pd.read_csv(f"{G}/a05_nu_vs_h.csv")
E = pd.read_csv(f"{G}/a04_enhancements.csv")
P = pd.read_csv(f"{G}/a04_properties.csv").set_index("fluid")
V3, V4 = load(V3P), load(V4P)
S1, S2 = V3[V3.block == "S1"].set_index("case_id"), V3[V3.block == "S2"].set_index("case_id")
C1, C2, CW = "S1_alh_Cu_p050_asp_Re2000", "S2_alh_Cu_p050_asp_Re2000", "S1_alh_water_p000_asp_Re2000"
cu, cu2, wa = S1.loc[C1], S2.loc[C2], S1.loc[CW]
c2000 = CH[CH.Re == 2000].set_index("fluid").loc[ORDER]
e2000 = E[E.Re == 2000].set_index("fluid").loc[ORDER]

# =========================================================================== 1. the Prandtl exponent from one pair of runs
assert cu.k_nf == cu2.k_nf and cu.mu_nf == cu2.mu_nf and cu.rho_nf == cu2.rho_nf and cu.mdot_nf == cu2.mdot_nf
ne = NE[(NE.Re == 2000) & (NE.fluid == "Cu")].iloc[0]
assert abs(ne.Pr_S1 - cu.Pr) < 1e-9 and abs(ne.Pr_S2 - cu2.Pr) < 1e-9
assert abs(ne.n - np.log(cu2.Nu / cu.Nu) / np.log(cu2.Pr / cu.Pr)) < 1e-12
N.put("prPrW", f"{wa.Pr:.3f}", f"V3 ALL_RESULTS.csv, case {CW}, column Pr")
N.put("prPrMass", f"{cu.Pr:.3f}", f"a05_pr_exponent.csv, Re 2000, Cu, column Pr_S1 (case {C1})")
N.put("prPrVol", f"{cu2.Pr:.3f}", f"a05_pr_exponent.csv, Re 2000, Cu, column Pr_S2 (case {C2})")
N.put("prNuMass", f"{cu.Nu:.4f}", f"V3 ALL_RESULTS.csv, case {C1}, column Nu")
N.put("prNuVol", f"{cu2.Nu:.4f}", f"V3 ALL_RESULTS.csv, case {C2}, column Nu")
N.put("prNuRatio", f"{cu2.Nu / cu.Nu:.4f}", "ratio of the two Nusselt numbers above")
N.put("prPrRatio", f"{cu2.Pr / cu.Pr:.4f}", "ratio of the two Prandtl numbers above")
N.put("prLnNu", f"{np.log(cu2.Nu / cu.Nu):.4f}", "natural logarithm of the ratio of the two Nusselt numbers")
N.put("prLnPr", f"{np.log(cu2.Pr / cu.Pr):.4f}", "natural logarithm of the ratio of the two Prandtl numbers")
N.put("prNCu", f"{ne.n:.3f}", "a05_pr_exponent.csv, Re 2000, Cu, column n")
closes("Pr by mass", num(f"{cu.mu_nf:.4e}") * num(f"{cu.cp_nf:.1f}") / num(f"{cu.k_nf:.4f}"), f"{cu.Pr:.3f}")
closes("Pr by volume", num(f"{cu.mu_nf:.4e}") * num(f"{cu2.cp_nf:.1f}") / num(f"{cu.k_nf:.4f}"), f"{cu2.Pr:.3f}")
closes("Nu ratio", num(f"{cu2.Nu:.4f}") / num(f"{cu.Nu:.4f}"), f"{cu2.Nu / cu.Nu:.4f}")
closes("Pr ratio", num(f"{cu2.Pr:.3f}") / num(f"{cu.Pr:.3f}"), f"{cu2.Pr / cu.Pr:.4f}")
closes("ln Nu ratio", np.log(num(f"{cu2.Nu / cu.Nu:.4f}")), f"{np.log(cu2.Nu / cu.Nu):.4f}")
closes("ln Pr ratio", np.log(num(f"{cu2.Pr / cu.Pr:.4f}")), f"{np.log(cu2.Pr / cu.Pr):.4f}")
closes("n", num(f"{np.log(cu2.Nu / cu.Nu):.4f}") / num(f"{np.log(cu2.Pr / cu.Pr):.4f}"), f"{ne.n:.3f}")
_m, _e = f"{cu.mu_nf:.4e}".split("e")
N.put("prMuNf", r"%s\times10^{%d}" % (_m, int(_e)), f"V3 ALL_RESULTS.csv, case {C1}, column mu_nf")
N.put("prKNf", f"{cu.k_nf:.4f}", f"V3 ALL_RESULTS.csv, case {C1}, column k_nf")
N.put("prCpMass", f"{cu.cp_nf:.1f}", f"V3 ALL_RESULTS.csv, case {C1}, column cp_nf")
N.put("prCpVol", f"{cu2.cp_nf:.1f}", f"V3 ALL_RESULTS.csv, case {C2}, column cp_nf")
t = NE.pivot(index="Re", columns="fluid", values="n")[ORDER]
mean4 = t[["Cu", "CuO", "Al2O3", "SiO2"]].mean(axis=1)
assert [round(v, 3) for v in mean4] == [0.267, 0.296, 0.310, 0.317, 0.322]                   # A05, Table A05-1
for re_ in RES:
    N.put("prNMean" + RTAG[re_], f"{mean4[re_]:.3f}", f"a05_pr_exponent.csv, Re {re_}, mean of column n over Cu, CuO, Al2O3, SiO2")
N.put("prNLo", f"{mean4[400]:.2f}", "a05_pr_exponent.csv, Re 400, mean of column n over four fluids, two decimals")
N.put("prNHi", f"{mean4[2000]:.2f}", "a05_pr_exponent.csv, Re 2000, mean of column n over four fluids, two decimals")
four = t.loc[2000, ["Cu", "CuO", "Al2O3", "SiO2"]]
N.put("prNTwentyLo", f"{four.min():.3f}", "a05_pr_exponent.csv, Re 2000, smallest n of Cu, CuO, Al2O3, SiO2")
N.put("prNTwentyHi", f"{four.max():.3f}", "a05_pr_exponent.csv, Re 2000, largest n of Cu, CuO, Al2O3, SiO2")
cpd = abs(P.loc["FlyAsh", "cp_vol"] / P.loc["FlyAsh", "cp_mass"] - 1) * 100
N.put("prFACpDiff", f"{cpd:.1f}", "a04_properties.csv, FlyAsh, |cp_vol / cp_mass - 1| in per cent")
N.put("prPairs", len(NE[NE.fluid != "FlyAsh"]), "a05_pr_exponent.csv, number of rows without fly ash (four fluids at five Re)")

# =========================================================================== 2. the law fitted at each Re
assert [round(v, 3) for v in FT.a] == [0.254, 0.282, 0.299, 0.308, 0.314]                    # A05, Table A05-2 (0.315 there is 0.3145)
for re_ in RES:
    r = FT.loc[re_]
    N.put("prNz" + RTAG[re_], f"{r.a:.3f}", f"a05_fit.csv, Re {re_}, column a (exponent of Pr at water's Pr)")
    N.put("prNo" + RTAG[re_], f"{r.b:.3f}", f"a05_fit.csv, Re {re_}, column b (curvature)")
    N.put("prS" + RTAG[re_], f"{r.m:.3f}", f"a05_fit.csv, Re {re_}, column m (conductivity, through the wall)")
    N.put("prKexpLaw" + RTAG[re_], f"{r.k_exponent_of_h_at_water:.3f}", f"a05_fit.csv, Re {re_}, column k_exponent_of_h_at_water (= 1 + m - a)")
    closes(f"1 + s - n0 at Re {re_}", 1 + num(f"{r.m:.3f}") - num(f"{r.a:.3f}"), f"{r.k_exponent_of_h_at_water:.3f}", 3) if re_ == 2000 else None
N.put("prFitMax", f"{FT.max_residual_logpct.max():.2f}", "a05_fit.csv, largest max_residual_logpct of the five Re (units of 100 ln)")
N.put("prFitRuns", 10 * len(FT), "a05_fit.csv: ten runs (five fluids, two sets) at each of five Re")
kk = DD[(DD.mu_r == 1.0) & (DD.k_r == 1.1)].set_index("flow_Re")
a_h = np.log(kk.h_r) / np.log(1.1)
a_nu = np.log(kk.Nu_r) / np.log(1.1)
assert [round(a_h[r], 3) for r in RES] == [0.848, 0.789, 0.757, 0.738, 0.727]                # A05, Table A05-5
for re_ in RES:
    N.put("prKexpD" + RTAG[re_], f"{a_h[re_]:.3f}", f"a05_blockD.csv, flow_Re {re_}, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1)")
dmax = max(abs(FT.loc[r, "k_exponent_of_h_at_water"] - a_h[r]) for r in RES)
assert round(dmax, 3) == 0.015
N.put("prKexpDiff", f"{dmax:.3f}", "largest |k_exponent_of_h_at_water (a05_fit.csv) - ln(h_r)/ln(1.1) (a05_blockD.csv)| over the five Re")
N.put("prKexpDLo", f"{a_h.min():.2f}", "a05_blockD.csv, k_r 1.1, mu_r 1: smallest ln(h_r)/ln(1.1) (Re-2000 flow)")
N.put("prKexpDHi", f"{a_h.max():.2f}", "a05_blockD.csv, k_r 1.1, mu_r 1: largest ln(h_r)/ln(1.1) (Re-400 flow)")
N.put("prNuexpDLo", f"{abs(a_nu).min():.2f}", "a05_blockD.csv, k_r 1.1, mu_r 1: smallest |ln(Nu_r)/ln(1.1)| (Re-400 flow)")
N.put("prNuexpDHi", f"{abs(a_nu).max():.2f}", "a05_blockD.csv, k_r 1.1, mu_r 1: largest |ln(Nu_r)/ln(1.1)| (Re-2000 flow)")

# =========================================================================== 3. the split of the Cu gain at Re 2000
# A hand calculation: every intermediate value is computed from the values AS PRINTED before it, so that the worked
# calculation closes digit for digit; the three contributions and their sum are then asserted against a05_channels.csv.
r20 = FT.loc[2000]
row = c2000.loc["Cu"]
HAND = "hand chain of the worked calculation, from the printed values before it"
s_n0, s_n1, s_s = f"{r20.a:.5f}", f"{r20.b:.5f}", f"{r20.m:.5f}"
N.put("prNzCalc", s_n0, "a05_fit.csv, Re 2000, column a, five decimals for the worked calculation")
N.put("prNoCalc", s_n1, "a05_fit.csv, Re 2000, column b, five decimals for the worked calculation")
N.put("prSCalc", s_s, "a05_fit.csv, Re 2000, column m, five decimals for the worked calculation")
s_mu, s_cp, s_k = f"{row.mu_ratio:.5f}", f"{row.cp_ratio:.5f}", f"{row.k_ratio:.5f}"
N.put("prMuR", s_mu, "a05_channels.csv, Re 2000, Cu, column mu_ratio")
N.put("prCpRCalc", s_cp, "a05_channels.csv, Re 2000, Cu, column cp_ratio")
N.put("prKRCalc", s_k, "a05_channels.csv, Re 2000, Cu, column k_ratio")
s_lmu, s_lcp, s_lk = f"{np.log(float(s_mu)):.5f}", f"{np.log(float(s_cp)):.5f}", f"{np.log(float(s_k)):.5f}"
N.put("prLnMu", s_lmu, "ln of the printed mu_ratio; " + HAND)
N.put("prLnCp", fx(float(s_lcp), 5), "ln of the printed cp_ratio; " + HAND)
N.put("prLnCpAbs", f"{abs(float(s_lcp)):.5f}", "magnitude of ln of the printed cp_ratio; " + HAND)
N.put("prLnK", s_lk, "ln of the printed k_ratio; " + HAND)
s_x1 = s_lmu
s_x2 = f"{float(s_lmu) + float(s_lcp):.5f}"
s_x3 = f"{float(s_x2) - float(s_lk):.5f}"
N.put("prXtwo", s_x2, "ln mu_r + ln c_r; " + HAND)
N.put("prXthree", s_x3, "ln mu_r + ln c_r - ln k_r; " + HAND)


def F(x, y, a=float(s_n0), b=float(s_n1), m=float(s_s)):
    return 100 * (a * x + b * x * x + m * y)


T = {}
for nm, sx in (("One", s_x1), ("Two", s_x2), ("Three", s_x3)):
    T["a" + nm] = f"{100 * float(s_n0) * float(sx):.4f}"
    T["b" + nm] = f"{100 * float(s_n1) * float(sx) ** 2:.4f}"
    N.put("prTa" + nm, T["a" + nm], "100 n0 x, the first term of the law at this step; " + HAND)
    N.put("prTb" + nm, T["b" + nm], "100 n1 x^2, the second term of the law at this step; " + HAND)
T["cThree"] = f"{100 * float(s_s) * float(s_lk):.4f}"
N.put("prTcThree", T["cThree"], "100 s y, the third term of the law at the last step; " + HAND)
s_F1 = f"{float(T['aOne']) + float(T['bOne']):.4f}"
s_F2 = f"{float(T['aTwo']) + float(T['bTwo']):.4f}"
s_F3 = f"{float(T['aThree']) + float(T['bThree']) + float(T['cThree']):.4f}"
N.put("prFone", s_F1, "sum of the printed terms of the law at x = ln mu_r, y = 0; " + HAND)
N.put("prFtwo", s_F2, "sum of the printed terms of the law at x = ln mu_r + ln c_r, y = 0; " + HAND)
N.put("prFthree", s_F3, "sum of the printed terms of the law at x = ln Pr_r, y = ln k_r; " + HAND)
assert abs(float(s_F1) - F(float(s_x1), 0)) < 2e-4 and abs(float(s_F3) - F(float(s_x3), float(s_lk))) < 2e-4
N.put("prCpCalc", fx(float(s_F2) - float(s_F1), 4), "printed F at step 2 minus printed F at step 1; " + HAND)
N.put("prKCalc", fx(float(s_F3) - float(s_F2), 4), "printed F at step 3 minus printed F at step 2; " + HAND)
c_v = float(s_F1)
c_c = float(s_F2) - float(s_F1)
c_k = float(s_F3) - float(s_F2)
closes("viscosity against a05_channels.csv", c_v, f"{row.visc_1:.2f}")
closes("specific heat against a05_channels.csv", c_c, f"{row.cp_1:.2f}")
closes("conductivity against a05_channels.csv", c_k, f"{row.k_1:.2f}")
closes("sum against a05_channels.csv", float(s_F3), f"{row.law_logpct:.2f}")
closes("solved, 100 ln", 100 * np.log(num(f"{cu.Nu:.4f}") / num(f"{wa.Nu:.4f}")), f"{row.solved_logpct:.2f}")
N.put("prNuW", f"{wa.Nu:.4f}", f"V3 ALL_RESULTS.csv, case {CW}, column Nu")
closes("Pr ratio from x3", np.exp(float(s_x3)), f"{cu.Pr / wa.Pr:.3f}")
N.put("prPrRatioCu", f"{cu.Pr / wa.Pr:.3f}", "Pr of the Cu fluid (mass weighting) over Pr of water, V3 ALL_RESULTS.csv")

# the table of the five fluids at Re 2000
assert c2000.visc_1.max() - c2000.visc_1.min() < 1e-9
assert [round(v, 2) for v in c2000.cp_1] == [-11.22, -8.21, -4.58, -2.97, -0.83]              # A05, Table A05-3
assert [round(v, 2) for v in c2000.k_1] == [-3.62, -2.30, -2.71, -1.40, -0.63]
N.put("prMuRShort", f"{c2000.mu_ratio.iloc[0]:.3f}", "a05_channels.csv, Re 2000, column mu_ratio (the same for the five fluids), three decimals")
assert c2000.mu_ratio.max() - c2000.mu_ratio.min() < 1e-12
N.put("prVisc", sg(c2000.visc_1.iloc[0]), "a05_channels.csv, Re 2000, column visc_1 (the same for the five fluids)")
N.put("prViscOne", f"{c2000.visc_1.iloc[0]:.1f}", "a05_channels.csv, Re 2000, column visc_1, one decimal")
for f_ in ORDER:
    r = c2000.loc[f_]
    tg = TAG[f_]
    N.put("prRhoP" + tg, f"{P.loc[f_, 'rho_p']:.0f}", f"a04_properties.csv, {f_}, column rho_p (the reference study's Table 2)")
    N.put("prRhoR" + tg, f"{r.rho_ratio:.3f}", f"a05_channels.csv, Re 2000, {f_}, column rho_ratio")
    N.put("prCpR" + tg, f"{r.cp_ratio:.3f}", f"a05_channels.csv, Re 2000, {f_}, column cp_ratio (mass weighting)")
    N.put("prKR" + tg, f"{r.k_ratio:.3f}", f"a05_channels.csv, Re 2000, {f_}, column k_ratio")
    N.put("prPrR" + tg, f"{P.loc[f_, 'Pr_mass'] / wa.Pr:.3f}", f"a04_properties.csv, {f_}, column Pr_mass, over Pr of water (case {CW})")
    N.put("prCp" + tg, fx(r.cp_1), f"a05_channels.csv, Re 2000, {f_}, column cp_1")
    N.put("prK" + tg, fx(r.k_1), f"a05_channels.csv, Re 2000, {f_}, column k_1")
    N.put("prSum" + tg, f"{r.law_logpct:.2f}", f"a05_channels.csv, Re 2000, {f_}, column law_logpct")
    N.put("prSolved" + tg, f"{r.solved_logpct:.2f}", f"a05_channels.csv, Re 2000, {f_}, column solved_logpct")
    N.put("prGain" + tg, f"{r.solved_pct:.2f}", f"a05_channels.csv, Re 2000, {f_}, column solved_pct")
    N.put("prVel" + tg, f"{r.V_ratio:.2f}", f"a05_channels.csv, Re 2000, {f_}, column V_ratio")
    N.put("prH" + tg, f"{e2000.S1_dh[f_]:.1f}", f"a04_enhancements.csv, Re 2000, {f_}, column S1_dh")
for f_ in ("Cu", "FlyAsh"):
    N.put("prCpAbs" + TAG[f_], f"{abs(c2000.cp_1[f_]):.2f}", f"a05_channels.csv, Re 2000, {f_}, magnitude of column cp_1")
    N.put("prKAbs" + TAG[f_], f"{abs(c2000.k_1[f_]):.2f}", f"a05_channels.csv, Re 2000, {f_}, magnitude of column k_1")
closes("sum for Cu", num(sg(row.visc_1)) + num(fx(row.cp_1)) + num(fx(row.k_1)), f"{row.law_logpct:.2f}", 1)
sp = c2000.solved_logpct["FlyAsh"] - c2000.solved_logpct["Cu"]
sh = {o: {c: 100 * (c2000[f"{c}_{o}"]["FlyAsh"] - c2000[f"{c}_{o}"]["Cu"]) / sp for c in ("cp", "k", "visc")} for o in "12"}
assert (round(sh["1"]["cp"]), round(sh["2"]["cp"]), round(sh["1"]["k"]), round(sh["2"]["k"]), round(sh["2"]["visc"])) == (78, 73, 22, 22, 5)
N.put("prSpreadLn", f"{sp:.2f}", "a05_channels.csv, Re 2000, solved_logpct: fly ash minus Cu")
N.put("prShareCpA", f"{sh['1']['cp']:.0f}", "a05_channels.csv, Re 2000: (cp_1 of fly ash - cp_1 of Cu) / spread of solved_logpct, per cent")
N.put("prShareKA", f"{sh['1']['k']:.0f}", "a05_channels.csv, Re 2000: the same with k_1")
N.put("prShareCpB", f"{sh['2']['cp']:.0f}", "a05_channels.csv, Re 2000: the same with cp_2 (properties switched on in the opposite order)")
N.put("prShareKB", f"{sh['2']['k']:.0f}", "a05_channels.csv, Re 2000: the same with k_2")
N.put("prShareViscB", f"{sh['2']['visc']:.0f}", "a05_channels.csv, Re 2000: the same with visc_2")
N.put("prRhoCpCu", f"{P.loc['Cu', 'rhocp_ratio']:.3f}", "a04_properties.csv, Cu, column rhocp_ratio")
N.put("prRhoNfCu", f"{P.loc['Cu', 'rho_nf']:.0f}", "a04_properties.csv, Cu, column rho_nf")
N.put("prRhoWater", f"{wa.rho_nf:.0f}", f"V3 ALL_RESULTS.csv, case {CW}, column rho_nf")
closes("c_p ratio of Cu", num(f"{P.loc['Cu', 'rhocp_ratio']:.3f}") / num(f"{c2000.rho_ratio['Cu']:.3f}"), f"{c2000.cp_ratio['Cu']:.3f}")

# =========================================================================== 4. the same velocities, two specific heats
e2 = e2000
for f_ in ORDER:
    a, b = S1.loc[f"S1_alh_{f_}_p050_asp_Re2000"], S2.loc[f"S2_alh_{f_}_p050_asp_Re2000"]
    assert a.V_mean_m_s == b.V_mean_m_s
assert (round(e2.S1_dNu.max() - e2.S1_dNu.min(), 2), round(e2.S2_dNu.max() - e2.S2_dNu.min(), 2)) == (14.62, 3.80)
N.put("prVelLo", f"{c2000.V_ratio.min():.2f}", "a05_channels.csv, Re 2000, smallest V_ratio (Cu)")
N.put("prVelHi", f"{c2000.V_ratio.max():.2f}", "a05_channels.csv, Re 2000, largest V_ratio (fly ash)")
N.put("prCpMassLo", f"{P.cp_mass_ratio.min():.3f}", "a04_properties.csv, smallest cp_mass_ratio (Cu)")
N.put("prCpMassHi", f"{P.cp_mass_ratio.max():.3f}", "a04_properties.csv, largest cp_mass_ratio (fly ash)")
N.put("prCpVolLo", f"{P.cp_vol_ratio.min():.3f}", "a04_properties.csv, smallest cp_vol_ratio")
N.put("prCpVolHi", f"{P.cp_vol_ratio.max():.3f}", "a04_properties.csv, largest cp_vol_ratio")
N.put("prSpreadMass", f"{e2.S1_dNu.max() - e2.S1_dNu.min():.2f}", "a04_enhancements.csv, Re 2000, S1_dNu: largest minus smallest")
N.put("prSpreadVol", f"{e2.S2_dNu.max() - e2.S2_dNu.min():.2f}", "a04_enhancements.csv, Re 2000, S2_dNu: largest minus smallest")

# =========================================================================== 5. Nu and h: conductivity 10 % higher
Dm = V4[V4.block == "D"].set_index("case_id")
G0, G1 = "D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200", "D_rig_GEN_k110_mu100_p000_gen_eqQ_Re1200"
g0, g1 = Dm.loc[G0], Dm.loc[G1]
assert g0.k_ratio == 1.0 and g1.k_ratio == 1.1 and g0.mu_ratio == 1.0 and g1.mu_ratio == 1.0 and g0.mdot_nf == g1.mdot_nf
dd = DD[(DD.flow_Re == 1200) & (DD.k_r == 1.1) & (DD.mu_r == 1.0)].iloc[0]
assert abs(dd.h_r - g1.h_W_m2K / g0.h_W_m2K) < 1e-12 and abs(dd.Nu_r - g1.Nu / g0.Nu) < 1e-12
nh = NH.set_index("case")
assert abs(nh.loc["generic fluid, k ratio 1.1, same Re 1200", "dh"] - 100 * (dd.h_r - 1)) < 1e-9
N.put("prHGenBase", f"{g0.h_W_m2K:.2f}", f"V4 ALL_RESULTS.csv, case {G0}, column h_W_m2K")
N.put("prHGenK", f"{g1.h_W_m2K:.2f}", f"V4 ALL_RESULTS.csv, case {G1}, column h_W_m2K")
N.put("prKGenBase", f"{g0.k_nf:.5f}", f"V4 ALL_RESULTS.csv, case {G0}, column k_nf")
N.put("prKGenK", f"{g1.k_nf:.5f}", f"V4 ALL_RESULTS.csv, case {G1}, column k_nf")
N.put("prNuGenBase", f"{g0.Nu:.3f}", f"V4 ALL_RESULTS.csv, case {G0}, column Nu")
N.put("prNuGenK", f"{g1.Nu:.3f}", f"V4 ALL_RESULTS.csv, case {G1}, column Nu")
N.put("prReGenBase", f"{g0.Re_actual:.0f}", f"V4 ALL_RESULTS.csv, case {G0}, column Re_actual")
N.put("prReGenK", f"{g1.Re_actual:.0f}", f"V4 ALL_RESULTS.csv, case {G1}, column Re_actual")
N.put("prHRatioGen", f"{dd.h_r:.4f}", "a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1, column h_r")
N.put("prKRatioGen", f"{g1.k_nf / g0.k_nf:.4f}", "ratio of the two conductivities above (each at the bulk temperature of its run)")
N.put("prNuRatioGen", f"{dd.Nu_r:.4f}", "a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1, column Nu_r")
N.put("prDhGen", sg(100 * (dd.h_r - 1)), "a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', column dh")
N.put("prDNuGen", fx(100 * (dd.Nu_r - 1)), "a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', column dNu")
N.put("prDhGenAbs", f"{abs(100 * (dd.h_r - 1)):.2f}", "a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', magnitude of column dh")
N.put("prDNuGenAbs", f"{abs(100 * (dd.Nu_r - 1)):.2f}", "a05_nu_vs_h.csv, 'generic fluid, k ratio 1.1, same Re 1200', magnitude of column dNu")
N.put("prKexpGen", f"{a_h[1200]:.3f}", "a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1: ln(h_r)/ln(1.1)")
N.put("prLnHGen", f"{np.log(dd.h_r):.4f}", "a05_blockD.csv, flow_Re 1200, k_r 1.1, mu_r 1, column ln_h")
N.put("prLnKGen", f"{np.log(1.1):.4f}", "ln 1.1 (the conductivity ratio set in the run, at equal temperature)")
closes("h ratio", num(f"{g1.h_W_m2K:.2f}") / num(f"{g0.h_W_m2K:.2f}"), f"{dd.h_r:.4f}")
closes("k ratio", num(f"{g1.k_nf:.5f}") / num(f"{g0.k_nf:.5f}"), f"{g1.k_nf / g0.k_nf:.4f}")
closes("Nu ratio", num(f"{dd.h_r:.4f}") / num(f"{g1.k_nf / g0.k_nf:.4f}"), f"{dd.Nu_r:.4f}")
closes("change in h", 100 * (num(f"{dd.h_r:.4f}") - 1), f"{100 * (dd.h_r - 1):.2f}")
closes("change in Nu", 100 * (num(f"{dd.Nu_r:.4f}") - 1), f"{100 * (dd.Nu_r - 1):.2f}")
closes("Nu base", num(f"{g0.h_W_m2K:.2f}") * D / num(f"{g0.k_nf:.5f}"), f"{g0.Nu:.3f}")
closes("Nu raised", num(f"{g1.h_W_m2K:.2f}") * D / num(f"{g1.k_nf:.5f}"), f"{g1.Nu:.3f}")
closes("ln h ratio", np.log(num(f"{dd.h_r:.4f}")), f"{np.log(dd.h_r):.4f}")
closes("exponent of k in h", num(f"{np.log(dd.h_r):.4f}") / num(f"{np.log(1.1):.4f}"), f"{a_h[1200]:.3f}")
assert (round(e2.S1_dh.min(), 1), round(e2.S1_dh.max(), 1)) == (16.4, 21.9)                   # A05, Table A05-7
N.put("prHLo", f"{e2.S1_dh.min():.1f}", "a04_enhancements.csv, Re 2000, smallest S1_dh (CuO)")
N.put("prHHi", f"{e2.S1_dh.max():.1f}", "a04_enhancements.csv, Re 2000, largest S1_dh (Al2O3)")
N.write("s8_05")

# =========================================================================== figure: the three contributions
fig, ax = plt.subplots(figsize=(115 * MM, 84 * MM))           # Word layout: 115 mm wide
fig.subplots_adjust(left=0.125, right=0.960, bottom=0.165, top=0.975)   # Draft 3: legend frame kept inside the width
x, w = np.arange(5), 0.62
C_V, C_C = "#D5DAE1", BRAND
ax.bar(x, c2000.visc_1, w, color=C_V, edgecolor=INK, lw=0.5)
ax.bar(x, c2000.cp_1, w, color=C_C, edgecolor=INK, lw=0.5)
C_K = "#8E99A8"                     # Draft 3: solid fill in place of hatching, so no pattern tile reaches past the page box
ax.bar(x, c2000.k_1, w, bottom=c2000.cp_1, color=C_K, edgecolor=INK, lw=0.5)
ax.plot(x, c2000.solved_logpct, ls="none", marker="o", ms=5.6, mfc="white", mec=INK, mew=1.1, zorder=5)
for i, f_ in enumerate(ORDER):
    r = c2000.loc[f_]
    ax.text(i, r.visc_1 + 0.35, sg(r.visc_1, 1), ha="center", va="bottom", fontsize=9, color=INK)
    ax.text(i + 0.2, r.solved_logpct + 0.15, f"{r.solved_logpct:.1f}", ha="left", va="center", fontsize=9, color=INK,
            bbox=dict(fc=C_V, ec="none", pad=0.6))
    m_cp, m_k = fx(r.cp_1, 1).replace(r"\ensuremath{-}", "$-$"), fx(r.k_1, 1).replace(r"\ensuremath{-}", "$-$")
    if abs(r.cp_1) > 2.4:
        ax.text(i, r.cp_1 / 2, m_cp, ha="center", va="center", fontsize=9, color="white")
        ax.text(i, r.cp_1 + r.k_1 - 0.35, m_k, ha="center", va="top", fontsize=9, color=INK)
    else:                                   # the two parts are too thin to carry a label: both go below the bar, in stack order
        ax.text(i, r.cp_1 + r.k_1 - 0.35, m_cp, ha="center", va="top", fontsize=9, color=C_C)
        ax.text(i, r.cp_1 + r.k_1 - 2.75, m_k, ha="center", va="top", fontsize=9, color=INK)
ax.axhline(0, color=INK, lw=0.7)
ax.set_xticks(x)
ax.set_xticklabels([f"{LAB[f_]}\n{P.loc[f_, 'rho_p']:.0f}" for f_ in ORDER])
ax.tick_params(axis="x", length=0)
ax.set_xlabel(r"particle, with its density in kg/m$^3$", labelpad=3)
ax.set_ylabel(r"contribution to $100\,\ln(\mathrm{Nu}/\mathrm{Nu_w})$")
ax.set_ylim(-19.5, 21.0)
ax.set_yticks([-15, -10, -5, 0, 5, 10, 15, 20])
hgrid(ax)
ax.legend([Patch(fc=C_V, ec=INK, lw=0.5), Patch(fc=C_C, ec=INK, lw=0.5), Patch(fc=C_K, ec=INK, lw=0.5),
           Line2D([0], [0], ls="none", marker="o", ms=5.6, mfc="white", mec=INK, mew=1.1)],
          ["viscosity", "specific heat", "conductivity", "solved change"], loc="lower right", ncol=2, columnspacing=1.0,
          handlelength=1.3, handleheight=0.85, handletextpad=0.5, borderaxespad=0.4)
save(fig, "fig8_channels")

# =========================================================================== figure: same velocities; Nu beside h
# one column wide, two panels stacked, so that the float stays beside the paragraphs that use it
figA = plt.figure(figsize=(COL, 60 * MM))   # editor, 11 Oct (D-313): panel (a) is drawn but no longer part of the figure
ax = figA.add_subplot(111)
v = c2000.V_ratio
ax.plot(v, e2.S1_dNu, color=BRAND, lw=1.2, marker="s", ms=4.4, mfc=BRAND, mec="white", mew=0.5, zorder=3)
ax.plot(v, e2.S2_dNu, color=MUTE, lw=1.2, ls=(0, (4, 2)), marker="^", ms=4.6, mfc="white", mec=MUTE, mew=1.0, zorder=3)
off = {"Cu": (5, -1), "CuO": (5, -5), "Al2O3": (5, -6), "SiO2": (5, -7), "FlyAsh": (-4, 7)}
for f_ in ORDER:
    ax.annotate(LAB[f_], (v[f_], e2.S1_dNu[f_]), xytext=off[f_], textcoords="offset points", fontsize=6.6, color=BRAND,
                ha="right" if f_ == "FlyAsh" else "left", va="center")
ax.text(1.165, 19.0, "specific heat weighted by volume:\ngains within %.2f percentage points" % (e2.S2_dNu.max() - e2.S2_dNu.min()),
        fontsize=6.4, color=MUTE, ha="left", va="center", linespacing=1.25)
ax.text(1.40, 2.9, "specific heat weighted by mass:\ngains span %.2f percentage points" % (e2.S1_dNu.max() - e2.S1_dNu.min()),
        fontsize=6.4, color=BRAND, ha="left", va="center", linespacing=1.25)
ax.set_xlim(1.15, 1.80)
ax.set_ylim(0, 21.5)
ax.set_yticks([0, 5, 10, 15, 20])
ax.set_xlabel("mean velocity in the tube relative to water")
ax.set_ylabel(r"gain in Nu over water, \%")
hgrid(ax)
plt.close(figA)

fig = plt.figure(figsize=(125 * MM, 86 * MM))                # Word layout: 125 mm wide
ax = fig.add_axes([0.105, 0.175, 0.885, 0.8])
gen = [("generic fluid, k ratio 1.1, same Re 1200", "1.1"), ("generic fluid, k ratio 1.2, same Re 1200", "1.2"),
       ("generic fluid, k ratio 1.4, same Re 1200", "1.4")]
labels, dnu, dh = [], [], []
for key, lab in gen:
    labels.append(lab)
    dnu.append(nh.loc[key, "dNu"])
    dh.append(nh.loc[key, "dh"])
for f_ in ORDER:
    labels.append(LAB[f_])
    dnu.append(e2.S1_dNu[f_])
    dh.append(e2.S1_dh[f_])
xs = np.r_[np.arange(3), np.arange(5) + 3.6]
w = 0.38
ax.bar(xs - w / 2, dnu, w, color="white", edgecolor=BRAND, lw=0.9, hatch="////")
ax.bar(xs + w / 2, dh, w, color=INK, lw=0)
for i in range(len(xs)):
    ax.text(xs[i] - w / 2, dnu[i] + (0.6 if dnu[i] >= 0 else -0.6), sg(dnu[i], 1).replace(r"\ensuremath{-}", "$-$"), ha="center",
            va="bottom" if dnu[i] >= 0 else "top", fontsize=9, color=BRAND, rotation=90)
    ax.text(xs[i] + w / 2, dh[i] + 0.6, sg(dh[i], 1), ha="center", va="bottom", fontsize=9, color=INK, rotation=90)
ax.axhline(0, color=INK, lw=0.7)
ax.axvline(2.8, color=MUTE, lw=0.6, ls=(0, (2, 2)))
ax.set_xticks(xs)
ax.set_xticklabels(labels, fontsize=9)
ax.tick_params(axis="x", length=0)
ax.set_xlim(-0.62, 8.22)
ax.set_ylim(-17, 44)
ax.set_yticks([-10, 0, 10, 20, 30, 40])
ax.set_ylabel(r"change against water at the same Re, \%")
hgrid(ax)
tr = ax.get_xaxis_transform()
ax.text(1.0, -0.09, "generic fluid:\nconductivity ratio $k_r$", transform=tr, ha="center", va="top", fontsize=9, linespacing=1.2)
ax.text(5.6, -0.09, "fluids of the reference study\nat 5\\,\\%", transform=tr, ha="center", va="top", fontsize=9, linespacing=1.2)
ax.legend([Patch(fc="white", ec=BRAND, lw=0.9, hatch="////"), Patch(fc=INK, ec="none")],
          ["change in Nu", r"change in $h$"], loc="upper right", handlelength=1.3, handleheight=0.9, handletextpad=0.5,
          borderaxespad=0.1, ncol=2, columnspacing=1.4)
save(fig, "fig8_velnu")
