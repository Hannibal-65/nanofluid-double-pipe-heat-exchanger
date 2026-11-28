#!/usr/bin/env python3
"""A02 verification for Chapter 8 (CH08 agent, 6 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a02_verification.py

Reads (read-only):
    the three campaign folders (ALL_RESULTS.csv, every summary.json, every final-pass journal and monitors.csv,
    axial_profiles.csv of the water runs)
    RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study/         (the 26-run grid study of 22 September)
    .../WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data/grid_check/   (2 runs)
    RESULTS_TO_BRING_BACK_V3/data/V3_M_MESH.csv                (cross-check only)
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a02_settings.csv, a02_grid_runs.csv, a02_gci.csv, a02_block_M.csv, a02_fre.csv, a02_energy.csv,
    a02_repeat.csv, a02_drift.csv, a02_pass1_check.csv, a02_report.txt
"""
import csv, glob, json, math, os, re
import numpy as np
import pandas as pd

ROOT = os.getcwd()
OUT = os.path.join(ROOT, "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated")
os.makedirs(OUT, exist_ok=True)
DATA = {
    "V2": "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data",
    "V3": "RESULTS_TO_BRING_BACK_V3/data",
    "V4": "RESULTS_TO_BRING_BACK_V4/data",
}
GRID = "RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study"
D_I, L = 0.014, 1.8
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


def last_pass(folder):
    p = sorted(q for q in glob.glob(os.path.join(folder, "pass*")) if os.path.isdir(q))
    return p[-1]


D = {k: pd.read_csv(os.path.join(p, "ALL_RESULTS.csv")).assign(campaign=k) for k, p in DATA.items()}
ALL = pd.concat(D.values(), ignore_index=True, sort=False)
assert len(ALL) == 413
ALL = ALL.copy()
ALL["folder"] = [os.path.join(DATA[c], b, i) for c, b, i in zip(ALL.campaign, ALL.block, ALL.case_id)]

# =========================================================================== 1. solver settings in every journal
say("=" * 100)
say("1. SOLVER SETTINGS AS TYPED INTO FLUENT (final-pass journal of every run)")
KEYS = {
    "axisymmetric": r"^/define/models/axisymmetric\? (\S+)",
    "energy": r"^/define/models/energy\? (.+)$",
    "laminar": r"^/define/models/viscous/laminar\? (\S+)",
    "p-v coupling": r"^/solve/set/p-v-coupling (\S+)",
    "pressure scheme": r"^/solve/set/discretization-scheme/pressure (\S+)",
    "momentum scheme": r"^/solve/set/discretization-scheme/mom (\S+)",
    "energy scheme": r"^/solve/set/discretization-scheme/temperature (\S+)",
}


def journal_settings(path):
    txt = open(path, errors="replace").read().splitlines()
    out = {}
    for k, pat in KEYS.items():
        m = [re.match(pat, t.strip()) for t in txt]
        m = [x.group(1).strip() for x in m if x]
        out[k] = "|".join(sorted(set(m))) if m else "MISSING"
    crit = [t.strip().split()[1:] for t in txt if t.strip().startswith("/solve/monitors/residual/convergence-criteria")]
    its = [int(t.strip().split()[1]) for t in txt if t.strip().startswith("/solve/iterate")]
    out["criteria (solve)"] = " ".join(crit[0]) if crit else "MISSING"
    out["criteria (stability)"] = " ".join(crit[1]) if len(crit) > 1 else "MISSING"
    out["iterate cap"] = its[0] if its else -1
    out["stability iterations"] = its[1] if len(its) > 1 else -1
    out["gravity lines"] = sum("gravity" in t for t in txt if t.strip().startswith("/"))
    return out


rows = []
for _, r in ALL.iterrows():
    s = journal_settings(os.path.join(last_pass(r.folder), "journal.jou"))
    s.update(source=r.campaign, block=r.block, case_id=r.case_id)
    rows.append(s)
grid_dirs = sorted(d for d in glob.glob(os.path.join(GRID, "*", "*")) if os.path.isdir(d))
for d in grid_dirs:
    s = journal_settings(os.path.join(last_pass(d), "journal.jou"))
    s.update(source="grid study 22 Sep", block=os.path.basename(os.path.dirname(d)), case_id=os.path.basename(d))
    rows.append(s)
for d in sorted(glob.glob(os.path.join(DATA["V2"], "grid_check", "*"))):
    s = journal_settings(os.path.join(last_pass(d), "journal.jou"))
    s.update(source="V2 grid_check", block="grid_check", case_id=os.path.basename(d))
    rows.append(s)
SET = pd.DataFrame(rows)
SET.to_csv(os.path.join(OUT, "a02_settings.csv"), index=False)
say(f"journals read: {len(SET)} ({SET.source.value_counts().to_dict()})")
for k in list(KEYS) + ["criteria (solve)", "criteria (stability)", "gravity lines"]:
    say(f"  {k:22s}: {SET[k].value_counts().to_dict()}")
say("  iterate cap by source:", SET.groupby("source")["iterate cap"].agg(lambda s: sorted(set(s))).to_dict())
say("  stability iterations by source:",
    SET.groupby("source")["stability iterations"].agg(lambda s: dict(pd.Series(s).value_counts())).to_dict())

# =========================================================================== 2. the grid study of 22 September
say("\n" + "=" * 100)
say("2. THE GRID STUDY (22 September, 26 runs) AND THE TWO V2 grid_check RUNS")
G = pd.read_csv(os.path.join(GRID, "GRID_RESULTS.csv"))
need = ["grid", "branch", "N_x", "N_r", "cells", "t1_inner_mm", "fluid", "Nu", "h_W_m2K", "Nu_ref_inlet", "dP_Pa",
        "iter_converged_last", "status"]
miss = [c for c in need if c not in G.columns]
assert not miss, f"GRID_RESULTS.csv lacks {miss}; columns are {list(G.columns)}"


def drift(folder, n=100):
    """Range of the monitored wall and outlet temperatures over the last n iterations of the final pass [K]."""
    m = pd.read_csv(os.path.join(last_pass(folder), "monitors.csv"))
    m.columns = [c.strip().replace("_K_or_Pa", "") for c in m.columns]   # the 22 September files carry a suffix
    t = m.tail(n + 1)
    return float(t.twall_i.max() - t.twall_i.min()), float(t.tout_nf.max() - t.tout_nf.min()), len(m)


gd = []
for _, r in G.iterrows():
    folder = os.path.join(GRID, r.grid, r.case_id)
    dw, do, n = drift(folder)
    gd.append(dict(grid=r.grid, branch=r.branch, fluid=r.fluid, N_x=int(r.N_x), N_r=int(r.N_r), cells=int(r.cells),
                   t1_mm=r.t1_inner_mm, Nu=r.Nu, h=r.h_W_m2K, Nu_ref_inlet=r.Nu_ref_inlet, dP=r.dP_Pa,
                   iter_conv=int(r.iter_converged_last), wall_drift_K=dw, out_drift_K=do,
                   dT_wall_bulk=r.dT_wall_bulk_K))
GR = pd.DataFrame(gd)
for fl in ("CuO", "water"):
    a10 = GR[(GR.fluid == fl) & (GR.grid == "A10")].iloc[0]
    GR.loc[GR.fluid == fl, "dNu_vs_A10_pct"] = 100 * (GR[GR.fluid == fl].Nu / a10.Nu - 1)
    GR.loc[GR.fluid == fl, "ddP_vs_A10_pct"] = 100 * (GR[GR.fluid == fl].dP / a10.dP - 1)
GR["wall_drift_pct_of_dT"] = 100 * GR.wall_drift_K / GR.dT_wall_bulk
GR.to_csv(os.path.join(OUT, "a02_grid_runs.csv"), index=False)
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)
say(GR[["fluid", "grid", "branch", "N_x", "N_r", "cells", "t1_mm", "Nu", "dNu_vs_A10_pct", "dP", "ddP_vs_A10_pct",
        "iter_conv", "wall_drift_K", "wall_drift_pct_of_dT"]].sort_values(["fluid", "branch", "cells"])
    .to_string(index=False, float_format=lambda x: f"{x:.6g}"))

# ratio CuO / water on the grids both fluids were solved on
say("\n--- the ratio Nu(CuO 5 %)/Nu(water) on the grids both were solved on")
piv = GR.pivot(index="grid", columns="fluid", values="Nu").dropna()
piv["ratio"] = piv.CuO / piv.water
piv["ratio_vs_A10_pts"] = 100 * (piv.ratio - piv.loc["A10", "ratio"])
say(piv.to_string(float_format=lambda x: f"{x:.6f}"))


def celik(phi1, phi2, phi3, h1, h2, h3):
    """Celik et al. (2008) procedure. 1 = fine, 3 = coarse. Returns p, extrapolated value, e_a21, e_ext21, GCI_fine."""
    r21, r32 = h2 / h1, h3 / h2
    e21, e32 = phi2 - phi1, phi3 - phi2
    if e21 == 0 or e32 == 0:
        return None
    s = math.copysign(1, e32 / e21)
    p = 2.0
    for _ in range(200):
        q = math.log((r21 ** p - s) / (r32 ** p - s))
        p_new = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
        if abs(p_new - p) < 1e-12:
            break
        p = p_new
    ext = (r21 ** p * phi1 - phi2) / (r21 ** p - 1)
    ea = abs((phi1 - phi2) / phi1)
    eext = abs((ext - phi1) / ext)
    gci = 1.25 * ea / (r21 ** p - 1)
    return dict(r21=r21, r32=r32, monotonic=(e32 / e21 > 0), p=p, extrapolated=ext, e_a21_pct=100 * ea,
                e_ext21_pct=100 * eext, GCI_fine_pct=100 * gci, fine_minus_ext_pct=100 * (phi1 / ext - 1))


say("\n--- Celik et al. (2008): three axial grids, h = L/N_x (branch A refines the axial direction only)")
gci_rows = []
TRIPLETS = {"CuO": [("A10", "A04", "A01"), ("A10", "A05", "A02"), ("A10", "A06", "A03"), ("A10", "A05", "A01")],
            "water": [("A10", "A05", "A01")]}
for fl, trips in TRIPLETS.items():
    g = GR[(GR.fluid == fl) & (GR.branch == "A")].set_index("grid")
    for (f, m, c) in trips:
        for qty in ("Nu", "Nu_ref_inlet", "dP"):
            res = celik(g.loc[f, qty], g.loc[m, qty], g.loc[c, qty], L / g.loc[f, "N_x"], L / g.loc[m, "N_x"],
                        L / g.loc[c, "N_x"])
            if res:
                res.update(fluid=fl, quantity=qty, fine=f, medium=m, coarse=c, N_fine=int(g.loc[f, "N_x"]),
                           N_medium=int(g.loc[m, "N_x"]), N_coarse=int(g.loc[c, "N_x"]), value_fine=g.loc[f, qty])
                gci_rows.append(res)
GCI = pd.DataFrame(gci_rows)[["fluid", "quantity", "fine", "medium", "coarse", "N_fine", "N_medium", "N_coarse",
                              "r21", "r32", "monotonic", "p", "value_fine", "extrapolated", "fine_minus_ext_pct",
                              "e_a21_pct", "GCI_fine_pct"]]
GCI.to_csv(os.path.join(OUT, "a02_gci.csv"), index=False)
say(GCI.to_string(index=False, float_format=lambda x: f"{x:.5g}"))

say("\n--- radial and near-wall branches: change of Nu against A10 [%], and whether the run had stopped moving")
say(GR[GR.branch.isin(["B", "Bb", "C"])][["fluid", "grid", "N_r", "t1_mm", "dNu_vs_A10_pct", "ddP_vs_A10_pct",
                                         "iter_conv", "wall_drift_K"]].sort_values(["fluid", "grid"])
    .to_string(index=False, float_format=lambda x: f"{x:.4g}"))

say("\n--- V2 grid_check: reference-study water at Re 2000")
base = D["V2"].set_index("case_id").loc["B1_alh_water_p000_asp_Re2000"]
for d in sorted(glob.glob(os.path.join(DATA["V2"], "grid_check", "*"))):
    s = json.load(open(os.path.join(d, "summary.json")))
    f = s["final"]
    dw, do, n = drift(d)
    dp = s["raw_fluent"]["P_in"] - s["raw_fluent"]["P_out"]
    say(f"  {s['mesh']['file']:22s} Nu {f['Nu']:.6f} ({100 * (f['Nu'] / base.Nu - 1):+.4f} % vs A10)  "
        f"dP {dp:.5f} Pa ({100 * (dp / base.dP_Pa - 1):+.4f} %)  wall drift {dw:.1e} K")

# =========================================================================== 3. block M (inside the 413)
say("\n" + "=" * 100)
say("3. BLOCK M: mesh B210 (1150 x 210, 241 500 cells) against A10, 'ours' conditions, Re 800")
V2i = D["V2"].set_index("case_id")
M = D["V3"][D["V3"].block == "M"].set_index("fluid")
mrows = []
tw = {}
for fl, r in M.iterrows():
    t = V2i.loc[r.v2_twin_case_id]
    tw[fl] = (r, t)
    for q in ("Nu", "Nu_ref_inlet", "Nu_lmtd", "h_W_m2K", "dP_Pa", "Q_W"):
        mrows.append(dict(fluid=fl, quantity=q, B210=r[q], A10=t[q], change_pct=100 * (r[q] / t[q] - 1)))
keyw = [k for k in tw if "water" in k][0]
keyt = [k for k in tw if "water" not in k][0]
for q in ("Nu", "Nu_ref_inlet", "Nu_lmtd", "h_W_m2K", "dP_Pa", "Q_W"):
    rb = tw[keyt][0][q] / tw[keyw][0][q]
    ra = tw[keyt][1][q] / tw[keyw][1][q]
    mrows.append(dict(fluid="ratio TiO2 0.6 % / water", quantity=q, B210=rb, A10=ra, change_pct=100 * (rb - ra)))
MB = pd.DataFrame(mrows)
MB.to_csv(os.path.join(OUT, "a02_block_M.csv"), index=False)
say(MB.to_string(index=False, float_format=lambda x: f"{x:.7g}"))
say("(for the ratio rows, 'change_pct' is the difference of the two ratios in percentage points)")
for fl in tw:
    dw, do, n = drift(os.path.join(DATA["V3"], "M", tw[fl][0].case_id))
    say(f"  {tw[fl][0].case_id}: converged at {int(tw[fl][0].iter_converged_last)}, wall drift {dw:.1e} K")

say("\n--- indicative radial estimate from the two radial steps that were iterated to rest (water, Re 800):")
say("    70 -> 140 across from the grid study, 140 -> 210 across from block M; values relative to the 140 mesh")
wB070 = GR[(GR.fluid == "water") & (GR.grid == "B070")].dNu_vs_A10_pct.iloc[0] / 100
wM = MB[(MB.fluid == "water") & (MB.quantity == "Nu")].change_pct.iloc[0] / 100
rad = celik(1 + wM, 1.0, 1 + wB070, 1 / 210, 1 / 140, 1 / 70)
say(f"    steps {100 * -wB070:+.4f} % and {100 * wM:+.4f} %; apparent order {rad['p']:.2f}; the 140 mesh is "
    f"{100 * (1 / rad['extrapolated'] - 1):+.4f} % from the extrapolated value; GCI of the 210 mesh {rad['GCI_fine_pct']:.4f} %")

# =========================================================================== 4. developed-flow friction
say("\n" + "=" * 100)
say("4. FRICTION IN THE DEVELOPED PART OF THE TUBE: f.Re from the centreline pressure gradient")


def fre_local(row, x0, x1):
    a = pd.read_csv(os.path.join(row.folder, "axial_profiles.csv"))
    s = a[(a.x_m >= x0) & (a.x_m <= x1)]
    dpdx = np.polyfit(s.x_m, s.p_centre_Pa, 1)[0]
    f = -dpdx * D_I / (0.5 * row.rho_nf * row.V_mean_m_s ** 2)
    uc = float(np.interp(0.5 * (x0 + x1), a.x_m, a.u_centre_m_s)) / row.V_mean_m_s
    return f * row.Re_check, uc


fr = []
sel = [("reference water, constant properties (V3 S1)", D["V3"][(D["V3"].block == "S1") & (D["V3"].fluid == "water")]),
       ("reference CuO 5 %, constant properties (V3 S1)", D["V3"][(D["V3"].block == "S1") & (D["V3"].particle == "CuO")]),
       ("rig water, properties follow temperature (V2 B4)", D["V2"][(D["V2"].block == "B4") & (D["V2"].fluid == "water")])]
for label, df in sel:
    for _, r in df.sort_values("Re").iterrows():
        r = ALL[(ALL.campaign == r.campaign) & (ALL.case_id == r.case_id)].iloc[0]
        rec = dict(case=label, Re=int(r.Re), fRe_whole_tube=r.fRe, L_h_m=0.05 * r.Re * D_I)
        for (x0, x1) in ((0.9, 1.1), (1.2, 1.7), (1.5, 1.75)):
            v, uc = fre_local(r, x0, x1)
            rec[f"fRe_{x0}-{x1}m"] = v
            rec[f"u_c/u_m at {0.5 * (x0 + x1):.3g} m"] = uc
        fr.append(rec)
FR = pd.DataFrame(fr)
FR.to_csv(os.path.join(OUT, "a02_fre.csv"), index=False)
say(FR.to_string(index=False, float_format=lambda x: f"{x:.5g}"))
say("(exact developed laminar values: f.Re = 64, u_c/u_m = 2; L_h = 0.05 Re D is the textbook entry length)")

# =========================================================================== 5. energy balance
say("\n" + "=" * 100)
say("5. ENERGY BALANCE OVER ALL 413 RUNS")
en = []
for _, r in ALL.iterrows():
    s = json.load(open(os.path.join(r.folder, "summary.json")))
    lc = s.get("local_checks", {})
    qi = lc.get("Q_integrated_inner_W", np.nan)
    en.append(dict(campaign=r.campaign, block=r.block, case_id=r.case_id, imbalance_tube_pct=r.energy_imbalance_pct,
                   imbalance_annulus_pct=r.energy_imbalance_hw_pct,
                   local_flux_vs_Q_pct=100 * (qi / r.Q_W - 1) if qi == qi else np.nan,
                   mdot_integration_err_pct=lc.get("mdot_nf_integration_err_pct", np.nan)))
EN = pd.DataFrame(en)
EN.to_csv(os.path.join(OUT, "a02_energy.csv"), index=False)
for c in ("imbalance_tube_pct", "imbalance_annulus_pct", "local_flux_vs_Q_pct", "mdot_integration_err_pct"):
    a = EN[c].abs()
    w = EN.loc[a.idxmax()]
    say(f"  {c:28s}: median |x| {a.median():.4f} %, 95th percentile {a.quantile(0.95):.4f} %, "
        f"largest {a.max():.4f} % ({w.campaign} {w.case_id})")
say("  largest |tube-side imbalance| by campaign:",
    EN.groupby("campaign").imbalance_tube_pct.apply(lambda s: round(s.abs().max(), 4)).to_dict())

# =========================================================================== 6. repeatability
say("\n" + "=" * 100)
say("6. REPEATABILITY: the same case solved again by a later campaign")
QTY = ["T_nf_out_K", "T_wall_i_K", "Q_W", "h_W_m2K", "Nu", "Nu_ref_inlet", "Nu_lmtd", "dP_Pa"]
PAIRS = [
    ("V3", "R_alh_CuO_p050_asp_Re800", "V2", "B0_alh_CuO_p050_asp_Re800"),
    ("V3", "R_rig_water_p000_mB_Re800", "V2", "B4_rig_water_p000_mB_Re800"),
    ("V3", "R_rig_HYB_WA_TiO2_ownphi_p006_mB_Re800", "V2", "B4_rig_HYB_WA_TiO2_p006_mB_Re800"),
    ("V4", "R_alh_CuO_p050_asp_Re800", "V2", "B0_alh_CuO_p050_asp_Re800"),
    ("V4", "R_rig_water_p000_mB_Re800", "V2", "B4_rig_water_p000_mB_Re800"),
    ("V4", "R_rig_HYB_WA_TiO2_p006_mB_Re800", "V3", "H_rig_HYB_WA_TiO2_p006_mB_Re800"),
    ("V4", "C_rig_water_p000_mB_Re2000", "V2", "B4_rig_water_p000_mB_Re2000"),
    ("V4", "D_rig_GEN_k100_mu100_p000_gen_eqQ_Re400", "V2", "B4_rig_water_p000_mB_Re400"),
    ("V4", "D_rig_GEN_k100_mu100_p000_gen_eqQ_Re800", "V2", "B4_rig_water_p000_mB_Re800"),
    ("V4", "D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1200", "V2", "B4_rig_water_p000_mB_Re1200"),
    ("V4", "D_rig_GEN_k100_mu100_p000_gen_eqQ_Re1600", "V2", "B4_rig_water_p000_mB_Re1600"),
    ("V4", "D_rig_GEN_k100_mu100_p000_gen_eqQ_Re2000", "V2", "B4_rig_water_p000_mB_Re2000"),
    ("V4", "C_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000", "V3", "E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000"),
    ("V4", "C_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000", "V3", "E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000"),
    ("V4", "C_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000", "V3", "EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000"),
]


def sigfig_agree(a, b):
    """Number of leading significant figures on which a and b agree after rounding (capped at 12)."""
    if a == b:
        return 12
    for n in range(12, 0, -1):
        if float(f"{a:.{n}g}") == float(f"{b:.{n}g}"):
            return n
    return 0


rep = []
for (c2, id2, c1, id1) in PAIRS:
    a = D[c1].set_index("case_id").loc[id1]
    b = D[c2].set_index("case_id").loc[id2]
    rel = {q: b[q] / a[q] - 1 for q in QTY}
    sf = {q: sigfig_agree(a[q], b[q]) for q in QTY}
    rep.append(dict(later=f"{c2} {id2}", earlier=f"{c1} {id1}", iter_earlier=int(a.iter_converged_last),
                    iter_later=int(b.iter_converged_last), max_rel=max(abs(v) for v in rel.values()),
                    worst_quantity=max(rel, key=lambda q: abs(rel[q])), min_sigfig=min(sf.values()),
                    dh_pct=100 * rel["h_W_m2K"], dQ_pct=100 * rel["Q_W"], dTout_K=b.T_nf_out_K - a.T_nf_out_K,
                    dTwall_K=b.T_wall_i_K - a.T_wall_i_K))
RP = pd.DataFrame(rep)
RP.to_csv(os.path.join(OUT, "a02_repeat.csv"), index=False)
say(RP.to_string(index=False, float_format=lambda x: f"{x:.3g}"))

# =========================================================================== 7. convergence and drift
say("\n" + "=" * 100)
say("7. ITERATIVE CONVERGENCE: how far the monitored temperatures still moved at the end of each run")
dr = []
for _, r in ALL.iterrows():
    dw, do, n = drift(r.folder)
    dr.append(dict(campaign=r.campaign, block=r.block, case_id=r.case_id, basefluid=r.basefluid, Re=int(r.Re),
                   iter_converged=int(r.iter_converged_last), iterations_final_pass=n, wall_drift_K=dw,
                   out_drift_K=do, dT_wall_bulk_K=r.dT_wall_bulk_K,
                   wall_drift_pct_of_dT=100 * dw / r.dT_wall_bulk_K,
                   csv_T_out_drift=r.T_out_drift_100it_K,
                   csv_T_wall_drift=r.get("T_wall_drift_100it_K", np.nan)))
DR = pd.DataFrame(dr)
DR.to_csv(os.path.join(OUT, "a02_drift.csv"), index=False)
LIM = 2e-4
say(f"outlet temperature, range over the last 100 iterations: largest {DR.out_drift_K.max():.2e} K "
    f"(gate G05 limit 0.01 K); by campaign {DR.groupby('campaign').out_drift_K.max().apply(lambda x: f'{x:.1e}').to_dict()}")
v4 = DR[DR.campaign == "V4"]
say(f"V4: my wall drift against the recorded G21 value, largest difference "
    f"{(v4.wall_drift_K - v4.csv_T_wall_drift).abs().max():.1e} K; largest wall drift {v4.wall_drift_K.max():.2e} K "
    f"({v4.loc[v4.wall_drift_K.idxmax(), 'case_id']})")
say(f"wall temperature, range over the last 100 iterations, against the V4 gate G21 ({LIM:g} K):")
for c in ("V2", "V3", "V4"):
    d = DR[DR.campaign == c]
    over = d[d.wall_drift_K > LIM]
    say(f"  {c}: {len(over)} of {len(d)} runs above the limit; median {d.wall_drift_K.median():.1e} K, "
        f"largest {d.wall_drift_K.max():.2e} K = {d.wall_drift_pct_of_dT.max():.4f} % of the wall-to-bulk difference")
    if len(over):
        say("     by block and water-property treatment:",
            over.groupby(["block", "basefluid"]).size().to_dict())
        top = over.sort_values("wall_drift_K", ascending=False).head(8)
        for _, o in top.iterrows():
            say(f"       {o.case_id:46s} converged at {o.iter_converged:5d}  drift {o.wall_drift_K:.2e} K "
                f"({o.wall_drift_pct_of_dT:.4f} % of dT)")
say("iterations at which the final pass met the residual target, by campaign (min / median / max):")
say(ALL.groupby("campaign").iter_converged_last.agg(["min", "median", "max"]).to_string())
say("largest change of the solved bulk temperature between the last two passes [K]:",
    ALL.groupby("campaign").last_shift_K.apply(lambda s: round(s.abs().max(), 3)).to_dict())
say("worst property-table error in the cells (gate G18), by campaign:",
    ALL.groupby("campaign").pwl_worst_err.max().apply(lambda x: f"{x:.1e}").to_dict())

# =========================================================================== 8. annulus-side heat balance
say("\n" + "=" * 100)
say("8. ANNULUS SIDE: heat given up by the hot water against heat to the tube plus heat through the outer wall")
an = []
for _, r in ALL.iterrows():
    f = json.load(open(os.path.join(r.folder, "summary.json")))["final"]
    qh = f.get("Q_hw_stream", np.nan)
    an.append(dict(campaign=r.campaign, case_id=r.case_id, outer_wall=r.outer_wall[:10], Q=r.Q_W, Q_pvc=r.Q_pvc_W,
                   Q_hw_stream=qh, closure_pct=100 * (abs(qh) - (r.Q_W + abs(r.Q_pvc_W))) / r.Q_W))
AN = pd.DataFrame(an)
for ow, g in AN.groupby("outer_wall"):
    say(f"  outer wall {ow}: {len(g)} runs; heat through the outer wall {g.Q_pvc.abs().min():.2f} to "
        f"{g.Q_pvc.abs().max():.2f} W; closure median {g.closure_pct.abs().median():.4f} %, "
        f"largest {g.closure_pct.abs().max():.4f} %")

# =========================================================================== 9. rows that stopped early
say("\n" + "=" * 100)
say("9. ROWS ABOVE THE WALL-DRIFT LIMIT: what is known about their error")
say("--- calibration: runs that were solved again. Wall drift of the EARLIER run (% of dT per 100 iterations)")
say("    against the change in h that the re-solve produced")
DRi = DR.set_index(["campaign", "case_id"])
cal = []
for (c2, id2, c1, id1) in PAIRS:
    d = DRi.loc[(c1, id1)]
    row = RP[RP.later == f"{c2} {id2}"].iloc[0]
    cal.append(dict(earlier=f"{c1} {id1}", drift_K=d.wall_drift_K, drift_pct_of_dT=d.wall_drift_pct_of_dT,
                    dh_on_resolve_pct=row.dh_pct,
                    ratio=abs(row.dh_pct) / d.wall_drift_pct_of_dT if d.wall_drift_pct_of_dT > 0 else np.nan))
CAL = pd.DataFrame(cal).drop_duplicates("earlier")
say(CAL.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
big = CAL[CAL.drift_K > LIM]
say(f"for the {len(big)} earlier runs above the limit, |change in h| / drift lies between "
    f"{big.ratio.min():.2f} and {big.ratio.max():.2f}")


def passes_of(camp, block, cid):
    return json.load(open(os.path.join(DATA[camp], block, cid, "summary.json")))["passes"]


BLOCK = {c: dict(zip(D[c].case_id, D[c].block)) for c in D}
say("\n--- equal-flow runs (the tube-side flow is imposed, so pass 1 and the final pass solve the same tube flow;")
say("    only the hot-water flow differs, by about 0.17 %): h of pass 1 against h of the final pass")
p1 = []
for _, r in ALL.iterrows():
    fb = r.flow_basis if isinstance(r.get("flow_basis"), str) else "fixed_Re"
    if fb == "fixed_Re" or r.passes < 2:
        continue
    pn = passes_of(r.campaign, r.block, r.case_id)
    if pn[0].get("h") is None:
        continue
    d = DRi.loc[(r.campaign, r.case_id)]
    p1.append(dict(campaign=r.campaign, block=r.block, case_id=r.case_id, basis=fb, drift_K=d.wall_drift_K,
                   pass1_iter=pn[0].get("iter_converged"), final_iter=int(r.iter_converged_last),
                   final_minus_pass1_pct=100 * (r.h_W_m2K / pn[0]["h"] - 1)))
P1 = pd.DataFrame(p1)
P1.to_csv(os.path.join(OUT, "a02_pass1_check.csv"), index=False)
quiet = P1[P1.drift_K <= LIM]
say(f"equal-flow runs: {len(P1)}; below the limit: {len(quiet)}: |final - pass 1| in h: median "
    f"{quiet.final_minus_pass1_pct.abs().median():.4f} %, 95th percentile "
    f"{quiet.final_minus_pass1_pct.abs().quantile(0.95):.4f} %, largest {quiet.final_minus_pass1_pct.abs().max():.4f} %")
say(quiet.groupby("block").final_minus_pass1_pct.agg(lambda x: f"{x.abs().max():.4f}").to_string())
loud = P1[P1.drift_K > LIM].sort_values("drift_K", ascending=False)
say(f"equal-flow runs above the limit: {len(loud)}")
say(loud[["campaign", "case_id", "drift_K", "final_iter", "pass1_iter", "final_minus_pass1_pct"]]
    .to_string(index=False, float_format=lambda x: f"{x:.4g}"))

say("\n--- fixed-Re runs with properties that follow temperature, above the limit")
fx = DR[(DR.basefluid == "variable") & (DR.wall_drift_K > LIM)].merge(
    ALL[["campaign", "case_id", "flow_basis", "dh_pct", "particle2"]], on=["campaign", "case_id"])
fx = fx[fx.flow_basis.fillna("fixed_Re") == "fixed_Re"].sort_values("wall_drift_K", ascending=False)
say(fx[["campaign", "case_id", "iter_converged", "wall_drift_K", "wall_drift_pct_of_dT", "dh_pct"]]
    .to_string(index=False, float_format=lambda x: f"{x:.4g}"))
say("\n--- the one such row the chapter needs: rig TiO2 0.3 % set B at Re 2000 (V2), against its neighbours")
v2 = D["V2"].set_index("case_id")
for re_ in (400, 800, 1200, 1600, 2000):
    a = v2.loc[f"B4_rig_TiO2_0p3_p003_mB_Re{re_}"]
    b = v2.loc[f"B4_rig_TiO2_0p6_p006_mB_Re{re_}"]
    say(f"   Re {re_:4d}: 0.3 % dh {a.dh_pct:+.4f} % (converged at {int(a.iter_converged_last)}), "
        f"0.6 % dh {b.dh_pct:+.4f} % (converged at {int(b.iter_converged_last)}), ratio {a.dh_pct / b.dh_pct:.4f}")

say("\n--- constant-property runs above the limit (no second pass to compare): drift as % of dT")
fz = DR[(DR.basefluid != "variable") & (DR.wall_drift_K > LIM)]
say(fz.groupby(["campaign", "block"]).wall_drift_pct_of_dT.agg(["count", "median", "max"])
    .to_string(float_format=lambda x: f"{x:.4f}"))

with open(os.path.join(OUT, "a02_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
