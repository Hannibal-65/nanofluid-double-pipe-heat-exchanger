#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 6 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the Word page with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures."""
"""Figure 8.1 (the solved domain, its boundary conditions and the mesh at the wall) and every number of Section 8.1.
Section writer W1, 11 October 2026.

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_domain.py

Reads (read-only):
    the three campaign run tables ALL_RESULTS.csv (the files that analysis/scripts/a01_inventory.py reads)
    analysis/generated/a01_duplicates.csv, a02_grid_runs.csv, a02_settings.csv, a06_water_curve.csv
    field.csv of case R_rig_water_p000_mB_Re800 (third campaign): the node coordinates of the production mesh
    summary.json of case B4_rig_water_p000_mB_Re800 (first campaign): the worked mass flow
    script 04 (the property calculator) in RESULTS_TO_BRING_BACK_V4/scripts: particle values and water's property equations
Writes:
    chapter/figs/out/fig8_domain.pdf, chapter/num/s8_01.tex, chapter/ledger/s8_01.csv

Only the columns that are used are read from each table (usecols), so nothing else of a table is loaded or copied.
"""
import glob
import importlib.util
import json
import math
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403
from matplotlib.patches import Rectangle, FancyArrowPatch  # noqa: E402

N = Numbers("ca")
V2D = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data"
V3D = "RESULTS_TO_BRING_BACK_V3/data"
V4D = "RESULTS_TO_BRING_BACK_V4/data"
RT = "ALL_RESULTS.csv"                       # the run table of a campaign
WANT = ["case_id", "status", "block", "set", "fluid", "particle", "phi", "prop_model", "basefluid", "Re", "Re_annulus",
        "T_nf_in_K", "T_hw_in_K", "bore_m", "outer_wall", "wall_clock_total_s", "Q_pvc_W", "rho_nf", "cp_nf", "k_nf",
        "mu_nf", "mdot_nf", "V_mean_m_s", "Re_check", "T_bulk_nf_K", "flow_basis", "Re_actual", "ref_case_id",
        "ref_ratio_h", "k_ratio", "mu_ratio", "stability_iters_ran", "fluent", "mu_rule_override"]


def wanted(col):
    return col in WANT


def table(folder):
    return pd.read_csv(f"{folder}/{RT}", usecols=wanted)


V2, V3, V4 = table(V2D), table(V3D), table(V4D)
ALL = pd.concat([V2.assign(camp="V2"), V3.assign(camp="V3"), V4.assign(camp="V4")], ignore_index=True)
ALL["flow_basis"] = ALL.flow_basis.fillna("fixed_Re")


def th(n):
    """integer; from five digits on, a thin space between the thousands"""
    return f"{int(n):,}".replace(",", r"\,") if int(n) >= 10000 else f"{int(n)}"


def lst(vals, nd=1, last=" and "):
    """a list of numbers in words: 1, 2, 5, 10 and 15"""
    s = [f"{v:.{nd}f}".rstrip("0").rstrip(".") if nd else f"{v:.0f}" for v in vals]
    return s[0] if len(s) == 1 else ", ".join(s[:-1]) + last + s[-1]


# =========================================================================== the campaign: runs, hours, blocks
n = {c: int((ALL.camp == c).sum()) for c in ("V2", "V3", "V4")}
hrs = {c: ALL[ALL.camp == c].wall_clock_total_s.sum() / 3600 for c in n}
assert (n["V2"], n["V3"], n["V4"]) == (170, 116, 127) and len(ALL) == 413          # A01, Section 1
assert abs(sum(hrs.values()) - 49.91) < 0.01                                         # A01, Section 1
src_rt = "run tables of the three campaigns (ALL_RESULTS.csv), "
N.put("caRuns", len(ALL), src_rt + "number of rows")
for c, w in (("V2", "First"), ("V3", "Second"), ("V4", "Third")):
    N.put(f"caRuns{w}", n[c], src_rt + f"rows of campaign {c}")
    N.put(f"caHours{w}", f"{hrs[c]:.1f}", src_rt + f"campaign {c}, sum of column wall_clock_total_s / 3600")
N.put("caHours", f"{sum(hrs.values()):.1f}", src_rt + "sum of column wall_clock_total_s / 3600")
N.put("caNotPassed", int((ALL.status != "PASS").sum()), src_rt + "rows whose column status is not PASS")
assert (ALL.status == "PASS").all()

blk = ALL.groupby(["camp", "block"]).size()
NAMES = {("V2", "B0"): "Bzero", ("V2", "B1"): "Bone", ("V2", "B2"): "Btwo", ("V2", "B3"): "Bthree", ("V2", "B4"): "Bfour",
         ("V3", "S1"): "Sone", ("V3", "S2"): "Stwo", ("V3", "E"): "E", ("V3", "EM"): "EM", ("V3", "H"): "H",
         ("V3", "M"): "M", ("V3", "R"): "Rsecond", ("V4", "R"): "Rthird", ("V4", "C"): "C", ("V4", "T"): "T",
         ("V4", "D"): "D"}
assert set(NAMES) == set(blk.index)
for (c, b), nm in NAMES.items():
    N.put("caN" + nm, int(blk[(c, b)]), src_rt + f"campaign {c}, rows with block {b}")
N.put("caNSboth", int(blk[("V3", "S1")] + blk[("V3", "S2")]), src_rt + "campaign V3, rows with block S1 or S2")
b1 = V2[V2.block == "B1"].prop_model.value_counts()
N.put("caNBoneRef", int(b1["as_published"]), src_rt + "campaign V2, block B1, rows with prop_model as_published")
N.put("caNBoneSetB", int(b1["model_B"]), src_rt + "campaign V2, block B1, rows with prop_model model_B")
for c, b, nm in (("V3", "E", "E"), ("V3", "H", "H")):
    g = ALL[(ALL.camp == c) & (ALL.block == b)].set.value_counts()
    N.put(f"caN{nm}rig", int(g["rig"]), src_rt + f"campaign {c}, block {b}, rows with set rig")
    N.put(f"caN{nm}bridge", int(g["ours"]), src_rt + f"campaign {c}, block {b}, rows with set ours")
hyb_old = V2[V2.fluid.str.startswith("HYB")]
N.put("caNHybFirst", len(hyb_old), src_rt + "campaign V2, rows whose fluid is the hybrid (replaced by block H of V3)")
assert len(hyb_old) == 16 == blk[("V3", "H")]                                        # A01, Section 6, item 2

# sets, property sets, bases
sets = ALL.set.value_counts()
assert (sets["alhulaifi"], sets["ours"], sets["rig"]) == (100, 83, 230)             # A01, Section 4
N.put("caSetRef", int(sets["alhulaifi"]), src_rt + "rows with set alhulaifi")
N.put("caSetBridge", int(sets["ours"]), src_rt + "rows with set ours")
N.put("caSetRig", int(sets["rig"]), src_rt + "rows with set rig")
ref_const = int((ALL[ALL.set == "alhulaifi"].basefluid != "variable").sum())
N.put("caSetRefConst", ref_const, src_rt + "set alhulaifi, rows whose basefluid is not variable (constant properties)")
N.put("caSetRefTables", int(sets["alhulaifi"]) - ref_const, src_rt + "set alhulaifi, rows with basefluid variable")
pm = ALL.prop_model.value_counts()
assert (pm["model_B"], pm["as_published"], pm["model_A"], pm["generic"]) == (169, 88, 86, 70)
N.put("caPropRef", int(pm["as_published"]), src_rt + "rows with prop_model as_published")
N.put("caPropA", int(pm["model_A"]), src_rt + "rows with prop_model model_A")
N.put("caPropB", int(pm["model_B"]), src_rt + "rows with prop_model model_B")
N.put("caPropGen", int(pm["generic"]), src_rt + "rows with prop_model generic")
fb = ALL.flow_basis.value_counts()
assert (fb["fixed_Re"], fb["equal_volumetric"], fb["equal_mass"]) == (250, 142, 21)
N.put("caBasisRe", int(fb["fixed_Re"]), src_rt + "rows with flow_basis fixed_Re (all rows of V2 are at a fixed Re)")
N.put("caBasisV", int(fb["equal_volumetric"]), src_rt + "rows with flow_basis equal_volumetric")
N.put("caBasisM", int(fb["equal_mass"]), src_rt + "rows with flow_basis equal_mass")

# repeated conditions (A01, Section 5) and the mesh study (A01, Section 9)
dup = pd.read_csv(f"{G}/a01_duplicates.csv")
n_rep_c, n_rep_r = dup.group.nunique(), len(dup)
assert (n_rep_c, n_rep_r) == (12, 30)
N.put("caRepConditions", n_rep_c, "a01_duplicates.csv, number of groups")
N.put("caRepRuns", n_rep_r, "a01_duplicates.csv, number of rows")
N.put("caDistinct", len(ALL) - (n_rep_r - n_rep_c), "413 runs minus (a01_duplicates.csv rows minus groups)")
assert len(ALL) - (n_rep_r - n_rep_c) == 395
gr = pd.read_csv(f"{G}/a02_grid_runs.csv")
st = pd.read_csv(f"{G}/a02_settings.csv", usecols=["source", "case_id"])
n_extra = int((st.source == "V2 grid_check").sum())
assert len(gr) == 26 and n_extra == 2
N.put("caMeshStudy", len(gr), "a02_grid_runs.csv, number of rows (the grid study of 22 September)")
N.put("caMeshExtra", n_extra, "a02_settings.csv, rows with source 'V2 grid_check'")
N.put("caMeshRuns", len(gr) + n_extra, "a02_grid_runs.csv rows + a02_settings.csv rows with source 'V2 grid_check'")
N.put("caFluent", V4.fluent.dropna().iloc[0].split(" build")[0], "run table of campaign V4, column fluent")

# loadings and ranges named in the table of the campaign
def pct(series):
    """the loadings of a block in per cent, without the water rows"""
    return sorted(100 * x for x in series.unique() if x > 0)



proj = V2[(V2.block == "B4") & (V2.particle == "TiO2")].phi
N.put("caPhiProject", lst(pct(proj)), src_rt + "campaign V2, block B4, TiO2, values of phi x 100")
N.put("caPhiPct", f"{100 * proj.max():.1f}", src_rt + "campaign V2, block B4, TiO2, largest phi x 100")
N.put("caPhiHalf", f"{100 * proj.min():.1f}", src_rt + "campaign V2, block B4, TiO2, smallest phi x 100")
N.put("caPhiRef", f"{100 * V3[(V3.block == 'S1') & (V3.phi > 0)].phi.max():.0f}", src_rt + "campaign V3, block S1, phi x 100")
b3t, b3a = pct(V2[(V2.block == "B3") & (V2.particle == "TiO2")].phi), pct(V2[(V2.block == "B3") & (V2.particle == "PALM_ASH")].phi)
N.put("caPhiSweepTi", f"{b3t[0]:.1f} to {b3t[-1]:.0f}", src_rt + "campaign V2, block B3, TiO2, range of phi x 100")
N.put("caPhiSweepAsh", f"{b3a[0]:.1f} to {b3a[-1]:.0f}", src_rt + "campaign V2, block B3, palm ash, range of phi x 100")
N.put("caPhiT", lst(pct(V4[V4.block == "T"].phi), 0), src_rt + "campaign V4, block T, values of phi x 100")
dk, dm = sorted(V4[V4.block == "D"].k_ratio.unique()), sorted(V4[V4.block == "D"].mu_ratio.unique())
N.put("caGenK", f"{dk[0]:.1f} to {dk[-1]:.1f}", src_rt + "campaign V4, block D, range of column k_ratio")
N.put("caGenMu", f"{dm[0]:.1f} to {dm[-1]:.1f}", src_rt + "campaign V4, block D, range of column mu_ratio")
N.put("caIterC", th(V4[V4.block == "C"].stability_iters_ran.max()), src_rt + "campaign V4, block C, column stability_iters_ran")
N.put("caReM", int(V3[V3.block == "M"].Re.iloc[0]), src_rt + "campaign V3, block M, column Re")

# =========================================================================== geometry, conditions, mesh
C2K = 273.15
assert ALL.T_nf_in_K.nunique() == 1 and ALL.Re_annulus.nunique() == 1
t_in = ALL.T_nf_in_K.iloc[0]
hot = ALL.groupby("set").T_hw_in_K.first()
bore = ALL.groupby("set").bore_m.first()
ow = ALL[ALL.set == "rig"].outer_wall.iloc[0]
h_loss, t_room = float(ow.split("_h")[1].split("_")[0]), float(ow.split("Tinf")[1])
assert (ALL[ALL.set != "rig"].outer_wall == "adiabatic").all() and ALL[ALL.set == "rig"].outer_wall.nunique() == 1
q_loss = ALL[ALL.set == "rig"].Q_pvc_W.abs()
assert q_loss.max() - q_loss.min() < 0.002
src_c = "run tables of the three campaigns, "
N.put("caTin", f"{t_in - C2K:.0f}", src_c + "column T_nf_in_K (295.15 K on every row) minus 273.15")
N.put("caThotRef", f"{hot['alhulaifi'] - C2K:.0f}", src_c + "set alhulaifi, column T_hw_in_K minus 273.15")
N.put("caThotRig", f"{hot['rig'] - C2K:.0f}", src_c + "set rig, column T_hw_in_K minus 273.15")
assert hot["ours"] == hot["alhulaifi"]
N.put("caOuterRef", f"{1000 * bore['alhulaifi']:.0f}", src_c + "set alhulaifi, column bore_m x 1000")
N.put("caOuterRig", f"{1000 * bore['rig']:.0f}", src_c + "sets ours and rig, column bore_m x 1000")
assert bore["ours"] == bore["rig"]
N.put("caHloss", f"{h_loss:.2f}", src_c + "set rig, column outer_wall (convective, h = 1.2575 W/m2K)")
N.put("caTroom", f"{t_room - C2K:.0f}", src_c + "set rig, column outer_wall (T_inf = 298.15 K) minus 273.15")
N.put("caQloss", f"{q_loss.mean():.1f}", src_c + "set rig, mean of |Q_pvc_W| over its 230 rows (range below 0.002 W)")
N.put("caReAnn", int(ALL.Re_annulus.iloc[0]), src_c + "column Re_annulus (800 on every row)")
res = sorted(V2[V2.block == "B4"].Re.unique())
assert res == [400, 800, 1200, 1600, 2000]
N.put("caReLo", res[0], src_c + "campaign V2, block B4, smallest Re")
N.put("caReHi", res[-1], src_c + "campaign V2, block B4, largest Re")

FCASE = "R_rig_water_p000_mB_Re800"
fld = pd.read_csv(f"{V4D}/R/{FCASE}/field.csv", usecols=["x_m", "r_m", "zone"])
xs, rs = np.sort(fld.x_m.unique()), np.sort(fld.r_m.unique())
r_i = fld[fld.zone == "wall_i"].r_m.iloc[0]
r_o = fld[fld.zone == "wall_o"].r_m.iloc[0]
r_out, L = rs[-1], xs[-1]
n_ax, n_tube = len(xs) - 1, int((rs <= r_i + 1e-9).sum()) - 1
n_wall = int(((rs >= r_i - 1e-9) & (rs <= r_o + 1e-9)).sum()) - 1
n_ann = int((rs >= r_o - 1e-9).sum()) - 1
n_rad = n_tube + n_wall + n_ann
assert (n_ax, n_tube, n_wall, n_ann) == (1150, 52, 8, 80) and n_ax * n_rad == 161000   # PROJECT_FACTS section 3, mesh A10
PUBLISHED_FINEST_GRID = 161000        # typed: reference study, Table 1, grid 10, column "Mesh elements"
assert n_ax * n_rad == PUBLISHED_FINEST_GRID
D = 2 * r_i
first_tube = r_i - rs[rs < r_i - 1e-9].max()
first_ann = rs[rs > r_o + 1e-9].min() - r_o
src_f = f"field.csv of case {FCASE} (campaign V4, block R), node coordinates: "
N.put("caBore", f"{1000 * D:.0f}", src_f + "2 x radius of the inner wall surface x 1000")
N.put("caBoreM", f"{D:.3f}", src_f + "2 x radius of the inner wall surface")
N.put("caRadius", f"{1000 * r_i:.0f}", src_f + "radius of the inner wall surface x 1000")
N.put("caWall", f"{1000 * (r_o - r_i):.0f}", src_f + "outer minus inner radius of the copper wall x 1000")
N.put("caLength", f"{L:.1f}", src_f + "largest x")
N.put("caCellsAx", th(n_ax), src_f + "number of axial node columns minus 1")
N.put("caCellsRad", n_rad, src_f + "number of radial node rows minus 1")
N.put("caCells", th(n_ax * n_rad), src_f + "axial cells x radial cells")
N.put("caCellsTube", n_tube, src_f + "radial cells between the axis and the inner wall surface")
N.put("caCellsWall", n_wall, src_f + "radial cells across the copper wall")
N.put("caCellsAnn", n_ann, src_f + "radial cells across the annulus")
N.put("caFirstCell", f"{1000 * first_tube:.3f}", src_f + "height of the tube-side cell at the wall x 1000")
N.put("caFirstCellAnn", f"{1000 * first_ann:.3f}", src_f + "height of the annulus-side cell at the tube wall x 1000")
N.put("caCellLen", f"{1000 * L / n_ax:.2f}", src_f + "tube length / axial cells x 1000")
N.put("caAspect", f"{(L / n_ax) / first_tube:.0f}", src_f + "cell length / height of the tube-side cell at the wall")
A_heat = math.pi * D * L
N.put("caArea", f"{A_heat:.4f}", src_f + "pi x D x L, the inner surface of the tube")

# =========================================================================== worked calculation: the Re-800 mass flow
PROP_SCRIPT = glob.glob("RESULTS_TO_BRING_BACK_V4/scripts/04_PROPERTY_CALCULATOR_*.py")
assert len(PROP_SCRIPT) == 1
spec = importlib.util.spec_from_file_location("propcalc", PROP_SCRIPT[0])
PC = importlib.util.module_from_spec(spec)
_argv, sys.argv = sys.argv, [sys.argv[0]]
spec.loader.exec_module(PC)
sys.argv = _argv
rho_w, cp_w, k_w, mu_w = PC.rho_water, PC.cp_water, PC.k_water, PC.mu_water      # reference study, Eqs. 5 to 8
assert abs(PC.D_I - D) < 1e-12 and abs(PC.L_TEST - L) < 1e-12

WCASE = "B4_rig_water_p000_mB_Re800"
S = json.load(open(f"{V2D}/B4/{WCASE}/summary.json"))
p2 = S["passes"][-1]
T_pass, mu_pass, mdot = p2["props"]["T_bulk_nf_K"], p2["props"]["nf"]["mu"], p2["flows"]["mdot_nf"]
Re_set = S["final"]["Re"]
assert abs(mu_w(T_pass) / mu_pass - 1) < 1e-12 and abs(Re_set * math.pi * D * mu_pass / 4 / mdot - 1) < 1e-12
wrow = V2.set_index("case_id").loc[WCASE]
assert abs(wrow.mdot_nf / mdot - 1) < 1e-9 and Re_set == 800
rho_in = rho_w(t_in)
A_c = math.pi * D ** 2 / 4
vdot = mdot / rho_in
assert abs(vdot / A_c / wrow.V_mean_m_s - 1) < 1e-6               # the run table's mean velocity is the inlet velocity
src_w = f"summary.json of case {WCASE} (campaign V2, block B4), "
N.put("caReCalc", f"{Re_set:.0f}", src_w + "final, Re")
N.put("caTbPass", f"{T_pass - C2K:.2f}", src_w + "last pass, props, T_bulk_nf_K minus 273.15 (the bulk temperature returned by the first pass)")
N.put("caMuPass", f"{1e4 * mu_pass:.3f}", src_w + "last pass, props, nf, mu x 1e4 (equals Eq. 7 of the reference study at that temperature)")
N.put("caMdot", f"{1000 * mdot:.3f}", src_w + "last pass, flows, mdot_nf x 1000; equals column mdot_nf of the run table")
N.put("caRhoIn", f"{rho_in:.2f}", "Eq. 5 of the reference study (script 04 of RESULTS_TO_BRING_BACK_V4/scripts, function rho_water) at 295.15 K")
N.put("caAc", f"{1e4 * A_c:.3f}", "pi x D^2 / 4 x 1e4, with D from the mesh")
N.put("caVdot", f"{1e6 * vdot:.3f}", f"case {WCASE}: mdot_nf / density of water at 295.15 K x 1e6")
N.put("caVdotL", f"{6e4 * vdot:.3f}", f"case {WCASE}: mdot_nf / density of water at 295.15 K x 60 000 (L/min)")
N.put("caUmean", f"{wrow.V_mean_m_s:.4f}", f"run table of campaign V2, case {WCASE}, column V_mean_m_s")
N.put("caReSolved", f"{wrow.Re_check:.1f}", f"run table of campaign V2, case {WCASE}, column Re_check")
N.put("caTbFinal", f"{wrow.T_bulk_nf_K - C2K:.2f}", f"run table of campaign V2, case {WCASE}, column T_bulk_nf_K minus 273.15")
N.put("caShift", f"{wrow.T_bulk_nf_K - T_pass:.2f}", f"case {WCASE}: T_bulk_nf_K of the run table minus T_bulk_nf_K of the last pass")
N.put("caKnots", S["provenance"]["property_table_knots"], src_w + "provenance, property_table_knots")
wc = pd.read_csv(f"{G}/a06_water_curve.csv").set_index("Re")
assert abs(wc.mdot[800] / mdot - 1) < 1e-9
for re_, tag in zip(res, "ABCDE"):
    N.put("caFlow" + tag, f"{6e4 * wc.mdot[re_] / rho_in:.2f}",
          f"a06_water_curve.csv, Re {re_}, column mdot / density of water at 295.15 K x 60 000 (L/min)")

# =========================================================================== worked calculation: TiO2 at 0.6 %, Sets A and B
ECASE = {"A": "E_rig_TiO2_0p6_p006_mA_eqQ_Re1200", "B": "E_rig_TiO2_0p6_p006_mB_eqQ_Re1200"}
v3i = V3.set_index("case_id")
ea, eb = v3i.loc[ECASE["A"]], v3i.loc[ECASE["B"]]
part = PC.PARTICLES["TiO2"]
phi = ea.phi
assert phi == 0.006 == eb.phi and ea.set == "rig" and ea.flow_basis == "equal_volumetric"
Tb = ea.T_bulk_nf_K
rw, cw, kw, mw = rho_w(Tb), cp_w(Tb), k_w(Tb), mu_w(Tb)
rp, cpp, kp = part["rho"], part["cp"], part["k"]
rho_nf = (1 - phi) * rw + phi * rp


def set_a(r_w, c_w):
    return dict(k=(1 + phi) ** 1.37, mu=(1 + phi) ** 11.3, cp=((1 - phi) * c_w + phi * cpp) / c_w)


def set_b(r_w, c_w, k_wat):
    num = kp + 2 * k_wat + 2 * phi * (kp - k_wat)
    den = kp + 2 * k_wat - phi * (kp - k_wat)
    r_nf = (1 - phi) * r_w + phi * rp
    return dict(k=num / den, mu=(1 - phi) ** -2.5, cp=((1 - phi) * r_w * c_w + phi * rp * cpp) / r_nf / c_w, num=num, den=den)


RA, RB = set_a(rw, cw), set_b(rw, cw, kw)
# the rules, evaluated here, give the properties that the run table records for the two runs. The solver reads each
# property from a table of 51 points and interpolates linearly, so the recorded value sits a little off the smooth rule.
dev = []
for nm, got, want in (("rho", rho_nf, ea.rho_nf), ("cp", RA["cp"] * cw, ea.cp_nf), ("k", RA["k"] * kw, ea.k_nf),
                      ("mu", RA["mu"] * mw, ea.mu_nf)):
    dev.append(abs(got / want - 1))
Tbb = eb.T_bulk_nf_K
RBb = set_b(rho_w(Tbb), cp_w(Tbb), k_w(Tbb))
for nm, got, want in (("rho", (1 - phi) * rho_w(Tbb) + phi * rp, eb.rho_nf), ("cp", RBb["cp"] * cp_w(Tbb), eb.cp_nf),
                      ("k", RBb["k"] * k_w(Tbb), eb.k_nf), ("mu", RBb["mu"] * mu_w(Tbb), eb.mu_nf)):
    dev.append(abs(got / want - 1))
assert max(dev) < 1.5e-4, dev
for q in ("k", "mu", "cp"):                     # Set B's ratios at the two bulk temperatures agree to the digits printed
    assert f"{RB[q]:.4f}" == f"{RBb[q]:.4f}"
rho_nf_in = (1 - phi) * rho_in + phi * rp
w_ref = V2.set_index("case_id").loc[ea.ref_case_id]
assert w_ref.name == "B4_rig_water_p000_mB_Re1200"
assert abs(ea.mdot_nf / (w_ref.mdot_nf * rho_nf_in / rho_in) - 1) < 1e-9     # equal volumetric flow, taken at the inlet
assert abs(100 * (ea.ref_ratio_h - 1) - 0.96) < 0.005 and abs(100 * (eb.ref_ratio_h - 1) - 1.05) < 0.006   # PROJECT_FACTS section 4

src_p = "script 04 of RESULTS_TO_BRING_BACK_V4/scripts (the property calculator of the campaigns), PARTICLES['TiO2'], "
src_e = f"case {ECASE['A']} (campaign V3, block E): "
N.put("caPhi", f"{phi:.3f}", f"run table of campaign V3, case {ECASE['A']}, column phi")
N.put("caOnePlus", f"{1 + phi:.3f}", "1 + phi, phi from the run table")
N.put("caOneMinus", f"{1 - phi:.3f}", "1 - phi, phi from the run table")
N.put("caRhoP", th(rp), src_p + "rho")
N.put("caCpP", f"{cpp:.0f}", src_p + "cp")
N.put("caKP", f"{kp:.1f}", src_p + "k")
N.put("caReHead", int(ea.Re), f"run table of campaign V3, case {ECASE['A']}, column Re (the water flow that is matched)")
N.put("caTbE", f"{Tb - C2K:.2f}", src_e + "column T_bulk_nf_K minus 273.15")
N.put("caRhoW", f"{rw:.2f}", src_e + "Eq. 5 of the reference study at T_bulk_nf_K")
N.put("caCpW", f"{cw:.1f}", src_e + "Eq. 6 of the reference study at T_bulk_nf_K")
N.put("caMuW", f"{1e4 * mw:.3f}", src_e + "Eq. 7 of the reference study at T_bulk_nf_K, x 1e4")
N.put("caKW", f"{kw:.4f}", src_e + "Eq. 8 of the reference study at T_bulk_nf_K")
N.put("caRhoNf", f"{rho_nf:.2f}", src_e + "(1 - phi) rho_w + phi rho_p; equals column rho_nf")
N.put("caRhoR", f"{rho_nf / rw:.4f}", src_e + "rho_nf / rho_w")
N.put("caAKr", f"{RA['k']:.4f}", "(1 + phi)^1.37, phi = 0.006")
N.put("caAMur", f"{RA['mu']:.4f}", "(1 + phi)^11.3, phi = 0.006")
N.put("caACpNf", f"{RA['cp'] * cw:.1f}", src_e + "(1 - phi) cp_w + phi cp_p; equals column cp_nf")
N.put("caACpr", f"{RA['cp']:.4f}", src_e + "cp_nf / cp_w, specific heat mixed by volume")
N.put("caBTwoKW", f"{2 * kw:.4f}", src_e + "2 k_w")
N.put("caBDk", f"{kp - kw:.4f}", src_e + "k_p - k_w")
N.put("caBNum", f"{RB['num']:.4f}", src_e + "numerator of the Maxwell rule")
N.put("caBDen", f"{RB['den']:.4f}", src_e + "denominator of the Maxwell rule")
N.put("caBKr", f"{RB['k']:.4f}", src_e + "Maxwell rule at T_bulk_nf_K")
N.put("caBMur", f"{RB['mu']:.4f}", "(1 - phi)^-2.5, phi = 0.006")
N.put("caBCpNf", f"{RB['cp'] * cw:.1f}", src_e + "[(1 - phi) rho_w cp_w + phi rho_p cp_p] / rho_nf")
N.put("caBCpr", f"{RB['cp']:.4f}", src_e + "cp_nf / cp_w, specific heat mixed by mass")
N.put("caTableDev", f"{100 * max(dev):.2f}", f"cases {ECASE['A']} and {ECASE['B']}: largest relative difference between "
      "the four rules evaluated at T_bulk_nf_K and columns rho_nf, cp_nf, k_nf, mu_nf, x 100")
N.put("caATbB", f"{Tbb - Tb:.2f}", f"T_bulk_nf_K of case {ECASE['B']} minus that of case {ECASE['A']}")
N.put("caAVisPct", f"{100 * (RA['mu'] - 1):.1f}", "100 x [(1 + phi)^11.3 - 1]")
N.put("caBVisPct", f"{100 * (RB['mu'] - 1):.1f}", "100 x [(1 - phi)^-2.5 - 1]")
# panel (b) of the figure: its window and how far the radius is stretched against the length
FIG_H = 132.0                                            # Word copy: (a) above (b); height of the figure in mm
BOX = [24.0 / 145.0, 13.0 / FIG_H, 40.0 / 145.0, 44.0 / FIG_H]   # position of panel (b), figure fractions

i0 = int(np.argmin(abs(xs - 0.9)))
xw = xs[i0 - 4:i0 + 5]
rlo, rhi = 6.42e-3, 8.72e-3
stretch = (BOX[3] * FIG_H / (1000 * (rhi - rlo))) / (BOX[2] * WIDE / MM / (1000 * (xw[-1] - xw[0])))
# Word copy: the stretch is computed from the Word axes box of panel (b) (40 x 44 mm); it must stay the caption's 6
print("panel (b) on the Word page: %.1f x %.1f mm; radial-over-axial stretch %.3f" % (
    BOX[2] * WIDE / MM, BOX[3] * FIG_H, stretch))
assert round(stretch) == 6, f"stretch of panel (b) is {stretch:.3f}, not the caption's 6"
N.put("caStretch", f"{stretch:.0f}", "fig8_domain.py: scale of the radial axis of panel (b) over the scale of its axial axis")
N.put("caXmid", f"{xs[i0]:.2f}", src_f + "the axial node nearest to mid-length")
N.put("caMeshFiner", f"{210 / n_rad:.1f}", "mesh B210 of block M: 210 radial cells in the tube, wall and annulus count of the production mesh 140 (A01, Table A01-2)")
N.write("s8_01")

# =========================================================================== the figure (Word layout: (a) above (b))
FS9 = 9
fig = plt.figure(figsize=(WIDE, FIG_H * MM))
HA = 70.0                                         # height of panel (a), mm, at the top of the figure
ax = fig.add_axes([0.0, 1 - HA / FIG_H, 1.0, HA / FIG_H])
ax.set_xlim(0, 100)
ax.set_ylim(0, 64)
ax.axis("off")
x0, x1 = 24.0, 76.0
yA, yT, yW, yO = 12.0, 27.5, 32.5, 53.0          # axis, inner wall surface, outer wall surface, outer wall
ax.add_patch(Rectangle((x0, yA), x1 - x0, yT - yA, fc=COLD, ec="none"))
ax.add_patch(Rectangle((x0, yT), x1 - x0, yW - yT, fc=COPPER, ec="none"))
ax.add_patch(Rectangle((x0, yW), x1 - x0, yO - yW, fc=HOT, ec="none"))
ax.plot([x0, x1], [yO, yO], color=INK, lw=1.4)
ax.plot([x0 - 2.5, x1 + 2.5], [yA, yA], color=INK, lw=0.6, ls=(0, (6, 2, 1, 2)))
for xx in (x0, x1):
    ax.plot([xx, xx], [yA, yT], color=INK, lw=0.7, ls=(0, (2, 1.5)))
    ax.plot([xx, xx], [yW, yO], color=INK, lw=0.7, ls=(0, (2, 1.5)))
    ax.plot([xx, xx], [yT, yW], color=INK, lw=1.4)
kw_ar = dict(arrowstyle="-|>", mutation_scale=7, lw=0.9, color=INK, shrinkA=0, shrinkB=0)
xm = (x0 + x1) / 2
for xx in (x0 + 7, xm, x1 - 7):
    ax.add_patch(FancyArrowPatch((xx - 4.5, 15.0), (xx + 4.5, 15.0), **kw_ar))
    ax.add_patch(FancyArrowPatch((xx + 4.5, 49.0), (xx - 4.5, 49.0), **kw_ar))
ax.text(xm, 23.4, r"tube: water or nanofluid, Re %d to %d" % (res[0], res[-1]), ha="center", va="center", fontsize=FS9)
ax.text(xm, 19.6, r"$r$ = 0 to %.0f mm, %d cells" % (1000 * r_i, n_tube), ha="center", va="center", fontsize=FS9, color=MUTE)
ax.text(xm - 1.2, (yT + yW) / 2, r"copper wall, %.0f mm, %d cells" % (1000 * (r_o - r_i), n_wall), ha="right",
        va="center", fontsize=FS9, color="white")
ax.text(xm + 4.6, (yT + yW) / 2, "solved as a solid", ha="left", va="center", fontsize=FS9, color="white")
ax.text(xm, 44.6, r"annulus: hot water in counter-flow, Re %d" % ALL.Re_annulus.iloc[0], ha="center", va="center",
        fontsize=FS9)
ax.text(xm, 41.0, r"$r$ = %.0f to %.0f mm (rig) or %.0f mm (reference study), %d cells" % (
    1000 * r_o, 500 * bore["rig"], 500 * bore["alhulaifi"], n_ann), ha="center", va="center", fontsize=FS9, color=MUTE)
ax.text(xm, 55.2, r"outer wall: adiabatic, or heat loss to the room at %.0f\,°C (rig's conditions)" % (t_room - C2K),
        ha="center", va="bottom", fontsize=FS9)
ax.text(x1 + 3.2, yA, "axis of symmetry", va="center", ha="left", fontsize=FS9, color=MUTE)
# the four openings
ax.text(x0 - 1.6, (yA + yT) / 2, "mass-flow inlet\n" + r"%.0f\,°C" % (t_in - C2K), ha="right", va="center", fontsize=FS9,
        linespacing=1.2)
ax.text(x1 + 1.6, (yA + yT) / 2 + 2.2, "pressure\noutlet", ha="left", va="center", fontsize=FS9, linespacing=1.2)
ax.text(x1 + 1.6, (yW + yO) / 2, "mass-flow inlet\n" + r"%.0f\,°C (rig) or" % (hot["rig"] - C2K) + "\n" +
        r"%.0f\,°C" % (hot["alhulaifi"] - C2K), ha="left", va="center", fontsize=FS9, linespacing=1.2)
ax.text(x0 - 1.6, (yW + yO) / 2, "pressure\noutlet", ha="right", va="center", fontsize=FS9, linespacing=1.2)
# length
ax.annotate("", xy=(x0, 5.0), xytext=(x1, 5.0), arrowprops=dict(arrowstyle="<|-|>", lw=0.6, color=MUTE, mutation_scale=5,
                                                                shrinkA=0, shrinkB=0))
ax.text(xm, 6.0, r"$x$ = 0 to %.1f m, %s cells of %.2f mm" % (L, th(n_ax), 1000 * L / n_ax), ha="center", va="bottom",
        fontsize=FS9, color=MUTE)
# the window of panel (b)
ax.add_patch(Rectangle((xm + 1.1, yT - 2.2), 2.4, yW - yT + 4.4, fc="none", ec=INK, lw=0.8, zorder=5))
ax.plot([xm + 1.1, xm - 3.0], [yW + 2.2, yW + 3.6], color=INK, lw=0.5)
ax.text(xm - 3.4, yW + 3.8, r"panel (b), at $x$ = %.2f m" % xs[i0], fontsize=FS9, va="center", ha="right")
ax.text(0.5, 63.5, r"\textbf{(a)}", fontsize=FS_TAG, ha="left", va="top")

# ---- (b) the mesh at the wall, drawn from the node coordinates
bx = fig.add_axes(BOX)
rw_ = rs[(rs >= rlo) & (rs <= rhi)]
bx.axhspan(1000 * rlo, 1000 * r_i, color=COLD, lw=0)
bx.axhspan(1000 * r_i, 1000 * r_o, color="#E3B48E", lw=0)
bx.axhspan(1000 * r_o, 1000 * rhi, color=HOT, lw=0)
for r_ in rw_:
    bx.plot([xw[0], xw[-1]], [1000 * r_, 1000 * r_], color=INK, lw=0.28, solid_capstyle="butt")
for x_ in xw:
    bx.plot([x_, x_], [1000 * rlo, 1000 * rhi], color=INK, lw=0.28, solid_capstyle="butt")
bx.plot([xw[0], xw[-1]], [1000 * r_i] * 2, color=INK, lw=0.9)
bx.plot([xw[0], xw[-1]], [1000 * r_o] * 2, color=INK, lw=0.9)
bx.set_xlim(xw[0], xw[-1])
bx.set_ylim(1000 * rlo, 1000 * rhi)
bx.set_xticks([0.895, 0.900, 0.905])
bx.set_xticklabels(["0.895", "0.900", "0.905"])
bx.set_yticks([6.5, 7.0, 7.5, 8.0, 8.5])
bx.set_xlabel(r"distance along the tube, $x$, m")
bx.set_ylabel(r"radius, $r$, mm")
for sp in ("top", "right"):
    bx.spines[sp].set_visible(True)
# labels of the three bands, outside the mesh at the right, with leaders
lab_x = 1.07                                       # axes fraction, right of the mesh
kw_lead = dict(arrowstyle="-", lw=0.5, color=INK, shrinkA=1.5, shrinkB=0)
for yv, txt in ((8.47, "annulus: first cell %.3f mm" % (1000 * first_ann)),
                (7.5, "copper: %d cells" % n_wall),
                (6.62, "tube-side fluid: cells shrink to\n%.3f mm at the wall" % (1000 * first_tube))):
    yf = (yv - 1000 * rlo) / (1000 * (rhi - rlo))
    bx.annotate(txt, xy=(0.93, yf), xycoords="axes fraction", xytext=(lab_x, yf), textcoords="axes fraction",
                ha="left", va="center", fontsize=FS9, linespacing=1.15, arrowprops=kw_lead, annotation_clip=False)
bx.text(-0.42, 1.04, r"\textbf{(b)}", transform=bx.transAxes, fontsize=FS_TAG, ha="left", va="bottom")
bx.text(lab_x, 1.04, "each cell is %.2f mm long" % (1000 * L / n_ax), transform=bx.transAxes, fontsize=FS9, ha="left",
        va="bottom", color=MUTE)
save(fig, "fig8_domain")
