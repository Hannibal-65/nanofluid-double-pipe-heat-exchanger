#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_campaign_matrix_v4.py  --  regenerates campaign/campaign_matrix.csv for campaign V4

One row = one Fluent case, and everything the runner needs is on the row.  The CSV is
never edited by hand: edit this file and re-run it.  (V3 lesson F-246: a generator that
writes a shared file carries its campaign in its name.)

Run:  python make_campaign_matrix_v4.py            (writes campaign_matrix.csv beside itself)
      python make_campaign_matrix_v4.py --summary  (counts, and the time projection)

Conventions follow V2/V3 (reference/v3_scripts/make_campaign_matrix_v3.py):
case_id = <block>_<set3>_<fluid>_p<phi x 1000>_<model>_<flow>, prop_status, priority,
export_tier, flow_basis.  A fixed-flow row ends _eqQ_Re<Re>: <Re> labels the V2 WATER case
whose flow it reuses, never the row's own Reynolds number (that is Re_actual, an output).
A variant of a fluid goes in the fluid label, as V3's R2 did: TiO2_brk / TiO2_kd3 (the two
viscosity rules), GEN_k120_mu150 (the generic fluid), TiO2_mix (the mixture model).

New columns in V4 (campaign_matrix_README.md): mu_rule_override, k_ratio, mu_ratio,
rho_ratio, cp_ratio, multiphase, stability_iters, v3_twin_case_id.  ref_source is now
V2 | V3 | V4 (V4 = a row of this campaign).

The seed bulk temperature comes from the verified epsilon-NTU seeder in
04_PROPERTY_CALCULATOR_CORRECTED.py, exactly as in V2 and V3.  It is a pass-1 seed only.
The generator cross-checks every twin, every reference and every water flow against the
V2 and V3 files in ../reference/, and aborts if one disagrees.

Standard library only.
"""
import argparse
import csv
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
OUT = os.path.join(HERE, "campaign_matrix.csv")
SCRIPTS = os.path.join(PKG, "scripts")
REF = os.path.join(PKG, "reference")
V2_RESULTS = os.path.join(REF, "V2_ALL_RESULTS.csv")
V3_RESULTS = os.path.join(REF, "V3_ALL_RESULTS.csv")
V3_MATRIX = os.path.join(REF, "V3_campaign_matrix.csv")
V2_MATRIX = os.path.join(REF, "V2_campaign_matrix.csv")

_spec = importlib.util.spec_from_file_location(
    "v2calc", os.path.join(SCRIPTS, "04_PROPERTY_CALCULATOR_CORRECTED.py"))
V2 = importlib.util.module_from_spec(_spec)
_a, sys.argv = sys.argv, ["x"]
_spec.loader.exec_module(V2)
sys.argv = _a
_spec5 = importlib.util.spec_from_file_location(
    "pm5", os.path.join(SCRIPTS, "07_PROPERTY_MODELS_V5.py"))      # for rho_nf at 295.15 K
_a, sys.argv = sys.argv, ["x"]
PM = importlib.util.module_from_spec(_spec5)
_spec5.loader.exec_module(PM)
sys.argv = _a

# ---------------------------------------------------------------- geometry sets (V2, unchanged)
#  set        mesh               bore m   T_hw_in K   outer wall
SETS = {
    "alhulaifi": ("A10_alhulaifi.msh", 0.080, 335.15, "adiabatic"),
    "ours":      ("A10_rig.msh",       0.078, 335.15, "adiabatic"),
    "rig":       ("A10_rig.msh",       0.078, 328.15, "convective_h1.2575_Tinf298.15"),
}
T_NF_IN = 295.15
RE_ANN = 800
ALL_RE = (400, 800, 1200, 1600, 2000)
STAB_DEFAULT, STAB_C = PM.STAB_DEFAULT, PM.STAB_C      # 300 / 3000 (00_PROTOCOL.md s8)

# ---------------------------------------------------------------- water's SOLVED mass flows (V2)
# Final-pass mdot_nf of V2 B4_rig_water_p000_mB_Re<Re>, copied from the V2 summary.json files
# (full precision).  400 / 1200 / 2000 are V3's own constants; 800 and 1600 are new in V4.
# Each rounds to the 9-decimal string V2 typed into Fluent.  Cross-checked below against
# reference/V2_ALL_RESULTS.csv (column mdot_nf, 12 digits) every time this script runs.
WATER_MDOT = {
    400:  ("B4_rig_water_p000_mB_Re400",  0.0036504662491122254),   # journal 0.003650466
    800:  ("B4_rig_water_p000_mB_Re800",  0.007758417325446373),    # journal 0.007758417
    1200: ("B4_rig_water_p000_mB_Re1200", 0.01191257480860949),     # journal 0.011912575
    1600: ("B4_rig_water_p000_mB_Re1600", 0.016082915461627125),    # journal 0.016082915
    2000: ("B4_rig_water_p000_mB_Re2000", 0.02026126354165702),     # journal 0.020261264
}
RHO_W_IN = PM.rho_w(T_NF_IN)          # 999.6411825 kg/m3, eq. 5 at 295.15 K = Table 2


def seed_bulk(Re, T_hw_in, D_pvc, phi, particles, dps):
    """The V2/V3 generators' seeder, verbatim in behaviour.  Returns T_bulk seed in K."""
    try:
        r = V2.estimate_bulk(Re, T_NF_IN, T_hw_in, D_pvc, phi,
                             particles or None, dps or None)
        for key in ("T_b_nf_K", "T_bulk_nf_K", "T_b_c_K"):
            if key in r:
                return float(r[key])
        for key in ("T_b_nf_C", "T_bulk_nf_C", "T_b_c_C"):
            if key in r:
                return float(r[key]) + 273.15
    except Exception:                                              # noqa: BLE001
        pass
    tab = {335.15: {400: 302.988, 800: 299.444, 1200: 298.149, 1600: 297.469, 2000: 297.047},
           328.15: {400: 301.505, 800: 298.687, 1200: 297.632, 1600: 297.075, 2000: 296.728}}
    return tab.get(T_hw_in, tab[335.15]).get(Re, 299.0)


ROWS = []
TAG = {"as_published": "asp", "model_A": "mA", "model_B": "mB", "generic": "gen"}


def add(block, block_name, sset, fluid, particle, phi, prop_model, Re, *, shape="spheres",
        dp=40.0, particle2="", phi2=0.0, basefluid="variable", mu_override="", tier="S",
        status="", priority=2, notes="", hybrid_blend="", shape2="", cp_rule_override="",
        mdot_override=None, flow_basis="fixed_Re", mesh=None, v2_twin="", ref="", ref_source="",
        mu_rule="", generic=None, multiphase="", stability=STAB_DEFAULT, v3_twin="",
        seed=None):
    mesh0, bore, T_hw, outer = SETS[sset]
    parts = [p for p in (particle, particle2) if p and p != PM.GENERIC]
    dps = [dp] + ([40.0] if particle2 else [])
    Tb = seed if seed is not None else seed_bulk(Re, T_hw, bore, phi + phi2, parts,
                                                  dps if parts else [])
    phis = ("p%03d" % round(phi * 1000 + phi2 * 1000)) if (phi + phi2) > 0 else "p000"
    re_tag = {"fixed_Re": "Re%d", "equal_volumetric": "eqQ_Re%d", "equal_mass": "eqM_Re%d"}[flow_basis] % Re
    assert (mdot_override is None) == (flow_basis == "fixed_Re"), (block, fluid, Re)
    cid = "%s_%s_%s_%s_%s_%s" % (block, sset[:3], fluid, phis, TAG[prop_model], re_tag)
    g = generic or {}
    ROWS.append(dict(
        case_id=cid, block=block, block_name=block_name, set=sset, fluid=fluid,
        particle=particle, phi="%.6g" % phi, particle2=particle2, phi2="%.6g" % phi2,
        dp_nm="%.6g" % dp, shape=shape, prop_model=prop_model,
        mu_model_override=mu_override, basefluid=basefluid,
        Re_inner=Re, Re_annulus=RE_ANN, T_nf_in_K="%.2f" % T_NF_IN,
        T_hw_in_K="%.2f" % T_hw,
        T_bulk_seed_K=(Tb if isinstance(Tb, str) else "%.4f" % Tb), mesh=mesh or mesh0,
        bore_m="%.4f" % bore, outer_wall=outer, export_tier=tier, prop_status=status,
        priority=priority, hybrid_blend=hybrid_blend, shape2=shape2,
        cp_rule_override=cp_rule_override,
        mdot_override_kg_s=(mdot_override if isinstance(mdot_override, str)
                            else ("%r" % mdot_override) if mdot_override is not None else ""),
        flow_basis=flow_basis,
        v2_twin_case_id=v2_twin, ref_case_id=ref, ref_source=ref_source,
        mu_rule_override=mu_rule,
        k_ratio=("%.6g" % g["k_ratio"]) if g else "", mu_ratio=("%.6g" % g["mu_ratio"]) if g else "",
        rho_ratio=("%.6g" % g["rho_ratio"]) if g else "", cp_ratio=("%.6g" % g["cp_ratio"]) if g else "",
        multiphase=multiphase, stability_iters=stability, v3_twin_case_id=v3_twin,
        notes=notes))
    return ROWS[-1]


def load(path):
    if not os.path.exists(path):
        sys.exit("FATAL: %s not found -- the matrix is built from it" % path)
    with open(path, newline="", encoding="utf-8") as fh:
        return {r["case_id"]: r for r in csv.DictReader(fh)}


V2R, V3R, V3M = load(V2_RESULTS), load(V3_RESULTS), load(V3_MATRIX)
V2M = load(V2_MATRIX)

# ============================================================================
# BLOCK R  --  REGRESSION.  3 cases.  Priority 0.  HARD STOP if any fails.
# Each must match its twin to 0.1 % in h, Nu, Q and dP (00_PROTOCOL.md s5).
# ============================================================================
add("R", "regression", "alhulaifi", "CuO", "CuO", 0.05, "as_published", 800,
    basefluid="frozen", tier="F", status="REPRODUCTION-ONLY", priority=0,
    v2_twin="B0_alh_CuO_p050_asp_Re800", ref="B0_alh_CuO_p050_asp_Re800", ref_source="V2",
    notes="R0 REGRESSION: the V2 regression case (V3 R0 reproduced it exactly). Frozen, two "
          "passes. Must match V2 to 0.1 percent in h, Nu, Q, dP. HARD STOP on failure.")
add("R", "regression", "rig", "water", "", 0.0, "model_B", 800,
    tier="F", status="published", priority=0,
    v2_twin="B4_rig_water_p000_mB_Re800", ref="B4_rig_water_p000_mB_Re800", ref_source="V2",
    notes="R1 REGRESSION: variable properties + convective outer wall, through the V4 code. Must "
          "match V2 to 0.1 percent in h, Nu, Q, dP. HARD STOP on failure.")
HYB = ("HYB_WA_TiO2", "PALM_ASH", 0.003, "bricks", 12500.0, "TiO2", 0.003)
fl, pk, ph, shp, dp, pk2, ph2 = HYB
add("R", "regression", "rig", fl, pk, ph, "model_B", 800, shape=shp, dp=dp,
    particle2=pk2, phi2=ph2, tier="F", status="PLACEHOLDER", priority=0,
    hybrid_blend="total_phi", shape2="spheres",
    v2_twin="B4_rig_HYB_WA_TiO2_p006_mB_Re800", v3_twin="H_rig_HYB_WA_TiO2_p006_mB_Re800",
    ref="H_rig_HYB_WA_TiO2_p006_mB_Re800", ref_source="V3",
    notes="R2 REGRESSION: V3's total-phi hybrid (block H), through the V4 code. Must match V3 to "
          "0.1 percent in h, Nu, Q, dP. HARD STOP on failure.")

# ============================================================================
# BLOCK C  --  CLEAN-UP of F-285.  4 cases.  Priority 1.  stability_iters 3000, G21 HARD.
# The three V3 hybrid rows that stopped early at the Re-2000 water flow, and the V2 water
# reference at that flow (which stopped early in its pass 2 as well: F-321).
# ============================================================================
C_WATER = "C_rig_water_p000_mB_Re2000"
for v3id in ("E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000", "E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000",
             "EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000"):
    t = V3M[v3id]
    add("C", "cleanup_stopping_rule", t["set"], t["fluid"], t["particle"], float(t["phi"]),
        t["prop_model"], int(t["Re_inner"]), shape=t["shape"], dp=float(t["dp_nm"]),
        particle2=t["particle2"], phi2=float(t["phi2"]), status=t["prop_status"], priority=1,
        hybrid_blend=t["hybrid_blend"], shape2=t["shape2"],
        mdot_override=t["mdot_override_kg_s"], flow_basis=t["flow_basis"],
        seed=t["T_bulk_seed_K"], stability=STAB_C,
        v2_twin=t["v2_twin_case_id"], v3_twin=v3id, ref=C_WATER, ref_source="V4",
        notes="C CLEAN-UP of F-285: V3 %s re-solved with the V4 stopping rule (stability 3000, "
              "G21 hard). Same inputs as V3 (flow string copied). Compare with C water, with V2 "
              "water, with V3's value and with V3's pass-1 value." % v3id)
add("C", "cleanup_stopping_rule", "rig", "water", "", 0.0, "model_B", 2000,
    status="published", priority=1, stability=STAB_C,
    v2_twin="B4_rig_water_p000_mB_Re2000", ref="B4_rig_water_p000_mB_Re2000", ref_source="V2",
    notes="C CLEAN-UP: the water reference at the Re-2000 flow, re-solved with the V4 stopping "
          "rule. V2's pass 2 stopped at 1055 iterations with the wall still drifting (F-321). "
          "Denominator of the three C hybrids.")

# ============================================================================
# BLOCK T  --  TiO2 LOADING SWEEP.  50 cases.  Priority 1.  EQUAL VOLUMETRIC FLOW.
#   set rig, TiO2 40 nm spheres, set B (k Hamilton-Crosser m=3 = Maxwell; cp mass-weighted;
#   rho mixture), phi {1, 2, 5, 10, 15 %} x mu rule {brinkman, kd_agg3} x 5 water flows.
#   mdot_nf = rho_nf(295.15 K) / rho_w(295.15 K) x mdot_w  (the E-block rule, D-157/D-195).
# ============================================================================
T_PHI = (0.01, 0.02, 0.05, 0.10, 0.15)
T_RULES = (("brinkman", "brk", "dispersed: Brinkman (1 - phi)^-2.5"),
           ("kd_agg3", "kd3", "aggregated: Krieger-Dougherty, phi_a = 3 phi, [eta] 2.5, phi_m 0.605"))


def rho_in(row_like):
    """rho_nf at the nanofluid INLET, 295.15 K, from the row's own property model."""
    return PM._row_props(dict(row_like, basefluid="frozen_inlet", T_nf_in_K="%.2f" % T_NF_IN),
                         0.0)["rho"]


for phi in T_PHI:
    for rule, rtag, rdesc in T_RULES:
        for Re in ALL_RE:
            wcase, mdot_w = WATER_MDOT[Re]
            rl = dict(prop_model="model_B", particle="TiO2", phi="%.6g" % phi, dp_nm="40",
                      shape="spheres", mu_model_override="", particle2="", phi2="0",
                      mu_rule_override=rule)
            rho_nf = rho_in(rl)
            md = (rho_nf / RHO_W_IN) * mdot_w
            add("T", "tio2_loading", "rig", "TiO2_" + rtag, "TiO2", phi, "model_B", Re,
                status="SENSITIVITY", priority=1, mu_rule=rule,
                mdot_override=md, flow_basis="equal_volumetric",
                tier=("F" if (Re == 1200 and ((phi == 0.02 and rule == "brinkman")
                                              or (phi == 0.15 and rule == "kd_agg3"))) else "S"),
                ref=wcase, ref_source="V2",
                notes="TiO2 %.0f %% set B, mu %s. EQUAL VOLUMETRIC FLOW with %s: rho_nf(295.15 K) "
                      "%.6f / rho_w %.6f x mdot_w %.12g kg/s (%.4f L/min at 22 C). SENSITIVITY: "
                      "placeholder TiO2 properties; the mu rule is an assumption."
                      % (100 * phi, rdesc, wcase, rho_nf, RHO_W_IN, mdot_w,
                         mdot_w / RHO_W_IN * 60000.0))

# ============================================================================
# BLOCK D  --  DESIGN MAP.  70 cases.  A GENERIC fluid: constant ratios to water at every knot.
#   k_r {1.00, 1.10, 1.20, 1.40} x mu_r {1.0, 1.5, 3.0}, plus mu_r 6.0 for k_r {1.20, 1.40}
#   (coordinator, 30 Sep: so that the break-even of both is bracketed, not extrapolated),
#   rho_r = cp_r = 1, set rig, equal volumetric flow (= equal mass flow, since rho_r = 1).
#   The k_r = mu_r = 1 rows ARE water: they must reproduce V2 water to 0.1 % (a built-in
#   check), so they run first (priority 1).  The published second cut is the mu_r = 1.5 rows
#   (priority 3) together with the mu_r = 6.0 rows (priority 2, excluded by name: mu600),
#   00_PROTOCOL.md s7.
# ============================================================================
D_K = (1.00, 1.10, 1.20, 1.40)
D_MU = (1.0, 1.5, 3.0)
D_MU_EXTRA = {1.20: (6.0,), 1.40: (6.0,)}     # the bracketing column
for kr in D_K:
    for mr in D_MU + D_MU_EXTRA.get(kr, ()):
        for Re in ALL_RE:
            wcase, mdot_w = WATER_MDOT[Re]
            g = dict(k_ratio=kr, mu_ratio=mr, rho_ratio=1.0, cp_ratio=1.0)
            rho_nf = PM.generic_properties(T_NF_IN, **g)["rho"]
            md = (rho_nf / RHO_W_IN) * mdot_w          # rho_r = 1: exactly mdot_w
            water = (kr == 1.0 and mr == 1.0)
            add("D", "design_map", "rig", "GEN_k%03d_mu%03d" % (round(kr * 100), round(mr * 100)),
                PM.GENERIC, 0.0, "generic", Re, status="DESIGN-MAP",
                priority=(1 if water else (3 if mr == 1.5 else 2)), generic=g,
                mdot_override=md, flow_basis="equal_volumetric",
                tier=("F" if (Re == 1200 and kr == 1.2 and mr in (1.0, 3.0)) else "S"),
                v2_twin=(wcase if water else ""), ref=wcase, ref_source="V2",
                notes=("D WATER CHECK: GENERIC(1,1,1,1) is water exactly; must reproduce %s to 0.1 "
                       "percent in h, Nu, Q, dP. " % wcase if water else "") +
                      "GENERIC fluid k_r %.2f, mu_r %.2f, rho_r = cp_r = 1 at every knot. EQUAL "
                      "VOLUMETRIC FLOW with %s (mdot %.12g kg/s)." % (kr, mr, wcase, md))

# ============================================================================
# BLOCK P  --  TWO-PHASE CHECK.  4 cases.  Priority 3 (optional, last, cut first).
#   Fluent MIXTURE model, set ours, TiO2 0.6 % and 5 %, Re 800 and 2000, particle phase with
#   EFFECTIVE k and mu so the mixture's own rules return set B (07 --verify CHECK 7).
#   Each is compared with its single-phase V2 twin (same set, model, phi, Re and seed).
# ============================================================================
P_TWINS = {(0.006, 800): "B3_our_TiO2_phi0p6_p006_mB_Re800",
           (0.006, 2000): "B2_our_TiO2_0p6_p006_mB_Re2000",
           (0.05, 800): "B3_our_TiO2_phi5_p050_mB_Re800",
           (0.05, 2000): "B3_our_TiO2_phi5_p050_mB_Re2000"}
for (phi, Re), twin in sorted(P_TWINS.items()):
    add("P", "two_phase_mixture", "ours", "TiO2_mix", "TiO2", phi, "model_B", Re,
        status="ROBUSTNESS-CHECK", priority=3, multiphase="mixture",
        seed=V2M[twin]["T_bulk_seed_K"],
        v2_twin=twin, ref=twin, ref_source="V2",
        notes="P TWO-PHASE CHECK: Fluent mixture model (water primary, TiO2 40 nm secondary, "
              "slip on, gravity off), particle k and mu EFFECTIVE so that the mixture equals set "
              "B. Compare with the single-phase twin %s. OPTIONAL: if the multiphase journal "
              "fails, record it in 07 and skip the block." % twin)

# ============================================================================
COLS = ["case_id", "block", "block_name", "set", "fluid", "particle", "phi",
        "particle2", "phi2", "dp_nm", "shape", "prop_model", "mu_model_override",
        "basefluid", "Re_inner", "Re_annulus", "T_nf_in_K", "T_hw_in_K",
        "T_bulk_seed_K", "mesh", "bore_m", "outer_wall", "export_tier",
        "prop_status", "priority",
        # ---- new in V3 ----
        "hybrid_blend", "shape2", "cp_rule_override", "mdot_override_kg_s", "flow_basis",
        "v2_twin_case_id", "ref_case_id", "ref_source",
        # ---- new in V4 ----
        "mu_rule_override", "k_ratio", "mu_ratio", "rho_ratio", "cp_ratio",
        "multiphase", "stability_iters", "v3_twin_case_id",
        "notes"]

BLOCKS = ["R", "C", "T", "D", "P"]     # run order = value order; cut from the end

# ---------------------------------------------------------------- time projection
# Measured V3 means (reference/V3_ALL_RESULTS.csv, wall_clock_total_s, 100 stability
# iterations): variable rig by water flow 446 / 438 / 447 / 404 / 374 s; variable ours
# 590 s; frozen two-pass 345 s.  About 0.0993 s per iteration (4 cores).  V4 adds
# (stability_iters - 100) iterations to each of the two passes.
V3_RIG_S = {400: 446.0, 800: 438.0, 1200: 447.0, 1600: 404.0, 2000: 374.0}
S_PER_ITER, PASSES = 0.0993, 2
HIGH_MU_FACTOR = 1.15         # mu_r >= 2.5: assumed, not measured (00_PROTOCOL.md s7)
MIXTURE_FACTOR = 2.5          # block P: a guess -- nothing multiphase has run on this machine


def mu_ratio_of(r):
    if r["particle"] == PM.GENERIC:
        return float(r["mu_ratio"])
    return PM._row_props(r, 300.0)["mu_ratio"]


def est_seconds(r):
    extra = (int(r["stability_iters"]) - 100) * S_PER_ITER * PASSES
    if r["basefluid"] == "frozen":
        return 345.0 + extra
    base = V3_RIG_S[int(r["Re_inner"])] if r["set"] == "rig" else 590.0
    if r.get("multiphase") == "mixture":
        return base * MIXTURE_FACTOR + extra
    if mu_ratio_of(r) >= 2.5:
        base *= HIGH_MU_FACTOR
    return base + extra


def check_against_refs():
    """Every twin / reference id must exist, every water flow equal the V2 CSV, every
    seed copied from a twin equal the twin's matrix row."""
    ok = True
    ids = {r["case_id"] for r in ROWS}
    pools = {"V2": V2R, "V3": V3R, "V4": ids}
    for r in ROWS:
        if r["ref_case_id"] and r["ref_case_id"] not in pools.get(r["ref_source"], ()):
            print("  !! %s: ref %s (%s) not found" % (r["case_id"], r["ref_case_id"], r["ref_source"]))
            ok = False
        if r["v2_twin_case_id"] and r["v2_twin_case_id"] not in V2R:
            print("  !! %s: v2 twin %s not in V2_ALL_RESULTS.csv" % (r["case_id"], r["v2_twin_case_id"]))
            ok = False
        if r["v3_twin_case_id"] and r["v3_twin_case_id"] not in V3R:
            print("  !! %s: v3 twin %s not in V3_ALL_RESULTS.csv" % (r["case_id"], r["v3_twin_case_id"]))
            ok = False
    for Re, (wcase, md) in WATER_MDOT.items():
        csv_md = float(V2R[wcase]["mdot_nf"])
        if abs(csv_md / md - 1.0) > 1e-11 or V2R[wcase]["status"] != "PASS":
            print("  !! %s: mdot %r here, %r in V2_ALL_RESULTS.csv" % (wcase, md, csv_md))
            ok = False
    for r in ROWS:
        twin = V3M.get(r["v3_twin_case_id"]) or V2M.get(r["v2_twin_case_id"])
        if r["block"] in ("R", "P") or (r["block"] == "C"):
            if twin is None:
                print("  !! %s: twin row not found in the V2/V3 matrix" % r["case_id"])
                ok = False
            elif twin["T_bulk_seed_K"] != r["T_bulk_seed_K"]:
                print("  !! %s: seed %s, twin %s" % (r["case_id"], r["T_bulk_seed_K"],
                                                    twin["T_bulk_seed_K"]))
                ok = False
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()

    ids = [r["case_id"] for r in ROWS]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        sys.exit("FATAL: duplicate case_id(s): %s" % sorted(dup))
    bad = [i for i in ids if "." in i or " " in i]
    if bad:
        sys.exit("FATAL: case_id with a dot or a space: %s" % bad)
    for r in ROWS:
        if r["prop_model"] == "as_published" and r["basefluid"] not in ("frozen", "frozen_inlet"):
            sys.exit("FATAL: %s is as_published but not frozen (his assumption 6)" % r["case_id"])
        if (r["set"] == "rig") != r["outer_wall"].startswith("convective"):
            sys.exit("FATAL: %s outer wall does not match its set" % r["case_id"])
        if r["particle2"] and r["hybrid_blend"] not in ("total_phi", "own_phi"):
            sys.exit("FATAL: hybrid %s has no explicit hybrid_blend" % r["case_id"])
        if r["multiphase"] == "mixture" and PM.mixture_eligible(r):
            sys.exit("FATAL: %s cannot be a mixture row: %s" % (r["case_id"], PM.mixture_eligible(r)))
    if not check_against_refs():
        sys.exit("FATAL: the matrix does not agree with the V2/V3 files in reference/")

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        for r in ROWS:
            w.writerow(r)
    print("wrote %s  (%d cases)" % (a.out, len(ROWS)))

    if a.summary:
        from collections import Counter
        print("\n%-4s %-22s %6s %6s %6s %9s %9s" % ("blk", "name", "cases", "tierF", "prio",
                                                 "est. h", "cum. h"))
        print("-" * 70)
        cum = 0.0
        for b in BLOCKS:
            sub = [r for r in ROWS if r["block"] == b]
            h = sum(est_seconds(r) for r in sub) / 3600.0
            cum += h
            print("%-4s %-22s %6d %6d %6s %9.2f %9.2f"
                  % (b, sub[0]["block_name"], len(sub),
                     sum(1 for r in sub if r["export_tier"] == "F"),
                     "/".join(sorted({str(r["priority"]) for r in sub})), h, cum))
        print("-" * 70)
        print("%-4s %-22s %6d %6d %6s %9.2f" % ("ALL", "", len(ROWS),
                                              sum(1 for r in ROWS if r["export_tier"] == "F"),
                                              "", cum))
        dh = sum(est_seconds(r) for r in ROWS if r["block"] == "D" and r["priority"] == 3) / 3600
        ph = sum(est_seconds(r) for r in ROWS if r["block"] == "P") / 3600
        dh6 = sum(est_seconds(r) for r in ROWS if r["block"] == "D" and "_mu600_" in r["case_id"]) / 3600
        print("\ncut 1 (P) saves %.2f h; cut 2 (D, mu_r = 1.5 and 6.0) saves %.2f + %.2f = %.2f h"
              % (ph, dh, dh6, dh + dh6))
        print("by priority      : %s" % dict(sorted(Counter(int(r["priority"]) for r in ROWS).items())))
        print("by property model: %s" % dict(Counter(r["prop_model"] for r in ROWS)))
        print("by basefluid     : %s" % dict(Counter(r["basefluid"] for r in ROWS)))
        print("\nestimate basis: V3 measured means (variable rig by flow 446/438/447/404/374 s,"
              "\n  ours 590 s, frozen 345 s) + 2 x (stability - 100) x 0.0993 s; mu_r >= 2.5 x%.2f"
              " (assumed);\n  mixture x%.1f (a guess).  +25 %% contingency: %.1f h"
              % (HIGH_MU_FACTOR, MIXTURE_FACTOR, cum * 1.25))
    return 0


if __name__ == "__main__":
    sys.exit(main())
