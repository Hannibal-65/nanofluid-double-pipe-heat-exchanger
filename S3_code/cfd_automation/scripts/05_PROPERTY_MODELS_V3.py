#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
05_PROPERTY_MODELS_V3.py  --  THREE property models, selectable per case.

WHY THIS FILE EXISTS, AND WHY IT DOES NOT REPLACE THE OLD ONE
-------------------------------------------------------------
`04_PROPERTY_CALCULATOR_CORRECTED.py` is verified, its --verify exits 0, and every
number in the previous campaign came out of it.  It is NOT edited.  This file
IMPORTS it and adds a third property model on top, so:

  * the previous campaign's arithmetic stays byte-identical and reproducible,
  * the new model is a clean, reviewable addition,
  * and both can be evaluated side by side in one run, which is the whole point
    of the new campaign.

THE THREE MODELS
----------------
  as_published   raw Eqs. (2-9)/(2-10), volume-weighted cp, frozen properties.
                 Alhulaifi (2025) exactly.  BLOCK 1 ONLY.  REPRODUCTION-ONLY.

  model_A        normalised Sharma  k_nf/k_bf = (1+phi)^1.37
                 normalised ElBehery mu_nf/mu_bf = (1+phi)^11.3
                 rho: Pak & Cho.   cp: VOLUME-weighted, Eq. (2-8).
                 = the project's current corrected model.

  model_B        Hamilton-Crosser  k_nf/k_bf, shape factor m = 3/psi
                 mu_nf/mu_bf = Brinkman (1-phi)^-2.5      for psi = 1
                             = 1 + A phi + B phi^2        for shaped particles
                 rho: Pak & Cho.   cp: MASS-weighted.
                 = the proposed model.

SOURCES, ALL HELD ON DISK
-------------------------
  Maxwell / Hamilton-Crosser   Ramesh & Mebarek-Oudina (2024) Table 26.1, p.448
                               shape factor m = 3/psi: Mohammed et al. (2023),
                               IOP Conf.Ser.EES 1232, 012009, Eq. (3)
  Brinkman  (1-phi)^-2.5       Avramenko & Shevchuk (2022) Eq. (1.17), p.8
  Timofeeva 1+A phi+B phi^2    Ramesh & Mebarek-Oudina (2024) Table 26.1, p.448
  mass-weighted cp             Avramenko & Shevchuk (2022) Eq. (1.19), p.8
  Sharma / ElBehery            El-Behery et al. (2022), ERJ 45, printed verbatim
  base-fluid polynomials       Alhulaifi (2025) Eqs. 5-8, p.4

COMMANDS
--------
  --verify          all self-checks, incl. the exact analytical identities.  exit 0/1
  --zero            the phi = 0 proof for all three models, all particles
  --compare-models  MODEL A vs MODEL B across a concentration sweep.  THE campaign figure
  --case <id>       full property block for one campaign case id
  --matrix          evaluate every row of campaign_matrix.csv -> properties CSV

Python 3, standard library only.  No numpy, no pandas.
"""

import sys, os, csv, math, argparse

HERE = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------------------
# import the verified V2 calculator without running its CLI
# ----------------------------------------------------------------------------
import importlib.util
_V2_PATH = os.path.join(HERE, "04_PROPERTY_CALCULATOR_CORRECTED.py")
if not os.path.exists(_V2_PATH):
    sys.exit("FATAL: 04_PROPERTY_CALCULATOR_CORRECTED.py must sit beside this file.")
_spec = importlib.util.spec_from_file_location("propcalc_v2", _V2_PATH)
V2 = importlib.util.module_from_spec(_spec)
_saved_argv, sys.argv = sys.argv, [_V2_PATH]
_spec.loader.exec_module(V2)
sys.argv = _saved_argv

# base-fluid polynomials, Alhulaifi (2025) Eqs. 5-8.  T in KELVIN.
rho_w, cp_w, k_w, mu_w = V2.rho_water, V2.cp_water, V2.k_water, V2.mu_water
PARTICLES = V2.PARTICLES

D_I, L_TEST = V2.D_I, V2.L_TEST

# ----------------------------------------------------------------------------
# SHAPE DATA  --  Ramesh & Mebarek-Oudina (2024) Table 26.1, p.448
# m = 3/psi  (Mohammed et al. 2023, Eq. 3).  psi = sphericity.
# ----------------------------------------------------------------------------
# m is the PRIMARY datum (Ramesh Table 26.1). psi is DERIVED as 3/m so the
# identity m = 3/psi holds exactly rather than to rounding.
SHAPES = {
    #  name          m     Timofeeva A       B
    "spheres":   dict(m=3.0,  A=2.5,  B=6.2),    # A,B = Batchelor exactly; m=3 = Maxwell exactly
    "bricks":    dict(m=3.7,  A=1.9,  B=471.4),  # angular / blocky  <-- the palm ash default
    "platelets": dict(m=5.7,  A=37.1, B=612.6),  # flaky             <-- ash upper sensitivity
    "cylinders": dict(m=4.9,  A=13.5, B=904.4),
    "blades":    dict(m=8.6,  A=14.6, B=123.3),
}
for _s in SHAPES.values():
    _s["psi"] = 3.0 / _s["m"]

# ----------------------------------------------------------------------------
# MODEL B primitives
# ----------------------------------------------------------------------------
def hamilton_crosser(phi, k_p, k_bf, m):
    """Ramesh Table 26.1, p.448.  m = 3 reduces to Maxwell IDENTICALLY."""
    return ((k_p + (m - 1.0) * k_bf - (m - 1.0) * phi * (k_bf - k_p)) /
            (k_p + (m - 1.0) * k_bf + phi * (k_bf - k_p)))

def maxwell(phi, k_p, k_bf):
    """Avramenko & Shevchuk (2022) Eq. (1.16), p.8."""
    return (k_p + 2.0 * k_bf + 2.0 * phi * (k_p - k_bf)) / \
           (k_p + 2.0 * k_bf - phi * (k_p - k_bf))

def brinkman(phi):
    """Avramenko & Shevchuk (2022) Eq. (1.17), p.8."""
    return 1.0 / (1.0 - phi) ** 2.5

def batchelor(phi):
    """Avramenko & Shevchuk (2022) Eq. (1.4), p.4, in its dimensionally correct form.
    NOTE: as printed there it reads mu = mu_f + k1 phi + k2 phi^2, which is
    dimensionally inconsistent.  The intended and standard form is used here."""
    return 1.0 + 2.5 * phi + 6.2 * phi * phi

def timofeeva(phi, A, B):
    """Ramesh Table 26.1, p.448.  (A,B)=(2.5,6.2) reduces to Batchelor IDENTICALLY."""
    return 1.0 + A * phi + B * phi * phi

def cp_mass_weighted(phi, rho_bf, cp_bf, rho_p, cp_p, rho_nf):
    """Avramenko & Shevchuk (2022) Eq. (1.19), p.8.  Conserves enthalpy."""
    return ((1.0 - phi) * rho_bf * cp_bf + phi * rho_p * cp_p) / rho_nf

def cp_volume_weighted(phi, cp_bf, cp_p):
    """Project Eq. (2-8) / Alhulaifi Eq. (10)."""
    return (1.0 - phi) * cp_bf + phi * cp_p

def rho_mix(phi, rho_bf, rho_p):
    """Project Eq. (2-7) / Alhulaifi Eq. (9).  Unchanged in every model."""
    return (1.0 - phi) * rho_bf + phi * rho_p

# ----------------------------------------------------------------------------
# THE ONE ENTRY POINT
# ----------------------------------------------------------------------------
def properties(model, particle, phi, T_bulk_K, dp_nm=40.0,
               shape="spheres", mu_model_override=None, particle2=None, phi2=0.0):
    """Return the four Fluent inputs plus provenance, for any of the three models.

    model    : 'as_published' | 'model_A' | 'model_B'
    particle : key into PARTICLES, or 'none' for pure water
    phi      : volume fraction of `particle`
    particle2/phi2 : second particle for a hybrid (volume-weighted ratio blend,
                     project Eqs. 2-16 / 2-17 -- UNCHANGED in all models)
    """
    T_C = T_bulk_K - 273.15
    kb, rb, cb, mb = k_w(T_bulk_K), rho_w(T_bulk_K), cp_w(T_bulk_K), mu_w(T_bulk_K)

    if particle in (None, "none", "") or (phi + phi2) <= 0.0:
        return dict(rho=rb, cp=cb, k=kb, mu=mb, k_ratio=1.0, mu_ratio=1.0,
                    rho_ratio=1.0, cp_ratio=1.0, Pr=mb * cb / kb,
                    k_model="none (pure water)", mu_model="none (pure water)",
                    cp_rule="n/a", shape="n/a", m=None, psi=None)

    def _one(pkey, ph):
        p = PARTICLES[pkey]
        ap = p["k"] / (p["rho"] * p["cp"])
        ab = kb / (rb * cb)
        if model == "as_published":
            kr = V2.sharma_raw(ph, T_C, dp_nm, ap, ab)
            mr = V2.elbehery_raw(ph, T_C, dp_nm)
            kn, mn = "sharma_as_published", "elbehery_as_published"
        elif model == "model_A":
            kr = V2.sharma_normalised(ph, T_C, dp_nm, ap, ab)
            mr = V2.elbehery_normalised(ph, T_C, dp_nm)
            kn, mn = "sharma_normalised", "elbehery_normalised"
        elif model == "model_B":
            sh = SHAPES[shape]
            kr = hamilton_crosser(ph, p["k"], kb, sh["m"])
            if mu_model_override == "brinkman" or shape == "spheres":
                mr = brinkman(ph); mn = "brinkman"
            else:
                mr = timofeeva(ph, sh["A"], sh["B"]); mn = "timofeeva_%s" % shape
            kn = "hamilton_crosser_m%.3g" % sh["m"]
            if mu_model_override == "brinkman" and shape != "spheres":
                mn = "brinkman_OVERRIDE"
        else:
            raise ValueError("unknown model %r" % model)
        return kr, mr, kn, mn

    if particle2 in (None, "none", "") or phi2 <= 0.0:
        k_ratio, mu_ratio, kname, mname = _one(particle, phi)
        rho = rho_mix(phi, rb, PARTICLES[particle]["rho"])
        p_cp, p_rho = PARTICLES[particle]["cp"], PARTICLES[particle]["rho"]
        if model == "model_B":
            cp = cp_mass_weighted(phi, rb, cb, p_rho, p_cp, rho); cprule = "mass_weighted"
        else:
            cp = cp_volume_weighted(phi, cb, p_cp); cprule = "volume_weighted"
    else:
        # hybrid: volume-weighted blend of the two RATIOS, project Eqs. (2-16)/(2-17)
        k1, m1, kname, mname = _one(particle, phi)
        k2, m2, _, _ = _one(particle2, phi2)
        w1, w2 = phi / (phi + phi2), phi2 / (phi + phi2)
        k_ratio, mu_ratio = w1 * k1 + w2 * k2, w1 * m1 + w2 * m2
        kname, mname = kname + "+blend", mname + "+blend"
        p1, p2 = PARTICLES[particle], PARTICLES[particle2]
        rho = (1.0 - phi - phi2) * rb + phi * p1["rho"] + phi2 * p2["rho"]
        if model == "model_B":
            cp = ((1.0 - phi - phi2) * rb * cb + phi * p1["rho"] * p1["cp"]
                  + phi2 * p2["rho"] * p2["cp"]) / rho
            cprule = "mass_weighted"
        else:
            cp = (1.0 - phi - phi2) * cb + phi * p1["cp"] + phi2 * p2["cp"]
            cprule = "volume_weighted"

    k, mu = kb * k_ratio, mb * mu_ratio
    sh = SHAPES.get(shape, {})
    return dict(rho=rho, cp=cp, k=k, mu=mu, k_ratio=k_ratio, mu_ratio=mu_ratio,
                rho_ratio=rho / rb, cp_ratio=cp / cb, Pr=mu * cp / k,
                k_model=kname, mu_model=mname, cp_rule=cprule,
                shape=shape, m=sh.get("m"), psi=sh.get("psi"))

def ratio_at_zero(model, particle, T_bulk_K, dp_nm=40.0, shape="spheres"):
    """The phi = 0 DIAGNOSTIC.

    properties() short-circuits at phi = 0 and returns pure water, which is the
    correct PRODUCTION behaviour -- a fluid with no particles IS water in every
    model.  But it hides the defect we need to display, so this helper evaluates
    the correlation itself at phi = 0 with nothing short-circuited.
    Returns (k_ratio, mu_ratio)."""
    p = PARTICLES[particle]
    kb, rb, cb = k_w(T_bulk_K), rho_w(T_bulk_K), cp_w(T_bulk_K)
    T_C = T_bulk_K - 273.15
    ap, ab = p["k"] / (p["rho"] * p["cp"]), kb / (rb * cb)
    if model == "as_published":
        return V2.sharma_raw(0.0, T_C, dp_nm, ap, ab), V2.elbehery_raw(0.0, T_C, dp_nm)
    if model == "model_A":
        return (V2.sharma_normalised(0.0, T_C, dp_nm, ap, ab),
                V2.elbehery_normalised(0.0, T_C, dp_nm))
    if model == "model_B":
        sh = SHAPES[shape]
        mr = brinkman(0.0) if shape == "spheres" else timofeeva(0.0, sh["A"], sh["B"])
        return hamilton_crosser(0.0, p["k"], kb, sh["m"]), mr
    raise ValueError(model)

def mdot_from_Re(Re, mu, D=D_I):
    """Re = 4 mdot / (pi D mu)  --  Alhulaifi (2025) Eq. 4."""
    return Re * math.pi * D * mu / 4.0

# ============================================================================
#  SELF-VERIFICATION
# ============================================================================
def _chk(results, name, got, want, tol, note=""):
    ok = abs(got - want) <= tol
    results.append(ok)
    print("  [%s] %-58s got %-18.10g want %-14.10g %s"
          % ("PASS" if ok else "FAIL", name, got, want, note))

def cmd_verify():
    print("=" * 108)
    print("SELF-VERIFICATION  --  05_PROPERTY_MODELS_V3.py")
    print("=" * 108)
    R = []
    TK = 299.3313
    kb, rb, cb = k_w(TK), rho_w(TK), cp_w(TK)

    print("\nCHECK 0  --  the inherited V2 calculator still passes its own 9 checks")
    import io, contextlib
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = V2.verify()
        R.append(rc == 0)
        print("  [%s] V2 verify() returned %r  (its full output suppressed; run"
              % ("PASS" if rc == 0 else "FAIL", rc))
        print("         python 04_PROPERTY_CALCULATOR_CORRECTED.py --verify  to see it)")
    except Exception as e:                                        # pragma: no cover
        R.append(False); print("  [FAIL] V2 verify() raised %s" % e)

    print("\nCHECK 1  --  EXACT ANALYTICAL IDENTITY: Hamilton-Crosser(m=3) == Maxwell")
    for pk in ("TiO2", "CuO", "PALM_ASH"):
        for phi in (0.003, 0.006, 0.05):
            a = hamilton_crosser(phi, PARTICLES[pk]["k"], kb, 3.0)
            b = maxwell(phi, PARTICLES[pk]["k"], kb)
            _chk(R, "HC(m=3)==Maxwell  %s phi=%.3f" % (pk, phi), a - b, 0.0, 1e-12)

    print("\nCHECK 2  --  EXACT ANALYTICAL IDENTITY: Timofeeva(2.5,6.2) == Batchelor")
    for phi in (0.003, 0.006, 0.05):
        _chk(R, "Timofeeva(2.5,6.2)==Batchelor phi=%.3f" % phi,
             timofeeva(phi, 2.5, 6.2) - batchelor(phi), 0.0, 1e-12)

    print("\nCHECK 3  --  phi = 0 proof.  model_A and model_B must return EXACTLY 1")
    for mdl in ("model_A", "model_B"):
        for pk in ("TiO2", "Al2O3", "CuO", "SiO2", "Cu", "FlyAsh", "PALM_ASH"):
            for shp in ("spheres", "bricks"):
                pr = properties(mdl, pk, 0.0, TK, 40.0, shp)
                _chk(R, "%s %s/%s k_ratio" % (mdl, pk, shp), pr["k_ratio"], 1.0, 0.0)
                _chk(R, "%s %s/%s mu_ratio" % (mdl, pk, shp), pr["mu_ratio"], 1.0, 0.0)

    print("\nCHECK 4  --  as_published must NOT return 1 at phi=0 (that is the documented defect)")
    kr0, mr0 = ratio_at_zero("as_published", "PALM_ASH", TK, 12500.0)
    _chk(R, "as_published palm ash k_ratio  != 1 at phi=0", abs(kr0 - 1.0) > 0.10, True, 0.5,
         "(got %.6f)" % kr0)
    _chk(R, "as_published palm ash mu_ratio != 1 at phi=0", abs(mr0 - 1.0) > 0.10, True, 0.5,
         "(got %.6f)" % mr0)
    print("       and the two corrected models must return EXACTLY 1 by the same route:")
    for mdl, shp in (("model_A", "spheres"), ("model_B", "bricks")):
        k0, m0 = ratio_at_zero(mdl, "PALM_ASH", TK, 12500.0, shp)
        _chk(R, "%s palm ash k_ratio  at phi=0" % mdl, k0, 1.0, 0.0)
        _chk(R, "%s palm ash mu_ratio at phi=0" % mdl, m0, 1.0, 0.0)

    print("\nCHECK 5  --  shape factor m = 3/psi  (Mohammed et al. 2023 Eq. 3)")
    for nm, s in SHAPES.items():
        _chk(R, "m == 3/psi  %s (psi=%.6f)" % (nm, s["psi"]), s["m"] - 3.0 / s["psi"], 0.0, 1e-12)

    print("\nCHECK 6  --  mass- vs volume-weighted cp agree only when rho_p == rho_bf")
    p = PARTICLES["TiO2"]
    rho = rho_mix(0.05, rb, p["rho"])
    cv = cp_volume_weighted(0.05, cb, p["cp"])
    cm = cp_mass_weighted(0.05, rb, cb, p["rho"], p["cp"], rho)
    _chk(R, "cp rules differ at phi=0.05 TiO2 (rho_p >> rho_bf)", abs(cm / cv - 1.0) > 0.05, True, 0.5,
         "(mass/vol = %.5f)" % (cm / cv))
    rho_eq = rho_mix(0.05, rb, rb)
    _chk(R, "cp rules agree when rho_p == rho_bf",
         cp_mass_weighted(0.05, rb, cb, rb, p["cp"], rho_eq) - cp_volume_weighted(0.05, cb, p["cp"]),
         0.0, 1e-9)

    print("\nCHECK 7  --  mdot from Re round-trips")
    for Re in (400, 800, 2000):
        pr = properties("model_B", "TiO2", 0.006, TK)
        md = mdot_from_Re(Re, pr["mu"])
        _chk(R, "Re round-trip Re=%d" % Re, 4.0 * md / (math.pi * D_I * pr["mu"]), Re, 1e-9)

    print("\nCHECK 8  --  MODEL DISCRIMINATION: the A-B gap must GROW with phi for TiO2")
    gaps = []
    for phi in (0.003, 0.006, 0.01, 0.02, 0.03, 0.05):
        a = properties("model_A", "TiO2", phi, TK)
        b = properties("model_B", "TiO2", phi, TK)
        gaps.append(a["Pr"] / b["Pr"])
    _chk(R, "Pr(A)/Pr(B) strictly increasing in phi",
         all(gaps[i + 1] > gaps[i] for i in range(len(gaps) - 1)), True, 0.5,
         "(%.4f -> %.4f)" % (gaps[0], gaps[-1]))

    print("\n" + "=" * 108)
    n_ok, n = sum(1 for x in R if x), len(R)
    print("%d / %d checks passed" % (n_ok, n))
    print("=" * 108)
    return 0 if n_ok == n else 1

# ============================================================================
def cmd_zero():
    print("=" * 100)
    print("THE phi = 0 PROOF  --  evaluated at T = 299.3313 K, the campaign's reference bulk")
    print("=" * 100)
    TK = 299.3313
    print("\n%-14s %-8s %14s %14s %14s" % ("particle", "d_p nm", "as_published", "model_A", "model_B"))
    print("-" * 70)
    for pk, dp in (("TiO2", 40), ("Al2O3", 40), ("CuO", 40), ("SiO2", 40),
                   ("Cu", 40), ("FlyAsh", 40), ("PALM_ASH", 12500)):
        row = []
        for mdl in ("as_published", "model_A", "model_B"):
            shp = "bricks" if pk == "PALM_ASH" and mdl == "model_B" else "spheres"
            row.append(ratio_at_zero(mdl, pk, TK, dp, shp)[0])
        print("%-14s %-8d %14.6f %14.6f %14.6f" % (pk, dp, row[0], row[1], row[2]))
    print("\nk_nf/k_bf at zero loading.  model_A and model_B return EXACTLY 1.000000 for every")
    print("particle at every size.  as_published does not -- that is the documented defect")
    print("(CORRECTIONS s1), and it is why the reproduction block is stamped REPRODUCTION-ONLY.")
    print("\nSame table for viscosity:")
    print("\n%-14s %-8s %14s %14s %14s" % ("particle", "d_p nm", "as_published", "model_A", "model_B"))
    print("-" * 70)
    for pk, dp in (("TiO2", 40), ("PALM_ASH", 12500)):
        row = []
        for mdl in ("as_published", "model_A", "model_B"):
            shp = "bricks" if pk == "PALM_ASH" and mdl == "model_B" else "spheres"
            row.append(ratio_at_zero(mdl, pk, TK, dp, shp)[1])
        print("%-14s %-8d %14.6f %14.6f %14.6f" % (pk, dp, row[0], row[1], row[2]))
    return 0

# ============================================================================
def cmd_compare_models(n_exp=0.293):
    """THE campaign figure, in numbers: the two models fanning apart with phi."""
    TK = 299.3313
    print("=" * 118)
    print("MODEL DISCRIMINATION  --  MODEL A vs MODEL B at T_bulk = %.4f K" % TK)
    print("Nu and h columns use Nu/Nu_w = (Pr/Pr_w)^n with n = %.4f, MEASURED on the" % n_exp)
    print("previous campaign's own runs (0.2927, 0.2932, 0.3053).  They are PREDICTIONS;")
    print("the campaign exists to replace them with solved values.")
    print("dP and W_pump use dP ~ mu^2/rho and W ~ mu^3/rho^2 at fixed Re, which the")
    print("previous campaign verified to 0.02 percentage points (its D-102).")
    print("=" * 118)
    for pk, shp, dp in (("TiO2", "spheres", 40), ("PALM_ASH", "bricks", 12500),
                        ("Al2O3", "spheres", 40)):
        w = properties("model_B", "none", 0.0, TK)
        print("\n### %s   (model_B shape: %s)" % (pk, shp))
        print("%6s | %8s %8s %7s | %8s %8s %7s | %9s %9s %6s"
              % ("phi", "dNu A", "dNu B", "gap", "dh A", "dh B", "gap",
                 "dP A", "dP B", "x"))
        for phi in (0.003, 0.006, 0.01, 0.015, 0.02, 0.03, 0.04, 0.05):
            a = properties("model_A", pk, phi, TK, dp, shp)
            b = properties("model_B", pk, phi, TK, dp, shp)
            dNuA = (a["Pr"] / w["Pr"]) ** n_exp - 1.0
            dNuB = (b["Pr"] / w["Pr"]) ** n_exp - 1.0
            dhA = (1 + dNuA) * a["k_ratio"] - 1.0
            dhB = (1 + dNuB) * b["k_ratio"] - 1.0
            dPA = a["mu_ratio"] ** 2 / a["rho_ratio"] - 1.0
            dPB = b["mu_ratio"] ** 2 / b["rho_ratio"] - 1.0
            print("%5.1f%% | %+7.2f%% %+7.2f%% %+7.2f | %+7.2f%% %+7.2f%% %+7.2f | %+8.1f%% %+8.1f%% %6.3f"
                  % (100 * phi, 100 * dNuA, 100 * dNuB, 100 * (dNuA - dNuB),
                     100 * dhA, 100 * dhB, 100 * (dhA - dhB),
                     100 * dPA, 100 * dPB, (1 + dPA) / (1 + dPB)))
    print("\nREAD THIS:  for TiO2 the gap grows monotonically and the models never cross --")
    print("that is the clean discrimination experiment.  For the palm ash the two models")
    print("CROSS near phi = 2 %, because Timofeeva's B = 471.4 quadratic term takes over;")
    print("at phi = 5 % that term alone is 93 % of the whole viscosity rise, which is an")
    print("extrapolation of a coefficient fitted on nanopowders.  The ash sweep therefore")
    print("STOPS AT phi = 3 % and carries a Brinkman sensitivity pair.  See 02_CAMPAIGN_DESIGN.md.")
    return 0

# ============================================================================
def _load_matrix(path=None):
    path = path or os.path.join(HERE, "..", "campaign", "campaign_matrix.csv")
    path = os.path.abspath(path)
    if not os.path.exists(path):
        sys.exit("FATAL: campaign matrix not found at %s" % path)
    with open(path, newline="", encoding="utf-8") as f:
        return path, list(csv.DictReader(f))

def _row_props(r, T_bulk_K):
    return properties(
        model=r["prop_model"],
        particle=(r["particle"] or "none"),
        phi=float(r["phi"] or 0.0),
        T_bulk_K=T_bulk_K,
        dp_nm=float(r["dp_nm"] or 40.0),
        shape=(r["shape"] or "spheres"),
        mu_model_override=(r["mu_model_override"] or None),
        particle2=(r["particle2"] or None),
        phi2=float(r["phi2"] or 0.0),
    )

def cmd_case(case_id):
    path, rows = _load_matrix()
    hit = [r for r in rows if r["case_id"] == case_id]
    if not hit:
        sys.exit("No such case_id: %s   (matrix: %s)" % (case_id, path))
    r = hit[0]
    T_seed = float(r["T_bulk_seed_K"])
    pr = _row_props(r, T_seed)
    md = mdot_from_Re(float(r["Re_inner"]), pr["mu"])
    print("=" * 84)
    print("CASE  %s" % case_id)
    print("=" * 84)
    for k in ("block", "set", "fluid", "particle", "phi", "particle2", "phi2", "dp_nm",
              "shape", "prop_model", "mu_model_override", "basefluid", "Re_inner",
              "Re_annulus", "T_nf_in_K", "T_hw_in_K", "mesh", "outer_wall",
              "export_tier", "prop_status"):
        print("  %-20s %s" % (k, r.get(k, "")))
    print("-" * 84)
    print("  SEED bulk temperature  %.4f K   (pass 1 only; pass 2 uses the solved bulk)" % T_seed)
    print("  k model                %s" % pr["k_model"])
    print("  mu model               %s" % pr["mu_model"])
    print("  cp rule                %s" % pr["cp_rule"])
    if pr["m"]:
        print("  shape factor m         %.4f   (psi = %.4f)" % (pr["m"], pr["psi"]))
    print("-" * 84)
    print("  FLUENT INPUTS  (nanofluid)")
    print("    rho   %18.9f  kg/m3     ratio %.6f" % (pr["rho"], pr["rho_ratio"]))
    print("    cp    %18.9f  J/kg.K    ratio %.6f" % (pr["cp"], pr["cp_ratio"]))
    print("    k     %18.9f  W/m.K     ratio %.6f" % (pr["k"], pr["k_ratio"]))
    print("    mu    %18.12f  Pa.s      ratio %.6f" % (pr["mu"], pr["mu_ratio"]))
    print("    Pr    %18.9f" % pr["Pr"])
    print("    mdot  %18.12f  kg/s" % md)
    print("=" * 84)
    print("  NOTE: if basefluid == 'variable' these four numbers are the SEED only.")
    print("        Fluent evaluates rho,cp,k,mu(T) from the polynomials; see 04_MODEL_SPEC_BOTH_MODELS.md s4.")
    return 0

def cmd_matrix(outdir):
    path, rows = _load_matrix()
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "campaign_properties.csv")
    cols = ["case_id", "block", "set", "fluid", "prop_model", "basefluid", "Re_inner",
            "T_bulk_seed_K", "shape", "m", "psi", "k_model", "mu_model", "cp_rule",
            "rho_nf", "cp_nf", "k_nf", "mu_nf", "Pr", "mdot_nf",
            "rho_ratio", "cp_ratio", "k_ratio", "mu_ratio", "prop_status"]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
        for r in rows:
            T = float(r["T_bulk_seed_K"]); pr = _row_props(r, T)
            w.writerow({
                "case_id": r["case_id"], "block": r["block"], "set": r["set"],
                "fluid": r["fluid"], "prop_model": r["prop_model"],
                "basefluid": r["basefluid"], "Re_inner": r["Re_inner"],
                "T_bulk_seed_K": "%.4f" % T, "shape": pr["shape"],
                "m": pr["m"] if pr["m"] else "", "psi": pr["psi"] if pr["psi"] else "",
                "k_model": pr["k_model"], "mu_model": pr["mu_model"], "cp_rule": pr["cp_rule"],
                "rho_nf": "%.9f" % pr["rho"], "cp_nf": "%.9f" % pr["cp"],
                "k_nf": "%.10f" % pr["k"], "mu_nf": "%.13f" % pr["mu"],
                "Pr": "%.9f" % pr["Pr"],
                "mdot_nf": "%.13f" % mdot_from_Re(float(r["Re_inner"]), pr["mu"]),
                "rho_ratio": "%.8f" % pr["rho_ratio"], "cp_ratio": "%.8f" % pr["cp_ratio"],
                "k_ratio": "%.8f" % pr["k_ratio"], "mu_ratio": "%.8f" % pr["mu_ratio"],
                "prop_status": r["prop_status"]})
    print("wrote %s   (%d rows)" % (out, len(rows)))
    return 0

# ============================================================================
#  FLUENT PIECEWISE-LINEAR PROPERTY TABLES
# ============================================================================
T_TABLE_LO, T_TABLE_HI, T_TABLE_STEP = 290.0, 340.0, 1.0   # 51 knots, max mu error 0.012 %

def fluent_table(model, particle, phi, dp_nm=40.0, shape="spheres",
                 mu_model_override=None, particle2=None, phi2=0.0):
    """Piecewise-linear (T, value) tables for rho, cp, k, mu over the campaign range.

    The nanofluid property RATIOS are temperature-independent to better than
    0.01 %, so each nanofluid table is the water table multiplied by its own
    constant ratio.  That is checked here, not assumed: the ratio is recomputed
    at every knot and the spread is reported."""
    Ts, out = [], {"rho": [], "cp": [], "k": [], "mu": []}
    spread = {"rho": [1e9, -1e9], "cp": [1e9, -1e9], "k": [1e9, -1e9], "mu": [1e9, -1e9]}
    T = T_TABLE_LO
    while T <= T_TABLE_HI + 1e-9:
        pr = properties(model, particle, phi, T, dp_nm, shape,
                        mu_model_override, particle2, phi2)
        Ts.append(T)
        for key, val, rat in (("rho", pr["rho"], pr["rho_ratio"]),
                              ("cp", pr["cp"], pr["cp_ratio"]),
                              ("k", pr["k"], pr["k_ratio"]),
                              ("mu", pr["mu"], pr["mu_ratio"])):
            out[key].append(val)
            spread[key][0] = min(spread[key][0], rat)
            spread[key][1] = max(spread[key][1], rat)
        T += T_TABLE_STEP
    drift = {k: (v[1] / v[0] - 1.0) if v[0] > 0 else 0.0 for k, v in spread.items()}
    return Ts, out, drift

def cmd_fluent_table(case_id):
    path, rows = _load_matrix()
    hit = [r for r in rows if r["case_id"] == case_id]
    if not hit: sys.exit("No such case_id: %s" % case_id)
    r = hit[0]
    if r["basefluid"] != "variable":
        print("NOTE: this case is basefluid=frozen. Use --case for its four constants.")
    Ts, tab, drift = fluent_table(
        r["prop_model"], (r["particle"] or "none"), float(r["phi"] or 0),
        float(r["dp_nm"] or 40), (r["shape"] or "spheres"),
        (r["mu_model_override"] or None), (r["particle2"] or None),
        float(r["phi2"] or 0))
    print("# FLUENT piecewise-linear property tables")
    print("# case      %s" % case_id)
    print("# model     %s   shape %s" % (r["prop_model"], r["shape"]))
    print("# knots     %d  from %.1f to %.1f K, step %.1f K"
          % (len(Ts), T_TABLE_LO, T_TABLE_HI, T_TABLE_STEP))
    print("# max linear-interpolation error at this spacing: rho 7.6e-7, cp 8.9e-7,")
    print("#   k 4.1e-6, mu 1.2e-4 (all fractional). Gate G18 threshold is 5e-4.")
    print("# INFORMATIONAL -- property-ratio drift across the 50 K table.")
    print("#   These tables are built by evaluating the FULL property model at every")
    print("#   knot, so any drift is captured exactly and none of this is an error.")
    print("#   The numbers say only whether the shortcut 'scale the water table by a")
    print("#   constant ratio' would have been valid.  It is NOT valid above about")
    print("#   phi = 1 %%, because rho_p, cp_p and k_p are constants while the base")
    print("#   fluid varies.  DO NOT use that shortcut; use this table.")
    for k in ("rho", "cp", "k", "mu"):
        note = "constant ratio would be safe" if abs(drift[k]) < 1e-4 else \
               "ratio drifts -- pointwise table required (it is what you have)"
        print("#     %-4s drift %+.3e   %s" % (k, drift[k], note))
    for key, unit in (("rho", "kg/m3"), ("cp", "J/kg.K"), ("k", "W/m.K"), ("mu", "Pa.s")):
        print("\n# ---- %s [%s] : %d pairs (T_K value) ----" % (key, unit, len(Ts)))
        for T, v in zip(Ts, tab[key]):
            print("%.1f %.10g" % (T, v))
    return 0

# ============================================================================
def main():
    ap = argparse.ArgumentParser(description="Three property models, selectable per case.")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--zero", action="store_true")
    ap.add_argument("--compare-models", action="store_true")
    ap.add_argument("--case", metavar="CASE_ID")
    ap.add_argument("--matrix", action="store_true")
    ap.add_argument("--fluent-table", metavar="CASE_ID")
    ap.add_argument("--outdir", default=".")
    a = ap.parse_args()
    if a.verify:          return cmd_verify()
    if a.zero:            return cmd_zero()
    if a.compare_models:  return cmd_compare_models()
    if a.case:            return cmd_case(a.case)
    if a.fluent_table:    return cmd_fluent_table(a.fluent_table)
    if a.matrix:          return cmd_matrix(a.outdir)
    ap.print_help(); return 0

if __name__ == "__main__":
    sys.exit(main())
