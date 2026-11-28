#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 5 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the 145 mm Word text width with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures.

Figure 'fig:ref' and the numbers of Section 8.4 (reproduction of the reference study). Writer W3, 11 October 2026.

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_ref.py
Reads (read-only):
    analysis/generated/a04_enhancements.csv, a04_properties.csv, a04_dp.csv, a04_eq31.csv, a10_tavousi.csv
    RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv                        blocks S1 and S2 (the named runs of the worked calculations)
    RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study/GRID_RESULTS.csv    the ten axial grids (branch A)
Writes: chapter/figs/out/fig8_ref.pdf, chapter/num/s8_04.tex, chapter/ledger/s8_04.csv

Every value used in a worked calculation is tested here: the substitution is evaluated with the numbers AS PRINTED
and must give the result AS PRINTED (function closes()).
"""
import sys
sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import NullLocator  # noqa: E402

V3P = "RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv"
GRIDP = "RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study/GRID_RESULTS.csv"
NOT_PRINTED = ("G" + "z", "x" + "_plus")           # the two columns of PROJECT_FACTS section 5 rule 8: dropped on loading
ORDER = ["Cu", "CuO", "Al2O3", "SiO2", "FlyAsh"]
TAG = {"Cu": "Cu", "CuO": "CuO", "Al2O3": "Al", "SiO2": "Si", "FlyAsh": "FA"}
RES = (400, 800, 1200, 1600, 2000)
D, L = 0.014, 1.8                                   # bore and heated length, m (PROJECT_FACTS section 4)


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


def sci(x, nd=3):
    """1.234e-4 -> 1.234\\times10^{-4} (for math mode)"""
    m, e = f"{x:.{nd}e}".split("e")
    return r"%s\times10^{%d}" % (m, int(e))


N = Numbers("rs")
E = pd.read_csv(f"{G}/a04_enhancements.csv")
P = pd.read_csv(f"{G}/a04_properties.csv").set_index("fluid")
DP = pd.read_csv(f"{G}/a04_dp.csv")
Q = pd.read_csv(f"{G}/a04_eq31.csv")
TV = pd.read_csv(f"{G}/a10_tavousi.csv")
V3 = load(V3P)
S1, S2 = V3[V3.block == "S1"], V3[V3.block == "S2"]
assert len(S1) == 30 and len(S2) == 25
CU = "S1_alh_Cu_p050_asp_Re2000"
WA = "S1_alh_water_p000_asp_Re2000"
cu = S1.set_index("case_id").loc[CU]
wa = S1.set_index("case_id").loc[WA]
cu2 = S2.set_index("case_id").loc["S2_alh_Cu_p050_asp_Re2000"]
SRC1 = f"V3 ALL_RESULTS.csv, case {CU}"
SRCW = f"V3 ALL_RESULTS.csv, case {WA}"

# =========================================================================== the conditions of the thirty runs
assert set(S1.set) == {"alhulaifi"} and set(S1.outer_wall) == {"adiabatic"} and set(S1.bore_m) == {0.08}
assert set(S1.T_nf_in_K) == {295.15} and set(S1.T_hw_in_K) == {335.15} and set(S1.Re_annulus) == {800}
assert cu.phi == 0.05 and cu.dp_nm == 40 and sorted(set(S1.Re)) == list(RES)
N.put("rsRuns", len(S1), "V3 ALL_RESULTS.csv, number of rows of block S1")
N.put("rsTin", f"{cu.T_nf_in_K:.2f}", f"{SRC1}, column T_nf_in_K")
N.put("rsThot", f"{cu.T_hw_in_K:.2f}", f"{SRC1}, column T_hw_in_K")
N.put("rsPhi", f"{cu.phi:.2f}", f"{SRC1}, column phi")
N.put("rsOneMinusPhi", f"{1 - cu.phi:.2f}", f"{SRC1}, 1 - phi")
N.put("rsDpNm", f"{cu.dp_nm:.0f}", f"{SRC1}, column dp_nm")
TC = cu.T_nf_in_K - 273.15
N.put("rsTc", f"{TC:.0f}", f"{SRC1}, T_nf_in_K - 273.15: the temperature in deg C at which we evaluated Eqs. 11 and 12 of the reference study (as a04_reproduction.py, T_C = 22.0)")
grid = load(GRIDP)
ga = grid[(grid.fluid == "CuO") & (grid.branch == "A")].sort_values("N_x")
assert len(ga) == 10 and ga.cells.iloc[-1] == 161000
N.put("rsCells", r"161\,000", "GRID_RESULTS.csv, branch A, finest grid, column cells (= 1150 x 140)")

# =========================================================================== Calculation: properties of the Cu fluid
rw, kw, cw, muw = wa.rho_nf, wa.k_nf, wa.cp_nf, wa.mu_nf            # water as typed into the solver = its Table 2
rp, kp, cpp = P.loc["Cu", ["rho_p", "k_p", "cp_p"]]
assert abs(rw - 999.641) < 1e-3 and abs(kw - 0.601102627) < 1e-6 and abs(cw - 4181.029) < 1e-3 and abs(muw - 0.000954776) < 1e-9
T2 = "the reference study's Table 2 (p. 4)"
N.put("rsRhoW", f"{rw:.3f}", f"{SRCW}, column rho_nf (= {T2})")
N.put("rsKW", f"{kw:.4f}", f"{SRCW}, column k_nf (= {T2})")
N.put("rsCpW", f"{cw:.1f}", f"{SRCW}, column cp_nf (= {T2})")
N.put("rsMuW", sci(muw, 4), f"{SRCW}, column mu_nf (= {T2})")
N.put("rsRhoP", f"{rp:.0f}", f"a04_properties.csv, Cu, column rho_p ({T2}, typed in a04_reproduction.py)")
N.put("rsKP", f"{kp:.1f}", f"a04_properties.csv, Cu, column k_p ({T2}, typed in a04_reproduction.py)")
N.put("rsCpP", f"{cpp:.0f}", f"a04_properties.csv, Cu, column cp_p ({T2}, typed in a04_reproduction.py)")
phi = cu.phi
# density, its Eq. 9
rho = (1 - phi) * rw + phi * rp
assert abs(rho / P.loc["Cu", "rho_nf"] - 1) < 1e-6 and abs(rho / cu.rho_nf - 1) < 1e-6
N.put("rsRhoNf", f"{rho:.2f}", "a04_properties.csv, Cu, column rho_nf (its Eq. 9); equals the run's rho_nf")
N.put("rsRhoR", f"{rho / rw:.4f}", "a04_properties.csv, Cu, column rho_ratio")
closes("Eq. 9", 0.95 * float(f"{rw:.3f}") + 0.05 * rp, f"{rho:.2f}")
closes("rho ratio", float(f"{rho:.2f}") / float(f"{rw:.3f}"), f"{rho / rw:.4f}")
# conductivity, its Eq. 11
al_p, al_w = kp / (rp * cpp), kw / (rw * cw)
f_phi, f_T, f_d, f_a = (1 + phi) ** 1.37, (1 + TC / 70) ** 0.2777, (1 + cu.dp_nm / 150) ** -0.0336, (al_p / al_w) ** 0.01737
kr = 0.8938 * f_phi * f_T * f_d * f_a
assert abs(kr / P.loc["Cu", "k_ratio"] - 1) < 1e-6
N.put("rsAlphaP", sci(al_p), "k_p / (rho_p cp_p) from a04_properties.csv, Cu")
N.put("rsAlphaW", sci(al_w), f"k / (rho cp) of water, {SRCW}")
N.put("rsAlphaR", f"{al_p / al_w:.1f}", "ratio of the two diffusivities above")
N.put("rsKFacPhi", f"{f_phi:.5f}", "(1 + phi)^1.37, phi = 0.05")
N.put("rsKFacT", f"{f_T:.5f}", "(1 + T/70)^0.2777, T = 22 deg C")
N.put("rsKFacD", f"{f_d:.5f}", "(1 + d_p/150)^-0.0336, d_p = 40 nm")
N.put("rsKFacA", f"{f_a:.5f}", "(alpha_p/alpha_bf)^0.01737")
N.put("rsKR", f"{kr:.4f}", "a04_properties.csv, Cu, column k_ratio (its Eq. 11)")
N.put("rsKNf", f"{kr * kw:.4f}", "a04_properties.csv, Cu, column k_nf; equals the run's k_nf")
closes("alpha_p x 1e4", 1e4 * float(f"{kp:.1f}") / (rp * cpp), f"{al_p * 1e4:.3f}")
closes("alpha_w x 1e7", 1e7 * float(f"{kw:.4f}") / (float(f"{rw:.3f}") * float(f"{cw:.1f}")), f"{al_w * 1e7:.3f}")
closes("alpha ratio", float(f"{al_p:.3e}") / float(f"{al_w:.3e}"), f"{al_p / al_w:.1f}")
closes("last bracket of Eq. 11", float(f"{al_p / al_w:.1f}") ** 0.01737, f"{f_a:.5f}")
closes("Eq. 11", 0.8938 * float(f"{f_phi:.5f}") * float(f"{f_T:.5f}") * float(f"{f_d:.5f}") * float(f"{f_a:.5f}"), f"{kr:.4f}")
closes("k_nf", float(f"{kr:.4f}") * float(f"{kw:.4f}"), f"{kr * kw:.4f}")
assert abs(kr * kw / cu.k_nf - 1) < 1e-6
# viscosity, its Eq. 12
m_phi, m_T, m_d = (1 + phi) ** 11.3, (1 + TC / 70) ** -0.038, (1 + cu.dp_nm / 170) ** -0.061
mur = m_phi * m_T * m_d
assert abs(mur / P.loc["Cu", "mu_ratio"] - 1) < 1e-6 and P.mu_ratio.nunique() == 1
N.put("rsMuFacPhi", f"{m_phi:.5f}", "(1 + phi)^11.3, phi = 0.05")
N.put("rsMuFacT", f"{m_T:.5f}", "(1 + T/70)^-0.038, T = 22 deg C")
N.put("rsMuFacD", f"{m_d:.5f}", "(1 + d_p/170)^-0.061, d_p = 40 nm")
N.put("rsMuR", f"{mur:.4f}", "a04_properties.csv, column mu_ratio (its Eq. 12; the same for all five fluids)")
N.put("rsMuNf", sci(mur * muw, 4), "a04_properties.csv, column mu_nf; equals the run's mu_nf")
closes("Eq. 12", float(f"{m_phi:.5f}") * float(f"{m_T:.5f}") * float(f"{m_d:.5f}"), f"{mur:.4f}")
closes("mu_nf", float(f"{mur:.4f}") * float(f"{muw:.4e}") * 1e3, f"{mur * muw * 1e3:.4f}")
assert abs(mur * muw / cu.mu_nf - 1) < 1e-6
chk = P[["chk_rho", "chk_k", "chk_mu", "chk_cp_S1", "chk_cp_S2"]].abs().max().max()
assert chk < 5e-7
N.put("rsPropChk", sci(chk, 0), "a04_properties.csv, largest |chk_*| over the five fluids: hand value against the value in the run table")

# =========================================================================== Calculation: h, Nu and the gain of the Cu fluid
A_s, A_c = np.pi * D * L, np.pi * D ** 2 / 4
N.put("rsArea", f"{A_s:.6f}", "pi D L with D = 0.014 m, L = 1.8 m (A of its Eq. 13)")
N.put("rsQ", f"{cu.Q_W:.2f}", f"{SRC1}, column Q_W")
N.put("rsTw", f"{cu.T_wall_i_K:.3f}", f"{SRC1}, column T_wall_i_K")
N.put("rsTout", f"{cu.T_nf_out_K:.3f}", f"{SRC1}, column T_nf_out_K")
N.put("rsTb", f"{cu.T_bulk_nf_K:.3f}", f"{SRC1}, column T_bulk_nf_K")
N.put("rsDT", f"{cu.dT_wall_bulk_K:.3f}", f"{SRC1}, column dT_wall_bulk_K")
N.put("rsH", f"{cu.h_W_m2K:.1f}", f"{SRC1}, column h_W_m2K")
N.put("rsHW", f"{wa.h_W_m2K:.1f}", f"{SRCW}, column h_W_m2K")
N.put("rsNuCu", f"{cu.Nu:.4f}", f"{SRC1}, column Nu")
N.put("rsNuW", f"{wa.Nu:.4f}", f"{SRCW}, column Nu")
closes("T_b", (295.15 + float(f"{cu.T_nf_out_K:.3f}")) / 2, f"{cu.T_bulk_nf_K:.3f}")
closes("T_w - T_b", float(f"{cu.T_wall_i_K:.3f}") - float(f"{cu.T_bulk_nf_K:.3f}"), f"{cu.dT_wall_bulk_K:.3f}")
N.put("rsImbHW", f"{abs(cu.energy_imbalance_hw_pct):.2f}", f"{SRC1}, column energy_imbalance_hw_pct (heat given up by the hot water against the wall heat)")
N.put("rsNuCuTwo", f"{cu.Nu:.2f}", f"{SRC1}, column Nu, to two decimals (the hand value of the worked calculation)")
closes("h", float(f"{cu.Q_W:.2f}") / (float(f"{A_s:.6f}") * float(f"{cu.dT_wall_bulk_K:.3f}")), f"{cu.h_W_m2K:.1f}")
closes("Nu", float(f"{cu.h_W_m2K:.1f}") * D / float(f"{kr * kw:.4f}"), f"{cu.Nu:.2f}")
e2 = E[E.Re == 2000].set_index("fluid").loc[ORDER]
assert abs(e2.S1_dNu["Cu"] - 100 * (cu.Nu / wa.Nu - 1)) < 1e-9
closes("gain of Cu", 100 * (float(f"{cu.Nu:.4f}") / float(f"{wa.Nu:.4f}") - 1), f"{e2.S1_dNu['Cu']:.2f}")

# =========================================================================== the five gains (rows 1 to 3 of the table)
assert [round(v, 2) for v in e2.published] == [2.52, 6.84, 10.55, 13.79, 17.16]            # A04, Table A04-2
assert [round(v, 2) for v in e2.S1_dNu] == [2.23, 6.75, 10.23, 13.50, 16.85]
PUBSRC = "column published (Alhulaifi 2025, Section 4.1, p. 5; typed in a04_reproduction.py)"
for f_ in ORDER:
    N.put("rsPub" + TAG[f_], f"{e2.published[f_]:.2f}", f"a04_enhancements.csv, Re 2000, {f_}, {PUBSRC}")
    N.put("rsOur" + TAG[f_], f"{e2.S1_dNu[f_]:.2f}", f"a04_enhancements.csv, Re 2000, {f_}, column S1_dNu")
    N.put("rsDiff" + TAG[f_], f"{abs(e2.S1_dNu[f_] - e2.published[f_]):.2f}", f"a04_enhancements.csv, Re 2000, {f_}, |S1_dNu - published|")
gap = (e2.S1_dNu - e2.published).abs()
assert round(gap.max(), 2) == 0.32 and round(gap.min(), 2) == 0.09
N.put("rsGapMax", f"{gap.max():.2f}", "a04_enhancements.csv, Re 2000, max |S1_dNu - published|")
N.put("rsGapMin", f"{gap.min():.2f}", "a04_enhancements.csv, Re 2000, min |S1_dNu - published|")
sp_pub, sp_our, sp_vol = (e2[c].max() - e2[c].min() for c in ("published", "S1_dNu", "S2_dNu"))
assert (round(sp_pub, 2), round(sp_our, 2), round(sp_vol, 2)) == (14.64, 14.62, 3.80)
N.put("rsSpreadPub", f"{sp_pub:.2f}", "a04_enhancements.csv, Re 2000, published: fly ash minus Cu")
N.put("rsSpreadOurs", f"{sp_our:.2f}", "a04_enhancements.csv, Re 2000, S1_dNu: fly ash minus Cu")
N.put("rsSpreadVol", f"{sp_vol:.2f}", "a04_enhancements.csv, Re 2000, S2_dNu: largest minus smallest of the five")
for re_ in RES:                                                                             # the order holds at every Re
    g = E[E.Re == re_].set_index("fluid").loc[ORDER].S1_dNu
    assert list(g.sort_values().index) == ORDER, re_
lo4, hi4 = E[E.Re == 400].S1_dNu, E[E.Re == 2000].S1_dNu

# =========================================================================== row 4: the ten grids
g_pub = 100 * (1 - ga.his_Nu.iloc[-1] / ga.his_Nu.iloc[0])
g_our = 100 * (1 - ga.Nu_ref_inlet.iloc[-1] / ga.Nu_ref_inlet.iloc[0])
assert (round(g_pub, 3), round(g_our, 3)) == (0.141, 0.145)                                 # A04, Section 4.3
N.put("rsGridPub", f"{g_pub:.3f}", "GRID_RESULTS.csv, branch A, column his_Nu (its Table 1, p. 3): fall from grid 1 to grid 10")
N.put("rsGridOurs", f"{g_our:.3f}", "GRID_RESULTS.csv, branch A (CuO 5 %, Re 800), column Nu_ref_inlet: fall from grid 1 to grid 10")
g_bulk = 100 * (1 - ga.Nu.iloc[-1] / ga.Nu.iloc[0])     # editor, 11 Oct: the same fall on the bulk-mean definition
assert abs(g_bulk - 0.182) < 0.001
N.put("rsGridOursBulk", f"{g_bulk:.3f}", "GRID_RESULTS.csv, branch A (CuO 5 %, Re 800), column Nu (bulk-mean): fall from grid 1 to grid 10")

# =========================================================================== row 5: the rise of Nu from Re 400 to 2000
rise = {}
w4, w2 = E[E.Re == 400].water_Nu.iloc[0], E[E.Re == 2000].water_Nu.iloc[0]
rise["water"] = 100 * (w2 / w4 - 1)
for f_ in ORDER:
    rise[f_] = 100 * (E[(E.Re == 2000) & (E.fluid == f_)].S1_Nu.iloc[0] / E[(E.Re == 400) & (E.fluid == f_)].S1_Nu.iloc[0] - 1)
assert round(min(rise.values()), 1) == 63.0 and round(max(rise.values()), 1) == 67.8          # A04, Section 4.5
N.put("rsRiseLo", f"{min(rise.values()):.1f}", "a04_enhancements.csv, S1_Nu and water_Nu: Nu(Re 2000)/Nu(Re 400) - 1, smallest of six fluids (Cu)")
N.put("rsRiseHi", f"{max(rise.values()):.1f}", "a04_enhancements.csv, the same, largest of six fluids (fly ash)")
N.put("rsRiseW", f"{rise['water']:.1f}", "a04_enhancements.csv, water_Nu: Nu(Re 2000)/Nu(Re 400) - 1")
N.put("rsRisePub", "65", "typed: Alhulaifi (2025), Section 4.3, p. 8: 'by up to 65 %'")

# =========================================================================== row 6 and Calculation: pressure drop
d2 = DP[DP.Re == 2000].set_index("fluid")
assert abs(d2.S1_dP["Cu"] - cu.dP_Pa) < 1e-9 and abs(d2.water_dP["Cu"] - wa.dP_Pa) < 1e-9
N.put("rsDpCu", f"{cu.dP_Pa:.2f}", f"{SRC1}, column dP_Pa")
N.put("rsDpW", f"{wa.dP_Pa:.2f}", f"{SRCW}, column dP_Pa")
N.put("rsDpRatio", f"{cu.dP_Pa / wa.dP_Pa:.3f}", "a04_dp.csv, Re 2000, Cu, column dP_ratio")
N.put("rsDpCuPct", f"{d2.S1_ddP['Cu']:.1f}", "a04_dp.csv, Re 2000, Cu, column S1_ddP")
N.put("rsDpFA", f"{d2.S1_dP['FlyAsh']:.1f}", "a04_dp.csv, Re 2000, FlyAsh, column S1_dP")
N.put("rsDpCuPub", "105", "typed: Alhulaifi (2025), Section 4.2, p. 7: 'about 105 %'")
N.put("rsDpFAPub", "150", "typed: Alhulaifi (2025), Section 4.2, p. 7: 'reaches 150 Pa'")
N.put("rsVelCu", f"{cu.V_mean_m_s:.5f}", f"{SRC1}, column V_mean_m_s")
N.put("rsVelW", f"{wa.V_mean_m_s:.5f}", f"{SRCW}, column V_mean_m_s")
N.put("rsVelRatio", f"{cu.V_mean_m_s / wa.V_mean_m_s:.3f}", "a04_dp.csv, Re 2000, Cu, column S1_V")
N.put("rsDpScale", f"{d2.mu_r2_over_rho_r['Cu']:.3f}", "a04_dp.csv, Re 2000, Cu, column mu_r2_over_rho_r")
closes("dP ratio", float(f"{cu.dP_Pa:.2f}") / float(f"{wa.dP_Pa:.2f}"), f"{cu.dP_Pa / wa.dP_Pa:.3f}")
closes("dP rise", 100 * (float(f"{cu.dP_Pa / wa.dP_Pa:.3f}") - 1), f"{d2.S1_ddP['Cu']:.1f}")
closes("V ratio from the runs", float(f"{cu.V_mean_m_s:.5f}") / float(f"{wa.V_mean_m_s:.5f}"), f"{cu.V_mean_m_s / wa.V_mean_m_s:.3f}")
closes("V ratio from the properties", float(f"{mur:.4f}") / float(f"{rho / rw:.4f}"), f"{cu.V_mean_m_s / wa.V_mean_m_s:.3f}")
closes("mu_r^2/rho_r", float(f"{mur:.4f}") ** 2 / float(f"{rho / rw:.4f}"), f"{d2.mu_r2_over_rho_r['Cu']:.3f}")
assert (DP.dP_ratio / DP.mu_r2_over_rho_r - 1).abs().max() < 2e-7                            # every S1 run at Re 400 and 2000

# =========================================================================== row 7 and Calculation: the correlation
q1 = Q[Q.block == "S1"].copy()
assert len(q1) == 30
qc = q1[(q1.fluid == "Cu") & (q1.Re == 2000)].iloc[0]
lam = qc["Lambda"]
mdot = 2000 * np.pi * D * cu.mu_nf / 4
assert abs(mdot / cu.mdot_nf - 1) < 1e-6
N.put("rsMdot", f"{cu.mdot_nf:.5f}", f"{SRC1}, column mdot_nf (= Re pi D mu / 4, its Eq. 4)")
N.put("rsCpRun", f"{cu.cp_nf:.1f}", f"{SRC1}, column cp_nf")
N.put("rsAtube", sci(A_c, 3), "pi D^2 / 4 with D = 0.014 m")
N.put("rsAreaShort", f"{A_s:.5f}", "pi D L with D = 0.014 m, L = 1.8 m")
N.put("rsLam", f"{lam:.1f}", "a04_eq31.csv, block S1, Cu, Re 2000, column Lambda (evaluated as defined in its Eq. 29)")
N.put("rsNuCorr", f"{qc.Nu_eq31:.3f}", "a04_eq31.csv, block S1, Cu, Re 2000, column Nu_eq31 (its Eq. 31)")
N.put("rsNuCuShort", f"{qc.Nu_cfd:.3f}", "a04_eq31.csv, block S1, Cu, Re 2000, column Nu_cfd")
assert qc.cfd_vs_eq31_pct > 0
N.put("rsCorrDevAbs", f"{qc.cfd_vs_eq31_pct:.1f}", "a04_eq31.csv, block S1, Cu, Re 2000, column cfd_vs_eq31_pct (positive: the solved value is above the correlation)")
N.put("rsCorrDev", sg(qc.cfd_vs_eq31_pct, 1), "a04_eq31.csv, block S1, Cu, Re 2000, column cfd_vs_eq31_pct")
closes("mdot", 2000 * np.pi * D * float(f"{mur * muw:.4e}") / 4, f"{cu.mdot_nf:.5f}")
lam_p = (float(f"{cu.mdot_nf:.5f}") * float(f"{cu.cp_nf:.1f}") / (float(f"{kr * kw:.4f}") * L)) ** 2 * float(f"{A_c:.3e}") / float(f"{A_s:.5f}")
closes("its Eq. 29 with the printed inputs", lam_p, f"{lam:.1f}")
closes("its Eq. 31", 5.8648 * float(f"{lam:.1f}") ** 0.1542, f"{qc.Nu_eq31:.3f}")
closes("solved against Eq. 31", 100 * (float(f"{qc.Nu_cfd:.3f}") / float(f"{qc.Nu_eq31:.3f}") - 1), f"{qc.cfd_vs_eq31_pct:.1f}")
assert round(q1.cfd_vs_eq31_pct.min(), 2) == -2.10 and round(q1.cfd_vs_eq31_pct.max(), 2) == 1.46   # A04, Table A04-5
N.put("rsEqLo", fx(q1.cfd_vs_eq31_pct.min(), 1), "a04_eq31.csv, block S1, min cfd_vs_eq31_pct")
N.put("rsEqHi", sg(q1.cfd_vs_eq31_pct.max(), 1), "a04_eq31.csv, block S1, max cfd_vs_eq31_pct")
N.put("rsEqRms", f"{np.sqrt((q1.cfd_vs_eq31_pct ** 2).mean()):.2f}", "a04_eq31.csv, block S1, root mean square of cfd_vs_eq31_pct")
N.put("rsLamLo", f"{q1['Lambda'].min():.2f}", "a04_eq31.csv, block S1, smallest value of column Lambda (water, Re 400)")
N.put("rsLamHi", f"{q1['Lambda'].max():.1f}", "a04_eq31.csv, block S1, largest value of column Lambda (fly ash, Re 2000)")
fit = np.polyfit(np.log(q1["Lambda"]), np.log(q1.Nu_cfd), 1)                                  # as a04_reproduction.py, part 6
res = np.log(q1.Nu_cfd) - np.polyval(fit, np.log(q1["Lambda"]))
r2 = 1 - res.var() / np.log(q1.Nu_cfd).var()
assert (round(float(np.exp(fit[1])), 4), round(float(fit[0]), 4), round(float(r2), 4)) == (5.8238, 0.1551, 0.9977)
N.put("rsRsqPub", "99", "typed: Alhulaifi (2025), Section 4.4, pp. 9-10: 'the value of the R-squared exceeds 99 %'")
FITSRC = "a04_eq31.csv, block S1: least-squares line of ln Nu_cfd on ln of column Lambda (as a04_reproduction.py, part 6; a04_report.txt)"
N.put("rsFitC", f"{np.exp(fit[1]):.4f}", FITSRC + ", coefficient")
N.put("rsFitN", f"{fit[0]:.4f}", FITSRC + ", exponent")
N.put("rsFitR", f"{r2:.3f}", FITSRC + ", R squared")
N.put("rsFitRPct", f"{100 * r2:.1f}", FITSRC + ", R squared in per cent")

# =========================================================================== the thesis of Tavousi (2024)
tv = TV[TV.Re == 1200].set_index("fluid")
assert (round(tv.dNu_fitted_law["SiO2"], 1), round(tv.dNu_fitted_law["CuO"], 1)) == (19.1, 10.4)    # A10, Table A10-4
N.put("rsTavSiPub", f"{tv.printed_dNu['SiO2']:.1f}", "a10_tavousi.csv, SiO2, Re 1200, column printed_dNu (Tavousi 2024, printed p. 119)")
N.put("rsTavCuPub", f"{tv.printed_dNu['CuO']:.1f}", "a10_tavousi.csv, CuO, Re 1200, column printed_dNu (Tavousi 2024, printed p. 119)")
PE = pd.read_csv(f"{G}/a05_pr_exponent.csv")
prr = np.r_[PE.Pr_S1.values, PE.Pr_S2.values] / wa.Pr
N.put("rsTavPrSi", f"{tv.Pr_r['SiO2']:.2f}", "a10_tavousi.csv, SiO2, column Pr_r")
N.put("rsLawPrLo", f"{prr.min():.2f}", "a05_pr_exponent.csv, smallest of Pr_S1 and Pr_S2 over Pr of water (V3, S1 water Re 2000)")
N.put("rsLawPrHi", f"{prr.max():.2f}", "a05_pr_exponent.csv, largest of Pr_S1 and Pr_S2 over Pr of water")
N.put("rsTavSi", f"{tv.dNu_fitted_law['SiO2']:.1f}", "a10_tavousi.csv, SiO2, Re 1200, column dNu_fitted_law")
N.put("rsTavCu", f"{tv.dNu_fitted_law['CuO']:.1f}", "a10_tavousi.csv, CuO, Re 1200, column dNu_fitted_law")

# =========================================================================== Calculation: the specific heat, two weightings
cp_m = ((1 - phi) * rw * cw + phi * rp * cpp) / rho
cp_v = (1 - phi) * cw + phi * cpp
assert abs(cp_m / cu.cp_nf - 1) < 1e-6 and abs(cp_v / cu2.cp_nf - 1) < 1e-6
assert cu.rho_nf == cu2.rho_nf and cu.k_nf == cu2.k_nf and cu.mu_nf == cu2.mu_nf and cu.mdot_nf == cu2.mdot_nf
N.put("rsCpMass", f"{cp_m:.1f}", "a04_properties.csv, Cu, column cp_mass; equals cp_nf of the S1 run")
N.put("rsCpVol", f"{cp_v:.1f}", "a04_properties.csv, Cu, column cp_vol; equals cp_nf of case S2_alh_Cu_p050_asp_Re2000")
N.put("rsCpMassR", f"{cp_m / cw:.3f}", "a04_properties.csv, Cu, column cp_mass_ratio")
N.put("rsCpVolR", f"{cp_v / cw:.3f}", "a04_properties.csv, Cu, column cp_vol_ratio")
N.put("rsRunsTwo", len(S2), "V3 ALL_RESULTS.csv, number of rows of block S2 (the five fluids at five Re; water is shared with S1)")
closes("c_p by mass", (0.95 * float(f"{rw:.3f}") * float(f"{cw:.1f}") + 0.05 * rp * cpp) / float(f"{rho:.2f}"), f"{cp_m:.1f}")
closes("c_p by volume", 0.95 * float(f"{cw:.1f}") + 0.05 * cpp, f"{cp_v:.1f}")
N.write("s8_04")

# =========================================================================== the figure: three panels
# Word layout (145 mm, 9 pt Times New Roman): (a) and (b) side by side on the first row, (c) across the second row
# with its legend beside the axes. Data, markers and colours as in the chapter script.
MK = {"water": ("o", MUTE), "Cu": ("s", "#8C4A2F"), "CuO": ("D", "#3B3B3B"), "Al2O3": ("^", BRAND),
      "SiO2": ("v", VIOLET), "FlyAsh": ("P", AMBER)}
LAB = {"water": "water", "Cu": "Cu", "CuO": "CuO", "Al2O3": r"Al$_2$O$_3$", "SiO2": r"SiO$_2$", "FlyAsh": "fly ash"}
FW, FH = 145.0, 121.0                                   # figure, mm


def mmbox(left, top, w, h):
    """axes from its left edge and top edge in mm from the figure's top-left corner"""
    return [left / FW, 1 - (top + h) / FH, w / FW, h / FH]


fig = plt.figure(figsize=(FW * MM, FH * MM))

# (a) the five published gains beside the re-run
ax = fig.add_axes(mmbox(14.0, 6.5, 56.0, 45.0))
x, w = np.arange(5), 0.37
ax.bar(x - w / 2, e2.published, w, color=PUB, lw=0, label="published")
ax.bar(x + w / 2, e2.S1_dNu, w, color="white", edgecolor=BRAND, lw=0.9, hatch="////", label="this work, re-run")
for i in range(5):
    ax.text(x[i] - w / 2 - 0.01, e2.published.iloc[i] + 0.35, f"{e2.published.iloc[i]:.2f}", ha="center", va="bottom",
            fontsize=FS, color=PUB, rotation=90)
    ax.text(x[i] + w / 2 + 0.01, e2.S1_dNu.iloc[i] + 0.35, f"{e2.S1_dNu.iloc[i]:.2f}", ha="center", va="bottom",
            fontsize=FS, color=BRAND, rotation=90)
ax.set_xticks(x)
ax.set_xticklabels([LAB[f_] for f_ in ORDER])
ax.set_xlim(-0.55, 4.55)
ax.set_ylabel("gain in Nu over water\nat Re\\,=\\,2000, \\%", linespacing=1.1)
ax.set_ylim(0, 27)
ax.set_yticks([0, 5, 10, 15, 20, 25])
ax.tick_params(axis="x", length=0)
hgrid(ax)
ax.legend(loc="upper left", handlelength=1.3, handleheight=0.9, handletextpad=0.5, borderaxespad=0.1, labelspacing=0.3)
ax.text(0.02, 0.775, "largest difference:\n%.2f percentage point" % gap.max(), transform=ax.transAxes, ha="left", va="top",
        fontsize=FS, color=MUTE, linespacing=1.15)
panel(ax, "a", x=-0.03, y=1.025)

# (b) the re-run at all five Reynolds numbers
ax = fig.add_axes(mmbox(87.0, 6.5, 44.0, 45.0))
for f_ in ORDER:
    d = E[E.fluid == f_].sort_values("Re")
    ax.plot(d.Re, d.S1_dNu, color=MK[f_][1], lw=1.0, marker=MK[f_][0], ms=3.8, mfc="white", mec=MK[f_][1], mew=0.95, zorder=3)
    ax.text(2190, d.S1_dNu.iloc[-1] + (0.15 if f_ != 'Cu' else -0.1), LAB[f_], ha="left", va="center", fontsize=FS, color=MK[f_][1])
ax.plot([2000] * 5, e2.published, ls="none", marker="o", ms=7.2, mfc="none", mec=PUB, mew=1.1, zorder=4)
ax.set_xlim(250, 2150)
ax.set_xticks(list(RES))
ax.set_ylim(0, 27)
ax.set_yticks([0, 5, 10, 15, 20, 25])
ax.set_xlabel("tube Reynolds number")
ax.set_ylabel("gain in Nu over water\nat the same Re, \\%", linespacing=1.1)
hgrid(ax)
ax.legend([Line2D([0], [0], ls="none", marker="o", ms=7.2, mfc="none", mec=PUB, mew=1.1),
           Line2D([0], [0], color=INK, lw=1.0, marker="s", ms=3.8, mfc="white", mec=INK, mew=0.95)],
          ["published (Re\\,=\\,2000)", "this work, re-run"], loc="upper left", handlelength=1.6, handletextpad=0.5,
          borderaxespad=0.1, labelspacing=0.3)
ax.set_clip_on(False)
panel(ax, "b", x=-0.03, y=1.025)

# (c) the thirty runs on the published correlation
ax = fig.add_axes(mmbox(14.0, 66.5, 91.0, 44.0))
lam_ = np.logspace(np.log10(0.4), np.log10(42), 200)
ax.plot(lam_, 5.8648 * lam_ ** 0.1542, color=PUB, lw=1.3, zorder=2)
for f_ in ["water"] + ORDER:
    d = q1[q1.fluid == f_]
    ax.plot(d["Lambda"], d.Nu_cfd, ls="none", marker=MK[f_][0], ms=3.9, mfc=MUTE if f_ == "water" else "white",
            mec=MK[f_][1], mew=0.95, label=LAB[f_], zorder=3)
ax.set_xscale("log")
ax.set_xlim(0.4, 42)
ax.set_ylim(4.6, 10.6)
ax.set_xlabel(r"$\lambda$ of the reference study (its Eq.\,29)")
ax.set_ylabel("mean Nusselt number, Nu")
ax.set_xticks([0.5, 1, 2, 5, 10, 20, 40])
ax.set_xticklabels(["0.5", "1", "2", "5", "10", "20", "40"])
ax.xaxis.set_minor_locator(NullLocator())
hgrid(ax)
h_, l_ = ax.get_legend_handles_labels()
leg1 = ax.legend([Line2D([0], [0], color=PUB, lw=1.3)], [r"published Eq.\,31: Nu $= 5.8648\,\lambda^{0.1542}$"],
                 loc="upper left", handlelength=1.5, borderaxespad=0.1)
ax.add_artist(leg1)
ax.legend(h_, l_, loc="upper left", bbox_to_anchor=(1.03, 1.0), ncol=1, handletextpad=0.3, borderaxespad=0.0,
          labelspacing=0.35, title="30 runs of this work", alignment="left")
ax.text(1.03, 0.0, "all 30 runs within\n%s to %s\\,\\%% of the curve" % (
    fx(q1.cfd_vs_eq31_pct.min(), 1).replace(r"\ensuremath{-}", "$-$"), sg(q1.cfd_vs_eq31_pct.max(), 1)),
    transform=ax.transAxes, ha="left", va="bottom", fontsize=FS, color=MUTE, linespacing=1.15)
panel(ax, "c", x=-0.015, y=1.025)
save(fig, "fig8_ref")
