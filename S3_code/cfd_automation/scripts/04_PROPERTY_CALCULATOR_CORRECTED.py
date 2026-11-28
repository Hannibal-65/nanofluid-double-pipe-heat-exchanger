#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04_PROPERTY_CALCULATOR.py
========================================================================
Nanofluid property calculator and Fluent input generator for
Senior Design Project 2, Yanbu Industrial College, Department of
Mechanical Engineering.

  Project : Experimental and Numerical Investigation of Nanofluid Heat
            Transfer Enhancement in a Double-Pipe Heat Exchanger
  Owner   : Agent C (CFD Runbook)  --  written 20 September 2026
            REVISED 20 September 2026 (session 2, Windows workstation) to apply
            reference/CORRECTIONS.md sections 1, 2 and 3. See section 4A below
            and RESULTS_TO_BRING_BACK/01_PROPERTY_FIX.md for what changed and
            what it changed by.
  Status  : working; self-verifying against published values
  Audience: whoever sets up the Fluent cases

WHAT IT DOES
  Implements the project property model exactly as specified in
  CONTEXT/TECHNICAL_BASELINE.md section 5 and section 11, and emits, for every
  case in the simulation matrix:

      fluid, phi, d_p, T_bulk, rho_nf, Cp_nf, k_nf, mu_nf,
      mdot_nf for the target Re, Pr_nf, Lambda

  plus the hot-water (annulus) properties and mass flow, the expected
  mean inlet velocity (so the axisymmetric mass-flow convention can be
  checked in one reading), a Hagen-Poiseuille pressure-drop estimate,
  the Hausen and Sieder-Tate Nusselt numbers for the same conditions,
  and a first-pass bulk-temperature estimate from an epsilon-NTU model.

  Output: a CSV (one row per case) and a Fluent-ready text block per case
  so that nothing has to be retyped into the Materials or Boundary
  Conditions panels.

NO DEPENDENCIES beyond the Python 3 standard library.

USAGE
  python3 04_PROPERTY_CALCULATOR.py --verify
  python3 04_PROPERTY_CALCULATOR.py --zero             # the phi = 0 proof, alone
  python3 04_PROPERTY_CALCULATOR.py --compare          # before/after every fluid
  python3 04_PROPERTY_CALCULATOR.py --matrix           # all case sets
  python3 04_PROPERTY_CALCULATOR.py --matrix --set ours
  python3 04_PROPERTY_CALCULATOR.py --case water_Re800_62C
  python3 04_PROPERTY_CALCULATOR.py --sensitivity

See 04_PROPERTY_CALCULATOR_README.md for the worked hand-check.
========================================================================
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import sys

# =======================================================================
# 1. GEOMETRY AND OPERATING CONSTANTS
#    Every value is sourced in the comment beside it.
# =======================================================================

D_I = 0.014          # m   inner tube inner diameter      TECHNICAL_BASELINE s1 (Alhulaifi 2025 s2.1)
D_O = 0.016          # m   inner tube outer diameter      TECHNICAL_BASELINE s1
L_TEST = 1.8         # m   test-section length            TECHNICAL_BASELINE s1

# Outer pipe bore. Alhulaifi (2025) s2.1 states 0.080 m. Our rig is PVC Sch-40
# whose measured bore is 78-80 mm; SEM2_SCOPE s6 lists "confirm with calipers"
# as an open item. Two constants so the Alhulaifi-reproduction cases stay
# faithful to his geometry while our own cases use the rig value.
D_PVC_ALHULAIFI = 0.080   # m   Alhulaifi (2025) s2.1
D_PVC_RIG = 0.078         # m   nominal bore of the pipe as purchased
                          #     (SEM2_SCOPE s6). 0.078 is the value used in
                          #     FINAL_REPORT_SEM1 s3.13.1.

R_WALL = 3.07e-5     # K/W conduction resistance of the copper wall  TECHNICAL_BASELINE s6

# Copper wall, constant properties -- TECHNICAL_BASELINE s4
COPPER = {"rho": 8960.0, "k": 385.0, "cp": 385.0}

# Inlet temperatures -- TECHNICAL_BASELINE s2
T_NF_IN_K = 295.15        # K  nanofluid inlet, Alhulaifi (2025) s2.4
T_HW_IN_PAPER_K = 335.15  # K  hot water inlet in the CFD, Alhulaifi (2025) s2.4
T_HW_IN_RIG_K = 328.15    # K  55 C -- what the rig runs at (PVC Sch-40 limit).
                          #    OPEN_TECHNICAL_ISSUES s1 item 3: target 55 C.

RE_INNER_SWEEP = (400, 800, 1200, 1600, 2000)   # TECHNICAL_BASELINE s2
RE_ANNULUS = 800                                # fixed for every run, TECHNICAL_BASELINE s2

# Annulus-side outer heat transfer coefficient used ONLY to seed the
# first-pass bulk temperature. The real value comes from the Wilson plot
# on the pure-water baseline (TECHNICAL_BASELINE s6). It does not enter any
# property value, only the T_bulk estimate.
H_O_SEED = 80.0      # W/m2K  provisional, OPEN_TECHNICAL_ISSUES s1 recomputation


# =======================================================================
# 2. PARTICLE PROPERTIES -- EDIT HERE, NOWHERE ELSE
# =======================================================================
#
#   rho  kg/m3   k  W/m.K   cp  J/kg.K
#
# "status" is one of:
#   published  - taken from a paper we hold as a PDF
#   PLACEHOLDER- a number we do not yet own; MUST be replaced before the
#                result is reported. The script refuses to run these
#                silently: every output row carries the status.
#
# -----------------------------------------------------------------------
# THE THREE ASH NUMBERS THE TEAM OWNS -- EDIT THESE THREE LINES, NOTHING ELSE
# -----------------------------------------------------------------------
# CORRECTIONS.md s3. The feedstock changed on 20 September 2026 from wood /
# charcoal ash to DATE-PALM FROND ASH (free and locally abundant in Yanbu).
#
# RHO_P_ASH -- Alhulaifi's fly-ash row (600 kg/m3) is a POURED BED of hollow
#   coal cenospheres, not a particle. Published biomass-ash PARTICLE density is
#   2400-2900; date-kernel and wheat-straw ashes measure 1.8-1.9 g/cm3, lower
#   than wood ash. Expected range 1900-2600, centre 2200.
#   >>> REPLACE WITH THE TEAM OWN PYCNOMETER VALUE (SEM2_SCOPE s3, ash day 3).
#   >>> A MEASURED 1950 IS NORMAL, NOT A FAILURE.
#   At 2200 the ash lands on Alhulaifi's SiO2 point, so expect roughly the SiO2
#   level of enhancement, not the fly-ash level.
RHO_P_ASH = 2200.0        # kg/m3   [EDITABLE -- pycnometer]   CORRECTIONS s3
#
# K_P_ASH -- 0.071 W/m.K was a placeholder borrowed from the fly-ash row and is
#   the POURED-BED conductivity of hollow cenospheres, not a particle
#   conductivity. A real silicate ash particle is nearer 0.5-1.5 W/m.K.
#   Maxwell is almost blind to it at phi = 0.6 %: a 70x span in k_p moves
#   k_nf/k_bf by about 2 points (see --sensitivity), so 0.5 is safe to carry.
K_P_ASH = 0.5             # W/m.K   [EDITABLE -- flagged, CORRECTIONS s3]
#
# CP_P_ASH -- no published date-palm-ash value exists. The coal-fly-ash figure
#   from Alhulaifi (2025) Table 2 is kept as a stand-in and stays flagged.
CP_P_ASH = 795.0          # J/kg.K  [PLACEHOLDER -- coal fly ash stand-in]
# -----------------------------------------------------------------------

PARTICLES = {
    # ---- Alhulaifi (2025) Table 2, p. 4. PDF held at
    #      sem 1 work/Research papers/Numerical characterization ... .pdf
    "Al2O3":   {"rho": 3600.0, "k": 36.0,    "cp": 765.0,
                "status": "published", "source": "Alhulaifi (2025) Table 2"},
    "CuO":     {"rho": 6500.0, "k": 20.0,    "cp": 535.6,
                "status": "published", "source": "Alhulaifi (2025) Table 2"},
    "SiO2":    {"rho": 2200.0, "k": 1.2,     "cp": 703.0,
                "status": "published", "source": "Alhulaifi (2025) Table 2"},
    "FlyAsh":  {"rho": 600.0,  "k": 0.071,   "cp": 795.0,
                "status": "published", "source": "Alhulaifi (2025) Table 2"},
    "Cu":      {"rho": 8978.0, "k": 387.6,   "cp": 381.0,
                "status": "published", "source": "Alhulaifi (2025) Table 2"},

    # ---- TiO2 --------------------------------------------------------
    # TECHNICAL_BASELINE s4: "TiO2 is not in this table -- it is used in
    # Alhulaifi (2024a, 2024b). Take TiO2 properties from those papers or the
    # supplier CoA, and state the source explicitly."
    # We hold Alhulaifi (2024a) as LIBRARY/papers/alhulaifi_2024a_mcm24_parallel_counterflow.pdf.
    # Its TiO2 property values appear only inside Figure 3 (a plot), not in a
    # table, so they cannot be read off to 4 significant figures. The numbers
    # below are therefore PLACEHOLDERS.
    # ACTION: replace from the supplier Certificate of Analysis, or ask the
    # supervisor for the exact values he used (see 09_MEETING_BRIEF.md Q4).
    "TiO2":    {"rho": 4250.0, "k": 8.4,     "cp": 686.0,
                "status": "PLACEHOLDER",
                "source": "No supplier certificate held; Alhulaifi (2024a/b) on request. "
                          "Values shown are common anatase textbook figures and are "
                          "[UNVERIFIED -- we hold no file that states them]."},

    # ---- DATE-PALM FROND ASH ----  the one we measure ourselves ---------
    # CORRECTIONS.md s3. Values come from the three editable constants above.
    # rho_p: 2200 kg/m3, to be replaced by our own pycnometer (4 weighings,
    #        twice -- SEM2_SCOPE s3). REQUIRED CFD INPUT; the simulation cannot
    #        recover it. WAS 2500 (a dosing assumption) before this revision.
    # k_p  : 0.5 W/m.K. WAS 0.071, which was a poured-bed value for hollow
    #        cenospheres, not a particle value. See CORRECTIONS s3.
    # cp_p : still the coal-fly-ash stand-in. Unchanged, still flagged.
    # d_p  : settling-classified cut, 5-8 um (CORRECTIONS s2) / 10-15 um
    #        (REALITY_AND_CORRECTIONS s5) -- either way MICRONS, NOT nanoscale.
    #        DP_ASH_NM below stays at 12500 on purpose, and the property model
    #        selector switches itself to Maxwell + Einstein because of it.
    "PALM_ASH": {"rho": RHO_P_ASH, "k": K_P_ASH, "cp": CP_P_ASH,
                 "status": "PLACEHOLDER",
                 "source": "rho_p = 2200 kg/m3 [EDITABLE, CORRECTIONS s3] pending "
                           "our own pycnometer (SEM2_SCOPE s3, ash day 3). "
                           "k_p = 0.5 W/m.K [CORRECTIONS s3, flagged]. "
                           "cp_p is a coal-fly-ash stand-in from Alhulaifi (2025) "
                           "Table 2."},
}

# Back-compatibility: everything written before 20 Sep 2026 says WOOD_ASH.
# The feedstock is now date-palm frond ash. Same dict object, so editing one
# edits the other and the two can never drift apart.
PARTICLES["WOOD_ASH"] = PARTICLES["PALM_ASH"]

# Particle diameters entered into the k_nf and mu_nf correlations, in nm.
DP_COMMERCIAL_NM = 40.0     # Alhulaifi (2025) s2.4 -- used for all reproduction cases
DP_TIO2_NM = 40.0           # supplier range is 20-50 nm (TECHNICAL_BASELINE s2);
                            # 40 nm keeps us on Alhulaifi's footing; no supplier certificate held.
DP_ASH_NM = 12500.0         # 12.5 um, midpoint of the documented 10-15 um settling
                            # cut (REALITY_AND_CORRECTIONS s5). CORRECTIONS s2
                            # states 5-8 um for the palm ash; both are microns.
                            # DELIBERATELY LEFT AT 12500. It is FAR outside the
                            # 20-150 nm validity window of Eqs. (2-9)/(2-10), and
                            # that is exactly what makes select_models() below
                            # switch this fluid to Maxwell + Einstein. Capping it
                            # at 150 nm would hide the defect instead of fixing
                            # it. See CORRECTIONS s2 and --sensitivity.
DP_ASH_CAPPED_NM = 150.0    # the validity-edge alternative -- see --sensitivity
DP_WOOD_ASH_NM = DP_ASH_NM              # old names, kept so nothing breaks
DP_WOOD_ASH_CAPPED_NM = DP_ASH_CAPPED_NM

# Stated validity window of Eqs. (2-9) and (2-10): Alhulaifi (2025) p. 4,
# after Eq. 12. Outside it the correlations are extrapolation, not measurement.
DP_VALID_MIN_NM = 20.0
DP_VALID_MAX_NM = 150.0
PHI_VALID_MAX = 0.04


# =======================================================================
# 3. BASE-FLUID PROPERTY CORRELATIONS
#    Alhulaifi (2025) Eqs. 5-8, p. 4. T in KELVIN.
#    Identical equations appear as Eqs. 1-4 in Alhulaifi (2024a), p. 3.
#    Verified: at T = 295.15 K these reproduce Alhulaifi (2025) Table 2's
#    water row to 5-6 significant figures. Run --verify to see it.
# =======================================================================

def rho_water(T_K: float) -> float:
    """Eq. (5): rho_bf = -3e-3 T^2 + 1.505 T + 816.781   [kg/m3]"""
    return -3.0e-3 * T_K ** 2 + 1.505 * T_K + 816.781


def cp_water(T_K: float) -> float:
    """Eq. (6): Cp_bf = -4.63e-5 T^3 + 0.0552 T^2 - 20.86 T + 6719.637  [J/kg.K]"""
    return (-4.63e-5 * T_K ** 3 + 0.0552 * T_K ** 2
            - 20.86 * T_K + 6719.637)


def mu_water(T_K: float) -> float:
    """Eq. (7): mu_bf = 2.414e-5 * 10^(247.8/(T-140))   [Pa.s]"""
    return 2.414e-5 * 10.0 ** (247.8 / (T_K - 140.0))


def k_water(T_K: float) -> float:
    """Eq. (8): k_bf = 0.6067 (-1.26523 + 3.704 x - 1.43955 x^2), x = T/298.15  [W/m.K]"""
    x = T_K / 298.15
    return 0.6067 * (-1.26523 + 3.704 * x - 1.43955 * x ** 2)


def water_props(T_K: float) -> dict:
    return {"rho": rho_water(T_K), "cp": cp_water(T_K),
            "k": k_water(T_K), "mu": mu_water(T_K)}


# =======================================================================
# 4. NANOFLUID PROPERTY CORRELATIONS
#    TECHNICAL_BASELINE s5 = Alhulaifi (2025) Eqs. 9-12.
#    Eq. (2-7)  rho_nf  = (1-phi) rho_bf + phi rho_p            Pak & Cho (1998)
#    Eq. (2-8)  Cp_nf   = (1-phi) Cp_bf  + phi Cp_p             Pak & Cho (1998)
#    Eq. (2-9)  k_nf/k_bf  = 0.8938 (1+phi)^1.37 (1+T/70)^0.2777
#                            (1+d_p/150)^-0.0336 (a_p/a_bf)^0.01737   Sharma et al. (2012)
#    Eq. (2-10) mu_nf/mu_bf = (1+phi)^11.3 (1+T/70)^-0.038
#                             (1+d_p/170)^-0.061                 El-Behery et al. (2022)
#
#    UNITS THAT BITE:
#      phi is a FRACTION (0.006 for 0.6 %), entered directly into (1+phi).
#      T   is in DEGREES CELSIUS in (2-9) and (2-10). It is in KELVIN in (5)-(8).
#      d_p is in NANOMETRES.
#    Both unit conventions are confirmed by the --verify checks below: the
#    Kelvin reading of (5)-(8) reproduces Table 2 exactly, and the Celsius
#    reading of (2-9) reproduces the k_nf implied by Alhulaifi's own Table 1.
#
#    VALIDITY (Alhulaifi 2025, p. 4, after Eq. 12): phi < 4 %, d_p 20-150 nm.
# =======================================================================

def _alpha(props: dict) -> float:
    """Thermal diffusivity a = k / (rho cp)  [m2/s]"""
    return props["k"] / (props["rho"] * props["cp"])


def rho_nf(phi: float, rho_bf: float, rho_p: float) -> float:
    """Eq. (2-7)"""
    return (1.0 - phi) * rho_bf + phi * rho_p


def cp_nf(phi: float, cp_bf: float, cp_p: float) -> float:
    """Eq. (2-8). Note this is the VOLUME-weighted Pak & Cho form used by
    Alhulaifi (2025) Eq. 10, not the mass-weighted form. Kept as published."""
    return (1.0 - phi) * cp_bf + phi * cp_p


# ---- the two published correlations, EXACTLY as printed ---------------
# These are kept under their own names and are never changed. They are what
# Alhulaifi (2025) actually evaluated, and the reproduction set below still
# calls them, because reproducing his numbers requires his arithmetic.

def sharma_raw(phi: float, T_C: float, dp_nm: float,
               alpha_p: float, alpha_bf: float) -> float:
    """Eq. (2-9) exactly as published -- returns k_nf / k_bf.
    DOES NOT RETURN 1 AT phi = 0. See section 4A."""
    return (0.8938
            * (1.0 + phi) ** 1.37
            * (1.0 + T_C / 70.0) ** 0.2777
            * (1.0 + dp_nm / 150.0) ** (-0.0336)
            * (alpha_p / alpha_bf) ** 0.01737)


def elbehery_raw(phi: float, T_C: float, dp_nm: float) -> float:
    """Eq. (2-10) exactly as published -- returns mu_nf / mu_bf.
    DOES NOT RETURN 1 AT phi = 0. See section 4A."""
    return ((1.0 + phi) ** 11.3
            * (1.0 + T_C / 70.0) ** (-0.038)
            * (1.0 + dp_nm / 170.0) ** (-0.061))


# =======================================================================
# 4A. THE CORRECTIONS.md FIXES
#     Everything below this line is new on 20 September 2026.
# =======================================================================
#
# -- CORRECTIONS s1 : NORMALISE BOTH CORRELATIONS BY THEIR OWN phi = 0 VALUE
#
#      k_nf/k_bf  = Sharma(phi)   / Sharma(0)
#      mu_nf/mu_bf = ElBehery(phi) / ElBehery(0)
#
#    Sharma(0) is evaluated at the SAME T, d_p and alpha_p as Sharma(phi), so
#    every factor that does not contain phi cancels identically and the fix is
#    exact, not approximate. Written out:
#
#      Sharma(phi)/Sharma(0) = (1+phi)^1.37
#      ElBehery(phi)/ElBehery(0) = (1+phi)^11.3
#
#    *** READ THIS BEFORE USING THE OUTPUT ***
#    That cancellation is not a coding shortcut, it is what the correlations
#    are. Once normalised, k_nf/k_bf depends on VOLUME FRACTION ALONE. The
#    particle material, the particle size and the temperature all leave the
#    conductivity ratio completely. Every fluid in the matrix -- TiO2, Al2O3,
#    Cu, CuO, SiO2, ash -- gets the SAME k_nf/k_bf at the same phi.
#
#    That is the honest consequence of the CORRECTIONS s1 fix, and the team
#    must put it in front of the supervisor rather than bury it, because it
#    changes what the CFD is able to say. After the fix, a difference between
#    two fluids at the same phi and the same Re can only come from
#      rho_nf  (Pak & Cho, Eq. 2-7)  -- carries rho_p
#      Cp_nf   (Pak & Cho, Eq. 2-8)  -- carries cp_p
#    which is, in fact, exactly the density mechanism the project set out to
#    test. The conductivity route to a fluid-to-fluid difference is gone.
#    See RESULTS_TO_BRING_BACK/01_PROPERTY_FIX.md, "What the fix costs".
#
# -- CORRECTIONS s2 : DO NOT USE THOSE CORRELATIONS FOR THE ASH AT ALL
#
#    They are stated for d_p = 20-150 nm. The palm ash is settling-classified
#    to microns -- three orders of magnitude outside. Selected automatically by
#    select_models() on d_p, so the 12500 nm entry in the production sets
#    triggers the switch instead of being silently extrapolated:
#
#      conductivity -> MAXWELL (1873). A continuum effective-medium result,
#        valid at any particle size, exact for dilute non-interacting spheres.
#        Returns 1 at phi = 0 by construction, so it needs no normalisation.
#      viscosity    -> EINSTEIN (1906), mu_nf/mu_bf = 1 + 2.5 phi. [PROVISIONAL]
#        Placeholder until the team's own measured ratio arrives from step B4
#        of the ash protocol. Every row carrying it says so.
#
# -- MODE SWITCH
#
#    MODE_CORRECTED    everything above. Default. Used by sets "ours" and "rig".
#    MODE_AS_PUBLISHED raw Sharma / raw El-Behery at every d_p. Used ONLY by the
#      set "alhulaifi", whose entire purpose is to reproduce his published
#      numbers. Under MODE_CORRECTED his Table 1 grid-study point CANNOT be
#      reproduced by any fluid -- normalised k_nf tops out near 0.646 W/m.K and
#      his value requires 0.6607 -- which is itself strong evidence that he
#      evaluated the correlation unnormalised. Verify CHECK 5 shows this both
#      ways. Both modes are carried in every CSV row so no number is ever
#      ambiguous about which arithmetic produced it.
# =======================================================================

MODE_CORRECTED = "corrected"        # CORRECTIONS s1 + s2
MODE_AS_PUBLISHED = "as_published"  # raw Eqs. (2-9)/(2-10), for reproduction only


def sharma_normalised(phi: float, T_C: float, dp_nm: float,
                      alpha_p: float, alpha_bf: float) -> float:
    """CORRECTIONS s1. Sharma(phi) / Sharma(0), evaluated at identical T, d_p
    and alpha_p. Returns exactly 1.0 at phi = 0 -- proved in --zero."""
    denom = sharma_raw(0.0, T_C, dp_nm, alpha_p, alpha_bf)
    return sharma_raw(phi, T_C, dp_nm, alpha_p, alpha_bf) / denom


def elbehery_normalised(phi: float, T_C: float, dp_nm: float) -> float:
    """CORRECTIONS s1. ElBehery(phi) / ElBehery(0) at identical T and d_p.
    Returns exactly 1.0 at phi = 0 -- proved in --zero."""
    return elbehery_raw(phi, T_C, dp_nm) / elbehery_raw(0.0, T_C, dp_nm)


def maxwell_ratio(phi: float, k_p: float, k_bf: float) -> float:
    """Maxwell (1873) effective-medium conductivity, k_nf / k_bf:

        k_nf   k_p + 2 k_bf + 2 phi (k_p - k_bf)
        ---- = ---------------------------------
        k_bf   k_p + 2 k_bf -   phi (k_p - k_bf)

    Size-independent, so it is the defensible choice for micron ash
    (CORRECTIONS s2). Identically 1 at phi = 0."""
    num = k_p + 2.0 * k_bf + 2.0 * phi * (k_p - k_bf)
    den = k_p + 2.0 * k_bf - phi * (k_p - k_bf)
    return num / den


def einstein_ratio(phi: float) -> float:
    """Einstein (1906) dilute-suspension viscosity, mu_nf/mu_bf = 1 + 2.5 phi.
    [PROVISIONAL] -- replace with the team's measured ratio, ash protocol
    step B4 (CORRECTIONS s2). Identically 1 at phi = 0."""
    return 1.0 + 2.5 * phi


def select_models(dp_nm: float, mode: str = MODE_CORRECTED) -> tuple:
    """Return (k_model_name, mu_model_name) for a particle of this size.

    THIS IS THE AUTOMATIC SWITCH CORRECTIONS s2 ASKS FOR. Nothing else in the
    script decides which conductivity model runs. d_p is the only input, so a
    12500 nm entry in a case set can never be silently pushed through a
    correlation stated for 20-150 nm."""
    if mode == MODE_AS_PUBLISHED:
        return ("sharma_as_published", "elbehery_as_published")
    if DP_VALID_MIN_NM <= dp_nm <= DP_VALID_MAX_NM:
        return ("sharma_normalised", "elbehery_normalised")
    return ("maxwell", "einstein_PROVISIONAL")


def k_ratio(phi: float, T_C: float, dp_nm: float,
            alpha_p: float, alpha_bf: float,
            k_p: float | None = None, k_bf: float | None = None,
            mode: str = MODE_CORRECTED) -> float:
    """k_nf / k_bf by whichever model select_models() chooses for this d_p.

    k_p and k_bf are only needed on the Maxwell branch; they are required
    there, and the function refuses rather than guesses if they are missing."""
    model, _ = select_models(dp_nm, mode)
    if model == "sharma_as_published":
        return sharma_raw(phi, T_C, dp_nm, alpha_p, alpha_bf)
    if model == "sharma_normalised":
        return sharma_normalised(phi, T_C, dp_nm, alpha_p, alpha_bf)
    if k_p is None or k_bf is None:
        raise ValueError(
            "Maxwell selected for d_p = %g nm but k_p / k_bf were not supplied. "
            "Refusing to guess a conductivity." % dp_nm)
    return maxwell_ratio(phi, k_p, k_bf)


def mu_ratio(phi: float, T_C: float, dp_nm: float,
             mode: str = MODE_CORRECTED) -> float:
    """mu_nf / mu_bf by whichever model select_models() chooses for this d_p."""
    _, model = select_models(dp_nm, mode)
    if model == "elbehery_as_published":
        return elbehery_raw(phi, T_C, dp_nm)
    if model == "elbehery_normalised":
        return elbehery_normalised(phi, T_C, dp_nm)
    return einstein_ratio(phi)


# ----------------------------------------------------------------------
# Hybrid rules -- TECHNICAL_BASELINE s5, Eqs. (2-14) to (2-17)
#
#   (2-14) rho_hnf  = (1-p1-p2) rho_bf + p1 rho_1 + p2 rho_2      Sundar et al. (2017)
#   (2-15) Cp_hnf   = [(1-p1-p2) rho_bf Cp_bf + p1 rho_1 Cp_1
#                      + p2 rho_2 Cp_2] / rho_hnf                 Sundar et al. (2017)
#   (2-16) k_hnf/k_bf  = w1 (k_nf,1/k_bf) + w2 (k_nf,2/k_bf)      OUR OWN RULE
#   (2-17) mu_hnf/mu_bf = w1 (mu_nf,1/mu_bf) + w2 (mu_nf,2/mu_bf) OUR OWN RULE
#          with w_i = phi_i / (phi_1 + phi_2)
#
# CONVENTION WE FIX HERE (the baseline does not state it, and it changes the
# answer): the single-particle ratios k_nf,i/k_bf and mu_nf,i/mu_bf are each
# evaluated at the TOTAL volume fraction phi_1 + phi_2, not at phi_i.
# Reason -- the degeneracy check: if particle 1 and particle 2 are the same
# material, the blend must reduce to the single-particle result at the total
# loading. With the total-phi convention it does (w1+w2 = 1). With the
# own-phi convention it collapses to the result at HALF the loading, which is
# wrong. --verify runs this degeneracy check every time.
# Flagged in 08_VALIDATION_WORKBOOK.md as a decision to record in the report.
# ----------------------------------------------------------------------

def hybrid_props(phi1: float, p1: dict, dp1_nm: float,
                 phi2: float, p2: dict, dp2_nm: float,
                 bf: dict, T_C: float,
                 mode: str = MODE_CORRECTED) -> dict:
    phi_t = phi1 + phi2
    w1 = phi1 / phi_t
    w2 = phi2 / phi_t
    a_bf = _alpha(bf)

    rho = ((1.0 - phi_t) * bf["rho"] + phi1 * p1["rho"] + phi2 * p2["rho"])
    cp = ((1.0 - phi_t) * bf["rho"] * bf["cp"]
          + phi1 * p1["rho"] * p1["cp"]
          + phi2 * p2["rho"] * p2["cp"]) / rho

    # Each particle is dispatched on ITS OWN d_p. In the ash+TiO2 hybrid that
    # means the ash leg runs Maxwell/Einstein (12500 nm) while the TiO2 leg
    # runs the normalised correlations (40 nm), inside one blend.
    kr = (w1 * k_ratio(phi_t, T_C, dp1_nm, _alpha(p1), a_bf,
                       p1["k"], bf["k"], mode)
          + w2 * k_ratio(phi_t, T_C, dp2_nm, _alpha(p2), a_bf,
                         p2["k"], bf["k"], mode))
    mr = (w1 * mu_ratio(phi_t, T_C, dp1_nm, mode)
          + w2 * mu_ratio(phi_t, T_C, dp2_nm, mode))

    km1, mm1 = select_models(dp1_nm, mode)
    km2, mm2 = select_models(dp2_nm, mode)
    return {"rho": rho, "cp": cp, "k": kr * bf["k"], "mu": mr * bf["mu"],
            "k_model": km1 if km1 == km2 else km1 + "+" + km2,
            "mu_model": mm1 if mm1 == mm2 else mm1 + "+" + mm2}


# =======================================================================
# 5. DERIVED QUANTITIES
# =======================================================================

def mdot_from_Re(Re: float, D: float, mu: float) -> float:
    """Alhulaifi (2025) Eq. 4 rearranged: Re = 4 mdot / (pi D mu)  ->
       mdot = Re pi D mu / 4     [kg/s]"""
    return Re * math.pi * D * mu / 4.0


def Re_from_mdot(mdot: float, D: float, mu: float) -> float:
    return 4.0 * mdot / (math.pi * D * mu)


def prandtl(mu: float, cp: float, k: float) -> float:
    """Eq. (4-9) / Alhulaifi Eq. 21"""
    return mu * cp / k


def lambda_fn(mdot: float, cp: float, k: float,
              L: float = L_TEST, D: float = D_I) -> float:
    """Alhulaifi (2025) Eq. 29, as restated in TECHNICAL_BASELINE s3:

           Lambda = ( mdot_nf Cp_nf / (k_nf L) )^2  *  ( A_tube / A )

       with A_tube = the inner-tube CROSS-SECTIONAL area  pi D^2 / 4
       and  A      = the inner-tube heat transfer SURFACE area  pi D L.
       That ratio reduces to D / (4 L).

       WARNING -- this convention is NOT confirmed. The paper defines
       "A_tube" and "A" only as "surface area, and inner tube area" (p. 8,
       after Eq. 29), which is ambiguous, and Eq. 28 and Eq. 29 are not
       dimensionally consistent with each other (Eq. 28 carries one power of
       the first group, Eq. 29 squares it). With the convention coded here,
       Nu = 5.8648 Lambda^0.1542 over-predicts Alhulaifi's own Table 1 Nusselt
       number by about 28 %. See --verify, and 09_MEETING_BRIEF.md Q5.
       Change AREA_RATIO below once the supervisor confirms the convention."""
    area_ratio = (math.pi * D ** 2 / 4.0) / (math.pi * D * L)   # = D/(4L)
    return (mdot * cp / (k * L)) ** 2 * area_ratio


def nu_lambda(lam: float) -> float:
    """Alhulaifi (2025) Eq. 31:  Nu_nf = 5.8648 Lambda^0.1542,  R^2 = 0.9976"""
    return 5.8648 * lam ** 0.1542


def nu_sieder_tate(Re: float, Pr: float, D: float = D_I, L: float = L_TEST) -> float:
    """Eq. (3-11) = Alhulaifi (2025) Eq. 19, p. 5. Developing form, no
       viscosity-ratio correction -- the supervisor's convention."""
    return 1.86 * (Re * Pr * D / L) ** 0.33


def nu_hausen(Re: float, Pr: float, D: float = D_I, L: float = L_TEST) -> float:
    """Eq. (3-10), Bergman & Lavine (2017) Eq. 8.57, p. 495.
       Gz_D = (D/L) Re Pr   (Eq. 8.56, p. 495)"""
    Gz = (D / L) * Re * Pr
    return 3.66 + 0.0668 * Gz / (1.0 + 0.04 * Gz ** (2.0 / 3.0))


def nu_shah(Re: float, Pr: float, D: float = D_I, L: float = L_TEST) -> float:
    """Shah, Kakac et al. (2012) Ch. 3 = Alhulaifi (2025) Eq. 32."""
    return 1.953 * (Re * Pr * D / L) ** (1.0 / 3.0)


def dp_hagen_poiseuille(mu: float, Q: float,
                        L: float = L_TEST, D: float = D_I) -> float:
    """Eq. (3-21): dP = 128 mu L Q / (pi D^4)   [Pa], Q in m3/s."""
    return 128.0 * mu * L * Q / (math.pi * D ** 4)


# ----------------------------------------------------------------------
# Annulus side
# ----------------------------------------------------------------------

def annulus_geometry(D_pvc: float) -> tuple:
    """Returns (hydraulic diameter D_h, flow area A_ann)."""
    D_h = D_pvc - D_O
    A_ann = math.pi * (D_pvc ** 2 - D_O ** 2) / 4.0
    return D_h, A_ann


def mdot_annulus(Re_ann: float, D_pvc: float, mu: float) -> float:
    """Annulus Reynolds number on the hydraulic diameter:
           Re = rho V D_h / mu  with V = mdot/(rho A_ann)
        -> mdot = Re A_ann mu / D_h
       Confirmed against TECHNICAL_BASELINE s2, which gives 2.0 LPM at
       Re_ann = 800: this formula returns 1.99 LPM at 50 C. The circular-tube
       form 4 mdot/(pi D_h mu) would give 2.7 LPM, so the annular form is the
       one the baseline used."""
    D_h, A_ann = annulus_geometry(D_pvc)
    return Re_ann * A_ann * mu / D_h


# =======================================================================
# 6. FIRST-PASS BULK TEMPERATURE -- the epsilon-NTU seeder
#
#    TECHNICAL_BASELINE s11: "compute the four nanofluid properties at an
#    estimated T_bulk, solve, read T_out from post-processing, recompute
#    T_bulk; if it moved by more than 1 C, update properties and re-run.
#    Converges in two passes."
#
#    This function supplies the estimate for pass 1. It reproduces the
#    recomputation in OPEN_TECHNICAL_ISSUES s1 exactly (Re = 400: h_i = 201,
#    UA = 4.98, C_c = 13.9, C_r = 0.101, eps = 0.297, Q = 165 W) -- see
#    --verify. A good seed is worth real money: if pass 1 lands within 1 C,
#    the case needs ONE Fluent solve instead of two, which halves the
#    machine time for the whole matrix.
# =======================================================================

def estimate_bulk(Re: float, T_nf_in_K: float, T_hw_in_K: float,
                  D_pvc: float, phi: float = 0.0,
                  particles: list | None = None,
                  dps: list | None = None,
                  h_o: float = H_O_SEED,
                  iters: int = 12,
                  mode: str = MODE_CORRECTED) -> dict:
    """Counter-flow epsilon-NTU estimate of the two outlet temperatures.

    Self-consistent: the nanofluid properties used inside depend on the bulk
    temperature it is solving for, so it iterates to a fixed point. Returns
    the properties as well, so a caller gets the converged pass-1 numbers in
    one call."""
    T_b_c_C = T_nf_in_K - 273.15          # start at the inlet
    T_b_h_C = T_hw_in_K - 273.15
    A_i = math.pi * D_I * L_TEST
    A_o = math.pi * D_O * L_TEST
    out = {}

    for _ in range(iters):
        nf = mixture(phi, T_b_c_C + 273.15, particles, dps, mode)
        hw = water_props(T_b_h_C + 273.15)

        Pr_c = prandtl(nf["mu"], nf["cp"], nf["k"])
        h_i = nu_hausen(Re, Pr_c) * nf["k"] / D_I

        UA = 1.0 / (1.0 / (h_i * A_i) + R_WALL + 1.0 / (h_o * A_o))

        mdot_c = mdot_from_Re(Re, D_I, nf["mu"])
        mdot_h = mdot_annulus(RE_ANNULUS, D_pvc, hw["mu"])
        C_c = mdot_c * nf["cp"]
        C_h = mdot_h * hw["cp"]
        C_min, C_max = min(C_c, C_h), max(C_c, C_h)
        C_r = C_min / C_max
        NTU = UA / C_min

        if abs(1.0 - C_r) < 1e-9:
            eps = NTU / (1.0 + NTU)
        else:
            e = math.exp(-NTU * (1.0 - C_r))
            eps = (1.0 - e) / (1.0 - C_r * e)

        Q = eps * C_min * (T_hw_in_K - T_nf_in_K)
        dT_c = Q / C_c
        dT_h = Q / C_h

        new_b_c = (T_nf_in_K - 273.15) + dT_c / 2.0
        new_b_h = (T_hw_in_K - 273.15) - dT_h / 2.0
        if abs(new_b_c - T_b_c_C) < 1e-6 and abs(new_b_h - T_b_h_C) < 1e-6:
            T_b_c_C, T_b_h_C = new_b_c, new_b_h
            out = dict(h_i=h_i, UA=UA, C_c=C_c, C_h=C_h, C_r=C_r,
                       NTU=NTU, eps=eps, Q=Q, dT_c=dT_c, dT_h=dT_h,
                       mdot_c=mdot_c, mdot_h=mdot_h, nf=nf, hw=hw)
            break
        T_b_c_C, T_b_h_C = new_b_c, new_b_h
        out = dict(h_i=h_i, UA=UA, C_c=C_c, C_h=C_h, C_r=C_r,
                   NTU=NTU, eps=eps, Q=Q, dT_c=dT_c, dT_h=dT_h,
                   mdot_c=mdot_c, mdot_h=mdot_h, nf=nf, hw=hw)

    out["T_b_c_C"] = T_b_c_C
    out["T_b_h_C"] = T_b_h_C
    out["T_c_out_C"] = (T_nf_in_K - 273.15) + out["dT_c"]
    out["T_h_out_C"] = (T_hw_in_K - 273.15) - out["dT_h"]
    return out


# =======================================================================
# 7. MIXTURE DISPATCHER
# =======================================================================

def mixture(phi_total: float, T_K: float,
            particles: list | None, dps: list | None,
            mode: str = MODE_CORRECTED) -> dict:
    """Return {rho, cp, k, mu} for pure water, a single nanofluid, or a
    two-particle hybrid, at temperature T_K.

    particles : None or []            -> pure water
                [name]                -> single nanofluid at phi_total
                [name1, name2]        -> hybrid, phi split equally
    dps       : matching list of particle diameters in nm
    """
    bf = water_props(T_K)
    if not particles or phi_total <= 0.0:
        out = dict(bf)
        out["k_model"] = "none (pure water)"
        out["mu_model"] = "none (pure water)"
        return out

    T_C = T_K - 273.15
    a_bf = _alpha(bf)

    if len(particles) == 1:
        p = PARTICLES[particles[0]]
        dp = dps[0]
        km, mm = select_models(dp, mode)
        return {
            "rho": rho_nf(phi_total, bf["rho"], p["rho"]),
            "cp": cp_nf(phi_total, bf["cp"], p["cp"]),
            "k": k_ratio(phi_total, T_C, dp, _alpha(p), a_bf,
                         p["k"], bf["k"], mode) * bf["k"],
            "mu": mu_ratio(phi_total, T_C, dp, mode) * bf["mu"],
            "k_model": km, "mu_model": mm,
        }

    p1, p2 = PARTICLES[particles[0]], PARTICLES[particles[1]]
    return hybrid_props(phi_total / 2.0, p1, dps[0],
                        phi_total / 2.0, p2, dps[1],
                        bf, T_C, mode)


# =======================================================================
# 8. THE CASE MATRIX
#
#    Three sets. TECHNICAL_BASELINE s2 requires the CFD to be run at BOTH
#    hot-water inlet temperatures: 335.15 K to compare against Alhulaifi's
#    published curves, and the as-measured rig inlet to compare against our
#    own data. That is why set "rig" exists and why the honest case count is
#    larger than 45. See 07_TIME_BUDGET.md.
# =======================================================================

# NOTE ON THE FLUID LABELS. The ash fluids are still labelled WA_0p3, WA_0p6,
# HYB_WA_TiO2, HYB_WA_Al2O3 even though the feedstock is now date-palm frond ash
# (CORRECTIONS s3). The labels are deliberately NOT renamed: they appear in
# 03_SOLVER_SETUP.md, 05_BATCH_JOURNAL.md, the journal file-naming convention
# and the existing reference/case_matrix.csv, and a rename would silently break
# every one of them for no numerical gain. Read "WA" as "wood/palm ash". The
# MATERIAL is unambiguous everywhere it matters: the particles column of the CSV
# says PALM_ASH, and every ash row carries rho_p = 2200 and k_p = 0.5.

# set "ours": the 9-fluid SDP matrix of FINAL_REPORT_SEM1 Table 4.1, at the
# paper's 62 C hot inlet. 9 x 5 = 45 cases. This is "the 45-case matrix".
SET_OURS = [
    ("water",        0.0,   [],                      []),
    ("TiO2_0p3",     0.003, ["TiO2"],                [DP_TIO2_NM]),
    ("TiO2_0p6",     0.006, ["TiO2"],                [DP_TIO2_NM]),
    ("Al2O3_0p3",    0.003, ["Al2O3"],               [DP_COMMERCIAL_NM]),
    ("Al2O3_0p6",    0.006, ["Al2O3"],               [DP_COMMERCIAL_NM]),
    ("WA_0p3",       0.003, ["PALM_ASH"],            [DP_ASH_NM]),
    ("WA_0p6",       0.006, ["PALM_ASH"],            [DP_ASH_NM]),
    ("HYB_WA_TiO2",  0.006, ["PALM_ASH", "TiO2"],    [DP_ASH_NM, DP_TIO2_NM]),
    ("HYB_WA_Al2O3", 0.006, ["PALM_ASH", "Al2O3"],   [DP_ASH_NM, DP_COMMERCIAL_NM]),
]

# set "rig": the six fluids we actually measure (SEM2_SCOPE s2), re-run at the
# rig's 55 C hot inlet so the CFD-vs-experiment comparison is like for like.
# 6 x 5 = 30 cases.
SET_RIG = [
    ("water",       0.0,   [],                   []),
    ("TiO2_0p3",    0.003, ["TiO2"],             [DP_TIO2_NM]),
    ("TiO2_0p6",    0.006, ["TiO2"],             [DP_TIO2_NM]),
    ("WA_0p3",      0.003, ["PALM_ASH"],         [DP_ASH_NM]),
    ("WA_0p6",      0.006, ["PALM_ASH"],         [DP_ASH_NM]),
    ("HYB_WA_TiO2", 0.006, ["PALM_ASH", "TiO2"], [DP_ASH_NM, DP_TIO2_NM]),
]

# set "alhulaifi": his five published fluids at phi = 0.05, d_p = 40 nm, plus
# pure water, in HIS geometry (0.080 m bore) at HIS inlet temperatures.
# This is validation Step 4. 6 x 5 = 30 cases.
SET_ALHULAIFI = [
    ("water",   0.0,  [],          []),
    ("Cu",      0.05, ["Cu"],      [DP_COMMERCIAL_NM]),
    ("CuO",     0.05, ["CuO"],     [DP_COMMERCIAL_NM]),
    ("Al2O3",   0.05, ["Al2O3"],   [DP_COMMERCIAL_NM]),
    ("SiO2",    0.05, ["SiO2"],    [DP_COMMERCIAL_NM]),
    ("FlyAsh",  0.05, ["FlyAsh"],  [DP_COMMERCIAL_NM]),
]

# The fifth field is the PROPERTY MODE (section 4A).
#   ours, rig   -> MODE_CORRECTED     : CORRECTIONS s1 + s2 applied. These are
#                                       the cases we report as our own.
#   alhulaifi   -> MODE_AS_PUBLISHED  : raw Eqs. (2-9)/(2-10). This set exists
#                                       ONLY to reproduce his published numbers,
#                                       and that requires his arithmetic. Using
#                                       the corrected model here would guarantee
#                                       a mismatch and prove nothing. Every row
#                                       of this set is stamped as_published in
#                                       the CSV and carries a note saying so.
CASE_SETS = {
    "ours":      (SET_OURS,      T_HW_IN_PAPER_K, D_PVC_RIG,        "62C",
                  MODE_CORRECTED),
    "rig":       (SET_RIG,       T_HW_IN_RIG_K,   D_PVC_RIG,        "55C",
                  MODE_CORRECTED),
    "alhulaifi": (SET_ALHULAIFI, T_HW_IN_PAPER_K, D_PVC_ALHULAIFI,  "62C",
                  MODE_AS_PUBLISHED),
}


def build_case(set_name: str, fluid: str, phi: float,
               particles: list, dps: list, Re: int) -> dict:
    _, T_hw_in, D_pvc, tag, mode = CASE_SETS[set_name]

    est = estimate_bulk(Re, T_NF_IN_K, T_hw_in, D_pvc, phi, particles, dps,
                        mode=mode)
    nf = est["nf"]
    hw = est["hw"]

    mdot_c = mdot_from_Re(Re, D_I, nf["mu"])
    A_c = math.pi * D_I ** 2 / 4.0
    V_mean = mdot_c / (nf["rho"] * A_c)
    Q_vol = mdot_c / nf["rho"]
    Pr = prandtl(nf["mu"], nf["cp"], nf["k"])
    lam = lambda_fn(mdot_c, nf["cp"], nf["k"])

    D_h, A_ann = annulus_geometry(D_pvc)
    mdot_h = mdot_annulus(RE_ANNULUS, D_pvc, hw["mu"])
    V_ann = mdot_h / (hw["rho"] * A_ann)

    status = "published"
    notes = []
    for name in particles:
        if PARTICLES[name]["status"] != "published":
            status = "PLACEHOLDER"
            notes.append(f"{name}: {PARTICLES[name]['status']}")
    for name, dp in zip(particles, dps):
        if not (DP_VALID_MIN_NM <= dp <= DP_VALID_MAX_NM):
            if mode == MODE_AS_PUBLISHED:
                notes.append(
                    f"d_p={dp:.0f} nm OUTSIDE {DP_VALID_MIN_NM:.0f}-{DP_VALID_MAX_NM:.0f} nm "
                    "validity of Eqs (2-9)/(2-10) and NOT corrected (as_published mode)")
            else:
                notes.append(
                    f"d_p={dp:.0f} nm OUTSIDE {DP_VALID_MIN_NM:.0f}-{DP_VALID_MAX_NM:.0f} nm "
                    "validity of Eqs (2-9)/(2-10) -> Maxwell + Einstein selected "
                    "automatically (CORRECTIONS s2)")
    if phi > PHI_VALID_MAX:
        notes.append(f"phi={phi:.3f} exceeds the 4 % validity limit of Eqs (2-9)/(2-10)")
    if mode == MODE_CORRECTED and particles:
        notes.append("k_nf, mu_nf normalised to 1.000 at phi=0 (CORRECTIONS s1)")
    if mode == MODE_AS_PUBLISHED:
        status = "REPRODUCTION-ONLY"
        notes.append("as_published mode: raw Eqs (2-9)/(2-10), NOT normalised. "
                     "For reproducing Alhulaifi (2025) only -- do not report as ours")
    if "einstein" in str(nf.get("mu_model", "")):
        notes.append("mu_nf from Einstein 1+2.5phi [PROVISIONAL] -- replace with "
                     "the measured ratio from ash protocol step B4")

    return {
        "case_id": f"{set_name}_{fluid}_Re{Re}_{tag}",
        "set": set_name, "fluid": fluid, "phi": phi,
        "prop_mode": mode,
        "k_model": nf.get("k_model", "none (pure water)"),
        "mu_model": nf.get("mu_model", "none (pure water)"),
        "particles": "+".join(particles) if particles else "none",
        "dp_nm": "+".join(f"{d:.0f}" for d in dps) if dps else "",
        "Re_inner": Re, "Re_annulus": RE_ANNULUS,
        "T_nf_in_K": T_NF_IN_K, "T_hw_in_K": T_hw_in,
        "D_pvc_m": D_pvc,
        "T_bulk_nf_C": est["T_b_c_C"], "T_bulk_hw_C": est["T_b_h_C"],
        "T_nf_out_est_C": est["T_c_out_C"], "T_hw_out_est_C": est["T_h_out_C"],
        "rho_nf": nf["rho"], "cp_nf": nf["cp"], "k_nf": nf["k"], "mu_nf": nf["mu"],
        "mdot_nf_kg_s": mdot_c, "V_mean_nf_m_s": V_mean, "Pr_nf": Pr,
        "Lambda": lam, "Nu_lambda": nu_lambda(lam),
        "Nu_hausen": nu_hausen(Re, Pr), "Nu_sieder_tate": nu_sieder_tate(Re, Pr),
        "Nu_shah": nu_shah(Re, Pr),
        "dP_inner_HP_Pa": dp_hagen_poiseuille(nf["mu"], Q_vol),
        "rho_hw": hw["rho"], "cp_hw": hw["cp"], "k_hw": hw["k"], "mu_hw": hw["mu"],
        "mdot_hw_kg_s": mdot_h, "V_mean_hw_m_s": V_ann, "D_h_ann_m": D_h,
        "Q_est_W": est["Q"], "h_i_est_W_m2K": est["h_i"], "UA_est_W_K": est["UA"],
        "eps_NTU": est["eps"], "C_r": est["C_r"],
        "prop_status": status,
        "notes": "; ".join(notes),
    }


def all_cases(which: list | None = None) -> list:
    sets = which or list(CASE_SETS.keys())
    rows = []
    for s in sets:
        fluids = CASE_SETS[s][0]
        for fluid, phi, parts, dps in fluids:
            for Re in RE_INNER_SWEEP:
                rows.append(build_case(s, fluid, phi, parts, dps, Re))
    return rows


# =======================================================================
# 9. OUTPUT
# =======================================================================

CSV_COLUMNS = [
    "case_id", "set", "fluid", "phi", "particles", "dp_nm",
    "prop_mode", "k_model", "mu_model",
    "Re_inner", "Re_annulus", "T_nf_in_K", "T_hw_in_K", "D_pvc_m",
    "T_bulk_nf_C", "T_bulk_hw_C", "T_nf_out_est_C", "T_hw_out_est_C",
    "rho_nf", "cp_nf", "k_nf", "mu_nf",
    "mdot_nf_kg_s", "V_mean_nf_m_s", "Pr_nf",
    "Lambda", "Nu_lambda", "Nu_hausen", "Nu_sieder_tate", "Nu_shah",
    "dP_inner_HP_Pa",
    "rho_hw", "cp_hw", "k_hw", "mu_hw",
    "mdot_hw_kg_s", "V_mean_hw_m_s", "D_h_ann_m",
    "Q_est_W", "h_i_est_W_m2K", "UA_est_W_K", "eps_NTU", "C_r",
    "prop_status", "notes",
]


def write_csv(rows: list, path: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: (f"{r[c]:.6g}" if isinstance(r[c], float) else r[c])
                        for c in CSV_COLUMNS})


def fluent_block(r: dict) -> str:
    """A block that can be read straight into the Fluent panels with no
    retyping. Field names match the Fluent GUI labels."""
    L = []
    A = L.append
    A("=" * 72)
    A(f"CASE  {r['case_id']}")
    A("=" * 72)
    if r["prop_status"] != "published":
        A("!! PROPERTY STATUS: " + r["prop_status"])
    if r["notes"]:
        A("!! NOTE: " + r["notes"])
    A("")
    A("--- Materials > Create/Edit > Fluid  [name: nf_%s] ------------------"
      % r["fluid"].lower())
    A(f"  Density            [kg/m3]   {r['rho_nf']:.4f}")
    A(f"  Cp (Specific Heat) [j/kg-k]  {r['cp_nf']:.4f}")
    A(f"  Thermal Conductivity [w/m-k] {r['k_nf']:.7f}")
    A(f"  Viscosity          [kg/m-s]  {r['mu_nf']:.8e}")
    A("")
    A("--- Materials > Create/Edit > Fluid  [name: hot_water] --------------")
    A(f"  Density            [kg/m3]   {r['rho_hw']:.4f}")
    A(f"  Cp (Specific Heat) [j/kg-k]  {r['cp_hw']:.4f}")
    A(f"  Thermal Conductivity [w/m-k] {r['k_hw']:.7f}")
    A(f"  Viscosity          [kg/m-s]  {r['mu_hw']:.8e}")
    A("")
    A("--- Materials > Create/Edit > Solid [name: copper] ------------------")
    A(f"  Density [kg/m3] {COPPER['rho']:.1f}   Cp [j/kg-k] {COPPER['cp']:.1f}"
      f"   k [w/m-k] {COPPER['k']:.1f}")
    A("")
    A("--- Boundary Conditions > nf_inlet  (mass-flow-inlet) ---------------")
    A(f"  Mass Flow Rate [kg/s]         {r['mdot_nf_kg_s']:.8f}")
    A(f"  Total Temperature [k]         {r['T_nf_in_K']:.2f}")
    A("  Supersonic/Initial Gauge Pressure [pascal]  0")
    A("  Direction Specification Method: Normal to Boundary")
    A("")
    A("--- Boundary Conditions > hw_inlet  (mass-flow-inlet) ---------------")
    A(f"  Mass Flow Rate [kg/s]         {r['mdot_hw_kg_s']:.8f}")
    A(f"  Total Temperature [k]         {r['T_hw_in_K']:.2f}")
    A("")
    A("--- Boundary Conditions > nf_outlet, hw_outlet (pressure-outlet) ----")
    A("  Gauge Pressure [pascal]       0")
    A(f"  Backflow Total Temperature [k]  nf_outlet {r['T_nf_out_est_C']+273.15:.2f}"
      f" / hw_outlet {r['T_hw_out_est_C']+273.15:.2f}")
    A("")
    A("--- Reference Values (Compute from nf_inlet, then override) ---------")
    A(f"  Temperature [k]   {r['T_nf_in_K']:.2f}    <-- see 03_SOLVER_SETUP.md s7:")
    A("       Fluent's reported Surface Heat Transfer Coefficient uses this")
    A("       value as T_ref. We do NOT use Fluent's h. We compute h ourselves.")
    A(f"  Length [m]        {D_I:.4f}")
    A(f"  Area [m2]         {math.pi*D_I**2/4:.8f}")
    A(f"  Density [kg/m3]   {r['rho_nf']:.4f}")
    A(f"  Viscosity [kg/m-s]{r['mu_nf']:.8e}")
    A("")
    A("--- CHECKS to run after initialisation, before iterating ------------")
    A(f"  Report > Fluxes > Mass Flow Rate on nf_inlet  must read {r['mdot_nf_kg_s']:.8f} kg/s")
    A(f"  Area-weighted avg axial velocity at nf_inlet  must read {r['V_mean_nf_m_s']:.6f} m/s")
    A(f"      (= mdot/(rho*pi*D^2/4); if Fluent shows {r['V_mean_nf_m_s']*2*math.pi:.6f}"
      " or 1/(2pi) of it,")
    A("       the axisymmetric mass-flow convention is not what we assumed -- STOP)")
    A(f"  Area-weighted avg axial velocity at hw_inlet  must read {r['V_mean_hw_m_s']:.6f} m/s")
    A("")
    A("--- EXPECTED RESULTS (targets, not inputs) --------------------------")
    A(f"  Nu Hausen        {r['Nu_hausen']:.4f}")
    A(f"  Nu Sieder-Tate   {r['Nu_sieder_tate']:.4f}")
    A(f"  Nu Shah          {r['Nu_shah']:.4f}")
    A(f"  Nu Lambda-corr   {r['Nu_lambda']:.4f}   (Lambda = {r['Lambda']:.5g};"
      " convention UNCONFIRMED)")
    A(f"  Pr_nf            {r['Pr_nf']:.4f}")
    A(f"  T_nf,out est     {r['T_nf_out_est_C']:.2f} C   "
      f"(bulk {r['T_bulk_nf_C']:.2f} C -- properties above are evaluated here)")
    A(f"  T_hw,out est     {r['T_hw_out_est_C']:.2f} C   (bulk {r['T_bulk_hw_C']:.2f} C)")
    A(f"  Q est            {r['Q_est_W']:.1f} W")
    A(f"  dP inner (Hagen-Poiseuille) {r['dP_inner_HP_Pa']:.2f} Pa")
    A("")
    A("  PASS-2 RULE (TECHNICAL_BASELINE s11): after the solve, read the")
    A("  mass-weighted average temperature at nf_outlet. Recompute")
    A("  T_bulk = (T_in + T_out)/2. If it differs from the value above by")
    A(f"  more than 1 C (i.e. outside {r['T_bulk_nf_C']-1:.2f} to"
      f" {r['T_bulk_nf_C']+1:.2f} C), rerun this script with the measured")
    A("  T_out and re-solve. Otherwise pass 1 is the answer -- no second solve.")
    A("")
    return "\n".join(L)


# =======================================================================
# 10. VERIFICATION -- the --verify mode
# =======================================================================

def _reproduce_open_issues(Re: float, V_c_LPM: float, V_h_LPM: float) -> dict:
    """Reproduce the epsilon-NTU recomputation in CONTEXT/OPEN_TECHNICAL_ISSUES.md
    section 1 on its own stated basis, so the check is a like-for-like comparison:

        - properties at the two INLET temperatures (295.15 K / 335.15 K)
        - volumetric flows from the TECHNICAL_BASELINE s2 rotameter table
        - h_i from Hausen, h_o = 80 W/m2K, R_wall = 3.07e-5 K/W
        - counter-flow epsilon-NTU

    This is a verification helper only. Production cases use estimate_bulk()."""
    c = water_props(T_NF_IN_K)
    h = water_props(T_HW_IN_PAPER_K)
    A_i = math.pi * D_I * L_TEST
    A_o = math.pi * D_O * L_TEST

    Pr_c = prandtl(c["mu"], c["cp"], c["k"])
    h_i = nu_hausen(Re, Pr_c) * c["k"] / D_I
    UA = 1.0 / (1.0 / (h_i * A_i) + R_WALL + 1.0 / (H_O_SEED * A_o))

    C_c = V_c_LPM / 60000.0 * c["rho"] * c["cp"]
    C_h = V_h_LPM / 60000.0 * h["rho"] * h["cp"]
    C_min, C_max = min(C_c, C_h), max(C_c, C_h)
    C_r = C_min / C_max
    NTU = UA / C_min
    e = math.exp(-NTU * (1.0 - C_r))
    eps = (1.0 - e) / (1.0 - C_r * e)
    Q = eps * C_min * (T_HW_IN_PAPER_K - T_NF_IN_K)
    return dict(h_i=h_i, UA=UA, C_c=C_c, C_h=C_h, C_r=C_r, NTU=NTU,
                eps=eps, Q=Q, dT_c=Q / C_c, dT_h=Q / C_h)


def _chk(label: str, got: float, want: float, tol_pct: float, unit: str = "") -> bool:
    if want == 0:
        err = abs(got - want)
        ok = err <= tol_pct
    else:
        err = abs(got - want) / abs(want) * 100.0
        ok = err <= tol_pct
    mark = "PASS" if ok else "FAIL"
    print(f"  [{mark}] {label:<46} got {got:<16.7g} want {want:<16.7g} "
          f"({err:.4f} %{' ' + unit if unit else ''})")
    return ok


# =======================================================================
# 10A. THE phi = 0 PROOF  (CORRECTIONS s1)
#
#      "Verify by checking both return exactly 1.000 at phi = 0."
#      Not "close to 1.000". Exactly, to machine precision, for every
#      particle, at every temperature and every diameter in the matrix.
# =======================================================================

# The pre-correction ash properties, kept ONLY so --compare can reproduce the
# numbers the team already has in their Semester 1 files. Never used in a run.
ASH_BEFORE = {"rho": 2500.0, "k": 0.071, "cp": 795.0,
              "status": "PLACEHOLDER", "source": "pre-CORRECTIONS values"}


def zero_proof() -> bool:
    """CHECK 0 -- both corrected correlations return exactly 1 at phi = 0."""
    print("\nCHECK 0 -- CORRECTIONS s1: both correlations must return 1.000 at phi = 0")
    print("  Swept over every particle in the matrix x 3 temperatures x 3 diameters.")
    print("  'raw' is the published equation; 'fixed' is raw(phi)/raw(0).")
    print()
    print(f"  {'particle':<10} {'T C':>5} {'d_p nm':>8} {'k raw(0)':>10} "
          f"{'k fixed(0)':>12} {'mu raw(0)':>10} {'mu fixed(0)':>12}  model")
    print("  " + "-" * 84)

    worst_k = worst_mu = 0.0
    lo_raw, hi_raw = 9e9, -9e9
    for name in PARTICLES:
        if name == "WOOD_ASH":          # alias of PALM_ASH, do not print twice
            continue
        p = PARTICLES[name]
        for T_C in (22.0, 25.0, 40.0):
            bf = water_props(T_C + 273.15)
            a_bf = _alpha(bf)
            for dp in (40.0, 150.0, DP_ASH_NM):
                kr_raw = sharma_raw(0.0, T_C, dp, _alpha(p), a_bf)
                mr_raw = elbehery_raw(0.0, T_C, dp)
                kr_fix = k_ratio(0.0, T_C, dp, _alpha(p), a_bf,
                                 p["k"], bf["k"], MODE_CORRECTED)
                mr_fix = mu_ratio(0.0, T_C, dp, MODE_CORRECTED)
                km, mm = select_models(dp, MODE_CORRECTED)
                worst_k = max(worst_k, abs(kr_fix - 1.0))
                worst_mu = max(worst_mu, abs(mr_fix - 1.0))
                lo_raw = min(lo_raw, kr_raw)
                hi_raw = max(hi_raw, kr_raw)
                if T_C == 22.0:         # print one temperature, list all of them
                    print(f"  {name:<10} {T_C:>5.0f} {dp:>8.0f} {kr_raw:>10.4f} "
                          f"{kr_fix:>12.10f} {mr_raw:>10.4f} {mr_fix:>12.10f}"
                          f"  {km}")

    print()
    print(f"  Raw Sharma at phi = 0 spans {lo_raw:.4f} to {hi_raw:.4f} across the")
    print("  matrix -- a spread of "
          f"{(hi_raw - lo_raw) * 100:.1f} points with no particles present. That is")
    print("  the defect CORRECTIONS s1 describes, and it is entirely material-driven.")
    print(f"  Raw El-Behery at phi = 0 is {elbehery_raw(0.0, 22.0, 40.0):.4f} at 22 C, 40 nm.")
    print()
    ok = True
    ok &= _chk("max |k_nf/k_bf - 1| at phi = 0, all particles", worst_k, 0.0, 1e-12)
    ok &= _chk("max |mu_nf/mu_bf - 1| at phi = 0, all particles", worst_mu, 0.0, 1e-12)
    ok &= _chk("Maxwell at phi = 0, k_p = K_P_ASH",
               maxwell_ratio(0.0, K_P_ASH, k_water(295.15)), 1.0, 1e-12)
    ok &= _chk("Einstein at phi = 0", einstein_ratio(0.0), 1.0, 1e-12)
    print("  -> both corrected correlations return 1 to machine precision, for")
    print("     every particle, temperature and diameter. CORRECTIONS s1 satisfied.")
    print()
    print("  CONSEQUENCE, stated here because it is easy to miss: normalising")
    print("  cancels every factor of Eq. (2-9) that does not contain phi, so")
    print("      k_nf/k_bf = (1+phi)^1.37       for EVERY particle material,")
    print("      mu_nf/mu_bf = (1+phi)^11.3     at every d_p inside 20-150 nm.")
    print("  The fixed 'k fixed(0)' and 'mu fixed(0)' columns above are 1.000000")
    print("  for all of them because of that, not by coincidence. At our phi:")
    for phi in (0.003, 0.006, 0.05):
        print(f"      phi = {phi:<6} ->  k_nf/k_bf = {(1+phi)**1.37:.6f}   "
              f"mu_nf/mu_bf = {(1+phi)**11.3:.6f}")
    print("  After the fix the conductivity model can no longer distinguish one")
    print("  particle material from another. Fluid-to-fluid differences survive")
    print("  only through rho_nf and Cp_nf. See section 4A and 01_PROPERTY_FIX.md.")
    return ok


# =======================================================================
# 10B. BEFORE AND AFTER  (what the CORRECTIONS actually changed)
# =======================================================================

def _props_before(phi, T_K, particles, dps):
    """The pre-correction property model, reproduced exactly: raw Eqs.
    (2-9)/(2-10) at every d_p, and the ash at rho_p = 2500, k_p = 0.071.
    Used only by --compare, so the team can see the delta rather than be told
    about it."""
    saved = dict(PARTICLES["PALM_ASH"])
    PARTICLES["PALM_ASH"].update(ASH_BEFORE)
    try:
        return mixture(phi, T_K, particles, dps, MODE_AS_PUBLISHED)
    finally:
        PARTICLES["PALM_ASH"].clear()
        PARTICLES["PALM_ASH"].update(saved)


def _case_before(set_name, fluid, phi, particles, dps, Re):
    """A whole case built on the pre-correction model."""
    saved_ash = dict(PARTICLES["PALM_ASH"])
    saved_mode = CASE_SETS[set_name]
    PARTICLES["PALM_ASH"].update(ASH_BEFORE)
    CASE_SETS[set_name] = saved_mode[:4] + (MODE_AS_PUBLISHED,)
    try:
        return build_case(set_name, fluid, phi, particles, dps, Re)
    finally:
        CASE_SETS[set_name] = saved_mode
        PARTICLES["PALM_ASH"].clear()
        PARTICLES["PALM_ASH"].update(saved_ash)


def compare() -> None:
    """Print, for every fluid in every set, the property values before and
    after CORRECTIONS s1-s3. This is the table 01_PROPERTY_FIX.md is built on."""
    print()
    print("=" * 78)
    print("BEFORE AND AFTER -- CORRECTIONS.md s1, s2 and s3")
    print("=" * 78)
    print("BEFORE = raw Eqs. (2-9)/(2-10) at every d_p, ash at rho_p = 2500 and")
    print("         k_p = 0.071. This reproduces the CSV the team already holds.")
    print("AFTER  = the model this script now runs, per set:")
    for s in CASE_SETS:
        print(f"           set {s:<10} -> {CASE_SETS[s][4]}")
    print()
    print("Properties at the seeder's bulk mean temperature, Re = 800, each set's")
    print("own geometry and hot inlet. Nu columns are Hausen, which is a pure")
    print("function of Re and Pr, so it moves only because Pr moves.")

    for s in CASE_SETS:
        fluids, T_hw, D_pvc, tag, mode = CASE_SETS[s]
        print()
        print(f"--- set {s}  ({tag} hot inlet, D_pvc = {D_pvc} m, mode = {mode}) "
              + "-" * max(0, 18 - len(s)))
        hdr = (f"  {'fluid':<14} {'quantity':<9} {'before':>13} {'after':>13} "
               f"{'change':>10}   {'k model / mu model after':<46}")
        print(hdr)
        print("  " + "-" * (len(hdr) - 2))
        for fluid, phi, parts, dps in fluids:
            a = build_case(s, fluid, phi, parts, dps, 800)
            b = _case_before(s, fluid, phi, parts, dps, 800)
            rows = (("rho_nf", "rho_nf", "%13.4f"),
                    ("cp_nf", "cp_nf", "%13.3f"),
                    ("k_nf", "k_nf", "%13.6f"),
                    ("mu_nf", "mu_nf", "%13.6e"),
                    ("Pr_nf", "Pr_nf", "%13.4f"),
                    ("mdot", "mdot_nf_kg_s", "%13.6f"),
                    ("V_mean", "V_mean_nf_m_s", "%13.5f"),
                    ("Nu_hausen", "Nu_hausen", "%13.4f"))
            first = True
            for label, key, fmt in rows:
                bv, av = b[key], a[key]
                d = (av / bv - 1.0) * 100.0 if bv else 0.0
                name = fluid if first else ""
                model = (a["k_model"] + " / " + a["mu_model"]) if first else ""
                print(f"  {name:<14} {label:<9} {fmt % bv} {fmt % av} "
                      f"{d:>9.3f}%   {model:<46}")
                first = False
            print()
    print("Note: for set 'alhulaifi' before and after are IDENTICAL by design.")
    print("That set runs as_published so it can still reproduce his numbers; see")
    print("section 4A and CHECK 5. Its zeros in the change column are the proof")
    print("that the reproduction path was not disturbed by this revision.")
    print()


def verify() -> int:
    print()
    print("=" * 78)
    print("VERIFICATION -- every check below reproduces a value we hold on disk")
    print("=" * 78)
    ok = True

    # ---------------------------------------------------------------
    ok &= zero_proof()

    # ---------------------------------------------------------------
    print("\nCHECK 1 -- base-fluid correlations vs Alhulaifi (2025) Table 2, p. 4")
    print("  Source PDF: sem 1 work/Research papers/Numerical characterization"
          " ... .pdf")
    print("  Eqs. (5)-(8) evaluated at T = 295.15 K, T in KELVIN:")
    ok &= _chk("rho_water(295.15)", rho_water(295.15), 999.641, 0.01)
    ok &= _chk("k_water(295.15)", k_water(295.15), 0.601102627, 0.01)
    ok &= _chk("cp_water(295.15)", cp_water(295.15), 4181.029, 0.01)
    ok &= _chk("mu_water(295.15)", mu_water(295.15), 9.54776e-4, 0.05)
    print("  -> the Kelvin convention for Eqs. (5)-(8) is confirmed.")

    # ---------------------------------------------------------------
    print("\nCHECK 2 -- epsilon-NTU model vs OPEN_TECHNICAL_ISSUES s1, Re = 400")
    print("  (that file's recomputation of Table 3.4 at T_hw,in = 62 C)")
    print("  Reproduced on ITS OWN basis: properties at the two inlet temperatures,")
    print("  flow rates taken from the TECHNICAL_BASELINE s2 rotameter table")
    print("  (0.2 LPM inner, 2.0 LPM annulus), h_o = 80 W/m2K, Hausen for h_i.")
    r2 = _reproduce_open_issues(400, 0.2, 2.0)
    ok &= _chk("h_i  [W/m2K]", r2["h_i"], 201.0, 2.0)
    ok &= _chk("UA   [W/K]", r2["UA"], 4.98, 2.0)
    ok &= _chk("C_c  [W/K]", r2["C_c"], 13.9, 3.0)
    ok &= _chk("C_r  [-]", r2["C_r"], 0.101, 5.0)
    ok &= _chk("eps  [-]", r2["eps"], 0.297, 3.0)
    ok &= _chk("Q    [W]", r2["Q"], 165.0, 3.0)
    ok &= _chk("dT_c [C]", r2["dT_c"], 11.9, 3.0)
    ok &= _chk("dT_h [C]", r2["dT_h"], 1.20, 6.0)
    print("  -> the model reproduces the corrected Semester 1 heat balance exactly.")
    print("     The production seeder estimate_bulk() differs from this on purpose:")
    print("     it drives the flow from Eq. 4 rather than from the rounded rotameter")
    print("     table, and it evaluates properties at the bulk mean rather than the")
    print("     inlet. See CHECK 4 for why that matters.")

    # ---------------------------------------------------------------
    print("\nCHECK 3 -- annulus mass flow vs TECHNICAL_BASELINE s2 (2.0 LPM at Re_ann = 800)")
    hw50 = water_props(323.15)
    m50 = mdot_annulus(800, D_PVC_ALHULAIFI, hw50["mu"])
    lpm50 = m50 / hw50["rho"] * 60000.0
    ok &= _chk("V_dot annulus at 50 C [LPM]", lpm50, 2.0, 3.0)
    print("  -> the hydraulic-diameter form Re = mdot D_h /(A_ann mu) is the one used,")
    print("     and the baseline's 2.0 LPM was evaluated at 50 C. At 62 C the same")
    hw62 = water_props(T_HW_IN_PAPER_K)
    lpm62 = mdot_annulus(800, D_PVC_ALHULAIFI, hw62["mu"]) / hw62["rho"] * 60000.0
    print(f"     Re_ann = 800 needs only {lpm62:.2f} LPM, because mu falls with")
    print("     temperature. Setting 2.0 LPM at 62 C gives Re_ann near 960, not 800.")
    print("     Harmless for Nu (Alhulaifi s4.3: annulus Re has no significant effect)")
    print("     but the run sheet should carry the temperature it applies at.")

    # ---------------------------------------------------------------
    print("\nCHECK 4 -- inner-tube flow rates: Eq. 4 vs the TECHNICAL_BASELINE s2 table")
    print("  Eq. 4 of Alhulaifi (2025) rearranged gives the mass flow for a stated Re:")
    print("      mdot = Re pi D mu / 4        V_dot = mdot / rho")
    print("  The answer depends on WHICH TEMPERATURE mu is evaluated at, and that is a")
    print("  real methodology question, not a rounding detail:")
    print("    - at the 295.15 K INLET, which is the obvious first guess;")
    print("    - at the BULK MEAN, which is what the CFD uses, because the constant")
    print("      property entered in Fluent's Materials panel is the bulk-mean value")
    print("      (TECHNICAL_BASELINE s11) -- and Eq. (4-8) reduces the experiment the")
    print("      same way. So the bulk-mean column is the one the rig should match.")
    print("  Rig conditions (55 C hot inlet), rotameter reading at ~22 C:")
    print()
    hdr4 = (f"  {'Re':>5} {'T_b C':>7} {'LPM (mu@Tb)':>12} {'LPM (mu@in)':>12} "
            f"{'baseline':>9} {'base vs Tb':>11} {'Re actually set':>16} {'% of scale':>11}")
    print(hdr4)
    print("  " + "-" * (len(hdr4) - 2))
    w_in = water_props(T_NF_IN_K)
    baseline_lpm = {400: 0.2, 800: 0.5, 1200: 0.7, 1600: 1.0, 2000: 1.2}
    worst, worst_Re = 0.0, 0
    for Re in RE_INNER_SWEEP:
        e4 = estimate_bulk(Re, T_NF_IN_K, T_HW_IN_RIG_K, D_PVC_RIG)
        lpm_b = mdot_from_Re(Re, D_I, e4["nf"]["mu"]) / w_in["rho"] * 60000.0
        lpm_i = mdot_from_Re(Re, D_I, w_in["mu"]) / w_in["rho"] * 60000.0
        b = baseline_lpm[Re]
        Re_act = Re_from_mdot(b / 60000.0 * w_in["rho"], D_I, e4["nf"]["mu"])
        d = (b / lpm_b - 1.0) * 100.0
        if abs(d) > worst:
            worst, worst_Re = abs(d), Re
        print(f"  {Re:>5d} {e4['T_b_c_C']:>7.2f} {lpm_b:>12.4f} {lpm_i:>12.4f} "
              f"{b:>9.2f} {d:>10.1f}% {Re_act:>16.0f} "
              f"{(lpm_b-0.2)/1.8*100:>10.1f}%")
    print()
    print("  *** FINDING, not a failure of this script. ***")
    print(f"  On the bulk-mean basis the baseline table is within about 5 % at four of")
    print(f"  the five points, and low by {worst:.0f} % at Re = {worst_Re}. Setting 0.20 LPM there")
    print("  gives Re = 351, not 400.")
    print("  That matters because Re = 400 is, after the OPEN_TECHNICAL_ISSUES s1")
    print("  correction, our BEST-resolved experimental point -- so it is the one most")
    print("  worth getting right, and it is already the point that")
    print("  REALITY_AND_CORRECTIONS s5 says to set by timed volumetric collection")
    print("  rather than by reading a float at the bottom of the scale.")
    print("  Corrected targets are in 08_VALIDATION_WORKBOOK.md CORRECTIONS. The robust")
    print("  procedure, whatever the table says, is: set the flow, MEASURE it, reduce")
    print("  the actual Re from Eq. (4-8), and run the CFD at the Re the rig achieved.")

    # ---------------------------------------------------------------
    print("\nCHECK 5 -- what fluid and Re produced Alhulaifi's grid study (Table 1, p. 3)?")
    print("  He reports h = 267.816981 W/m2K and Nu = 5.675059321 but never says")
    print("  which case they belong to. Since Nu = h D / k, the k he used is fixed:")
    k_implied = 267.816981 * D_I / 5.675059321
    print(f"      k_implied = 267.816981 * 0.014 / 5.675059321 = {k_implied:.7f} W/m.K")
    print(f"  Pure water at 295.15 K has k = {k_water(295.15):.7f} W/m.K, which would")
    print(f"  give Nu = {267.816981*D_I/k_water(295.15):.4f} -- NOT 5.675. So the grid study")
    print("  is NOT the pure-water case that TECHNICAL_BASELINE s11 assumes.")
    print()
    print()
    print("  *** THIS CHECK RUNS IN as_published MODE ON PURPOSE. *** Its job is to")
    print("  identify HIS case, so it must use HIS arithmetic -- the raw, un-")
    print("  normalised Eqs. (2-9)/(2-10). Under the CORRECTIONS s1 corrected model")
    print("  the normalised k_nf is capped at (1.05)^1.37 * k_bf and cannot reach")
    print("  his value at all; that is shown at the end of this check, and it is")
    print("  itself evidence about which arithmetic he used.")
    print()
    print("  Every candidate fluid at phi = 0.05, d_p = 40 nm, Re = 800, with")
    print("  properties at the BULK MEAN temperature from our seeder:")
    print(f"\n  {'fluid':<10} {'T_bulk C':>9} {'k_nf':>10} {'Nu = hD/k':>11} {'vs 5.6751':>11}")
    print("  " + "-" * 56)
    best, best_err = None, 1e9
    for name in ("water", "Cu", "CuO", "Al2O3", "SiO2", "FlyAsh"):
        parts = [] if name == "water" else [name]
        phi = 0.0 if name == "water" else 0.05
        ee = estimate_bulk(800, T_NF_IN_K, T_HW_IN_PAPER_K, D_PVC_ALHULAIFI,
                           phi, parts, [40.0] if parts else [],
                           mode=MODE_AS_PUBLISHED)
        nu_i = 267.816981 * D_I / ee["nf"]["k"]
        err = (nu_i / 5.675059321 - 1.0) * 100.0
        print(f"  {name:<10} {ee['T_b_c_C']:>9.2f} {ee['nf']['k']:>10.6f}"
              f" {nu_i:>11.4f} {err:>10.2f}%")
        if abs(err) < best_err:
            best, best_err = name, abs(err)
    print(f"\n  Closest by a wide margin: {best} (off by {best_err:.2f} %).")
    print("  Hypothesis: CuO/H2O at phi = 0.05, d_p = 40 nm, Re_inner = 800, with")
    print("  properties evaluated at the BULK MEAN temperature (not the inlet).")
    e800 = estimate_bulk(800, T_NF_IN_K, T_HW_IN_PAPER_K, D_PVC_ALHULAIFI,
                         0.05, ["CuO"], [40.0], mode=MODE_AS_PUBLISHED)
    k_cuo = e800["nf"]["k"]
    ok &= _chk("k_nf(CuO, 0.05, 40nm, T_bulk)", k_cuo, k_implied, 0.5)
    nu_back = 267.816981 * D_I / k_cuo
    ok &= _chk("Nu = h D / k_nf", nu_back, 5.675059321, 0.5)
    print("  -> two independent routes agree to well under 1 %. This confirms:")
    print("       (a) T in Eqs. (2-9)/(2-10) is in DEGREES CELSIUS;")
    print("       (b) properties are evaluated at the BULK MEAN temperature;")
    print("       (c) the grid study is a CuO case at Re = 800, not pure water.")
    print("     See CONCERNS in 02_GEOMETRY_AND_MESH.md -- it changes what we run")
    print("     at each mesh level. CORRECTIONS s8 records the same conclusion.")
    print()
    print("  And the same case under the CORRECTED model, for the record:")
    e800c = estimate_bulk(800, T_NF_IN_K, T_HW_IN_PAPER_K, D_PVC_ALHULAIFI,
                          0.05, ["CuO"], [40.0], mode=MODE_CORRECTED)
    kc = e800c["nf"]["k"]
    print(f"      k_nf (corrected, normalised) = {kc:.6f} W/m.K")
    print(f"      k_nf (as published)          = {k_cuo:.6f} W/m.K")
    print(f"      k implied by his Table 1     = {k_implied:.6f} W/m.K")
    print(f"      corrected model is {abs(kc/k_implied-1)*100:.2f} % below his value, and no")
    print("      fluid in the matrix can close that gap under the corrected model,")
    print("      because normalised k_nf/k_bf = (1+phi)^1.37 for EVERY material.")
    print("      *** SUPERVISOR QUESTION. *** Either he evaluated Eq. (2-9)")
    print("      unnormalised -- in which case his published k_nf carries the")
    print("      phi-independent offset CORRECTIONS s1 describes -- or he used a")
    print("      form of the equation we have not seen. The reproduction set")
    print("      \"alhulaifi\" therefore runs in as_published mode so that Stage 4")
    print("      and Stage 6 compare like with like. Raise this at the next meeting.")

    # ---------------------------------------------------------------
    print("\nCHECK 6 -- hybrid degeneracy: PALM_ASH+PALM_ASH must equal PALM_ASH alone")
    bf = water_props(298.15)
    h = hybrid_props(0.003, PARTICLES["PALM_ASH"], 40.0,
                     0.003, PARTICLES["PALM_ASH"], 40.0, bf, 25.0)
    s = mixture(0.006, 298.15, ["PALM_ASH"], [40.0])
    for key in ("rho", "k", "mu"):
        ok &= _chk(f"hybrid {key} == single {key}  (40 nm, correlation branch)",
                   h[key], s[key], 0.001)
    print("  Repeated on the MAXWELL/EINSTEIN branch, which is the one the ash")
    print("  actually takes. This is the stronger test: on the correlation branch")
    print("  the normalised k ratio is material-blind, so k degeneracy is trivial;")
    print("  on the Maxwell branch it depends on k_p and can genuinely disagree.")
    hM = hybrid_props(0.003, PARTICLES["PALM_ASH"], DP_ASH_NM,
                      0.003, PARTICLES["PALM_ASH"], DP_ASH_NM, bf, 25.0)
    sM = mixture(0.006, 298.15, ["PALM_ASH"], [DP_ASH_NM])
    for key in ("rho", "k", "mu"):
        ok &= _chk(f"hybrid {key} == single {key}  (12500 nm, Maxwell branch)",
                   hM[key], sM[key], 0.001)
    ok &= _chk("model selected on the ash", 1.0 if sM["k_model"] == "maxwell" else 0.0,
               1.0, 0.0)
    print(f"  [note] the ash is dispatched to k_model = {sM['k_model']!r}, "
          f"mu_model = {sM['mu_model']!r}")
    # Cp differs by design: (2-8) is volume-weighted, (2-15) is mass-weighted.
    print(f"  [note] Cp: hybrid rule (2-15) gives {h['cp']:.3f} J/kg.K, single-particle")
    print(f"         rule (2-8) gives {s['cp']:.3f} J/kg.K. They differ by"
          f" {abs(h['cp']-s['cp'])/s['cp']*100:.3f} % because (2-8) is")
    print("         volume-weighted (Pak & Cho, as Alhulaifi uses it) while (2-15)")
    print("         is mass-weighted (Sundar et al.). Both are as published in")
    print("         TECHNICAL_BASELINE s5. Flagged, not silently reconciled.")

    # ---------------------------------------------------------------
    print("\nCHECK 7 -- Lambda correlation against the same grid-study point")
    mdot800 = mdot_from_Re(800, D_I, e800["nf"]["mu"])
    lam = lambda_fn(mdot800, e800["nf"]["cp"], e800["nf"]["k"])
    print(f"      mdot = {mdot800:.7f} kg/s, Cp = {e800['nf']['cp']:.3f},"
          f" k = {e800['nf']['k']:.6f}")
    print(f"      Lambda (Eq. 29 as coded) = {lam:.5f}")
    print(f"      Nu = 5.8648 Lambda^0.1542 = {nu_lambda(lam):.4f}")
    print(f"      Alhulaifi's own CFD value for that case            = 5.6751")
    print(f"      -> over-prediction of {(nu_lambda(lam)/5.675059321-1)*100:.1f} %.")
    lam_needed = (5.675059321 / 5.8648) ** (1.0 / 0.1542)
    print(f"      Lambda that WOULD give 5.6751 is {lam_needed:.5f}, i.e."
          f" {lam/lam_needed:.2f}x smaller than ours.")
    print("      *** THIS CHECK IS EXPECTED TO MISS. *** The paper defines A and")
    print("      A_tube only as 'surface area, and inner tube area' (p. 8) and its")
    print("      Eq. 28 and Eq. 29 are not consistent with one another. Until the")
    print("      supervisor confirms the convention, treat every Lambda column in")
    print("      the CSV as provisional. This is supervisor question Q5.")
    print()
    print("      UPDATE -- CORRECTIONS s7 resolves this and it is NOT yet coded here.")
    print("      The 28 % gap is the AREA DEFINITION, not the exponent: reading A as")
    print("      the heat-exchanger shell surface (pi x 0.08 x 1.8 = 0.4524 m2) and")
    print("      A_tube as the inner-tube cross-section reproduces his Nusselt number")
    print("      to 0.28 %. lambda_fn() below still uses the old reading, so the")
    print("      Lambda and Nu_lambda CSV columns remain provisional. Recoding it is")
    print("      deliberately OUT OF SCOPE for the CORRECTIONS s1-s3 revision -- it")
    print("      touches no property value and no Fluent input. Logged as the next")
    print("      script task in RESULTS_TO_BRING_BACK/01_PROPERTY_FIX.md.")
    print("      CORRECTIONS s7 also notes it still fails on copper (+11.2 % against")
    print("      his +2.52 %), which is a supervisor question, not a bug.")

    # ---------------------------------------------------------------
    print("\nCHECK 8 -- correlation sanity, pure water at Re = 1200")
    w = water_props(295.15)
    Pr = prandtl(w["mu"], w["cp"], w["k"])
    ok &= _chk("Pr water at 295.15 K", Pr, 6.64, 1.0)
    print(f"      Nu Hausen      {nu_hausen(1200, Pr):.4f}")
    print(f"      Nu Sieder-Tate {nu_sieder_tate(1200, Pr):.4f}")
    print(f"      Nu Shah        {nu_shah(1200, Pr):.4f}")
    print("      All three exceed the fully developed limits 3.66 / 4.36, as they")
    print("      must for a thermally developing flow (TECHNICAL_BASELINE s8).")
    ok &= (nu_hausen(1200, Pr) > 3.66 and nu_sieder_tate(1200, Pr) > 3.66)

    print()
    print("=" * 78)
    print("OVERALL: " + ("ALL CHECKS PASS (Check 7 is a known, documented miss)"
                         if ok else "SOMETHING FAILED -- do not use the output"))
    print("=" * 78)
    print()
    return 0 if ok else 1


# =======================================================================
# 11. SENSITIVITY -- the two numbers that could move the whole ash story
# =======================================================================

def sensitivity() -> None:
    print()
    print("=" * 78)
    print("SENSITIVITY -- the two palm-ash inputs we do not yet own")
    print("=" * 78)

    print("\nA0. HOW THE DENSITY MECHANISM ACTUALLY ENTERS A FIXED-Re MATRIX")
    print("   Worth getting straight before reading the tables. Our matrix fixes")
    print("   the Reynolds number, not the mass flow. From Eq. 4,")
    print("       mdot = Re pi D mu_nf / 4     and     V = mdot/(rho_nf A_c)")
    print("   so at fixed Re,  V = Re mu_nf / (rho_nf D).")
    print("   Eq. (2-10) for mu_nf contains phi, T and d_p ONLY -- no particle")
    print("   property. So at a given phi, d_p and bulk temperature, every")
    print("   nanofluid in the matrix has the SAME viscosity and therefore the")
    print("   SAME mass flow rate. Comparing two nanofluids at the same Re is")
    print("   therefore automatically a comparison at fixed mdot, and V scales as")
    print("   1/rho_nf exactly as Alhulaifi (2025, p. 5) describes. Demonstration,")
    print("   at phi = 0.05, d_p = 40 nm, Re = 2000, his geometry:")
    print()
    hdr0 = (f"   {'fluid':<8} {'rho_p':>7} {'rho_nf':>9} {'mu_nf':>12} "
            f"{'mdot':>10} {'V_mean':>9} {'V vs Cu':>9} {'dP (Pa)':>9}")
    print(hdr0)
    print("   " + "-" * (len(hdr0) - 3))
    ref_V = None
    for name in ("Cu", "CuO", "Al2O3", "SiO2", "FlyAsh"):
        c = build_case("alhulaifi", name, 0.05, [name], [DP_COMMERCIAL_NM], 2000)
        if ref_V is None:
            ref_V = c["V_mean_nf_m_s"]
        print(f"   {name:<8} {PARTICLES[name]['rho']:>7.0f} {c['rho_nf']:>9.2f} "
              f"{c['mu_nf']:>12.6e} {c['mdot_nf_kg_s']:>10.6f} "
              f"{c['V_mean_nf_m_s']:>9.5f} {(c['V_mean_nf_m_s']/ref_V-1)*100:>8.1f}%"
              f" {c['dP_inner_HP_Pa']:>9.2f}")
    print()
    print("   The mdot column is constant to 3 significant figures across all five")
    print("   fluids, and V rises monotonically as rho_p falls -- Fly-Ash is the")
    print("   fastest and has the largest pressure drop, which is exactly the")
    print("   ordering of Alhulaifi's Figs. 6 and 7. The mechanism reproduces.")

    print("\nA. PARTICLE DENSITY rho_p -- what our unmeasured value is worth")
    print("   Alhulaifi (2025) Table 2 lists Fly-Ash at rho_p = 600 kg/m3. A true")
    print("   particle density of 600 kg/m3 is below water; fly ash powder has a")
    print("   LOOSE BULK density near that figure but a true particle density in")
    print("   the 2000-2600 kg/m3 range. Our own pycnometer number settles it for")
    print("   the palm ash. Until then, here is what the choice costs at our loadings.")
    print()
    print("   Palm ash at phi = 0.6 %, Re = 2000, rig geometry and 55 C hot inlet.")
    print("   d_p is held at the measured 12500 nm so only rho_p moves. The row at")
    print("   2200 is the CORRECTIONS s3 value the script now carries; 1900 and 2600")
    print("   bracket the expected range; 2500 is the pre-correction value and the")
    print("   reference column; 600 is Alhulaifi's fly-ash figure, shown only to make")
    print("   the point that it is a poured-bed density and cannot be a particle:")
    hdr = (f"   {'rho_p':>8} {'rho_nf':>10} {'V_mean':>10} "
           f"{'V vs 2500':>10} {'dP (Pa)':>9} {'dP vs 2500':>11}")
    print(hdr)
    print("   " + "-" * (len(hdr) - 3))
    saved = PARTICLES["PALM_ASH"]["rho"]
    PARTICLES["PALM_ASH"]["rho"] = 2500.0
    ref = build_case("rig", "WA_0p6", 0.006, ["PALM_ASH"], [DP_ASH_NM], 2000)
    PARTICLES["PALM_ASH"]["rho"] = saved
    for rp in (600.0, 1500.0, 1900.0, 2200.0, 2500.0, 2600.0, 3000.0):
        PARTICLES["PALM_ASH"]["rho"] = rp
        c = build_case("rig", "WA_0p6", 0.006, ["PALM_ASH"], [DP_ASH_NM], 2000)
        PARTICLES["PALM_ASH"]["rho"] = saved
        print(f"   {rp:>8.0f} {c['rho_nf']:>10.3f} {c['V_mean_nf_m_s']:>10.5f} "
              f"{(c['V_mean_nf_m_s']/ref['V_mean_nf_m_s']-1)*100:>9.2f}% "
              f"{c['dP_inner_HP_Pa']:>9.2f} "
              f"{(c['dP_inner_HP_Pa']/ref['dP_inner_HP_Pa']-1)*100:>10.2f}%")
    print()
    print("   READ THIS, TWICE. At phi = 0.6 % the whole rho_p question is worth")
    print("   about 1 % in velocity. Alhulaifi's +17 % Nusselt gain is at phi = 5 %,")
    print("   more than eight times our loading, and the density term enters through")
    print("   phi*(rho_p - rho_bf), so it scales roughly with phi. Two consequences:")
    print("     1. Our ash EXPERIMENT will not show +17 %. Expect a low single-digit")
    print("        effect. Write that expectation into the report BEFORE the data")
    print("        arrives, so a small measured number reads as a confirmed")
    print("        prediction rather than a disappointment.")
    print("     2. rho_p still has to be measured, because it sets phi itself: a")
    print("        wrong rho_p turns a weighed mass into the wrong volume fraction")
    print("        on every ash run, and no correction downstream recovers it")
    print("        (SEM2_SCOPE s3). Its leverage is on the x-axis, not the y-axis.")

    print("\nB. PARTICLE DIAMETER d_p IN Eqs. (2-9) AND (2-10)")
    print("   Settling classification gives a 10-15 um cut (REALITY_AND_CORRECTIONS")
    print("   s5). The correlations are stated valid for 20-150 nm. Entering 12500 nm")
    print("   is an extrapolation of roughly two orders of magnitude.")
    print()
    print("   CORRECTIONS s2 removes that extrapolation: the model selector below")
    print("   switches to Maxwell + Einstein the moment d_p leaves the window, so the")
    print("   bottom two rows are no longer an extrapolation of anything.")
    print()
    hdr2 = (f"   {'d_p (nm)':>10} {'k_nf':>10} {'k_nf/k_w':>10} {'mu_nf':>12} "
            f"{'mu_nf/mu_w':>11}  {'k model':<18} status")
    print(hdr2)
    print("   " + "-" * (len(hdr2) - 3))
    for dp, status in ((40.0, "inside validity"),
                       (150.0, "validity edge -- the capped option"),
                       (1000.0, "1 um"),
                       (12500.0, "our measured cut")):
        c = build_case("rig", "WA_0p6", 0.006, ["PALM_ASH"], [dp], 2000)
        w = water_props(c["T_bulk_nf_C"] + 273.15)
        print(f"   {dp:>10.0f} {c['k_nf']:>10.5f} {c['k_nf']/w['k']:>10.4f} "
              f"{c['mu_nf']:>12.6e} {c['mu_nf']/w['mu']:>11.4f}  "
              f"{c['k_model']:<18} {status}")
    print()
    print("   READ THIS, AND NOTE WHAT CHANGED. Under the OLD model the d_p term was")
    print("   not small: going from 40 nm to 12500 nm dropped the predicted k_nf by")
    print("   roughly 13 % for purely dimensional reasons, and that fed straight into")
    print("   Nu = h D / k_nf. Under the corrected model the two micron rows are")
    print("   computed by Maxwell, which has no d_p term at all, so the k_nf column")
    print("   is now FLAT across particle size -- as it should be for a continuum")
    print("   effective-medium result. The 'cap d_p at 150 nm' decision that")
    print("   08_VALIDATION_WORKBOOK.md s6 was holding open is therefore CLOSED: it")
    print("   was a workaround for a correlation that should not have been used at")
    print("   all. No extra solves are needed for it. What IS still open is the")
    print("   Einstein viscosity, which is [PROVISIONAL] until the team's own measured")
    print("   mu ratio arrives from ash protocol step B4 (CORRECTIONS s2).")
    print()


# =======================================================================
# 12. CLI
# =======================================================================

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Nanofluid property calculator and Fluent input generator "
                    "for SDP2 (Yanbu Industrial College).")
    ap.add_argument("--verify", action="store_true",
                    help="reproduce published values and stop")
    ap.add_argument("--matrix", action="store_true",
                    help="build the full case matrix -> CSV + Fluent blocks")
    ap.add_argument("--set", action="append", choices=list(CASE_SETS.keys()),
                    help="restrict --matrix to one case set (repeatable)")
    ap.add_argument("--case", metavar="CASE_ID",
                    help="print the Fluent block for one case id")
    ap.add_argument("--zero", action="store_true",
                    help="the CORRECTIONS s1 phi = 0 proof, on its own")
    ap.add_argument("--compare", action="store_true",
                    help="before/after CORRECTIONS s1-s3, every fluid in every set")
    ap.add_argument("--sensitivity", action="store_true",
                    help="palm-ash rho_p and d_p sensitivity tables")
    ap.add_argument("--outdir", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "results"),
        help="where the CSV and the Fluent blocks are written")
    args = ap.parse_args(argv)

    if not any((args.verify, args.matrix, args.case, args.sensitivity,
                args.zero, args.compare)):
        ap.print_help()
        return 0

    rc = 0
    if args.zero:
        rc = 0 if zero_proof() else 1
    if args.verify:
        rc = verify()
    if args.compare:
        compare()
    if args.sensitivity:
        sensitivity()

    if args.matrix or args.case:
        rows = all_cases(args.set)
        if args.case:
            hit = [r for r in rows if r["case_id"] == args.case]
            if not hit:
                print(f"No case named {args.case!r}. Available ids:", file=sys.stderr)
                for r in rows:
                    print("  " + r["case_id"], file=sys.stderr)
                return 2
            print(fluent_block(hit[0]))
            return rc

        os.makedirs(args.outdir, exist_ok=True)
        csv_path = os.path.join(args.outdir, "case_matrix.csv")
        txt_path = os.path.join(args.outdir, "fluent_inputs.txt")
        write_csv(rows, csv_path)
        with open(txt_path, "w", encoding="utf-8") as fh:
            fh.write("Fluent input blocks -- generated by 04_PROPERTY_CALCULATOR.py\n")
            fh.write("Paste values straight into the named panels. Do not retype.\n\n")
            for r in rows:
                fh.write(fluent_block(r))
                fh.write("\n")

        n_ph = sum(1 for r in rows if r["prop_status"] == "PLACEHOLDER")
        n_rep = sum(1 for r in rows if r["prop_status"] == "REPRODUCTION-ONLY")
        n_max = sum(1 for r in rows if "maxwell" in r["k_model"])
        n_ein = sum(1 for r in rows if "einstein" in r["mu_model"])
        print(f"\nWrote {len(rows)} cases")
        print(f"  CSV            {csv_path}")
        print(f"  Fluent blocks  {txt_path}")
        for s in (args.set or list(CASE_SETS.keys())):
            n = sum(1 for r in rows if r["set"] == s)
            print(f"  set {s:<10} {n} cases")
        print(f"\n  property model  {n_max} of {len(rows)} rows use Maxwell for k_nf "
              "(d_p outside 20-150 nm)")
        print(f"                  {n_ein} of {len(rows)} rows use Einstein for mu_nf "
              "[PROVISIONAL]")
        if n_rep:
            print(f"\n  ** {n_rep} rows are REPRODUCTION-ONLY (set 'alhulaifi', as_published")
            print("     mode). They exist to reproduce his published numbers and must NOT")
            print("     be reported as our own results. See section 4A.")
        if n_ph:
            print(f"\n  !! {n_ph} of {len(rows)} cases carry a PLACEHOLDER property.")
            print("     Those rows are not reportable until the placeholder is replaced.")
            print("     Run --sensitivity to see what the placeholder costs.")
            print("     Still outstanding: rho_p (pycnometer), k_p and cp_p for the palm")
            print("     ash, and every TiO2 property (supplier CoA / supervisor).")
    return rc


if __name__ == "__main__":
    sys.exit(main())
