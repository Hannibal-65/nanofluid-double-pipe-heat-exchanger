#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 5 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the 145 mm Word text width with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures.

Figures fig:fluids and fig:hybrid and the numbers of Section 8.7, "Predictions for the project's fluids"
(section writer W4, 11 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_fluids.py
Reads:  analysis/generated/a07_equal_flow_all.csv, a07_interp_check.csv, a07_hybrid.csv, a07_gap.csv, a07_duty.csv
        analysis/generated/a06_bases.csv, a06_water_curve.csv, a08_rule.csv
        the three campaign tables, through analysis/scripts/a06_bases.py: load_campaigns(), for the inputs of the
        worked calculations (one named run per calculation); only the columns listed in KEEP are kept
Writes: chapter/figs/out/fig8_fluids.pdf, fig8_hybrid.pdf (and previews), chapter/num/s8_07.tex, chapter/ledger/s8_07.csv

Every h is bulk-mean; basis: equal volumetric flow with rig water (campaign V2, block B4) unless a line says otherwise.
"""
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403
from matplotlib.lines import Line2D  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402

sys.path.insert(0, f"{A}/scripts")
from a06_bases import load_campaigns  # noqa: E402

N = Numbers("pf")
D, L = 0.014, 1.8                             # bore and heated length of the tube, m (geometry of the exchanger)
AREA = np.pi * D * L                          # inner surface of the tube, m2
KEEP = ["case_id", "block", "set", "fluid", "prop_model", "Re", "rho_nf", "cp_nf", "k_nf", "mu_nf", "mdot_nf",
        "V_mean_m_s", "Re_check", "T_nf_in_K", "T_nf_out_K", "T_bulk_nf_K", "T_wall_i_K", "T_bulk_hw_K", "Q_W",
        "h_W_m2K", "Nu", "dP_Pa", "pump_W"]
RES = (400, 800, 1200, 1600, 2000)
FT = dict(zip(RES, "abcde"))                  # flow tags of the table macros: Fa = the Re-400 flow ... Fe = Re-2000
FL = [("TiO2", "Ti"), ("palm ash", "Ash"), ("hybrid", "Hyb")]


def same(printed, value, nd):
    """the value recomputed from the printed inputs must print as the macro does"""
    assert f"{value:.{nd}f}" == printed.replace(r"\ensuremath{-}", "-").replace("+", ""), \
        f"printed {printed}, from the printed inputs {value:.{nd + 3}f}"


def val(name):
    return float(N.items[name][0].replace(r"\ensuremath{-}", "-"))


# =========================================================================== 1. the table: three fluids, five flows
AL = pd.read_csv(f"{G}/a07_equal_flow_all.csv")
S6 = AL[AL.phi_pct == 0.6]
assert len(S6) == 30
for re_ in RES:                               # which cells are solved and which interpolated: by flow, for every fluid
    kinds = set(S6[S6.water_Re == re_].cell)
    assert kinds == ({"solved"} if re_ in (400, 1200, 2000) else {"interpolated"}), (re_, kinds)
assert (S6[S6.cell == "interpolated"].how == "interpolated").all()      # the target flow lies inside the solved range
N.put("pfNsolved", int((S6.cell == "solved").sum()), "a07_equal_flow_all.csv: rows with phi_pct 0.6 and cell = solved")
MEAN = {}
for fl, ft in FL:
    for st in "AB":
        s = S6[(S6.fluid == fl) & (S6.set == st)].set_index("water_Re")
        for re_ in RES:
            how = "solved run " + str(s.source[re_]) if s.cell[re_] == "solved" else "interpolated cell"
            for q, col in (("h", "dh"), ("q", "dQ")):
                N.put(f"pf{ft}{st}{q}F{FT[re_]}", sg(s[col][re_]),
                      f"a07_equal_flow_all.csv: {fl} 0.6 %, set {st}, water_Re {re_}, column {col} ({how})")
        for q, col in (("h", "dh"), ("q", "dQ"), ("nu", "dNu")):
            MEAN[(fl, st, q)] = s[col].mean()
            N.put(f"pf{ft}{st}{q}Fm", sg(s[col].mean()),
                  f"a07_equal_flow_all.csv: {fl} 0.6 %, set {st}, mean of column {col} over the five flows")
# the values stated in A07, Section 1 (and PROJECT_FACTS, Section 4)
assert [N.items[f"pf{ft}{st}hFc"][0].replace(r"\ensuremath{-}", "-") for _, ft in FL for st in "AB"] == \
    ["+0.96", "+1.05", "+0.59", "-0.23", "+0.77", "+0.41"]
assert [N.items[f"pf{ft}{st}hFm"][0].replace(r"\ensuremath{-}", "-") for _, ft in FL for st in "AB"] == \
    ["+0.97", "+1.08", "+0.60", "-0.23", "+0.78", "+0.42"]
assert S6.dh.abs().max() < 1.2                 # "about 1 % or less" in the text
N.put("pfAbout", "1", "rounded bound: largest |dh| of the 30 cells with phi_pct 0.6 in a07_equal_flow_all.csv is 1.18 (A07, Section 1: about 1 % or less)")
N.put("pfHmin", sg(S6.dh.min()), "a07_equal_flow_all.csv: phi_pct 0.6, smallest of column dh (30 cells)")
N.put("pfHmax", sg(S6.dh.max()), "a07_equal_flow_all.csv: phi_pct 0.6, largest of column dh (30 cells)")
fall = [S6[(S6.fluid == fl) & (S6.set == st) & (S6.water_Re == 400)].dh.iloc[0]
        - S6[(S6.fluid == fl) & (S6.set == st) & (S6.water_Re == 2000)].dh.iloc[0] for fl, _ in FL for st in "AB"]
N.put("pfFallLo", f"{min(fall):.2f}", "a07_equal_flow_all.csv: phi_pct 0.6, dh at water_Re 400 minus dh at 2000, smallest of six series")
N.put("pfFallHi", f"{max(fall):.2f}", "a07_equal_flow_all.csv: phi_pct 0.6, dh at water_Re 400 minus dh at 2000, largest of six series")
gap = {fl: (S6[(S6.fluid == fl) & (S6.set == "A")].set_index("water_Re").dh
            - S6[(S6.fluid == fl) & (S6.set == "B")].set_index("water_Re").dh) for fl, _ in FL}
N.put("pfGapTiMax", f"{gap['TiO2'].abs().max():.2f}", "a07_equal_flow_all.csv: TiO2 0.6 %, |dh set A - dh set B|, largest of the five flows")
N.put("pfGapAshLo", f"{gap['palm ash'].min():.2f}", "a07_equal_flow_all.csv: palm ash 0.6 %, dh set A - dh set B, smallest of the five flows")
N.put("pfGapAshHi", f"{gap['palm ash'].max():.2f}", "a07_equal_flow_all.csv: palm ash 0.6 %, dh set A - dh set B, largest of the five flows")
N.put("pfGapHybLo", f"{gap['hybrid'].min():.2f}", "a07_equal_flow_all.csv: hybrid, dh set A - dh set B, smallest of the five flows")
N.put("pfGapHybHi", f"{gap['hybrid'].max():.2f}", "a07_equal_flow_all.csv: hybrid, dh set A - dh set B, largest of the five flows")
N.put("pfNuMin", sg(min(MEAN[(fl, st, "nu")] for fl, _ in FL for st in "AB")), "a07_equal_flow_all.csv: phi_pct 0.6, mean of dNu over five flows, smallest of six series")
N.put("pfNuMax", sg(max(MEAN[(fl, st, "nu")] for fl, _ in FL for st in "AB")), "a07_equal_flow_all.csv: phi_pct 0.6, mean of dNu over five flows, largest of six series")
# 0.3 % against 0.6 %: mean over the five flows of the ratio of the changes in h, for TiO2 and palm ash, both sets
rat = []
for fl in ("TiO2", "palm ash"):
    for st in "AB":
        a3 = AL[(AL.fluid == fl) & (AL.phi_pct == 0.3) & (AL.set == st)].set_index("water_Re").dh
        a6 = AL[(AL.fluid == fl) & (AL.phi_pct == 0.6) & (AL.set == st)].set_index("water_Re").dh
        rat.append((a3 / a6).mean())
N.put("pfHalfLo", f"{min(rat):.2f}", "a07_equal_flow_all.csv: dh at phi_pct 0.3 over dh at 0.6, mean of five flows, smallest of four series (palm ash, set B)")
N.put("pfHalfHi", f"{max(rat):.2f}", "a07_equal_flow_all.csv: dh at phi_pct 0.3 over dh at 0.6, mean of five flows, largest of four series")

# ---- the test of the interpolation on the 18 cells that were also solved
CK = pd.read_csv(f"{G}/a07_interp_check.csv")
ins, out_ = CK[CK.how == "interpolated"], CK[CK.how != "interpolated"]
assert len(CK) == 18 and len(ins) == 12 and len(out_) == 6
N.put("pfItpInMax", f"{ins.diff_pts.abs().max():.3f}", "a07_interp_check.csv: rows with how = interpolated (12), largest |diff_pts|")
N.put("pfItpInMed", f"{ins.diff_pts.abs().median():.3f}", "a07_interp_check.csv: rows with how = interpolated (12), median |diff_pts|")
N.put("pfItpOutMax", f"{out_.diff_pts.abs().max():.3f}", "a07_interp_check.csv: rows with how = extrapolated (6), largest |diff_pts|")
N.put("pfItpOutFlow", f"{out_.how.str.extract(r'([0-9.]+) %')[0].astype(float).max():.1f}", "a07_interp_check.csv: rows with how = extrapolated (6), largest distance in flow, from column how")
N.put("pfItpLine", f"{ins.straight_line_diff_pts.abs().max():.3f}", "a07_interp_check.csv: rows with how = interpolated (12), largest |straight_line_diff_pts|")
assert [N.items[k][0] for k in ("pfItpInMax", "pfItpInMed", "pfItpOutMax", "pfItpOutFlow", "pfItpLine")] == \
    ["0.006", "0.003", "0.068", "6.9", "0.062"]                                       # A07, Table A07-1
WC = pd.read_csv(f"{G}/a06_water_curve.csv").set_index("Re")
beta = np.diff(np.log(WC.h.values)) / np.diff(np.log(WC.mdot.values))
N.put("pfExpWlo", f"{beta.min():.2f}", "a06_water_curve.csv: ln(h) against ln(mdot) between Re 400 and 800")
N.put("pfExpWhi", f"{beta.max():.2f}", "a06_water_curve.csv: ln(h) against ln(mdot) between Re 1600 and 2000")

# ---- the hybrid and the mean of its parents
HY = pd.read_csv(f"{G}/a07_hybrid.csv")
assert len(HY) == 22 and HY.basis.value_counts().to_dict() == {"same Re": 10, "equal volumetric flow": 6, "equal mass flow": 6}
d_ = HY.hyb_minus_mean_h.abs().sort_values(ascending=False).values
N.put("pfHybMax", f"{d_[0]:.3f}", "a07_hybrid.csv: 22 rows, largest |hyb_minus_mean_h|")
worst = HY.loc[HY.hyb_minus_mean_h.abs().idxmax()]
assert (worst.basis, worst.set, worst.water_Re) == ("equal volumetric flow", "A", 2000) and N.items["pfHybMax"][0] == "0.004"

# ---- the two sets, by property (Re-1200 flow), and the split of their difference
GP = pd.read_csv(f"{G}/a07_gap.csv")
g12 = GP[GP.water_Re == 1200].set_index("fluid")
assert len({f"{g12.kA[fl]:.4f}" for fl, _ in FL}) == 1
N.put("pfKA", f"{g12.kA['TiO2']:.4f}", "a07_gap.csv: water_Re 1200, column kA (the same for the three fluids)")
N.put("pfKApct", f"{100 * (g12.kA['TiO2'] - 1):.2f}", "a07_gap.csv: water_Re 1200, column kA, as per cent above 1")
for fl, ft in FL:
    r = g12.loc[fl]
    src = f"a07_gap.csv: {fl}, water_Re 1200, column "
    N.put(f"pf{ft}KB", f"{r.kB:.4f}", src + "kB")
    N.put(f"pf{ft}MuA", f"{r.muA:.4f}", src + "muA")
    N.put(f"pf{ft}MuB", f"{r.muB:.4f}", src + "muB")
    N.put(f"pf{ft}Rho", f"{r.rho:.4f}", src + "rho")
    N.put(f"pf{ft}RcA", f"{r.rho * r.cpA:.4f}", src + "rho x column cpA")
    N.put(f"pf{ft}RcB", f"{r.rho * r.cpB:.4f}", src + "rho x column cpB")
    N.put(f"pf{ft}Gap", sg(r.gap_pts), src + "gap_pts")
    N.put(f"pf{ft}GapK", sg(r.from_k), src + "from_k")
    N.put(f"pf{ft}GapC", sg(r.from_cp), src + "from_cp")
    N.put(f"pf{ft}GapM", sg(r.from_mu), src + "from_mu")
    N.put(f"pf{ft}GapSum", sg(r["sum"]), src + "sum")
N.put("pfGapMisfit", f"{GP.misfit.abs().max():.2f}", "a07_gap.csv: nine rows, largest |misfit| (sum of the three parts minus the solved difference)")
N.put("pfTiRcApct", sg(100 * (g12.rho['TiO2'] * g12.cpA['TiO2'] - 1)), "a07_gap.csv: TiO2, water_Re 1200, rho x cpA, as per cent above 1")
N.put("pfTiRcBpct", sg(100 * (g12.rho['TiO2'] * g12.cpB['TiO2'] - 1)), "a07_gap.csv: TiO2, water_Re 1200, rho x cpB, as per cent above 1")
N.put("pfAshKp", "0.5", "TYPED: analysis/A07_the_project_fluids.md line 234 (placeholder conductivity of the ash particle, 0.5 W/m K); the property script in the scripts folder of the V3 results package carries the same value under PALM_ASH")
N.put("pfAshCut", "5 to 8", "TYPED: analysis/A11_limits_and_threats.md line 30 and A01_data_inventory.md line 175 (planned cut of the ash, 5 to 8 micrometres)")

# ---- duty beside h (the 18 solved runs at equal volumetric flow)
DU = pd.read_csv(f"{G}/a07_duty.csv")
assert len(DU) == 18
THR = 0.3                                     # the ratio dQ/dh is formed only where |dh| is above this (a07_project_fluids.py)
big = DU[DU.dh.abs() > THR]
assert len(big) == 15
N.put("pfDutyThr", f"{THR:.1f}", "analysis/scripts/a07_project_fluids.py, section 4: the ratio dQ/dh is quoted for runs with |dh| > 0.3 %")
N.put("pfDutyN", len(big), "a07_duty.csv: number of runs with |dh| > 0.3")
N.put("pfDutyHmin", sg(DU.dh.min()), "a07_duty.csv: 18 runs, smallest dh")
N.put("pfDutyHmax", sg(DU.dh.max()), "a07_duty.csv: 18 runs, largest dh")
N.put("pfDutyQmin", sg(DU.dQ.min()), "a07_duty.csv: 18 runs, smallest dQ")
N.put("pfDutyQmax", sg(DU.dQ.max()), "a07_duty.csv: 18 runs, largest dQ")
N.put("pfDutyRatLo", f"{big.dQ_over_dh.min():.2f}", "a07_duty.csv: 15 runs with |dh| > 0.3, smallest dQ_over_dh")
N.put("pfDutyRatHi", f"{big.dQ_over_dh.max():.2f}", "a07_duty.csv: 15 runs with |dh| > 0.3, largest dQ_over_dh")
N.put("pfDutyRatMed", f"{big.dQ_over_dh.median():.2f}", "a07_duty.csv: 15 runs with |dh| > 0.3, median dQ_over_dh")
N.put("pfShareLo", f"{100 * DU.tube_share.min():.0f}", "a07_duty.csv: smallest tube_share (Re-2000 flow), per cent")
N.put("pfShareHi", f"{100 * DU.tube_share.max():.0f}", "a07_duty.csv: largest tube_share (Re-400 flow), per cent")
assert [N.items[k][0] for k in ("pfDutyRatLo", "pfDutyRatHi", "pfDutyRatMed", "pfShareLo", "pfShareHi")] == \
    ["0.20", "0.53", "0.27", "28", "41"]                                              # A07, Table A07-7

# ---- equal pumping power, the twelve cells inside water's solved range (Table tab:bases of Section 8.6)
BS = pd.read_csv(f"{G}/a06_bases.csv")
pw = BS[(BS.basis == "equal pumping power") & (BS.solved == "yes")]
assert len(pw) == 12
N.put("pfEqWmin", sg(pw.dh.min()), "a06_bases.csv: equal pumping power, 12 solved cells, smallest dh")
N.put("pfEqWmax", sg(pw.dh.max()), "a06_bases.csv: equal pumping power, 12 solved cells, largest dh")
N.put("pfEqWAmax", f"{pw[pw.set == 'A'].dh.abs().max():.2f}", "a06_bases.csv: equal pumping power, set A, 6 solved cells, largest |dh|")
tb = pw[(pw.set == "B") & (pw.fluid == "TiO2")].dh
N.put("pfEqWTiBlo", sg(tb.min()), "a06_bases.csv: equal pumping power, TiO2, set B, water_Re 1200, dh")
N.put("pfEqWTiBhi", sg(tb.max()), "a06_bases.csv: equal pumping power, TiO2, set B, water_Re 400, dh")

# =========================================================================== 2. the worked calculations
V2, V3, V4 = load_campaigns()
V2, V3, V4 = V2[KEEP].set_index("case_id"), V3[KEEP].set_index("case_id"), V4[KEEP].set_index("case_id")
P = {}


def put(name, value, nd, src, scale=1.0):
    P[name] = N.put(name, f"{value * scale:.{nd}f}", src)


# ---- Calculation A: TiO2, Set A, the Re-400 flow: h of the two runs from Q, the area and the temperatures
idw, idn = "B4_rig_water_p000_mB_Re400", "E_rig_TiO2_0p6_p006_mA_eqQ_Re400"
w4, n4 = V2.loc[idw], V3.loc[idn]
N.put("pfTin", f"{w4.T_nf_in_K - 273.15:.0f}", f"campaign V2 block B4, run {idw}, column T_nf_in_K minus 273.15 (inlet temperature of the tube-side fluid, C)")
N.put("pfArea", f"{AREA:.6f}", "geometry: pi x D x L with D = 0.014 m and L = 1.8 m")
for tag, x, cid, camp in (("Cw", w4, idw, "V2 block B4"), ("Cn", n4, idn, "V3 block E")):
    src = f"campaign {camp}, run {cid}, column "
    put(f"pf{tag}Q", x.Q_W, 3, src + "Q_W")
    put(f"pf{tag}Tin", x.T_nf_in_K, 2, src + "T_nf_in_K")
    put(f"pf{tag}Tout", x.T_nf_out_K, 5, src + "T_nf_out_K")
    put(f"pf{tag}Tw", x.T_wall_i_K, 4, src + "T_wall_i_K")
    put(f"pf{tag}Tb", x.T_bulk_nf_K, 4, src + "T_bulk_nf_K")
    put(f"pf{tag}dT", x.T_wall_i_K - x.T_bulk_nf_K, 4, src + "T_wall_i_K minus T_bulk_nf_K")
    put(f"pf{tag}h", x.h_W_m2K, 2, src + "h_W_m2K")
    assert abs((x.T_nf_in_K + x.T_nf_out_K) / 2 - x.T_bulk_nf_K) < 1e-9
    same(P[f"pf{tag}Tb"], (float(P[f"pf{tag}Tin"]) + float(P[f"pf{tag}Tout"])) / 2, 4)
    same(P[f"pf{tag}dT"], float(P[f"pf{tag}Tw"]) - float(P[f"pf{tag}Tb"]), 4)
    same(P[f"pf{tag}h"], float(P[f"pf{tag}Q"]) / (float(N.items["pfArea"][0]) * float(P[f"pf{tag}dT"])), 2)
same(N.items["pfTiAhFa"][0], 100 * (float(P["pfCnh"]) / float(P["pfCwh"]) - 1), 2)

# ---- Calculation B: one interpolated cell: TiO2, Set A, the Re-800 flow, from the fluid's five runs at the same Re
ids = [f"B4_rig_TiO2_0p6_p006_mA_Re{r}" for r in RES]
five = V2.loc[ids]
for r, cid in zip(RES, ids):
    put(f"pfImR{FT[r]}", five.mdot_nf[cid], 4, f"campaign V2 block B4, run {cid}, column mdot_nf (kg/s) x 1000", 1e3)
    put(f"pfIhR{FT[r]}", five.h_W_m2K[cid], 3, f"campaign V2 block B4, run {cid}, column h_W_m2K")
w8 = V2.loc["B4_rig_water_p000_mB_Re800"]
c8 = S6[(S6.fluid == "TiO2") & (S6.set == "A") & (S6.water_Re == 800)].iloc[0]
put("pfIwm", w8.mdot_nf, 4, "campaign V2 block B4, run B4_rig_water_p000_mB_Re800, column mdot_nf (kg/s) x 1000", 1e3)
put("pfIwh", w8.h_W_m2K, 3, "campaign V2 block B4, run B4_rig_water_p000_mB_Re800, column h_W_m2K")
put("pfIrho", c8.mdot_ratio, 5, "a07_equal_flow_all.csv: TiO2 0.6 %, set A, column mdot_ratio (density ratio at 22 C, from the solved runs at equal volumetric flow)")
m_t = c8.mdot_ratio * w8.mdot_nf
put("pfImt", m_t, 4, "target mass flow: column mdot_ratio of a07_equal_flow_all.csv x mdot_nf of run B4_rig_water_p000_mB_Re800, x 1000", 1e3)
same(P["pfImt"], float(P["pfIrho"]) * float(P["pfIwm"]), 4)
f = PchipInterpolator(np.log(five.mdot_nf.values), np.log(five.h_W_m2K.values))
h_c = float(np.exp(f(np.log(m_t))))
assert five.mdot_nf.values[0] < m_t < five.mdot_nf.values[1]                           # bracketed by the Re-400 and Re-800 runs
assert abs(100 * (h_c / w8.h_W_m2K - 1) - c8.dh) < 1e-9                               # the analysis value
assert abs(100 * (h_c / w8.h_W_m2K - 1) - c8.dh_interp) < 1e-9 and c8.how == "interpolated"   # the column the value is read from
put("pfIhCub", h_c, 3, "a07_equal_flow_all.csv: TiO2 0.6 %, set A, water_Re 800, column dh_interp, as h = h_W_m2K of run B4_rig_water_p000_mB_Re800 x (1 + dh_interp/100); it is the shape-preserving cubic (scipy PchipInterpolator) through ln h against ln mdot of the five runs B4_rig_TiO2_0p6_p006_mA_Re400..2000, read at the target mass flow (a07_project_fluids.py: interp_to), repeated here")
same(N.items["pfTiAhFb"][0], 100 * (float(P["pfIhCub"]) / float(P["pfIwh"]) - 1), 2)
n_l = np.log(five.h_W_m2K.values[1] / five.h_W_m2K.values[0]) / np.log(five.mdot_nf.values[1] / five.mdot_nf.values[0])
h_l = five.h_W_m2K.values[1] * (m_t / five.mdot_nf.values[1]) ** n_l
put("pfIexp", n_l, 4, "runs B4_rig_TiO2_0p6_p006_mA_Re400 and _Re800: ln(ratio of h_W_m2K) / ln(ratio of mdot_nf)")
put("pfIhLin", h_l, 3, "straight line in ln h against ln mdot between runs B4_rig_TiO2_0p6_p006_mA_Re400 and _Re800, read at the target mass flow")
put("pfIline", 100 * (h_l - h_c) / w8.h_W_m2K, 2, "straight line minus cubic, as per cent of the h of run B4_rig_water_p000_mB_Re800")
same(P["pfIexp"], np.log(float(P["pfIhRb"]) / float(P["pfIhRa"])) / np.log(float(P["pfImRb"]) / float(P["pfImRa"])), 4)
same(P["pfIhLin"], float(P["pfIhRb"]) * (float(P["pfImt"]) / float(P["pfImRb"])) ** float(P["pfIexp"]), 3)

# ---- Calculation C: the hybrid against the mean of its parents, equal volumetric flow, Set A, the Re-400 flow
hy = HY[(HY.basis == "equal volumetric flow") & (HY.set == "A") & (HY.water_Re == 400)].iloc[0]
idh = dict(Ti="E_rig_TiO2_0p6_p006_mA_eqQ_Re400", Ash="E_rig_WA_0p6_p006_mA_eqQ_Re400", Hyb="E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re400")
put("pfHwh", w4.h_W_m2K, 3, f"campaign V2 block B4, run {idw}, column h_W_m2K")
for tag, col in (("Ti", "TiO2_h"), ("Ash", "ash_h"), ("Hyb", "hyb_h")):
    x = V3.loc[idh[tag]]
    assert abs(100 * (x.h_W_m2K / w4.h_W_m2K - 1) - hy[col]) < 1e-9
    put(f"pfH{tag}h", x.h_W_m2K, 3, f"campaign V3 block E, run {idh[tag]}, column h_W_m2K")
    P[f"pfH{tag}d"] = N.put(f"pfH{tag}d", sg(hy[col]), f"a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column {col}")
    put(f"pfH{tag}dU", hy[col], 2, f"a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, column {col} (without sign, for the mean)")
    same(P[f"pfH{tag}d"], 100 * (float(P[f"pfH{tag}h"]) / float(P["pfHwh"]) - 1), 2)
put("pfHmean", 0.5 * (hy.TiO2_h + hy.ash_h), 2, "a07_hybrid.csv: equal volumetric flow, set A, water_Re 400, mean of columns TiO2_h and ash_h")
same(P["pfHmean"], 0.5 * (float(P["pfHTidU"]) + float(P["pfHAshdU"])), 2)
assert P["pfHmean"] == P["pfHHybdU"]                                                 # equal to the two decimals of the table
assert P["pfHTid"] == N.items["pfTiAhFa"][0] and P["pfHHybd"] == N.items["pfHybAhFa"][0]

# ---- Calculation D: the change in duty from the change in h and the tube-side share (TiO2, the Re-1200 flow)
idw12 = "B4_rig_water_p000_mB_Re1200"
w12 = V2.loc[idw12]
src = f"campaign V2 block B4, run {idw12}, column "
put("pfDTw", w12.T_wall_i_K, 4, src + "T_wall_i_K")
put("pfDTb", w12.T_bulk_nf_K, 4, src + "T_bulk_nf_K")
put("pfDTh", w12.T_bulk_hw_K, 4, src + "T_bulk_hw_K")
share = (w12.T_wall_i_K - w12.T_bulk_nf_K) / (w12.T_bulk_hw_K - w12.T_bulk_nf_K)
put("pfDshare", share, 4, "tube-side share of the resistance: (T_wall_i_K - T_bulk_nf_K) / (T_bulk_hw_K - T_bulk_nf_K) of run " + idw12)
same(P["pfDshare"], (float(P["pfDTw"]) - float(P["pfDTb"])) / (float(P["pfDTh"]) - float(P["pfDTb"])), 4)
N.put("pfDQw", f"{w12.Q_W:.5f}", src + "Q_W")
for st, cid in (("A", "E_rig_TiO2_0p6_p006_mA_eqQ_Re1200"), ("B", "E_rig_TiO2_0p6_p006_mB_eqQ_Re1200")):
    x = V3.loc[cid]
    du = DU[(DU.fluid == "TiO2_0p6") & (DU.set == st) & (DU.water_Re == 1200)].iloc[0]
    assert abs(du.tube_share - share) < 1e-9 and abs(100 * (x.Q_W / w12.Q_W - 1) - du.dQ) < 1e-9
    N.put(f"pfDQ{st}", f"{x.Q_W:.5f}", f"campaign V3 block E, run {cid}, column Q_W")
    N.put(f"pfDdh{st}", f"{du.dh:.2f}", f"a07_duty.csv: TiO2_0p6, set {st}, water_Re 1200, column dh (without sign, for the substitution)")
    N.put(f"pfDest{st}", f"{share * du.dh:.2f}", f"tube-side share of run {idw12} x column dh of a07_duty.csv (TiO2_0p6, set {st}, water_Re 1200)")
    N.put(f"pfDcap{st}", sg(du.dCap), f"a07_duty.csv: TiO2_0p6, set {st}, water_Re 1200, column dCap (change of mdot x cp against water)")
    N.put(f"pfDrat{st}", f"{du.dQ_over_dh:.2f}", f"a07_duty.csv: TiO2_0p6, set {st}, water_Re 1200, column dQ_over_dh")
    N.put(f"pfDTbShift{st}", sg(1000 * (x.T_bulk_nf_K - w12.T_bulk_nf_K), 0), f"runs {cid} and {idw12}: difference of column T_bulk_nf_K, in mK")
    same(N.items[f"pfDest{st}"][0], float(P["pfDshare"]) * val(f"pfTi{st}hFc"), 2)
    same(N.items[f"pfTi{st}qFc"][0], 100 * (float(N.items[f"pfDQ{st}"][0]) / float(N.items["pfDQw"][0]) - 1), 2)

# ---- Calculation E: the difference between the two sets for the palm ash at the Re-1200 flow, from its properties
RL = pd.read_csv(f"{G}/a08_rule.csv").set_index("water_Re")
a_, c_ = RL.a[1200], RL.c_mu15[1200]
bm = np.diff(np.log(WC.h.values)) / np.diff(np.log(WC.mdot.values))
b_ = 0.5 * (bm[1] + bm[2])                    # water's own flow exponent at the Re-1200 flow (a07_project_fluids.py)
r = g12.loc["palm ash"]
assert abs(100 * a_ * np.log(r.kA / r.kB) - r.from_k) < 1e-9
assert abs(100 * b_ * np.log(r.cpA / r.cpB) - r.from_cp) < 2e-4      # the two runs differ a little in density (bulk temperature)
assert abs(100 * c_ * np.log(r.muA / r.muB) - r.from_mu) < 1e-9
N.put("pfExpA", f"{a_:.3f}", "a08_rule.csv: water_Re 1200, column a (exponent of h on conductivity; campaign V4, block D)")
N.put("pfExpC", fx(c_, 4), "a08_rule.csv: water_Re 1200, column c_mu15 (exponent of h on viscosity; campaign V4, block D)")
N.put("pfExpB", f"{b_:.3f}", "a06_water_curve.csv: mean of the exponents of h on mdot between Re 800 and 1200 and between Re 1200 and 1600")
N.put("pfExpBa", f"{bm[1]:.3f}", "a06_water_curve.csv: ln(h) against ln(mdot) between Re 800 and 1200")
N.put("pfExpBb", f"{bm[2]:.3f}", "a06_water_curve.csv: ln(h) against ln(mdot) between Re 1200 and 1600")
N.put("pfAshKA", f"{r.kA:.4f}", "a07_gap.csv: palm ash, water_Re 1200, column kA")
same(N.items["pfExpB"][0], 0.5 * (val("pfExpBa") + val("pfExpBb")), 3)
same(N.items["pfAshGapK"][0], 100 * val("pfExpA") * np.log(val("pfAshKA") / val("pfAshKB")), 2)
same(N.items["pfAshGapC"][0], 100 * val("pfExpB") * np.log(val("pfAshRcA") / val("pfAshRcB")), 2)
same(N.items["pfAshGapM"][0], 100 * val("pfExpC") * np.log(val("pfAshMuA") / val("pfAshMuB")), 2)
same(N.items["pfAshGapSum"][0], val("pfAshGapK") + val("pfAshGapC") + val("pfAshGapM"), 2)
N.put("pfAshAhThree", sg(r.dh_A, 3), "a07_gap.csv: palm ash, water_Re 1200, column dh_A (three decimals, for the difference)")
N.put("pfAshBhThree", sg(r.dh_B, 3), "a07_gap.csv: palm ash, water_Re 1200, column dh_B (three decimals, for the difference)")
same(N.items["pfAshGap"][0], val("pfAshAhThree") - val("pfAshBhThree"), 2)
N.put("pfAshKBpct", f"{100 * (1 - r.kB):.2f}", "a07_gap.csv: palm ash, water_Re 1200, column kB, as per cent below 1")
N.put("pfWk", f"{w12.k_nf:.3f}", src + "k_nf (water at its bulk temperature)")

N.write("s8_07")

# =========================================================================== 3. figure fig:fluids
# Word layout (145 mm, 9 pt Times New Roman): the three panels stay in one row with a shared axis; the legend goes
# into three columns of two rows above them.
FH_ = 77.0
# Set A and Set B differ in grey as well as in colour, and the caption stays true (h solid, duty Q dashed):
# Set B's h line is an outlined line with a white core; its duty line is dash-dot
import matplotlib.patheffects as pe  # noqa: E402
CASE_B = dict(color="white", path_effects=[pe.Stroke(linewidth=1.75, foreground=SETB), pe.Normal()])
LS_QB = (0, (3.2, 1.3, 0.8, 1.3))
fig, axs = plt.subplots(1, 3, figsize=(WIDE, FH_ * MM), sharey=True)
fig.subplots_adjust(left=13.5 / 145, right=1 - 1.5 / 145, bottom=13.0 / FH_, top=1 - 16.0 / FH_, wspace=0.07)
titles = {"TiO2": r"TiO$_2$, 0.6\,\%", "palm ash": r"palm ash, 0.6\,\%", "hybrid": r"hybrid, 0.3\,\% + 0.3\,\%"}
for ax, (fl, _), tag in zip(axs, FL, "abc"):
    sa = S6[(S6.fluid == fl) & (S6.set == "A")].sort_values("water_Re")
    sb = S6[(S6.fluid == fl) & (S6.set == "B")].sort_values("water_Re")
    ax.fill_between(sa.water_Re, sa.dh, sb.dh, color=WASH, lw=0, zorder=1)
    ax.axhline(0, color=INK, lw=0.6, zorder=2)
    for s, col, mk, ms, kwh, lsq in ((sa, SETA, "o", 4.3, dict(color=SETA, lw=1.25), (0, (3.2, 2))),
                                     (sb, SETB, "D", 3.7, dict(lw=0.55, **CASE_B), LS_QB)):
        sol, itp = s[s.cell == "solved"], s[s.cell != "solved"]
        ax.plot(s.water_Re, s.dQ, color=col, lw=0.8, ls=lsq, zorder=3)
        ax.plot(sol.water_Re, sol.dQ, ls="none", marker=mk, ms=ms - 1.7, mfc=col, mec=col, mew=0.6, zorder=3)
        ax.plot(itp.water_Re, itp.dQ, ls="none", marker=mk, ms=ms - 1.7, mfc="white", mec=col, mew=0.6, zorder=3)
        ax.plot(s.water_Re, s.dh, zorder=4, **kwh)
        ax.plot(sol.water_Re, sol.dh, ls="none", marker=mk, ms=ms, mfc=col, mec="white", mew=0.5, zorder=5)
        ax.plot(itp.water_Re, itp.dh, ls="none", marker=mk, ms=ms - 0.4, mfc="white", mec=col, mew=0.95, zorder=5)
    # the two h lines are also named on the lines, so that the panel reads without colour
    ya, yb = np.interp(1400, sa.water_Re, sa.dh), np.interp(1400, sb.water_Re, sb.dh)
    up = ya > yb                                   # Set A is the upper line (palm ash, hybrid) or the lower one (TiO2)
    ax.text(1400, ya + (0.055 if up else -0.06), "Set A", color=SETA, fontsize=FS, ha="center", va="bottom" if up else "top")
    ax.text(1400, yb + (0.055 if (not up or fl == "hybrid") else -0.06), "Set B", color=SETB, fontsize=FS, ha="center",
            va="bottom" if (not up or fl == "hybrid") else "top")
    ax.set_xlim(250, 2150)
    ax.set_ylim(-0.42, 1.34)
    ax.set_xticks([400, 1200, 2000])                 # five flows in a 43 mm panel: three named, two marked
    ax.set_xticks([800, 1600], minor=True)
    ax.tick_params(axis="x", which="minor", length=2.5)
    hgrid(ax)
    ax.set_title(r"\textbf{(%s)}\enspace " % tag + titles[fl], loc="left", fontsize=FS, pad=4)
axs[0].set_ylabel(r"change against water, \%")
fig.text((13.5 + 0.5 * (145 - 15.0)) / 145, 1.0 / FH_, "volumetric flow, named by the Reynolds number that water has at that flow", ha="center", va="bottom", fontsize=FS)
hand = [Line2D([], [], color=SETA, lw=1.25, marker="o", ms=4.3, mfc=SETA, mec="white", mew=0.5, label=r"$h$, Set A"),
        (Line2D([], [], lw=0.55, **CASE_B), Line2D([], [], ls="none", marker="D", ms=3.7, mfc=SETB, mec="white", mew=0.5)),
        Line2D([], [], color=SETA, lw=0.8, ls=(0, (3.2, 2)), marker="o", ms=2.6, mfc=SETA, mec=SETA, label=r"duty $Q$, Set A"),
        Line2D([], [], color=SETB, lw=0.8, ls=LS_QB, marker="D", ms=2.0, mfc=SETB, mec=SETB, label=r"duty $Q$, Set B"),
        Line2D([], [], ls="none", marker="o", ms=4.0, mfc=MUTE, mec="white", mew=0.5, label="solved run"),
        Line2D([], [], ls="none", marker="o", ms=3.7, mfc="white", mec=MUTE, mew=0.95, label="interpolated")]
LAB_ = [r"$h$, Set A", r"$h$, Set B", r"duty $Q$, Set A", r"duty $Q$, Set B", "solved run", "interpolated"]
fig.legend(handles=[hand[i] for i in (0, 2, 1, 3, 4, 5)], labels=[LAB_[i] for i in (0, 2, 1, 3, 4, 5)], loc="upper center", ncol=3, frameon=False, handlelength=2.3,
           columnspacing=2.2, handletextpad=0.5, labelspacing=0.3, bbox_to_anchor=((13.5 + 0.5 * (145 - 15.0)) / 145, 1.0))
save(fig, "fig8_fluids")

# =========================================================================== 4. figure fig:hybrid
# Word layout (125 mm wide, 9 pt Times New Roman): the square panel (a) on top with its legend beside it, the strip
# (b) across the full width below, its group names on two lines.
FWH, HF = 125.0, 124.0                       # width and height of the figure, mm
SQ = 60.0                                    # side of the square panel (a), mm


def mmbox(left, top, w, h):
    return [left / FWH, 1 - (top + h) / HF, w / FWH, h / HF]


fig = plt.figure(figsize=(FWH * MM, HF * MM))
ax = fig.add_axes(mmbox(17.0, 6.0, SQ, SQ))
bx = fig.add_axes(mmbox(17.0, 6.0 + SQ + 28.5, FWH - 17.0 - 2.0, 18.0))
HY["mean_h"] = 0.5 * (HY.TiO2_h + HY.ash_h)
ax.plot([-0.4, 3.0], [-0.4, 3.0], color=MUTE, lw=0.6, zorder=1)
for st, col, mk, ms in (("A", SETA, "o", 4.4), ("B", SETB, "D", 3.8)):
    s = HY[HY.set == st]
    ax.plot(s.mean_h, s.hyb_h, ls="none", marker=mk, ms=ms, mfc=col, mec="white", mew=0.5, zorder=3, label=f"Set {st}")
ax.set_xlim(-0.3, 2.9)
ax.set_ylim(-0.3, 2.9)
ax.set_xticks([0, 0.5, 1, 1.5, 2, 2.5])
ax.set_yticks([0, 0.5, 1, 1.5, 2, 2.5])
ax.set_xlabel(r"mean of the changes in $h$ of the two parents, \%")
ax.set_ylabel(r"change in $h$ of the hybrid, \%")
hgrid(ax)
ax.xaxis.grid(True, color=HAIR, lw=0.5)
ax.text(2.40, 2.62, "same Re,\nSet A\n(five runs)", ha="right", va="center", fontsize=FS, color=MUTE, linespacing=1.1)
ax.text(1.55, 1.30, "line of equality", ha="left", va="center", fontsize=FS, color=MUTE, rotation=0)
ax.annotate("", xy=(1.42, 1.42), xytext=(1.54, 1.33), arrowprops=dict(arrowstyle="-", color=MUTE, lw=0.5))
ax.legend(loc="upper left", bbox_to_anchor=(1.04, 1.0), handletextpad=0.3, borderaxespad=0.0, labelspacing=0.35)
panel(ax, "a", x=-0.03, y=1.02)

groups = [("same Re", RES), ("equal volumetric\nflow", (400, 1200, 2000)), ("equal mass\nflow", (400, 1200, 2000))]
pos, x0, ticks, tlabs, seps, mids = {}, 0.0, [], [], [], []
for g, flows in groups:
    for i, r_ in enumerate(flows):
        pos[(g.replace("\n", " "), r_)] = x0 + i
        ticks.append(x0 + i)
        tlabs.append(str(r_))
    mids.append((g, x0 + (len(flows) - 1) / 2))
    x0 += len(flows) + 0.9
    seps.append(x0 - 0.95)
bx.axhline(0, color=INK, lw=0.6, zorder=2)
for xs in seps[:-1]:
    bx.axvline(xs, color=HAIR, lw=0.6, zorder=1)
for st, col, mk, ms, off in (("A", SETA, "o", 4.0, -0.16), ("B", SETB, "D", 3.4, 0.16)):
    s = HY[HY.set == st]
    bx.plot([pos[(b, r_)] + off for b, r_ in zip(s.basis, s.water_Re)], 1000 * s.hyb_minus_mean_h, ls="none", marker=mk,
            ms=ms, mfc=col, mec="white", mew=0.5, zorder=3)
bx.set_xlim(-0.7, x0 - 1.2)
bx.set_ylim(-4.6, 2.9)
bx.set_yticks([-4, -2, 0, 2])
bx.set_xticks(ticks)
bx.set_xticklabels(tlabs, fontsize=FS)
bx.tick_params(axis="x", length=2.0, pad=2)
for g, xm in mids:
    bx.text(xm, 1.04, g, transform=bx.get_xaxis_transform(), ha="center", va="bottom", fontsize=FS, color=MUTE,
            linespacing=1.05)
bx.set_xlabel("flow, named by the Reynolds number of water")
hgrid(bx)
fig.text(17.0 / FWH, 1 - (6.0 + SQ + 18.5) / HF, r"\textbf{(b)}\enspace hybrid minus the mean of its parents, in 0.001 percentage point",
         ha="left", va="bottom", fontsize=FS)
save(fig, "fig8_hybrid")
