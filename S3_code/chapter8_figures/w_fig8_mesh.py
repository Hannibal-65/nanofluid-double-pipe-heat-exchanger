#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 6 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the Word page with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures."""
"""Figure of the mesh study (Section 8.2) and every number of Section 8.2 (verification).
Section writer W1, 11 October 2026.

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_mesh.py

Reads (read-only):
    analysis/generated/a02_settings.csv, a02_grid_runs.csv, a02_gci.csv, a02_block_M.csv, a02_fre.csv, a02_energy.csv,
        a02_repeat.csv, a02_drift.csv, a02_pass1_check.csv, a01_case_files.csv, a06_bases.csv, a07_hybrid.csv
    the three campaign run tables ALL_RESULTS.csv and every summary.json (annulus-side heat balance, as
        analysis/scripts/a02_verification.py, part 8, computes it)
    axial_profiles.csv of case S1_alh_water_p000_asp_Re800 (second campaign): the worked friction factor
    summary.json of case B4_rig_water_p000_mB_Re800 (first campaign): the worked energy balance
    the two runs of the first campaign's folder grid_check (mesh at Re 2000)
    analysis/scripts/a02_cell_by_hand.py, executed as it stands: the one cell by hand
Writes:
    chapter/figs/out/fig8_mesh.pdf, chapter/num/s8_02.tex, chapter/ledger/s8_02.csv

Only the columns that are used are read from the run tables and the profile files (usecols).
"""
import contextlib
import glob
import io
import json
import math
import os
import runpy
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403

N = Numbers("ve")
V2D = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data"
V3D = "RESULTS_TO_BRING_BACK_V3/data"
V4D = "RESULTS_TO_BRING_BACK_V4/data"
DATA = {"V2": V2D, "V3": V3D, "V4": V4D}
RT = "ALL_RESULTS.csv"
WANT = ["case_id", "block", "set", "fluid", "particle", "phi", "prop_model", "Re", "outer_wall", "rho_nf", "cp_nf", "mu_nf",
        "mdot_nf", "mdot_hw", "V_mean_m_s", "Re_check", "T_bulk_nf_K", "T_nf_in_K", "T_nf_out_K", "T_hw_in_K",
        "T_hw_out_K", "T_bulk_hw_K", "Q_W", "Q_pvc_W", "Nu", "h_W_m2K", "dh_pct", "energy_imbalance_pct", "ref_ratio_h",
        "iter_converged_last"]
C2K = 273.15


def wanted(col):
    return col in WANT


def table(folder):
    return pd.read_csv(f"{folder}/{RT}", usecols=wanted)


V2, V3, V4 = table(V2D), table(V3D), table(V4D)
ALL = pd.concat([V2.assign(camp="V2"), V3.assign(camp="V3"), V4.assign(camp="V4")], ignore_index=True)
assert len(ALL) == 413


def th(n):
    """integer; from five digits on, a thin space between the thousands"""
    return f"{int(n):,}".replace(",", r"\,") if int(n) >= 10000 else f"{int(n)}"


def sci(x, nd=1):
    """a number as a x 10^b for running text"""
    b = math.floor(math.log10(abs(x)))
    return r"\ensuremath{%.*f\times10^{%d}}" % (nd, x / 10 ** b, b)


def celik(f1, f2, f3, h1, h2, h3):
    """The procedure of Celik et al. (2008), Eqs. 3 to 7. 1 = fine grid, 3 = coarse grid."""
    r21, r32 = h2 / h1, h3 / h2
    e21, e32 = f2 - f1, f3 - f2
    s = math.copysign(1, e32 / e21)
    p = 2.0
    for _ in range(500):
        q = math.log((r21 ** p - s) / (r32 ** p - s))
        p_new = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
        if abs(p_new - p) < 1e-13:
            break
        p = p_new
    ext = (r21 ** p * f1 - f2) / (r21 ** p - 1)
    ea = abs((f1 - f2) / f1)
    return dict(r21=r21, r32=r32, e21=e21, e32=e32, p=p, rp=r21 ** p, ext=ext, ea=100 * ea,
                eext=100 * abs((ext - f1) / ext), gci=100 * 1.25 * ea / (r21 ** p - 1))


# =========================================================================== 1. the same settings in every journal
st = pd.read_csv(f"{G}/a02_settings.csv")
same = ["axisymmetric", "energy", "laminar", "p-v coupling", "pressure scheme", "momentum scheme", "energy scheme",
        "criteria (solve)", "gravity lines"]
assert all(st[c].nunique() == 1 for c in same)
assert (st["axisymmetric"].iloc[0], st["laminar"].iloc[0], str(st["p-v coupling"].iloc[0]),
        str(st["pressure scheme"].iloc[0]), str(st["momentum scheme"].iloc[0]), str(st["energy scheme"].iloc[0]),
        int(st["gravity lines"].iloc[0])) == ("yes", "yes", "20", "12", "1", "1", 0)
n_j = len(st)
n_jr = int(st.source.isin(["V2", "V3", "V4"]).sum())
assert (n_j, n_jr) == (441, 413)
N.put("veJournals", n_j, "a02_settings.csv, number of rows (one final-pass journal per run)")
N.put("veJournalsRuns", n_jr, "a02_settings.csv, rows with source V2, V3 or V4")
N.put("veJournalsMesh", n_j - n_jr, "a02_settings.csv, rows of the grid study of 22 September and of the V2 folder grid_check")
crit = st["criteria (solve)"].iloc[0].split()
assert set(crit) == {"1e-6"} and len(crit) == 4
N.put("veResExp", crit[0].split("e-")[1], "a02_settings.csv, column 'criteria (solve)': 1e-6 on the four equations of every journal")
cap = st.groupby("source")["iterate cap"].first()
stab = {src: sorted(set(g)) for src, g in st.groupby("source")["stability iterations"]}
assert cap["V2"] == cap["V3"] == 4000 and cap["V4"] == 6000 and stab["V2"] == [100] and stab["V4"] == [300, 3000]
N.put("veStabEarly", stab["V2"][0], "a02_settings.csv, column 'stability iterations', sources V2, V3 and the mesh runs")
N.put("veStabLate", stab["V4"][0], "a02_settings.csv, column 'stability iterations', source V4 (123 runs)")
N.put("veStabClean", stab["V4"][1], "a02_settings.csv, column 'stability iterations', source V4, block C (4 runs)")

# =========================================================================== 2. the mesh study
gr = pd.read_csv(f"{G}/a02_grid_runs.csv")
gci = pd.read_csv(f"{G}/a02_gci.csv")
bm = pd.read_csv(f"{G}/a02_block_M.csv")
LEN = 1.8
AX = gr[(gr.fluid == "CuO") & (gr.branch == "A")].set_index("grid").sort_values("N_x")
Wg = gr[(gr.fluid == "water") & (gr.branch == "A")].set_index("grid").sort_values("N_x")
assert len(AX) == 10 and len(Wg) == 3 and (AX.N_r == 140).all()
N.put("veGridLevels", len(AX), "a02_grid_runs.csv, CuO, branch A, number of grids")
N.put("veGridNlo", int(AX.N_x.min()), "a02_grid_runs.csv, branch A, smallest N_x")
N.put("veGridNhi", int(AX.N_x.max()), "a02_grid_runs.csv, branch A, largest N_x")
N.put("veGridNr", int(AX.N_r.iloc[0]), "a02_grid_runs.csv, branch A, N_r")
N.put("veGridRe", 800, "a02_grid_runs.csv: the grid study is at Re 800 (A01, Section 9; case names of the grid study)")
N.put("veGridPhi", 5, "a02_grid_runs.csv: CuO at 5 % (A01, Section 9; case names of the grid study)")

# the worked triplet: CuO 5 %, grids A10, A05, A02
f1, f2, f3 = AX.Nu["A10"], AX.Nu["A05"], AX.Nu["A02"]
n1, n2, n3 = int(AX.N_x["A10"]), int(AX.N_x["A05"]), int(AX.N_x["A02"])
ck = celik(f1, f2, f3, LEN / n1, LEN / n2, LEN / n3)
row = gci[(gci.fluid == "CuO") & (gci.quantity == "Nu") & (gci.medium == "A05") & (gci.coarse == "A02")].iloc[0]
assert abs(ck["p"] - row.p) < 1e-9 and abs(ck["gci"] - row.GCI_fine_pct) < 1e-9 and abs(ck["ext"] - row.extrapolated) < 1e-9
assert f"{ck['p']:.2f}" == "1.98" and f"{ck['gci']:.3f}" == "0.014"                   # A02, Table A02-3
sg_ = "a02_grid_runs.csv, CuO, "
N.put("veNfine", n1, sg_ + "grid A10, column N_x")
N.put("veNmed", n2, sg_ + "grid A05, column N_x")
N.put("veNcoarse", n3, sg_ + "grid A02, column N_x")
N.put("veHfine", f"{1000 * LEN / n1:.3f}", "1.8 m / N_x of grid A10, x 1000")
N.put("veHmed", f"{1000 * LEN / n2:.3f}", "1.8 m / N_x of grid A05, x 1000")
N.put("veHcoarse", f"{1000 * LEN / n3:.3f}", "1.8 m / N_x of grid A02, x 1000")
N.put("veNuFine", f"{f1:.6f}", sg_ + "grid A10, column Nu")
N.put("veNuMed", f"{f2:.6f}", sg_ + "grid A05, column Nu")
N.put("veNuCoarse", f"{f3:.6f}", sg_ + "grid A02, column Nu")
N.put("veRtwoone", f"{ck['r21']:.4f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column r21")
N.put("veRthreetwo", f"{ck['r32']:.4f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column r32")
N.put("veEpsTwoOne", f"{ck['e21']:.6f}", sg_ + "Nu of grid A05 minus Nu of grid A10")
N.put("veEpsThreeTwo", f"{ck['e32']:.6f}", sg_ + "Nu of grid A02 minus Nu of grid A05")
N.put("veOrder", f"{ck['p']:.2f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column p")
N.put("veOrderLong", f"{ck['p']:.4f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column p")
N.put("veRp", f"{ck['rp']:.3f}", "r21^p with the two values of a02_gci.csv, three decimals")
N.put("veRpMinus", f"{ck['rp'] - 1:.3f}", "r21^p - 1, three decimals")
N.put("veNuExt", f"{ck['ext']:.6f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column extrapolated")
N.put("veEa", f"{ck['ea']:.4f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column e_a21_pct")
N.put("veEext", f"{ck['eext']:.4f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column fine_minus_ext_pct (magnitude)")
N.put("veGci", f"{ck['gci']:.4f}", "a02_gci.csv, CuO, Nu, A10/A05/A02, column GCI_fine_pct")
q_p = math.log((ck["r21"] ** ck["p"] - 1) / (ck["r32"] ** ck["p"] - 1))
N.put("veQp", fx(q_p, 4), "q(p) of the procedure at the converged p, from r21, r32 of a02_gci.csv")
N.put("veLnEps", f"{math.log(ck['e32'] / ck['e21']):.4f}", "ln(eps32/eps21), Nu of grids A10, A05, A02 in a02_grid_runs.csv")
N.put("veLnR", f"{math.log(ck['r21']):.4f}", "ln(r21)")
assert abs((math.log(ck["e32"] / ck["e21"]) + q_p) / math.log(ck["r21"]) - ck["p"]) < 1e-9


def pv(name):
    """a number of the worked calculation as it is printed"""
    return float(N.items[name][0].replace(r"\ensuremath{-}", "-"))


# the digits printed in the worked calculation give each printed step: a reader who repeats it with the printed
# numbers obtains the printed numbers (the Nusselt numbers carry six decimals because their differences are in the
# third and fourth; r21^p is formed with the converged p to four decimals, veOrderLong)
assert f"{n1 / n2:.4f}" == N.items["veRtwoone"][0] and f"{n2 / n3:.4f}" == N.items["veRthreetwo"][0]
assert f"{pv('veNuMed') - pv('veNuFine'):.6f}" == N.items["veEpsTwoOne"][0]
assert f"{pv('veNuCoarse') - pv('veNuMed'):.6f}" == N.items["veEpsThreeTwo"][0]
assert f"{math.log(pv('veEpsThreeTwo') / pv('veEpsTwoOne')):.4f}" == N.items["veLnEps"][0]
assert f"{math.log(pv('veRtwoone')):.4f}" == N.items["veLnR"][0]
assert f"{math.log((pv('veRtwoone') ** pv('veOrderLong') - 1) / (pv('veRthreetwo') ** pv('veOrderLong') - 1)):.4f}" == f"{pv('veQp'):.4f}"
assert f"{(pv('veLnEps') + pv('veQp')) / pv('veLnR'):.2f}" == N.items["veOrder"][0] == f"{pv('veOrderLong'):.2f}"
assert f"{pv('veRtwoone') ** pv('veOrderLong'):.3f}" == N.items["veRp"][0]
assert f"{pv('veRp') - 1:.3f}" == N.items["veRpMinus"][0]
assert f"{(pv('veRp') * pv('veNuFine') - pv('veNuMed')) / pv('veRpMinus'):.6f}" == N.items["veNuExt"][0]
assert f"{100 * pv('veEpsTwoOne') / pv('veNuFine'):.4f}" == N.items["veEa"][0]
assert f"{100 * (pv('veNuFine') - pv('veNuExt')) / pv('veNuExt'):.4f}" == N.items["veEext"][0]
assert f"{1.25 * pv('veEa') / pv('veRpMinus'):.4f}" == N.items["veGci"][0]
# the results of the calculation, unchanged by the digits of its steps (a02_gci.csv; Table of the mesh study)
assert (N.items["veOrder"][0], N.items["veEa"][0], N.items["veEext"][0], N.items["veGci"][0]) == ("1.98", "0.0236", "0.0112", "0.0140")

# the table of the mesh study (A02, Table A02-3): six rows
ROWS = [("One", "CuO", "Nu", "A05", "A02"), ("Two", "CuO", "Nu", "A06", "A03"), ("Three", "water", "Nu", "A05", "A01"),
        ("Four", "CuO", "dP", "A05", "A02"), ("Five", "CuO", "dP", "A06", "A03"), ("Six", "water", "dP", "A05", "A01")]
sel = []
for tag, fl, q, med, coa in ROWS:
    r = gci[(gci.fluid == fl) & (gci.quantity == q) & (gci.medium == med) & (gci.coarse == coa)].iloc[0]
    assert bool(r.monotonic)
    sel.append(r)
    s_ = f"a02_gci.csv, {fl}, {q}, grids A10/{med}/{coa}, "
    N.put(f"veT{tag}Grids", f"{int(r.N_fine)}, {int(r.N_medium)}, {int(r.N_coarse)}", s_ + "columns N_fine, N_medium, N_coarse")
    N.put(f"veT{tag}R", f"{r.r21:.2f}, {r.r32:.2f}", s_ + "columns r21, r32")
    N.put(f"veT{tag}P", f"{r.p:.2f}", s_ + "column p")
    N.put(f"veT{tag}Ext", sg(r.fine_minus_ext_pct, 3), s_ + "column fine_minus_ext_pct")
    N.put(f"veT{tag}Gci", f"{r.GCI_fine_pct:.3f}" if q == "Nu" else f"{r.GCI_fine_pct:.2f}", s_ + "column GCI_fine_pct")
SEL = pd.DataFrame(sel)
nu_, dp_ = SEL[SEL.quantity == "Nu"], SEL[SEL.quantity == "dP"]
s_ = "a02_gci.csv, the three Nu rows of the table of the mesh study, "
N.put("veOrderLo", f"{nu_.p.min():.2f}", s_ + "smallest p")
N.put("veOrderHi", f"{nu_.p.max():.2f}", s_ + "largest p")
N.put("veGciLo", f"{nu_.GCI_fine_pct.min():.3f}", s_ + "smallest GCI_fine_pct")
N.put("veGciHi", f"{nu_.GCI_fine_pct.max():.3f}", s_ + "largest GCI_fine_pct")
N.put("veExtLo", f"{nu_.fine_minus_ext_pct.min():.3f}", s_ + "smallest fine_minus_ext_pct")
N.put("veExtHi", f"{nu_.fine_minus_ext_pct.max():.3f}", s_ + "largest fine_minus_ext_pct")
assert (f"{nu_.p.min():.2f}", f"{nu_.p.max():.2f}") == ("1.98", "2.18")                # A02, Table A02-1
s_ = "a02_gci.csv, the three pressure-drop rows of the table of the mesh study, "
N.put("vePOrderLo", f"{dp_.p.min():.2f}", s_ + "smallest p")
N.put("vePOrderHi", f"{dp_.p.max():.2f}", s_ + "largest p")
N.put("vePExtLo", f"{dp_.fine_minus_ext_pct.abs().min():.2f}", s_ + "smallest |fine_minus_ext_pct|")
N.put("vePExtHi", f"{dp_.fine_minus_ext_pct.abs().max():.2f}", s_ + "largest |fine_minus_ext_pct|")
N.put("veAxCoarse", f"{AX.dNu_vs_A10_pct['A01']:.2f}", sg_ + "grid A01, column dNu_vs_A10_pct")
N.put("veLastThree", f"{AX.dNu_vs_A10_pct[['A08', 'A09']].abs().max():.3f}", sg_ + "grids A08 and A09, largest |dNu_vs_A10_pct|")
axial_pct = nu_.fine_minus_ext_pct.max()

# radial steps and the near-wall cell
B = gr.set_index(["fluid", "grid"])
rad_w, rad_n = -B.dNu_vs_A10_pct[("water", "B070")], -B.dNu_vs_A10_pct[("CuO", "B070")]
m_w = bm[(bm.fluid == "water") & (bm.quantity == "Nu")].change_pct.iloc[0]
m_n = bm[(bm.fluid == "TiO2_0p6") & (bm.quantity == "Nu")].change_pct.iloc[0]
assert B.wall_drift_pct_of_dT[("water", "B070")] < 1e-4 and B.wall_drift_pct_of_dT[("CuO", "B070")] < 1e-4
s_ = "a02_grid_runs.csv, grid B070 (70 cells across), column dNu_vs_A10_pct with the sign reversed, "
N.put("veRadCoarseW", f"{rad_w:.3f}", s_ + "water")
N.put("veRadCoarseN", f"{rad_n:.3f}", s_ + "CuO")
N.put("veRadFineW", f"{m_w:.3f}", "a02_block_M.csv, water, Nu, column change_pct")
N.put("veRadFineN", f"{m_n:.3f}", "a02_block_M.csv, TiO2_0p6, Nu, column change_pct")
N.put("veRadNlo", int(B.N_r[("water", "B070")]), "a02_grid_runs.csv, grid B070, column N_r")
N.put("veRadNhi", 210, "a02_block_M.csv: mesh B210, 210 cells across (A02, Table A02-5)")
rad = celik(1 + m_w / 100, 1.0, 1 - rad_w / 100, 1 / 210, 1 / 140, 1 / 70)
rad_pct = 100 * (1 - 1 / rad["ext"])
assert f"{rad['p']:.2f}" == "2.81" and f"{-rad_pct:.4f}" == "-0.0265"               # a02_report.txt, part 3
N.put("veRadOrder", f"{rad['p']:.1f}", "procedure of Celik et al. on the two radial steps of water (a02_grid_runs.csv grid B070; "
      "a02_block_M.csv water Nu), as a02_verification.py part 3; a02_report.txt prints 2.81")
N.put("veRadExtShort", f"{rad_pct:.2f}", "the same estimate: distance of the 140-cell mesh from the extrapolated value, two decimals; a02_report.txt prints -0.0265 %")
N.put("veAxExtShort", f"{axial_pct:.2f}", "a02_gci.csv, Nu rows of the table, largest fine_minus_ext_pct, two decimals")
N.put("veMeshTotal", f"{axial_pct + rad_pct:.2f}", "axial distance (a02_gci.csv) plus radial distance (estimate above)")
assert f"{axial_pct + rad_pct:.2f}" == "0.04"                                            # PROJECT_FACTS section 4
wall = gr[gr.branch == "C"].dNu_vs_A10_pct.abs()
assert len(wall) == 4
N.put("veWallLo", f"{wall.min():.3f}", "a02_grid_runs.csv, branch C (four runs), smallest |dNu_vs_A10_pct|")
N.put("veWallHi", f"{wall.max():.3f}", "a02_grid_runs.csv, branch C (four runs), largest |dNu_vs_A10_pct|")
t1 = sorted(gr[gr.branch == "C"].t1_mm.round(3).unique())
N.put("veWallHalf", f"{t1[0]:.3f}", "a02_grid_runs.csv, branch C, column t1_mm, smaller value")
N.put("veWallDouble", f"{t1[1]:.3f}", "a02_grid_runs.csv, branch C, column t1_mm, larger value")
N.put("veWallBase", f"{gr[gr.grid == 'A10'].t1_mm.iloc[0]:.3f}", "a02_grid_runs.csv, grid A10, column t1_mm")
rat = bm[bm.fluid.str.startswith("ratio")]
one = bm[~bm.fluid.str.startswith("ratio")]
assert len(rat) == 6 and f"{rat.change_pct.abs().max():.5f}" == "0.00013"            # A02, Table A02-5
N.put("veRatioMove", f"{rat.change_pct.abs().max():.5f}", "a02_block_M.csv, the six ratio rows, largest |change_pct| (percentage points)")
N.put("veRatioN", len(rat), "a02_block_M.csv, number of ratio rows")
N.put("veRatioBound", f"{10 ** math.ceil(math.log10(rat.change_pct.abs().max())):.3f}", "a02_block_M.csv, largest |change_pct| of the ratio rows, rounded up to the next power of ten")
N.put("veMfluidLo", f"{one.change_pct.min():.3f}", "a02_block_M.csv, the twelve single-fluid rows, smallest change_pct")
N.put("veMfluidHi", f"{one.change_pct.max():.3f}", "a02_block_M.csv, the twelve single-fluid rows, largest change_pct")
N.put("veCellsFine", th(1150 * 210), "mesh B210 of block M: 1150 x 210 cells (A01, Table A01-2)")
rM = bm[(bm.fluid.str.startswith("ratio")) & (bm.quantity == "h_W_m2K")].iloc[0]
N.put("veRatioHfine", f"{rM.B210:.6f}", "a02_block_M.csv, ratio row, h_W_m2K, column B210")
N.put("veRatioHprod", f"{rM.A10:.6f}", "a02_block_M.csv, ratio row, h_W_m2K, column A10")
# mesh at Re 2000: the two extra runs of the first campaign (a02_verification.py, part 2, reads the same files)
base = V2.set_index("case_id").loc["B1_alh_water_p000_asp_Re2000"]
gc = {}
for d in sorted(glob.glob(f"{V2D}/grid_check/*")):
    s = json.load(open(f"{d}/summary.json"))
    gc[s["mesh"]["file"].split("_")[0]] = 100 * (s["final"]["Nu"] / base.Nu - 1)
assert f"{gc['A05']:.4f}" == "0.0012" and f"{gc['B210']:.4f}" == "0.0440"           # a02_report.txt, part 2
N.put("veHiReAx", f"{gc['A05']:.3f}", "summary.json of the run on mesh A05 in the V2 folder grid_check, final Nu, against "
      "case B1_alh_water_p000_asp_Re2000 of the V2 run table")
N.put("veHiReRad", f"{gc['B210']:.3f}", "summary.json of the run on mesh B210 in the V2 folder grid_check, final Nu, against "
      "case B1_alh_water_p000_asp_Re2000 of the V2 run table")
N.put("veHiRe", int(base.Re), "V2 run table, case B1_alh_water_p000_asp_Re2000, column Re")

# =========================================================================== 3. friction in developed flow
fr = pd.read_csv(f"{G}/a02_fre.csv")
ref = fr[fr.case.str.startswith("reference water")].set_index("Re")
FCASE = "S1_alh_water_p000_asp_Re800"
frow = V3.set_index("case_id").loc[FCASE]
XA, XB = 1.2, 1.7
ap = pd.read_csv(f"{V3D}/S1/{FCASE}/axial_profiles.csv", usecols=["x_m", "p_centre_Pa", "u_centre_m_s"])
seg = ap[(ap.x_m >= XA) & (ap.x_m <= XB)]
dpdx = np.polyfit(seg.x_m, seg.p_centre_Pa, 1)[0]
DI = 0.014
dyn = 0.5 * frow.rho_nf * frow.V_mean_m_s ** 2
f_d = -dpdx * DI / dyn
assert abs(f_d * frow.Re_check - ref.loc[800, "fRe_1.2-1.7m"]) < 1e-6
assert f"{f_d * frow.Re_check:.2f}" == "63.99"                                        # PROJECT_FACTS section 4
s_ = f"case {FCASE} (campaign V3, block S1): "
N.put("veFxLo", f"{XA:.1f}", "a02_verification.py, part 4: start of the stretch over which the pressure gradient is fitted")
N.put("veFxHi", f"{XB:.1f}", "a02_verification.py, part 4: end of that stretch")
N.put("veFpts", len(seg), s_ + "axial_profiles.csv, number of wall faces between 1.2 and 1.7 m")
N.put("veFdpdx", f"{-dpdx:.5f}", s_ + "axial_profiles.csv, least-squares slope of p_centre_Pa against x_m between 1.2 and 1.7 m, sign reversed")
N.put("veFrho", f"{frow.rho_nf:.3f}", s_ + "run table, column rho_nf")
N.put("veFvel", f"{frow.V_mean_m_s:.7f}", s_ + "run table, column V_mean_m_s")
N.put("veFmu", f"{1e4 * frow.mu_nf:.3f}", s_ + "run table, column mu_nf x 1e4")
N.put("veFdyn", f"{dyn:.6f}", s_ + "rho_nf x V_mean_m_s^2 / 2")
N.put("veFf", f"{f_d:.5f}", s_ + "friction factor from the fitted gradient")
N.put("veFRe", f"{frow.Re_check:.0f}", s_ + "run table, column Re_check")
N.put("veFReB", f"{ref.loc[800, 'fRe_1.2-1.7m']:.2f}", "a02_fre.csv, reference water, Re 800, column fRe_1.2-1.7m")
N.put("veFReA", f"{ref.loc[400, 'fRe_1.2-1.7m']:.2f}", "a02_fre.csv, reference water, Re 400, column fRe_1.2-1.7m")
N.put("veFDevB", f"{100 * (1 - ref.loc[800, 'fRe_1.2-1.7m'] / 64):.2f}", "a02_fre.csv, Re 800: 100 x (1 - fRe/64)")
N.put("veFDevA", f"{100 * (1 - ref.loc[400, 'fRe_1.2-1.7m'] / 64):.2f}", "a02_fre.csv, Re 400: 100 x (1 - fRe/64)")
N.put("veUcA", f"{ref.loc[400, 'u_c/u_m at 1.45 m']:.4f}", "a02_fre.csv, reference water, Re 400, column u_c/u_m at 1.45 m")
N.put("veUcB", f"{ref.loc[800, 'u_c/u_m at 1.45 m']:.4f}", "a02_fre.csv, reference water, Re 800, column u_c/u_m at 1.45 m")
N.put("veFReHi", f"{ref.loc[2000, 'fRe_1.2-1.7m']:.2f}", "a02_fre.csv, reference water, Re 2000, column fRe_1.2-1.7m")
N.put("veFReMid", f"{ref.loc[1200, 'fRe_1.2-1.7m']:.2f}", "a02_fre.csv, reference water, Re 1200, column fRe_1.2-1.7m")
N.put("veUcHi", f"{50 * ref.loc[2000, 'u_c/u_m at 1.45 m']:.1f}", "a02_fre.csv, Re 2000, u_c/u_m at 1.45 m as a percentage of 2")
N.put("veLhB", f"{ref.loc[800, 'L_h_m']:.2f}", "a02_fre.csv, Re 800, column L_h_m (0.05 Re D)")
N.put("veLhHi", f"{ref.loc[2000, 'L_h_m']:.2f}", "a02_fre.csv, Re 2000, column L_h_m (0.05 Re D)")
# from Re 1200 upward f Re on the stretch 1.2 to 1.7 m lies above 64 and rises with Re (A02, Section 4.3), although the
# centreline velocity has reached 99 % of twice the mean inside the tube at every flow (the criterion of Section 8.3)
hi_fre = [ref.loc[r_, "fRe_1.2-1.7m"] for r_ in (1200, 1600, 2000)]
assert [f"{v:.3f}" for v in hi_fre] == ["64.146", "64.631", "65.454"] and hi_fre == sorted(hi_fre)      # A02, Table of Section 4.3
x99 = pd.read_csv(f"{G}/a03_development.csv", usecols=["set", "Re", "x_uc_99pct_of_2"])
x99 = x99[x99.set == "ref_inlet"].set_index("Re").x_uc_99pct_of_2
assert len(x99) == 5 and x99.max() == x99[2000] and f"{x99[1200]:.2f}" == "0.95" and f"{x99[2000]:.2f}" == "1.58" and x99[2000] < LEN
N.put("veUcCrit", "99", "typed: criterion of a03_water.py, line 141 (centreline velocity >= 0.99 x 2 u_mean), per cent, as waCrit of "
      "Section 8.3; a03_development.csv, set ref_inlet (V3 block S1 water), column x_uc_99pct_of_2: reached 0.32 to 1.58 m "
      "from the inlet at the five flows, inside the 1.8 m tube")
N.put("veFReLong", f"{f_d * frow.Re_check:.3f}", s_ + "f x Re_check, three decimals; equals a02_fre.csv, Re 800, column fRe_1.2-1.7m")
# the digits printed in the worked calculation give its results
dyn_shown = 0.5 * float(f"{frow.rho_nf:.3f}") * float(f"{frow.V_mean_m_s:.7f}") ** 2
shown = float(f"{-dpdx:.5f}") * DI / float(f"{dyn:.6f}") * float(f"{frow.Re_check:.0f}")
assert f"{dyn_shown:.6f}" == f"{dyn:.6f}" and f"{shown:.3f}" == f"{f_d * frow.Re_check:.3f}" == "63.987"

# =========================================================================== 4. energy
en = pd.read_csv(f"{G}/a02_energy.csv")
assert len(en) == 413
worst = en.loc[en.imbalance_tube_pct.abs().idxmax()]
assert worst.case_id == "B1_alh_Cu_p050_mB_Re2000" and f"{abs(worst.imbalance_tube_pct):.3f}" == "0.029"   # A02, Section 4.4
N.put("veEnMax", f"{en.imbalance_tube_pct.abs().max():.3f}", "a02_energy.csv, 413 rows, largest |imbalance_tube_pct| (case B1_alh_Cu_p050_mB_Re2000, V2)")
N.put("veEnMedian", f"{en.imbalance_tube_pct.abs().median():.3f}", "a02_energy.csv, 413 rows, median |imbalance_tube_pct|")
# annulus side: heat given up by the hot water against heat to the tube plus heat through the outer wall
clo = []
for _, r in ALL.iterrows():
    fin = json.load(open(f"{DATA[r.camp]}/{r.block}/{r.case_id}/summary.json"))["final"]
    clo.append(dict(rig=r.outer_wall != "adiabatic", pct=100 * (abs(fin["Q_hw_stream"]) - (r.Q_W + abs(r.Q_pvc_W))) / r.Q_W))
CL = pd.DataFrame(clo)
a_max, r_max = CL[~CL.rig].pct.abs().max(), CL[CL.rig].pct.abs().max()
assert (int((~CL.rig).sum()), int(CL.rig.sum())) == (183, 230)
assert f"{a_max:.4f}" == "0.0610" and f"{r_max:.4f}" == "0.0351"                     # a02_report.txt, part 8
s_ = "every summary.json (final, Q_hw_stream) with columns Q_W and Q_pvc_W of the run tables, as a02_verification.py part 8: "
N.put("veAnnMax", f"{max(a_max, r_max):.3f}", s_ + "largest |closure| over the 413 runs")
N.put("veAnnRigMax", f"{r_max:.3f}", s_ + "largest |closure| over the 230 runs with a convective outer wall")
N.put("veAnnRigN", int(CL.rig.sum()), "run tables, rows with a convective outer wall")
N.put("veAnnAdN", int((~CL.rig).sum()), "run tables, rows with an adiabatic outer wall")

ECASE = "B4_rig_water_p000_mB_Re800"
S = json.load(open(f"{V2D}/B4/{ECASE}/summary.json"))
F, RAW = S["final"], S["raw_fluent"]
erow = V2.set_index("case_id").loc[ECASE]
q_stream = RAW["mdot_nf_inlet"] * F["cp_nf"] * (F["T_out"] - F["T_in"])
assert abs(q_stream / F["Q_stream"] - 1) < 1e-7 and abs(F["imbalance_pct"] - erow.energy_imbalance_pct) < 1e-9
imb = 100 * (F["Q"] - q_stream) / q_stream
assert abs(imb - F["imbalance_pct"]) < 1e-5
q_hw = abs(F["Q_hw_stream"])
cp_hw = q_hw / (RAW["mdot_hw_inlet"] * (F["T_hw_in"] - F["T_hw_out"]))
q_loss = abs(F["Q_pvc_W"])
close = 100 * (q_hw - (F["Q"] + q_loss)) / F["Q"]
s_ = f"summary.json of case {ECASE} (campaign V2, block B4), "
N.put("veEmdot", f"{1000 * RAW['mdot_nf_inlet']:.4f}", s_ + "raw_fluent, mdot_nf_inlet x 1000 (the mass flow of Calculation 8.1)")
N.put("veEcp", f"{F['cp_nf']:.1f}", s_ + "final, cp_nf (specific heat of water at the bulk temperature)")
N.put("veETin", f"{F['T_in']:.2f}", s_ + "final, T_in")
N.put("veETout", f"{F['T_out']:.4f}", s_ + "final, T_out")
N.put("veEdT", f"{F['T_out'] - F['T_in']:.4f}", s_ + "final, T_out - T_in")
N.put("veEQstream", f"{q_stream:.3f}", s_ + "mdot x cp x (T_out - T_in); equals final, Q_stream")
N.put("veEQwall", f"{F['Q']:.3f}", s_ + "final, Q (heat through the inner wall, column Q_W of the run table)")
N.put("veEdiff", f"{abs(F['Q'] - q_stream):.3f}", s_ + "|Q - Q_stream|")
N.put("veEimb", fx(imb, 4), s_ + "100 x (Q - Q_stream) / Q_stream; equals column energy_imbalance_pct of the run table")
N.put("veEmdotHw", f"{1000 * RAW['mdot_hw_inlet']:.3f}", s_ + "raw_fluent, mdot_hw_inlet x 1000")
N.put("veEcpHw", f"{cp_hw:.1f}", s_ + "final, Q_hw_stream / (mdot_hw x (T_hw_in - T_hw_out)): specific heat of the hot water at its bulk temperature")
N.put("veEThIn", f"{F['T_hw_in']:.2f}", s_ + "final, T_hw_in")
N.put("veEThOut", f"{F['T_hw_out']:.4f}", s_ + "final, T_hw_out")
N.put("veEdTh", f"{F['T_hw_in'] - F['T_hw_out']:.4f}", s_ + "final, T_hw_in - T_hw_out")
N.put("veEQhw", f"{q_hw:.2f}", s_ + "final, Q_hw_stream")
N.put("veEQloss", f"{q_loss:.2f}", s_ + "final, Q_pvc_W (heat through the outer wall), magnitude")
N.put("veEQsum", f"{F['Q'] + q_loss:.2f}", s_ + "final, Q + |Q_pvc_W|")
N.put("veEclose", fx(close, 2), s_ + "100 x (Q_hw_stream - Q - |Q_pvc_W|) / Q")
N.put("veEQwallShort", f"{F['Q']:.2f}", s_ + "final, Q, two decimals")

# =========================================================================== 5. repeatability
rp = pd.read_csv(f"{G}/a02_repeat.csv")
r3 = rp[rp.later.str.startswith("V3 R_")]
r4 = rp[rp.later.str.startswith("V4 R_")]
assert len(r3) == 3 and (r3.max_rel == 0).all() and (r3.min_sigfig == 12).all() and len(r4) == 3
N.put("veRepDigits", int(r3.min_sigfig.min()), "a02_repeat.csv, the three rows 'V3 R_...', column min_sigfig")
N.put("veRepQuantities", 8, "a02_verification.py, part 6: list QTY of the eight compared quantities")
rest = r4[r4.min_sigfig >= 6]
third = r4[r4.min_sigfig < 6].iloc[0]
assert len(rest) == 2 and third.later == "V4 R_alh_CuO_p050_asp_Re800"
N.put("veRepSigLo", int(rest.min_sigfig.min()), "a02_repeat.csv, rows 'V4 R_rig_...', smallest min_sigfig")
N.put("veRepSigHi", int(math.floor(-math.log10(rest.max_rel.max()))), "a02_repeat.csv, rows 'V4 R_rig_...', floor(-log10(largest max_rel))")
N.put("veRepThird", f"{100 * third.max_rel:.4f}", "a02_repeat.csv, row 'V4 R_alh_CuO_p050_asp_Re800', column max_rel x 100")
assert (int(rest.min_sigfig.min()), int(math.floor(-math.log10(rest.max_rel.max()))), f"{100 * third.max_rel:.4f}") == (6, 7, "0.0015")
wat = rp[rp.earlier.isin(["V2 B4_rig_water_p000_mB_Re1600", "V2 B4_rig_water_p000_mB_Re2000"])]
N.put("veRepWaterLo", f"{wat.dh_pct.abs().min():.4f}", "a02_repeat.csv, rig water at Re 1600 solved again in V4, |dh_pct|")
N.put("veRepWaterHi", f"{wat.dh_pct.abs().max():.4f}", "a02_repeat.csv, rig water at Re 2000 solved again in V4, |dh_pct|")
hyb = rp[rp.later.str.startswith("V4 C_rig_HYB")]
assert len(hyb) == 3
N.put("veEarlyLo", f"{hyb.dh_pct.abs().min():.2f}", "a02_repeat.csv, the three rows 'V4 C_rig_HYB...', smallest |dh_pct|")
N.put("veEarlyHi", f"{hyb.dh_pct.abs().max():.2f}", "a02_repeat.csv, the three rows 'V4 C_rig_HYB...', largest |dh_pct|")

# =========================================================================== 6. iterative convergence
dr = pd.read_csv(f"{G}/a02_drift.csv")
LIM = 2e-4
assert len(dr) == 413
over = {c: int(((dr.campaign == c) & (dr.wall_drift_K > LIM)).sum()) for c in ("V2", "V3", "V4")}
assert over == {"V2": 30, "V3": 47, "V4": 0}                                          # A02, Table A02-8
N.put("veOutDrift", f"{dr.out_drift_K.max():.3f}", "a02_drift.csv, 413 rows, largest out_drift_K")
N.put("veOutLimit", "0.01", "gate G05 of every summary.json: limit '< 0.01 K' (A02, Section 4.6)")
N.put("veWallDriftThird", sci(dr[dr.campaign == "V4"].wall_drift_K.max()), "a02_drift.csv, campaign V4, largest wall_drift_K")
N.put("veWallLimit", sci(LIM, 0), "a02_verification.py, part 7: LIM, the limit of gate G21 of campaign V4")
N.put("veDriftFirst", over["V2"], "a02_drift.csv, campaign V2, rows with wall_drift_K above 2e-4 K")
N.put("veDriftSecond", over["V3"], "a02_drift.csv, campaign V3, rows with wall_drift_K above 2e-4 K")
N.put("veDriftThird", over["V4"], "a02_drift.csv, campaign V4, rows with wall_drift_K above 2e-4 K")
const = dr[(dr.basefluid != "variable") & (dr.wall_drift_K > LIM)]
N.put("veDriftConst", len(const), "a02_drift.csv, rows above the limit whose basefluid is not variable (constant properties)")
N.put("veIterRef", f"{const.wall_drift_pct_of_dT.max():.3f}", "a02_drift.csv, constant-property rows above the limit, largest wall_drift_pct_of_dT")
assert f"{const.wall_drift_pct_of_dT.max():.3f}" == "0.017"                           # A02, Section 4.6
N.put("veIterRefShort", f"{math.ceil(100 * const.wall_drift_pct_of_dT.max()) / 100:.2f}", "the same value, rounded up to two decimals")
# for the project's fluids: the runs above the limit whose change on a second solve was measured
p1 = pd.read_csv(f"{G}/a02_pass1_check.csv")
sound = p1[p1.case_id.isin(["E_rig_WA_0p6_p006_mA_eqQ_Re2000", "E_rig_TiO2_0p6_p006_mA_eqQ_Re2000"])]
assert len(sound) == 2
proj = max(wat.dh_pct.abs().max(), sound.final_minus_pass1_pct.abs().max())
N.put("veIterProj", f"{math.ceil(1000 * proj) / 1000:.3f}", "largest of: a02_repeat.csv |dh_pct| of rig water at Re 1600 and 2000 solved "
      "again; a02_pass1_check.csv |final_minus_pass1_pct| of the two sound V3 rows above the limit; rounded up to three decimals")
assert f"{math.ceil(1000 * proj) / 1000:.3f}" == "0.005"                              # A02, Section 4.6
quiet = p1[p1.drift_K <= LIM]
N.put("vePassN", len(quiet), "a02_pass1_check.csv, equal-flow rows with drift_K at or below 2e-4 K")
N.put("vePassMax", f"{quiet.final_minus_pass1_pct.abs().max():.3f}", "a02_pass1_check.csv, those rows, largest |final_minus_pass1_pct|")
# the run of the first campaign that is not quoted
v2i = V2.set_index("case_id")
ratio = [v2i.dh_pct[f"B4_rig_TiO2_0p3_p003_mB_Re{r}"] / v2i.dh_pct[f"B4_rig_TiO2_0p6_p006_mB_Re{r}"] for r in (400, 800, 1200, 1600)]
high = v2i.dh_pct["B4_rig_TiO2_0p3_p003_mB_Re2000"] - np.mean(ratio) * v2i.dh_pct["B4_rig_TiO2_0p6_p006_mB_Re2000"]
assert f"{high:.2f}" == "0.07"                                                         # A02, Section 4.6
N.put("veEarlyTi", f"{high:.2f}", "V2 run table, column dh_pct: TiO2 0.3 % set B at Re 2000 minus (mean ratio of 0.3 % to 0.6 % at "
      "Re 400 to 1600) x TiO2 0.6 % set B at Re 2000")
N.put("veEarlyTiIter", int(v2i.iter_converged_last["B4_rig_TiO2_0p3_p003_mB_Re2000"]), "V2 run table, case B4_rig_TiO2_0p3_p003_mB_Re2000, column iter_converged_last")
N.put("veEarlyTiRe", int(v2i.Re["B4_rig_TiO2_0p3_p003_mB_Re2000"]), "V2 run table, case B4_rig_TiO2_0p3_p003_mB_Re2000, column Re")
N.put("veEarlyTiPhi", f"{100 * v2i.phi['B4_rig_TiO2_0p3_p003_mB_Re2000']:.1f}", "V2 run table, case B4_rig_TiO2_0p3_p003_mB_Re2000, column phi x 100")

# how the drift of a run compares with the change that a second solve produced (a02_verification.py, part 9)
dri = dr.set_index(["campaign", "case_id"])
cal = {}
for _, r in rp.iterrows():
    c1, id1 = r.earlier.split(" ")
    d = dri.loc[(c1, id1)]
    if d.wall_drift_K > LIM and r.earlier not in cal:
        cal[r.earlier] = abs(r.dh_pct) / d.wall_drift_pct_of_dT
assert len(cal) == 6 and f"{max(cal.values()):.2f}" == "0.75"                         # a02_report.txt, part 9
N.put("veCalN", len(cal), "a02_repeat.csv with a02_drift.csv: earlier runs above the limit that were solved again")
N.put("veCalMax", f"{max(cal.values()):.2f}", "the same six runs: largest |dh_pct| / wall_drift_pct_of_dT")

cf = pd.read_csv(f"{G}/a01_case_files.csv")
assert len(cf) == 413 and cf.gates_failed.sum() == 0
N.put("veGatesLo", int(cf.gates.min()), "a01_case_files.csv, column gates, smallest value (campaign V2)")
N.put("veGatesHi", int(cf.gates.max()), "a01_case_files.csv, column gates, largest value (campaign V4)")
N.put("veGatesFailed", int(cf.gates_failed.sum()), "a01_case_files.csv, sum of column gates_failed over 413 runs")

# =========================================================================== 7. one cell by hand
with contextlib.redirect_stdout(io.StringIO()):
    CB = runpy.run_path(f"{A}/scripts/a02_cell_by_hand.py")
tph, tpf = CB["T_P_hand"], CB["T_P_field"]
assert f"{tph:.4f}" == "312.3327" and f"{tpf:.4f}" == "312.3324"                     # A02, Section 4.8; PROJECT_FACTS section 4
assert abs(CB["F_e"] - CB["F_w"] - CB["F_s"]) < 2e-11 and CB["CASE"].endswith("ours_water_Re800_62C")
cjs = json.load(open(os.path.join(CB["CASE"], "summary.json")))
assert cjs["mesh"]["file"] == "A10_rig.msh" and cjs["status"] == "PASS"
assert cjs["mesh"]["md5"] == S["mesh"]["md5"]                 # the mesh file of the hand cell is the production mesh
s_ = "a02_cell_by_hand.py (run by this script; it reads the raw files of the 22 September run ours_water_Re800_62C): "
N.put("veCcell", th((CB["J"] - 1) * CB["NX"] + CB["I"]), s_ + "cell number (J - 1) x 1150 + I")
N.put("veCi", CB["I"], s_ + "axial index I")
N.put("veCj", CB["J"], s_ + "radial index J")
N.put("veCx", f"{CB['x_P']:.3f}", s_ + "x_P, the axial position of the cell centre")
N.put("veCrLo", f"{1000 * CB['r_s']:.3f}", s_ + "r_s x 1000, inner radius of the cell")
N.put("veCrHi", f"{1000 * CB['r_n']:.3f}", s_ + "r_n x 1000, the wall")
N.put("veCk", f"{CB['k']:.4f}", s_ + "k, conductivity of the fluid in that run")
N.put("veCcp", f"{CB['cp']:.1f}", s_ + "cp, specific heat of the fluid in that run")
for nm, key in (("E", "a_E"), ("W", "a_W"), ("N", "a_N"), ("S", "a_S"), ("P", "a_P")):
    N.put("veCa" + nm, f"{1e4 * CB[key]:.4f}", s_ + f"coefficient {key} x 1e4")
for nm, key in (("E", "T_E"), ("W", "T_W"), ("N", "T_wall"), ("S", "T_S")):
    N.put("veCT" + nm, f"{CB[key]:.4f}", s_ + f"{key}")
N.put("veCDn", f"{1e4 * CB['D_n']:.4f}", s_ + "D_n x 1e4, conductance to the wall")
N.put("veCDs", f"{1e4 * CB['D_s']:.4f}", s_ + "D_s x 1e4, conductance to the cell below")
N.put("veCDe", f"{1e4 * CB['D_e']:.4f}", s_ + "D_e x 1e4, conductance to each axial neighbour")
N.put("veCFw", f"{1e4 * CB['F_w']:.4f}", s_ + "F_w x 1e4, mass flow through the west face")
N.put("veCTP", f"{tph:.4f}", s_ + "T_P_hand")
N.put("veCTfield", f"{tpf:.4f}", s_ + "T_P_field")
N.put("veCdiff", f"{1000 * (tph - tpf):.2f}", s_ + "(T_P_hand - T_P_field) x 1000")
N.put("veCdiffShort", f"{1000 * (tph - tpf):.1f}", s_ + "(T_P_hand - T_P_field) x 1000, one decimal")
N.put("veCstep", f"{1000 * (CB['T_wall'] - tpf):.0f}", s_ + "(T_wall - T_P_field) x 1000")
N.put("veCstepPct", f"{100 * (tph - tpf) / (CB['T_wall'] - tpf):.1f}", s_ + "difference as a percentage of the wall-to-cell step")
N.put("veCshare", f"{100 * (CB['D_n'] + CB['D_s']) / CB['a_P']:.2f}", s_ + "100 x (D_n + D_s) / a_P")
N.put("veCRe", cjs["final"]["Re"], "summary.json of the run ours_water_Re800_62C, final, Re")
# the balance written from the cell below (a_P is the sum of the four coefficients: the mass flows of the cell balance
# to 1e-11 kg/s), so that the digits printed in the worked calculation reproduce the hand value
assert abs(CB["a_P"] / (CB["a_E"] + CB["a_W"] + CB["a_N"] + CB["a_S"]) - 1) < 1e-7
dTn, dTe, dTw = CB["T_wall"] - CB["T_S"], CB["T_E"] - CB["T_S"], CB["T_W"] - CB["T_S"]
rise = (CB["a_N"] * dTn + CB["a_E"] * dTe + CB["a_W"] * dTw) / CB["a_P"]
assert abs(CB["T_S"] + rise - tph) < 2e-5              # 0.02 mK: the mass flows of the cell balance to 2 parts in 1e8
N.put("veCdTn", f"{dTn:.4f}", s_ + "T_wall - T_S")
N.put("veCdTe", f"{dTe:.4f}", s_ + "T_E - T_S")
N.put("veCdTw", f"{dTw:.4f}", s_ + "T_W - T_S")
N.put("veCrise", f"{rise:.4f}", s_ + "(a_N (T_wall - T_S) + a_E (T_E - T_S) + a_W (T_W - T_S)) / a_P")
def r4(v):
    """a value as it is printed, with four decimals"""
    return float(f"{v:.4f}")



shown = r4(CB["T_S"]) + (r4(1e4 * CB["a_N"]) * r4(dTn) + r4(1e4 * CB["a_E"]) * r4(dTe) + r4(1e4 * CB["a_W"]) * r4(dTw)) / r4(1e4 * CB["a_P"])
assert f"{shown:.4f}" == f"{tph:.4f}", shown          # the printed digits give the printed result

# =========================================================================== 8. the size of the effects beside it
bs = pd.read_csv(f"{G}/a06_bases.csv")
small = bs[(bs.fluid == "palm ash") & (bs.set == "B") & (bs.water_Re == 1200) & (bs.basis == "equal volumetric flow")].iloc[0]
assert f"{small.dh:.2f}" == "-0.23"                                                   # PROJECT_FACTS section 4
N.put("veSmallEffect", fx(small.dh, 2), "a06_bases.csv, palm ash, set B, water_Re 1200, equal volumetric flow, column dh")
tia = bs[(bs.fluid == "TiO2") & (bs.set == "A") & (bs.water_Re == 1200) & (bs.basis == "equal volumetric flow")].iloc[0]
tib = bs[(bs.fluid == "TiO2") & (bs.set == "B") & (bs.water_Re == 1200) & (bs.basis == "equal volumetric flow")].iloc[0]
N.put("veTiA", sg(tia.dh, 2), "a06_bases.csv, TiO2, set A, water_Re 1200, equal volumetric flow, column dh")
N.put("veTiB", sg(tib.dh, 2), "a06_bases.csv, TiO2, set B, water_Re 1200, equal volumetric flow, column dh")
N.put("veEffectRe", int(small.water_Re), "a06_bases.csv, column water_Re of the three rows above")
six = bs[(bs.water_Re == 1200) & (bs.basis == "equal volumetric flow")]
assert len(six) == 6 and six.dh.abs().min() == abs(small.dh) and six.dh.max() == tib.dh
N.put("veEffectN", len(six), "a06_bases.csv, rows with water_Re 1200 and basis 'equal volumetric flow' (three fluids, two sets)")
N.put("veSmallAbs", f"{abs(small.dh):.2f}", "a06_bases.csv, the six rows above, smallest |dh| (palm ash, set B)")
N.put("veFactor", f"{5 * math.floor(abs(small.dh) / (math.ceil(1000 * proj) / 1000) / 5):.0f}",
      "|dh| of palm ash under set B (a06_bases.csv) / the iteration bound of the project's fluids (0.005 %), rounded down to a multiple of 5")
hy = pd.read_csv(f"{G}/a07_hybrid.csv")
assert f"{hy.hyb_minus_mean_h.abs().max():.3f}" == "0.004"                           # PROJECT_FACTS section 4
N.put("veHybMean", f"{hy.hyb_minus_mean_h.abs().max():.3f}", "a07_hybrid.csv, 22 rows, largest |hyb_minus_mean_h|")
REST = 0.01            # a run counts as at rest below this wall drift, % of the wall-to-bulk difference per 100 iterations
N.put("veRestLimit", f"{REST:.2f}", "analysis/scripts/a02_draft_figure.py: threshold of a run 'at rest' in the mesh figure")
N.put("veRestN", int((AX.wall_drift_pct_of_dT < REST).sum()), "a02_grid_runs.csv, CuO, branch A, rows with wall_drift_pct_of_dT below 0.01")
N.write("s8_02")

# =========================================================================== the figure (Word layout: (a) above (b))
FH = 130.0
def box(x0, y0, w, h):
    """axes rectangle in mm from the lower left corner of the figure"""
    return [x0 / 145.0, y0 / FH, w / 145.0, h / FH]
fig = plt.figure(figsize=(WIDE, FH * MM))
ax = fig.add_axes(box(17, 80, 125, 44))
dev = 100 * (AX.Nu / ck["ext"] - 1)
rest_ = AX.wall_drift_pct_of_dT < REST
nn = np.linspace(280, 1180, 200)
ax.plot(nn, dev["A10"] * (n1 / nn) ** ck["p"], color=MUTE, lw=0.8, ls=(0, (4, 2)), zorder=1)
ax.plot(AX.N_x[rest_], dev[rest_], ls="none", marker="s", ms=4.2, mfc=BRAND, mec=BRAND, mew=0.8, zorder=3,
        label=r"CuO 5\,\%, run at rest")
ax.plot(AX.N_x[~rest_], dev[~rest_], ls="none", marker="s", ms=4.2, mfc="white", mec=BRAND, mew=0.9, zorder=3,
        label=r"CuO 5\,\%, wall temperature still moving at the stop")
wrow = gci[(gci.fluid == "water") & (gci.quantity == "Nu")].iloc[0]
devw = 100 * (Wg.Nu / wrow.extrapolated - 1)
restw = Wg.wall_drift_pct_of_dT < REST
ax.plot(Wg.N_x[restw], devw[restw], ls="none", marker="o", ms=4.0, mfc=MUTE, mec=MUTE, mew=0.8, zorder=4, label="water, run at rest")
ax.plot(Wg.N_x[~restw], devw[~restw], ls="none", marker="o", ms=4.0, mfc="white", mec=MUTE, mew=0.9, zorder=4,
        label="water, still moving at the stop")
ax.axhline(0, color=INK, lw=0.6)
ax.text(300, 0.004, "extrapolated value", fontsize=9, color=INK, va="bottom", ha="left")
ax.annotate(r"production mesh: %s\,\%%" % sg(dev["A10"], 3), xy=(n1, dev["A10"]), xytext=(1000, 0.062), fontsize=9,
            ha="center", va="bottom", arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=1, shrinkB=3))
ax.text(500, 0.084, "power law of the observed order, %.2f,\nthrough the production mesh" % ck["p"], fontsize=9,
        color=MUTE, ha="left", va="bottom", linespacing=1.15)
ax.set_xlim(260, 1200)
ax.set_ylim(-0.012, 0.21)
ax.set_xticks(AX.N_x.values)
ax.set_xticklabels([str(v) for v in AX.N_x.values], fontsize=9)
ax.set_xlabel(r"cells along the tube (%d cells across)" % AX.N_r.iloc[0], labelpad=5)
ax.set_ylabel(r"Nu above the extrapolated value, \%")
hgrid(ax)
ax.legend(loc="upper right", handletextpad=0.3, borderaxespad=0.1, labelspacing=0.3, fontsize=9)
panel(ax, "a", x=-0.075)

bx = fig.add_axes(box(17, 22, 70, 40))
w = 0.34
xb = np.array([0.0, 1.0])
wv, nv = [rad_w, m_w], [rad_n, m_n]
bx.bar(xb - w / 2, wv, w, color=MUTE, lw=0, label="water")
bx.bar(xb[:1] + w / 2, nv[:1], w, color=BRAND, lw=0, label=r"CuO 5\,\%")
bx.bar(xb[1:] + w / 2, nv[1:], w, color=SETB, lw=0, hatch="////", edgecolor="white", label=r"TiO$_2$ 0.6\,\%, Set B")
for i in range(2):
    bx.text(xb[i] - w / 2, wv[i] + 0.004, sg(wv[i], 3), ha="center", va="bottom", fontsize=9, color=INK)
    bx.text(xb[i] + w / 2, nv[i] + 0.004, sg(nv[i], 3), ha="center", va="bottom", fontsize=9, color=INK)
bx.set_xticks(xb)
bx.set_xticklabels([r"%d to 140 cells across" % B.N_r[("water", "B070")] + "\nmesh study,\nreference conditions",
                    "140 to 210 cells across,\nthird campaign,\nbridging conditions"], linespacing=1.2, fontsize=9)
bx.tick_params(axis="x", length=0)
bx.set_xlim(-0.55, 1.55)
bx.set_ylim(0, 0.2)
bx.set_yticks([0, 0.05, 0.10, 0.15, 0.20])
bx.set_yticklabels(["0.00", "0.05", "0.10", "0.15", "0.20"])
bx.set_ylabel(r"rise of Nu on the finer mesh, \%")
hgrid(bx)
bx.legend(loc="upper left", bbox_to_anchor=(1.04, 1.0), handlelength=1.2, handletextpad=0.5, borderaxespad=0.0,
          labelspacing=0.4)
panel(bx, "b", x=-0.17)
save(fig, "fig8_mesh")
