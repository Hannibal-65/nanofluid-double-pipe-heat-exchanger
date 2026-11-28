#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_case.py  --  version 3 (campaign V2, 170 cases) + campaign-V3 changes
========================================================================
Run ONE row of campaign/campaign_matrix.csv end to end, and keep
everything it produces.

  Senior Design Project 2, Yanbu Industrial College
  v2 22 Sep 2026 (previous campaign)  ·  v3 23 Sep 2026 (campaign V2)
  V3 24 Sep 2026 (campaign V3): every changed line carries "# V3:" and a reason;
     the full list is in 01_WHAT_CHANGED_SINCE_V2.md.  In short --
     properties from 06_PROPERTY_MODELS_V4.py (hybrid_blend, cp_rule_override,
     basefluid = frozen_inlet); mdot_override_kg_s fixes the flow and makes Re an
     output (Re_actual); frozen_inlet runs ONE pass; gate G20 checks the flow
     setting; N/A gates are printed as N/A.
  V4 30 Sep 2026 (campaign V4): every changed line carries "# V4:" and a reason;
     the full list is in 01_WHAT_CHANGED_SINCE_V3.md.  In short --
     properties from 07_PROPERTY_MODELS_V5.py (mu_rule_override, the GENERIC fluid,
     the mixture-model particle phase); the NEW STOPPING RULE (cap 6000, stability
     run from the row's stability_iters, gate G21 on the inner-wall temperature
     drift: hard on block C, soft elsewhere); block P rows (multiphase = mixture)
     get their journal from P_mixture_template.jou; G18 now needs all four property
     columns; the Fluent version is read correctly; a re-run keeps the previous
     summary.json as summary_superseded_<time>.json.

WHAT v3 ADDS  (01_WHAT_CHANGED_SINCE_V2.md §3)
  1. Driven by the campaign matrix: one row = one case, every switch on the row.
  2. Properties from 05_PROPERTY_MODELS_V3.py -- three models, shapes, hybrids.
  3. basefluid = variable: 51-knot piecewise-linear tables for rho, Cp, k, mu.
     The TUI chain was probed on 23 Sep; see WORK_LOG.md. Verified by G18
     against CELL-CENTRED values (node values mislead -- see the log).
  4. Convective outer wall on the rig set (h = 1.2575, T_inf = 298.15).
  5. THREE heat transfer coefficients every case: bulk-mean, inlet-reference,
     log-mean. Never quote one without saying which.
  6. export_tier F (stride 1) or S (stride 10).
  7. Gates G14-G19 added; G11 conditional on an adiabatic outer wall.

USAGE
  python run_case.py --case B0_alh_CuO_p050_asp_Re800
  python run_case.py --case X --dry-run        # write the pass-1 journal only
  python run_case.py --case X --repost         # rebuild data, no Fluent
  python run_case.py --case X --stability-iters 3000   # V4: override the row's stability run
  python run_case.py --list [--block B3]

NO DEPENDENCIES beyond the Python 3 standard library.
========================================================================
"""

import argparse
import csv
import datetime
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time

VERSION = "3.0+V3+V4 (2026-09-30)"  # V4: marks journals and summaries written by the V4 code

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
MATRIX = os.path.join(PKG, "campaign", "campaign_matrix.csv")
DATA_ROOT = os.path.join(PKG, "RESULTS_TO_BRING_BACK", "data")
WORK_ROOT = "H:/SDP2/CFD/campaign_v4"  # V4: keeps V4 work folders apart from V2's and V3's
MESH_DIR = os.path.join(HERE, "mesh", "out")
P_TEMPLATE = os.path.join(HERE, "P_mixture_template.jou")  # V4: block P's journal; TUI edits go there, never here

sys.path.insert(0, HERE)
import cfdpost  # noqa: E402

PROPMODELS = "07_PROPERTY_MODELS_V5.py"  # V4: V5 imports the byte-identical 06 and adds the three V4 items
_spec = importlib.util.spec_from_file_location("pm", os.path.join(HERE, PROPMODELS))  # V4: was 06_PROPERTY_MODELS_V4.py
pm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pm)
V2 = pm.V2                      # the corrected calculator, for mdot_annulus and the correlations

D_I, D_O, L = 0.014, 0.016, 1.8
A_I = math.pi * D_I * L                 # 0.079168135 m2  (gate G14)
A_O = math.pi * D_O * L
A_C = math.pi * D_I ** 2 / 4.0

MIN_PASSES, MAX_PASSES, TOL_SHIFT_C = 2, 4, 0.25
STAB_ITERS = 100                        # V4: now ONLY the G05 window (G05 is unchanged)
STAB_DEFAULT = 300                      # V4: stability run when a row has no stability_iters (F-285)
ITER_CAP = 6000                         # V4: iteration cap for every row, was 4000 (F-286)
G_WALL_K, G21_WINDOW, G21_HARD_BLOCKS = 2e-4, 100, ("C",)  # V4: gate G21, wall drift (F-285)
HW_SEED_DROP_K = 1.2                    # hot-side bulk seed = T_hw_in - this; pass 2 corrects it

# gate thresholds
G_MDOT_PCT, G_TIN_K, G_VEL_PCT, G_STAB_K = 0.1, 0.01, 0.5, 0.01
G_BAL_PCT, G_CU_PCT, G_INT_PCT = 0.5, 0.5, 0.5
G_AREA_PCT, G_THW_K, G_PWL_FRAC, G_CONV_PCT = 0.1, 0.01, 5e-4, 1.0

CONV_H, CONV_TINF = 1.2575, 298.15      # rig outer wall, 04_MODEL_SPEC §5


# =====================================================================
# 1. FLUENT
# =====================================================================

def find_fluent(explicit=None):
    if explicit:
        return explicit
    root = os.environ.get("AWP_ROOT261")
    if not root and sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                                r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment") as k:
                root = winreg.QueryValueEx(k, "AWP_ROOT261")[0]
        except OSError:
            root = None
    root = root or r"H:\ANSYS Inc\ANSYS Student\v261"
    exe = os.path.join(root, "fluent", "ntbin", "win64", "fluent.exe")
    if not os.path.exists(exe):
        raise SystemExit("Fluent not found at %r. Open a NEW terminal, or pass --fluent." % exe)
    return exe


def kill_leftovers():
    if sys.platform != "win32":
        return
    for im in ("cx2610.exe", "fl_mpi2610.exe", "mpiexec.exe"):
        subprocess.run(["taskkill", "/F", "/IM", im],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# =====================================================================
# 2. MATRIX, PROPERTIES, FLOWS
# =====================================================================

def load_rows():
    with open(MATRIX, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def props_for(row, T_nf_K, T_hw_K):
    """The four Fluent inputs for both fluids at the given bulk temperatures."""
    nf = pm._row_props(row, T_nf_K)
    hw = pm.properties("model_A", "none", 0.0, T_hw_K)      # the annulus is pure water
    return {"nf": nf, "hw": hw, "T_bulk_nf_K": T_nf_K, "T_bulk_hw_K": T_hw_K}


def flows_for(row, p):
    bore = float(row["bore_m"])
    md = pm.mdot_override(row)  # V3: a fixed mass flow (blocks E, EM) replaces Re*pi*D*mu/4
    return {"mdot_nf": md if md is not None else pm.mdot_from_Re(float(row["Re_inner"]), p["nf"]["mu"]),  # V3: override first
            "mdot_hw": V2.mdot_annulus(float(row["Re_annulus"]), bore, p["hw"]["mu"])}


def water_table(lo=290.0, hi=340.0, n=51):
    step = (hi - lo) / (n - 1)
    T = [lo + i * step for i in range(n)]
    return {"rho": [(t, pm.rho_w(t)) for t in T], "cp": [(t, pm.cp_w(t)) for t in T],
            "k": [(t, pm.k_w(t)) for t in T], "mu": [(t, pm.mu_w(t)) for t in T]}


def nf_table(row, lo=290.0, hi=340.0, n=51):
    """The full property model evaluated at every knot -- never a scaled water
    table (04_MODEL_SPEC §4: the ratio drifts up to 0.36 % at phi = 5 %)."""
    step = (hi - lo) / (n - 1)
    out = {"rho": [], "cp": [], "k": [], "mu": []}
    for i in range(n):
        T = lo + i * step
        p = pm._row_props(row, T)
        for key in out:
            out[key].append((T, p[key]))
    return out


def interp_table(pts, x):
    if x <= pts[0][0]:
        return pts[0][1]
    if x >= pts[-1][0]:
        return pts[-1][1]
    for i in range(len(pts) - 1):
        if pts[i][0] <= x <= pts[i + 1][0]:
            t = (x - pts[i][0]) / (pts[i + 1][0] - pts[i][0])
            return pts[i][1] + t * (pts[i + 1][1] - pts[i][1])
    return pts[-1][1]


def pwl(pts):
    return "piecewise-linear %d %s" % (len(pts), " ".join("%.6f %.10g" % p for p in pts))


# =====================================================================
# 3. THE JOURNAL
# =====================================================================

HEAD = """; =====================================================================
; {case_id} -- PASS {npass}
; run_case.py v{version}, {stamp}
; mesh {mesh}   model {prop_model}   basefluid {basefluid}   outer wall {outer_wall}
; properties at T_bulk,nf = {tb:.4f} K   T_bulk,hw = {tbh:.4f} K
; =====================================================================
/file/set-batch-options no yes yes
/file/read-case "{mesh_fwd}"
/define/models/axisymmetric? yes
/define/models/energy? yes no no no yes
/define/models/viscous/laminar? yes
"""

TAIL = """
/report/reference-values/temperature 295.15
/report/reference-values/length 0.014
/report/reference-values/area 0.00015394
/solve/set/p-v-coupling 20
/solve/set/discretization-scheme/pressure 12
/solve/set/discretization-scheme/mom 1
/solve/set/discretization-scheme/temperature 1
/solve/monitors/residual/convergence-criteria 1e-6 1e-6 1e-6 1e-6
/solve/report-definitions/add tout-nf surface-massavg field temperature surface-names nf_outlet () quit
/solve/report-definitions/add thw-out surface-massavg field temperature surface-names hw_outlet () quit
/solve/report-definitions/add twall-i surface-areaavg field temperature surface-names wall_inner_tube () quit
/solve/report-definitions/add pin-nf surface-areaavg field pressure surface-names nf_inlet () quit
/solve/report-files/add monitors report-defs tout-nf thw-out twall-i pin-nf () file-name "{mon}" quit
/solve/initialize/hyb-initialization
(display "==== PRE-ITERATION CHECK ====")(newline)
/report/fluxes/mass-flow no nf_inlet () no
(display "---- AREA_wall_inner_tube ----")(newline)
/report/surface-integrals/area wall_inner_tube () no
(display "---- AREA_wall_outer_pvc ----")(newline)
/report/surface-integrals/area wall_outer_pvc () no
(display "==== SOLVE START ====")(newline)
/solve/iterate {iters}
(display "==== SOLVE END ====")(newline)
(display "==== STABILITY START ====")(newline)
/solve/monitors/residual/convergence-criteria 1e-12 1e-12 1e-12 1e-12
/solve/iterate {stab}
(display "==== STABILITY END ====")(newline)
(display "---- T_wall_i ----")(newline)
/report/surface-integrals/area-weighted-avg wall_inner_tube () temperature no
(display "---- T_wall_o ----")(newline)
/report/surface-integrals/area-weighted-avg wall_outer_tube () temperature no
(display "---- T_pvc ----")(newline)
/report/surface-integrals/area-weighted-avg wall_outer_pvc () temperature no
(display "---- T_nf_out ----")(newline)
/report/surface-integrals/mass-weighted-avg nf_outlet () temperature no
(display "---- T_nf_in ----")(newline)
/report/surface-integrals/mass-weighted-avg nf_inlet () temperature no
(display "---- T_hw_out ----")(newline)
/report/surface-integrals/mass-weighted-avg hw_outlet () temperature no
(display "---- T_hw_in ----")(newline)
/report/surface-integrals/mass-weighted-avg hw_inlet () temperature no
(display "---- P_nf_in ----")(newline)
/report/surface-integrals/area-weighted-avg nf_inlet () pressure no
/report/surface-integrals/area-weighted-avg nf_outlet () pressure no
(display "---- P_hw ----")(newline)
/report/surface-integrals/area-weighted-avg hw_inlet () pressure no
/report/surface-integrals/area-weighted-avg hw_outlet () pressure no
(display "---- U_nf_in ----")(newline)
/report/surface-integrals/area-weighted-avg nf_inlet () axial-velocity no
(display "---- Q_wall_i ----")(newline)
/report/fluxes/heat-transfer no wall_inner_tube () no
(display "---- Q_zones ----")(newline)
/report/fluxes/heat-transfer no wall_inner_tube wall_outer_tube wall_outer_pvc wall_end_left wall_end_right () no
(display "---- mass flow balance ----")(newline)
/report/fluxes/mass-flow no nf_inlet nf_outlet hw_inlet hw_outlet () no
/file/export/ascii "{ex_field}" int_fluid_inner int_solid_copper int_fluid_annulus () no temperature axial-velocity radial-velocity pressure () no
/file/export/ascii "{ex_wall_i}" wall_inner_tube () no temperature heat-flux () yes
/file/export/ascii "{ex_wall_o}" wall_outer_tube () no temperature heat-flux () yes
/file/export/ascii "{ex_axis}" axis () no temperature axial-velocity pressure () no
{extra_export}/file/write-case-data "{outcas}"
(display "==== CASE COMPLETE ====")(newline)
/exit yes
"""


def materials_block(row, p, tables):
    name = "nf_" + re.sub(r"[^A-Za-z0-9]+", "_", row["case_id"]).lower()[:26]
    if row["basefluid"] == "variable":
        nf = ("/define/materials/change-create air %s yes %s yes %s yes %s yes %s no no no no"
              % (name, pwl(tables["nf"]["rho"]), pwl(tables["nf"]["cp"]),
                 pwl(tables["nf"]["k"]), pwl(tables["nf"]["mu"])))
        hw = ("/define/materials/change-create air hot_water yes %s yes %s yes %s yes %s no no no no"
              % (pwl(tables["hw"]["rho"]), pwl(tables["hw"]["cp"]),
                 pwl(tables["hw"]["k"]), pwl(tables["hw"]["mu"])))
    else:
        f = lambda d: ("yes constant %.9f yes constant %.9f yes constant %.11f yes constant %.13e"
                       % (d["rho"], d["cp"], d["k"], d["mu"]))
        nf = "/define/materials/change-create air %s %s no no no no" % (name, f(p["nf"]))
        hw = "/define/materials/change-create air hot_water %s no no no no" % f(p["hw"])
    cu = "/define/materials/change-create aluminum copper_sdp2 yes constant 8960 yes constant 385 yes constant 385 no"
    return name, "\n".join([nf, hw, cu])


def build_journal(row, npass, p, flows, temps, tables, paths, iters, tier,
                  stab=STAB_ITERS):  # V4: the stability run is a row property now (default = V3's 100)
    name, mats = materials_block(row, p, tables)
    zones = "\n".join([
        "/define/boundary-conditions/fluid fluid_inner yes %s no no no no no no" % name,
        "/define/boundary-conditions/fluid fluid_annulus yes hot_water no no no no no no",
        "/define/boundary-conditions/solid solid_copper yes copper_sdp2 no no no no no no",
        "/define/boundary-conditions/mass-flow-inlet nf_inlet yes yes no %.9f no %.2f no 0 no yes"
        % (flows["mdot_nf"], float(row["T_nf_in_K"])),
        "/define/boundary-conditions/mass-flow-inlet hw_inlet yes yes no %.9f no %.2f no 0 no yes"
        % (flows["mdot_hw"], float(row["T_hw_in_K"])),
        "/define/boundary-conditions/pressure-outlet nf_outlet yes no 0 no %.2f no yes yes no no"
        % temps["T_nf_out_bf"],
        "/define/boundary-conditions/pressure-outlet hw_outlet yes no 0 no %.2f no yes yes no no"
        % temps["T_hw_out_bf"],
    ])
    if row["outer_wall"] != "adiabatic":
        # Probed 23 Sep 2026 IN THE PRODUCTION CONTEXT. With the viscous model set to
        # LAMINAR, Fluent does NOT ask the four wall-roughness questions it asks under
        # its default (turbulent) model, so this chain is four answers shorter than the
        # first probe suggested. Answers, in order: thickness-profile / thickness /
        # heat-gen-profile / heat-gen / material / change-thermal-BC -> convection /
        # h-profile / h / Tinf-profile / Tinf / wall-motion / shear /
        # augmentation-profile / augmentation.
        zones += ("\n/define/boundary-conditions/wall wall_outer_pvc no 0 no 0 no yes convection "
                  "no %.4f no %.2f no no no 1" % (CONV_H, CONV_TINF))
    extra = ""
    if row["basefluid"] == "variable":
        # cell-centred properties, for gate G18. Deleted after the check.
        extra = ('/file/export/ascii "%s" int_fluid_inner () no temperature density '
                 'specific-heat-cp thermal-conductivity viscosity-lam () yes\n' % paths["ex_props"])
    body = HEAD.format(case_id=row["case_id"], npass=npass, version=VERSION,
                       stamp=time.strftime("%Y-%m-%d %H:%M:%S"), mesh=row["mesh"],
                       mesh_fwd=paths["mesh"].replace("\\", "/"), prop_model=row["prop_model"],
                       basefluid=row["basefluid"], outer_wall=row["outer_wall"],
                       tb=p["T_bulk_nf_K"], tbh=p["T_bulk_hw_K"])
    body += mats + "\n" + zones + "\n"
    body += TAIL.format(mon=paths["mon"], iters=iters, stab=stab,  # V4: was stab=STAB_ITERS
                        ex_field=paths["ex_field"], ex_wall_i=paths["ex_wall_i"],
                        ex_wall_o=paths["ex_wall_o"], ex_axis=paths["ex_axis"],
                        extra_export=extra, outcas=paths["outcas"])
    return body


# V4: BLOCK P -- the Fluent MIXTURE model.  The whole journal comes from a TEXT TEMPLATE,
# V4: scripts/P_mixture_template.jou, so that the TUI chains (which could not be probed on
# V4: the Mac) are fixed on the PC by editing text, never Python (00_PROTOCOL.md s9.2).
# V4: Values enter only through @NAME@ placeholders filled here; a template that still holds
# V4: an unfilled @NAME@ is refused.  Single-phase rows never reach this function.
P_PLACEHOLDER = re.compile(r"@([A-Z0-9_]+)@")  # V4


def build_journal_mixture(row, npass, p, flows, temps, tables, paths, iters, stab):  # V4
    mt = tables["mix"]  # V4: particle phase from 07 (k_eff, mu_eff, rho_p, cp_p, d_p)
    phi = mt["phi"]  # V4
    rho_in = interp_table(tables["nf"]["rho"], float(row["T_nf_in_K"]))  # V4: set B at the inlet
    rho_w_in = interp_table(tables["hw"]["rho"], float(row["T_nf_in_K"]))  # V4
    y1 = (1.0 - phi) * rho_w_in / rho_in  # V4: mass fraction of the primary phase at the inlet
    vals = {  # V4
        "CASE_ID": row["case_id"], "NPASS": str(npass), "VERSION": VERSION,
        "STAMP": time.strftime("%Y-%m-%d %H:%M:%S"), "MESH": row["mesh"],
        "MESH_FWD": paths["mesh"].replace("\\", "/"),
        "TB": "%.4f" % p["T_bulk_nf_K"], "TBH": "%.4f" % p["T_bulk_hw_K"],
        "PHI": "%.6g" % phi, "DP_M": "%.6g" % mt["dp_m"], "PARTICLE": mt["particle"],
        "HW_RHO": pwl(tables["hw"]["rho"]), "HW_CP": pwl(tables["hw"]["cp"]),
        "HW_K": pwl(tables["hw"]["k"]), "HW_MU": pwl(tables["hw"]["mu"]),
        "P_RHO": "%.9f" % mt["rho"], "P_CP": "%.9f" % mt["cp"],
        "P_K": pwl(mt["k"]), "P_MU": pwl(mt["mu"]),
        "MDOT_NF": "%.9f" % flows["mdot_nf"],
        "MDOT_NF_P1": "%.9f" % (flows["mdot_nf"] * y1),
        "MDOT_NF_P2": "%.9f" % (flows["mdot_nf"] * (1.0 - y1)),
        "MDOT_HW": "%.9f" % flows["mdot_hw"],
        "T_NF_IN": "%.2f" % float(row["T_nf_in_K"]), "T_HW_IN": "%.2f" % float(row["T_hw_in_K"]),
        "T_NF_OUT_BF": "%.2f" % temps["T_nf_out_bf"], "T_HW_OUT_BF": "%.2f" % temps["T_hw_out_bf"],
        "MON": paths["mon"], "ITERS": str(iters), "STAB": str(stab),
        "EX_FIELD": paths["ex_field"], "EX_WALL_I": paths["ex_wall_i"],
        "EX_WALL_O": paths["ex_wall_o"], "EX_AXIS": paths["ex_axis"],
        "EX_PROPS": paths["ex_props"], "EX_PHASE": paths["ex_phase"], "OUTCAS": paths["outcas"],
    }
    if not os.path.exists(P_TEMPLATE):  # V4
        raise SystemExit("block P template not found: %s" % P_TEMPLATE)
    body = open(P_TEMPLATE, encoding="utf-8").read()  # V4
    body = P_PLACEHOLDER.sub(lambda m: vals.get(m.group(1), m.group(0)), body)  # V4
    left = sorted(set(P_PLACEHOLDER.findall(body)))  # V4
    if left:  # V4: never hand Fluent a journal with a hole in it
        raise SystemExit("P_mixture_template.jou: unfilled placeholder(s) %s" % left)
    return body  # V4


def mixture_post(path, phi):  # V4: block P -- how far the particles left the uniform state
    """Read the optional phase export (volume fraction, drift/slip velocity).  Column names
    are matched loosely because Fluent's names for them were not verified on the Mac."""
    if not os.path.exists(path):
        return {"reported": False, "note": "phase export not written (see the P template)"}
    try:
        hdr, rows = cfdpost.read_export(path)
    except Exception as exc:  # noqa: BLE001
        return {"reported": False, "note": "unreadable phase export: %s" % exc}
    out = {"reported": True, "columns": hdr, "cells": len(rows)}
    vof = [h for h in hdr if "vof" in h.lower() or "volume-fraction" in h.lower()]
    vel = [h for h in hdr if any(s in h.lower() for s in ("drift", "slip", "relative"))]
    if vof and rows:
        v = [r[vof[0]] for r in rows]
        out.update(vof_column=vof[0], vof_min=min(v), vof_max=max(v),
                   vof_max_dev_rel=max(abs(x / phi - 1.0) for x in v) if phi else None)
    if vel and rows:
        out.update(slip_columns=vel,
                   slip_max_m_s=max(max(abs(r[c]) for c in vel) for r in rows))
    return out


# =====================================================================
# 4. PARSING
# =====================================================================

NUM = r"(-?\d+\.?\d*(?:[eE][-+]?\d+)?)"
ITER_RE = re.compile(r"^\s*(\d+)\s+" + r"\s+".join([NUM] * 4), re.M)


def _after(txt, marker, pat, nth=0):
    i = txt.find(marker)
    if i < 0:
        return None
    ms = re.findall(pat, txt[i:])
    return float(ms[nth]) if len(ms) > nth else None


def _section(txt, a, b):
    i, j = txt.find(a), txt.find(b)
    return "" if i < 0 else (txt[i:j] if j > i else txt[i:])


def parse(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    main = _section(txt, "==== SOLVE START ====", "==== SOLVE END ====")
    stab = _section(txt, "==== STABILITY START ====", "==== STABILITY END ====")
    zq = _section(txt, "---- Q_zones", "---- mass flow balance")
    mf = _section(txt, "---- mass flow balance", "==== CASE COMPLETE")
    conv = re.search(r"!\s*(\d+)\s+solution is converged", main)
    r = {
        "T_wall": _after(txt, "---- T_wall_i", r"wall_inner_tube\s+" + NUM),
        "T_wall_o": _after(txt, "---- T_wall_o", r"wall_outer_tube\s+" + NUM),
        "T_pvc": _after(txt, "---- T_pvc", r"wall_outer_pvc\s+" + NUM),
        "T_nf_out": _after(txt, "---- T_nf_out", r"nf_outlet\s+" + NUM),
        "T_nf_in": _after(txt, "---- T_nf_in", r"nf_inlet\s+" + NUM),
        "T_hw_out": _after(txt, "---- T_hw_out", r"hw_outlet\s+" + NUM),
        "T_hw_in": _after(txt, "---- T_hw_in", r"hw_inlet\s+" + NUM),
        "P_in": _after(txt, "---- P_nf_in", r"nf_inlet\s+" + NUM),
        "P_out": _after(txt, "---- P_nf_in", r"nf_outlet\s+" + NUM),
        "P_hw_in": _after(txt, "---- P_hw", r"hw_inlet\s+" + NUM),
        "P_hw_out": _after(txt, "---- P_hw", r"hw_outlet\s+" + NUM),
        "U_in": _after(txt, "---- U_nf_in", r"nf_inlet\s+" + NUM),
        "Q_wall": _after(txt, "---- Q_wall_i", r"wall_inner_tube\s+" + NUM),
        "area_inner": _after(txt, "---- AREA_wall_inner_tube", r"wall_inner_tube\s+" + NUM),
        "area_pvc": _after(txt, "---- AREA_wall_outer_pvc", r"wall_outer_pvc\s+" + NUM),
        "mdot_pre": _after(txt, "==== PRE-ITERATION CHECK", r"nf_inlet\s+" + NUM),
        "backflow_total": len(re.findall(r"reversed flow", txt, re.I)),
        "backflow_after_conv": len(re.findall(r"reversed flow", stab, re.I)),
        "converged": conv is not None,
        "iter_converged": int(conv.group(1)) if conv else None,
        "complete": "==== CASE COMPLETE ====" in txt,
        "errors": re.findall(r"^Error:.*$", txt, re.M)[:5],
    }
    m = re.search(r"Welcome to ANSYS Fluent\s+([^\r\n]+?)\s*[\r\n]", txt)  # V4: the V3 regex matched nothing (F-288)
    b = re.search(r"Build Id:\s*(\d+)", txt)  # V4
    r["fluent_version"] = ((m.group(1).strip() if m else "?") + (" build %s" % b.group(1) if b else "")  # V4
                           if (m or b) else None)  # V4
    for z in ("wall_inner_tube", "wall_outer_tube", "wall_outer_pvc", "wall_end_left", "wall_end_right"):
        mm = re.search(r"\n\s*" + re.escape(z) + r"\s+" + NUM, zq)
        r["Q_" + z] = float(mm.group(1)) if mm else None
    for z in ("nf_inlet", "nf_outlet", "hw_inlet", "hw_outlet"):
        mm = re.search(r"\n\s*" + re.escape(z) + r"\s+" + NUM, mf)
        r["mdot_" + z] = float(mm.group(1)) if mm else None
    its = ITER_RE.findall(main)
    r["residuals_history"] = [(int(a), float(b), float(c), float(d), float(e)) for a, b, c, d, e in its]
    r["stab_residuals_history"] = [(int(a), float(b), float(c), float(d), float(e))
                                   for a, b, c, d, e in ITER_RE.findall(stab)]
    if its:
        r["iterations"] = int(its[-1][0])
        r["res"] = [float(x) for x in its[-1][1:]]
    return r


def parse_monitors(path):
    if not os.path.exists(path):
        return [], []
    names, rows = [], []
    for line in open(path, encoding="utf-8", errors="replace"):
        s = line.strip()
        if s.startswith('("Iteration"'):
            names = re.findall(r'"([^"]+)"', s)
            continue
        p = s.split()
        if p and re.fullmatch(r"\d+", p[0]):
            try:
                rows.append([float(x) for x in p])
            except ValueError:
                pass
    return names, rows


# =====================================================================
# 5. THE ARITHMETIC -- three h definitions (04_MODEL_SPEC §6)
# =====================================================================

def analyse(row, r, p, flows, tables):
    Re = float(row["Re_inner"])
    T_in, T_out, T_w = r["T_nf_in"], r["T_nf_out"], r["T_wall"]
    T_b = 0.5 * (T_in + T_out)
    # the properties Fluent actually used, at the solved bulk
    if row["basefluid"] == "variable":
        nf = {k: interp_table(tables["nf"][k], T_b) for k in ("rho", "cp", "k", "mu")}
        k_src = "piecewise-linear table at the solved bulk (G18-verified to 4e-7)"
    else:
        nf = {k: p["nf"][k] for k in ("rho", "cp", "k", "mu")}
        k_src = "constant, as typed into Fluent"
    # V3: Re at the solved bulk. With a fixed mass flow it is an OUTPUT and replaces the row's label
    Re_actual = 4.0 * flows["mdot_nf"] / (math.pi * D_I * nf["mu"])  # V3: recorded for every case
    if pm.mdot_override(row) is not None:  # V3: Re_inner is only the water flow's label on these rows
        Re = Re_actual  # V3: so Gz, fRe and the correlations use the Re the fluid actually has
    Q = abs(r["Q_wall"])
    h_bulk = Q / (A_I * (T_w - T_b))
    h_inlet = Q / (A_I * (T_w - T_in))
    d1, d2 = T_w - T_in, T_w - T_out
    dT_lm = (d1 - d2) / math.log(d1 / d2) if d1 > 0 and d2 > 0 and abs(d1 - d2) > 1e-12 else d2
    h_lmtd = Q / (A_I * dT_lm)
    Pr = nf["mu"] * nf["cp"] / nf["k"]
    rho_in = (interp_table(tables["nf"]["rho"], float(row["T_nf_in_K"]))
              if row["basefluid"] == "variable" else nf["rho"])
    V = flows["mdot_nf"] / (rho_in * A_C)
    dP = r["P_in"] - r["P_out"] if r.get("P_in") is not None else None
    f = dP * D_I / (L * 0.5 * nf["rho"] * V ** 2) if dP else None
    T_hw_in = r["T_hw_in"] if r["T_hw_in"] is not None else float(row["T_hw_in_K"])
    T_b_hw = 0.5 * (T_hw_in + r["T_hw_out"])
    hw = ({k: interp_table(tables["hw"][k], T_b_hw) for k in ("rho", "cp", "k", "mu")}
          if row["basefluid"] == "variable" else {k: p["hw"][k] for k in ("rho", "cp", "k", "mu")})
    Q_hw = flows["mdot_hw"] * hw["cp"] * (T_hw_in - r["T_hw_out"])
    Q_o = abs(r["Q_wall_outer_tube"]) if r.get("Q_wall_outer_tube") is not None else None
    h_o = Q_o / (A_O * (T_b_hw - r["T_wall_o"])) if Q_o and r.get("T_wall_o") else None
    bore = float(row["bore_m"])
    D_h = bore - D_O
    dTl1, dTl2 = T_hw_in - T_out, r["T_hw_out"] - T_in
    LMTD = ((dTl1 - dTl2) / math.log(dTl1 / dTl2)
            if dTl1 > 0 and dTl2 > 0 and abs(dTl1 - dTl2) > 1e-12 else dTl1)
    C_c, C_h = flows["mdot_nf"] * nf["cp"], flows["mdot_hw"] * hw["cp"]
    C_min, C_max = min(C_c, C_h), max(C_c, C_h)
    U_i = Q / (A_I * LMTD)
    dP_HP = V2.dp_hagen_poiseuille(nf["mu"], flows["mdot_nf"] / nf["rho"])
    return dict(
        Re=Re, Re_check=4.0 * flows["mdot_nf"] / (math.pi * D_I * nf["mu"]),
        Re_actual=Re_actual,  # V3: new output column
        Pr=Pr, Gz=Re * Pr * D_I / L, Re_m_Pr_n=Re ** 0.6681 * Pr ** 0.3,
        T_in=T_in, T_out=T_out, T_wall=T_w, T_bulk=T_b, T_bulk_C=T_b - 273.15,
        dT_wall_bulk=T_w - T_b, dT_lm_K=dT_lm, Q=Q,
        h=h_bulk, Nu=h_bulk * D_I / nf["k"],
        h_ref_inlet=h_inlet, Nu_ref_inlet=h_inlet * D_I / nf["k"],
        h_lmtd=h_lmtd, Nu_lmtd=h_lmtd * D_I / nf["k"],
        k_nf=nf["k"], rho_nf=nf["rho"], cp_nf=nf["cp"], mu_nf=nf["mu"], k_source=k_src,
        Q_stream=flows["mdot_nf"] * nf["cp"] * (T_out - T_in),
        imbalance_pct=(Q / (flows["mdot_nf"] * nf["cp"] * (T_out - T_in)) - 1.0) * 100.0,
        T_hw_in=T_hw_in, T_hw_out=r["T_hw_out"], T_bulk_hw=T_b_hw, Q_hw_stream=Q_hw,
        imbalance_hw_pct=(Q / Q_hw - 1.0) * 100.0 if Q_hw else None,
        T_wall_o=r.get("T_wall_o"), T_pvc=r.get("T_pvc"), Q_outer=Q_o,
        Q_pvc_W=r.get("Q_wall_outer_pvc"), h_o=h_o,
        Nu_o=h_o * D_h / hw["k"] if h_o else None,
        V_mean=V, U_in_meas=r.get("U_in"), dP=dP, dP_HP=dP_HP,
        dP_over_HP=dP / dP_HP if dP else None, f=f, fRe=f * Re if f else None,
        pump_W=(flows["mdot_nf"] / nf["rho"]) * dP if dP else None,
        dP_hw=(r["P_hw_in"] - r["P_hw_out"]) if r.get("P_hw_in") is not None else None,
        LMTD=LMTD, U_i=U_i, C_r=C_min / C_max, NTU=U_i * A_I / C_min,
        eff=Q / (C_min * (T_hw_in - T_in)),
        Nu_hausen=V2.nu_hausen(Re, Pr), Nu_sieder_tate=V2.nu_sieder_tate(Re, Pr),
        Nu_shah=V2.nu_shah(Re, Pr),
    )


# =====================================================================
# 6. GATES -- thirteen from the previous campaign plus G14-G19
# =====================================================================

def check_pwl(path, tables):
    """G18: Fluent's CELL-CENTRED properties against the tables. Node values
    mislead badly (see WORK_LOG.md, 23 Sep)."""
    if not os.path.exists(path):
        return None
    hdr, rows = cfdpost.read_export(path)
    key = {"density": "rho", "specific-heat-cp": "cp",
           "thermal-conductivity-lam": "k", "viscosity-lam": "mu"}
    worst, n = 0.0, 0
    seen = set()  # V4: which property columns were actually compared
    for r in rows:
        T = r.get("temperature")
        if T is None:
            continue
        n += 1
        for col, tb in key.items():
            if col in r:
                seen.add(col)  # V4
                want = interp_table(tables["nf"][tb], T)
                if want:
                    worst = max(worst, abs(r[col] / want - 1.0))
    if n and len(seen) < len(key):  # V4: an export missing a column used to PASS vacuously; now it cannot
        return {"worst_fractional_error": None, "cells_checked": n,  # V4
                "columns_missing": sorted(set(key) - seen), "columns_found": hdr}  # V4
    return {"worst_fractional_error": worst, "cells_checked": n,
            "columns_checked": sorted(seen)} if n else None  # V4: columns_checked recorded


def gates(row, r, a, flows, npasses, shift, local, pwl_check, mesh_md5, mesh_expect,  # V3
          p_last=None):  # V3: p_last = the last pass's properties, for gate G20
    G = []

    def add(gid, name, ok, value, limit, hard=True, na=False):  # V3: na marks a gate that does not apply
        G.append({"id": gid, "name": name, "pass": bool(ok), "value": value,
                  "limit": limit, "hard": hard, "na": na})  # V3: "na" recorded in summary.json

    md = r.get("mdot_pre")
    e = abs(md / flows["mdot_nf"] - 1) * 100 if md else None
    add("G01", "mass flow read back = set", e is not None and e <= G_MDOT_PCT, e,
        "<= %.2f %%" % G_MDOT_PCT)
    add("G02", "nanofluid inlet T = 295.15 K",
        a["T_in"] is not None and abs(a["T_in"] - float(row["T_nf_in_K"])) <= G_TIN_K,
        a["T_in"], "295.15 +/- %.2f K" % G_TIN_K)
    ev = abs(a["U_in_meas"] / a["V_mean"] - 1) * 100 if a["U_in_meas"] else None
    add("G03", "inlet axial velocity = mdot/(rho A)", ev is not None and ev <= G_VEL_PCT, ev,
        "<= %.1f %%" % G_VEL_PCT)
    add("G04", "residuals < 1e-6 before the cap", r["converged"], r.get("iter_converged"),
        "converged")
    stab = None
    if r["mon_rows"] and "tout-nf" in r["mon_names"]:
        k = r["mon_names"].index("tout-nf")
        tail = [x[k] for x in r["mon_rows"][-STAB_ITERS:]]
        stab = max(tail) - min(tail)
    add("G05", "T_nf_out steady over %d iterations" % STAB_ITERS,
        stab is not None and stab < G_STAB_K, stab, "< %.2f K" % G_STAB_K)
    add("G06", "no reversed flow after convergence", r["backflow_after_conv"] == 0,
        r["backflow_after_conv"], "0")
    add("G07", "counter-flow: hot cools, cold heats",
        a["T_hw_out"] < a["T_hw_in"] and a["T_out"] > a["T_in"],
        [a["T_hw_in"], a["T_hw_out"]], "T_hw_out < T_hw_in")
    add("G08", "realism: T_b,nf < T_wall < T_b,hw",
        a["T_bulk"] < a["T_wall"] < a["T_bulk_hw"],
        [a["T_bulk"], a["T_wall"], a["T_bulk_hw"]], "ordered")
    add("G09", "energy balance, nanofluid side", abs(a["imbalance_pct"]) <= G_BAL_PCT,
        a["imbalance_pct"], "<= %.1f %%" % G_BAL_PCT)
    cu = abs(a["Q_outer"] / a["Q"] - 1) * 100 if a["Q_outer"] else None
    add("G10", "copper conserves energy", cu is not None and cu <= G_CU_PCT, cu,
        "<= %.1f %%" % G_CU_PCT)
    if row["outer_wall"] == "adiabatic":
        qp = a.get("Q_pvc_W")
        add("G11", "outer PVC wall adiabatic", qp is not None and abs(qp) < 1e-6, qp, "0 W")
    else:
        add("G11", "outer PVC wall adiabatic", True, a.get("Q_pvc_W"),
            "n/a -- convective outer wall on this set", hard=False, na=True)  # V3: na flag
    if row["basefluid"] == "frozen_inlet":  # V3: one pass by design -- the two-pass rule does not apply
        add("G12", "pass rule (two-pass bulk update)", True, shift,  # V3: N/A with a reason, never a silent pass
            "N/A -- frozen_inlet: properties fixed at the inlet (his assumption 6), ONE pass; "  # V3
            "shift = solved bulk - 295.15 K, recorded not gated", hard=False, na=True)  # V3
    else:  # V3: unchanged below
        add("G12", "pass rule: >= %d passes, shift <= %.2f C" % (MIN_PASSES, TOL_SHIFT_C),  # V3
            npasses >= MIN_PASSES and abs(shift) <= TOL_SHIFT_C, shift, "<= %.2f C" % TOL_SHIFT_C)  # V3
    qi = (local or {}).get("Q_integrated_inner_W")
    ei = abs(qi / a["Q"] - 1) * 100 if qi else None
    add("G13", "integrated local flux = total Q", ei is not None and ei <= G_INT_PCT, ei,
        "<= %.1f %%" % G_INT_PCT, hard=False)
    ar = abs(r["area_inner"] / A_I - 1) * 100 if r.get("area_inner") else None
    add("G14", "Fluent area of wall_inner_tube = pi D L", ar is not None and ar <= G_AREA_PCT,
        ar, "<= %.2f %% of %.9f m2" % (G_AREA_PCT, A_I))
    dthw = abs(a["T_hw_in"] - float(row["T_hw_in_K"]))
    add("G15", "annulus inlet T = the row's T_hw_in_K", dthw <= G_THW_K, dthw,
        "+/- %.2f K" % G_THW_K)
    add("G16", "mesh md5 matches the row's mesh", mesh_md5 == mesh_expect,
        mesh_md5[:12] if mesh_md5 else None, (mesh_expect or "")[:12])
    # G17: property-model identities, exact
    ident = []
    for phi in (0.0, 0.01, 0.05):
        ident.append(abs(pm.hamilton_crosser(phi, 20.0, 0.6, 3.0) - pm.maxwell(phi, 20.0, 0.6)))
        ident.append(abs((1 + 2.5 * phi + 6.2 * phi ** 2) - pm.batchelor(phi)))
    ident.append(abs(pm.brinkman(0.0) - 1.0))
    ident.append(abs(pm.hamilton_crosser(0.0, 20.0, 0.6, 3.7) - 1.0))
    add("G17", "property identities (HC=Maxwell, Timofeeva=Batchelor, ratios=1 at phi=0)",
        max(ident) < 1e-12, max(ident), "< 1e-12")
    if row["basefluid"] == "variable":
        w = (pwl_check or {}).get("worst_fractional_error")
        add("G18", "variable properties active (cell-centred vs table)",
            w is not None and w <= G_PWL_FRAC, w, "<= %.0e" % G_PWL_FRAC)
    else:
        add("G18", "variable properties active", True, None,
            "n/a -- basefluid = %s" % row["basefluid"], hard=False, na=True)  # V3: names frozen_inlet too
    if row["outer_wall"] != "adiabatic":
        q = a.get("Q_pvc_W")
        area = r.get("area_pvc")
        pred = CONV_H * area * (a["T_pvc"] - CONV_TINF) if (area and a.get("T_pvc")) else None
        err = abs(abs(q) / pred - 1) * 100 if (pred and q) else None
        add("G19", "convective outer wall: Q = h A (T_pvc - T_inf)",
            err is not None and err <= G_CONV_PCT, err, "<= %.1f %%" % G_CONV_PCT)
    else:
        add("G19", "convective outer wall", True, None, "n/a -- adiabatic set", hard=False, na=True)  # V3: na flag
    # V3: G20 -- the flow setting. Fixed-mdot rows: mdot = mdot_override_kg_s to 1e-9 (the journal
    # V3: writes 9 decimals, exactly as V2 did for the water case the flow comes from). Other rows: the
    # V3: Re-vs-nominal check made explicit, 4 mdot / (pi D mu) = Re_inner with the pass's own mu.
    md_o = pm.mdot_override(row)  # V3
    if md_o is not None:  # V3
        e20 = abs(flows["mdot_nf"] / md_o - 1.0)  # V3
        add("G20", "mdot set = mdot_override_kg_s (Re is an output: %.3f)" % a["Re_actual"],  # V3
            e20 <= 1e-9, e20, "<= 1e-9 relative")  # V3
    elif p_last is not None:  # V3
        e20 = abs(4.0 * flows["mdot_nf"] / (math.pi * D_I * p_last["nf"]["mu"])  # V3
                  / float(row["Re_inner"]) - 1.0)  # V3
        add("G20", "mdot set gives Re_inner at the pass properties", e20 <= 1e-9, e20,  # V3
            "<= 1e-9 relative")  # V3
    # V4: G21 -- the inner-wall temperature must have stopped moving (F-285: three V3 hybrids met the
    # V4: residual criterion at 624-759 iterations with twall-i still drifting ~10 mK per 100, which
    # V4: G05 -- on the outlet temperature -- does not see).  Range of the twall-i monitor over the
    # V4: last G21_WINDOW iterations.  HARD on block C (its purpose), a SOFT flag everywhere else.
    dw = None  # V4
    if r["mon_rows"] and "twall-i" in r["mon_names"]:  # V4
        k = r["mon_names"].index("twall-i")  # V4
        tail = [x[k] for x in r["mon_rows"][-(G21_WINDOW + 1):]]  # V4: 101 samples = 100 iterations
        dw = (max(tail) - min(tail)) if len(tail) == G21_WINDOW + 1 else None  # V4
    add("G21", "inner-wall T steady over the last %d iterations" % G21_WINDOW,  # V4
        dw is not None and dw < G_WALL_K, dw,  # V4
        "< %.0e K (%s)" % (G_WALL_K, "HARD on block C" if row["block"] in G21_HARD_BLOCKS  # V4
                           else "soft flag outside block C"),  # V4
        hard=row["block"] in G21_HARD_BLOCKS)  # V4
    hard_fail = [g["id"] for g in G if g["hard"] and not g["pass"]]
    soft_fail = [g["id"] for g in G if not g["hard"] and not g["pass"]]
    return G, ("PASS" if not hard_fail else "FAIL"), hard_fail, soft_fail


# =====================================================================
# 7. HELPERS
# =====================================================================

def md5_of(path, _c={}):
    if path not in _c:
        h = hashlib.md5()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        _c[path] = h.hexdigest()
    return _c[path]


def archive_summary(datadir):  # V4: V3 rule "never delete a record" -- also on a re-run
    """Copy an existing summary.json to summary_superseded_<time>.json; return the path to write."""
    sp = os.path.join(datadir, "summary.json")
    if os.path.exists(sp):
        shutil.copy2(sp, os.path.join(datadir, "summary_superseded_%s.json"
                                      % time.strftime("%Y%m%d_%H%M%S")))
    return sp


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def jsonable(x):
    if isinstance(x, float) and (x != x or x in (float("inf"), float("-inf"))):
        return None
    if isinstance(x, dict):
        return {k: jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    return x


def mesh_registry(path=os.path.join(PKG, "campaign", "mesh_md5.json")):
    reg = {}
    if os.path.exists(path):
        reg = json.load(open(path, encoding="utf-8"))
    changed = False
    for f in sorted(os.listdir(MESH_DIR)):
        if f.endswith(".msh") and f not in reg:
            reg[f] = md5_of(os.path.join(MESH_DIR, f))
            changed = True
    if changed:
        json.dump(reg, open(path, "w", encoding="utf-8"), indent=2, sort_keys=True)
    return reg


def write_residuals(r, path):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write("iteration,continuity,x_velocity,y_velocity,energy,phase\n")
        for x in r["residuals_history"]:
            fh.write("%d,%.6e,%.6e,%.6e,%.6e,solve\n" % x)
        for x in r["stab_residuals_history"]:
            fh.write("%d,%.6e,%.6e,%.6e,%.6e,stability\n" % x)


def write_monitors(r, path):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(",".join(["iteration"] + [n.replace("-", "_") for n in r["mon_names"][1:]]) + "\n")
        for x in r["mon_rows"]:
            fh.write("%d," % x[0] + ",".join("%.12g" % v for v in x[1:]) + "\n")


# =====================================================================
# 8. ONE PASS
# =====================================================================

def run_pass(ctx, row, npass, p, flows, temps, tables):
    wd = os.path.join(ctx["workdir"], "pass%d" % npass)
    os.makedirs(wd, exist_ok=True)
    f = lambda n: os.path.join(wd, n).replace("\\", "/")
    paths = dict(mesh=ctx["mesh"], jou=f("run.jou"), trn=f("run.trn"), mon=f("monitors.out"),
                 ex_field=f("field.txt"), ex_wall_i=f("wall_inner.txt"),
                 ex_wall_o=f("wall_outer.txt"), ex_axis=f("axis.txt"),
                 ex_props=f("cell_props.txt"),
                 ex_phase=f("p_phase.txt"),  # V4: block P's phase export (unused on single-phase rows)
                 outcas=f("%s_pass%d.cas.h5" % (row["case_id"], npass)))
    # A RE-RUN must start from a clean pass folder. Fluent asks "Data for the
    # following Report File can not be written ... The file already exists. Do you
    # want to create new file? [yes]" at /solve/iterate, and the journal has no
    # answer for a question that never appears on a first run -- so the next line
    # is eaten and the pass dies. Found 23 Sep on the first re-run of the campaign.
    for stale in ("monitors.out", "field.txt", "wall_inner.txt", "wall_outer.txt",
                  "axis.txt", "cell_props.txt", "p_phase.txt"):  # V4: + the P phase export
        f_stale = os.path.join(wd, stale)
        if os.path.exists(f_stale):
            os.remove(f_stale)
    if (row.get("multiphase") or "") == "mixture":  # V4: block P -- journal from the text template
        body = build_journal_mixture(row, npass, p, flows, temps, tables, paths, ctx["iters"],
                                     ctx["stab"])  # V4
    else:  # V4
        body = build_journal(row, npass, p, flows, temps, tables, paths, ctx["iters"],
                             row["export_tier"], stab=ctx["stab"])  # V4: stab from the row
    with open(paths["jou"], "w", encoding="ascii", newline="\n") as fh:
        fh.write(body)
    if ctx["dry"]:
        print("  [dry run] journal written: %s" % paths["jou"])
        return None
    print("  pass %d: solving (cap %d + %d iterations, %d cores) ..."
          % (npass, ctx["iters"], ctx["stab"], ctx["cores"]), flush=True)  # V4: the row's stability run
    t0 = time.time()
    try:  # V4: a session that hits the timeout is killed and recorded as an ERROR, never a traceback
        with open(paths["trn"], "w", encoding="utf-8") as fh:
            subprocess.run([ctx["fluent"], "2ddp", "-g", "-t%d" % ctx["cores"], "-i", paths["jou"]],
                           stdout=fh, stderr=subprocess.STDOUT, cwd=wd, timeout=ctx["timeout"])
    except subprocess.TimeoutExpired:  # V4: kill_leftovers() below then frees the licence
        print("  !! pass %d: Fluent exceeded %d s and was killed" % (npass, ctx["timeout"]))  # V4
    dt = time.time() - t0
    kill_leftovers()
    r = parse(paths["trn"])
    r["wall_clock_s"] = dt
    r["paths"] = paths
    r["mon_names"], r["mon_rows"] = parse_monitors(paths["mon"])
    return r


# =====================================================================
# 9. REPORT
# =====================================================================

def report_text(row, ctx, passes, a, G, status, local):
    W = 82
    o = []
    p = o.append
    p("=" * W)
    p("  %s        run_case.py v%s" % (row["case_id"], VERSION))
    p("=" * W)
    p("  status          %s" % status)
    p("  block / set     %s %s / %s        priority %s   tier %s"
      % (row["block"], row["block_name"], row["set"], row["priority"], row["export_tier"]))
    p("  fluid           %s   particle %s  phi %s  shape %s"
      % (row["fluid"], row["particle"] or "-", row["phi"], row["shape"] or "-"))
    p("  property model  %s   basefluid %s" % (row["prop_model"], row["basefluid"]))
    p("  V3 switches     hybrid_blend %s   shape2 %s   cp_rule_override %s   mdot_override %s (%s)"  # V3
      % (row.get("hybrid_blend") or "-", row.get("shape2") or "-",  # V3
         row.get("cp_rule_override") or "-", row.get("mdot_override_kg_s") or "-",  # V3
         row.get("flow_basis") or "fixed_Re"))  # V3
    p("  V4 switches     mu_rule_override %s   GENERIC ratios k/mu/rho/cp %s   multiphase %s"  # V4
      % (row.get("mu_rule_override") or "-",  # V4
         "/".join(row.get(c) or "-" for c in ("k_ratio", "mu_ratio", "rho_ratio", "cp_ratio")),  # V4
         row.get("multiphase") or "-"))  # V4
    p("  stopping rule   residuals 1e-6, cap %d, stability run %d iterations, G21 %s"  # V4
      % (ctx["iters"], ctx["stab"], "HARD" if row["block"] in G21_HARD_BLOCKS else "soft"))  # V4
    p("  prop_status     %s" % row["prop_status"])
    p("  mesh            %s  (md5 %s)" % (row["mesh"], md5_of(ctx["mesh"])[:12]))
    p("  outer wall      %s" % row["outer_wall"])
    if row.get("notes"):
        p("  note            %s" % row["notes"])
    p("")
    for i, (r, aa, pp, ff) in enumerate(passes, 1):
        p("-- PASS %d " % i + "-" * (W - 10))
        p("   properties at T_b,nf = %.4f K   rho %.4f  cp %.3f  k %.7f  mu %.6e"
          % (pp["T_bulk_nf_K"], aa["rho_nf"], aa["cp_nf"], aa["k_nf"], aa["mu_nf"]))
        p("   mdot_nf %.9f kg/s   mdot_hw %.9f kg/s" % (ff["mdot_nf"], ff["mdot_hw"]))
        p("   converged %s at %s   residuals %s"
          % ("YES" if r["converged"] else "NO", r.get("iter_converged"),
             " ".join("%.2e" % x for x in r.get("res", []))))
        p("   wall clock %.1f s   solved T_b,nf %.4f K   shift %+.4f K"
          % (r["wall_clock_s"], aa["T_bulk"], aa["T_bulk"] - pp["T_bulk_nf_K"]))
        p("   h_bulk %.4f   Nu_bulk %.6f" % (aa["h"], aa["Nu"]))
    p("")
    p("-- FINAL " + "-" * (W - 9))
    p("  T_nf_in %10.4f K   T_nf_out %10.4f K   T_bulk,nf %10.4f K"
      % (a["T_in"], a["T_out"], a["T_bulk"]))
    p("  T_hw_in %10.4f K   T_hw_out %10.4f K   T_bulk,hw %10.4f K"
      % (a["T_hw_in"], a["T_hw_out"], a["T_bulk_hw"]))
    p("  T_wall_i %9.4f K   T_wall_o %10.4f K   T_pvc %13s"
      % (a["T_wall"], a["T_wall_o"] or float("nan"),
         ("%.4f K" % a["T_pvc"]) if a.get("T_pvc") else "-"))
    p("  Q_wall  %10.4f W   Q_outer %10.4f W   Q_pvc %9s"
      % (a["Q"], a["Q_outer"] or float("nan"),
         ("%.4f W" % a["Q_pvc_W"]) if a.get("Q_pvc_W") is not None else "-"))
    p("")
    p("  THREE HEAT TRANSFER COEFFICIENTS (never quote one without saying which)")
    p("    bulk-mean       h %10.4f W/m2K    Nu %10.6f     <- primary, the experiment Eq. (4-6)"
      % (a["h"], a["Nu"]))
    p("    inlet-reference h %10.4f W/m2K    Nu %10.6f     <- vs his published tables"
      % (a["h_ref_inlet"], a["Nu_ref_inlet"]))
    p("    log-mean        h %10.4f W/m2K    Nu %10.6f     <- vs Hausen/Sieder-Tate/Shah"
      % (a["h_lmtd"], a["Nu_lmtd"]))
    p("    k_nf used %.9f W/m.K  (%s)" % (a["k_nf"], a["k_source"]))
    p("")
    p("  dP %.4f Pa (HP %.4f, ratio %.4f)  f Re %.3f  pump %.6f W  annulus dP %.4f Pa"
      % (a["dP"], a["dP_HP"], a["dP_over_HP"], a["fRe"], a["pump_W"], a["dP_hw"] or float("nan")))
    p("  LMTD %.4f K  U_i %.3f W/m2K  eff %.4f  NTU %.4f  C_r %.4f  h_o %s"
      % (a["LMTD"], a["U_i"], a["eff"], a["NTU"], a["C_r"],
         ("%.3f" % a["h_o"]) if a["h_o"] else "-"))
    p("  Re %.0f  Pr %.4f  Gz %.3f  Re^0.6681 Pr^0.3 = %.3f"
      % (a["Re"], a["Pr"], a["Gz"], a["Re_m_Pr_n"]))
    p("  Re_actual %.4f  (4 mdot / pi D mu_nf at the solved bulk)" % a["Re_actual"])  # V3
    p("  energy balance  nanofluid %.4f %%   hot side %.4f %%"
      % (a["imbalance_pct"], a["imbalance_hw_pct"] or float("nan")))
    p("  vs correlations (log-mean Nu): Hausen %+.2f %%  Sieder-Tate %+.2f %%  Shah %+.2f %%"
      % ((a["Nu_lmtd"] / a["Nu_hausen"] - 1) * 100,
         (a["Nu_lmtd"] / a["Nu_sieder_tate"] - 1) * 100,
         (a["Nu_lmtd"] / a["Nu_shah"] - 1) * 100))
    if local:
        p("  local checks: integrated Q %.4f W   mdot integration err %.3f %%   delta_T exit %.5f m"
          % (local.get("Q_integrated_inner_W", float("nan")),
             local.get("mdot_nf_integration_err_pct", float("nan")),
             local.get("delta_T_exit_m", float("nan"))))
    p("")
    p("-- GATES " + "-" * (W - 9))
    for g in G:
        v = g["value"]
        vs = ("%.5g" % v) if isinstance(v, float) else str(v)
        p("  %s %-4s %-48s %-22s %s"
          % (g["id"], "N/A" if g.get("na") else ("ok" if g["pass"] else ("FAIL" if g["hard"] else "warn")),  # V3: N/A shown as N/A
             g["name"][:48], vs[:22], g["limit"]))
    p("=" * W)
    return "\n".join(o)


# =====================================================================
# 10. FINISH
# =====================================================================

def finish(row, ctx, passes, raws, datadir, started, args, tables, reg):
    r, a, p, flows = passes[-1]
    shift = a["T_bulk"] - p["T_bulk_nf_K"]
    os.makedirs(datadir, exist_ok=True)

    local, stride = {}, None
    try:
        rows_ax, local, (xs, cols) = cfdpost.axial_profiles(
            r["paths"]["ex_field"], r["paths"]["ex_wall_i"], r["paths"]["ex_wall_o"],
            r_bore=float(row["bore_m"]) / 2.0, rho_nf=a["rho_nf"], rho_hw=1000.0,
            k_nf=a["k_nf"], k_hw=0.65, Re=a["Re"], Pr=a["Pr"], mdot_nf=flows["mdot_nf"],
            T_in=a["T_in"])
        cfdpost.write_csv(rows_ax, os.path.join(datadir, "axial_profiles.csv"))
        cfdpost.write_csv(cfdpost.radial_profiles(cols, a["T_in"], a["V_mean"]),
                          os.path.join(datadir, "radial_profiles.csv"))
        fr, stride = cfdpost.field_rows(cols, row["export_tier"])
        cfdpost.write_csv(fr, os.path.join(datadir, "field.csv"), fmt="%.8g")
        shutil.copy(r["paths"]["ex_axis"], os.path.join(datadir, "axis_export.txt"))
        shutil.copy(r["paths"]["ex_wall_i"], os.path.join(datadir, "wall_profile.txt"))
    except Exception as exc:
        local = {"error": "%s: %s" % (type(exc).__name__, exc)}
        print("  !! post-processing failed: %s" % local["error"])

    pwl_check = None
    if row["basefluid"] == "variable":
        pwl_check = check_pwl(r["paths"]["ex_props"], tables)
        if pwl_check and os.path.exists(r["paths"]["ex_props"]):
            os.remove(r["paths"]["ex_props"])
        if pwl_check is None and ctx.get("pwl_prev"):  # V4: --repost -- the export was deleted after the
            pwl_check = dict(ctx["pwl_prev"],  # V4: real run's G18 check, so carry that check over instead
                             carried_over="from the original run; cell_props.txt is deleted after G18")  # V4: of failing G18

    G, status, hard, soft = gates(row, r, a, flows, len(passes), shift, local, pwl_check,
                                  md5_of(ctx["mesh"]), reg.get(row["mesh"]), p_last=p)  # V3: p for G20
    mixture = (mixture_post(r["paths"]["ex_phase"], float(row["phi"]))  # V4: block P only
               if (row.get("multiphase") or "") == "mixture" else None)  # V4

    for i, (rp, _, _, _) in enumerate(passes, 1):
        pd = os.path.join(datadir, "pass%d" % i)
        os.makedirs(pd, exist_ok=True)
        shutil.copy(rp["paths"]["jou"], os.path.join(pd, "journal.jou"))
        shutil.copy(rp["paths"]["trn"], os.path.join(pd, "transcript.trn"))
        write_residuals(rp, os.path.join(pd, "residuals.csv"))
        write_monitors(rp, os.path.join(pd, "monitors.csv"))

    txt = report_text(row, ctx, passes, a, G, status, local)
    open(os.path.join(datadir, "report.txt"), "w", encoding="utf-8").write(txt + "\n")

    summary = {
        "case_id": row["case_id"], "status": status, "hard_fail": hard, "soft_fail": soft,
        "run_case_version": VERSION, "started": started,
        "finished": datetime.datetime.now().isoformat(timespec="seconds"),
        "reposted": datetime.datetime.now().isoformat(timespec="seconds") if args.repost else None,
        "row": dict(row),
        "mesh": {"file": row["mesh"], "md5": md5_of(ctx["mesh"]),
                 "md5_expected": reg.get(row["mesh"])},
        "provenance": {
            "run_case_sha256_16": sha16(os.path.abspath(__file__)),
            "cfdpost_sha256_16": sha16(os.path.join(HERE, "cfdpost.py")),
            "propmodels_sha256_16": sha16(os.path.join(HERE, "05_PROPERTY_MODELS_V3.py")),
            "propmodels_v4_sha256_16": sha16(os.path.join(HERE, "06_PROPERTY_MODELS_V4.py")),  # V4: 06 by name
            "propmodels_v5_sha256_16": sha16(os.path.join(HERE, PROPMODELS)),  # V4: the file actually loaded
            "p_template_sha256_16": (sha16(P_TEMPLATE) if (row.get("multiphase") or "") == "mixture"  # V4
                                     else None),  # V4: block P's journal text is part of provenance
            "fluent": r.get("fluent_version"), "cores": args.cores,
            "machine": platform.node(), "python": platform.python_version(),
            "workdir": ctx["workdir"].replace("\\", "/"),
            "property_table_knots": 51 if row["basefluid"] == "variable" else None,
        },
        "passes": [{"pass": i,
                    "props": {"nf": pp["nf"], "hw": pp["hw"],
                              "T_bulk_nf_K": pp["T_bulk_nf_K"], "T_bulk_hw_K": pp["T_bulk_hw_K"]},
                    "flows": ff, "temps": raws[i - 1],
                    "converged": rp["converged"], "iter_converged": rp.get("iter_converged"),
                    "iterations_total": rp.get("iterations"), "final_residuals": rp.get("res"),
                    "wall_clock_s": rp["wall_clock_s"], "T_bulk_solved_K": aa["T_bulk"],
                    "shift_K": aa["T_bulk"] - pp["T_bulk_nf_K"], "h": aa["h"], "Nu": aa["Nu"]}
                   for i, (rp, aa, pp, ff) in enumerate(passes, 1)],
        "raw_fluent": {k: v for k, v in r.items()
                       if k not in ("residuals_history", "stab_residuals_history",
                                    "mon_rows", "paths")},
        "final": a, "local_checks": local, "pwl_check": pwl_check,
        "field_stride": stride, "export_tier": row["export_tier"], "gates": G,
        "wall_clock_total_s": sum(x[0]["wall_clock_s"] for x in passes),
        "iter_total": sum((x[0].get("iterations") or 0) for x in passes),
        "stopping_rule": {"residuals": 1e-6, "iter_cap": ctx["iters"],  # V4: what this case actually ran
                          "stability_iters": ctx["stab"], "g21_window": G21_WINDOW,  # V4
                          "g21_limit_K": G_WALL_K, "g21_hard": row["block"] in G21_HARD_BLOCKS},  # V4
        "mixture": mixture,  # V4: block P -- volume-fraction spread and slip, if Fluent exported them
    }
    sp = archive_summary(datadir)  # V4: a re-run never silently destroys the previous record
    json.dump(jsonable(summary), open(sp, "w", encoding="utf-8"), indent=2)  # V4: sp
    print("\n" + txt)
    print("\n  data  %s" % datadir)
    print("  TOTAL %.1f s over %d pass(es)   STATUS %s\n"
          % (summary["wall_clock_total_s"], len(passes), status))
    return 0 if status == "PASS" else 1


# =====================================================================
# 11. MAIN
# =====================================================================

def main(argv=None):
    ap = argparse.ArgumentParser(description="Run one campaign case end to end (v3).")
    ap.add_argument("--case")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--block")
    ap.add_argument("--fluent")
    ap.add_argument("--iters", type=int, default=ITER_CAP)  # V4: 6000 for every row (was 4000)
    ap.add_argument("--stability-iters", type=int, default=None,  # V4
                    help="override the row's stability_iters (00_PROTOCOL.md s10 says when)")  # V4
    ap.add_argument("--cores", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=None,  # V4: default 7200 s a pass, 3600 on block P
                    help="seconds per pass (default 7200; 3600 on block P rows)")  # V4
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--repost", action="store_true")
    ap.add_argument("--mesh", help="override the row's mesh (grid checks). Results go to a "
                                   "separate folder tagged with the mesh name")
    ap.add_argument("--force-frozen", action="store_true",
                    help="the 00_PROTOCOL s6 fallback: treat every case as basefluid=frozen")
    a = ap.parse_args(argv)

    rows = {r["case_id"]: r for r in load_rows()}
    if a.list:
        for k, r in rows.items():
            if a.block and r["block"] != a.block:
                continue
            print("%-38s %-3s %-9s %-14s %-12s %-8s tier %s pri %s"
                  % (k, r["block"], r["set"], r["fluid"], r["prop_model"],
                     r["basefluid"], r["export_tier"], r["priority"]))
        return 0
    if not a.case or a.case not in rows:
        ap.error("--case must be a case_id from the matrix (use --list)")
    row = dict(rows[a.case])
    if a.force_frozen and row["basefluid"] == "variable":  # V3: never turn a frozen_inlet row into a two-pass frozen one
        row["basefluid"] = "frozen"

    tag = ""
    if a.mesh:
        row["mesh"] = os.path.basename(a.mesh)
        tag = "__" + os.path.splitext(os.path.basename(a.mesh))[0]
    mesh = os.path.join(MESH_DIR, row["mesh"])
    if not os.path.exists(mesh):
        raise SystemExit("mesh not found: %s  (build it with mesh/make_mesh.py)" % mesh)
    reg = mesh_registry()
    datadir = os.path.join(DATA_ROOT, "grid_check" if tag else row["block"], row["case_id"] + tag)
    ctx = dict(mesh=mesh, workdir=os.path.join(WORK_ROOT, "grid_check" if tag else row["block"],
                                               row["case_id"] + tag),
               iters=a.iters, cores=a.cores, dry=a.dry_run,
               timeout=(a.timeout if a.timeout is not None  # V4: a mismatched P journal must not hold
                        else (3600 if (row.get("multiphase") or "") == "mixture" else 7200)),  # V4: the licence 2 h
               stab=(a.stability_iters if a.stability_iters is not None  # V4: CLI, else the row,
                     else int(row.get("stability_iters") or STAB_DEFAULT)),  # V4: else 300
               fluent=None if (a.dry_run or a.repost) else find_fluent(a.fluent))

    print("\n" + "=" * 74)
    print("  %s   [%s %s]" % (row["case_id"], row["block"], row["block_name"]))
    print("=" * 74)
    print("  model %s   basefluid %s   mesh %s   tier %s"
          % (row["prop_model"], row["basefluid"], row["mesh"], row["export_tier"]))
    print("  work  %s" % ctx["workdir"])
    print("  stop  residuals 1e-6, cap %d, stability run %d, G21 %s%s"  # V4
          % (ctx["iters"], ctx["stab"], "HARD" if row["block"] in G21_HARD_BLOCKS else "soft",  # V4
             "   BLOCK P: mixture model (P_mixture_template.jou)"  # V4
             if (row.get("multiphase") or "") == "mixture" else ""))  # V4
    if row["prop_status"] != "published":
        print("  !! %s -- the solve is real, the INPUT is provisional" % row["prop_status"])

    tables = {"nf": nf_table(row), "hw": water_table()} if row["basefluid"] == "variable" else None
    if (row.get("multiphase") or "") == "mixture":  # V4: block P -- the particle phase's tables
        tables["mix"] = pm.mixture_tables(row)  # V4: refuses a row that cannot match set B
        print("  BLOCK P: Fluent mixture model; particle phase k_eff/mu_eff rebuild set B to %.1e"
              % max(tables["mix"]["rule_worst_rel"].values()))  # V4
    T_seed = float(row["T_bulk_seed_K"])
    T_hw_seed = float(row["T_hw_in_K"]) - HW_SEED_DROP_K
    if row["basefluid"] == "frozen_inlet":  # V3: properties fixed at the two inlet temperatures (his assumption 6)
        p = props_for(row, float(row["T_nf_in_K"]), float(row["T_hw_in_K"]))  # V3
    else:  # V3
        p = props_for(row, T_seed, T_hw_seed)  # V3
    flows = flows_for(row, p)
    temps = {"T_nf_out_bf": 2 * T_seed - float(row["T_nf_in_K"]),
             "T_hw_out_bf": 2 * T_hw_seed - float(row["T_hw_in_K"])}
    started = datetime.datetime.now().isoformat(timespec="seconds")

    if a.repost:
        old = json.load(open(os.path.join(datadir, "summary.json"), encoding="utf-8"))
        ctx["pwl_prev"] = old.get("pwl_check")  # V4: G18's original result (the export no longer exists)
        sr = old.get("stopping_rule") or {}  # V4: a repost records the stopping rule the case RAN with
        if a.stability_iters is None and sr.get("stability_iters"):  # V4
            ctx["stab"] = int(sr["stability_iters"])  # V4
        if sr.get("iter_cap"):  # V4
            ctx["iters"] = int(sr["iter_cap"])  # V4
        passes, raws = [], []
        for rec in old["passes"]:
            wd = os.path.join(ctx["workdir"], "pass%d" % rec["pass"])
            f = lambda n: os.path.join(wd, n).replace("\\", "/")
            paths = dict(mesh=mesh, jou=f("run.jou"), trn=f("run.trn"), mon=f("monitors.out"),
                         ex_field=f("field.txt"), ex_wall_i=f("wall_inner.txt"),
                         ex_wall_o=f("wall_outer.txt"), ex_axis=f("axis.txt"),
                         ex_props=f("cell_props.txt"), ex_phase=f("p_phase.txt"))  # V4: + ex_phase
            rr = parse(paths["trn"])
            rr["wall_clock_s"] = rec["wall_clock_s"]
            rr["paths"] = paths
            rr["mon_names"], rr["mon_rows"] = parse_monitors(paths["mon"])
            pp = {"nf": rec["props"]["nf"], "hw": rec["props"]["hw"],
                  "T_bulk_nf_K": rec["props"]["T_bulk_nf_K"],
                  "T_bulk_hw_K": rec["props"]["T_bulk_hw_K"]}
            passes.append((rr, analyse(row, rr, pp, rec["flows"], tables), pp, rec["flows"]))
            raws.append(rec["temps"])
        print("  repost: %d pass(es) re-parsed" % len(passes))
        return finish(row, ctx, passes, raws, datadir, old["started"], a, tables, reg)

    passes, raws = [], []
    for npass in range(1, MAX_PASSES + 1):
        r = run_pass(ctx, row, npass, p, flows, temps, tables)
        if a.dry_run:
            return 0
        if r["T_wall"] is None or not r["complete"]:
            os.makedirs(datadir, exist_ok=True)
            json.dump(jsonable({"case_id": row["case_id"], "status": "ERROR",
                                "reason": "pass %d did not finish" % npass,
                                "errors": r["errors"], "transcript": r["paths"]["trn"],
                                "row": dict(row)}),
                      open(archive_summary(datadir), "w", encoding="utf-8"), indent=2)  # V4: archive first
            shutil.copy(r["paths"]["trn"],
                        os.path.join(datadir, "pass%d_transcript_ERROR.trn" % npass))
            print("  !! pass %d FAILED -- see %s" % (npass, r["paths"]["trn"]))
            for e in r["errors"]:
                print("     " + e)
            return 2
        an = analyse(row, r, p, flows, tables)
        shift = an["T_bulk"] - p["T_bulk_nf_K"]
        passes.append((r, an, p, flows))
        raws.append(dict(temps))
        print("     converged=%s at %s  h=%.4f  Nu=%.6f  bal=%.4f %%  shift=%+.4f K  %.1f s"
              % (r["converged"], r.get("iter_converged"), an["h"], an["Nu"],
                 an["imbalance_pct"], shift, r["wall_clock_s"]), flush=True)
        if row["basefluid"] == "frozen_inlet":  # V3: ONE pass -- nothing to update, the properties are fixed
            break  # V3
        if npass >= MIN_PASSES and abs(shift) <= TOL_SHIFT_C:
            break
        if npass == MAX_PASSES:
            print("     !! still %+.3f K after %d passes" % (shift, npass))
            break
        p = props_for(row, an["T_bulk"], an["T_bulk_hw"])
        flows = flows_for(row, p)
        temps = {"T_nf_out_bf": r["T_nf_out"], "T_hw_out_bf": r["T_hw_out"]}

    return finish(row, ctx, passes, raws, datadir, started, a, tables, reg)


if __name__ == "__main__":
    raise SystemExit(main())
