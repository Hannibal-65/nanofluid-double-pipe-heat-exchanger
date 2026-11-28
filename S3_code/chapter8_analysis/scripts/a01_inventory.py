#!/usr/bin/env python3
"""A01 data inventory for Chapter 8 (CH08 agent, 6 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a01_inventory.py

Reads (read-only):
    SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data/   (V2)
    RESULTS_TO_BRING_BACK_V3/data/                                                                          (V3)
    RESULTS_TO_BRING_BACK_V4/data/                                                                          (V4)
    RESULTS_TO_BRING_BACK_FROM_PC_V2/data/                       (the 22 September campaign: grid study + 12 runs)
Writes:
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a01_columns.csv       one row per column of ALL_RESULTS
    .../a01_families.csv      one row per case family
    .../a01_case_files.csv    one row per run: which raw files exist
    .../a01_block_tables.csv  the derived block tables shipped with each campaign
    .../a01_duplicates.csv    runs that re-solve an earlier condition
    .../a01_columns_annex.md  the column register as Markdown tables (pasted into A01 as its annex)
    .../a01_report.txt        everything printed below
"""
import csv, glob, json, os, sys
import pandas as pd

ROOT = os.getcwd()
OUT = os.path.join(ROOT, "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated")
os.makedirs(OUT, exist_ok=True)
DATA = {
    "V2": "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data",
    "V3": "RESULTS_TO_BRING_BACK_V3/data",
    "V4": "RESULTS_TO_BRING_BACK_V4/data",
}
EARLY = "RESULTS_TO_BRING_BACK_FROM_PC_V2/data"
EXPECT = {"V2": 170, "V3": 116, "V4": 127}

_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


# --------------------------------------------------------------------------- column register
# (name, group, unit, meaning).  Every column of the three ALL_RESULTS.csv files must be here: asserted below.
C = []


def reg(group, rows):
    for name, unit, meaning in rows:
        C.append((name, group, unit, meaning))


reg("1 identity and set-up", [
    ("case_id", "text", "unique name of the run; also its folder name"),
    ("status", "text", "PASS, FAIL or ERROR after all gates"),
    ("block", "text", "case family within the campaign"),
    ("block_name", "text", "the family's name in words"),
    ("set", "text", "condition set: alhulaifi (reference study), ours, rig"),
    ("fluid", "text", "fluid label"),
    ("particle", "text", "first particle"),
    ("phi", "-", "volume fraction of the first particle"),
    ("particle2", "text", "second particle (hybrid only)"),
    ("phi2", "-", "volume fraction of the second particle"),
    ("dp_nm", "nm", "particle diameter passed to the property module"),
    ("shape", "text", "shape of the first particle (spheres, bricks)"),
    ("shape2", "text", "shape of the second particle"),
    ("prop_model", "text", "property set: as_published, model_A (set A), model_B (set B), generic"),
    ("mu_model_override", "text", "V2 only: Brinkman forced on two ash rows"),
    ("mu_rule_override", "text", "V4 block T: brinkman or kd_agg3"),
    ("cp_rule_override", "text", "V3 blocks S1/S2: mass or volume"),
    ("hybrid_blend", "text", "how the two parents are mixed: total_phi or own_phi"),
    ("k_ratio", "-", "V4 block D: imposed k_nf/k_w"),
    ("mu_ratio", "-", "V4 block D: imposed mu_nf/mu_w"),
    ("rho_ratio", "-", "V4 block D: imposed rho_nf/rho_w (always 1)"),
    ("cp_ratio", "-", "V4 block D: imposed cp_nf/cp_w (always 1)"),
    ("basefluid", "text", "water properties: variable (tables), frozen, frozen_inlet"),
    ("Re", "-", "nominal tube Reynolds number; on equal-flow rows, the water point whose flow is matched"),
    ("Re_annulus", "-", "annulus Reynolds number (800 on every row)"),
    ("T_nf_in_K", "K", "tube-side inlet temperature"),
    ("T_hw_in_K", "K", "hot-water inlet temperature"),
    ("mesh", "text", "mesh file"),
    ("bore_m", "m", "outer-pipe bore (diameter)"),
    ("outer_wall", "text", "outer-wall boundary: adiabatic, or convective with h and T_inf"),
    ("flow_basis", "text", "fixed_Re, equal_volumetric or equal_mass"),
    ("mdot_override_kg_s", "kg/s", "imposed tube-side mass flow on equal-flow rows"),
    ("multiphase", "text", "V4 block P flag (empty: block P has no rows)"),
    ("stability_iters", "-", "iterations requested after convergence"),
    ("export_tier", "text", "S: field every 10th column; F: full field"),
    ("prop_status", "text", "status of the property inputs (published, PLACEHOLDER, ...)"),
    ("priority", "-", "run order priority in the campaign"),
    ("notes", "text", "free-text note written by the matrix generator"),
    ("summary_json", "text", "relative path of the run's summary.json"),
    ("v2_twin_case_id", "text", "the V2 run of the same fluid at fixed Re"),
    ("v3_twin_case_id", "text", "the V3 run this V4 row re-solves"),
    ("ref_case_id", "text", "the water run this row is compared with"),
    ("ref_source", "text", "campaign that holds the reference water run"),
    ("water_case_id", "text", "pure water at the same set, Re and base-fluid treatment"),
])
reg("2 properties and flow used in the final pass", [
    ("shape_m", "-", "Hamilton-Crosser shape factor"),
    ("psi", "-", "sphericity"),
    ("k_model", "text", "conductivity rule used"),
    ("mu_model", "text", "viscosity rule used"),
    ("cp_rule", "text", "specific-heat rule used"),
    ("rho_nf", "kg/m3", "density at the solved bulk temperature"),
    ("cp_nf", "J/kg.K", "specific heat at the solved bulk temperature"),
    ("k_nf", "W/m.K", "conductivity at the solved bulk temperature"),
    ("mu_nf", "Pa.s", "viscosity at the solved bulk temperature"),
    ("k_source", "text", "constant, or table read at the solved bulk"),
    ("mdot_nf", "kg/s", "tube-side mass flow"),
    ("mdot_hw", "kg/s", "hot-water mass flow"),
    ("V_mean_m_s", "m/s", "mean tube velocity"),
    ("Pr", "-", "Prandtl number at the solved bulk"),
    ("Gz", "-", "Re.Pr.D/L with the nominal Re (the group of the reference study's Eq. 19)"),
    ("Re_m_Pr_n", "-", "Re^0.6681.Pr^0.3"),
    ("Re_check", "-", "4.mdot/(pi.D.mu) at the final-pass properties"),
    ("Re_actual", "-", "the run's own Reynolds number (differs from Re on equal-flow rows)"),
])
reg("3 solver output", [
    ("T_nf_out_K", "K", "tube-side outlet temperature (mass-weighted)"),
    ("T_bulk_nf_K", "K", "(T_in + T_out)/2, tube side"),
    ("T_wall_i_K", "K", "area-mean inner-wall temperature"),
    ("dT_wall_bulk_K", "K", "T_wall_i - T_bulk_nf"),
    ("dT_lm_K", "K", "log-mean of the inlet and outlet wall-to-bulk differences"),
    ("T_hw_out_K", "K", "hot-water outlet temperature"),
    ("T_bulk_hw_K", "K", "(T_in + T_out)/2, annulus"),
    ("T_wall_o_K", "K", "area-mean outer surface temperature of the copper tube"),
    ("T_pvc_K", "K", "area-mean temperature of the outer pipe's inner surface"),
    ("Q_W", "W", "heat received by the tube-side fluid through the inner wall"),
    ("Q_pvc_W", "W", "heat lost through the outer wall (0 if adiabatic)"),
])
reg("4 heat-transfer coefficients (three definitions)", [
    ("h_W_m2K", "W/m2.K", "bulk-mean: Q/(A_i (T_wall - T_b)); the primary definition"),
    ("Nu", "-", "h D_i / k_nf, bulk-mean"),
    ("h_ref_inlet_W_m2K", "W/m2.K", "inlet-referenced: Q/(A_i (T_wall - T_in))"),
    ("Nu_ref_inlet", "-", "inlet-referenced Nusselt number"),
    ("h_lmtd_W_m2K", "W/m2.K", "log-mean: Q/(A_i dT_lm)"),
    ("Nu_lmtd", "-", "log-mean Nusselt number"),
])
reg("5 hydraulics and exchanger", [
    ("h_o_W_m2K", "W/m2.K", "annulus-side coefficient on the tube's outer surface"),
    ("Nu_o", "-", "annulus-side Nusselt number"),
    ("dP_Pa", "Pa", "tube-side pressure drop, inlet to outlet"),
    ("dP_HP_Pa", "Pa", "Hagen-Poiseuille pressure drop at the same flow"),
    ("dP_over_HP", "-", "dP_Pa / dP_HP_Pa"),
    ("f", "-", "Darcy friction factor over the whole tube, entrance included"),
    ("fRe", "-", "f.Re over the whole tube, entrance included (not the developed-flow value)"),
    ("pump_W", "W", "pumping power, dP times volumetric flow"),
    ("dP_hw_Pa", "Pa", "annulus pressure drop"),
    ("LMTD_K", "K", "counter-flow log-mean temperature difference of the exchanger"),
    ("U_i_W_m2K", "W/m2.K", "overall coefficient on the inner area"),
    ("effectiveness", "-", "exchanger effectiveness"),
    ("NTU", "-", "number of transfer units"),
    ("C_r", "-", "capacity-rate ratio"),
])
reg("6 quality", [
    ("hard_fail", "text", "list of failed hard gates (empty on every row)"),
    ("soft_fail", "text", "list of soft flags"),
    ("passes", "-", "number of solver passes"),
    ("last_shift_K", "K", "change of the solved bulk temperature between the last two passes"),
    ("iter_converged_last", "-", "iteration at which the last pass met the residual target"),
    ("iter_total", "-", "iterations over all passes"),
    ("wall_clock_total_s", "s", "solver time over all passes"),
    ("energy_imbalance_pct", "%", "wall heat against mdot.cp.dT, tube side"),
    ("energy_imbalance_hw_pct", "%", "the same on the annulus side"),
    ("T_out_drift_100it_K", "K", "range of the outlet temperature over the last 100 iterations (gate G05)"),
    ("T_wall_drift_100it_K", "K", "range of the inner-wall temperature over the last 100 iterations (gate G21, V4)"),
    ("G21_hard", "bool", "whether G21 is a hard gate on this row"),
    ("stability_iters_ran", "-", "stability iterations actually run"),
    ("iter_cap_ran", "-", "iteration cap in force"),
    ("mixture_reported", "text", "V4 block P field (empty)"),
    ("vof_min", "-", "V4 block P field (empty)"),
    ("vof_max", "-", "V4 block P field (empty)"),
    ("vof_max_dev_rel", "-", "V4 block P field (empty)"),
    ("slip_max_m_s", "m/s", "V4 block P field (empty)"),
    ("pwl_worst_err", "-", "worst fractional error of the property tables in the cells (gate G18)"),
    ("delta_T_exit_m", "m", "thermal boundary-layer thickness at the tube exit"),
    ("Q_axial_copper_max_W", "W", "largest heat flow along the copper wall"),
    ("field_stride", "-", "axial stride of field.csv (10 or 1)"),
    ("fluent", "text", "Fluent version string (parsed in V4 only)"),
    ("run_case_sha", "text", "hash of the run script"),
])
reg("7 comparisons written by the campaign", [
    ("Nu_hausen", "-", "Hausen correlation at the run's Re and Pr"),
    ("Nu_sieder_tate", "-", "Sieder-Tate correlation (reference study's Eq. 19)"),
    ("Nu_shah", "-", "Shah correlation"),
    ("lmtd_vs_hausen_pct", "%", "log-mean Nu against Hausen"),
    ("lmtd_vs_sieder_tate_pct", "%", "log-mean Nu against Sieder-Tate"),
    ("lmtd_vs_shah_pct", "%", "log-mean Nu against Shah"),
    ("Nu_ratio", "-", "Nu / Nu of water_case_id (same Re)"),
    ("h_ratio", "-", "h / h of water_case_id (same Re)"),
    ("dP_ratio", "-", "dP / dP of water_case_id"),
    ("pump_ratio", "-", "pumping power / that of water_case_id"),
    ("dNu_pct", "%", "100 (Nu_ratio - 1)"),
    ("dh_pct", "%", "100 (h_ratio - 1)"),
    ("ddP_pct", "%", "100 (dP_ratio - 1)"),
])
for q, u in (("h", "W/m2.K"), ("Nu", "-"), ("h_ref_inlet", "W/m2.K"), ("Nu_ref_inlet", "-"), ("h_lmtd", "W/m2.K"),
             ("Nu_lmtd", "-"), ("Q", "W"), ("dP", "Pa"), ("pump", "W"), ("T_wall", "K"), ("mdot", "kg/s")):
    reg("8 ratios to the reference water run (V3, V4)", [
        (f"ref_{q}", u, f"{q} of ref_case_id"),
        (f"ref_ratio_{q}", "-", f"the run's {q} divided by ref_{q}"),
    ])
reg("8 ratios to the reference water run (V3, V4)", [("ref_status", "text", "status of ref_case_id")])

REG = {c[0]: c for c in C}

# --------------------------------------------------------------------------- 1. load and count
say("=" * 100)
say("1. RUN COUNTS")
D = {}
for k, p in DATA.items():
    d = pd.read_csv(os.path.join(p, "ALL_RESULTS.csv"))
    d["campaign"] = k
    D[k] = d
    hours = d.wall_clock_total_s.sum() / 3600
    say(f"{k}: {len(d)} rows, {len(d.columns) - 1} columns, status {d.status.value_counts().to_dict()}, "
        f"solver time {hours:.2f} h, unique case_id {d.case_id.nunique()}")
    assert len(d) == EXPECT[k], (k, len(d))
ALL = pd.concat(D.values(), ignore_index=True, sort=False)
say(f"total: {len(ALL)} rows; solver time {ALL.wall_clock_total_s.sum() / 3600:.2f} h; "
    f"non-PASS rows {int((ALL.status != 'PASS').sum())}")
assert len(ALL) == 413
dup_ids = ALL.case_id[ALL.case_id.duplicated(keep=False)]
say(f"case_id values used in more than one campaign: {sorted(set(dup_ids))}")
for k, p in DATA.items():
    with open(os.path.join(p, "failures.csv")) as fh:           # V2's is empty; V3's and V4's hold a header only
        fl = [x for x in fh.read().splitlines() if x.strip()]
    say(f"{k} failures.csv: {max(len(fl) - 1, 0)} failed runs listed ({'header only' if fl else 'empty file'})")

# --------------------------------------------------------------------------- 2. columns
say("\n" + "=" * 100)
say("2. COLUMNS OF ALL_RESULTS.csv")
cols = {k: [c for c in d.columns if c != "campaign"] for k, d in D.items()}
union = []
for k in ("V2", "V3", "V4"):
    for c in cols[k]:
        if c not in union:
            union.append(c)
missing = [c for c in union if c not in REG]
extra = [c for c in REG if c not in union]
assert not missing, f"columns without a register entry: {missing}"
assert not extra, f"register entries that are not columns: {extra}"
say(f"union of columns: {len(union)}; V2 {len(cols['V2'])}, V3 {len(cols['V3'])}, V4 {len(cols['V4'])}")
say(f"added in V3: {[c for c in cols['V3'] if c not in cols['V2']]}")
say(f"added in V4: {[c for c in cols['V4'] if c not in cols['V3']]}")
say(f"in V2 but not later: {[c for c in cols['V2'] if c not in cols['V4']]}")
with open(os.path.join(OUT, "a01_columns.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["column", "group", "unit", "meaning", "in_V2", "in_V3", "in_V4", "non_empty_rows_of_413"])
    for name, group, unit, meaning in C:
        w.writerow([name, group, unit, meaning] + [int(name in cols[k]) for k in ("V2", "V3", "V4")]
                   + [int(ALL[name].notna().sum())])
# the same register as a Markdown annex for A01_data_inventory.md
with open(os.path.join(OUT, "a01_columns_annex.md"), "w") as fh:
    last = None
    for name, group, unit, meaning in C:
        if group != last:
            fh.write(f"\n**Group {group}**\n\n| Column | Unit | Meaning | V2 | V3 | V4 |\n|---|---|---|---|---|---|\n")
            last = group
        marks = " | ".join("yes" if name in cols[k] else "" for k in ("V2", "V3", "V4"))
        fh.write(f"| `{name}` | {unit} | {meaning} | {marks} |\n")
grp = {}
for name, group, unit, meaning in C:
    grp.setdefault(group, []).append(name)
for g in sorted(grp):
    say(f"  {g}: {len(grp[g])} columns")
empty = [c for c in union if ALL[c].notna().sum() == 0]
say(f"columns empty on all 413 rows: {empty}")

# --------------------------------------------------------------------------- 3. case families
say("\n" + "=" * 100)
say("3. CASE FAMILIES")


def uniq(s, nd=None):
    v = sorted(set(x for x in s.dropna()))
    return v


fam_rows = []
for k, d in D.items():
    fb = d["flow_basis"] if "flow_basis" in d.columns else pd.Series(["fixed_Re"] * len(d), index=d.index)
    d = d.assign(_fb=fb.fillna("fixed_Re"))
    for (blk, name, st, pm, fbv), g in d.groupby(["block", "block_name", "set", "prop_model", "_fb"], dropna=False):
        phi_tot = (g.phi.fillna(0) + g.phi2.fillna(0)) * 100
        fam_rows.append({
            "campaign": k, "block": blk, "block_name": name, "set": st, "prop_model": pm, "flow_basis": fbv,
            "runs": len(g), "fluids": ";".join(uniq(g.fluid)),
            "total_phi_pct": ";".join(f"{x:g}" for x in sorted(set(phi_tot.round(4)))),
            "Re_nominal": ";".join(str(int(x)) for x in uniq(g.Re)),
            "mesh": ";".join(uniq(g.mesh)), "bore_m": ";".join(f"{x:g}" for x in uniq(g.bore_m)),
            "T_hw_in_K": ";".join(f"{x:g}" for x in uniq(g.T_hw_in_K)),
            "outer_wall": ";".join(uniq(g.outer_wall)), "basefluid": ";".join(uniq(g.basefluid)),
            "prop_status": ";".join(uniq(g.prop_status)), "passes": ";".join(str(int(x)) for x in uniq(g.passes)),
            "hours": round(g.wall_clock_total_s.sum() / 3600, 2),
        })
FAM = pd.DataFrame(fam_rows)
FAM.to_csv(os.path.join(OUT, "a01_families.csv"), index=False)
for k in ("V2", "V3", "V4"):
    say(f"--- {k}")
    b = D[k].groupby(["block", "block_name"]).agg(runs=("case_id", "size"),
                                                  hours=("wall_clock_total_s", lambda s: round(s.sum() / 3600, 2)))
    say(b.to_string())
say("\nfamilies (campaign, block, set, property set, basis): see a01_families.csv;", len(FAM), "rows")
say(FAM[["campaign", "block", "set", "prop_model", "flow_basis", "runs", "total_phi_pct", "Re_nominal"]].to_string())

say("\n--- condition sets")
for st, g in ALL.groupby("set"):
    say(f"{st}: {len(g)} runs; bore {uniq(g.bore_m)}; T_hw_in {uniq(g.T_hw_in_K)}; outer wall {uniq(g.outer_wall)}; "
        f"water properties {g.basefluid.value_counts().to_dict()}; mesh {g.mesh.value_counts().to_dict()}")
say("\n--- property sets")
say(ALL.groupby(["campaign", "prop_model"]).size().unstack(fill_value=0).to_string())
say(ALL.prop_model.value_counts().to_string())
say("\n--- flow basis (V2 rows are all fixed Re)")
fbs = ALL.flow_basis.fillna("fixed_Re")
say(pd.crosstab(ALL.campaign, fbs).to_string())
say("\n--- property-input status")
say(pd.crosstab(ALL.campaign, ALL.prop_status).to_string())
say("\n--- fluids by family of particle")


def kind(r):
    if r.prop_model == "generic":
        return "generic (design map)"
    if isinstance(r.particle2, str):
        return "hybrid"
    if not isinstance(r.particle, str):
        return "water"
    return r.particle


ALL = ALL.copy()
ALL["kind"] = ALL.apply(kind, axis=1)
say(pd.crosstab(ALL.kind, ALL.campaign, margins=True).to_string())

# --------------------------------------------------------------------------- 4. the three replaced rows
say("\n" + "=" * 100)
say("4. THE THREE V3 ROWS REPLACED BY THEIR V4 BLOCK-C RE-SOLVE")
UNDER = ("E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000", "E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000",
         "EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000")
V3i = D["V3"].set_index("case_id")
V4i = D["V4"].set_index("case_id")
V4C = pd.read_csv(os.path.join(DATA["V4"], "V4_C_CLEANUP.csv")).set_index("case_id")
for cid in UNDER:
    new = "C_" + cid.split("_", 1)[1]
    a, b = V3i.loc[cid], V4i.loc[new]
    same_flow = abs(a.mdot_override_kg_s / b.mdot_override_kg_s - 1)
    dh3 = 100 * (a.ref_ratio_h - 1)
    dh4 = 100 * (b.h_W_m2K / a.ref_h - 1)
    dq3 = 100 * (a.ref_ratio_Q - 1)
    dq4 = 100 * (b.Q_W / a.ref_Q - 1)
    say(f"{cid}\n   -> {new}; reference water {a.ref_case_id} ({a.ref_source}); imposed flow differs by {same_flow:.1e}")
    say(f"   V3 as shipped: converged at iteration {int(a.iter_converged_last)}, dh {dh3:+.4f} %, dQ {dq3:+.4f} %")
    say(f"   V4 block C   : converged at iteration {int(b.iter_converged_last)}, stability {int(b.stability_iters_ran)}, "
        f"wall drift {b.T_wall_drift_100it_K:.1e} K, dh {dh4:+.4f} %, dQ {dq4:+.4f} %  "
        f"(V4_C_CLEANUP.csv: dh {V4C.loc[new, 'dh_pct_vs_V2']:+.4f} %)")
    assert abs(dh4 - V4C.loc[new, "dh_pct_vs_V2"]) < 1e-8
say("fourth block-C row:", [c for c in V4i.index if c.startswith("C_") and "water" in c])

# --------------------------------------------------------------------------- 5. re-solves and duplicates
say("\n" + "=" * 100)
say("5. RUNS THAT RE-SOLVE AN EARLIER CONDITION")


# Two runs are the same condition if they share the mesh, the hot inlet and the outer wall, and their tube-side flow
# and four final-pass properties agree to 5 parts in 100 000 (re-solves move the solved bulk, and so the properties,
# by a few parts in a million).
TOL = 5e-5
recs = [(r.campaign, r.block, r.case_id, (r.mesh, r.T_hw_in_K, r.outer_wall),
         (r.mdot_nf, r.rho_nf, r.cp_nf, r.k_nf, r.mu_nf)) for _, r in ALL.iterrows()]
parent = list(range(len(recs)))


def find(a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a


for a in range(len(recs)):
    for b in range(a + 1, len(recs)):
        if recs[a][3] == recs[b][3] and all(abs(x / y - 1) < TOL for x, y in zip(recs[a][4], recs[b][4])):
            parent[find(b)] = find(a)
clusters = {}
for a in range(len(recs)):
    clusters.setdefault(find(a), []).append(recs[a][:3])
groups = [v for v in clusters.values() if len(v) > 1]
say(f"distinct solved conditions (same mesh, hot inlet and outer wall; flow and four properties within {TOL:g}): "
    f"{len(clusters)}")
say(f"conditions solved more than once: {len(groups)}, covering {sum(len(g) for g in groups)} runs")
with open(os.path.join(OUT, "a01_duplicates.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["group", "campaign", "block", "case_id", "h_W_m2K", "h_vs_first_pct"])
    for n, g in enumerate(sorted(groups), 1):
        hs = [float(D[c[0]].set_index("case_id").loc[c[2], "h_W_m2K"]) for c in g]
        for c, h in zip(g, hs):
            w.writerow([n] + list(c) + [repr(h), f"{100 * (h / hs[0] - 1):+.5f}"])
        say("  " + "  ==  ".join(f"{c[0]}:{c[2]} ({100 * (h / hs[0] - 1):+.4f} %)" for c, h in zip(g, hs)))

# --------------------------------------------------------------------------- 6. per-run raw files
say("\n" + "=" * 100)
say("6. RAW FILES PER RUN")
FILES = ["summary.json", "report.txt", "axial_profiles.csv", "radial_profiles.csv", "field.csv", "axis_export.txt",
         "wall_profile.txt"]
PASSF = ["journal.jou", "transcript.trn", "residuals.csv", "monitors.csv"]
rows = []
gate_tab = {}
for i, r in ALL.iterrows():
    folder = os.path.join(DATA[r.campaign], r.block, r.case_id)
    rec = {"campaign": r.campaign, "block": r.block, "case_id": r.case_id, "folder_exists": int(os.path.isdir(folder))}
    for f in FILES:
        p = os.path.join(folder, f)
        rec[f] = int(os.path.isfile(p))
    pd_ = sorted(q for q in glob.glob(os.path.join(folder, "pass*")) if os.path.isdir(q))
    rec["other_pass_files"] = ";".join(sorted(os.path.basename(q) for q in glob.glob(os.path.join(folder, "pass*"))
                                              if not os.path.isdir(q)))
    rec["pass_folders"] = len(pd_)
    rec["pass_files_complete"] = int(all(os.path.isfile(os.path.join(q, f)) for q in pd_ for f in PASSF))
    fp = os.path.join(folder, "field.csv")
    rec["field_MB"] = round(os.path.getsize(fp) / 1e6, 2) if os.path.isfile(fp) else 0
    rec["export_tier"] = r.export_tier
    sj = os.path.join(folder, "summary.json")
    if os.path.isfile(sj):
        s = json.load(open(sj))
        g = s.get("gates", [])
        rec["gates"] = len(g)
        rec["gates_na"] = sum(1 for x in g if x.get("na"))
        rec["gates_failed"] = sum(1 for x in g if not x.get("pass") and not x.get("na"))
        rec["hard_fail_n"] = len(s.get("hard_fail", []))
        rec["soft_fail_n"] = len(s.get("soft_fail", []))
        for x in g:                                   # key by gate id: some names carry a run's own value
            t = gate_tab.setdefault(x["id"], {"V2": [0, 0, 0], "V3": [0, 0, 0], "V4": [0, 0, 0], "name": x["name"],
                                              "hard": set()})
            j = 2 if x.get("na") else (0 if x.get("pass") else 1)
            t[r.campaign][j] += 1
            t["hard"].add(bool(x.get("hard")))
            if len(x["name"]) < len(t["name"]) and "(" not in x["name"]:
                t["name"] = x["name"]
    rec["passes_column"] = int(r.passes)
    rec["journals"] = sum(os.path.isfile(os.path.join(q, "journal.jou")) for q in pd_)
    rows.append(rec)
CF = pd.DataFrame(rows)
CF.to_csv(os.path.join(OUT, "a01_case_files.csv"), index=False)
say(f"run folders found: {int(CF.folder_exists.sum())} of {len(CF)}")
for f in FILES:
    say(f"  {f:22s} present in {int(CF[f].sum())} of {len(CF)}")
say(f"  pass folders: {CF.pass_folders.value_counts().sort_index().to_dict()} (runs by number of passes); "
    f"all four pass files present in {int(CF.pass_files_complete.sum())} runs; "
    f"total pass folders {int(CF.pass_folders.sum())}")
say(f"  journal.jou files in pass folders: {int(CF.journals.sum())}")
odd = CF[(CF.pass_folders != CF.passes_column) | (CF.pass_files_complete == 0)]
say(f"  runs whose pass folders differ from the passes column, or with a pass file missing: {len(odd)}")
for _, o in odd.iterrows():
    folder = os.path.join(DATA[o.campaign], o.block, o.case_id)
    detail = {os.path.basename(q): sorted(os.listdir(q)) for q in sorted(glob.glob(os.path.join(folder, "pass*")))
              if os.path.isdir(q)}
    say(f"    {o.campaign} {o.case_id}: passes column {o.passes_column}, folders {o.pass_folders}: {detail}")
loose = CF[CF.other_pass_files != ""]
say(f"  runs that also keep a loose pass file beside the pass folders: {len(loose)}")
for _, o in loose.iterrows():
    say(f"    {o.campaign} {o.case_id}: {o.other_pass_files}")
say("  field.csv size by export tier [MB]:")
say(CF.groupby(["campaign", "export_tier"]).field_MB.agg(["count", "min", "max"]).to_string())
say("\n--- full-field (tier F) runs, for the field figures")
say(ALL[ALL.export_tier == "F"][["campaign", "block", "case_id"]].to_string(index=False))
say("\n--- gates recorded in summary.json: pass / fail / not applicable, by campaign")
for gid in sorted(gate_tab):
    t = gate_tab[gid]
    hard = "/".join("hard" if h else "soft" for h in sorted(t["hard"], reverse=True))
    say(f"  {gid} {t['name'][:58]:58s} {hard:9s} "
        + "  ".join(f"{k} {t[k][0]}/{t[k][1]}/{t[k][2]}" for k in ("V2", "V3", "V4")))
say(f"gates per run: {CF.groupby('campaign').gates.agg(['min', 'max']).to_dict()}")
say(f"runs with a failed gate that is not marked n/a: {int((CF.gates_failed > 0).sum())}; "
    f"hard-fail lists non-empty: {int((CF.hard_fail_n > 0).sum())}; soft-flag lists non-empty: {int((CF.soft_fail_n > 0).sum())}")
if (CF.gates_failed > 0).any() or (CF.soft_fail_n > 0).any():
    bad = CF[(CF.gates_failed > 0) | (CF.soft_fail_n > 0)]
    say(bad[["campaign", "block", "case_id", "gates_failed", "soft_fail_n"]].to_string(index=False))

# --------------------------------------------------------------------------- 7. block tables
say("\n" + "=" * 100)
say("7. DERIVED TABLES SHIPPED WITH EACH CAMPAIGN")
bt = []
for k, p in DATA.items():
    for f in sorted(glob.glob(os.path.join(p, "*.csv"))):
        try:
            t = pd.read_csv(f)
            bt.append({"campaign": k, "file": os.path.basename(f), "rows": len(t), "columns": len(t.columns),
                       "column_names": " ".join(t.columns)})
        except Exception as e:  # an empty file
            bt.append({"campaign": k, "file": os.path.basename(f), "rows": 0, "columns": 0, "column_names": str(e)})
BT = pd.DataFrame(bt)
BT.to_csv(os.path.join(OUT, "a01_block_tables.csv"), index=False)
say(BT[["campaign", "file", "rows", "columns"]].to_string(index=False))

# --------------------------------------------------------------------------- 8. data outside the 413
say("\n" + "=" * 100)
say("8. SOLVED RUNS THAT ARE NOT AMONG THE 413")
g = pd.read_csv(os.path.join(EARLY, "grid_study", "GRID_RESULTS.csv"))
say(f"22 September campaign, grid study: {len(g)} rows, {len(g.columns)} columns; columns: {list(g.columns)}")
cc = [c for c in ("fluid", "branch", "grid", "status") if c in g.columns]
for c in cc:
    say(f"   {c}: {g[c].value_counts().to_dict()}")
e = pd.read_csv(os.path.join(EARLY, "ALL_RESULTS.csv"))
say(f"22 September campaign, production: {len(e)} rows ({e.set.value_counts().to_dict()}), mesh {e.mesh.unique().tolist()}")
gc = sorted(os.listdir(os.path.join(DATA["V2"], "grid_check")))
say(f"V2 grid_check (not in V2's ALL_RESULTS.csv): {gc}")
for c in gc:
    s = json.load(open(os.path.join(DATA["V2"], "grid_check", c, "summary.json")))
    fin = s["final"]
    say(f"   {c}: status {s['status']}, mesh {s['mesh']['file']}, Nu {fin['Nu']:.6f}, h {fin['h']:.4f}")
base = D["V2"].set_index("case_id").loc["B1_alh_water_p000_asp_Re2000"]
say(f"   its A10 twin B1_alh_water_p000_asp_Re2000: Nu {base.Nu:.6f}, h {base.h_W_m2K:.4f}")
say("V4 block P (mixture-model check): rows in ALL_RESULTS", int((D['V4'].block == 'P').sum()),
    "; V4_P_TWO_PHASE.csv rows", len(pd.read_csv(os.path.join(DATA['V4'], 'V4_P_TWO_PHASE.csv'))))

with open(os.path.join(OUT, "a01_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
