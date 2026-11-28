#!/usr/bin/env python3
"""DRAFT 3 COPY (27 Nov 2026) of w_fig8_water.py: the wall-thermocouple marks and labels removed (the rig has none).
CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 5 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the 145 mm Word text width with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures.

Section 8.3, the base case (water): numbers, Figure fig:water and Figure fig:fields (writer W2, 11 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_water.py              everything
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_water.py --numbers    numbers only
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_water.py --no-fields  numbers and fig8_water only

Reads (read-only)
    analysis/generated/a03_global.csv, a03_development.csv, a03_correlations.csv, a03_resistance.csv,
    a03_local_rig_Re400.csv, a03_local_rig_Re800.csv, a03_local_rig_Re2000.csv, a09_water.csv, a01_case_files.csv,
    a02_repeat.csv
    the run table of the first campaign (V2 ALL_RESULTS.csv), row B4_rig_water_p000_mB_Re800: the properties of that
        run, which a03_water.py read from the same file
    the full field of the same case as re-solved in the third campaign:
        RESULTS_TO_BRING_BACK_V4/data/R/R_rig_water_p000_mB_Re800/field.csv
Writes
    chapter/figs/out/fig8_water.pdf, chapter/figs/out/fig8_fields.pdf (and their previews)
    chapter/num/s8_03.tex, chapter/ledger/s8_03.csv

Every table is loaded with an explicit list of columns, so that no other column of a result file is read or printed.
"""
import sys
sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ARGS = set(sys.argv[1:])
N = Numbers("wa")
V2D = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data"
V4D = "RESULTS_TO_BRING_BACK_V4/data"
RUN = "B4_rig_water_p000_mB_Re800"            # the named run of the worked calculations (first campaign, V2)
FIELD_RUN = "R_rig_water_p000_mB_Re800"       # the same case with its full field kept (third campaign, V4)
D_I, D_O, L_TUBE, K_CU = 0.014, 0.016, 1.8, 385.0   # geometry (PROJECT_FACTS section 4); copper as in the journals
A_I = np.pi * D_I * L_TUBE
RES = [400, 800, 1200, 1600, 2000]


def nd(s):
    return len(s.split(".")[1]) if "." in s else 0


def closes(value, printed, slack=1.0):
    """the value a reader gets from the printed inputs must round to the printed result (within one unit of the
    last printed digit times slack)"""
    assert abs(value - float(printed)) <= slack * 0.5 * 10 ** (-nd(printed)) + 1e-12, (value, printed)


def printed():
    """the numbers as printed, for the closing tests of the worked calculations (signed strings are left out)"""
    return {k: float(v[0]) for k, v in N.items.items() if v[0].replace(".", "").isdigit()}


# water viscosity, Eq. 7 of the reference study (T in K), as in a03_water.py
def mu_w(T):
    return 2.414e-5 * 10 ** (247.8 / (T - 140.0))


# =========================================================================== load
GL = pd.read_csv(f"{G}/a03_global.csv", usecols=[
    "set", "case_id", "Re", "Re_check", "Pr", "flow_L_min_at_22C", "mdot", "V_mean", "T_out_C", "dT_c", "T_bulk_C",
    "T_wall_C", "Q", "h", "Nu", "Nu_inlet", "Nu_lm", "dP", "h_o", "X", "ST", "Shah", "Hausen"])
DV = pd.read_csv(f"{G}/a03_development.csv", usecols=[
    "set", "Re", "L_h_textbook", "x_uc_99pct_of_2", "uc_over_um_exit", "L_t_textbook", "x_centre_T_starts", "theta_c_exit",
    "T_c_exit_minus_in", "Nu_local_0p1m", "T_wall_1p7m_C", "T_wall_min_C", "T_wall_max_C", "q_0p1m", "q_0p9m",
    "q_1p7m", "q_min", "T_id_0p90m_C", "T_bulk_0p90m_C", "Nu_local_0p9m", "x_Nu_min", "Nu_local_min",
    "Nu_local_exit", "visc_factor"])
CR = pd.read_csv(f"{G}/a03_correlations.csv", usecols=["set", "Re", "definition", "Nu", "vs_ST_pct", "vs_Shah_pct",
                                                       "vs_Hausen_pct"])
RS = pd.read_csv(f"{G}/a03_resistance.csv", usecols=["set", "Re", "R_tube_K_per_W", "R_wall", "R_annulus",
                                                     "share_tube_pct", "share_wall_pct", "share_annulus_pct",
                                                     "R_wall_formula"])
W9 = pd.read_csv(f"{G}/a09_water.csv", usecols=["Re", "T_od_090_C", "h_area", "h_tc", "Nu_area", "Nu_tc"]).set_index("Re")
rig = GL[GL.set == "rig"].set_index("Re")
ref = GL[GL.set == "ref_inlet"].set_index("Re")
refb = GL[GL.set == "ref_bulk"].set_index("Re")
ours = GL[GL.set == "ours"].set_index("Re")
dvr = DV[DV.set == "rig"].set_index("Re")
dvf = DV[DV.set == "ref_inlet"].set_index("Re")
rsr = RS[RS.set == "rig"].set_index("Re")
assert list(rig.index) == RES and list(ref.index) == RES and list(ours.index) == [400, 800, 1200, 2000]
assert rig.case_id[800] == RUN and ref.case_id[800] == "S1_alh_water_p000_asp_Re800"

# the properties of the named run: the run table that a03_water.py read
V2 = pd.read_csv(f"{V2D}/ALL_RESULTS.csv", usecols=[
    "case_id", "rho_nf", "cp_nf", "k_nf", "mu_nf", "mdot_nf", "T_nf_in_K", "T_nf_out_K", "T_bulk_nf_K", "T_wall_i_K",
    "T_wall_o_K", "T_bulk_hw_K", "T_hw_in_K", "T_hw_out_K", "Q_W", "h_W_m2K", "Nu", "h_ref_inlet_W_m2K",
    "Nu_ref_inlet", "h_lmtd_W_m2K", "Nu_lmtd", "dT_lm_K", "Re_check", "Pr", "Re", "Re_annulus"]).set_index("case_id")
r8 = V2.loc[RUN]
g8 = rig.loc[800]
assert abs(r8.Q_W - g8.Q) < 1e-9 and abs(r8.h_W_m2K - g8.h) < 1e-9 and abs(r8.Nu - g8.Nu) < 1e-9
SRC_RUN = f"V2 ALL_RESULTS.csv, case {RUN}"
SRC_GL = "a03_global.csv, set rig"

# headline values of A03 and of PROJECT_FACTS section 4, asserted before anything is printed
assert f"{rig.h[400]:.0f}" == "233" and f"{rig.h[2000]:.0f}" == "385"
assert f"{rig.Nu[400]:.2f}" == "5.33" and f"{rig.Nu[2000]:.2f}" == "8.93"
assert f"{g8.h:.1f}" == "285.4" and f"{g8.Nu:.3f}" == "6.582" and f"{g8.Q:.1f}" == "226.1"

# =========================================================================== geometry
N.put("waD", "0.014", "PROJECT_FACTS section 4 (14 mm bore); constant D_I of a03_water.py")
N.put("waL", "1.8", "PROJECT_FACTS section 4 (1.8 m heated length); constant L of a03_water.py")
N.put("waArea", f"{A_I:.6f}", "pi x 0.014 m x 1.8 m; gate G14 of the run report gives 0.079168135 m2")
closes(np.pi * 0.014 * 1.8, N.items["waArea"][0])
N.put("waDo", "0.016", "PROJECT_FACTS section 4 (1 mm wall on a 14 mm bore); constant D_O of a03_water.py")
N.put("waKcu", "385", "copper conductivity of the journals (material copper_sdp2); constant K_CU of a03_water.py")

# =========================================================================== literals typed from a named file and line
N.put("waXa", "0.1", "typed: station of a03_water.py, line 152 (np.interp(0.1, ...)), m")
N.put("waXb", "1.7", "typed: station of a03_water.py, line 158 (np.interp(1.7, ...)), m")
N.put("waXtc", "0.90", "typed: position of the rig's wall thermocouple, a03_water.py, line 159 (np.interp(0.90, ...)), m")
N.put("waXlast", f"{L_TUBE - 1.7:.1f}", "1.8 m (tube length) minus the station at 1.7 m of a03_water.py, line 155, m")
N.put("waCrit", "99", "typed: criterion of a03_water.py, line 141 (centreline velocity >= 0.99 x 2 u_mean), per cent")
N.put("waSemOne", "5", "typed: CONTEXT/FINAL_REPORT_SEM1.txt, line 4187 (Semester 1 report, section 4.8.4, Step 1: acceptance within 5 per cent)")
N.put("waReAnn", f"{int(V2.loc[RUN].Re_annulus)}", f"V2 ALL_RESULTS.csv, case {RUN}, column Re_annulus")
X_TC = float(N.items["waXtc"][0])

# =========================================================================== worked calculation 1: three definitions
def C(TK):
    return TK - 273.15


Tin, Tout, Tw = C(r8.T_nf_in_K), C(r8.T_nf_out_K), C(r8.T_wall_i_K)
Tb = C(r8.T_bulk_nf_K)
N.put("waQ", f"{r8.Q_W:.2f}", f"{SRC_RUN}, column Q_W (W)")
N.put("waTin", f"{Tin:.3f}", f"{SRC_RUN}, column T_nf_in_K minus 273.15")
N.put("waTout", f"{Tout:.3f}", f"{SRC_RUN}, column T_nf_out_K minus 273.15")
N.put("waTw", f"{Tw:.3f}", f"{SRC_RUN}, column T_wall_i_K minus 273.15 (area-mean inner-wall temperature)")
assert abs((Tin + Tout) / 2 - Tb) < 1e-9          # the bulk temperature of the run table is the mean of inlet and outlet
dTb, dTin = Tw - Tb, Tw - Tin
dTout = Tw - Tout
dTlm = (Tout - Tin) / np.log(dTin / dTout)
assert abs(dTlm - r8.dT_lm_K) < 1e-6, (dTlm, r8.dT_lm_K)
N.put("waDTb", f"{dTb:.3f}", f"{SRC_RUN}, T_wall_i_K minus T_bulk_nf_K (K)")
N.put("waDTin", f"{dTin:.3f}", f"{SRC_RUN}, T_wall_i_K minus T_nf_in_K (K)")
N.put("waDTout", f"{dTout:.3f}", f"{SRC_RUN}, T_wall_i_K minus T_nf_out_K (K)")
N.put("waDTlm", f"{dTlm:.3f}", f"{SRC_RUN}, column dT_lm_K; equals (T_out - T_in)/ln[(T_w - T_in)/(T_w - T_out)]")
p = printed()
closes(p["waTw"] - (p["waTin"] + p["waTout"]) / 2, N.items["waDTb"][0], slack=2.2)
closes(p["waTw"] - p["waTin"], N.items["waDTin"][0], slack=2.2)
closes((p["waTout"] - p["waTin"]) / np.log(p["waDTin"] / p["waDTout"]), N.items["waDTlm"][0], slack=2.2)
N.put("waHb", f"{r8.h_W_m2K:.1f}", f"{SRC_RUN}, column h_W_m2K (bulk-mean)")
N.put("waHin", f"{r8.h_ref_inlet_W_m2K:.1f}", f"{SRC_RUN}, column h_ref_inlet_W_m2K (inlet-referenced)")
N.put("waHlm", f"{r8.h_lmtd_W_m2K:.1f}", f"{SRC_RUN}, column h_lmtd_W_m2K (log-mean)")
N.put("waKw", f"{r8.k_nf:.5f}", f"{SRC_RUN}, column k_nf (W/mK, water at the solved bulk temperature)")
N.put("waNub", f"{r8.Nu:.2f}", f"{SRC_RUN}, column Nu (bulk-mean)")
N.put("waNuin", f"{r8.Nu_ref_inlet:.2f}", f"{SRC_RUN}, column Nu_ref_inlet (inlet-referenced)")
N.put("waNulm", f"{r8.Nu_lmtd:.2f}", f"{SRC_RUN}, column Nu_lmtd (log-mean)")
p = printed()
for dT, h, nu in (("waDTb", "waHb", "waNub"), ("waDTin", "waHin", "waNuin"), ("waDTlm", "waHlm", "waNulm")):
    closes(p["waQ"] / (p["waArea"] * p[dT]), N.items[h][0])
    closes(p[h] * p["waD"] / p["waKw"], N.items[nu][0])
assert abs(g8.Nu_inlet - r8.Nu_ref_inlet) < 1e-9 and abs(g8.Nu_lm - r8.Nu_lmtd) < 1e-9

# =========================================================================== the three definitions at the five flows
inl = 100 * (rig.Nu_inlet / rig.Nu - 1)
lm = 100 * (rig.Nu_lm / rig.Nu - 1)
assert f"{inl[400]:.1f}" == "-37.6" and f"{inl[2000]:.1f}" == "-15.3" and f"{lm[400]:.1f}" == "15.8" and f"{lm[2000]:.1f}" == "1.1"
N.put("waInlLo", f"{abs(inl).min():.1f}", f"{SRC_GL}: 100 x (1 - Nu_inlet/Nu), smallest of the five flows (Re 2000)")
N.put("waInlHi", f"{abs(inl).max():.1f}", f"{SRC_GL}: 100 x (1 - Nu_inlet/Nu), largest of the five flows (Re 400)")
N.put("waLmLo", f"{lm.min():.1f}", f"{SRC_GL}: 100 x (Nu_lm/Nu - 1), smallest of the five flows (Re 2000)")
N.put("waLmHi", f"{lm.max():.1f}", f"{SRC_GL}: 100 x (Nu_lm/Nu - 1), largest of the five flows (Re 400)")

# =========================================================================== worked calculation: Re, Pr, the group, Eq. 19
N.put("waMdot", f"{1000 * r8.mdot_nf:.4f}", f"{SRC_RUN}, column mdot_nf x 1000 (g/s)")
N.put("waMu", f"{1e4 * r8.mu_nf:.4f}", f"{SRC_RUN}, column mu_nf x 1e4 (viscosity at the solved bulk temperature, 1e-4 Pa s)")
N.put("waCp", f"{r8.cp_nf:.1f}", f"{SRC_RUN}, column cp_nf (J/kgK)")
N.put("waRe", f"{r8.Re_check:.1f}", f"{SRC_RUN}, column Re_check (4 mdot / pi D mu at the solved bulk temperature)")
N.put("waPr", f"{r8.Pr:.3f}", f"{SRC_RUN}, column Pr")
p = printed()
closes(4 * p["waMdot"] * 1e-3 / (np.pi * p["waD"] * p["waMu"] * 1e-4), N.items["waRe"][0])
closes(p["waMu"] * 1e-4 * p["waCp"] / p["waKw"], N.items["waPr"][0])
assert abs(g8.Re_check - r8.Re_check) < 1e-9 and abs(g8.X - r8.Re_check * r8.Pr * D_I / L_TUBE) < 1e-9
N.put("waRePrDL", f"{g8.X:.1f}", f"{SRC_GL}, Re 800, column X = Re_check x Pr x D/L (the group Re Pr D/L)")
closes(p["waRe"] * p["waPr"] * p["waD"] / p["waL"], N.items["waRePrDL"][0])
assert abs(g8.ST - 1.86 * g8.X ** 0.33) < 1e-9 and abs(g8.Shah - 1.953 * g8.X ** (1 / 3)) < 1e-9
assert abs(g8.Hausen - (3.66 + 0.0668 * g8.X / (1 + 0.04 * g8.X ** (2 / 3)))) < 1e-9
N.put("waST", f"{g8.ST:.3f}", f"{SRC_GL}, Re 800, column ST = 1.86 (Re Pr D/L)^0.33 (Eq. 19 of the reference study)")
closes(1.86 * float(N.items["waRePrDL"][0]) ** 0.33, N.items["waST"][0], slack=3)
N.put("waShah", f"{g8.Shah:.2f}", f"{SRC_GL}, Re 800, column Shah = 1.953 (Re Pr D/L)^(1/3) (Eq. 32 of the reference study)")
N.put("waHausen", f"{g8.Hausen:.2f}", f"{SRC_GL}, Re 800, column Hausen (Eq. 33 of the reference study)")
N.put("waNubLong", f"{g8.Nu:.3f}", f"{SRC_GL}, Re 800, column Nu (bulk-mean)")
cr = CR[CR.set == "rig"].set_index(["definition", "Re"])
crf = CR[CR.set == "ref_inlet"].set_index(["definition", "Re"])
N.put("waSTdev", f"{cr.vs_ST_pct[('bulk-mean', 800)]:.1f}", "a03_correlations.csv, set rig, bulk-mean, Re 800, column vs_ST_pct")
closes(100 * (float(N.items["waNubLong"][0]) / float(N.items["waST"][0]) - 1), N.items["waSTdev"][0])

# =========================================================================== against the correlations, five flows
b_st = cr.vs_ST_pct["bulk-mean"]
assert f"{b_st.max():.1f}" == "11.0" and f"{b_st.min():.1f}" == "5.2"
N.put("waRigSTlo", f"{b_st.min():.1f}", "a03_correlations.csv, set rig, bulk-mean, column vs_ST_pct, smallest of five flows")
N.put("waRigSThi", f"{b_st.max():.1f}", "a03_correlations.csv, set rig, bulk-mean, column vs_ST_pct, largest of five flows (Re 400)")
f_st = crf.vs_ST_pct["bulk-mean"]
assert f"{f_st.max():.1f}" == "4.9" and f"{f_st.min():.1f}" == "0.6"
N.put("waRefSTlo", f"{f_st.min():.1f}", "a03_correlations.csv, set ref_inlet (V3 block S1 water), bulk-mean, column vs_ST_pct, smallest of five flows")
N.put("waRefSThi", f"{f_st.max():.1f}", "a03_correlations.csv, set ref_inlet (V3 block S1 water), bulk-mean, column vs_ST_pct, largest of five flows (Re 400)")
b_sh, b_ha = cr.vs_Shah_pct["bulk-mean"], cr.vs_Hausen_pct["bulk-mean"]
N.put("waRigShLo", fx(b_sh.min(), 1), "a03_correlations.csv, set rig, bulk-mean, column vs_Shah_pct, smallest of five flows")
N.put("waRigShHi", sg(b_sh.max(), 1), "a03_correlations.csv, set rig, bulk-mean, column vs_Shah_pct, largest of five flows (Re 400)")
N.put("waRigHaLo", f"{b_ha.min():.1f}", "a03_correlations.csv, set rig, bulk-mean, column vs_Hausen_pct, smallest of five flows (Re 400)")
N.put("waRigHaHi", f"{b_ha.max():.1f}", "a03_correlations.csv, set rig, bulk-mean, column vs_Hausen_pct, largest of five flows")
assert b_ha.min() > 0
# the three correlations against each other, at the Prandtl number of the reference conditions
sh_st = 100 * (ref.Shah / ref.ST - 1)
sh_ha = 100 * (ref.Shah / ref.Hausen - 1)
st_ha = 100 * (ref.ST / ref.Hausen - 1)
assert f"{sh_st.min():.1f}" == "6.1" and f"{sh_st.max():.1f}" == "6.6" and f"{sh_ha.min():.1f}" == "13.5" and f"{sh_ha.max():.1f}" == "25.1"
assert f"{st_ha.min():.1f}" == "7.0" and f"{st_ha.max():.1f}" == "17.4"
N.put("waShStLo", f"{sh_st.min():.1f}", "a03_global.csv, set ref_inlet: 100 x (Shah/ST - 1), smallest of five flows")
N.put("waShStHi", f"{sh_st.max():.1f}", "a03_global.csv, set ref_inlet: 100 x (Shah/ST - 1), largest of five flows")
N.put("waShHaLo", f"{sh_ha.min():.1f}", "a03_global.csv, set ref_inlet: 100 x (Shah/Hausen - 1), smallest of five flows")
N.put("waShHaHi", f"{sh_ha.max():.1f}", "a03_global.csv, set ref_inlet: 100 x (Shah/Hausen - 1), largest of five flows")
N.put("waStHaLo", f"{st_ha.min():.1f}", "a03_global.csv, set ref_inlet: 100 x (ST/Hausen - 1), smallest of five flows")
N.put("waStHaHi", f"{st_ha.max():.1f}", "a03_global.csv, set ref_inlet: 100 x (ST/Hausen - 1), largest of five flows")
N.put("waRefPr", f"{ref.Pr[800]:.2f}", "a03_global.csv, set ref_inlet, column Pr (the same at the five flows)")
assert ref.Pr.max() - ref.Pr.min() < 1e-9

# =========================================================================== properties that follow temperature
pv_nu = 100 * (ours.Nu / refb.Nu.reindex(ours.index) - 1)
pv_dp = 100 * (ours.dP / refb.dP.reindex(ours.index) - 1)
assert f"{pv_nu.min():.1f}" == "5.0" and f"{pv_nu.max():.1f}" == "5.7" and f"{pv_dp.max():.1f}" == "-9.2" and f"{pv_dp.min():.1f}" == "-11.7"
SRC_PV = "a03_global.csv: set ours (V2 blocks B2, B3) against set ref_bulk (V2 block B1) at Re 400, 800, 1200, 2000"
N.put("waPropNuLo", f"{pv_nu.min():.1f}", f"{SRC_PV}: 100 x (Nu ratio - 1), smallest")
N.put("waPropNuHi", f"{pv_nu.max():.1f}", f"{SRC_PV}: 100 x (Nu ratio - 1), largest")
N.put("waPropDpLo", f"{abs(pv_dp).min():.1f}", f"{SRC_PV}: 100 x (1 - dP ratio), smallest")
N.put("waPropDpHi", f"{abs(pv_dp).max():.1f}", f"{SRC_PV}: 100 x (1 - dP ratio), largest")
visc_wall = 100 * (1 - mu_w(r8.T_wall_i_K) / mu_w(r8.T_bulk_nf_K))
assert f"{visc_wall:.1f}" == "19.2"            # a03_report.txt, section 6, last line
N.put("waViscWall", f"{visc_wall:.0f}", f"{SRC_RUN}: 100 x (1 - mu(T_wall_i_K)/mu(T_bulk_nf_K)), mu from Eq. 7 of the reference study, as in a03_water.py")

# =========================================================================== development (worked calculation: entrance lengths)
SRC_DF = "a03_development.csv, set ref_inlet (V3 block S1 water)"
f8 = dvf.loc[800]
N.put("waRefRe", "800", "a03_global.csv, set ref_inlet, case S1_alh_water_p000_asp_Re800, column Re_check")
assert abs(ref.Re_check[800] - 800) < 1e-9
N.put("waLhText", f"{f8.L_h_textbook:.2f}", f"{SRC_DF}, Re 800, column L_h_textbook = 0.05 Re D (m)")
closes(0.05 * 800 * 0.014, N.items["waLhText"][0])
N.put("waLhSolved", f"{f8.x_uc_99pct_of_2:.2f}", f"{SRC_DF}, Re 800, column x_uc_99pct_of_2 (m)")
coef = dvf.x_uc_99pct_of_2 / (dvf.index.values * D_I)
assert f"{coef.min():.3f}" == "0.057" and f"{coef.max():.3f}" == "0.057"
N.put("waLhCoef", f"{coef[800]:.3f}", f"{SRC_DF}: x_uc_99pct_of_2 / (Re D), the same to three decimals at the five flows")
closes(float(N.items["waLhSolved"][0]) / (800 * 0.014), N.items["waLhCoef"][0])
N.put("waLhLo", f"{dvf.x_uc_99pct_of_2[400]:.2f}", f"{SRC_DF}, Re 400, column x_uc_99pct_of_2 (m)")
N.put("waLhHi", f"{dvf.x_uc_99pct_of_2[2000]:.2f}", f"{SRC_DF}, Re 2000, column x_uc_99pct_of_2 (m)")
assert N.items["waLhLo"][0] == "0.32" and N.items["waLhHi"][0] == "1.58"
N.put("waLtText", f"{f8.L_t_textbook:.2f}", f"{SRC_DF}, Re 800, column L_t_textbook = 0.05 Re Pr D (m)")
N.put("waRefPrLong", f"{ref.Pr[800]:.3f}", "a03_global.csv, set ref_inlet, Re 800, column Pr")
closes(0.05 * 800 * float(N.items["waRefPrLong"][0]) * 0.014, N.items["waLtText"][0])
N.put("waLtOverL", f"{f8.L_t_textbook / L_TUBE:.1f}", f"{SRC_DF}, Re 800: L_t_textbook / 1.8 m")
closes(float(N.items["waLtText"][0]) / 1.8, N.items["waLtOverL"][0])
N.put("waLtLo", f"{dvf.L_t_textbook[400]:.2f}", f"{SRC_DF}, Re 400, column L_t_textbook (m)")
N.put("waLtHi", f"{dvf.L_t_textbook[2000]:.1f}", f"{SRC_DF}, Re 2000, column L_t_textbook (m)")
assert dvf.L_t_textbook.min() > L_TUBE
N.put("waUcLo", f"{dvr.uc_over_um_exit.min():.2f}", "a03_development.csv, set rig, column uc_over_um_exit, smallest of five flows")
N.put("waUcHi", f"{dvr.uc_over_um_exit.max():.2f}", "a03_development.csv, set rig, column uc_over_um_exit, largest of five flows")
assert N.items["waUcLo"][0] == "1.88" and N.items["waUcHi"][0] == "1.89"     # A03 section 4.2 rounds the upper value to 1.90
N.put("waXcStart", f"{dvr.x_centre_T_starts[800]:.1f}", "a03_development.csv, set rig, Re 800, column x_centre_T_starts (m): where the centreline has taken up 1 per cent of the local wall-to-inlet difference")
N.put("waTcLow", f"{dvr.T_c_exit_minus_in[400]:.1f}", "a03_development.csv, set rig, Re 400, column T_c_exit_minus_in (K)")
N.put("waTcE", f"{dvr.T_c_exit_minus_in[800]:.2f}", "a03_development.csv, set rig, Re 800, column T_c_exit_minus_in (K)")
N.put("waTcHigh", f"{dvr.T_c_exit_minus_in[2000]:.3f}", "a03_development.csv, set rig, Re 2000, column T_c_exit_minus_in (K)")

# =========================================================================== along the tube (Figure fig:water a, b)
SRC_DR = "a03_development.csv, set rig"
d8 = dvr.loc[800]
N.put("waTwMin", f"{d8.T_wall_min_C:.1f}", f"{SRC_DR}, Re 800, column T_wall_min_C")
N.put("waTwMax", f"{d8.T_wall_max_C:.1f}", f"{SRC_DR}, Re 800, column T_wall_max_C")
span = dvr.T_wall_max_C - dvr.T_wall_min_C
N.put("waTwSpanE", f"{span[800]:.0f}", f"{SRC_DR}, Re 800: T_wall_max_C minus T_wall_min_C (K)")
N.put("waTwLast", f"{d8.T_wall_max_C - d8.T_wall_1p7m_C:.1f}", f"{SRC_DR}, Re 800: T_wall_max_C minus T_wall_1p7m_C (K over the last 0.1 m)")
N.put("waQwIn", f"{d8.q_0p1m:.0f}", f"{SRC_DR}, Re 800, column q_0p1m (W/m2)")
N.put("waQwMin", f"{d8.q_min:.0f}", f"{SRC_DR}, Re 800, column q_min (W/m2)")
N.put("waQwOut", f"{d8.q_1p7m:.0f}", f"{SRC_DR}, Re 800, column q_1p7m (W/m2)")
N.put("waNuxIn", f"{d8.Nu_local_0p1m:.1f}", f"{SRC_DR}, Re 800, column Nu_local_0p1m")
N.put("waNuxMin", f"{d8.Nu_local_min:.2f}", f"{SRC_DR}, Re 800, column Nu_local_min")
N.put("waNuxMinX", f"{d8.x_Nu_min:.2f}", f"{SRC_DR}, Re 800, column x_Nu_min (m)")
N.put("waNuxExit", f"{d8.Nu_local_exit:.2f}", f"{SRC_DR}, Re 800, column Nu_local_exit (at 1.79 m)")
N.put("waNuxMinLo", f"{dvr.Nu_local_min.min():.2f}", f"{SRC_DR}, column Nu_local_min, smallest of five flows (Re 400)")
N.put("waNuxMinHi", f"{dvr.Nu_local_min.max():.2f}", f"{SRC_DR}, column Nu_local_min, largest of five flows (Re 2000)")
assert dvr.Nu_local_min.min() > 4.36
# worked calculation: the local Nusselt number at x = 0.90 m
N.put("waQwMid", f"{d8.q_0p9m:.1f}", f"{SRC_DR}, Re 800, column q_0p9m (W/m2)")
N.put("waTwMid", f"{d8.T_id_0p90m_C:.3f}", f"{SRC_DR}, Re 800, column T_id_0p90m_C")
N.put("waTbMid", f"{d8.T_bulk_0p90m_C:.3f}", f"{SRC_DR}, Re 800, column T_bulk_0p90m_C")
h_mid = d8.q_0p9m / (d8.T_id_0p90m_C - d8.T_bulk_0p90m_C)
N.put("waHxMid", f"{h_mid:.1f}", f"{SRC_DR}, Re 800: q_0p9m / (T_id_0p90m_C - T_bulk_0p90m_C)")
N.put("waNuxMid", f"{d8.Nu_local_0p9m:.2f}", f"{SRC_DR}, Re 800, column Nu_local_0p9m")
p = printed()
closes(p["waQwMid"] / (p["waTwMid"] - p["waTbMid"]), N.items["waHxMid"][0])
closes(p["waHxMid"] * p["waD"] / p["waKw"], N.items["waNuxMid"][0])

# =========================================================================== worked calculation: the resistances
SRC_RS = "a03_resistance.csv, set rig"
s8 = rsr.loc[800]
Tbh, Two = C(r8.T_bulk_hw_K), C(r8.T_wall_o_K)
N.put("waTbHot", f"{Tbh:.3f}", f"{SRC_RUN}, column T_bulk_hw_K minus 273.15")
N.put("waTwo", f"{Two:.3f}", f"{SRC_RUN}, column T_wall_o_K minus 273.15 (area-mean outer surface of the copper)")
N.put("waDTcu", f"{1000 * (Two - Tw):.1f}", f"{SRC_RUN}, (T_wall_o_K minus T_wall_i_K) x 1000 (mK)")
N.put("waRi", f"{s8.R_tube_K_per_W:.5f}", f"{SRC_RS}, Re 800, column R_tube_K_per_W")
N.put("waRo", f"{s8.R_annulus:.5f}", f"{SRC_RS}, Re 800, column R_annulus")
N.put("waRw", f"{1e5 * s8.R_wall_formula:.2f}", f"{SRC_RS}, Re 800, column R_wall_formula x 1e5 = ln(Do/Di)/(2 pi k L)")
assert f"{1e5 * s8.R_wall:.2f}" == N.items["waRw"][0]          # the solved wall resistance, to three figures
N.put("waRtot", f"{s8.R_tube_K_per_W + s8.R_wall + s8.R_annulus:.5f}", f"{SRC_RS}, Re 800: R_tube_K_per_W + R_wall + R_annulus")
N.put("waShare", f"{s8.share_tube_pct:.1f}", f"{SRC_RS}, Re 800, column share_tube_pct")
N.put("waShareAnn", f"{s8.share_annulus_pct:.1f}", f"{SRC_RS}, Re 800, column share_annulus_pct")
p = printed()
closes(p["waDTb"] / p["waQ"], N.items["waRi"][0])
closes((p["waTbHot"] - p["waTwo"]) / p["waQ"], N.items["waRo"][0])
closes(1e5 * np.log(p["waDo"] / p["waD"]) / (2 * np.pi * p["waKcu"] * p["waL"]), N.items["waRw"][0])
closes(p["waRi"] + p["waRw"] * 1e-5 + p["waRo"], N.items["waRtot"][0], slack=2.2)
closes(100 * p["waRi"] / p["waRtot"], N.items["waShare"][0])
assert f"{rsr.share_tube_pct.max():.1f}" == "40.5" and f"{rsr.share_tube_pct.min():.1f}" == "28.1"
N.put("waShareLo", f"{rsr.share_tube_pct.min():.0f}", f"{SRC_RS}, column share_tube_pct, smallest of five flows (Re 2000)")
N.put("waShareHi", f"{rsr.share_tube_pct.max():.0f}", f"{SRC_RS}, column share_tube_pct, largest of five flows (Re 400)")
N.put("waShareCu", f"{s8.share_wall_pct:.2f}", f"{SRC_RS}, Re 800, column share_wall_pct")
N.put("waUgainLo", f"{rsr.share_tube_pct.min() / 100:.2f}", f"{SRC_RS}: share_tube_pct / 100, smallest (rise of the overall conductance per 1 per cent of h)")
N.put("waUgainHi", f"{rsr.share_tube_pct.max() / 100:.2f}", f"{SRC_RS}: share_tube_pct / 100, largest")

# =========================================================================== Table tab:water and the rig's readings
for re_, tag in zip(RES, ["A", "B", "C", "D", "E"]):
    g = rig.loc[re_]
    N.put(f"waTabRe{tag}", f"{int(V2.loc[g.case_id].Re)}", f"V2 ALL_RESULTS.csv, case {g.case_id}, column Re (nominal)")
    N.put(f"waTabFlow{tag}", f"{g.flow_L_min_at_22C:.3f}", f"{SRC_GL}, Re {re_}, column flow_L_min_at_22C")
    N.put(f"waTabTout{tag}", f"{g.T_out_C:.2f}", f"{SRC_GL}, Re {re_}, column T_out_C")
    N.put(f"waTabTw{tag}", f"{g.T_wall_C:.2f}", f"{SRC_GL}, Re {re_}, column T_wall_C")
    N.put(f"waTabQ{tag}", f"{g.Q:.1f}", f"{SRC_GL}, Re {re_}, column Q")
    N.put(f"waTabDp{tag}", f"{g.dP:.2f}", f"{SRC_GL}, Re {re_}, column dP")
    N.put(f"waTabH{tag}", f"{g.h:.1f}", f"{SRC_GL}, Re {re_}, column h")
    N.put(f"waTabNu{tag}", f"{g.Nu:.2f}", f"{SRC_GL}, Re {re_}, column Nu")
    N.put(f"waTabNuIn{tag}", f"{g.Nu_inlet:.2f}", f"{SRC_GL}, Re {re_}, column Nu_inlet")
    N.put(f"waTabNuLm{tag}", f"{g.Nu_lm:.2f}", f"{SRC_GL}, Re {re_}, column Nu_lm")
    N.put(f"waTabRePrDL{tag}", f"{g.X:.1f}", f"{SRC_GL}, Re {re_}, column X")
    N.put(f"waTabST{tag}", f"{g.ST:.2f}", f"{SRC_GL}, Re {re_}, column ST")
    N.put(f"waTabDev{tag}", sg(cr.vs_ST_pct[("bulk-mean", re_)], 1), f"a03_correlations.csv, set rig, bulk-mean, Re {re_}, column vs_ST_pct")
    N.put(f"waTabShare{tag}", f"{rsr.share_tube_pct[re_]:.1f}", f"{SRC_RS}, Re {re_}, column share_tube_pct")
N.put("waHlo", f"{rig.h[400]:.0f}", f"{SRC_GL}, Re 400, column h")
N.put("waHhi", f"{rig.h[2000]:.0f}", f"{SRC_GL}, Re 2000, column h")
N.put("waNuLo", f"{rig.Nu[400]:.2f}", f"{SRC_GL}, Re 400, column Nu")
N.put("waNuHi", f"{rig.Nu[2000]:.2f}", f"{SRC_GL}, Re 2000, column Nu")
N.put("waQlo", f"{rig.Q[400]:.0f}", f"{SRC_GL}, Re 400, column Q")
N.put("waQhi", f"{rig.Q[2000]:.0f}", f"{SRC_GL}, Re 2000, column Q")
N.put("waHrise", f"{100 * (rig.h[2000] / rig.h[400] - 1):.0f}", f"{SRC_GL}: 100 x (h at Re 2000 / h at Re 400 - 1)")
N.put("waQrise", f"{100 * (rig.Q[2000] / rig.Q[400] - 1):.0f}", f"{SRC_GL}: 100 x (Q at Re 2000 / Q at Re 400 - 1)")
assert N.items["waHrise"][0] == "65" and N.items["waQrise"][0] == "35"
N.put("waRiseLo", f"{rig.dT_c[2000]:.1f}", f"{SRC_GL}, Re 2000, column dT_c (K)")
N.put("waRiseHi", f"{rig.dT_c[400]:.1f}", f"{SRC_GL}, Re 400, column dT_c (K)")
tc = 100 * (1 - W9.h_tc / W9.h_area)
assert (abs(W9.h_area - rig.h) < 1e-6).all() and f"{tc[800]:.2f}" == "2.01"     # a03_report.txt, section 4
N.put("waTcLo", f"{tc.min():.1f}", "a09_water.csv: 100 x (1 - h_tc/h_area), smallest of five flows (Re 2000)")
N.put("waTcHi", f"{tc.max():.1f}", "a09_water.csv: 100 x (1 - h_tc/h_area), largest of five flows (Re 400)")
# the result handed to Section 8.4: water on the reference conditions
N.put("waRefNuLo", f"{ref.Nu[400]:.2f}", "a03_global.csv, set ref_inlet (V3 block S1 water), Re 400, column Nu")
N.put("waRefNuHi", f"{ref.Nu[2000]:.2f}", "a03_global.csv, set ref_inlet (V3 block S1 water), Re 2000, column Nu")

# =========================================================================== Figure fig:fields: layout and caption numbers
# Word copy: the axes are 115 mm wide for the 145 mm text width; their heights are set so that the two stretches stay
# exactly 10 and 30, the values the chapter's caption states.
AXW = 115.0                       # width of the axes in mm, for the 1.8 m of the tube
R_ALL, R_TUBE = 39.0, 8.0         # radius shown in panel (a) and in panels (b), (c), mm
H_ALL = 10.0 * R_ALL * AXW / (1000 * L_TUBE)      # 24.92 mm
H_TUBE = 30.0 * R_TUBE * AXW / (1000 * L_TUBE)    # 15.33 mm
stretch_all = (H_ALL / R_ALL) / (AXW / (1000 * L_TUBE))
stretch_tube = (H_TUBE / R_TUBE) / (AXW / (1000 * L_TUBE))
N.put("waStretchAll", f"{stretch_all:.0f}", "layout of the Word fig8_fields: (%.2f mm per 39 mm of radius) / (115 mm per 1800 mm of length)" % H_ALL)
N.put("waStretchTube", f"{stretch_tube:.0f}", "layout of the Word fig8_fields: (%.2f mm per 8 mm of radius) / (115 mm per 1800 mm of length)" % H_TUBE)
cf = pd.read_csv(f"{G}/a01_case_files.csv", usecols=["campaign", "block", "case_id", "field.csv", "export_tier"])
cf = cf[(cf.campaign == "V4") & (cf.case_id == FIELD_RUN)]
assert len(cf) == 1 and cf["field.csv"].iloc[0] == 1 and cf.block.iloc[0] == "R" and cf.export_tier.iloc[0] == "F"
FIELD = f"{V4D}/R/{FIELD_RUN}/field.csv"
rp = pd.read_csv(f"{G}/a02_repeat.csv", usecols=["later", "earlier", "min_sigfig"])
rp = rp[(rp.later == f"V4 {FIELD_RUN}") & (rp.earlier == f"V2 {RUN}")]
assert len(rp) == 1
N.put("waRepSig", f"{int(rp.min_sigfig.iloc[0])}", f"a02_repeat.csv, row V4 {FIELD_RUN} against V2 {RUN}, column min_sigfig")
N.put("waThot", f"{r8.T_hw_in_K - 273.15:.0f}", f"{SRC_RUN}, column T_hw_in_K minus 273.15")
N.put("waThotOut", f"{r8.T_hw_out_K - 273.15:.2f}", f"{SRC_RUN}, column T_hw_out_K minus 273.15")
N.put("waTinShort", f"{Tin:.0f}", f"{SRC_RUN}, column T_nf_in_K minus 273.15")
N.put("waToutShort", f"{Tout:.2f}", f"{SRC_RUN}, column T_nf_out_K minus 273.15")
N.put("waDTbShort", f"{dTb:.1f}", f"{SRC_RUN}, T_wall_i_K minus T_bulk_nf_K (K)")
N.put("waDTannShort", f"{Tbh - Two:.1f}", f"{SRC_RUN}, T_bulk_hw_K minus T_wall_o_K (K)")
N.put("waUm", f"{1000 * g8.V_mean:.1f}", f"{SRC_GL}, Re 800, column V_mean x 1000 (mm/s); printed in panel (c) of fig8_fields")

if "--numbers" in ARGS:
    N.write("s8_03")
    sys.exit(0)

# =========================================================================== Figure fig:water
# Word layout (145 mm, 9 pt Times New Roman): (a) and (b), both against x, side by side on the first row; (c) across
# the second row with its legend beside the axes.
loc = {re_: pd.read_csv(f"{G}/a03_local_rig_Re{re_}.csv", usecols=["x_m", "T_wall_K", "T_bulk_nf_K", "T_centre_K",
                                                                    "Nu_local", "T_bulk_hw_K"]) for re_ in (400, 800, 2000)}
FWW, FHW = 145.0, 123.0


def mmbox(left, top, w, h):
    return [left / FWW, 1 - (top + h) / FHW, w / FWW, h / FHW]


fig = plt.figure(figsize=(FWW * MM, FHW * MM))

# (a) temperatures along the tube, rig water at Re 800
ax = fig.add_axes(mmbox(12.5, 8.0, 62.0, 45.0))
a = loc[800]
ax.plot(a.x_m, a.T_bulk_hw_K - 273.15, color=INK, lw=1.1, ls=(0, (4, 2)))
ax.plot(a.x_m, a.T_wall_K - 273.15, color=COPPER, lw=1.7)
ax.plot(a.x_m, a.T_bulk_nf_K - 273.15, color=BRAND, lw=1.3)
ax.plot(a.x_m, a.T_centre_K - 273.15, color=BRAND, lw=1.1, ls=(0, (1, 1.6)))
ax.set_xlim(0, 1.8)
ax.set_ylim(18, 60)
ax.set_xticks([0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8])
ax.set_xlabel(r"distance from the cold inlet $x$, m")
ax.set_ylabel(r"temperature, °C")
hgrid(ax)
ax.text(0.9, 55.4, r"hot water in the annulus, bulk ($\leftarrow$ flow)", ha="center", va="bottom", fontsize=FS)
ax.text(0.47, 35.6, "inner wall of the tube", ha="center", va="bottom", fontsize=FS, color="#9A5524", rotation=12)
ax.text(0.86, 26.1, r"water in the tube, bulk ($\rightarrow$ flow)", ha="center", va="bottom", fontsize=FS, color=BRAND,
        rotation=7.5)
ax.text(1.78, 18.4, "water in the tube, centerline", ha="right", va="bottom", fontsize=FS, color=BRAND)
panel(ax, "a", x=-0.03, y=1.055)

# (b) local Nusselt number at three flows
ax = fig.add_axes(mmbox(88.0, 8.0, 55.0, 45.0))
sty = {400: dict(color=INK, lw=1.1, ls=(0, (4, 2))), 800: dict(color=BRAND, lw=1.5), 2000: dict(color=INK, lw=1.1, ls=(0, (5, 1.5, 1, 1.5)))}
for re_ in (400, 800, 2000):
    s = loc[re_][loc[re_].x_m > 0.02]
    ax.plot(s.x_m, s.Nu_local, **sty[re_])
for y_ in (3.66, 4.36):
    ax.axhline(y_, color=MUTE, lw=0.6, ls=(0, (1, 1.5)))
ax.text(1.78, 3.45, "developed flow: 3.66 and 4.36", ha="right", va="top", fontsize=FS, color=MUTE)
ax.set_xlim(0, 1.8)
ax.set_ylim(1.5, 20)
ax.set_xticks([0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8])
ax.set_yticks([2, 4, 6, 8, 10, 12, 14, 16, 18, 20])
ax.set_xlabel(r"distance from the cold inlet $x$, m")
ax.set_ylabel(r"local Nusselt number")
hgrid(ax)
ax.legend([Line2D([0], [0], **sty[r_]) for r_ in (2000, 800, 400)], ["Re = 2000", "Re = 800", "Re = 400"],
          loc="upper center", bbox_to_anchor=(0.58, 1.0), handlelength=2.6, labelspacing=0.3, borderaxespad=0)
panel(ax, "b", x=-0.03, y=1.055)

# (c) mean Nusselt number on three definitions against the three correlations, in Re Pr D/L
ax = fig.add_axes(mmbox(12.5, 70.0, 88.0, 42.0))
xx = np.linspace(14, 106, 200)
c19, c32, c33 = 1.86 * xx ** 0.33, 1.953 * xx ** (1 / 3), 3.66 + 0.0668 * xx / (1 + 0.04 * xx ** (2 / 3))
ax.fill_between(xx, c33, c32, color=WASH, lw=0, zorder=0)
ax.plot(xx, c32, color=MUTE, lw=0.9, ls=(0, (4, 2)), zorder=1)
ax.plot(xx, c19, color=MUTE, lw=0.9, zorder=1)
ax.plot(xx, c33, color=MUTE, lw=0.9, ls=(0, (1, 1.5)), zorder=1)
ax.plot(rig.X, rig.Nu_lm, ls="none", marker="s", ms=3.6, mfc=INK, mec="white", mew=0.5, zorder=3)
ax.plot(rig.X, rig.Nu, ls="none", marker="o", ms=4.4, mfc=BRAND, mec="white", mew=0.5, zorder=4)
ax.plot(rig.X, rig.Nu_inlet, ls="none", marker="^", ms=4.2, mfc=INK, mec="white", mew=0.5, zorder=3)
ax.set_xlim(4, 121)
ax.set_xticks([20, 40, 60, 80, 100])
ax.set_ylim(1.9, 10.2)
ax.set_yticks([2, 4, 6, 8, 10])
ax.set_xlabel(r"$\mathrm{Re}\,\mathrm{Pr}\,D/L$ of the water in the tube")
ax.set_ylabel(r"mean Nusselt number")
hgrid(ax)
for re_ in RES:
    ax.plot([rig.X[re_]] * 2, [1.9, 2.12], color=MUTE, lw=0.5)
    ax.text(rig.X[re_], 2.2, ("Re = " if re_ == 400 else "") + f"{re_}", ha="center", va="bottom", fontsize=FS, color=MUTE)
ax.text(107.0, c32[-1], "Eq. 32", ha="left", va="center", fontsize=FS, color=MUTE)
ax.text(107.0, c19[-1] - 0.08, "Eq. 19", ha="left", va="center", fontsize=FS, color=MUTE)
ax.text(107.0, c33[-1] - 0.25, "Eq. 33", ha="left", va="center", fontsize=FS, color=MUTE)
hd = [Line2D([0], [0], ls="none", marker="s", ms=3.6, mfc=INK, mec="white", mew=0.5),
      Line2D([0], [0], ls="none", marker="o", ms=4.4, mfc=BRAND, mec="white", mew=0.5),
      Line2D([0], [0], ls="none", marker="^", ms=4.2, mfc=INK, mec="white", mew=0.5)]
ax.legend(hd, ["solved, log-mean", "solved, bulk-mean", "solved, inlet-referenced"], loc="upper left",
          bbox_to_anchor=(1.03, 1.0), handletextpad=0.3, borderaxespad=0.0, labelspacing=0.35)
panel(ax, "c", x=-0.03, y=1.055)
save(fig, "fig8_water")
N.write("s8_03")
if "--no-fields" in ARGS:
    sys.exit(0)

# =========================================================================== Figure fig:fields
F = pd.read_csv(FIELD, usecols=["x_m", "r_m", "T_K", "u_axial_m_s", "zone"])
F["xi"] = F.x_m.round(9)
F["ri"] = F.r_m.round(10)
Tg = F.pivot(index="ri", columns="xi", values="T_K").sort_index().sort_index(axis=1)
Ug = F.pivot(index="ri", columns="xi", values="u_axial_m_s").sort_index().sort_index(axis=1)
assert Tg.shape == (141, 1151), Tg.shape
assert int(Tg.isna().sum().sum()) <= 8            # the end points of the two wall lines are not in the export
Tg = Tg.ffill(axis=1).bfill(axis=1)
Ug = Ug.ffill(axis=1).bfill(axis=1)
xg = Tg.columns.values
rg = 1000 * Tg.index.values                       # mm
TC = Tg.values - 273.15
UM = g8.V_mean
UU = Ug.values / UM
# the field is that of the named run: the third campaign repeats the first to six significant figures or more
i_ax = 0
assert abs(TC[i_ax, -1] - 22.0 - dvr.T_c_exit_minus_in[800]) < 0.02, (TC[i_ax, -1], dvr.T_c_exit_minus_in[800])
tube = rg <= 7.0 + 1e-9

# colour maps that stay monotonic in lightness, so that the fields read in grey print
def lstar(hexc):
    c = np.array([int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    y = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    return 116 * y ** (1 / 3) - 16 if y > 0.008856 else 903.3 * y


T_STOPS = ["#E6F0FA", "#D3E3F4", "#F1DCC2", "#F5CBA9", "#F0B287", "#E8965F", "#DC7B45", "#CC6232", "#B94E25"]
U_STOPS = ["#FFFFFF", "#DCE8F7", "#A9C8EE", "#6EA2DE", "#3F7CC4", "#1D4F91", "#12335F"]
for stops in (T_STOPS, U_STOPS):
    ls_ = [lstar(c_) for c_ in stops]
    assert all(a_ > b_ for a_, b_ in zip(ls_, ls_[1:])), ls_
CM_T = LinearSegmentedColormap.from_list("ch8_T", T_STOPS, N=256)
CM_U = LinearSegmentedColormap.from_list("ch8_U", U_STOPS, N=256)

plt.rcParams["savefig.dpi"] = 500
# Word layout: 145 mm wide, 9 pt lettering; the axes are AXW = 115 mm wide (set with the stretches above)
FW = WIDE / MM                                     # 145 mm
LEFT, TOP, GAP, BOT = 12.5, 6.5, 8.0, 10.5
FH = TOP + H_ALL + GAP + H_TUBE + GAP + H_TUBE + BOT
fig = plt.figure(figsize=(WIDE, FH * MM))


def box(y_top_mm, h_mm, left=LEFT, w=AXW):
    return [left / FW, 1 - (y_top_mm + h_mm) / FH, w / FW, h_mm / FH]


axA = fig.add_axes(box(TOP, H_ALL))
axB = fig.add_axes(box(TOP + H_ALL + GAP, H_TUBE))
axC = fig.add_axes(box(TOP + H_ALL + GAP + H_TUBE + GAP, H_TUBE))
cxT = fig.add_axes(box(TOP, H_ALL + GAP + H_TUBE, left=LEFT + AXW + 2.0, w=2.6))
cxU = fig.add_axes(box(TOP + H_ALL + GAP + H_TUBE + GAP, H_TUBE, left=LEFT + AXW + 2.0, w=2.6))
TMIN, TMAX = 22.0, 55.0


def on_line(Z, level, x0, rows):
    """the point (x0, r) at which the field Z takes the value level, on the rows given (for the label of an isoline)"""
    j = int(np.abs(xg - x0).argmin())
    z, r_ = Z[rows, j], rg[rows]
    if z[0] > z[-1]:
        z, r_ = z[::-1], r_[::-1]
    return (xg[j], float(np.interp(level, z, r_)))


ann = rg >= 8.0 - 1e-9
XX, RR = np.meshgrid(xg, rg)
kw_line = dict(colors=INK, linewidths=0.45)

# (a) temperature in the whole solved domain
imT = axA.pcolormesh(XX, RR, TC, cmap=CM_T, vmin=TMIN, vmax=TMAX, shading="gouraud", rasterized=True)
csA = axA.contour(XX[tube], RR[tube], TC[tube], levels=[25, 30], **kw_line)
axA.clabel(csA, fmt="%.0f", fontsize=FS, inline_spacing=2,
           manual=[on_line(TC, 25, 1.50, tube), on_line(TC, 30, 1.20, tube)])
csA2 = axA.contour(XX[ann], RR[ann], TC[ann], levels=[40, 50, 54], **kw_line)
axA.clabel(csA2, fmt="%.0f", fontsize=FS, inline_spacing=2,
           manual=[on_line(TC, 40, 0.62, ann), on_line(TC, 50, 0.62, ann), on_line(TC, 54, 0.62, ann)])
for r_ in (7.0, 8.0):
    axA.axhline(r_, color=INK, lw=0.5)
axA.set_ylim(0, R_ALL)
axA.set_yticks([0, 7, 20, 30, 39])
axA.set_yticklabels(["0", "7", "20", "30", "39"])
axA.set_ylabel(r"radius $r$, mm")
kwa = dict(arrowstyle="-|>", mutation_scale=7, lw=0.9, shrinkA=0, shrinkB=0)
axA.annotate("", xy=(0.73, 3.5), xytext=(0.55, 3.5), arrowprops=dict(color=INK, **kwa))
axA.text(0.03, 3.5, r"tube: water, in at %s\,°C" % N.items["waTinShort"][0], ha="left", va="center", fontsize=FS)
axA.annotate("", xy=(1.13, 31.0), xytext=(1.31, 31.0), arrowprops=dict(color=INK, **kwa))
axA.text(1.775, 31.0, r"hot water, in at %s\,°C" % N.items["waThot"][0], ha="right", va="center", fontsize=FS)
axA.text(1.775, 36.3, "outer wall, losing heat to the room", ha="right", va="center", fontsize=FS)
axA.text(0.03, 31.0, "annulus", ha="left", va="center", fontsize=FS)
axA.annotate("copper wall", xy=(0.215, 7.5), xytext=(0.215, 12.6), ha="center", va="center", fontsize=FS,
             arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=1.5, shrinkB=0))
axA.text(0.0, 1.035, r"\textbf{(a)}\enspace temperature in the whole solved domain; radius drawn %s times larger than length"
         % N.items["waStretchAll"][0], transform=axA.transAxes, ha="left", va="bottom", fontsize=FS)

# (b) temperature in the tube and its wall
axB.pcolormesh(XX, RR, TC, cmap=CM_T, vmin=TMIN, vmax=TMAX, shading="gouraud", rasterized=True)
csB = axB.contour(XX[tube], RR[tube], TC[tube], levels=[22.1, 23, 25, 30, 35, 40], **kw_line)
axB.clabel(csB, fmt="%g", fontsize=FS, inline_spacing=2,
           manual=[on_line(TC, 22.1, 0.50, tube), on_line(TC, 23, 0.80, tube), on_line(TC, 25, 1.05, tube),
                   on_line(TC, 30, 1.25, tube), on_line(TC, 35, 1.42, tube), on_line(TC, 40, 1.66, tube)])
# the wall is 1 mm of radius, about 2 mm on the page: its name sits above the panel, with a leader into the band
axB.annotate("copper wall", xy=(1.62, 7.5), xytext=(1.0, 1.05), textcoords=axB.transAxes, ha="right", va="bottom",
             fontsize=FS, arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=0.5, shrinkB=0))
for r_ in (7.0, 8.0):
    axB.axhline(r_, color=INK, lw=0.5)
axB.set_ylim(0, R_TUBE)
axB.set_yticks([0, 2, 4, 6, 7, 8])
axB.set_yticklabels(["0", "2", "4", "6", "", "8"])
axB.set_ylabel(r"radius $r$, mm")
axB.text(0.03, 1.0, "core still at the inlet temperature", ha="left", va="center", fontsize=FS)
axB.text(0.0, 1.05, r"\textbf{(b)}\enspace temperature in the tube and its wall, with isotherms in °C",
         transform=axB.transAxes, ha="left", va="bottom", fontsize=FS)

# (c) axial velocity in the tube
UT = np.where(tube[:, None], UU, np.nan)
imU = axC.pcolormesh(XX[tube], RR[tube], UU[tube], cmap=CM_U, vmin=0, vmax=2.0, shading="gouraud", rasterized=True)
axC.axhspan(7.0, 8.0, color=COPPER, lw=0)
csC = axC.contour(XX[tube], RR[tube], UU[tube], levels=[0.5, 1.0, 1.5, 1.8], **kw_line)
axC.clabel(csC, fmt="%.1f", fontsize=FS, inline_spacing=2,
           manual=[on_line(UU, v_, 1.2, tube) for v_ in (0.5, 1.0, 1.5, 1.8)], colors=[INK, INK, "white", "white"])
x_h = dvr.L_h_textbook[800]
axC.plot([x_h, x_h], [0, 7.0], color="white", lw=0.7, ls=(0, (3, 2)))
axC.text(x_h + 0.012, 0.75, r"$0.05\,\mathrm{Re}\,D$ = %.2f m" % x_h, ha="left", va="center", fontsize=FS, color="white")
for r_ in (7.0, 8.0):
    axC.axhline(r_, color=INK, lw=0.5)
axC.set_ylim(0, R_TUBE)
axC.set_yticks([0, 2, 4, 6, 7, 8])
axC.set_yticklabels(["0", "2", "4", "6", "", "8"])
axC.set_ylabel(r"radius $r$, mm")
axC.set_xlabel(r"distance from the cold inlet $x$, m")
axC.annotate("copper wall", xy=(1.62, 7.5), xytext=(1.0, 1.05), textcoords=axC.transAxes, ha="right", va="bottom",
             fontsize=FS, arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=0.5, shrinkB=0))
axC.text(0.0, 1.05, r"\textbf{(c)}\enspace axial velocity in the tube over its mean, $u_m$ = %s mm/s"
         % N.items["waUm"][0], transform=axC.transAxes, ha="left", va="bottom", fontsize=FS)
for ax in (axA, axB, axC):
    ax.set_xlim(0, L_TUBE)
    ax.set_xticks([0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8])
    ax.tick_params(axis="both", direction="out")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(True)
for ax in (axA, axB):
    ax.set_xticklabels([])
cbT = fig.colorbar(imT, cax=cxT, ticks=[22, 25, 30, 35, 40, 45, 50, 55])
cbT.set_label("temperature, °C")
cbT.outline.set_linewidth(0.5)
cbU = fig.colorbar(imU, cax=cxU, ticks=[0, 0.5, 1.0, 1.5, 2.0])
cbU.set_label(r"$u/u_m$")
cbU.outline.set_linewidth(0.5)
save(fig, "fig8_fields", dpi=160)
