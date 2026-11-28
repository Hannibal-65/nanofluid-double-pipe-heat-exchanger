#!/usr/bin/env python3
"""CH08 COPY (6 Nov 2026) of REPORT/WORD_STYLE/tools/figs, run through the figure kit by the Chapter 8 agent:
    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py <this script> --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word
WORD COPY (REPORT/WORD_STYLE, 6 Nov 2026): same data part as the chapter script; only the plotting part is
re-laid-out for the Word page with 9 pt Times New Roman lettering. Writes only into REPORT/WORD_STYLE/figures."""
"""Figure fig:bases and the numbers of Section 8.6, "The comparison basis" (section writer W4, 11 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/chapter/figs/fig8_bases.py
Reads:  analysis/generated/a06_bases.csv, a06_water_curve.csv      (outputs of analysis/scripts/a06_bases.py)
        analysis/generated/a02_block_M.csv                         (one number: the effect of the mesh on a ratio)
        the three campaign tables, through analysis/scripts/a06_bases.py: load_campaigns(), for the inputs of the
        worked calculations (one named run per calculation); only the columns listed in KEEP are kept
Writes: chapter/figs/out/fig8_bases.pdf (and its preview), chapter/num/s8_06.tex, chapter/ledger/s8_06.csv

Every h is bulk-mean; conditions: the rig's; water: campaign V2, block B4.
"""
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/tools/figs")   # Word copy: the shim, not the chapter helper
import ch8fig_word as _w  # noqa: E402
sys.modules["ch8fig"] = _w
from ch8fig import *  # noqa: E402,F401,F403

sys.path.insert(0, f"{A}/scripts")
from a06_bases import load_campaigns  # noqa: E402

N = Numbers("ba")
D = 0.014                                   # bore of the tube, m (geometry of the exchanger)
AC = np.pi * D ** 2 / 4                     # cross-section of the bore, m2
KEEP = ["case_id", "block", "set", "fluid", "prop_model", "Re", "rho_nf", "cp_nf", "k_nf", "mu_nf", "mdot_nf",
        "V_mean_m_s", "Re_check", "T_nf_in_K", "T_nf_out_K", "T_bulk_nf_K", "T_wall_i_K", "T_bulk_hw_K", "Q_W",
        "h_W_m2K", "Nu", "dP_Pa", "pump_W"]


def same(printed, value, nd):
    """the value recomputed from the printed inputs must print as the macro does"""
    assert f"{value:.{nd}f}" == printed, f"printed {printed}, from the printed inputs {value:.{nd + 3}f}"


# =========================================================================== the analysis outputs
BS = pd.read_csv(f"{G}/a06_bases.csv")
WC = pd.read_csv(f"{G}/a06_water_curve.csv").set_index("Re")
FL = [("TiO2", "Ti"), ("palm ash", "Ash"), ("hybrid", "Hyb")]
BASES = [("same Re", "Re"), ("equal volumetric flow", "V"), ("equal mass flow", "M"), ("equal pumping power", "W")]
FLOWS = [(400, "Lo"), (1200, "Mid"), (2000, "Hi")]


def cell(fl, st, b, re_):
    r = BS[(BS.fluid == fl) & (BS.set == st) & (BS.basis == b) & (BS.water_Re == re_)]
    assert len(r) == 1, (fl, st, b, re_)
    return r.iloc[0]


# ---- Table tab:bases: three fluids, two sets, four bases, three flows
n_not = 0
for fl, ft in FL:
    for st in "AB":
        for b, bt in BASES:
            for re_, rt in FLOWS:
                r = cell(fl, st, b, re_)
                src = f"a06_bases.csv: {fl}, set {st}, {b}, water_Re {re_}, column dh (run {r.case_id})"
                if r.solved != "yes":
                    assert b == "equal pumping power" and re_ == 2000 and np.isnan(r.dh)
                    N.put(f"ba{ft}{st}{bt}{rt}", "not solved", src + "; column solved: outside water's solved range")
                    n_not += 1
                else:
                    N.put(f"ba{ft}{st}{bt}{rt}", sg(r.dh), src)
assert n_not == 6                                           # every equal-pumping-power cell at the Re-2000 flow
dh = {(fl, st, b): cell(fl, st, b, 1200).dh for fl, _ in FL for st in "AB" for b, _ in BASES}
# headline values stated in A06, Section 1 and Table A06-3
for st, exp in (("A", ["2.57", "0.96", "0.36", "0.08"]), ("B", ["0.91", "1.05", "0.46", "0.82"])):
    assert [f"{dh[('TiO2', st, b)]:.2f}" for b, _ in BASES] == exp
assert [f"{dh[(f, 'A', 'equal volumetric flow')]:.2f}" for f, _ in FL] == ["0.96", "0.59", "0.77"]
assert [f"{dh[(f, 'B', 'equal volumetric flow')]:.2f}" for f, _ in FL] == ["1.05", "-0.23", "0.41"]

# ---- what Set A and Set B give the three fluids (property ratios of the runs at equal volumetric flow, Re-1200 flow)
ev12 = {(fl, st): cell(fl, st, "equal volumetric flow", 1200) for fl, _ in FL for st in "AB"}
kA = [ev12[(f, "A")].k_ratio for f, _ in FL]
muA = [ev12[(f, "A")].mu_ratio for f, _ in FL]
muB = [ev12[(f, "B")].mu_ratio for f, _ in FL]
assert len({f"{x:.4f}" for x in kA}) == 1
N.put("baKA", f"{kA[0]:.4f}", "a06_bases.csv: equal volumetric flow, water_Re 1200, set A, column k_ratio (the same for the three fluids)")
N.put("baMuAlo", f"{min(muA):.3f}", "a06_bases.csv: equal volumetric flow, water_Re 1200, set A, column mu_ratio, smallest of three fluids")
N.put("baMuAhi", f"{max(muA):.3f}", "a06_bases.csv: equal volumetric flow, water_Re 1200, set A, column mu_ratio, largest of three fluids")
N.put("baMuBlo", f"{min(muB):.3f}", "a06_bases.csv: equal volumetric flow, water_Re 1200, set B, column mu_ratio, smallest (TiO2)")
N.put("baMuBhi", f"{max(muB):.3f}", "a06_bases.csv: equal volumetric flow, water_Re 1200, set B, column mu_ratio, largest (palm ash)")
N.put("baRhoTi", f"{ev12[('TiO2', 'A')].mdot_ratio:.4f}", "a06_bases.csv: TiO2, set A, equal volumetric flow, water_Re 1200, column mdot_ratio (= density ratio at 22 C)")
N.put("baRhoAsh", f"{ev12[('palm ash', 'A')].mdot_ratio:.4f}", "a06_bases.csv: palm ash, set A, equal volumetric flow, water_Re 1200, column mdot_ratio (= density ratio at 22 C)")
N.put("baRhoHyb", f"{ev12[('hybrid', 'A')].mdot_ratio:.4f}", "a06_bases.csv: hybrid, set A, equal volumetric flow, water_Re 1200, column mdot_ratio (= density ratio at 22 C)")
# under Set A the three fluids agree at the same Re and at equal mass flow
for b, tag in (("same Re", "Re"), ("equal mass flow", "M")):
    v = [dh[(f, "A", b)] for f, _ in FL]
    N.put(f"baSpreadA{tag}", f"{max(v) - min(v):.3f}", f"a06_bases.csv: set A, {b}, water_Re 1200, column dh, largest minus smallest of the three fluids")
# equal volumetric flow minus equal mass flow (a density conversion), both sets
for fl, ft in (("TiO2", "Ti"), ("palm ash", "Ash")):
    v = [dh[(fl, st, "equal volumetric flow")] - dh[(fl, st, "equal mass flow")] for st in "AB"]
    assert f"{v[0]:.2f}" == f"{v[1]:.2f}"
    N.put(f"baVminusM{ft}", f"{v[0]:.2f}", f"a06_bases.csv: {fl}, water_Re 1200, column dh, equal volumetric flow minus equal mass flow (sets A and B give the same)")
# range of the four bases for TiO2 under Set B
vB = [dh[("TiO2", "B", b)] for b, _ in BASES]
N.put("baTiBmin", sg(min(vB)), "a06_bases.csv: TiO2, set B, water_Re 1200, column dh, smallest of the four bases")
N.put("baTiBmax", sg(max(vB)), "a06_bases.csv: TiO2, set B, water_Re 1200, column dh, largest of the four bases")

# ---- equal pumping power: water's solved range, and where the matched water flow lies
N.put("baWatWlo", f"{WC.W[400] * 1e3:.4f}", "a06_water_curve.csv: Re 400, column W (W) x 1000")
N.put("baWatWhi", f"{WC.W[2000] * 1e3:.3f}", "a06_water_curve.csv: Re 2000, column W (W) x 1000")
pw = BS[BS.basis == "equal pumping power"]
for re_, rt in ((400, "Lo"), (1200, "Mid")):
    s = pw[pw.water_Re == re_]
    assert len(s) == 6 and (s.solved == "yes").all()
    N.put(f"baReAtW{rt}a", f"{s.water_Re_at_that_power.min():.0f}", f"a06_bases.csv: equal pumping power, water_Re {re_}, column water_Re_at_that_power, smallest of six")
    N.put(f"baReAtW{rt}b", f"{s.water_Re_at_that_power.max():.0f}", f"a06_bases.csv: equal pumping power, water_Re {re_}, column water_Re_at_that_power, largest of six")
ex = BS[(BS.basis == "equal volumetric flow") & (BS.water_Re == 2000)].W_ratio
assert len(ex) == 6 and (ex > 1).all()
N.put("baWexLo", f"{100 * (ex.min() - 1):.1f}", "a06_bases.csv: equal volumetric flow, water_Re 2000, column W_ratio, smallest of six, as per cent above 1")
N.put("baWexHi", f"{100 * (ex.max() - 1):.1f}", "a06_bases.csv: equal volumetric flow, water_Re 2000, column W_ratio, largest of six, as per cent above 1")

# ---- water's own exponent of h on its mass flow, between successive solved flows
lm, lh = np.log(WC.mdot.values), np.log(WC.h.values)
beta = np.diff(lh) / np.diff(lm)
assert [f"{x:.3f}" for x in beta] == ["0.271", "0.297", "0.317", "0.332"]            # a06_report.txt, section 1
N.put("baExpWlo", f"{beta[1]:.2f}", "a06_water_curve.csv: ln(h) against ln(mdot) between Re 800 and 1200")
N.put("baExpWhi", f"{beta[2]:.2f}", "a06_water_curve.csv: ln(h) against ln(mdot) between Re 1200 and 1600")

# =========================================================================== the worked calculations: one fluid
# TiO2 0.6 %, Set A, the Re-1200 flow. Runs: water V2 B4; same Re V2 B4; equal volumetric flow V3 E; equal mass V3 EM
V2, V3, V4 = load_campaigns()
V2, V3 = V2[KEEP].set_index("case_id"), V3[KEEP].set_index("case_id")
ID = dict(w="B4_rig_water_p000_mB_Re1200", wb="B4_rig_water_p000_mB_Re1600", r="B4_rig_TiO2_0p6_p006_mA_Re1200",
          v="E_rig_TiO2_0p6_p006_mA_eqQ_Re1200", m="EM_rig_TiO2_0p6_p006_mA_eqM_Re1200")
R = dict(w=V2.loc[ID["w"]], wb=V2.loc[ID["wb"]], r=V2.loc[ID["r"]], v=V3.loc[ID["v"]], m=V3.loc[ID["m"]])
CAMP = dict(w="V2 block B4", wb="V2 block B4", r="V2 block B4", v="V3 block E", m="V3 block EM")
TAG = dict(w="W", wb="Wb", r="R", v="V", m="M")
P = {}                                       # the printed strings, to test that each calculation reproduces


def put(key, col_tag, value, nd, what, scale=1.0):
    name = f"ba{TAG[key]}{col_tag}"
    P[name] = N.put(name, f"{value * scale:.{nd}f}", f"campaign {CAMP[key]}, run {ID[key]}, {what}")


for key in ("w", "r", "v", "m"):
    x = R[key]
    put(key, "mdot", x.mdot_nf, 4, "column mdot_nf (kg/s) x 1000", 1e3)
    put(key, "mu", x.mu_nf, 4, "column mu_nf (Pa s) x 1000", 1e3)
    put(key, "um", x.V_mean_m_s, 6, "column V_mean_m_s")
    put(key, "Vdot", x.V_mean_m_s * AC, 3, "column V_mean_m_s x pi D^2/4, in mL/s", 1e6)
    put(key, "Re", x.Re_check, 0, "column Re_check")
    put(key, "h", x.h_W_m2K, 3, "column h_W_m2K")
    put(key, "dP", x.dP_Pa, 4, "column dP_Pa")
    put(key, "rho", x.rho_nf, 2, "column rho_nf (at the bulk temperature)")
    put(key, "W", x.pump_W, 5, "column pump_W (W) x 1000", 1e3)
put("wb", "h", R["wb"].h_W_m2K, 3, "column h_W_m2K")
put("wb", "W", R["wb"].pump_W, 5, "column pump_W (W) x 1000", 1e3)
N.put("baTin", f"{R['w'].T_nf_in_K - 273.15:.0f}", f"campaign V2 block B4, run {ID['w']}, column T_nf_in_K minus 273.15 (inlet temperature of the tube-side fluid, C)")
assert all(abs(R[k].T_nf_in_K - 295.15) < 1e-9 for k in R)
N.put("baWLmin", f"{R['w'].V_mean_m_s * AC * 6e4:.3f}", f"campaign V2 block B4, run {ID['w']}, column V_mean_m_s x pi D^2/4, in L/min")
# the runs are the ones the analysis used
for key, b in (("r", "same Re"), ("v", "equal volumetric flow"), ("m", "equal mass flow")):
    c = cell("TiO2", "A", b, 1200)
    assert c.case_id == ID[key] and abs(100 * (R[key].h_W_m2K / R["w"].h_W_m2K - 1) - c.dh) < 1e-9
assert abs(WC.h[1200] - R["w"].h_W_m2K) < 1e-9 and abs(WC.W[1600] - R["wb"].pump_W) < 1e-15

# Calculation 1: the Reynolds number and the volumetric flow of each run, from its printed mass flow and viscosity
for key in ("w", "r", "v", "m"):
    t = TAG[key]
    same(P[f"ba{t}Re"], 4 * float(P[f"ba{t}mdot"]) * 1e-3 / (np.pi * D * float(P[f"ba{t}mu"]) * 1e-3), 0)
    same(P[f"ba{t}Vdot"], float(P[f"ba{t}um"]) * AC * 1e6, 3)
    assert abs(R[key].mdot_nf / (R[key].V_mean_m_s * AC) / (R["w"].mdot_nf / (R["w"].V_mean_m_s * AC)) -
               (1.0 if key == "w" else ev12[("TiO2", "A")].mdot_ratio)) < 2e-5       # the velocity is the inlet's
assert P["baVVdot"] == P["baWVdot"] and P["baMmdot"] == P["baWmdot"]
for key, tag, what in (("r", "R", "same Re"), ("v", "V", "equal volumetric flow"), ("m", "M", "equal mass flow")):
    c = cell("TiO2", "A", what, 1200)
    assert abs(c.mdot_ratio - R[key].mdot_nf / R["w"].mdot_nf) < 1e-9
    N.put(f"ba{tag}mdotRatio", f"{c.mdot_ratio:.4f}", f"a06_bases.csv: TiO2, set A, {what}, water_Re 1200, column mdot_ratio")
    N.put(f"ba{tag}dPRatio", f"{c.dP_ratio:.3f}", f"a06_bases.csv: TiO2, set A, {what}, water_Re 1200, column dP_ratio")
    N.put(f"ba{tag}WRatio", f"{c.W_ratio:.3f}", f"a06_bases.csv: TiO2, set A, {what}, water_Re 1200, column W_ratio")
N.put("baRmuRatio", f"{cell('TiO2', 'A', 'same Re', 1200).mu_ratio:.4f}", "a06_bases.csv: TiO2, set A, same Re, water_Re 1200, column mu_ratio")
same(N.items["baRmdotRatio"][0], float(P["baRmdot"]) / float(P["baWmdot"]), 4)
same(N.items["baVmdotRatio"][0], float(P["baVmdot"]) / float(P["baWmdot"]), 4)
# how h of the same fluid follows its own flow, between its run at the same Re and its run at equal volumetric flow
dm = 100 * (R["r"].mdot_nf / R["v"].mdot_nf - 1)
dhh = 100 * (R["r"].h_W_m2K / R["v"].h_W_m2K - 1)
n_fl = np.log(R["r"].h_W_m2K / R["v"].h_W_m2K) / np.log(R["r"].mdot_nf / R["v"].mdot_nf)
N.put("baStepMdot", f"{dm:.1f}", f"runs {ID['r']} and {ID['v']}: ratio of column mdot_nf, as per cent")
N.put("baStepH", f"{dhh:.1f}", f"runs {ID['r']} and {ID['v']}: ratio of column h_W_m2K, as per cent")
N.put("baExpFluid", f"{n_fl:.2f}", f"runs {ID['r']} and {ID['v']}: ln(ratio of h_W_m2K) / ln(ratio of mdot_nf)")
same(N.items["baExpFluid"][0], np.log(float(P["baRh"]) / float(P["baVh"])) / np.log(float(P["baRmdot"]) / float(P["baVmdot"])), 2)
for ft, key in (("Ti", "baRhoTi"), ("Ash", "baRhoAsh")):                # the density ratio raised to that exponent
    assert f"{100 * (float(N.items[key][0]) ** float(N.items['baExpFluid'][0]) - 1):.2f}" == N.items[f"baVminusM{ft}"][0]

# Calculation 2: pumping power = pressure drop x volumetric flow at the bulk temperature (the run table's pump_W)
for t in ("W", "V"):
    same(P[f"ba{t}W"], float(P[f"ba{t}dP"]) * float(P[f"ba{t}mdot"]) * 1e-3 / float(P[f"ba{t}rho"]) * 1e3, 5)
same(N.items["baVWRatio"][0], float(P["baVW"]) / float(P["baWW"]), 3)
N.put("baVWpct", f"{100 * (R['v'].pump_W / R['w'].pump_W - 1):.1f}", f"runs {ID['v']} and {ID['w']}: ratio of column pump_W, as per cent above 1")

# Calculation 3: water's h at the fluid's pumping power, a straight line in ln h against ln W between two solved flows
assert R["w"].pump_W < R["v"].pump_W < R["wb"].pump_W
n_w = np.log(R["wb"].h_W_m2K / R["w"].h_W_m2K) / np.log(R["wb"].pump_W / R["w"].pump_W)
h_at = R["w"].h_W_m2K * (R["v"].pump_W / R["w"].pump_W) ** n_w
cw = cell("TiO2", "A", "equal pumping power", 1200)
assert abs(100 * (R["v"].h_W_m2K / h_at - 1) - cw.dh) < 1e-9                         # the analysis value
N.put("baWexp", f"{n_w:.4f}", f"runs {ID['w']} and {ID['wb']}: ln(ratio of h_W_m2K) / ln(ratio of pump_W)")
N.put("baHwAtW", f"{h_at:.3f}", f"water's h at the pumping power of run {ID['v']}: ln-ln line between runs {ID['w']} and {ID['wb']} (a06_bases.py: at_power)")
N.put("baWReAtW", f"{cw.water_Re_at_that_power:.0f}", "a06_bases.csv: TiO2, set A, equal pumping power, water_Re 1200, column water_Re_at_that_power")
N.put("baWmdotRatio", f"{cw.mdot_ratio:.4f}", "a06_bases.csv: TiO2, set A, equal pumping power, water_Re 1200, column mdot_ratio")
same(N.items["baWexp"][0], np.log(float(P["baWbh"]) / float(P["baWh"])) / np.log(float(P["baWbW"]) / float(P["baWW"])), 4)
same(N.items["baHwAtW"][0], float(P["baWh"]) * (float(P["baVW"]) / float(P["baWW"])) ** float(N.items["baWexp"][0]), 3)

# Calculation 4: the four changes in h, from the printed h values
for num, den, b in ((P["baRh"], P["baWh"], "same Re"), (P["baVh"], P["baWh"], "equal volumetric flow"),
                    (P["baMh"], P["baWh"], "equal mass flow"), (P["baVh"], N.items["baHwAtW"][0], "equal pumping power")):
    same(f"{dh[('TiO2', 'A', b)]:.2f}", 100 * (float(num) / float(den) - 1), 2)

# the effect of the mesh on a ratio of a nanofluid run to a water run (mesh block M of campaign V3; Section 8.2)
BM = pd.read_csv(f"{G}/a02_block_M.csv")
rm = BM[BM.fluid.str.startswith("ratio")].change_pct.abs().max()
N.put("baRatioMesh", f"{rm:.5f}", "a02_block_M.csv: rows 'ratio TiO2 0.6 % / water', largest |change_pct| (percentage points, mesh 1150 x 140 against 1150 x 210)")
assert N.items["baRatioMesh"][0] == "0.00013"                                         # A02; the letter's Table 1

N.write("s8_06")

# =========================================================================== the figure: three fluids, four bases
# Word layout: (a) and (b) side by side, (c) below (a) with the legend and the note beside it
FH = 136.0
def box(x0, y0, w, h):
    return [x0 / 145.0, y0 / FH, w / 145.0, h / FH]
fig = plt.figure(figsize=(WIDE, FH * MM))
ax0 = fig.add_axes(box(15, 84, 62, 46))
axs = [ax0, fig.add_axes(box(82, 84, 62, 46), sharey=ax0), fig.add_axes(box(15, 17, 62, 46), sharey=ax0)]
xl = ["same\nRe", "equal\nvolumetric\nflow", "equal\nmass\nflow", "equal\npumping\npower"]
x, w = np.arange(4), 0.38
lo, hi = -1.38, 3.3
titles = {"TiO2": r"TiO$_2$, 0.6\,\%", "palm ash": r"palm ash, 0.6\,\%", "hybrid": r"hybrid, 0.3\,\% + 0.3\,\%"}


def lab(ax, xx, v, col):
    s = (r"$-$" if v < 0 else "") + f"{abs(v):.2f}"
    ax.text(xx, v + (0.05 if v >= 0 else -0.05), s, ha="center", va="bottom" if v >= 0 else "top", fontsize=9, color=col,
            rotation=90)


for ax, (fl, _), tag in zip(axs, FL, "abc"):
    ax.axvspan(0.5, 1.5, color=WASH, lw=0)
    a_ = [dh[(fl, "A", b)] for b, _ in BASES]
    b_ = [dh[(fl, "B", b)] for b, _ in BASES]
    ax.bar(x - w / 2, a_, w, color=SETA, lw=0, label="Set A", zorder=3)
    ax.bar(x + w / 2, b_, w, facecolor=SETB, edgecolor="white", hatch="//////", lw=0, label="Set B", zorder=3)
    for i in range(4):
        lab(ax, x[i] - w / 2, a_[i], SETA)
        lab(ax, x[i] + w / 2, b_[i], SETB)
    ax.axhline(0, color=INK, lw=0.6, zorder=4)
    ax.set_ylim(lo, hi)
    ax.set_xlim(-0.55, 3.55)
    ax.set_xticks(x)
    ax.set_xticklabels(xl, linespacing=1.08)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.spines["bottom"].set_visible(False)
    hgrid(ax)
    ax.set_title(titles[fl], loc="left", fontsize=9, pad=4)
    panel(ax, tag, x=-0.015, y=1.035)
axs[1].tick_params(axis="y", labelleft=False)
axs[0].set_ylabel(r"change in $h$ against water, \%")
axs[2].set_ylabel(r"change in $h$ against water, \%")
axs[0].text(1.0, hi - 0.08, "the rig's\nbasis", ha="center", va="top", fontsize=9, color=MUTE, linespacing=1.1)
axs[2].legend(loc="upper left", bbox_to_anchor=(1.08, 1.0), handlelength=1.2, handleheight=0.9, ncol=1, borderaxespad=0.0,
              labelspacing=0.45)
save(fig, "fig8_bases")
