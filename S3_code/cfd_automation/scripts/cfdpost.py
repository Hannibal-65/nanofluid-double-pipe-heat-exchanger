#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cfdpost.py  --  campaign V2
========================================================================
Turn Fluent's ASCII exports into the per-case data files of
03_DATA_SPEC.md §4: local h(x) and Nu(x) in all the definitions the
campaign reports, radial profiles with normalised coordinates, and the
2D field at the case's export tier.

  Senior Design Project 2, Yanbu Industrial College
  v1 22 Sep 2026 (previous campaign) · v2 23 Sep 2026 (this campaign)

NEW IN v2, all required by 03_DATA_SPEC.md:
  * h_local_lmtd_W_m2K / Nu_local_lmtd  -- the local coefficient referenced
    to the LOG-MEAN of the inlet and local wall-to-bulk differences, which
    is the difference the textbook correlations are defined against.
  * delta_T_thermal_m -- local thermal boundary-layer thickness: the
    distance from the wall at which (T - T_wall)/(T_centre - T_wall)
    first exceeds 0.99.
  * radial profiles carry r_over_R, T_star and u_over_umean.
  * field.csv carries a zone column and honours the export tier
    (stride 1 for tier F, stride 10 for tier S).

SIGN CONVENTION (measured, unchanged): Fluent reports wall heat flux
positive INTO the cell zone the wall belongs to. wall_inner_tube belongs
to the copper, so its flux is negative; it is flipped here to mean "into
the nanofluid".

NO DEPENDENCIES beyond the Python 3 standard library.
========================================================================
"""

import csv
import math

R_I = 0.007
R_W = 0.008
D_I = 0.014
D_O = 0.016
K_CU = 385.0
A_CU = math.pi * (R_W ** 2 - R_I ** 2)
EPS = 1e-9


# ----------------------------------------------------------------------
# reading Fluent exports
# ----------------------------------------------------------------------

def read_export(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        header = fh.readline().split()
        rows = []
        for line in fh:
            p = line.split()
            if len(p) == len(header):
                rows.append({h: float(v) for h, v in zip(header, p)})
    return header, rows


def node_columns(rows):
    cols = {}
    for r in rows:
        cols.setdefault(round(r["x-coordinate"], 9), []).append(r)
    return [(x, sorted(cols[x], key=lambda r: r["y-coordinate"])) for x in sorted(cols)]


def _trapz(ys, fs):
    return sum(0.5 * (fs[i] + fs[i + 1]) * (ys[i + 1] - ys[i]) for i in range(len(ys) - 1))


def _interp(xq, xs, fs):
    if xq <= xs[0]:
        return fs[0]
    if xq >= xs[-1]:
        return fs[-1]
    lo, hi = 0, len(xs) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if xs[mid] <= xq:
            lo = mid
        else:
            hi = mid
    t = (xq - xs[lo]) / (xs[hi] - xs[lo])
    return fs[lo] + t * (fs[hi] - fs[lo])


def zone_of(y):
    if y < R_I - EPS:
        return "inner"
    if abs(y - R_I) <= EPS:
        return "wall_i"
    if y < R_W - EPS:
        return "copper"
    if abs(y - R_W) <= EPS:
        return "wall_o"
    return "annulus"


# ----------------------------------------------------------------------
# per-column quantities
# ----------------------------------------------------------------------

def column_stats(col, rho_nf, rho_hw):
    inner = [r for r in col if r["y-coordinate"] <= R_I + EPS]
    ann = [r for r in col if r["y-coordinate"] >= R_W - EPS]
    cu = [r for r in col if R_I - EPS <= r["y-coordinate"] <= R_W + EPS]

    def bulk(nodes, rho):
        y = [n["y-coordinate"] for n in nodes]
        u = [n["axial-velocity"] for n in nodes]
        T = [n["temperature"] for n in nodes]
        uyr = _trapz(y, [ui * yi for ui, yi in zip(u, y)])
        uTr = _trapz(y, [ui * ti * yi for ui, ti, yi in zip(u, T, y)])
        return (uTr / uyr if abs(uyr) > 0 else float("nan")), rho * 2.0 * math.pi * uyr

    Tb_nf, md_nf = bulk(inner, rho_nf)
    Tb_hw, md_hw = bulk(ann, rho_hw)
    mid = min(cu, key=lambda r: abs(r["y-coordinate"] - 0.5 * (R_I + R_W)))
    # thermal boundary-layer thickness: distance from the wall at which
    # (T - T_wall)/(T_centre - T_wall) first exceeds 0.99
    T_wall = inner[-1]["temperature"]
    T_centre = inner[0]["temperature"]
    delta = float("nan")
    if abs(T_centre - T_wall) > 1e-9:
        for n in reversed(inner):                      # walk inward from the wall
            th = (n["temperature"] - T_wall) / (T_centre - T_wall)
            if th > 0.99:
                delta = R_I - n["y-coordinate"]
                break
    return {"T_bulk_nf": Tb_nf, "mdot_nf_int": md_nf, "T_bulk_hw": Tb_hw,
            "mdot_hw_int": abs(md_hw), "T_centre": T_centre,
            "u_centre": inner[0]["axial-velocity"], "p_centre": inner[0]["pressure"],
            "T_cu_mid": mid["temperature"], "delta_T": delta}


def _slope(xq, xs, fs):
    n = len(xs)
    lo = 0
    for i in range(n - 1):
        if xs[i] <= xq <= xs[i + 1]:
            lo = i
            break
    else:
        lo = n - 2 if xq > xs[-1] else 0
    return (fs[lo + 1] - fs[lo]) / (xs[lo + 1] - xs[lo])


# ----------------------------------------------------------------------
# the main product
# ----------------------------------------------------------------------

def axial_profiles(field_path, wall_in_path, wall_out_path, *, r_bore, rho_nf, rho_hw,
                   k_nf, k_hw, Re, Pr, mdot_nf, T_in):
    _, frows = read_export(field_path)
    cols = node_columns(frows)
    xs = [c[0] for c in cols]
    stats = [column_stats(c[1], rho_nf, rho_hw) for c in cols]
    S = lambda k: [s[k] for s in stats]
    Tb_nf, Tb_hw, T_cu = S("T_bulk_nf"), S("T_bulk_hw"), S("T_cu_mid")
    Tc, uc, pc, dT = S("T_centre"), S("u_centre"), S("p_centre"), S("delta_T")

    _, wi = read_export(wall_in_path)
    _, wo = read_export(wall_out_path)
    wi.sort(key=lambda r: r["x-coordinate"])
    wo.sort(key=lambda r: r["x-coordinate"])
    wo_x = [r["x-coordinate"] for r in wo]
    wo_T = [r["temperature"] for r in wo]
    wo_q = [-r["heat-flux"] for r in wo]
    dx_face = [xs[i + 1] - xs[i] for i in range(len(xs) - 1)]

    rows, Q_in, Q_out = [], 0.0, 0.0
    for i, f in enumerate(wi):
        x = f["x-coordinate"]
        q_in = -f["heat-flux"]
        Tw = f["temperature"]
        tb = _interp(x, xs, Tb_nf)
        h = q_in / (Tw - tb) if abs(Tw - tb) > 1e-12 else float("nan")
        # local log-mean coefficient: between the inlet and this station
        d1, d2 = Tw - T_in, Tw - tb
        if d1 > 1e-9 and d2 > 1e-9 and abs(d1 - d2) > 1e-12:
            dlm = (d1 - d2) / math.log(d1 / d2)
        else:
            dlm = d2
        h_lm = q_in / dlm if abs(dlm) > 1e-12 else float("nan")
        dx = dx_face[min(i, len(dx_face) - 1)] if len(wi) == len(dx_face) else \
            (xs[-1] - xs[0]) / max(len(wi), 1)
        Q_in += q_in * 2.0 * math.pi * R_I * dx
        Two, q_o = _interp(x, wo_x, wo_T), _interp(x, wo_x, wo_q)
        Q_out += q_o * 2.0 * math.pi * R_W * dx
        tbh = _interp(x, xs, Tb_hw)
        h_o = q_o / (tbh - Two) if abs(tbh - Two) > 1e-12 else float("nan")
        rows.append({
            "x_m": x, "x_over_D": x / D_I, "x_plus": x / (D_I * Re * Pr),
            "T_wall_K": Tw, "q_wall_W_m2": q_in,
            "T_bulk_nf_K": tb, "h_local_W_m2K": h,
            "Nu_local": h * D_I / k_nf if h == h else float("nan"),
            "h_local_lmtd_W_m2K": h_lm,
            "Nu_local_lmtd": h_lm * D_I / k_nf if h_lm == h_lm else float("nan"),
            "T_centre_K": _interp(x, xs, Tc), "u_centre_m_s": _interp(x, xs, uc),
            "p_centre_Pa": _interp(x, xs, pc),
            "T_copper_mid_K": _interp(x, xs, T_cu),
            "Q_axial_copper_W": -K_CU * A_CU * _slope(x, xs, T_cu),
            "T_wall_outer_K": Two, "q_outer_W_m2": q_o, "T_bulk_hw_K": tbh,
            "h_o_local_W_m2K": h_o,
            "Nu_o_local": h_o * (2 * r_bore - D_O) / k_hw if h_o == h_o else float("nan"),
            "delta_T_thermal_m": _interp(x, xs, dT),
        })

    md = S("mdot_nf_int")[3:-3] or S("mdot_nf_int")
    checks = {
        "n_node_columns": len(xs), "n_wall_faces": len(wi),
        "Q_integrated_inner_W": Q_in, "Q_integrated_outer_W": Q_out,
        "mdot_nf_integration_err_pct": max(abs(m / mdot_nf - 1.0) for m in md) * 100.0,
        "T_bulk_last_interior_column_K": Tb_nf[-2],
        "Q_axial_copper_max_W": max(abs(r["Q_axial_copper_W"]) for r in rows),
        "delta_T_exit_m": rows[-1]["delta_T_thermal_m"],
    }
    return rows, checks, (xs, cols)


RADIAL_STATIONS_M = (0.02, 0.10, 0.225, 0.45, 0.90, 1.35, 1.70, 1.78)


def radial_profiles(cols, T_in, u_mean, stations=RADIAL_STATIONS_M):
    xs = [c[0] for c in cols]
    out = []
    for s in stations:
        k = min(range(len(xs)), key=lambda i: abs(xs[i] - s))
        col = cols[k][1]
        inner = [r for r in col if r["y-coordinate"] <= R_I + EPS]
        T_wall = inner[-1]["temperature"]
        for r in col:
            y = r["y-coordinate"]
            out.append({
                "station_x_m": s, "x_m": xs[k], "r_m": y, "r_over_R": y / R_I,
                "zone": zone_of(y), "T_K": r["temperature"],
                "T_star": ((r["temperature"] - T_in) / (T_wall - T_in)
                           if abs(T_wall - T_in) > 1e-9 else float("nan")),
                "u_axial_m_s": r["axial-velocity"],
                "u_over_umean": r["axial-velocity"] / u_mean if u_mean else float("nan"),
                "v_radial_m_s": r["radial-velocity"], "p_Pa": r["pressure"],
            })
    return out


def field_rows(cols, tier):
    """tier 'F' -> every axial column (stride 1); tier 'S' -> every 10th."""
    stride = 1 if str(tier).upper() == "F" else 10
    idx = list(range(0, len(cols), stride))
    if idx[-1] != len(cols) - 1:
        idx.append(len(cols) - 1)
    out = []
    for k in idx:
        for r in cols[k][1]:
            out.append({"x_m": cols[k][0], "r_m": r["y-coordinate"], "T_K": r["temperature"],
                        "u_axial_m_s": r["axial-velocity"], "v_radial_m_s": r["radial-velocity"],
                        "p_Pa": r["pressure"], "zone": zone_of(r["y-coordinate"])})
    return out, stride


def write_csv(rows, path, fmt="%.10g"):
    """03_DATA_SPEC.md §2: at least 9 significant figures, NaN for missing."""
    if not rows:
        return
    keys = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(keys)
        for r in rows:
            w.writerow([(fmt % r[k]) if isinstance(r[k], float) else r[k] for k in keys])
