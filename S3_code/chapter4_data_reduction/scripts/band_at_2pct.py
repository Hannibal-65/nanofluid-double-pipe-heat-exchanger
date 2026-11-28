#!/usr/bin/env python3
"""Band on the ratio h_nf/h_w (Chapter 4, Section 4.10, Eqs 4.21 to 4.27, Table 4.8): old loading and 2 % loadings.

Run from the project root:
    python3 REPORT/REVISION_V3/band_recheck/band_at_2pct.py

Reads (read-only):
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_water.csv    water on the rig: flows, h, dT_c, dT_w, self-mixing estimate
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_sensors.csv  solved shifts of each fluid against water (mK)
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_band.csv     Chapter 8's band, to explain its single-flow range
Prints to stdout only. BAND_RECHECK.md quotes the output.

The logic of the old script (CH04 analysis/scripts/a05_uncertainty.py) is followed for the old loading. Nothing is tuned.
"""
import math
import numpy as np
import pandas as pd

G8 = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
W = pd.read_csv(f"{G8}/a09_water.csv")
S = pd.read_csv(f"{G8}/a09_sensors.csv")
PTS = pd.read_csv(f"{G8}/a09_band.csv")

RE = W.Re.values
V = W.cold_L_min.values
T3 = 22.0
T95, N = 2.0, 3
SC = {  # (dT_c, dT_w) per flow, water, the two annulus cases of Table 4.8
    "no-gravity": (W.dT_c.values, W.dT_wall_bulk_tc.values),
    "self-mixing": (W.est_dT_c.values, W.est_T_od_C.values - (T3 + 0.5 * W.est_dT_c.values)),
}
ROWS = [("self-mixing", 0.05), ("no-gravity", 0.05), ("no-gravity", 0.15)]  # the three rows of Table 4.8
LABEL = {"self-mixing": "Mixed by natural convection", "no-gravity": "Model without gravity"}
SD = 0.020  # K, sigma_d, the printed condition (20 mK)
E_READ = 1.0  # per cent, flow reading error per fluid

# typed inputs, each with its source
OLD = dict(bias=0.15, prop=0.07)                              # Chapter 4 text under Eq 4.27; a05 script BIAS, PROP
KT_N = np.array([0.1844, 0.2646, 0.3061, 0.3306, 0.3461])   # n = slope of ln Nu on ln of the flow-length group (Lambda) at the five flows, ANALYSIS/02 section 5.4
KT_DELTA_OLD = np.array([1.22, 1.21, 1.20, 1.20, 1.20])      # delta(k_nf/k_w), per cent, ANALYSIS/02 section 5.4
KT_PRINTED = np.array([1.00, 0.89, 0.83, 0.80, 0.78])        # the printed per-flow U_k
RHO_C_W = 999.64 * 4181                                      # a05 script, water at 22 C
PART = {  # density kg/m3, c_p J/kg K: Chapter 4 Table 4.5; PREDICTIONS_ADDENDUM_V2 section 2
    "TiO2": (4250.0, 686.0),
    "ash0.6": (2200.0, 795.0),   # density used at 0.6 % (old script)
    "ash2": (1886.0, 795.0),     # team's flask measurement, 10 Nov
}
U_CP, U_RHO, U_PHI = 0.15, 0.04, 0.05
# k ratios at 22 C, set A and set B: PREDICTIONS_ADDENDUM_V2 section 3 and PREDICTIONS_FOR_THE_RIG Table P-8
KR = {
    "TiO2 0.6 %": (1.0082, 1.0147),
    "palm ash 0.6 %": (1.0082, 0.9989),
    "hybrid 0.3+0.3 %": (1.0082, 1.0068),
    "TiO2 2 %": (1.0275, 1.0495),
    "palm ash 2 %": (1.0275, 0.9965),
    "hybrid 1+1 %": (1.0275, 1.0230),
}
SCALE = 2.0 / 0.6  # 0.6 % total loading to 2 % total loading, for shifts that were not solved


def say(s=""):
    print(s)


def slope():
    x, y = np.log(V), np.log(W.h_tc.values)
    return np.gradient(y, x)


n = slope()


def rand(s, dtc, dtw):
    """Eq 4.24 per flow, per cent"""
    return 100 * T95 * s * math.sqrt(2 / N) * np.sqrt(1 / dtc ** 2 + 0.75 / dtw ** 2)


def uflow():
    """Eq 4.25 per flow"""
    return (1 - n) * math.sqrt(2) * E_READ


def gdrift(dtc, dtw):
    return math.sqrt(np.mean(1 / dtc) ** 2 + 0.75 * np.mean(1 / dtw) ** 2)


def band(sc, s, bias, prop, temp, ukmean, sd=SD, dtc=None, dtw=None):
    """Eq 4.27, then the conductivity term in quadrature (as the chapter's text says)."""
    c, w = SC[sc]
    c = c if dtc is None else dtc
    w = w if dtw is None else dtw
    r = rand(s, c, w)
    f = uflow()
    ind = np.sqrt(r ** 2 + f ** 2)
    first = (np.sqrt((ind ** 2).sum()) / 5) ** 2
    com = bias ** 2 + prop ** 2 + temp ** 2
    dr = (100 * T95 * sd) ** 2 * gdrift(c, w) ** 2
    um = math.sqrt(first + com + dr)
    uc = math.sqrt(um ** 2 + ukmean ** 2)
    return dict(meas=um, comp=uc, first=first, com=com, drift=math.sqrt(dr), ind=ind)


def per_flow(sc, s, bias, prop, temp, kt, sd=SD):
    c, w = SC[sc]
    r = rand(s, c, w)
    dr = 100 * T95 * sd * np.sqrt(1 / c ** 2 + 0.75 / w ** 2)
    return np.sqrt(r ** 2 + uflow() ** 2 + bias ** 2 + prop ** 2 + temp ** 2 + dr ** 2 + kt ** 2)


def prop_term(parts):
    """U_prop per cent. parts = list of (phi, rho_p, cp_p). c_p,p +/-15 %, rho_p +/-4 %, phi +/-5 %, independent."""
    a = 0.0
    b = 0.0
    for phi, rp, cp in parts:
        r = rp * cp / RHO_C_W
        a += (100 * phi * r * math.hypot(U_CP, U_RHO)) ** 2
        b += (100 * U_PHI * phi * abs(1 - r)) ** 2
    return math.sqrt(a), math.sqrt(b), math.sqrt(a + b)


def rhocp_ratio(parts):
    return 1 + sum(phi * (rp * cp / RHO_C_W - 1) for phi, rp, cp in parts)


k_slope = 0.0017 / 0.607  # a05 script


def temp_term(rel=1.0):
    return 100 * (1 - n.mean()) * k_slope * rel * 0.5


def shifts_bias(dc_mK, dw_mK, sc):
    """leftover bias per cent from the shift in dT_c and in dT_w, mK, at each flow"""
    b_dtc, b_dtw = math.sqrt(2) * 0.2, math.sqrt(1.5) * 0.2
    c, w = SC[sc]
    out = {}
    for re_, dcm, dwm in zip(dc_mK.index, dc_mK.values, dw_mK.values):
        i = int(np.where(RE == re_)[0][0])
        out[re_] = 100 * math.hypot(b_dtc * abs(dcm) / 1000 / c[i] ** 2, b_dtw * abs(dwm) / 1000 / w[i] ** 2)
    return pd.Series(out)


def rows_of(fluid_key, factor=1.0):
    g = S[S.fluid == fluid_key].set_index("water_Re")
    return g.dT_out_mK * factor, (g.dT_od_090_mK - 0.5 * g.dT_out_mK) * factor


# ================================================================== 1. inputs
say("## 1. Inputs read from the files")
say(f"flows (Re of water): {RE.tolist()}   cold flow L/min: {np.round(V, 4).tolist()}")
say(f"slope n of ln h on ln V at the five flows: {np.round(n, 3).tolist()}   mean {n.mean():.4f}")
for sc in SC:
    c, w = SC[sc]
    say(f"{sc:12s} dT_c K: {np.round(c, 2).tolist()}   dT_w K: {np.round(w, 2).tolist()}")
    say(f"{'':12s} mean 1/dT_c {np.mean(1 / c):.4f}, mean 1/dT_w {np.mean(1 / w):.4f}, g = {gdrift(c, w):.4f} per K")

# ================================================================== 2. reproduce Table 4.8
say("\n## 2. Reproduction of Table 4.8 at the old loading (0.6 %)")
printed = {("self-mixing", 0.05): (0.80, 1.17), ("no-gravity", 0.05): (1.34, 1.59), ("no-gravity", 0.15): (2.81, 2.94)}
KT_old_calc = (1 - KT_N) * KT_DELTA_OLD
ukm_calc = KT_old_calc.mean()
say(f"U_k per flow from (1-n_Nu) x delta: {np.round(KT_old_calc, 3).tolist()}  (printed {KT_PRINTED.tolist()});  mean {ukm_calc:.4f} (printed 0.86)")
temp_old = temp_term()
say(f"U_temp from the old script's formula: {temp_old:.4f} (printed 0.10)")
a_t, b_t, p_t = prop_term([(0.006, *PART["TiO2"])])
a_a, b_a, p_a = prop_term([(0.006, *PART["ash0.6"])])
say(f"U_prop at 0.6 %: TiO2 {p_t:.4f} (particle {a_t:.4f}, phi {b_t:.4f}); ash {p_a:.4f} (particle {a_a:.4f}, phi {b_a:.4f}); printed 0.07 is the largest, rounded up")
say("")
say("| Annulus | s, K | sigma_d, mK | Measured alone: printed | Measured alone: recomputed | With prediction: printed | With prediction: recomputed |")
say("|---|---:|---:|---:|---:|---:|---:|")
ok = True
for sc, s in ROWS:
    bnd = band(sc, s, OLD["bias"], OLD["prop"], temp_old, 0.86)
    pm, pc = printed[(sc, s)]
    good = (f"{bnd['meas']:.2f}" == f"{pm:.2f}") and (f"{bnd['comp']:.2f}" == f"{pc:.2f}")
    ok = ok and good
    say(f"| {LABEL[sc]} | {s:.2f} | 20 | {pm:.2f} | {bnd['meas']:.2f} ({bnd['meas']:.4f}) | {pc:.2f} | {bnd['comp']:.2f} ({bnd['comp']:.4f}) |")
say(f"\nAll six numbers reproduced to the printed digit: {ok}")
say("Other readings of the constants (a check only; none is used afterwards), measured/compared for the three rows:")
for lab, (pb, pp, pt, uk) in {
    "printed 0.15, 0.07, U_temp 0.10, U_k 0.86": (0.15, 0.07, 0.10, 0.86),
    "0.15, computed U_prop, computed U_temp, computed mean U_k": (0.15, p_t, temp_old, ukm_calc),
}.items():
    outp = []
    for sc, s in ROWS:
        bnd = band(sc, s, pb, pp, pt, uk)
        outp.append(f"{bnd['meas']:.2f}/{bnd['comp']:.2f}")
    say(f"   {lab}: {outp}")

say("\nOld terms at the printed condition, per cent (mean of five flows):")
for sc, s in ROWS:
    bnd = band(sc, s, OLD["bias"], OLD["prop"], temp_old, 0.86)
    say(f"   {sc} s={s:.2f}: random+flow {math.sqrt(bnd['first']):.3f}; bias {OLD['bias']:.3f}; prop {OLD['prop']:.3f}; temp {temp_old:.3f}; drift {bnd['drift']:.3f}; U_k 0.86")


# ================================================================== 3. the 2 % loadings
say("\n## 3. Terms at 2 %")
say("\n### 3.1 Conductivity term U_k = (1 - n_Nu) x delta, delta = sqrt(spread^2 + 1^2), spread = |k_r(set A) - k_r(set B)| in per cent")
FL = ["TiO2 2 %", "palm ash 2 %", "hybrid 1+1 %"]
UK = {}
for f in KR:
    a, b = KR[f]
    spread = abs(a - b) * 100
    dl = math.hypot(spread, 1.0)
    kt = (1 - KT_N) * dl
    UK[f] = (spread, dl, kt)
    say(f"   {f:18s}: k_r A {a:.4f}, B {b:.4f}; spread {spread:.2f} %; delta {dl:.3f} %; U_k per flow {np.round(kt, 2).tolist()}; mean {kt.mean():.3f}")
say(f"   (the 1.20 to 1.22 % printed in ANALYSIS/02 is the TiO2 0.6 % case; the same rule gives {UK['TiO2 0.6 %'][1]:.3f})")
kw = 0.6067


def maxwell(kp, phi):
    return (kp + 2 * kw + 2 * phi * (kp - kw)) / (kp + 2 * kw - phi * (kp - kw))


say(f"   check, Maxwell at k_w 0.6067: TiO2 2 % {maxwell(8.4, .02):.4f} (table 1.0495); TiO2 0.6 % {maxwell(8.4, .006):.4f} (1.0147); ash 2 %, k_p 0.5: {maxwell(0.5, .02):.4f} (table 0.9965); ash 0.6 %: {maxwell(0.5, .006):.4f} (0.9989)")
say(f"   check, set A (1+phi)^1.37: 2 % {1.02 ** 1.37:.4f} (1.0275); 0.6 % {1.006 ** 1.37:.4f} (1.0082)")
say(f"   check, hybrid set B = mean of the two parents at 2 %: {(maxwell(8.4, .02) + maxwell(0.5, .02)) / 2:.4f} (table 1.0230)")

say("\n### 3.2 Particle-property term U_prop")
PROP2 = {}
cases = {
    "TiO2 2 %": [(0.02, *PART["TiO2"])],
    "palm ash 2 %": [(0.02, *PART["ash2"])],
    "hybrid 1+1 %": [(0.01, *PART["TiO2"]), (0.01, *PART["ash2"])],
}
for f, parts in cases.items():
    a, b, t = prop_term(parts)
    PROP2[f] = t
    say(f"   {f:14s}: (rho c_p) ratio {rhocp_ratio(parts):.4f}; c_p,p and rho_p part {a:.4f}; phi +/-5 % part {b:.4f}; U_prop {t:.4f}")
for f, parts in {"TiO2 0.6 %": [(0.006, *PART["TiO2"])], "palm ash 0.6 %": [(0.006, *PART["ash0.6"])],
                 "hybrid 0.3+0.3 %": [(0.003, *PART["TiO2"]), (0.003, *PART["ash0.6"])]}.items():
    a, b, t = prop_term(parts)
    say(f"   (old loading) {f:16s}: (rho c_p) ratio {rhocp_ratio(parts):.4f}; U_prop {t:.4f}")

say("\n### 3.3 Temperature term U_temp (inlet within 0.5 K between sessions; h moves with k at fixed flow)")
lnk_w = 0.0017 / 0.6067


def dlnk_dT(kp, phi, h=1e-3):
    def lnk(T):
        k = 0.6067 + 0.0017 * (T - 22.0)
        kr = (kp + 2 * k + 2 * phi * (kp - k)) / (kp + 2 * k - phi * (kp - k))
        return math.log(k * kr)
    return (lnk(22 + h) - lnk(22 - h)) / (2 * h)


say(f"   water: dln k/dT {lnk_w:.5f} per K")
rel = {}
for f, kp, phi in (("TiO2 2 % set B", 8.4, .02), ("palm ash 2 % set B (k_p 0.5)", 0.5, .02), ("TiO2 0.6 % set B", 8.4, .006)):
    rel[f] = dlnk_dT(kp, phi) / lnk_w
    say(f"   {f:30s}: dln k_nf/dT over water's = {rel[f]:.4f}  -> U_temp {temp_term(rel[f]):.4f}")
say("   set A: k_nf/k_w is constant in T, so the ratio is exactly 1.0000")
TEMP2 = temp_term(1.0)
say(f"   U_temp carried at 2 %: {TEMP2:.4f} (old {temp_old:.4f}); the largest set-B change is {max(abs(v - 1) for v in rel.values()) * 100:.2f} % of itself")

say("\n### 3.4 Leftover bias U_bias = 100 x hypot(0.2828 K x shift_c / dT_c^2, 0.2449 K x shift_w / dT_w^2), the old script's formula")
say("   shift_c = cold outlet shift at equal volumetric flow; shift_w = wall-thermocouple shift minus half the cold outlet shift")
say("   Old loading, as the old script (rows at 0.3+0.3 and 0.6 %, sets A and B; Re-400, 1200, 2000 only):")
OLDFLUIDS = ["HYB_WA_TiO2 A", "HYB_WA_TiO2 B", "TiO2_0p6 A", "TiO2_0p6 B", "WA_0p6 A", "WA_0p6 B"]
old_bias = {}
for sc in SC:
    tab = pd.DataFrame({f: shifts_bias(*rows_of(f), sc) for f in OLDFLUIDS})
    old_bias[sc] = tab
    say(f"      {sc:12s} largest per flow: " + ", ".join(f"Re-{r} {tab.loc[r].max():.3f}" for r in tab.index) + " %")

say("\n   Test of the linear scaling (shifts at 0.6 % x 3.33) against the solved TiO2 set B rows, in mK:")
sol = rows_of("TiO2 2 % brinkman")
sc06 = rows_of("TiO2_0p6 B", SCALE)
for r in (400, 1200, 2000):
    say(f"      Re-{r}: cold outlet scaled {sc06[0][r]:.0f}, solved {sol[0][r]:.0f}; wall minus half cold, scaled {sc06[1][r]:.0f}, solved {sol[1][r]:.0f}")
sol1 = rows_of("TiO2 1 % brinkman")
sc06b = rows_of("TiO2_0p6 B", 1.0 / 0.6)
for r in (400, 1200, 2000):
    say(f"      TiO2 1 %, Re-{r}: cold outlet scaled (x1.67) {sc06b[0][r]:.0f}, solved {sol1[0][r]:.0f}")

SRC2 = {
    ("TiO2 2 %", "A"): ("TiO2_0p6 A", SCALE, "estimate: 0.6 % shifts x 3.33"),
    ("TiO2 2 %", "B"): (["TiO2 2 % brinkman", "TiO2 2 % kd_agg3"], 1.0, "solved, larger of the two viscosities"),
    ("palm ash 2 %", "A"): ("WA_0p6 A", SCALE, "estimate: 0.6 % shifts x 3.33"),
    ("palm ash 2 %", "B"): ("WA_0p6 B", SCALE, "estimate: 0.6 % shifts x 3.33"),
    ("hybrid 1+1 %", "A"): ("HYB_WA_TiO2 A", SCALE, "estimate: 0.3+0.3 % shifts x 3.33"),
    ("hybrid 1+1 %", "B"): ("HYB_WA_TiO2 B", SCALE, "estimate: 0.3+0.3 % shifts x 3.33"),
}
BIAS2 = {}
SHIFT2 = {}
for (f, st), (key, fac, why) in SRC2.items():
    if isinstance(key, list):
        parts = [rows_of(k_, fac) for k_ in key]
        dc = pd.concat([p[0].abs() for p in parts], axis=1).max(axis=1)
        dw = pd.concat([p[1].abs() for p in parts], axis=1).max(axis=1)
        SHIFT2[(f, st)] = (dc * np.sign(parts[0][0]), dw * np.sign(parts[0][1]))
    else:
        SHIFT2[(f, st)] = rows_of(key, fac)
    for sc in SC:
        BIAS2[(f, st, sc)] = shifts_bias(*SHIFT2[(f, st)], sc)
say("\n   At 2 %, per cent, at the flows available:")
BMAX = {}
for f in FL:
    for st in ("A", "B"):
        why = SRC2[(f, st)][2]
        for sc in SC:
            ser = BIAS2[(f, st, sc)]
            BMAX[(f, st, sc)] = ser.max()
            say(f"      {f:13s} set {st} {sc:12s}: " + ", ".join(f"Re-{r} {ser[r]:.3f}" for r in ser.index) + f"   max {ser.max():.3f}   [{why}]")
BIAS_F_NG = {f: max(BMAX[(f, st, "no-gravity")] for st in ("A", "B")) for f in FL}
BIAS_F_SM = {f: max(BMAX[(f, st, "self-mixing")] for st in ("A", "B")) for f in FL}
say("   Larger of the two sets, per fluid, no-gravity / self-mixing: " + "; ".join(f"{f} {BIAS_F_NG[f]:.3f} / {BIAS_F_SM[f]:.3f}" for f in FL))
old_max_ng = old_bias["no-gravity"].max().max()
old_max_sm = old_bias["self-mixing"].max().max()
say(f"   Old loading, largest over all fluids, sets and flows: no-gravity {old_max_ng:.3f}, self-mixing {old_max_sm:.3f} (carried as 0.15 for all)")

say("\n### 3.5 Random, flow and drift terms: do they depend on the loading?")
say("   Eq 4.25 (flow) uses only the slope n of water's own curve: no dependence on loading.")
say("   Eqs 4.24 and 4.26 use dT_c and dT_w. A loading changes them only by the shifts of 3.4.")
say("   Test: recompute random + flow + drift with dT of the mean of water and the fluid (shifts interpolated in Re between the flows available):")


def interp_shift(ser):
    xs = np.array(ser.index, dtype=float)
    return np.interp(RE, xs, ser.values)


REL = {}
for f in FL:
    worst = 0.0
    for st in ("A", "B"):
        dc_mK, dw_mK = SHIFT2[(f, st)]
        dcs = interp_shift(dc_mK) / 1000
        dws = interp_shift(dw_mK) / 1000
        for sc, s in ROWS:
            c, w = SC[sc]
            b0 = band(sc, s, 0.0, 0.0, 0.0, 0.0)
            b1 = band(sc, s, 0.0, 0.0, 0.0, 0.0, dtc=c + 0.5 * dcs, dtw=w + 0.5 * dws)
            d = (b1["meas"] - b0["meas"]) / b0["meas"] * 100
            if abs(d) > abs(worst):
                worst = d
    REL[f] = worst
    say(f"   {f:13s}: largest change in random+flow+drift, any set and row: {worst:+.2f} % of itself")

# ================================================================== 4. bands at 2 %
say("\n## 4. The band at 2 %, sigma_d = 20 mK, t = 2, three blocks of each fluid")
UK_MEAN = {f: UK[f][2].mean() for f in FL}
UK_PER = {f: UK[f][2] for f in FL}
say("\n### 4.1 Term table, old against new, mean of five flows, per cent")
for f in FL:
    say(f"\n**{f}**\n")
    say("| Term | Old (printed, 0.6 %) | New, set A | New, set B | Depends on |")
    say("|---|---:|---:|---:|---|")
    sa = BMAX[(f, "A", "no-gravity")]; sb = BMAX[(f, "B", "no-gravity")]
    sa2 = BMAX[(f, "A", "self-mixing")]; sb2 = BMAX[(f, "B", "self-mixing")]
    tb = temp_term(rel['TiO2 2 % set B'] if f == 'TiO2 2 %' else (rel['palm ash 2 % set B (k_p 0.5)'] if f == 'palm ash 2 %' else 1.0))
    say(f"| U_bias, dT of the no-gravity case | 0.15 (computed largest {old_max_ng:.3f}) | {sa:.3f} | {sb:.3f} | the fluid's shifts, so the set |")
    say(f"| U_bias, dT of the self-mixing case | 0.15 (computed largest {old_max_sm:.3f}) | {sa2:.3f} | {sb2:.3f} | the fluid's shifts, so the set |")
    say(f"| U_prop | 0.07 | {PROP2[f]:.3f} | {PROP2[f]:.3f} | the particle and the loading, not the set |")
    say(f"| U_temp | 0.10 (computed {temp_old:.3f}) | {TEMP2:.3f} | {tb:.3f} | water's k; no |")
    say(f"| U_k, mean of five | 0.86 | {UK_MEAN[f]:.3f} | {UK_MEAN[f]:.3f} | the gap between the two sets, so one value |")
    say(f"| random + flow, mean of five, no gravity, s 0.05 / 0.15 | {math.sqrt(band('no-gravity', 0.05, 0, 0, 0, 0)['first']):.3f} / {math.sqrt(band('no-gravity', 0.15, 0, 0, 0, 0)['first']):.3f} | same | same | no (largest change {REL[f]:+.2f} %) |")
    say(f"| drift at 20 mK, no gravity | {band('no-gravity', 0.05, 0, 0, 0, 0)['drift']:.3f} | same | same | no |")

say("\n### 4.2 The three rows of Table 4.8, old and new (per cent)")
say("\nNew values use, for each fluid, the larger bias of the two sets, its own U_prop, U_temp 0.0955 and its own U_k.")
say("\n| Fluid | Annulus | s, K | Measured alone, old | Measured alone, new | With prediction, old | With prediction, new |")
say("|---|---|---:|---:|---:|---:|---:|")
NEWB = {}
for f in FL:
    for sc, s in ROWS:
        bias = BIAS_F_NG[f] if sc == "no-gravity" else BIAS_F_SM[f]
        nb = band(sc, s, bias, PROP2[f], TEMP2, UK_MEAN[f])
        ob = band(sc, s, OLD["bias"], OLD["prop"], temp_old, 0.86)
        NEWB[(f, sc, s)] = (ob, nb)
        say(f"| {f} | {LABEL[sc]} | {s:.2f} | {ob['meas']:.2f} | {nb['meas']:.2f} | {ob['comp']:.2f} | {nb['comp']:.2f} |")

say("\n### 4.2b The same rows with dT of the fluid's session in Eqs 4.24 and 4.26 (mean of water's and the fluid's dT), worst of the two sets")
say("\n| Fluid | Annulus | s, K | Measured alone | With prediction | Change in measured alone, points |")
say("|---|---|---:|---:|---:|---:|")
for f in FL:
    for sc, s in ROWS:
        bias = BIAS_F_NG[f] if sc == "no-gravity" else BIAS_F_SM[f]
        c, w = SC[sc]
        worst = None
        for st in ("A", "B"):
            dc_mK, dw_mK = SHIFT2[(f, st)]
            b1 = band(sc, s, bias, PROP2[f], TEMP2, UK_MEAN[f], dtc=c + 0.5 * interp_shift(dc_mK) / 1000, dtw=w + 0.5 * interp_shift(dw_mK) / 1000)
            if worst is None or b1["meas"] > worst["meas"]:
                worst = b1
        say(f"| {f} | {LABEL[sc]} | {s:.2f} | {worst['meas']:.2f} | {worst['comp']:.2f} | {worst['meas'] - NEWB[(f, sc, s)][1]['meas']:+.2f} |")

say("\n### 4.3 Range to quote (smallest and largest of the three rows), sigma_d = 20 mK")
say("\n| Fluid | Measured alone, old | Measured alone, new | With prediction, old | With prediction, new |")
say("|---|---|---|---|---|")
env = {"meas_lo": [], "meas_hi": [], "comp_lo": [], "comp_hi": []}
for f in FL:
    nm = [NEWB[(f, sc, s)][1]["meas"] for sc, s in ROWS]
    nc = [NEWB[(f, sc, s)][1]["comp"] for sc, s in ROWS]
    om = [NEWB[(f, sc, s)][0]["meas"] for sc, s in ROWS]
    oc = [NEWB[(f, sc, s)][0]["comp"] for sc, s in ROWS]
    env["meas_lo"].append(min(nm)); env["meas_hi"].append(max(nm)); env["comp_lo"].append(min(nc)); env["comp_hi"].append(max(nc))
    say(f"| {f} | {min(om):.1f} to {max(om):.1f} % ({min(om):.2f}, {max(om):.2f}) | {min(nm):.1f} to {max(nm):.1f} % ({min(nm):.2f}, {max(nm):.2f}) | {min(oc):.1f} to {max(oc):.1f} % ({min(oc):.2f}, {max(oc):.2f}) | {min(nc):.1f} to {max(nc):.1f} % ({min(nc):.2f}, {max(nc):.2f}) |")
say(f"\nEnvelope that covers all three fluids (largest value at each end): measured alone {max(env['meas_lo']):.2f} to {max(env['meas_hi']):.2f} %; with a prediction {max(env['comp_lo']):.2f} to {max(env['comp_hi']):.2f} %.")
say(f"Smallest across fluids at each end: measured alone {min(env['meas_lo']):.2f} to {min(env['meas_hi']):.2f} %; with a prediction {min(env['comp_lo']):.2f} to {min(env['comp_hi']):.2f} %.")

say("\n### 4.4 Sensitivity of the with-a-prediction column to the definition of U_k")
say("   (a) the rule used above, (1-n_Nu) x delta; (b) the CFD sensitivity exponent a (0.848, 0.802, 0.757, 0.742, 0.727) in place of (1-n_Nu);")
say("   (c) the set spread alone, no 1 % water term; (d) the old 0.86 kept for every fluid (new bias and prop, old U_k);")
say(f"   (e) (1 - n) taken from the slope of ln h on ln V of Eq 4.25 (mean of 1-n {np.mean(1 - n):.3f}) in place of the n_Nu of ANALYSIS/02 (mean of 1-n {np.mean(1 - KT_N):.3f}).")
A_EXP = np.array([0.8477, 0.8022, 0.7568, 0.7417, 0.7266])
say("\n| Fluid | Row | (a) | (b) | (c) | (d) | (e) |")
say("|---|---|---:|---:|---:|---:|---:|")
for f in FL:
    spread, dl, kt = UK[f]
    for sc, s in ROWS:
        bias = BIAS_F_NG[f] if sc == "no-gravity" else BIAS_F_SM[f]
        res = []
        for ukm in (kt.mean(), (A_EXP * dl).mean(), (1 - KT_N).mean() * spread, 0.86, np.mean(1 - n) * dl):
            res.append(band(sc, s, bias, PROP2[f], TEMP2, ukm)["comp"])
        say(f"| {f} | {LABEL[sc]}, s {s:.2f} | " + " | ".join(f"{x:.2f}" for x in res) + " |")

# ================================================================== 5. single flow
say("\n## 5. The band at a single flow")
say("\n### 5.1 Chapter 4's basis, old loading (Eqs 4.24 and 4.25 per flow; bias 0.15, prop 0.07, temp, drift 2 x 20 mK; U_k per flow)")
pf_old = {}
for sc, s in ROWS + [("self-mixing", 0.15)]:
    pf_old[(sc, s)] = per_flow(sc, s, OLD["bias"], OLD["prop"], temp_old, KT_PRINTED)
    say(f"   {sc:12s} s={s:.2f}: {np.round(pf_old[(sc, s)], 2).tolist()}")
lo = min(v.min() for v in pf_old.values())
hi = max(v.max() for v in pf_old.values())
say(f"   smallest {lo:.3f}, largest {hi:.3f}  (printed: 1.57 to 8.56 in Version 1, 1.6 to 8.6 in Version 2)")

say("\n### 5.2 Chapter 8's basis (a09_band.csv: flow term 1.45 %, bias scaled from the fixed-Re budget, U_k, no drift, no U_prop, no U_temp)")
say(f"   file: smallest U_Nu {PTS.U_Nu.min():.3f}, largest {PTS.U_Nu.max():.3f}  (macros: 1.86 and 8.56)")
r_ = PTS[(PTS.scenario == 'no-gravity model') & (PTS.s_K == 0.15) & (PTS.Re == 2000)].iloc[0]
say(f"   largest cell, no-gravity s 0.15 Re-2000: random {r_.random:.3f}, flow {r_.flow:.2f}, bias {r_.bias:.3f}, U_h {r_.U_h:.3f}, U_Nu {r_.U_Nu:.3f}")
r2 = PTS[(PTS.scenario.str.startswith('self')) & (PTS.s_K == 0.05) & (PTS.Re == 400)].iloc[0]
say(f"   smallest cell, self-mixing s 0.05 Re-400: random {r2.random:.3f}, flow {r2.flow:.2f}, bias {r2.bias:.3f}, U_h {r2.U_h:.3f}, U_Nu {r2.U_Nu:.3f}")
say("   The same two cells on Chapter 4's basis, term by term:")
for sc, s, i in (("no-gravity", 0.15, 4), ("self-mixing", 0.05, 0)):
    c, w = SC[sc]
    rr = rand(s, c, w)[i]
    dr = 100 * T95 * SD * math.sqrt(1 / c[i] ** 2 + 0.75 / w[i] ** 2)
    say(f"      {sc} s {s}: random {rr:.3f}, flow {uflow()[i]:.3f}, bias 0.150, prop 0.070, temp {temp_old:.3f}, drift {dr:.3f}, U_k {KT_PRINTED[i]:.2f} -> total {pf_old[(sc, s)][i]:.3f}")

say("\n### 5.3 At 2 %, Chapter 4's basis, per flow, with the new terms (smallest and largest over the four annulus rows)")
say("\n| Fluid | smallest | largest | row of smallest | row of largest |")
say("|---|---:|---:|---|---|")
for f in FL:
    allv = {}
    for sc, s in ROWS + [("self-mixing", 0.15)]:
        bias = BIAS_F_NG[f] if sc == "no-gravity" else BIAS_F_SM[f]
        allv[(sc, s)] = per_flow(sc, s, bias, PROP2[f], TEMP2, UK_PER[f])
    kmin = min(allv, key=lambda k: allv[k].min())
    kmax = max(allv, key=lambda k: allv[k].max())
    say(f"| {f} | {allv[kmin].min():.2f} | {allv[kmax].max():.2f} | {kmin[0]} s {kmin[1]}, Re-{RE[int(np.argmin(allv[kmin]))]} flow | {kmax[0]} s {kmax[1]}, Re-{RE[int(np.argmax(allv[kmax]))]} flow |")

# ================================================================== 6. worked substitution
say("\n## 6. Worked substitution: U_k for TiO2 2 %")
a, b = KR["TiO2 2 %"]
say(f"   spread = |{a:.4f} - {b:.4f}| x 100 = {abs(a - b) * 100:.3f} %")
dl = UK["TiO2 2 %"][1]
say(f"   delta = sqrt({abs(a - b) * 100:.3f}^2 + 1^2) = {dl:.3f} %")
for i in range(5):
    say(f"      Re-{RE[i]}: (1 - {KT_N[i]:.4f}) x {dl:.3f} = {(1 - KT_N[i]) * dl:.3f} %")
say(f"   mean {UK['TiO2 2 %'][2].mean():.3f} %   (old: mean of 1.00, 0.89, 0.83, 0.80, 0.78 = {KT_PRINTED.mean():.3f})")
nb = NEWB[("TiO2 2 %", "no-gravity", 0.05)][1]
ob = NEWB[("TiO2 2 %", "no-gravity", 0.05)][0]
say(f"   Row 2 of Table 4.8, no gravity s 0.05: measured alone sqrt({nb['first']:.3f} + {nb['com']:.4f} + {nb['drift'] ** 2:.3f}) = {nb['meas']:.3f} %")
say(f"      common terms: bias {BIAS_F_NG['TiO2 2 %']:.3f}^2 + prop {PROP2['TiO2 2 %']:.3f}^2 + temp {TEMP2:.3f}^2 = {nb['com']:.4f} (old {ob['com']:.4f})")
say(f"      compared: sqrt({nb['meas']:.3f}^2 + {UK_MEAN['TiO2 2 %']:.3f}^2) = {nb['comp']:.3f} %  (old sqrt({ob['meas']:.3f}^2 + 0.86^2) = {ob['comp']:.3f} %)")
sc_ = SHIFT2[('TiO2 2 %', 'A')]
say(f"   Bias, TiO2 2 % set A, no gravity, Re-2000 (estimate): shift_c {sc_[0][2000]:.1f} mK, shift_w {sc_[1][2000]:.1f} mK; "
    f"100 x hypot(0.2828 x {abs(sc_[0][2000]) / 1000:.4f}/{SC['no-gravity'][0][4]:.3f}^2, 0.2449 x {abs(sc_[1][2000]) / 1000:.4f}/{SC['no-gravity'][1][4]:.3f}^2) = {BIAS2[('TiO2 2 %', 'A', 'no-gravity')][2000]:.3f} %")

say("\n## 7. Change of each common term, TiO2 2 %, no gravity, mean of five flows, per cent")
for k_, (o, nw) in {"U_bias": (0.15, BIAS_F_NG["TiO2 2 %"]), "U_prop": (0.07, PROP2["TiO2 2 %"]),
                    "U_temp": (temp_old, TEMP2), "U_k": (0.86, UK_MEAN["TiO2 2 %"])}.items():
    say(f"   {k_:7s} old {o:.3f}  new {nw:.3f}  change in the square {nw ** 2 - o ** 2:+.3f}")
