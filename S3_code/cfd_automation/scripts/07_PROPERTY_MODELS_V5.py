#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
07_PROPERTY_MODELS_V5.py  --  campaign V4.  The V4 property module (06) plus exactly
what campaign V4 needs.  Nothing else.

WHY A NEW FILE
--------------
Rule D-136: 04_PROPERTY_CALCULATOR_CORRECTED.py, 05_PROPERTY_MODELS_V3.py and
06_PROPERTY_MODELS_V4.py are verified and ship BYTE-IDENTICAL (their SHA-256 are
checked below).  This file IMPORTS 06 (which imports 05, which imports 04) and adds:

  1. mu_rule_override = "" | "brinkman" | "kd_agg3"     (single spherical particle only)
       brinkman   mu_r = (1 - phi)^-2.5.  On a model_B sphere this IS model_B's own rule,
                  so the override reproduces 06 exactly (checked).
       kd_agg3    Krieger-Dougherty with an aggregation factor:
                     mu_r = (1 - phi_a/phi_m)^(-[eta] phi_m),  [eta] = 2.5, phi_m = 0.605,
                     phi_a = 3 phi  (aggregates carry fluid).
                  A SENSITIVITY ASSUMPTION, NOT A CLAIM.  It stands for "the particles are
                  aggregated and the suspension is much thicker than Brinkman says".  No
                  source is cited for it because none is held in LIBRARY/ (project rule).
       Only mu changes.  rho, cp and k are the row's model's own, untouched.
  2. particle = "GENERIC": a fluid defined by constant ratios to water, applied at
       every temperature knot:  rho = rho_w(T) rho_ratio,  cp = cp_w(T) cp_ratio,
       k = k_w(T) k_ratio,  mu = mu_w(T) mu_ratio.  The matrix columns k_ratio,
       mu_ratio, rho_ratio, cp_ratio carry the four numbers.  GENERIC(1,1,1,1) is
       water EXACTLY (checked), so the block-D water rows are a built-in regression.
  3. Mixture-model support for block P (Fluent's mixture model).  The particle phase
       is given EFFECTIVE k and mu so that the mixture's own linear rules return set B:
          rho_m = (1-phi) rho_w + phi rho_p                  (real rho_p)
          cp_m  = [(1-phi) rho_w cp_w + phi rho_p cp_p]/rho_m  (real cp_p; mass-weighted)
          k_m   = (1-phi) k_w  + phi k_p,eff    ->  k_p,eff  = [k_B  - (1-phi) k_w ]/phi
          mu_m  = (1-phi) mu_w + phi mu_p,eff   ->  mu_p,eff = [mu_B - (1-phi) mu_w]/phi
       The four rules are the builder's reading of how Fluent mixes phase properties
       [UNVERIFIED against the Fluent documentation on the PC: 00_PROTOCOL.md s9.2 has the
       Windows agent confirm them in the solver, through gate G18].  rho_m and mu_m as
       volume-fraction sums are Manninen et al. (1996) Eqs. (11), p. 17, and (90), p. 41
       (LIBRARY/papers/manninen_1996_mixture_model_multiphase_flow.pdf).  --verify checks
       that the four rules rebuild set B at every knot to 1e-12.

Everything 06 exports that run_case.py uses is re-exported here, so run_case.py only
changes the file name it loads.  A row without the new columns (a V2 or V3 matrix row)
gives 06's numbers exactly.

COMMANDS
--------
  --verify        (0) 06's own 69 checks, run against the V3 matrix they were written for;
                  (1) 04/05/06 byte-identical; then the V4 checks.  exit 0 / 1
  --case <id>     the property block for one row of campaign/campaign_matrix.csv
                  (for a block-P row also the particle-phase effective properties)

Python 3, standard library only.
"""

import argparse
import contextlib
import csv
import hashlib
import importlib.util
import io
import json
import math
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)

# ----------------------------------------------------------------------------
# import 06 (byte-identical) without running its CLI
# ----------------------------------------------------------------------------
_V4_PATH = os.path.join(HERE, "06_PROPERTY_MODELS_V4.py")
if not os.path.exists(_V4_PATH):
    sys.exit("FATAL: 06_PROPERTY_MODELS_V4.py must sit beside this file.")
_spec = importlib.util.spec_from_file_location("propmodels_v4", _V4_PATH)
V4 = importlib.util.module_from_spec(_spec)
_saved_argv, sys.argv = sys.argv, [_V4_PATH]
_spec.loader.exec_module(V4)
sys.argv = _saved_argv

# ---- re-exports, so run_case.py can use this module in place of 06 ----------
V3, V2 = V4.V3, V4.V2
rho_w, cp_w, k_w, mu_w = V4.rho_w, V4.cp_w, V4.k_w, V4.mu_w
PARTICLES, SHAPES = V4.PARTICLES, V4.SHAPES
D_I, L_TEST = V4.D_I, V4.L_TEST
hamilton_crosser, maxwell = V4.hamilton_crosser, V4.maxwell
brinkman, batchelor, timofeeva = V4.brinkman, V4.batchelor, V4.timofeeva
cp_mass_weighted, cp_volume_weighted, rho_mix = (V4.cp_mass_weighted,
                                                V4.cp_volume_weighted, V4.rho_mix)
mdot_from_Re, ratio_at_zero = V4.mdot_from_Re, V4.ratio_at_zero
BLENDS, DEFAULT_BLEND, CP_OVERRIDES = V4.BLENDS, V4.DEFAULT_BLEND, V4.CP_OVERRIDES
BASEFLUIDS, FLOW_BASES, TABLE2_T_K = V4.BASEFLUIDS, V4.FLOW_BASES, V4.TABLE2_T_K
eval_temperature, mdot_override = V4.eval_temperature, V4.mdot_override

# ---- what V4 adds ------------------------------------------------------------
MU_RULES = ("", "brinkman", "kd_agg3")
KD_INTRINSIC, KD_PHI_MAX, KD_AGG_FACTOR = 2.5, 0.605, 3.0
GENERIC = "GENERIC"
GENERIC_COLS = ("k_ratio", "mu_ratio", "rho_ratio", "cp_ratio")
MULTIPHASE = ("", "mixture")
BLOCKS_V4 = ("R", "C", "T", "D", "P")
STAB_DEFAULT, STAB_C = 300, 3000

# SHA-256 of the three verified files as campaign V3 returned them (D-136)
SHA256_V3 = {
    "04_PROPERTY_CALCULATOR_CORRECTED.py":
        "8a5c6c6e4d6cc1efb848efe2a0f839f734664b9af41707dc587b66789626b764",
    "05_PROPERTY_MODELS_V3.py":
        "0d2d956982845f5ebf7795fb4e761d287fdf4d73502f20dcf318aae7c93f72dd",
    "06_PROPERTY_MODELS_V4.py":
        "77b1ae24cba05d6d86f12dc35c41d42bf3955289332bc69c2259f498284725cc",
}


def krieger_dougherty(phi_eff, intrinsic=KD_INTRINSIC, phi_max=KD_PHI_MAX):
    """mu_r = (1 - phi_eff/phi_max)^(-intrinsic * phi_max)."""
    if not 0.0 <= phi_eff < phi_max:
        raise ValueError("Krieger-Dougherty needs 0 <= phi_eff < phi_max, got %r" % phi_eff)
    return (1.0 - phi_eff / phi_max) ** (-intrinsic * phi_max)


def kd_agg3(phi):
    """Krieger-Dougherty with aggregates of three times the particle volume (phi_a = 3 phi).
    A SENSITIVITY ASSUMPTION, not a claim (see the module docstring)."""
    return krieger_dougherty(KD_AGG_FACTOR * phi)


MU_RULE_FUNCS = {"brinkman": brinkman, "kd_agg3": kd_agg3}


# ----------------------------------------------------------------------------
# 1. mu_rule_override
# ----------------------------------------------------------------------------
def _apply_mu_rule(out, rule, particle, phi, particle2, phi2, shape, mu_model_override, T_K):
    """Replace mu by the requested rule.  Written with the same operation order as 05
    (mu = mu_w(T) * mu_ratio; Pr = mu * cp / k), so 'brinkman' on a model_B sphere is 05."""
    rule = rule or ""
    if rule not in MU_RULES:
        raise ValueError("mu_rule_override must be one of %s, got %r" % (MU_RULES, rule))
    out = dict(out)
    out["mu_rule_override"] = rule
    if not rule:
        return out
    if particle in (None, "", "none", GENERIC) or phi <= 0.0:
        raise ValueError("mu_rule_override %r needs a real particle at phi > 0" % rule)
    if particle2 not in (None, "", "none") and (phi2 or 0.0) > 0.0:
        raise ValueError("mu_rule_override is for a single particle, not a hybrid")
    if (shape or "spheres") != "spheres":
        raise ValueError("mu_rule_override is for spheres only, got shape %r" % shape)
    if mu_model_override:
        raise ValueError("mu_rule_override and mu_model_override cannot both be set")
    mr = MU_RULE_FUNCS[rule](phi)
    mu = mu_w(T_K) * mr
    out.update(mu=mu, mu_ratio=mr, Pr=mu * out["cp"] / out["k"], mu_model="%s_OVERRIDE" % rule)
    return out


# ----------------------------------------------------------------------------
# 2. the generic fluid
# ----------------------------------------------------------------------------
def generic_properties(T_K, k_ratio=1.0, mu_ratio=1.0, rho_ratio=1.0, cp_ratio=1.0):
    """Water at T_K times four constant ratios.  At (1, 1, 1, 1) it is 05's water exactly."""
    kr, mr, rr, cr = float(k_ratio), float(mu_ratio), float(rho_ratio), float(cp_ratio)
    for nm, v in (("k_ratio", kr), ("mu_ratio", mr), ("rho_ratio", rr), ("cp_ratio", cr)):
        if not (v > 0.0 and math.isfinite(v)):
            raise ValueError("GENERIC %s must be a positive number, got %r" % (nm, v))
    rb, cb, kb, mb = rho_w(T_K), cp_w(T_K), k_w(T_K), mu_w(T_K)
    rho, cp, k, mu = rb * rr, cb * cr, kb * kr, mb * mr
    return dict(rho=rho, cp=cp, k=k, mu=mu, k_ratio=kr, mu_ratio=mr, rho_ratio=rr, cp_ratio=cr,
                Pr=mu * cp / k,
                k_model="generic_ratio_%.6g" % kr, mu_model="generic_ratio_%.6g" % mr,
                cp_rule="generic_ratio_%.6g" % cr, shape="n/a", m=None, psi=None,
                hybrid_blend="n/a", shape2="n/a", cp_rule_override="", mu_rule_override="")


def generic_ratios(r):
    """The four GENERIC ratios of a matrix row (empty cells are 1)."""
    out = {}
    for c in GENERIC_COLS:
        v = (r.get(c) or "").strip()
        out[c] = float(v) if v else 1.0
    return out


def is_generic(r):
    return (r.get("particle") or "").strip() == GENERIC


# ----------------------------------------------------------------------------
# THE ENTRY POINTS  (06's signatures, plus the V4 keywords)
# ----------------------------------------------------------------------------
def properties(model, particle, phi, T_bulk_K, dp_nm=40.0, shape="spheres",
               mu_model_override=None, particle2=None, phi2=0.0,
               hybrid_blend=DEFAULT_BLEND, cp_rule_override="", shape2=None,
               mu_rule_override="", generic=None):
    if particle == GENERIC:
        if (phi or 0.0) != 0.0 or particle2 not in (None, "", "none") or mu_rule_override \
                or cp_rule_override or mu_model_override:
            raise ValueError("GENERIC takes only its four ratios")
        return generic_properties(T_bulk_K, **(generic or {}))
    out = V4.properties(model, particle, phi, T_bulk_K, dp_nm, shape, mu_model_override,
                        particle2, phi2, hybrid_blend, cp_rule_override, shape2)
    return _apply_mu_rule(out, mu_rule_override, particle, phi, particle2, phi2, shape,
                          mu_model_override, T_bulk_K)


def _row_props(r, T_bulk_K):
    """06's _row_props, plus mu_rule_override and the GENERIC fluid.  A row without the
    V4 columns gives 06's numbers exactly (06's own function is called)."""
    T = eval_temperature(r, T_bulk_K)
    if is_generic(r):
        return generic_properties(T, **generic_ratios(r))
    out = V4._row_props(r, T_bulk_K)
    return _apply_mu_rule(out, (r.get("mu_rule_override") or "").strip(),
                          (r.get("particle") or "none"), float(r.get("phi") or 0.0),
                          (r.get("particle2") or None), float(r.get("phi2") or 0.0),
                          (r.get("shape") or "spheres"), (r.get("mu_model_override") or None), T)


# ----------------------------------------------------------------------------
# 3. block P: the mixture model's particle phase
# ----------------------------------------------------------------------------
def mixture_eligible(r):
    """Block P matches set B through the mixture's rules.  That needs a single spherical
    particle under model_B (mass-weighted cp) with no other override."""
    why = []
    if (r.get("prop_model") or "") != "model_B":
        why.append("prop_model must be model_B (set B, mass-weighted cp)")
    if is_generic(r) or (r.get("particle") or "none") in ("", "none"):
        why.append("needs a real particle")
    if (r.get("particle2") or "") or float(r.get("phi2") or 0.0) > 0.0:
        why.append("no hybrid")
    if (r.get("shape") or "spheres") != "spheres":
        why.append("spheres only")
    for c in ("mu_model_override", "cp_rule_override", "mu_rule_override"):
        if (r.get(c) or "").strip():
            why.append("%s must be empty" % c)
    if (r.get("basefluid") or "") != "variable":
        why.append("basefluid must be variable")
    return why


def mixture_phases(r, T_K):
    """(primary, particle) phase properties at T_K for Fluent's mixture model."""
    why = mixture_eligible(r)
    if why:
        raise ValueError("row %s cannot be a mixture row: %s" % (r.get("case_id"), "; ".join(why)))
    phi = float(r["phi"])
    nf = _row_props(r, T_K)
    P = PARTICLES[r["particle"]]
    prim = {"rho": rho_w(T_K), "cp": cp_w(T_K), "k": k_w(T_K), "mu": mu_w(T_K)}
    part = {"rho": P["rho"], "cp": P["cp"],
            "k": (nf["k"] - (1.0 - phi) * prim["k"]) / phi,
            "mu": (nf["mu"] - (1.0 - phi) * prim["mu"]) / phi}
    return prim, part, nf


def mixture_rules(phi, prim, part):
    """The four mixture rules (module docstring, item 3) applied to two phases."""
    rho_m = (1.0 - phi) * prim["rho"] + phi * part["rho"]
    cp_m = ((1.0 - phi) * prim["rho"] * prim["cp"] + phi * part["rho"] * part["cp"]) / rho_m
    k_m = (1.0 - phi) * prim["k"] + phi * part["k"]
    mu_m = (1.0 - phi) * prim["mu"] + phi * part["mu"]
    return {"rho": rho_m, "cp": cp_m, "k": k_m, "mu": mu_m}


def mixture_tables(r, lo=290.0, hi=340.0, n=51):
    """51-knot tables for the particle phase (k_eff, mu_eff) + its constant rho and cp, and
    the worst relative error of the mixture rules against set B over the knots."""
    step = (hi - lo) / (n - 1)
    k_t, mu_t, worst = [], [], {"rho": 0.0, "cp": 0.0, "k": 0.0, "mu": 0.0}
    phi = float(r["phi"])
    for i in range(n):
        T = lo + i * step
        prim, part, nf = mixture_phases(r, T)
        k_t.append((T, part["k"]))
        mu_t.append((T, part["mu"]))
        mix = mixture_rules(phi, prim, part)
        for q in worst:
            worst[q] = max(worst[q], abs(mix[q] / nf[q] - 1.0))
        if part["k"] <= 0.0 or part["mu"] <= 0.0:
            raise ValueError("negative effective particle property at %.1f K" % T)
    P = PARTICLES[r["particle"]]
    return {"phi": phi, "dp_m": float(r.get("dp_nm") or 40.0) * 1e-9, "rho": P["rho"],
            "cp": P["cp"], "k": k_t, "mu": mu_t, "rule_worst_rel": worst,
            "particle": r["particle"], "particle_status": P.get("status", "")}


# ============================================================================
#  SELF-VERIFICATION
# ============================================================================
def _chk(R, name, ok, detail=""):
    R.append(bool(ok))
    print("  [%s] %-72s %s" % ("PASS" if ok else "FAIL", name, detail))


def _rel(a, b):
    return abs(a - b) / max(abs(b), 1e-300)


def _max_rel(p, q, keys=("rho", "cp", "k", "mu")):
    return max(_rel(p[k], q[k]) for k in keys)


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _csv(path):
    if not os.path.exists(path):
        return None
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _load_matrix(path=None):
    path = os.path.abspath(path or os.path.join(PKG, "campaign", "campaign_matrix.csv"))
    return path, _csv(path)


def run_06_verify_on_v3_matrix(show=False):
    """06's cmd_verify() reads ../campaign/campaign_matrix.csv beside itself.  In the V4
    package that is the V4 matrix, which its CHECK 10 was not written for.  Run it against
    the V3 matrix it was written for, in a temporary copy of the V3 layout, without editing
    06: only its matrix loader is pointed elsewhere for the duration of the call."""
    ref = os.path.join(PKG, "reference")
    need = {"campaign/campaign_matrix.csv": os.path.join(ref, "V3_campaign_matrix.csv"),
            "campaign/mesh_md5.json": os.path.join(PKG, "campaign", "mesh_md5.json"),
            "reference/V2_ALL_RESULTS.csv": os.path.join(ref, "V2_ALL_RESULTS.csv")}
    missing = [v for v in need.values() if not os.path.exists(v)]
    if missing:
        return 1, "missing %s" % missing, ""
    tmp = tempfile.mkdtemp(prefix="v5_06check_")
    orig = V4._load_matrix
    buf = io.StringIO()
    try:
        for dst, src in need.items():
            d = os.path.join(tmp, *dst.split("/"))
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copyfile(src, d)
        target = os.path.join(tmp, "campaign", "campaign_matrix.csv")
        V4._load_matrix = lambda path=None: orig(path or target)
        with contextlib.redirect_stdout(buf):
            rc = V4.cmd_verify()
    finally:
        V4._load_matrix = orig
        shutil.rmtree(tmp, ignore_errors=True)
    text = buf.getvalue()
    tail = [l.strip() for l in text.splitlines() if "checks passed" in l]
    if show:
        print(text)
    return rc, (tail[-1] if tail else "no summary line"), text


def cmd_verify(show_06=False):
    print("=" * 112)
    print("SELF-VERIFICATION  --  07_PROPERTY_MODELS_V5.py  (campaign V4)")
    print("=" * 112)
    R = []

    print("\nCHECK 0  --  06's own verify (69 checks) against the V3 matrix it was written for")
    rc, tail, text = run_06_verify_on_v3_matrix(show_06)
    _chk(R, "06_PROPERTY_MODELS_V4.cmd_verify() returns 0 on reference/V3_campaign_matrix.csv",
         rc == 0, tail)
    if rc != 0:
        for l in text.splitlines():
            if "[FAIL]" in l:
                print("      " + l.strip())

    print("\nCHECK 1  --  04, 05 and 06 are byte-identical to what campaign V3 returned (D-136)")
    for f, want in SHA256_V3.items():
        p = os.path.join(HERE, f)
        got = _sha256(p) if os.path.exists(p) else "missing"
        _chk(R, "%s SHA-256" % f, got == want, got[:16])

    print("\nCHECK 2  --  kd_agg3 against the brief's values and against the formula written out")
    brief = {0.01: 1.080, 0.02: 1.171, 0.05: 1.539, 0.10: 2.818, 0.15: 7.844}
    for phi, want in brief.items():
        got = kd_agg3(phi)
        hand = (1.0 - 3.0 * phi / 0.605) ** (-2.5 * 0.605)
        _chk(R, "kd_agg3(%.2f) = %.3f (brief) and = the hand formula" % (phi, want),
             abs(got - want) <= 5e-4 and _rel(got, hand) <= 1e-14, "%.6f" % got)
    _chk(R, "kd_agg3(0) = 1 exactly", kd_agg3(0.0) == 1.0, "%r" % kd_agg3(0.0))
    try:
        kd_agg3(0.25)
        raised = False
    except ValueError:
        raised = True
    _chk(R, "kd_agg3 refuses phi_a >= phi_m (phi = 0.25 -> phi_a = 0.75)", raised)

    print("\nCHECK 3  --  Brinkman, and the brinkman override on a model_B sphere IS 06")
    b = brinkman(0.006)
    _chk(R, "Brinkman at 0.6 % = 1.015159", abs(b - 1.015159) <= 5e-7, "%.9f" % b)
    worst = 0.0
    for phi in (0.006, 0.01, 0.02, 0.05, 0.10, 0.15):
        for T in (290.0, 299.3313, 318.5, 340.0):
            a = properties("model_B", "TiO2", phi, T, mu_rule_override="brinkman")
            c = V4.properties("model_B", "TiO2", phi, T)
            worst = max(worst, _max_rel(a, c, ("rho", "cp", "k", "mu", "Pr")))
    _chk(R, "model_B TiO2 + brinkman override == 06, 6 phi x 4 T (rho cp k mu Pr)",
         worst == 0.0, "max rel diff %.1e" % worst)

    print("\nCHECK 4  --  the kd_agg3 override changes mu only")
    worst_other, worst_mu = 0.0, 0.0
    for phi in (0.01, 0.02, 0.05, 0.10, 0.15):
        for T in (290.0, 305.0, 340.0):
            a = properties("model_B", "TiO2", phi, T, mu_rule_override="kd_agg3")
            c = V4.properties("model_B", "TiO2", phi, T)
            worst_other = max(worst_other, _max_rel(a, c, ("rho", "cp", "k")))
            worst_mu = max(worst_mu, _rel(a["mu"], mu_w(T) * kd_agg3(phi)))
    _chk(R, "kd_agg3: rho, cp, k identical to 06 (5 phi x 3 T)", worst_other == 0.0,
         "max rel diff %.1e" % worst_other)
    _chk(R, "kd_agg3: mu = mu_w(T) x kd_agg3(phi) (5 phi x 3 T)", worst_mu <= 1e-15,
         "max rel diff %.1e" % worst_mu)

    print("\nCHECK 5  --  an empty override is 06; the override refuses what it is not for")
    rows = [dict(prop_model=m, particle=pk, phi=str(ph), dp_nm="40", shape=sh,
                 mu_model_override="", particle2=p2, phi2=str(ph2), basefluid="variable",
                 T_nf_in_K="295.15", hybrid_blend=hb, shape2=s2, cp_rule_override="")
            for m, pk, ph, sh, p2, ph2, hb, s2 in (
                ("model_A", "TiO2", 0.006, "spheres", "", 0, "", ""),
                ("model_B", "TiO2", 0.05, "spheres", "", 0, "", ""),
                ("model_B", "PALM_ASH", 0.006, "bricks", "", 0, "", ""),
                ("model_B", "PALM_ASH", 0.003, "bricks", "TiO2", 0.003, "total_phi", "spheres"),
                ("as_published", "CuO", 0.05, "spheres", "", 0, "", ""),
                ("model_B", "", 0.0, "spheres", "", 0, "", ""))]
    w = max(_max_rel(_row_props(r, T), V4._row_props(r, T), ("rho", "cp", "k", "mu", "Pr"))
            for r in rows for T in (292.0, 300.0, 331.0))
    _chk(R, "rows without V4 columns give 06's numbers exactly (6 fluids x 3 T)", w == 0.0,
         "max rel diff %.1e" % w)
    bad = 0
    for kw in (dict(particle="TiO2", phi=0.003, particle2="PALM_ASH", phi2=0.003),
               dict(particle="PALM_ASH", phi=0.006, shape="bricks"),
               dict(particle="none", phi=0.0)):
        try:
            properties("model_B", kw.pop("particle"), kw.pop("phi"), 300.0,
                       mu_rule_override="kd_agg3", **kw)
        except ValueError:
            bad += 1
    _chk(R, "mu_rule_override refuses a hybrid, a non-sphere and plain water", bad == 3,
         "%d of 3 refused" % bad)

    print("\nCHECK 6  --  the GENERIC fluid")
    T51 = [290.0 + i for i in range(51)]
    w = max(_max_rel(generic_properties(T), V3.properties("model_B", "none", 0.0, T),
                     ("rho", "cp", "k", "mu", "Pr")) for T in T51)
    _chk(R, "GENERIC(1,1,1,1) == water (05) at all 51 knots, to 1e-12", w <= 1e-12,
         "max rel diff %.1e" % w)
    g = dict(k_ratio=1.4, mu_ratio=3.0, rho_ratio=1.0, cp_ratio=1.0)
    w = 0.0
    for T in T51:
        p = generic_properties(T, **g)
        w = max(w, _rel(p["k"], k_w(T) * 1.4), _rel(p["mu"], mu_w(T) * 3.0),
                _rel(p["rho"], rho_w(T)), _rel(p["cp"], cp_w(T)),
                _rel(p["Pr"], 3.0 / 1.4 * mu_w(T) * cp_w(T) / k_w(T)))
    _chk(R, "GENERIC(1.4, 3.0, 1, 1): each property = water x its ratio at 51 knots",
         w <= 1e-15, "max rel diff %.1e" % w)
    row = {"particle": GENERIC, "k_ratio": "1.2", "mu_ratio": "1.5", "rho_ratio": "",
           "cp_ratio": "1", "basefluid": "variable", "T_nf_in_K": "295.15"}
    p = _row_props(row, 310.0)
    _chk(R, "a GENERIC row reads its ratios (empty = 1)",
         (p["k_ratio"], p["mu_ratio"], p["rho_ratio"], p["cp_ratio"]) == (1.2, 1.5, 1.0, 1.0))
    try:
        generic_properties(300.0, k_ratio=0.0)
        raised = False
    except ValueError:
        raised = True
    _chk(R, "GENERIC refuses a zero ratio", raised)

    print("\nCHECK 7  --  block P: the mixture rules rebuild set B at every knot")
    for phi in (0.006, 0.05):
        r = dict(case_id="check", prop_model="model_B", particle="TiO2", phi=str(phi),
                 dp_nm="40", shape="spheres", mu_model_override="", particle2="", phi2="0",
                 basefluid="variable", T_nf_in_K="295.15")
        mt = mixture_tables(r)
        for q in ("rho", "cp", "k", "mu"):
            _chk(R, "TiO2 %.1f %%: mixture %s rule == set B at 51 knots (1e-12)" % (100 * phi, q),
                 mt["rule_worst_rel"][q] <= 1e-12, "worst %.1e" % mt["rule_worst_rel"][q])
        k300 = [v for T, v in mt["k"] if abs(T - 300.0) < 1e-9][0]
        mu300 = [v for T, v in mt["mu"] if abs(T - 300.0) < 1e-9][0]
        print("       phi %.3f at 300 K: k_p,eff %.6f W/m.K (TiO2 k_p %.1f), mu_p,eff = %.6f x mu_w"
              % (phi, k300, PARTICLES["TiO2"]["k"], mu300 / mu_w(300.0)))
    bad = 0
    for mod in (dict(prop_model="model_A"), dict(shape="bricks"), dict(mu_rule_override="kd_agg3"),
                dict(particle2="PALM_ASH", phi2="0.003"), dict(basefluid="frozen")):
        r = dict(case_id="x", prop_model="model_B", particle="TiO2", phi="0.006", dp_nm="40",
                 shape="spheres", mu_model_override="", particle2="", phi2="0",
                 basefluid="variable", T_nf_in_K="295.15")
        r.update(mod)
        bad += 1 if mixture_eligible(r) else 0
    _chk(R, "a mixture row must be model_B, spheres, single particle, variable, no override",
         bad == 5, "%d of 5 refused" % bad)

    print("\nCHECK 8  --  EVERY ROW OF THE V4 MATRIX RESOLVES, and each block is what the brief says")
    path, rows = _load_matrix()
    if rows is None:
        _chk(R, "campaign matrix found", False, path)
    else:
        _verify_matrix(R, path, rows)

    print("\n" + "=" * 112)
    n_ok, n = sum(1 for x in R if x), len(R)
    print("%d / %d checks passed   (plus 06's %s, counted above as one)" % (n_ok, n, tail))
    print("=" * 112)
    return 0 if n_ok == n else 1


def _verify_matrix(R, path, rows):
    ref = os.path.join(PKG, "reference")
    v2 = {r["case_id"]: r for r in (_csv(os.path.join(ref, "V2_ALL_RESULTS.csv")) or [])}
    v3 = {r["case_id"]: r for r in (_csv(os.path.join(ref, "V3_ALL_RESULTS.csv")) or [])}
    v3m = {r["case_id"]: r for r in (_csv(os.path.join(ref, "V3_campaign_matrix.csv")) or [])}
    reg_p = os.path.join(os.path.dirname(path), "mesh_md5.json")
    reg = json.load(open(reg_p, encoding="utf-8")) if os.path.exists(reg_p) else {}
    ids = [r["case_id"] for r in rows]
    by = {}
    for r in rows:
        by.setdefault(r["block"], []).append(r)
    _chk(R, "case_id unique, no dots or spaces",
         len(set(ids)) == len(ids) and not any(("." in i or " " in i) for i in ids),
         "%d rows" % len(ids))
    counts = {b: len(by.get(b, [])) for b in BLOCKS_V4}
    _chk(R, "blocks R 3, C 4, T 50, D 70, P 4 (131 rows)",
         counts == {"R": 3, "C": 4, "T": 50, "D": 70, "P": 4} and len(rows) == 131,
         ", ".join("%s %d" % kv for kv in counts.items()))
    for b in BLOCKS_V4:
        bad = []
        for r in by.get(b, []):
            try:
                assert r["basefluid"] in BASEFLUIDS, "basefluid %r" % r["basefluid"]
                assert (r.get("hybrid_blend") or "") in ("",) + BLENDS, "blend"
                assert (r.get("cp_rule_override") or "") in CP_OVERRIDES, "cp override"
                assert (r.get("mu_rule_override") or "") in MU_RULES, "mu rule"
                assert (r.get("multiphase") or "") in MULTIPHASE, "multiphase"
                assert r["mesh"] in reg, "mesh %s not in mesh_md5.json" % r["mesh"]
                md = mdot_override(r)
                assert md is None or 1e-4 < md < 0.1, "mdot_override %r" % md
                fb = r.get("flow_basis") or "fixed_Re"
                assert fb in FLOW_BASES, "flow_basis %r" % fb
                assert (md is None) == (fb == "fixed_Re"), "flow_basis vs mdot_override"
                si = int(r.get("stability_iters") or 0)
                assert si == (STAB_C if b == "C" else STAB_DEFAULT), "stability_iters %r" % si
                for T in (float(r["T_bulk_seed_K"]), 290.0, 340.0):
                    pr = _row_props(r, T)
                    for key in ("rho", "cp", "k", "mu"):
                        assert pr[key] > 0 and math.isfinite(pr[key]), key
                if (r.get("multiphase") or "") == "mixture":
                    mt = mixture_tables(r)
                    assert max(mt["rule_worst_rel"].values()) <= 1e-12, "mixture rules"
                if (r.get("particle2") or ""):
                    assert r.get("hybrid_blend") in BLENDS, "hybrid row without a blend"
                src = r.get("ref_source") or ""
                if r.get("ref_case_id"):
                    pool = {"V2": v2, "V3": v3, "V4": {x["case_id"]: x for x in rows}}.get(src)
                    assert pool is not None and r["ref_case_id"] in pool, \
                        "ref %s (%s) not found" % (r["ref_case_id"], src)
            except Exception as exc:                          # noqa: BLE001
                bad.append("%s: %s" % (r["case_id"], exc))
        _chk(R, "block %s: %2d rows resolve (props at seed, 290, 340 K; columns; refs)"
             % (b, len(by.get(b, []))), by.get(b) and not bad, "; ".join(bad[:3]))

    # priorities: R 0; C and T 1 (never cut); D 1 (water check) / 2 / 3 (mu_r = 1.5); P 3.
    # (D's mu_r = 6.0 rows are priority 2; the cut takes them by name with the mu_r = 1.5 rows)
    def want_pri(r):
        if r["block"] == "R":
            return "0"
        if r["block"] in ("C", "T"):
            return "1"
        if r["block"] == "P":
            return "3"
        g = generic_ratios(r)
        if g["k_ratio"] == 1.0 and g["mu_ratio"] == 1.0:
            return "1"
        return "3" if g["mu_ratio"] == 1.5 else "2"
    _chk(R, "priority: R 0; C, T and the 5 D water rows 1; D 2; D mu_r 1.5 and P 3 (the cut)",
         all(r["priority"] == want_pri(r) for r in rows))

    # R rows: the same inputs as their twins (V2 matrix for R0/R1, V3 matrix for R2)
    v2m = {}
    v2m_p = os.path.join(ref, "V2_campaign_matrix.csv")
    if os.path.exists(v2m_p):
        v2m = {x["case_id"]: x for x in _csv(v2m_p)}
    ok, detail = True, []
    for r in by.get("R", []) + [x for x in by.get("C", []) if x["fluid"] == "water"]:
        twin = r.get("v3_twin_case_id") or r.get("v2_twin_case_id")
        t = v3m.get(twin) or v2m.get(twin) or v3.get(twin) or v2.get(twin)
        if t is None:
            ok = False
            detail.append("%s: twin %s not found" % (r["case_id"], twin))
            continue
        tr = dict(t)
        tr.setdefault("T_bulk_seed_K", r["T_bulk_seed_K"])
        for T in (float(r["T_bulk_seed_K"]), 300.0, 320.0):
            if _max_rel(_row_props(r, T), V4._row_props(tr, T)) != 0.0:
                ok = False
                detail.append("%s differs from %s at %.1f K" % (r["case_id"], twin, T))
        for c in ("T_bulk_seed_K", "mesh", "bore_m", "outer_wall", "T_hw_in_K", "Re_inner",
                  "Re_annulus", "basefluid", "prop_model"):
            tv = t.get(c) if c in t else t.get({"Re_inner": "Re"}.get(c, c))
            if tv is not None and str(tv) != str(r[c]):
                ok = False
                detail.append("%s %s %s vs twin %s" % (r["case_id"], c, r[c], tv))
    _chk(R, "R rows and the C water row: inputs identical to their V2/V3 twins", ok,
         "; ".join(detail[:2]))

    # C hybrid rows: the V3 row, block renamed, same flow string
    ok, detail = True, []
    for r in [x for x in by.get("C", []) if x["fluid"] != "water"]:
        t = v3m.get(r.get("v3_twin_case_id") or "")
        if not t:
            ok = False
            detail.append("%s: no V3 twin" % r["case_id"])
            continue
        for c in ("mdot_override_kg_s", "flow_basis", "prop_model", "particle", "phi",
                  "particle2", "phi2", "shape", "shape2", "hybrid_blend", "dp_nm",
                  "T_bulk_seed_K", "mesh", "outer_wall", "Re_inner"):
            if t.get(c) != r.get(c):
                ok = False
                detail.append("%s %s %r vs V3 %r" % (r["case_id"], c, r.get(c), t.get(c)))
    _chk(R, "C hybrid rows: every input column equal to the V3 row (flow string included)",
         ok, "; ".join(detail[:2]))

    # T and D flows: rho_nf(295.15)/rho_w(295.15) x V2 water's mdot
    rw = rho_w(TABLE2_T_K)
    worst, n = 0.0, 0
    for r in by.get("T", []) + by.get("D", []):
        w = v2.get(r["ref_case_id"])
        if not w:
            worst = 1.0
            continue
        rho_nf = _row_props(dict(r, basefluid="frozen_inlet"), 0.0)["rho"]
        worst = max(worst, _rel(mdot_override(r), rho_nf / rw * float(w["mdot_nf"])))
        n += 1
    _chk(R, "T and D rows: mdot = rho_nf(295.15 K)/rho_w(295.15 K) x V2 water mdot",
         n == 120 and worst < 1e-10, "%d rows, worst %.1e (the V2 CSV keeps 12 digits)"
         % (n, worst))
    _chk(R, "D rows (rho_r = 1): mdot equals V2 water's mdot (12-digit CSV)", all(
        abs(mdot_override(r) / float(v2[r["ref_case_id"]]["mdot_nf"]) - 1.0) < 1e-10
        for r in by.get("D", []) if r["ref_case_id"] in v2) and bool(by.get("D")))

    # D: the water rows reproduce water exactly; the rho_r = cp_r = 1 isolation holds
    ok = True
    for r in by.get("D", []):
        g = generic_ratios(r)
        if g["rho_ratio"] != 1.0 or g["cp_ratio"] != 1.0 or not is_generic(r):
            ok = False
        if g["k_ratio"] == 1.0 and g["mu_ratio"] == 1.0:
            for T in (295.15, 305.0, 330.0):
                if _max_rel(_row_props(r, T), V3.properties("model_B", "none", 0.0, T)) != 0.0:
                    ok = False
    grid = sorted({(generic_ratios(r)["k_ratio"], generic_ratios(r)["mu_ratio"])
                   for r in by.get("D", [])})
    want_grid = sorted([(k, m) for k in (1.0, 1.1, 1.2, 1.4) for m in (1.0, 1.5, 3.0)]
                       + [(1.2, 6.0), (1.4, 6.0)])
    _chk(R, "D: GENERIC, rho_r = cp_r = 1; {1,1.1,1.2,1.4} x {1,1.5,3} + (1.2, 6), (1.4, 6); water exact",
         ok and grid == want_grid,
         "%d (k_r, mu_r) pairs" % len(grid))

    # T: the grid, and set B otherwise
    tg = sorted({(float(r["phi"]), r["mu_rule_override"], int(r["Re_inner"])) for r in by.get("T", [])})
    want = sorted((p, m, Re) for p in (0.01, 0.02, 0.05, 0.10, 0.15)
                  for m in ("brinkman", "kd_agg3") for Re in (400, 800, 1200, 1600, 2000))
    t_ok = tg == want and all(r["prop_model"] == "model_B" and r["particle"] == "TiO2"
                              and r["shape"] == "spheres" and r["set"] == "rig"
                              and r["prop_status"] == "SENSITIVITY" for r in by.get("T", []))
    _chk(R, "T: TiO2 set B, phi {1,2,5,10,15 %} x {brinkman, kd_agg3} x 5 flows, SENSITIVITY",
         t_ok, "%d distinct rows" % len(tg))

    # P: mixture rows with their single-phase V2 twins
    p_ok = all((r.get("multiphase") == "mixture" and not mixture_eligible(r)
                and r["ref_case_id"] in v2 and r["ref_source"] == "V2"
                and r["prop_status"] == "ROBUSTNESS-CHECK") for r in by.get("P", []))
    _chk(R, "P: 4 mixture rows, model_B TiO2 spheres, each paired with its V2 single-phase twin",
         p_ok and len(by.get("P", [])) == 4)
    print("       %d rows in total: %s" % (len(rows), ", ".join(
        "%s %d" % (b, len(by.get(b, []))) for b in BLOCKS_V4)))


# ============================================================================
#  --case
# ============================================================================
def cmd_case(case_id):
    path, rows = _load_matrix()
    if rows is None:
        sys.exit("FATAL: campaign matrix not found at %s" % path)
    hit = [r for r in rows if r["case_id"] == case_id]
    if not hit:
        sys.exit("No such case_id: %s   (matrix: %s)" % (case_id, path))
    r = hit[0]
    T_seed = float(r["T_bulk_seed_K"])
    pr = _row_props(r, T_seed)
    md = mdot_override(r)
    print("=" * 88)
    print("CASE  %s" % case_id)
    print("=" * 88)
    for k in ("block", "set", "fluid", "particle", "phi", "particle2", "phi2", "shape", "shape2",
              "dp_nm", "prop_model", "mu_model_override", "mu_rule_override", "hybrid_blend",
              "cp_rule_override", "k_ratio", "mu_ratio", "rho_ratio", "cp_ratio", "multiphase",
              "basefluid", "Re_inner", "mdot_override_kg_s", "flow_basis", "stability_iters",
              "T_nf_in_K", "T_hw_in_K", "mesh", "outer_wall", "export_tier", "prop_status",
              "priority", "v2_twin_case_id", "v3_twin_case_id", "ref_case_id", "ref_source"):
        print("  %-20s %s" % (k, r.get(k, "")))
    print("-" * 88)
    print("  SEED bulk temperature  %.4f K   (pass 1 only; pass 2 uses the solved bulk)" % T_seed)
    print("  k model   %s" % pr["k_model"])
    print("  mu model  %s" % pr["mu_model"])
    print("  cp rule   %s" % pr["cp_rule"])
    print("-" * 88)
    print("  FLUENT INPUTS  (the nanofluid, or the mixture it must equal)")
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
    if (r.get("multiphase") or "") == "mixture":
        prim, part, _ = mixture_phases(r, T_seed)
        mt = mixture_tables(r)
        print("-" * 88)
        print("  BLOCK P: Fluent MIXTURE model, phase properties at the seed temperature")
        print("    primary  (water)  rho %.6f  cp %.4f  k %.8f  mu %.6e" % (
            prim["rho"], prim["cp"], prim["k"], prim["mu"]))
        print("    particle (%s eff) rho %.1f  cp %.1f  k_eff %.8f  mu_eff %.6e  d_p %.3g m" % (
            r["particle"], part["rho"], part["cp"], part["k"], part["mu"], mt["dp_m"]))
        print("    mixture rules vs set B, worst over 51 knots: %s" % ", ".join(
            "%s %.1e" % kv for kv in mt["rule_worst_rel"].items()))
    print("=" * 88)
    if r["basefluid"] == "variable":
        print("  NOTE: basefluid = variable -- these are the SEED numbers; Fluent gets 51-knot tables.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="V4 property models plus the campaign-V4 additions.")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--show-06", action="store_true", help="with --verify: print 06's full output")
    ap.add_argument("--case", metavar="CASE_ID")
    a = ap.parse_args()
    if a.verify:
        return cmd_verify(a.show_06)
    if a.case:
        return cmd_case(a.case)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
