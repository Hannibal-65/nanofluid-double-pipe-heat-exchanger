#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
06_PROPERTY_MODELS_V4.py  --  campaign V3.  The V3 property models plus exactly
what campaign V3 needs.  Nothing else.

WHY A NEW FILE
--------------
Rule D-136: `05_PROPERTY_MODELS_V3.py` and `04_PROPERTY_CALCULATOR_CORRECTED.py`
are verified and ship BYTE-IDENTICAL.  This file IMPORTS 05 (which imports 04) and
adds, on top:

  1. hybrid_blend = "total_phi" (DEFAULT) | "own_phi"
       total_phi  the project's rule (D-073, and the V1 calculator's hybrid_props):
                  each parent's k and mu ratio is evaluated at the TOTAL volume
                  fraction phi + phi2, then the two ratios are volume-weighted.
                  A hybrid of X with itself therefore reduces to X exactly.
       own_phi    05's behaviour (each leg at its OWN phi).  It exists only so
                  that regression case R2 can prove the blend switch is the only
                  change.  It is 05's arithmetic, called unchanged.
       rho and cp are the proper mixture over both particles in both modes --
       taken from 05 unchanged, which already does that right.
       ALSO (D-161): in total_phi mode each leg is evaluated as ITS OWN parent,
       with its own shape.  The optional `shape2` sets the second leg's shape;
       empty means "same as `shape`", which is 05's behaviour.  In 05 the TiO2
       leg of the palm-ash hybrid silently took the ash's "bricks" shape under
       model_B.  Model_A and as_published ignore shape, so only model_B moves.
  2. cp_rule_override = "" | "mass" | "volume"   for any model.  Empty keeps
       the model's own rule (as_published and model_A volume, model_B mass).
  3. basefluid = "frozen_inlet"
       The four base-fluid numbers are evaluated at T_nf_in_K (295.15 K), where
       Alhulaifi (2025) eqs. 5-8 reproduce his Table 2 (checked below), and the
       nanofluid ratios at 22 C.  Whatever bulk temperature a caller passes is
       IGNORED for these rows.  run_case.py runs them in ONE pass (his
       assumption 6 fixes the properties), so there is no pass-2 update.

Everything 05 exports that run_case.py uses is re-exported here, so run_case.py
only changes the file name it loads.

COMMANDS
--------
  --verify        05's own verify, then the new checks (hybrid degeneracy, own-phi
                  reproduction, both cp rules against hand values, Table 2,
                  every campaign-matrix row resolving).  exit 0 / 1
  --case <id>     the property block for one row of campaign/campaign_matrix.csv

Python 3, standard library only.
"""

import argparse
import contextlib
import csv
import importlib.util
import io
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------------------
# import 05 (byte-identical) without running its CLI
# ----------------------------------------------------------------------------
_V3_PATH = os.path.join(HERE, "05_PROPERTY_MODELS_V3.py")
if not os.path.exists(_V3_PATH):
    sys.exit("FATAL: 05_PROPERTY_MODELS_V3.py must sit beside this file.")
_spec = importlib.util.spec_from_file_location("propmodels_v3", _V3_PATH)
V3 = importlib.util.module_from_spec(_spec)
_saved_argv, sys.argv = sys.argv, [_V3_PATH]
_spec.loader.exec_module(V3)
sys.argv = _saved_argv

# ---- re-exports, so run_case.py can use this module in place of 05 ----------
V2 = V3.V2
rho_w, cp_w, k_w, mu_w = V3.rho_w, V3.cp_w, V3.k_w, V3.mu_w
PARTICLES, SHAPES = V3.PARTICLES, V3.SHAPES
D_I, L_TEST = V3.D_I, V3.L_TEST
hamilton_crosser, maxwell = V3.hamilton_crosser, V3.maxwell
brinkman, batchelor, timofeeva = V3.brinkman, V3.batchelor, V3.timofeeva
cp_mass_weighted, cp_volume_weighted, rho_mix = (V3.cp_mass_weighted,
                                                V3.cp_volume_weighted, V3.rho_mix)
mdot_from_Re, ratio_at_zero = V3.mdot_from_Re, V3.ratio_at_zero

BLENDS = ("total_phi", "own_phi")
DEFAULT_BLEND = "total_phi"
CP_OVERRIDES = ("", "mass", "volume")
BASEFLUIDS = ("frozen", "variable", "frozen_inlet")
FLOW_BASES = ("fixed_Re", "equal_volumetric", "equal_mass")   # matrix column flow_basis (label only)

# Alhulaifi (2025) Table 2, water at 295.15 K = CONTEXT/TECHNICAL_BASELINE.md s4.
# Printed values.  The polynomials (eqs. 5-8) must reproduce them to within half a
# unit in the last printed digit; --verify checks it.  Fluent is given the
# polynomial value, so the ratios and the water row use one consistent k_bf.
TABLE2_T_K = 295.15
TABLE2_WATER = {"rho": (999.641, 5e-4), "k": (0.601102627, 5e-10),
                "cp": (4181.029, 5e-4), "mu": (9.54776e-4, 5e-10)}   # (value, half-ulp)


def _is_hybrid(particle2, phi2):
    return particle2 not in (None, "", "none") and (phi2 or 0.0) > 0.0


def _apply_cp_rule(out, rule, particle, phi, particle2, phi2, T_K):
    """Replace cp by the requested mixture rule.  Written with the SAME calls and
    the same operation order as 05, so an override equal to the model's own rule
    reproduces 05 bit for bit (--verify checks this)."""
    if not rule or particle in (None, "", "none") or (phi + (phi2 or 0.0)) <= 0.0:
        return out
    rb, cb = rho_w(T_K), cp_w(T_K)
    rho = out["rho"]
    if _is_hybrid(particle2, phi2):
        p1, p2 = PARTICLES[particle], PARTICLES[particle2]
        if rule == "mass":
            cp = ((1.0 - phi - phi2) * rb * cb + phi * p1["rho"] * p1["cp"]
                  + phi2 * p2["rho"] * p2["cp"]) / rho
        else:
            cp = (1.0 - phi - phi2) * cb + phi * p1["cp"] + phi2 * p2["cp"]
    else:
        p = PARTICLES[particle]
        if rule == "mass":
            cp = cp_mass_weighted(phi, rb, cb, p["rho"], p["cp"], rho)
        else:
            cp = cp_volume_weighted(phi, cb, p["cp"])
    out = dict(out)
    out["cp"] = cp
    out["cp_ratio"] = cp / cb
    out["Pr"] = out["mu"] * cp / out["k"]
    out["cp_rule"] = ("mass_weighted" if rule == "mass" else "volume_weighted") + "_OVERRIDE"
    return out


# ----------------------------------------------------------------------------
# THE ONE ENTRY POINT  (05's signature, plus four keyword arguments)
# ----------------------------------------------------------------------------
def properties(model, particle, phi, T_bulk_K, dp_nm=40.0, shape="spheres",
               mu_model_override=None, particle2=None, phi2=0.0,
               hybrid_blend=DEFAULT_BLEND, cp_rule_override="", shape2=None):
    blend = hybrid_blend or DEFAULT_BLEND
    if blend not in BLENDS:
        raise ValueError("hybrid_blend must be one of %s, got %r" % (BLENDS, hybrid_blend))
    rule = cp_rule_override or ""
    if rule not in CP_OVERRIDES:
        raise ValueError("cp_rule_override must be one of %s, got %r" % (CP_OVERRIDES, rule))
    phi2 = phi2 or 0.0
    hybrid = _is_hybrid(particle2, phi2) and particle not in (None, "", "none")
    s2 = shape2 or None

    if not hybrid:
        out = V3.properties(model, particle, phi, T_bulk_K, dp_nm, shape,
                            mu_model_override, particle2, phi2)
    elif blend == "own_phi":
        if s2 not in (None, shape):
            raise ValueError("own_phi reproduces 05, which has ONE shape for both legs; "
                             "shape2=%r is not allowed with it" % s2)
        out = V3.properties(model, particle, phi, T_bulk_K, dp_nm, shape,
                            mu_model_override, particle2, phi2)
    else:
        # total_phi (D-073): each parent at the TOTAL phi, then volume-weighted
        phi_t = phi + phi2
        leg1 = V3.properties(model, particle, phi_t, T_bulk_K, dp_nm, shape, mu_model_override)
        leg2 = V3.properties(model, particle2, phi_t, T_bulk_K, dp_nm, s2 or shape,
                             mu_model_override)
        mix = V3.properties(model, particle, phi, T_bulk_K, dp_nm, shape,
                            mu_model_override, particle2, phi2)   # rho, cp: 05 unchanged
        w1, w2 = phi / phi_t, phi2 / phi_t
        k_ratio = w1 * leg1["k_ratio"] + w2 * leg2["k_ratio"]
        mu_ratio = w1 * leg1["mu_ratio"] + w2 * leg2["mu_ratio"]
        k, mu = k_w(T_bulk_K) * k_ratio, mu_w(T_bulk_K) * mu_ratio
        out = dict(mix)
        out.update(k=k, mu=mu, k_ratio=k_ratio, mu_ratio=mu_ratio,
                   Pr=mu * mix["cp"] / k,
                   k_model="%s|%s+blend_total_phi" % (leg1["k_model"], leg2["k_model"]),
                   mu_model="%s|%s+blend_total_phi" % (leg1["mu_model"], leg2["mu_model"]))
    out = _apply_cp_rule(out, rule, particle, phi, particle2, phi2, T_bulk_K)
    out["hybrid_blend"] = blend if hybrid else "n/a"
    out["shape2"] = (s2 or shape) if hybrid else "n/a"
    out["cp_rule_override"] = rule
    return out


def eval_temperature(r, T_bulk_K):
    """The temperature a row's properties are evaluated at.  frozen_inlet rows
    ignore the caller's bulk temperature and use T_nf_in_K."""
    if (r.get("basefluid") or "").strip() == "frozen_inlet":
        return float(r["T_nf_in_K"])
    return T_bulk_K


def _row_props(r, T_bulk_K):
    """05's _row_props, reading the three new matrix columns (and shape2).
    Rows without them (a V2 matrix) behave as 05 except that a hybrid blends at
    total phi -- the default the brief sets."""
    return properties(
        model=r["prop_model"],
        particle=(r["particle"] or "none"),
        phi=float(r["phi"] or 0.0),
        T_bulk_K=eval_temperature(r, T_bulk_K),
        dp_nm=float(r["dp_nm"] or 40.0),
        shape=(r["shape"] or "spheres"),
        mu_model_override=(r["mu_model_override"] or None),
        particle2=(r["particle2"] or None),
        phi2=float(r["phi2"] or 0.0),
        hybrid_blend=(r.get("hybrid_blend") or DEFAULT_BLEND),
        cp_rule_override=(r.get("cp_rule_override") or ""),
        shape2=(r.get("shape2") or None),
    )


def mdot_override(r):
    """The row's fixed mass flow in kg/s, or None if the flow comes from Re_inner."""
    v = (r.get("mdot_override_kg_s") or "").strip()
    return float(v) if v else None


# ============================================================================
#  SELF-VERIFICATION
# ============================================================================
def _chk(R, name, ok, detail=""):
    R.append(bool(ok))
    print("  [%s] %-70s %s" % ("PASS" if ok else "FAIL", name, detail))


def _rel(a, b):
    return abs(a - b) / max(abs(b), 1e-300)


def _max_rel(p, q, keys=("rho", "cp", "k", "mu")):
    return max(_rel(p[k], q[k]) for k in keys)


def _load_matrix(path=None):
    path = os.path.abspath(path or os.path.join(HERE, "..", "campaign", "campaign_matrix.csv"))
    if not os.path.exists(path):
        return path, None
    with open(path, newline="", encoding="utf-8") as f:
        return path, list(csv.DictReader(f))


def cmd_verify():
    print("=" * 110)
    print("SELF-VERIFICATION  --  06_PROPERTY_MODELS_V4.py")
    print("=" * 110)
    R = []
    TK = 299.3313

    print("\nCHECK 0  --  05_PROPERTY_MODELS_V3.py still passes its own verify (it runs 04's too)")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = V3.cmd_verify()
    tail = [l for l in buf.getvalue().splitlines() if "checks passed" in l]
    _chk(R, "05 cmd_verify() returns 0", rc == 0, tail[-1].strip() if tail else "")

    print("\nCHECK 1  --  HYBRID DEGENERACY: X + X at (phi/2 + phi/2) == X at phi, rho cp k mu, to 1e-12")
    for mdl in ("as_published", "model_A", "model_B"):
        for pk, shp, dp in (("TiO2", "spheres", 40.0), ("CuO", "spheres", 40.0),
                            ("PALM_ASH", "bricks", 12500.0)):
            for phi in (0.006, 0.05):
                one = properties(mdl, pk, phi, TK, dp, shp)
                two = properties(mdl, pk, phi / 2, TK, dp, shp, None, pk, phi / 2)
                e = _max_rel(two, one)
                _chk(R, "%s %s/%s phi=%.3f  total_phi hybrid == single" % (mdl, pk, shp, phi),
                     e <= 1e-12, "max rel diff %.2e" % e)
    print("       (and the own-phi rule FAILS it, which is the defect -- shown, not counted:)")
    one = properties("model_A", "TiO2", 0.006, TK)
    two = properties("model_A", "TiO2", 0.003, TK, 40.0, "spheres", None, "TiO2", 0.003,
                     hybrid_blend="own_phi")
    print("         model_A TiO2+TiO2 own_phi mu ratio %.6f  vs single TiO2 0.6 %% %.6f"
          % (two["mu_ratio"], one["mu_ratio"]))

    print("\nCHECK 2  --  own_phi REPRODUCES 05 EXACTLY (the R2 regression rests on this)")
    for mdl in ("model_A", "model_B"):
        for T in (295.15, 299.3313, 310.0):
            a = properties(mdl, "PALM_ASH", 0.003, T, 12500.0, "bricks", None, "TiO2", 0.003,
                           hybrid_blend="own_phi")
            b = V3.properties(mdl, "PALM_ASH", 0.003, T, 12500.0, "bricks", None, "TiO2", 0.003)
            e = _max_rel(a, b, ("rho", "cp", "k", "mu", "Pr"))
            _chk(R, "%s WA+TiO2 0.3+0.3 own_phi T=%.2f K == 05" % (mdl, T), e == 0.0,
                 "max rel diff %.1e" % e)

    print("\nCHECK 3  --  total_phi AGAINST HAND VALUES (formulas written out here, not 05's)")
    T = 298.0
    kb = k_w(T)
    for mdl in ("model_A", "model_B"):
        h = properties(mdl, "PALM_ASH", 0.003, T, 12500.0, "bricks", None, "TiO2", 0.003,
                       shape2="spheres")
        if mdl == "model_A":
            k_hand = 1.006 ** 1.37                       # normalised Sharma: (1+phi)^1.37
            mu_hand = 1.006 ** 11.3                      # normalised El-Behery: (1+phi)^11.3
        else:
            f = 0.006
            kp1, kp2, m1 = 0.5, 8.4, 3.7
            hc = ((kp1 + (m1 - 1) * kb - (m1 - 1) * f * (kb - kp1))
                  / (kp1 + (m1 - 1) * kb + f * (kb - kp1)))          # ash leg, bricks m = 3.7
            mx = (kp2 + 2 * kb + 2 * f * (kp2 - kb)) / (kp2 + 2 * kb - f * (kp2 - kb))  # TiO2, Maxwell
            k_hand = 0.5 * hc + 0.5 * mx
            mu_hand = 0.5 * (1 + 1.9 * f + 471.4 * f * f) + 0.5 * (1 - f) ** -2.5
        _chk(R, "%s WA(bricks)+TiO2(spheres) 0.3+0.3 k_ratio" % mdl,
             _rel(h["k_ratio"], k_hand) <= 1e-12, "%.9f vs hand %.9f" % (h["k_ratio"], k_hand))
        _chk(R, "%s WA(bricks)+TiO2(spheres) 0.3+0.3 mu_ratio" % mdl,
             _rel(h["mu_ratio"], mu_hand) <= 1e-12, "%.9f vs hand %.9f" % (h["mu_ratio"], mu_hand))

    print("\nCHECK 4  --  total_phi == the V1 calculator's hybrid_props (D-073) where both apply")
    T = 300.0
    bf = V2.water_props(T)
    v1 = V2.hybrid_props(0.003, PARTICLES["TiO2"], 40.0, 0.003, PARTICLES["CuO"], 40.0, bf,
                         T - 273.15)
    v4 = properties("model_A", "TiO2", 0.003, T, 40.0, "spheres", None, "CuO", 0.003)
    _chk(R, "model_A TiO2+CuO 0.3+0.3: k  == V1 hybrid_props (normalised Sharma legs)",
         _rel(v4["k"], v1["k"]) <= 1e-12, "%.10f vs %.10f" % (v4["k"], v1["k"]))
    _chk(R, "model_A TiO2+CuO 0.3+0.3: mu == V1 hybrid_props (normalised El-Behery legs)",
         _rel(v4["mu"], v1["mu"]) <= 1e-12, "%.10e vs %.10e" % (v4["mu"], v1["mu"]))

    print("\nCHECK 5  --  the row's d_p reaching the TiO2 leg cannot matter under model_A / model_B")
    for mdl in ("model_A", "model_B"):
        a = properties(mdl, "TiO2", 0.006, TK, 12500.0, "spheres")
        b = properties(mdl, "TiO2", 0.006, TK, 40.0, "spheres")
        e = _max_rel(a, b)
        _chk(R, "%s TiO2 0.6 %%: d_p 12500 nm == 40 nm" % mdl, e <= 1e-12, "max rel diff %.1e" % e)

    print("\nCHECK 6  --  shape2 handling")
    a = properties("model_B", "PALM_ASH", 0.003, TK, 12500.0, "bricks", None, "PALM_ASH", 0.003,
                   shape2="bricks")
    b = properties("model_B", "PALM_ASH", 0.003, TK, 12500.0, "bricks", None, "PALM_ASH", 0.003)
    _chk(R, "shape2 == shape gives the same answer as shape2 empty", _max_rel(a, b) == 0.0)
    try:
        properties("model_B", "PALM_ASH", 0.003, TK, 12500.0, "bricks", None, "TiO2", 0.003,
                   hybrid_blend="own_phi", shape2="spheres")
        raised = False
    except ValueError:
        raised = True
    _chk(R, "own_phi refuses a second shape (05 has one shape for both legs)", raised)
    a = properties("model_B", "PALM_ASH", 0.003, TK, 12500.0, "bricks", None, "TiO2", 0.003,
                   shape2="spheres")
    b = properties("model_B", "PALM_ASH", 0.003, TK, 12500.0, "bricks", None, "TiO2", 0.003)
    print("       model_B WA+TiO2 total_phi mu ratio: TiO2 leg spheres %.6f, TiO2 leg bricks %.6f"
          % (a["mu_ratio"], b["mu_ratio"]))

    print("\nCHECK 7  --  cp_rule_override equal to the model's own rule reproduces 05 EXACTLY")
    for mdl, rule, pk2 in (("as_published", "volume", None), ("model_A", "volume", None),
                           ("model_B", "mass", None), ("model_B", "mass", "TiO2")):
        if pk2:
            a = properties(mdl, "PALM_ASH", 0.003, TK, 12500.0, "bricks", None, pk2, 0.003,
                           hybrid_blend="own_phi", cp_rule_override=rule)
            b = V3.properties(mdl, "PALM_ASH", 0.003, TK, 12500.0, "bricks", None, pk2, 0.003)
            lab = "%s WA+TiO2 hybrid own_phi, override %s" % (mdl, rule)
        else:
            a = properties(mdl, "TiO2", 0.05, TK, cp_rule_override=rule)
            b = V3.properties(mdl, "TiO2", 0.05, TK)
            lab = "%s TiO2 5 %%, override %s" % (mdl, rule)
        e = _max_rel(a, b, ("rho", "cp", "k", "mu", "Pr"))
        _chk(R, lab + " == 05", e == 0.0, "max rel diff %.1e" % e)

    print("\nCHECK 8  --  BOTH cp RULES AGAINST HAND VALUES, his five particles, phi 5 %, 295.15 K")
    T = TABLE2_T_K
    rb, cb = rho_w(T), cp_w(T)
    for pk in ("Cu", "CuO", "Al2O3", "SiO2", "FlyAsh"):
        p = PARTICLES[pk]
        rho_h = 0.95 * rb + 0.05 * p["rho"]
        cm_h = (0.95 * rb * cb + 0.05 * p["rho"] * p["cp"]) / rho_h
        cv_h = 0.95 * cb + 0.05 * p["cp"]
        m = properties("as_published", pk, 0.05, T, cp_rule_override="mass")
        v = properties("as_published", pk, 0.05, T, cp_rule_override="volume")
        _chk(R, "%-6s mass-weighted cp   (S1)" % pk, _rel(m["cp"], cm_h) <= 1e-12,
             "%.6f vs hand %.6f J/kg.K" % (m["cp"], cm_h))
        _chk(R, "%-6s volume-weighted cp (S2)" % pk, _rel(v["cp"], cv_h) <= 1e-12,
             "%.6f vs hand %.6f J/kg.K" % (v["cp"], cv_h))

    print("\nCHECK 9  --  frozen_inlet: eqs. 5-8 at 295.15 K reproduce his Table 2 (half a unit"
          " in the last printed digit)")
    got = {"rho": rho_w(T), "k": k_w(T), "cp": cp_w(T), "mu": mu_w(T)}
    for key, (want, tol) in TABLE2_WATER.items():
        _chk(R, "water %s(295.15 K) vs Table 2 %.10g" % (key, want), abs(got[key] - want) <= tol,
             "%.10g (diff %.2e, allowed %.0e)" % (got[key], got[key] - want, tol))
    row = {"prop_model": "as_published", "particle": "CuO", "phi": "0.05", "dp_nm": "40",
           "shape": "spheres", "mu_model_override": "", "particle2": "", "phi2": "0",
           "basefluid": "frozen_inlet", "T_nf_in_K": "295.15", "cp_rule_override": "mass"}
    at = [_row_props(row, t) for t in (295.15, 290.0, 330.0)]
    _chk(R, "frozen_inlet row ignores the bulk temperature passed (290 K, 330 K)",
         _max_rel(at[1], at[0]) == 0.0 and _max_rel(at[2], at[0]) == 0.0)
    ap = PARTICLES["CuO"]["k"] / (PARTICLES["CuO"]["rho"] * PARTICLES["CuO"]["cp"])
    ab = k_w(T) / (rho_w(T) * cp_w(T))
    k_hand = (0.8938 * 1.05 ** 1.37 * (1 + 22.0 / 70) ** 0.2777 * (1 + 40.0 / 150) ** -0.0336
              * (ap / ab) ** 0.01737)
    mu_hand = 1.05 ** 11.3 * (1 + 22.0 / 70) ** -0.038 * (1 + 40.0 / 170) ** -0.061
    _chk(R, "frozen_inlet CuO 5 %: raw Sharma k ratio at 22 C, 40 nm",
         _rel(at[0]["k_ratio"], k_hand) <= 1e-12, "%.9f vs hand %.9f" % (at[0]["k_ratio"], k_hand))
    _chk(R, "frozen_inlet CuO 5 %: raw El-Behery mu ratio at 22 C, 40 nm",
         _rel(at[0]["mu_ratio"], mu_hand) <= 1e-12, "%.9f vs hand %.9f" % (at[0]["mu_ratio"], mu_hand))

    print("\nCHECK 10  --  EVERY ROW OF campaign/campaign_matrix.csv RESOLVES")
    path, rows = _load_matrix()
    if rows is None:
        _chk(R, "campaign matrix found", False, path)
    else:
        reg_p = os.path.join(os.path.dirname(path), "mesh_md5.json")
        reg = json.load(open(reg_p, encoding="utf-8")) if os.path.exists(reg_p) else {}
        ids = [r["case_id"] for r in rows]
        _chk(R, "case_id unique, no dots or spaces",
             len(set(ids)) == len(ids) and not any(("." in i or " " in i) for i in ids),
             "%d rows" % len(ids))
        by_block = {}
        for r in rows:
            by_block.setdefault(r["block"], []).append(r)
        for b in ("R", "H", "E", "S1", "S2", "EM", "M"):
            bad = []
            for r in by_block.get(b, []):
                try:
                    assert r["basefluid"] in BASEFLUIDS, "basefluid %r" % r["basefluid"]
                    assert (r.get("hybrid_blend") or "") in ("",) + BLENDS, "blend"
                    assert (r.get("cp_rule_override") or "") in CP_OVERRIDES, "cp override"
                    assert r["mesh"] in reg, "mesh %s not in mesh_md5.json" % r["mesh"]
                    md = mdot_override(r)
                    assert md is None or 1e-4 < md < 0.1, "mdot_override %r" % md
                    fb = r.get("flow_basis") or "fixed_Re"
                    assert fb in FLOW_BASES, "flow_basis %r" % fb
                    assert (md is None) == (fb == "fixed_Re"), "flow_basis vs mdot_override"
                    for T in (float(r["T_bulk_seed_K"]), 290.0, 340.0):
                        pr = _row_props(r, T)
                        for key in ("rho", "cp", "k", "mu"):
                            assert pr[key] > 0 and math.isfinite(pr[key]), key
                    if _is_hybrid(r["particle2"], float(r["phi2"] or 0)):
                        assert r.get("hybrid_blend") in BLENDS, "hybrid row without a blend"
                except Exception as exc:                          # noqa: BLE001
                    bad.append("%s: %s" % (r["case_id"], exc))
            _chk(R, "block %-3s %2d rows resolve (props at seed, 290 K, 340 K; columns valid)"
                 % (b, len(by_block.get(b, []))), by_block.get(b) and not bad,
                 "; ".join(bad[:3]))
        rr = {r["case_id"]: r for r in rows}
        r2 = [r for r in rows if r["block"] == "R" and r.get("hybrid_blend") == "own_phi"]
        ok = bool(r2)
        for r in r2:
            for T in (float(r["T_bulk_seed_K"]), 300.0, 320.0):
                ok &= _max_rel(_row_props(r, T), V3._row_props(r, T), ("rho", "cp", "k", "mu")) == 0.0
        _chk(R, "R2 row (own_phi) gives 05's numbers exactly at three temperatures", ok)
        s_ok = all(_row_props(r, 300.0)["cp_rule"].startswith(
            "mass" if r["block"] == "S1" else "volume")
            for r in rows if r["block"] in ("S1", "S2") and r["particle"])
        _chk(R, "S1 rows carry mass-weighted cp, S2 rows volume-weighted", s_ok)
        h_ok = all(r.get("hybrid_blend") == "total_phi" for r in rows
                   if r["block"] in ("H", "E", "EM") and r["particle2"])
        _chk(R, "every H, E and EM hybrid row blends at total phi", h_ok)
        pri = all((r["block"] == "R") == (r["priority"] == "0") for r in rows) and \
            all(r["priority"] == "1" for r in rows if r["block"] in ("H", "E")) and \
            all(r["priority"] == "3" for r in rows if r["block"] in ("EM", "S2", "M"))
        _chk(R, "priority 0 = block R; H and E are 1; EM, S2 and M are 3", pri)
        # the two flow rules, recomputed here from the V2 water flows written in the notes' source
        v2p = os.path.join(os.path.dirname(path), "..", "reference", "V2_ALL_RESULTS.csv")
        if os.path.exists(v2p):
            v2 = {x["case_id"]: x for x in csv.DictReader(open(v2p, newline="", encoding="utf-8"))}
            wq = wm = 0.0
            ne = 0
            for r in rows:
                if r["block"] not in ("E", "EM"):
                    continue
                mw = float(v2[r["ref_case_id"]]["mdot_nf"])        # %.12g in the CSV
                if r["flow_basis"] == "equal_volumetric":
                    rho_nf = _row_props(dict(r, basefluid="frozen_inlet"), 0.0)["rho"]
                    wq = max(wq, _rel(mdot_override(r) / rho_nf, mw / rho_w(TABLE2_T_K)))
                else:
                    wm = max(wm, _rel(mdot_override(r), mw))
                ne += 1
            _chk(R, "E rows: mdot/rho_nf(295.15 K) = water's Vdot; EM rows: mdot = water's mdot",
                 ne == 40 and wq < 1e-10 and wm < 1e-10,
                 "%d rows, worst %.1e / %.1e (V2 CSV keeps 12 digits)" % (ne, wq, wm))
        else:
            _chk(R, "reference/V2_ALL_RESULTS.csv found for the flow-rule check", False, v2p)
        print("       %d rows in total: %s" % (len(rows), ", ".join(
            "%s %d" % (b, len(v)) for b, v in by_block.items())))
        del rr

    print("\n" + "=" * 110)
    n_ok, n = sum(1 for x in R if x), len(R)
    print("%d / %d checks passed" % (n_ok, n))
    print("=" * 110)
    return 0 if n_ok == n else 1


def cmd_case(case_id):
    path, rows = _load_matrix()
    if rows is None:
        sys.exit("FATAL: campaign matrix not found at %s" % path)
    hit = [r for r in rows if r["case_id"] == case_id]
    if not hit:
        sys.exit("No such case_id: %s   (matrix: %s)" % (case_id, path))
    r = hit[0]
    T_seed = float(r["T_bulk_seed_K"])
    T_eval = eval_temperature(r, T_seed)
    pr = _row_props(r, T_seed)
    md = mdot_override(r)
    print("=" * 84)
    print("CASE  %s" % case_id)
    print("=" * 84)
    for k in ("block", "set", "fluid", "particle", "phi", "particle2", "phi2", "shape", "shape2",
              "dp_nm", "prop_model", "mu_model_override", "hybrid_blend", "cp_rule_override",
              "basefluid", "Re_inner", "mdot_override_kg_s", "flow_basis", "T_nf_in_K", "T_hw_in_K", "mesh",
              "outer_wall", "export_tier", "prop_status", "priority", "v2_twin_case_id",
              "ref_case_id", "ref_source"):
        print("  %-20s %s" % (k, r.get(k, "")))
    print("-" * 84)
    if r["basefluid"] == "frozen_inlet":
        print("  properties FROZEN at T_nf_in = %.2f K (his assumption 6); ONE pass" % T_eval)
    else:
        print("  SEED bulk temperature  %.4f K   (pass 1 only; pass 2 uses the solved bulk)" % T_seed)
    print("  k model   %s" % pr["k_model"])
    print("  mu model  %s" % pr["mu_model"])
    print("  cp rule   %s        hybrid blend %s" % (pr["cp_rule"], pr["hybrid_blend"]))
    print("-" * 84)
    print("  FLUENT INPUTS  (nanofluid)")
    print("    rho   %18.9f  kg/m3     ratio %.8f" % (pr["rho"], pr["rho_ratio"]))
    print("    cp    %18.9f  J/kg.K    ratio %.8f" % (pr["cp"], pr["cp_ratio"]))
    print("    k     %18.9f  W/m.K     ratio %.8f" % (pr["k"], pr["k_ratio"]))
    print("    mu    %18.12f  Pa.s      ratio %.8f" % (pr["mu"], pr["mu_ratio"]))
    print("    Pr    %18.9f" % pr["Pr"])
    if md is not None:
        print("    mdot  %18.12f  kg/s   FIXED (mdot_override_kg_s); Re is an OUTPUT" % md)
        print("          Re at these properties would be %.3f" % (4 * md / (math.pi * D_I * pr["mu"])))
    else:
        print("    mdot  %18.12f  kg/s   from Re_inner = %s" % (
            mdot_from_Re(float(r["Re_inner"]), pr["mu"]), r["Re_inner"]))
    print("=" * 84)
    if r["basefluid"] == "variable":
        print("  NOTE: basefluid = variable -- these are the SEED numbers; Fluent gets 51-knot tables.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="V3 property models plus the campaign-V3 additions.")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--case", metavar="CASE_ID")
    a = ap.parse_args()
    if a.verify:
        return cmd_verify()
    if a.case:
        return cmd_case(a.case)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
