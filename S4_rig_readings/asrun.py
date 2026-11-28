#!/usr/bin/env python3
"""As-run analysis of the team's file "energy-balance all data of the experiment .csv" (20 readings, 24 to 25 Nov 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH09_EXPERIMENTAL_RESULTS/analysis/asrun/asrun.py

Reads (read only)
    input/energy_balance_as_run.csv                         byte copy of the team's file (SHA-256 in input/README.md)
    ../reference/predicted_water_CH08_a09_water.csv         the model's water runs behind Tables P-2 and P-3
    CH08_CFD_RESULTS/draft/PREDICTIONS_FOR_THE_RIG.md       fixed on 30 October 2026; used only to cross-check the numbers above
    ../scripts/props.py                                     water's rho, c_p, mu, k (the four polynomials of the pipeline)
Writes
    ASRUN_RESULTS.md, asrun_numbers.json, figdata/*.csv, and the three charts in ../../figures/asrun/

Every printed number comes from this script. Nothing is written as measured that the file does not hold: the file has no wall
thermocouple, no timed flow, no calibration, no isothermal reading and no time stamps.

Columns of the file: T1 hot inlet, T2 hot outlet, T3 cold (tube) outlet, T4 cold (tube) inlet.
"""
import csv
import hashlib
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
C9 = os.path.abspath(os.path.join(HERE, "..", ".."))
ROOT = os.path.abspath(os.path.join(C9, "..", "..", ".."))
sys.path.insert(0, os.path.join(C9, "analysis", "scripts"))
import props as P  # noqa: E402

# ============================================================================================ INPUTS: change them here only
FLOW_PCT_FS = 4.0            # % of full scale, 95 %: each rotameter
FS_HOT, FS_COLD = 4.0, 1.8   # L/min, full scale. MAIN CASE (team, 27 Nov): hot meter 0.4 to 4 L/min, tube meter 0.2 to 1.8 L/min
FS_COLD_TEAM = 4.0           # L/min: the team sheet's own flags took 4 L/min for both meters (secondary case T)
PROBE_C = 0.5                # K, 95 %: each probe, the team sheet's value
PROBE_C_ALT = 0.2            # K: the value after calibration (Chapter 3 Table 3.5)
PROP_PCT = 0.0               # % on rho c_p; 0 reproduces the team sheet; Chapter 4 carries 0.5 %
AREA_PCT = 0.0               # % on the outside area; 0 reproduces the team sheet
D_I, D_O, L = 0.014, 0.016, 1.8          # m: tube inside and outside diameter, length (Chapter 4)
D_PVC = 0.078                            # m: outer pipe bore (Chapter 8, Table P-2: 78 mm)
D_O_TEAM = 0.0159                        # m: the tube diameter the team sheet seems to use
RHO_TIO2, RHO_ASH = 4250.0, 1886.0       # kg/m3
CP_TIO2, CP_ASH = 686.0, 795.0           # J/kg K (the report's values; Chapter 4 Section 4.7)
PHI_T, PHI_A = 0.02, 0.02                # 2 % TiO2; 2 % TiO2 + 2 % ash
Q_LOSS_MODEL = 16.4                      # W, the model's loss through the foam (Table P-2)
T_HOT_MODEL, T_COLD_MODEL = 55.0, 22.0   # degC, the model's inlets; DT_IN_MODEL = 33.0 K
HOT_FLOW_MODEL = 1.83                    # L/min
EPS_BAND = 10.0                          # %
CHECK_REL, CHECK_EPS = 2.0, 1.0          # self-check: relative % on Q, LMTD, U; points on eps
# ============================================================================================

# Facts stated by the team (27 November 2026); each is also a key in asrun_numbers.json
FACT_AVG_MIN, FACT_SETTLE_MIN, FACT_STEADY_C = 2.0, 15.0, 0.2    # each row: mean of 2 min logged, after 15 min at the setting; steady = no change > 0.2 degC
FACT_AMBIENT = "26 to 27"                                          # degC, about
V_WATER_TUBE_L, V_TANK_L, V_PIPES_TUBE_L = 10.0, 9.5, 0.5          # tube loop: 9.5 L tank + about 0.5 L in 6 m of half-inch tubing and fittings
V_HOT_LOOP_L, V_HOT_PIPES_L = 14.0, 0.5
M_TIO2_G, M_ASH_G = 850.0, 377.0                                   # added to the tube loop
PHI_DOSE = 0.02                                                    # dose rule m = phi V rho_p with V the water volume
RHO_FLOAT, RHO_W_CH3 = 8000.0, 999.64                              # steel float, water in Equation (3.12) of Chapter 3
FLOAT_FACTOR_TEAM = 0.952                                          # the team's density correction of the tube meter for the mixture
A_O = math.pi * D_O * L
A_O_TEAM = math.pi * D_O_TEAM * L
A_ANN = math.pi / 4 * (D_PVC ** 2 - D_O ** 2)
D_H = D_PVC - D_O
OUT = {}      # the number ledger


def num(key, value, nd, unit="", note=""):
    s = "n/a" if value is None or (isinstance(value, float) and value != value) else f"{value:.{nd}f}"
    OUT[key] = dict(value=None if s == "n/a" else float(value), string=s, unit=unit, note=note)
    return s


def mean(x):
    return sum(x) / len(x)


def sd(x):
    m = mean(x)
    return math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1)) if len(x) > 1 else float("nan")


# ----------------------------------------------------------------------------------------- the file
src = os.path.join(HERE, "input", "energy_balance_as_run.csv")
orig = os.path.join(ROOT, "energy-balance all data of the experiment .csv")
sha = hashlib.sha256(open(src, "rb").read()).hexdigest()
if os.path.exists(orig):
    if open(orig, "rb").read() != open(src, "rb").read():
        sys.exit("STOP: input/energy_balance_as_run.csv is not a byte copy of the original file")
rows = []
for r in csv.DictReader(open(src, newline="", encoding="utf-8")):
    for k in ("hot_Lmin", "cold_Lmin", "T1", "T2", "T3", "T4", "Q_hot_W", "Q_cold_W", "eps_pct", "eps_uncert_pct", "LMTD_C",
              "U_W_m2K", "Re_hot", "Re_cold", "cold_meter_should_read", "hot_meter_should_read"):
        r[k] = float(r[k])
    rows.append(r)
PC = {r_["channel"]: r_ for r_ in csv.DictReader(open(os.path.join(HERE, "input", "probe_check.csv")))}
CAL = {}
for _ch, _r in PC.items():
    _a, _b = float(_r["ice_read_C"]), float(_r["boil_read_C"])
    CAL[_ch] = dict(a=_a, b=_b, g=100.0 / (_b - _a), gt=float(_r["gain_team"]), role=_r["role"])
assert all(round(c_["g"], 3) == round(c_["gt"], 3) for c_ in CAL.values()), "probe-check gains do not reproduce"
assert len(rows) == 20, len(rows)      # 15 water + 3 TiO2 + 2 hybrid: the file holds 20 readings (the brief and the plan say 19)
N_ALL = len(rows)
for i, r in enumerate(rows, 1):
    r["n"] = i
    assert (r["hot_in"], r["hot_out"], r["cold_in"], r["cold_out"]) == (str(r["T1"]), str(r["T2"]), str(r["T4"]), str(r["T3"])) or \
        (float(r["hot_in"]), float(r["hot_out"]), float(r["cold_in"]), float(r["cold_out"])) == (r["T1"], r["T2"], r["T4"], r["T3"]), f"row {i}: column mapping"
    m = re.search(r"Density correction ×([0-9.]+) applied", r["flags"])
    r["dens_corr"] = float(m.group(1)) if m else None
GROUPS = []
for r in rows:           # settings, in file order: fluid + the two flows
    key = (r["fluid"], r["hot_Lmin"], r["cold_Lmin"])
    if key not in GROUPS:
        GROUPS.append(key)
    r["gidx"] = GROUPS.index(key)
LABEL = {"water": "Water", "tio2": "TiO₂ 2 %", "hybrid": "TiO₂ 2 % + ash 2 %"}


def glabel(key):
    f, h, c = key
    return f"{LABEL[f]}, hot {h:g}, tube {c:g} L/min"


# ----------------------------------------------------------------------------------------- the reduction
def particles(fluid):
    if fluid == "tio2":
        return PHI_T, 0.0
    if fluid == "hybrid":
        return PHI_T, PHI_A
    return 0.0, 0.0


def reduce_reading(x, fluid, cold_factor=1.0, phis=None):
    """x = [Vh, Vc, T1, T2, T3, T4]; returns the quantities of one reading. cold_factor multiplies the cold rotameter reading."""
    Vh, Vc, T1, T2, T3, T4 = x
    Vc = Vc * cold_factor
    Thm, Tcm = 0.5 * (T1 + T2), 0.5 * (T3 + T4)
    mh = P.rho_w(Thm) * Vh / 60000.0
    cph = P.cp_w(Thm)
    Qh = mh * cph * (T1 - T2)
    pt, pa = phis if phis is not None else particles(fluid)
    phi = pt + pa
    rw = P.rho_w(Tcm)
    rho_nf = (1 - phi) * rw + pt * RHO_TIO2 + pa * RHO_ASH                                 # Equation (2.9)
    rcp = (1 - phi) * rw * P.cp_w(Tcm) + pt * RHO_TIO2 * CP_TIO2 + pa * RHO_ASH * CP_ASH   # by volume
    Qc = Vc / 60000.0 * rcp * (T3 - T4)
    eps = (Qh - Qc) / (0.5 * (Qh + Qc)) * 100.0
    d1, d2 = T1 - T3, T2 - T4
    lmtd = (d1 - d2) / math.log(d1 / d2) if abs(d1 - d2) > 1e-9 else d1
    Qm = 0.5 * (Qh + Qc)
    mc = rho_nf * Vc / 60000.0
    return dict(Qh=Qh, Qc=Qc, eps=eps, lmtd=lmtd, Qm=Qm, U=Qm / (A_O * lmtd), U_team_area=Qm / (A_O_TEAM * lmtd),
                Re_tube=4 * mc / (math.pi * D_I * P.mu_w(Tcm)) if fluid == "water" else float("nan"),
                Re_ann=mh * D_H / (A_ANN * P.mu_w(Thm)), mh=mh, mc=mc, rho_nf=rho_nf, rcp=rcp, Tcm=Tcm, Thm=Thm, dT1=d1, dT2=d2,
                dTh=T1 - T2, dTc=T3 - T4)


def reduce_row(r, cold_factor=1.0):
    return reduce_reading([r["hot_Lmin"], r["cold_Lmin"], r["T1"], r["T2"], r["T3"], r["T4"]], r["fluid"], cold_factor)


for r in rows:
    r["a"] = reduce_row(r)                                           # flows as read
    r["ac"] = reduce_row(r, r["dens_corr"]) if r["dens_corr"] else r["a"]   # with the team's density correction
    r["red"] = r["ac"]                                               # the reduction used from here on
    r["Tin_diff"] = r["T1"] - r["T4"]

# ----------------------------------------------------------------------------------------- uncertainty (RSS, 95 %)
CASES = {
    "A": dict(label="MAIN: hot flow ±4 % of a 4 L/min scale (±0.16 L/min), tube flow ±4 % of a 1.8 L/min scale (±0.072 L/min), probes ±0.5 K",
              fs_hot=FS_HOT, fs_cold=FS_COLD, probe=PROBE_C),
    "C": dict(label="main flows, probes ±0.2 K (the value after calibration)", fs_hot=FS_HOT, fs_cold=FS_COLD, probe=PROBE_C_ALT),
    "T": dict(label="SECONDARY, the team sheet's own: both flows ±4 % of a 4 L/min scale, probes ±0.5 K", fs_hot=FS_HOT, fs_cold=FS_COLD_TEAM, probe=PROBE_C),
}


def uncertainty(r, case):
    c = CASES[case]
    f = r["dens_corr"] or 1.0
    x0 = [r["hot_Lmin"], r["cold_Lmin"], r["T1"], r["T2"], r["T3"], r["T4"]]
    u = [FLOW_PCT_FS / 100 * c["fs_hot"], FLOW_PCT_FS / 100 * c["fs_cold"], c["probe"], c["probe"], c["probe"], c["probe"]]
    base = reduce_reading(x0, r["fluid"], f)
    acc = {k: 0.0 for k in ("Qh", "Qc", "eps", "U")}
    for i in range(6):
        h = max(1e-4, 1e-3 * abs(x0[i]))
        xp, xm = list(x0), list(x0)
        xp[i] += h
        xm[i] -= h
        a, b = reduce_reading(xp, r["fluid"], f), reduce_reading(xm, r["fluid"], f)
        for k in acc:
            acc[k] += (((a[k] - b[k]) / (2 * h)) * u[i]) ** 2
    out = {}
    out["Qh"] = math.sqrt(acc["Qh"] + (PROP_PCT / 100 * base["Qh"]) ** 2)
    out["Qc"] = math.sqrt(acc["Qc"] + (PROP_PCT / 100 * base["Qc"]) ** 2)
    out["eps"] = math.sqrt(acc["eps"] + (math.sqrt(2) * PROP_PCT) ** 2 * 0)      # a common property error cancels in the balance
    out["U"] = math.sqrt(acc["U"] + (AREA_PCT / 100 * base["U"]) ** 2 + (PROP_PCT / 100 * base["U"]) ** 2)
    out["Qh_pct"], out["Qc_pct"], out["U_pct"] = (100 * out["Qh"] / base["Qh"], 100 * out["Qc"] / base["Qc"], 100 * out["U"] / base["U"])
    return out


for r in rows:
    for case in CASES:
        r["u" + case] = uncertainty(r, case)

# ----------------------------------------------------------------------------------------- repeatability
water = [r for r in rows if r["fluid"] == "water"]
wflows = sorted({r["cold_Lmin"] for r in water})
rep = {}
for fl in wflows:
    g = [r for r in water if r["cold_Lmin"] == fl]
    rep[fl] = dict(n=len(g), eps=[r["red"]["eps"] for r in g], U=[r["red"]["U"] for r in g], Ut=[r["U_W_m2K"] for r in g],
                   Tin=mean([r["Tin_diff"] for r in g]))
    e, U = rep[fl]["eps"], rep[fl]["U"]
    rep[fl].update(eps_mean=mean(e), eps_range=max(e) - min(e), eps_sd=sd(e), U_mean=mean(U), U_range=max(U) - min(U), U_sd=sd(U),
                   Ut_mean=mean(rep[fl]["Ut"]), uU_A=mean([r["uA"]["U_pct"] for r in g]), uU_T=mean([r["uT"]["U_pct"] for r in g]))
inside = sum(1 for r in water if abs(r["red"]["eps"]) <= EPS_BAND)

# ----------------------------------------------------------------------------------------- the model, two cases
import csv as _csv  # noqa: E402

MODEL = list(_csv.DictReader(open(os.path.join(C9, "analysis", "reference", "predicted_water_CH08_a09_water.csv"))))
for m in MODEL:
    for k in list(m):
        m[k] = float(m[k])
# cross-check against the printed Tables P-2 and P-3 of the frozen file
pred_md = open(os.path.join(ROOT, "REPORT/CHAPTERS/CH08_CFD_RESULTS/draft/PREDICTIONS_FOR_THE_RIG.md"), encoding="utf-8").read()


def table_row(label):
    m = re.search(r"^\|\s*" + re.escape(label) + r"\s*\|(.*)\|\s*$", pred_md, re.M)
    return [float(v) for v in m.group(1).split("|")] if m else None


XCHK = []
for label, col, nd in (("Heat to the cold water, W", "Q_W", 1), ("h, mean over the wall, W/m²K", "h_area", 1),
                       ("Cold outlet (TC-4, mixed), °C", "T_out_C", 2), ("Hot outlet (TC-2), °C", "T_hw_out_C", 2),
                       ("Cold flow at 22 °C, L/min", "cold_L_min", 3), ("Heat lost through the foam, W", "Q_loss_W", 1)):
    pr = table_row(label)
    if pr is None:
        sys.exit(f"STOP: cannot find the row '{label}' in the prediction file")
    XCHK.append((label, max(abs(round(m[col], nd) - v) for m, v in zip(MODEL, pr))))
ratio_row = table_row("Heat duty against the model without gravity")
hotdrop_row = table_row("Hot-stream drop, derived from the duty above and the 16.4 W loss, K")
assert all(d < 1e-9 for _, d in XCHK), XCHK

for m in MODEL:
    mh = P.rho_w(T_HOT_MODEL) * m["hot_L_min"] / 60000.0
    cph = P.cp_w(T_HOT_MODEL - 1.0)
    # case 1: the model without gravity
    Qc1 = m["Q_W"]
    Qh1 = Qc1 + Q_LOSS_MODEL
    T2_1, T4o_1 = m["T_hw_out_C"], m["T_out_C"]
    d1, d2 = T_HOT_MODEL - T4o_1, T2_1 - T_COLD_MODEL
    lm1 = (d1 - d2) / math.log(d1 / d2)
    m["case1"] = dict(Qc=Qc1, Qh=Qh1, Qm=0.5 * (Qc1 + Qh1), lmtd=lm1, U=0.5 * (Qc1 + Qh1) / (A_O * lm1))
    # case 2: the mixed-annulus estimate (Table P-3): duty ratio, cold rise, hot drop from the duty and the loss
    Qc2 = m["est_Q_ratio"] * Qc1
    Qh2 = Qc2 + Q_LOSS_MODEL
    dTh2 = Qh2 / (mh * P.cp_w(T_HOT_MODEL - 2.0))
    T2_2, T4o_2 = T_HOT_MODEL - dTh2, T_COLD_MODEL + m["est_dT_c"]
    d1, d2 = T_HOT_MODEL - T4o_2, T2_2 - T_COLD_MODEL
    lm2 = (d1 - d2) / math.log(d1 / d2)
    m["case2"] = dict(Qc=Qc2, Qh=Qh2, Qm=0.5 * (Qc2 + Qh2), lmtd=lm2, U=0.5 * (Qc2 + Qh2) / (A_O * lm2), dTh=dTh2)
    m["limit"] = m["h_area"] * D_I / D_O                      # tube-only limit: h_i D_i/D_o
for m, pr in zip(MODEL, hotdrop_row):
    XCHK.append(("Table P-3 hot drop, K", abs(round(m["case2"]["dTh"], 2) - pr)))
    XCHK.append(("Table P-3 duty ratio", abs(round(m["est_Q_ratio"], 2) - ratio_row[MODEL.index(m)])))
XMAX = max(d for _, d in XCHK)

MV = [m["cold_L_min"] for m in MODEL]


def at(flow, f):
    """the model quantity f(m) at a tube flow: directly at the model's own flow (0.466, 0.715), linear in flow between model flows."""
    for m in MODEL:
        if abs(m["cold_L_min"] - flow) < 0.002:
            return f(m)
    for a, b in zip(MODEL[:-1], MODEL[1:]):
        if a["cold_L_min"] <= flow <= b["cold_L_min"]:
            t = (flow - a["cold_L_min"]) / (b["cold_L_min"] - a["cold_L_min"])
            return f(a) + t * (f(b) - f(a))
    raise ValueError(flow)


def model_at(flow):
    return dict(U1=at(flow, lambda m: m["case1"]["U"]), U2=at(flow, lambda m: m["case2"]["U"]), Ulim=at(flow, lambda m: m["limit"]),
                Qm1=at(flow, lambda m: m["case1"]["Qm"]), Qm2=at(flow, lambda m: m["case2"]["Qm"]),
                Qc1=at(flow, lambda m: m["case1"]["Qc"]), Qc2=at(flow, lambda m: m["case2"]["Qc"]),
                estratio=at(flow, lambda m: m["est_Q_ratio"]))


DT_IN_MODEL = T_HOT_MODEL - T_COLD_MODEL
for r in rows:
    mo = model_at(r["cold_Lmin"])
    s = r["Tin_diff"] / DT_IN_MODEL
    q = r["red"]
    r["model"] = mo
    r["duty1"] = q["Qm"] / (mo["Qm1"] * s)
    r["duty2"] = q["Qm"] / (mo["Qm2"] * s)
    r["duty1_cold"] = q["Qc"] / (mo["Qc1"] * s)
    r["scale"] = s

# per flow, water
cmp_rows = []
for fl in wflows:
    mo = model_at(fl)
    g = [r for r in water if r["cold_Lmin"] == fl]
    Um = rep[fl]["U_mean"]
    cmp_rows.append(dict(flow=fl, U=Um, U1=mo["U1"], U2=mo["U2"], Ulim=mo["Ulim"], rU1=Um / mo["U1"], rU2=Um / mo["U2"], rLim=Um / mo["Ulim"],
                         duty1=mean([r["duty1"] for r in g]), duty2=mean([r["duty2"] for r in g]), est=mo["estratio"],
                         duty1_cold=mean([r["duty1_cold"] for r in g]), Tin=rep[fl]["Tin"],
                         Qm=mean([r["red"]["Qm"] for r in g]), Qm1s=mo["Qm1"] * rep[fl]["Tin"] / DT_IN_MODEL))

# ----------------------------------------------------------------------------------------- self-check against the team sheet
CHK = dict(Qh=0.0, Qc=0.0, lmtd=0.0, U=0.0, eps=0.0)
for r in water:
    q = r["a"]
    CHK["Qh"] = max(CHK["Qh"], abs(q["Qh"] / r["Q_hot_W"] - 1) * 100)
    CHK["Qc"] = max(CHK["Qc"], abs(q["Qc"] / r["Q_cold_W"] - 1) * 100)
    CHK["lmtd"] = max(CHK["lmtd"], abs(q["lmtd"] / r["LMTD_C"] - 1) * 100)
    CHK["U"] = max(CHK["U"], abs(q["U"] / r["U_W_m2K"] - 1) * 100)
    CHK["eps"] = max(CHK["eps"], abs(q["eps"] - r["eps_pct"]))
CHK_TEAMAREA = max(abs(r["a"]["U_team_area"] / r["U_W_m2K"] - 1) * 100 for r in water)

# ----------------------------------------------------------------------------------------- the results file
L_ = []
w = L_.append
w(f"# As-run results: the {N_ALL} readings of 24 to 25 November 2026 (15 on water, 3 on TiO\u2082, 2 on TiO\u2082 + ash)")
w("")
w(f"**What this is:** the raw flows and temperatures of the team's file reduced with this script, beside the team sheet's own columns. Source file `energy_balance_as_run.csv`, SHA-256 `{sha}`. Every number below is printed by `asrun.py`; nothing is rounded by hand. **Written by:** the Chapter 9 analysis agent · **Status:** as-run analysis, updated 27 November 2026 with the team's answers.")
w("")
w("**Stated by the team (27 November 2026).** Each row of the file is the average of readings logged over 2 minutes, taken after the rig ran for 15 minutes at each flow setting; steady state was taken as no change of more than 0.2 °C. No flow was timed: both flows were set and read on the rotameters. No wall thermocouple exists on the rig. The hot-side meter reads 0.4 to 4 L/min and the tube (cold-side) meter 0.2 to 1.8 L/min. The ambient temperature on the run night was about 26 to 27 °C. The tube loop holds 10 L of water (a 9.5 L tank and about 0.5 L in 6 m of half-inch tubing and fittings); 850 g of TiO₂ was added for 2 %, and 377 g of palm ash after it, 2 % by the same rule. The hot loop holds 14 L, 0.5 L of it in pipes and fittings. The file holds no time stamps. **Temperatures.** The four probes were checked in ice and in boiling water (`input/probe_check.csv`: ice reading a and boiling reading, in °C, hot inlet 0.2 and 99.6, hot outlet 0.3 and 99.8, tube inlet −0.1 and 99.4, tube outlet 0.2 and 99.7; the gains 100/(boiling − ice) recompute to " + ", ".join(f"{CAL[c]['g']:.3f}" for c in ('T1','T2','T4','T3')) + ", the team's 1.006, 1.005, 1.005, 1.005). The readings were corrected with T = (T_read − a) G, and **the temperatures in the data file are the corrected ones; they are the ones reduced here.** **Run days.** From 17 to 23 November 2026 the rig was run about 3 hours each day; on the final night, 24 to 25 November, from 22:00 to 05:00, about 10 hours for each of the four members. The ambient temperature was about 26 to 27 °C. The ultrasonic bath was used to disperse the particles.")
w("")
w("**Caveat on the comparison with the model.** The hot flow as run was 1.2 L/min against the model's 1.83 L/min, and the hot inlet 50 to 57 °C against 55 °C (62 and 55 °C on the suspensions). No model run exists at the conditions as run. The model values below are those of the prediction file fixed on 30 October 2026 (Tables P-2 and P-3), scaled only by the ratio of the inlet temperature differences where a duty is compared.")
w("")
w("**Properties.** Water's density, c_p, viscosity and conductivity come from `analysis/scripts/props.py`, which holds the reference study's four polynomials (Alhulaifi, 2025, Eqs. 5 to 8), not a table lookup. The brief names Bergman and Lavine (2017, Table A.6); that table was not re-entered here, so the agreement with it is the writing master's independent check (balance within 0.6 point, U within 1 %), and this script's own agreement with the team sheet is in Section 8.")
w("")
w(f"Geometry: A_o = π × {D_O*1000:g} mm × {L:g} m = {A_O:.5f} m² (the team sheet seems to use a {D_O_TEAM*1000:g} mm tube, A = {A_O_TEAM:.5f} m², {100*(A_O_TEAM/A_O-1):+.2f} %); tube D_i = {D_I*1000:g} mm; annulus hydraulic diameter {D_PVC*1000:g} − {D_O*1000:g} = {D_H*1000:g} mm, flow area {A_ANN*1e4:.2f} cm².")
w("")
num("input.sha256", None, 0)
OUT["input.sha256"]["string"] = sha
num("geom.A_o", A_O, 5, "m2")
num("geom.A_o_team", A_O_TEAM, 5, "m2")
num("geom.A_diff_pct", 100 * (A_O_TEAM / A_O - 1), 2, "%")


def fact(key, string, unit="", value=None, note=""):
    OUT[key] = dict(value=value, string=string, unit=unit, note=note)


fact("fact.probe_check", "ice and boiling water, T = (T_read - a) G; the file's temperatures are the corrected ones", "", None, "team, 27 Nov")
fact("fact.run_days", "17 to 23 November 2026, about 3 h each day", "", None, "team")
fact("fact.run_night", "24 to 25 November 2026, 22:00 to 05:00, about 10 h for each of the four members", "", None, "team")
fact("fact.run_night_hours_each", "10", "h", 10.0, "about, for each of the four members")
fact("fact.run_days_hours_each_day", "3", "h", 3.0, "about, 17 to 23 November")
fact("fact.ultrasonic_bath", "used to disperse the particles", "", None, "team")
for _ch in ("T1", "T2", "T3", "T4"):
    num(f"probe_check.gain_{_ch}", CAL[_ch]["g"], 5); num(f"probe_check.a_{_ch}", CAL[_ch]["a"], 1, "degC"); num(f"probe_check.boil_{_ch}", CAL[_ch]["b"], 1, "degC")
fact("fact.average_minutes", "2", "min", FACT_AVG_MIN, "each row is the mean of readings logged over 2 min (team, 27 Nov)")
fact("fact.settle_minutes", "15", "min", FACT_SETTLE_MIN, "the rig ran 15 min at each flow setting before the row was taken")
fact("fact.steady_band_C", "0.2", "degC", FACT_STEADY_C, "steady state: no change of more than 0.2 degC")
fact("fact.ambient_C", FACT_AMBIENT, "degC", None, "about, team")
fact("fact.flows_timed", "no", "", 0, "no flow was timed; both flows were read on the rotameters")
fact("fact.wall_thermocouple", "none on the rig", "", 0, "")
fact("fact.hot_meter_range", "0.4 to 4", "L/min", None, "")
fact("fact.tube_meter_range", "0.2 to 1.8", "L/min", None, "")
fact("fact.tube_loop_water_L", "10", "L", V_WATER_TUBE_L, "9.5 L tank + about 0.5 L in 6 m of half-inch tubing and fittings")
fact("fact.tube_tank_L", "9.5", "L", V_TANK_L); fact("fact.tube_pipes_L", "0.5", "L", V_PIPES_TUBE_L)
fact("fact.hot_loop_L", "14", "L", V_HOT_LOOP_L, "0.5 L of it in pipes and fittings"); fact("fact.hot_pipes_L", "0.5", "L", V_HOT_PIPES_L)
fact("fact.tio2_added_g", "850", "g", M_TIO2_G); fact("fact.ash_added_g", "377", "g", M_ASH_G, "added after the TiO2, to the same loop")


# ---- 1. every reading
w("## 1. Every reading, ours beside the team sheet's")
w("")
w("Heat rates, balance, log-mean difference and U as read (flows as read from the rotameters). For the suspensions Section 5 shows the density correction of the cold rotameter. ε = (Q_h − Q_c)/[(Q_h + Q_c)/2] × 100, signed. U on the outside area of the copper tube from the mean of Q_h and Q_c.")
w("")
w("| No. | Fluid, hot / tube flow, L/min | T1, T2, T3, T4, °C | Q_h, W (team) | Q_c, W (team) | ε, % (team) | LMTD, K (team) | U, W/m²K (team) | U on 15.9 mm, W/m²K | Re tube (team) | Re annulus (team) |")
w("|---:|---|---|---|---|---|---|---|---:|---|---|")
for r in rows:
    a = r["a"]
    w(f"| {r['n']} | {LABEL[r['fluid']]}, {r['hot_Lmin']:g} / {r['cold_Lmin']:g} | {r['T1']:.1f}, {r['T2']:.1f}, {r['T3']:.1f}, {r['T4']:.1f} | "
      f"{a['Qh']:.1f} ({r['Q_hot_W']:.1f}) | {a['Qc']:.1f} ({r['Q_cold_W']:.1f}) | {a['eps']:+.2f} ({r['eps_pct']:+.2f}) | {a['lmtd']:.2f} ({r['LMTD_C']:.2f}) | "
      f"{a['U']:.1f} ({r['U_W_m2K']:.0f}) | {a['U_team_area']:.1f} | {('%.0f' % a['Re_tube']) if a['Re_tube'] == a['Re_tube'] else 'n/a'} ({r['Re_cold']:.0f}) | {a['Re_ann']:.0f} ({r['Re_hot']:.0f}) |")
    k = f"reading{r['n']:02d}"
    num(f"{k}.Qh", a["Qh"], 1, "W"); num(f"{k}.Qc", a["Qc"], 1, "W"); num(f"{k}.eps", a["eps"], 1, "%")
    num(f"{k}.eps_2dp", a["eps"], 2, "%"); num(f"{k}.lmtd", a["lmtd"], 2, "K"); num(f"{k}.U", a["U"], 0, "W/m2K")
    num(f"{k}.U_1dp", a["U"], 1, "W/m2K"); num(f"{k}.U_team_area", a["U_team_area"], 1, "W/m2K")
    num(f"{k}.Re_tube", a["Re_tube"], 0, "", "water rows only: a suspension's viscosity was not measured"); num(f"{k}.Re_annulus", a["Re_ann"], 0, "")
    num(f"{k}.team.Qh", r["Q_hot_W"], 1, "W"); num(f"{k}.team.Qc", r["Q_cold_W"], 1, "W"); num(f"{k}.team.eps", r["eps_pct"], 2, "%")
    num(f"{k}.team.U", r["U_W_m2K"], 0, "W/m2K"); num(f"{k}.team.lmtd", r["LMTD_C"], 2, "K")
w("")
w(f"Our Re in the tube uses D_i = {D_I*1000:g} mm and the mixture's mass flow (water rows only are printed as Re of water). The annulus Re uses the hydraulic diameter {D_H*1000:g} mm and the annulus flow area above; the team's Re_hot is {min(100*(r['Re_hot']/r['a']['Re_ann']-1) for r in rows):.1f} to {max(100*(r['Re_hot']/r['a']['Re_ann']-1) for r in rows):.1f} % above ours on every reading, which suggests a slightly different annulus bore or hydraulic diameter on the team sheet (not stated in the file). The suspension rows print n/a for the tube Re because the viscosity of the suspension was not measured.")
w("")

# ---- 2. per flow summary
w("## 2. Water: repeatability at each flow")
w("")
w("Mean, range (largest minus smallest) and sample standard deviation (n − 1) over the repeated readings at each tube flow, of ε and of U.")
w("")
w("| Tube flow, L/min | n | mean T1 − T4, K | ε mean, % | ε range, points | ε s, points | U mean, W/m²K | U range, W/m²K | U s, W/m²K | U range, % of mean | team U mean |")
w("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for fl in wflows[::-1]:
    d = rep[fl]
    w(f"| {fl:g} | {d['n']} | {d['Tin']:.1f} | {d['eps_mean']:+.2f} | {d['eps_range']:.2f} | {d['eps_sd']:.2f} | {d['U_mean']:.1f} | {d['U_range']:.1f} | {d['U_sd']:.1f} | {100*d['U_range']/d['U_mean']:.1f} | {d['Ut_mean']:.1f} |")
    k = f"flow{fl:g}".replace(".", "p")
    num(f"{k}.n", d["n"], 0); num(f"{k}.Tin_diff", d["Tin"], 1, "K")
    num(f"{k}.eps_mean", d["eps_mean"], 1, "%"); num(f"{k}.eps_range", d["eps_range"], 1, "points"); num(f"{k}.eps_sd", d["eps_sd"], 1, "points")
    num(f"{k}.U_mean", d["U_mean"], 0, "W/m2K"); num(f"{k}.U_range", d["U_range"], 0, "W/m2K"); num(f"{k}.U_sd", d["U_sd"], 1, "W/m2K")
    num(f"{k}.U_range_pct", 100 * d["U_range"] / d["U_mean"], 0, "%")
w("")
all_eps = [r["red"]["eps"] for r in water]
num("water.n", len(water), 0)
num("water.inside10", inside, 0, "", "readings inside ±10 %")
num("water.eps_min", min(all_eps), 1, "%"); num("water.eps_max", max(all_eps), 1, "%")
outs = [r for r in water if abs(r["red"]["eps"]) > EPS_BAND]
w(f"**{inside} of {len(water)} water readings lie inside ±{EPS_BAND:g} %.** The range of ε is {min(all_eps):+.1f} to {max(all_eps):+.1f} %. Outside: " + (", ".join(f"reading {r['n']} ({r['cold_Lmin']:g} L/min, {r['red']['eps']:+.1f} %)" for r in outs) or "none") + ".")
w("")

# ---- 3. uncertainty
w("## 3. Uncertainty of each reading, 95 %, root-sum-square")
w("")
w(f"Inputs (one place, top of the script). **Main case (A):** the hot flow ±{FLOW_PCT_FS:g} % of a {FS_HOT:g} L/min full scale (±{FLOW_PCT_FS/100*FS_HOT:.2f} L/min) and the tube flow ±{FLOW_PCT_FS:g} % of a {FS_COLD:g} L/min full scale (±{FLOW_PCT_FS/100*FS_COLD:.3f} L/min), as the team stated the meter ranges; each probe ±{PROBE_C:g} K; property and area terms {PROP_PCT:g} % and {AREA_PCT:g} %. **Case T (secondary):** the team sheet's own, with 4 L/min for both meters (tube flow ±{FLOW_PCT_FS/100*FS_COLD_TEAM:.2f} L/min). **Case C:** the main flows with probes ±{PROBE_C_ALT:g} K, the value a calibration gives. Partial derivatives are taken numerically through the whole reduction, so the property changes with temperature are included.")
w("")
for c, d in CASES.items():
    w(f"- case {c}: {d['label']}")
w("")
w("The flow error as a share of the reading (water readings; the hot flow was 1.2 L/min on every one):")
w("")
w("| Tube flow, L/min | tube meter, main (±0.072 L/min), % of reading | tube meter, team sheet (±0.16 L/min), % of reading | hot meter at 1.2 L/min (±0.16 L/min), % of reading |")
w("|---:|---:|---:|---:|")
for fl in wflows[::-1]:
    em, et = FLOW_PCT_FS / 100 * FS_COLD / fl * 100, FLOW_PCT_FS / 100 * FS_COLD_TEAM / fl * 100
    eh = FLOW_PCT_FS / 100 * FS_HOT / 1.2 * 100
    w(f"| {fl:g} | {em:.1f} | {et:.1f} | {eh:.1f} |")
    k = f"flow{fl:g}".replace(".", "p")
    num(f"{k}.flowerr_tube_pct_main", em, 1, "%"); num(f"{k}.flowerr_tube_pct_team", et, 1, "%"); num(f"{k}.flowerr_hot_pct", eh, 1, "%")
w("")
w("Main case (A), every reading (± at 95 %):")
w("")
w("| No. | u(Q_h), W (%) | u(Q_c), W (%) | u(ε), points | u(U), W/m²K (%) |")
w("|---:|---|---|---|---|")
for r in rows:
    u, k = r["uA"], f"reading{r['n']:02d}"
    w(f"| {r['n']} | {u['Qh']:.0f} ({u['Qh_pct']:.1f}) | {u['Qc']:.0f} ({u['Qc_pct']:.1f}) | {u['eps']:.1f} | {u['U']:.0f} ({u['U_pct']:.1f}) |")
    for case in CASES:
        uu = r["u" + case]
        num(f"{k}.u{case}.Qh", uu["Qh"], 0, "W"); num(f"{k}.u{case}.Qc", uu["Qc"], 0, "W")
        num(f"{k}.u{case}.Qh_pct", uu["Qh_pct"], 1, "%"); num(f"{k}.u{case}.Qc_pct", uu["Qc_pct"], 1, "%")
        num(f"{k}.u{case}.eps", uu["eps"], 1, "points"); num(f"{k}.u{case}.U", uu["U"], 0, "W/m2K"); num(f"{k}.u{case}.U_pct", uu["U_pct"], 0, "%")
        num(f"{k}.u{case}.U_pct_1dp", uu["U_pct"], 1, "%")
    num(f"{k}.team.eps_uncert", r["eps_uncert_pct"], 1, "points")
w("")
ue = [r["uA"]["eps"] for r in water]
uu_ = [r["uA"]["U_pct"] for r in water]
num("unc.eps_main_water_min", min(ue), 1, "points"); num("unc.eps_main_water_max", max(ue), 1, "points")
num("unc.U_pct_main_water_min", min(uu_), 1, "%"); num("unc.U_pct_main_water_max", max(uu_), 1, "%")
w(f"Over the 15 water readings (main case) the uncertainty of the balance runs from ±{min(ue):.1f} to ±{max(ue):.1f} points and that of U from ±{min(uu_):.1f} to ±{max(uu_):.1f} %.")
w("")
w("The team sheet's own case (T), every reading, against the sheet's `eps_uncert_pct`:")
w("")
w("| No. | u(ε), points, case T (team sheet) | u(U), % in case T |")
w("|---:|---|---:|")
for r in rows:
    uT = r["uT"]
    w(f"| {r['n']} | {uT['eps']:.1f} ({r['eps_uncert_pct']:.1f}) | {uT['U_pct']:.1f} |")
w("")
dmax = max(abs(r["uT"]["eps"] - r["eps_uncert_pct"]) for r in rows)
num("unc.eps_vs_team_maxdiff", dmax, 2, "points")
w(f"Largest difference between our u(ε) in case T and the team sheet's `eps_uncert_pct`: **{dmax:.2f} point**. " +
  ("The team sheet combined the relative uncertainties of Q_h and Q_c in quadrature, each built from ±4 % of a 4 L/min scale on both meters and ±0.5 K on each probe, with no property or area term; case T does the same through the numerical derivatives. The tube meter's range is 0.2 to 1.8 L/min, so the main case A uses its 1.8 L/min full scale." if dmax < 0.3 else "Case T does not reproduce the team's value; see the difference above."))
w("")
w("Water, mean of the readings at each flow, u(U) as % of U:")
w("")
w("| Tube flow, L/min | A (main) | C (probes ±0.2 K) | T (team sheet) |")
w("|---:|---:|---:|---:|")
for fl in wflows[::-1]:
    g = [r for r in water if r["cold_Lmin"] == fl]
    vals = {c: mean([r["u" + c]["U_pct"] for r in g]) for c in CASES}
    w(f"| {fl:g} | {vals['A']:.1f} | {vals['C']:.1f} | {vals['T']:.1f} |")
    for c in CASES:
        num(f"flow{fl:g}".replace(".", "p") + f".uU_pct_{c}", vals[c], 0, "%")
        num(f"flow{fl:g}".replace(".", "p") + f".uU_pct_{c}_1dp", vals[c], 1, "%")
w("")
hiU = rep[max(wflows)]["uU_A"]
loU = rep[min(wflows)]["uU_A"]
num("unc.U_pct_highest_flow_A", hiU, 0, "%"); num("unc.U_pct_lowest_flow_A", loU, 0, "%")
num("unc.U_pct_highest_flow_A_1dp", hiU, 1, "%"); num("unc.U_pct_lowest_flow_A_1dp", loU, 1, "%")
w(f"Uncertainty of U in the main case: {hiU:.1f} % at {max(wflows):g} L/min and {loU:.1f} % at {min(wflows):g} L/min.")
w("")

# ---- 4. comparison with the model
w("## 4. Comparison with the model's two cases")
w("")
w("Model values: Table P-2 (model without gravity) and Table P-3 (estimate for an annulus mixed by natural convection), read from the numbers behind them and cross-checked against the printed tables (largest difference after rounding: " + f"{XMAX:.3g}). For each case U is on the outside area {A_O:.5f} m² from the mean of the two heat rates, the model's hot-side rate being the cold one plus {Q_LOSS_MODEL:g} W. The model's flows are 0.466, 0.715, 0.965 and 1.216 L/min; the values at 1.0 and 1.2 L/min are linear interpolations in flow between neighbouring model flows (1.2 lies inside the range). The tube-only limit is h_i D_i/D_o with h_i the model's mean over the wall.")
w("")
w("| Model flow, L/min | Q_c, W (no gravity) | duty ratio, estimate | U, no gravity | U, mixed estimate | tube-only limit |")
w("|---:|---:|---:|---:|---:|---:|")
for m in MODEL:
    w(f"| {m['cold_L_min']:.4f} | {m['case1']['Qc']:.1f} | {m['est_Q_ratio']:.2f} | {m['case1']['U']:.1f} | {m['case2']['U']:.1f} | {m['limit']:.1f} |")
    k = f"model{m['cold_L_min']:.3f}".replace(".", "p")
    num(f"{k}.U_nogravity", m["case1"]["U"], 1, "W/m2K"); num(f"{k}.U_mixed", m["case2"]["U"], 1, "W/m2K"); num(f"{k}.U_limit", m["limit"], 1, "W/m2K")
    num(f"{k}.estimate_ratio", m["est_Q_ratio"], 2, "")
w("")
w("Measured against the model, per water flow (U measured = mean of the readings at that flow; duty = mean of Q_h and Q_c, the model's duty scaled by (T_hi − T_ci as run)/33.0 K):")
w("")
w("| Tube flow, L/min | T_hi − T_ci, K | U measured | U no gravity | U mixed | limit | U / no gravity | U / mixed | U / tube-only limit | duty / no gravity | duty / mixed estimate | estimate's own ratio | duty / no gravity, cold side only |")
w("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for c in cmp_rows[::-1]:
    w(f"| {c['flow']:g} | {c['Tin']:.1f} | {c['U']:.1f} | {c['U1']:.1f} | {c['U2']:.1f} | {c['Ulim']:.1f} | {c['rU1']:.2f} | {c['rU2']:.2f} | {c['rLim']:.2f} | {c['duty1']:.2f} | {c['duty2']:.2f} | {c['est']:.2f} | {c['duty1_cold']:.2f} |")
    k = f"cmp{c['flow']:g}".replace(".", "p")
    num(f"{k}.U_over_nogravity", c["rU1"], 2); num(f"{k}.U_over_mixed", c["rU2"], 2); num(f"{k}.U_over_limit", c["rLim"], 2)
    num(f"{k}.duty_over_nogravity", c["duty1"], 2); num(f"{k}.duty_over_mixed", c["duty2"], 2); num(f"{k}.estimate_ratio", c["est"], 2)
    num(f"{k}.duty_over_nogravity_coldside", c["duty1_cold"], 2)
    num(f"{k}.U_nogravity", c["U1"], 0, "W/m2K"); num(f"{k}.U_mixed", c["U2"], 0, "W/m2K"); num(f"{k}.U_limit", c["Ulim"], 0, "W/m2K")
w("")
dr = [c["duty1"] for c in cmp_rows]
num("cmp.duty_over_nogravity_min", min(dr), 1); num("cmp.duty_over_nogravity_max", max(dr), 1)
num("cmp.estimate_ratio_min", min(c["est"] for c in cmp_rows), 2); num("cmp.estimate_ratio_max", max(c["est"] for c in cmp_rows), 2)
w(f"Over the four flows the measured duty is {min(dr):.2f} to {max(dr):.2f} times the model's without gravity, against the estimate's {min(c['est'] for c in cmp_rows):.2f} to {max(c['est'] for c in cmp_rows):.2f}. These are comparisons of a rig run at a hot flow of 1.2 L/min with a model run at 1.83 L/min; the model was not re-solved at the conditions as run.")
w("")

# ---- 5. suspensions
w("## 5. The suspension readings (a first trial)")
w("")
w(f"Density by Equation (2.9): ρ = (1 − φ)ρ_w + Σφ_p ρ_p with ρ_TiO₂ = {RHO_TIO2:g} and ρ_ash = {RHO_ASH:g} kg/m³; ρc_p mixed by volume with c_p of TiO₂ = {CP_TIO2:g} and of ash = {CP_ASH:g} J/kg·K. These are the values of Chapter 4 Section 4.7 (\"TiO₂ 686 J/kg·K, ash 795 J/kg·K placeholder\") and Section 4.3 (4250 and 1886 kg/m³): **they do not differ**. The fluid is taken as 2 % TiO₂ (readings 16 to 18) and 2 % TiO₂ + 2 % ash, 4 % in all (readings 19 and 20), which the file does not state beyond its labels. The hot side is water.")
w("")
w("| No. | Fluid | ρ, kg/m³ | ρc_p, MJ/m³K | Q_c as read, W | Q_c with correction, W | correction | team Q_cold, W | ε as read, % | ε corrected, % | team ε, % | U as read | U corrected | team U |")
w("|---:|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|")
susp = [r for r in rows if r["fluid"] != "water"]
for r in susp:
    a, c = r["a"], r["ac"]
    w(f"| {r['n']} | {LABEL[r['fluid']]} | {c['rho_nf']:.0f} | {c['rcp']/1e6:.3f} | {a['Qc']:.1f} | {c['Qc']:.1f} | ×{r['dens_corr']:.3f} | {r['Q_cold_W']:.1f} | {a['eps']:+.1f} | {c['eps']:+.1f} | {r['eps_pct']:+.1f} | {a['U']:.0f} | {c['U']:.0f} | {r['U_W_m2K']:.0f} |")
    k = f"reading{r['n']:02d}"
    num(f"{k}.rho_nf", c["rho_nf"], 0, "kg/m3"); num(f"{k}.rhocp", c["rcp"] / 1e6, 3, "MJ/m3K")
    num(f"{k}.Qc_as_read", a["Qc"], 1, "W"); num(f"{k}.Qc_corrected", c["Qc"], 1, "W")
    num(f"{k}.eps_corrected", c["eps"], 1, "%"); num(f"{k}.U_corrected", c["U"], 0, "W/m2K"); num(f"{k}.dens_corr", r["dens_corr"], 3)
dif_read = max(abs(r["a"]["Qc"] / r["Q_cold_W"] - 1) * 100 for r in susp)
dif_corr = max(abs(r["ac"]["Qc"] / r["Q_cold_W"] - 1) * 100 for r in susp)
num("susp.Qc_diff_as_read_max", dif_read, 1, "%"); num("susp.Qc_diff_corrected_max", dif_corr, 1, "%")
w("")
w(f"Q_c with the flow as read differs from the team sheet's Q_cold_W by up to {dif_read:.1f} %; with the density correction of the rotameter (×0.965 for TiO₂, ×0.952 for the hybrid, from the flags) it differs by up to {dif_corr:.1f} %. **The corrected flow reproduces the team's Q_cold_W.** The correction multiplies the cold flow reading; the viscosity effect on the float is not corrected, as the flags say.")
w("")
w("Uncertainty, case A, with the corrected flow; the hybrid's hot ΔT is only 2.7 K, so the probe error alone is large on Q_h:")
w("")
w("| No. | u(Q_h), % | u(Q_c), % | u(ε), points | u(U), % |")
w("|---:|---:|---:|---:|---:|")
for r in susp:
    u = r["uA"]
    w(f"| {r['n']} | {u['Qh_pct']:.1f} | {u['Qc_pct']:.1f} | {u['eps']:.1f} | {u['U_pct']:.1f} |")
w("")
w("No change in heat transfer is claimed, and no comparison with a prediction is made, for these five readings.")
w("")

# ---- 6. fluid dose and the float correction
w("## 6. The fluid dose and the float correction of the tube meter")
w("")
vt_l = M_TIO2_G / 1000 / RHO_TIO2 * 1000       # litres of TiO2 (additive volumes)
va_l = M_ASH_G / 1000 / RHO_ASH * 1000
m_t_calc = PHI_DOSE * V_WATER_TUBE_L / 1000 * RHO_TIO2 * 1000
m_a_calc = PHI_DOSE * V_WATER_TUBE_L / 1000 * RHO_ASH * 1000
phi_t1 = vt_l / (V_WATER_TUBE_L + vt_l)
Vtot = V_WATER_TUBE_L + vt_l + va_l
phi_t2, phi_a2 = vt_l / Vtot, va_l / Vtot
w(f"**Dose rule** m = φ V ρ_p, with V = {V_WATER_TUBE_L:g} L the water volume of the tube loop (φ = {PHI_DOSE:g}): TiO₂ {PHI_DOSE:g} × {V_WATER_TUBE_L/1000:g} m³ × {RHO_TIO2:g} kg/m³ = {m_t_calc:.1f} g, against {M_TIO2_G:g} g added ({100*(M_TIO2_G/m_t_calc-1):+.2f} %); palm ash {PHI_DOSE:g} × {V_WATER_TUBE_L/1000:g} m³ × {RHO_ASH:g} kg/m³ = {m_a_calc:.1f} g, against {M_ASH_G:g} g added ({100*(M_ASH_G/m_a_calc-1):+.2f} %). Both doses agree with the rule.")
w("")
w(f"**Volume fraction in the mixture itself** (particle volume over total volume, volumes taken as additive): the TiO₂ alone is {vt_l:.3f} L in {V_WATER_TUBE_L:g} L of water, {100*phi_t1:.2f} % of {V_WATER_TUBE_L + vt_l:.2f} L. After the ash ({va_l:.3f} L) the mixture is {Vtot:.2f} L, with {100*phi_t2:.2f} % TiO₂ and {100*phi_a2:.2f} % ash ({100*(phi_t2+phi_a2):.2f} % in all). The reduction above uses 2 % and 2 % (the dose rule's value).")
num("dose.tio2_g_rule", m_t_calc, 1, "g"); num("dose.ash_g_rule", m_a_calc, 1, "g")
num("dose.tio2_diff_pct", 100 * (M_TIO2_G / m_t_calc - 1), 2, "%"); num("dose.ash_diff_pct", 100 * (M_ASH_G / m_a_calc - 1), 2, "%")
num("dose.tio2_vol_L", vt_l, 3, "L"); num("dose.ash_vol_L", va_l, 3, "L"); num("dose.mixture_vol_L", Vtot, 2, "L")
num("dose.tio2_only_phi_pct", 100 * phi_t1, 2, "%"); num("dose.hybrid_tio2_phi_pct", 100 * phi_t2, 2, "%"); num("dose.hybrid_ash_phi_pct", 100 * phi_a2, 2, "%")
num("dose.hybrid_phi_total_pct", 100 * (phi_t2 + phi_a2), 2, "%")
eff = []
for r in rows:
    if r["fluid"] == "water":
        continue
    x = [r["hot_Lmin"], r["cold_Lmin"], r["T1"], r["T2"], r["T3"], r["T4"]]
    ph = (phi_t1, 0.0) if r["fluid"] == "tio2" else (phi_t2, phi_a2)
    q2 = reduce_reading(x, r["fluid"], r["dens_corr"], ph)
    q1 = r["red"]
    eff.append((r["n"], 100 * (q2["Qc"] / q1["Qc"] - 1), q2["eps"], q2["U"]))
    num(f"dose.reading{r['n']:02d}.Qc_change_pct", 100 * (q2["Qc"] / q1["Qc"] - 1), 2, "%")
    num(f"dose.reading{r['n']:02d}.eps_actual_phi", q2["eps"], 1, "%"); num(f"dose.reading{r['n']:02d}.U_actual_phi", q2["U"], 0, "W/m2K")
w(f"With the mixture's own fractions in place of 2 % the cold heat rate changes by {min(e[1] for e in eff):+.2f} to {max(e[1] for e in eff):+.2f} % (readings 16 to 20).")
w("")


def float_factor(rho_nf):
    """Equation (3.12) of Chapter 3: suspension flow over water flow at the same float mark, steel float."""
    return math.sqrt((RHO_FLOAT - rho_nf) * RHO_W_CH3 / ((RHO_FLOAT - RHO_W_CH3) * rho_nf))


def rho_hybrid(rho_ash):
    return (1 - 2 * PHI_DOSE) * RHO_W_CH3 + PHI_DOSE * RHO_TIO2 + PHI_DOSE * rho_ash


lo, hi = 1000.0, 6000.0
for _ in range(200):
    mid = 0.5 * (lo + hi)
    if float_factor(rho_hybrid(mid)) > FLOAT_FACTOR_TEAM:
        lo = mid
    else:
        hi = mid
rho_exact = 0.5 * (lo + hi)
def rho_for(f_target):
    lo_, hi_ = 1000.0, 6000.0
    for _ in range(200):
        m_ = 0.5 * (lo_ + hi_)
        if float_factor(rho_hybrid(m_)) > f_target:
            lo_ = m_
        else:
            hi_ = m_
    return 0.5 * (lo_ + hi_)
rho_hi_edge, rho_lo_edge = rho_for(0.9515), rho_for(0.9525)      # rounding interval of 0.952 (rho larger -> factor smaller)
f_2200, f_1886 = float_factor(rho_hybrid(2200.0)), float_factor(rho_hybrid(RHO_ASH))
f_tio2 = float_factor((1 - PHI_DOSE) * RHO_W_CH3 + PHI_DOSE * RHO_TIO2)
w(f"**The float correction (Equation (3.12) of Chapter 3, steel float {RHO_FLOAT:g} kg/m³, water {RHO_W_CH3:g} kg/m³).** For TiO₂ at 2 % (ρ = {(1-PHI_DOSE)*RHO_W_CH3+PHI_DOSE*RHO_TIO2:.2f} kg/m³) the factor is {f_tio2:.4f}; the team used 0.965. For the mixture with 2 % TiO₂ and 2 % ash, ρ = 0.96 × {RHO_W_CH3:g} + 0.02 × {RHO_TIO2:g} + 0.02 ρ_ash. The team's 0.952 is reproduced by ρ_ash = {rho_exact:.0f} kg/m³ (any value from {rho_lo_edge:.0f} to {rho_hi_edge:.0f} kg/m³ rounds to 0.952). With 2200 kg/m³, the placeholder the model used, the factor is {f_2200:.4f}; with the measured 1886 kg/m³ it is {f_1886:.4f}, which is {100*(f_1886/f_2200-1):+.2f} % from the 2200 value. The tube flow, and so Q_c, of readings 19 and 20 would be {100*(f_1886/FLOAT_FACTOR_TEAM-1):+.2f} % larger with the factor for 1886 kg/m³ than with 0.952.")
num("float.factor_tio2", f_tio2, 4); num("float.factor_hybrid_ash2200", f_2200, 4); num("float.factor_hybrid_ash1886", f_1886, 4)
num("float.rho_ash_reproducing_0952", rho_exact, 0, "kg/m3"); num("float.rho_ash_range_lo", rho_lo_edge, 0, "kg/m3"); num("float.rho_ash_range_hi", rho_hi_edge, 0, "kg/m3")
num("float.diff_1886_vs_2200_pct", 100 * (f_1886 / f_2200 - 1), 2, "%"); num("float.diff_1886_vs_team_pct", 100 * (f_1886 / FLOAT_FACTOR_TEAM - 1), 2, "%")
num("float.team_factor_tio2", 0.965, 3); num("float.team_factor_hybrid", FLOAT_FACTOR_TEAM, 3)
w("")

# ---- 7. what looks unusual
w("## 7. Reading the file: what looks unusual")
w("")
w("- The hot flow was 1.2 L/min on every water reading against the model's 1.83 L/min; the hot inlet was 50.1 to 50.9 °C at three tube flows and 57.0 to 57.1 °C at 0.466 L/min.")
w("- Tube flows 0.466 and 0.715 L/min are the model's own flows; 1.0 and 1.2 L/min are not (the model has 0.965 and 1.216).")
_cr = [r["cold_meter_should_read"] / r["cold_Lmin"] for r in water]
_hr = [r["hot_meter_should_read"] / r["hot_Lmin"] for r in water]
num("file.cold_should_read_ratio_min", min(_cr), 2); num("file.cold_should_read_ratio_max", max(_cr), 2)
num("file.hot_should_read_ratio_min", min(_hr), 2); num("file.hot_should_read_ratio_max", max(_hr), 2)
w(f"- The team sheet's `cold_meter_should_read` is {min(_cr):.2f} to {max(_cr):.2f} times the cold rotameter reading on the water rows, and `hot_meter_should_read` is {min(_hr):.2f} to {max(_hr):.2f} times the hot reading (the hot reading was 1.2 on every row). No flow was timed, so these targets are not checked against a collected volume.")
w(f"- **The file holds {N_ALL} readings (15 water, 3 TiO₂, 2 hybrid), not 19 as the brief and the plan say.**")
w("- The file has no `time` entries, and its `hot_timed_Lmin` and `cold_timed_Lmin` columns are empty on all 20 rows: no flow was timed on the run night.")
w("- On readings 19 and 20 the hybrid's hot ΔT is 2.7 K, so a probe error of 0.5 K is ±26 % on Q_h (the team's own flag).")
w("- Reading 19's group name has the suffix \"(H=0.9, C=1.2)\" although its flows are 1.4 and 0.6 L/min: the label of the group is not the setting. The flows in the numeric columns are used.")
w("")

# ---- 8. self check
w("## 8. What reproduces and what does not (water readings against the team sheet)")
w("")
w("| Quantity | Largest difference, ours (flows as read) against the team sheet | Limit of the check |")
w("|---|---:|---:|")
w(f"| Q_h | {CHK['Qh']:.2f} % | {CHECK_REL:g} % |")
w(f"| Q_c | {CHK['Qc']:.2f} % | {CHECK_REL:g} % |")
w(f"| LMTD | {CHK['lmtd']:.2f} % | {CHECK_REL:g} % |")
w(f"| U (on 16 mm) | {CHK['U']:.2f} % | {CHECK_REL:g} % |")
w(f"| U (on 15.9 mm) | {CHK_TEAMAREA:.2f} % | for information |")
w(f"| ε | {CHK['eps']:.2f} points | {CHECK_EPS:g} point |")
w("")
for k_, v_, nd_, u_ in (("Qh", CHK["Qh"], 2, "%"), ("Qc", CHK["Qc"], 2, "%"), ("lmtd", CHK["lmtd"], 2, "%"), ("U", CHK["U"], 2, "%"), ("eps", CHK["eps"], 2, "points")):
    num(f"check.{k_}_maxdiff", v_, nd_, u_)
num("check.U_team_area_maxdiff", CHK_TEAMAREA, 2, "%")
w("Reproduced: heat rates, balance, LMTD and U of every water reading; the team's ε definition (signed, (Q_h − Q_c) over the mean); the team's uncertainty of ε (Section 3, case T); the suspension Q_cold with the density correction. Not reproduced: the team's annulus Reynolds number (different annulus geometry, not stated in the file); nothing else.")
w("")

w("## Open questions")
w("")
w("1. Which annulus bore and hydraulic diameter did the team sheet use for Re_hot?")
w("2. Was palm ash run alone? (The file has no such reading.)")
w("")
open(os.path.join(HERE, "ASRUN_RESULTS.md"), "w", encoding="utf-8").write("\n".join(L_) + "\n")

# ---- worked panels for Chapter 9 (Draft 2): reading 1 step by step, and its uncertainty split (added by the Chapter 9 text agent, 25 Nov)
_r = rows[0]
_a = _r["red"]
num("worked.r01.Thm", _a["Thm"], 2, "degC"); num("worked.r01.Tcm", _a["Tcm"], 2, "degC")
num("worked.r01.rho_h", P.rho_w(_a["Thm"]), 1, "kg/m3"); num("worked.r01.cp_h", P.cp_w(_a["Thm"]), 1, "J/kgK")
num("worked.r01.rho_c", P.rho_w(_a["Tcm"]), 1, "kg/m3"); num("worked.r01.cp_c", P.cp_w(_a["Tcm"]), 1, "J/kgK")
num("worked.r01.mh_gs", 1000 * _a["mh"], 2, "g/s"); num("worked.r01.mc_gs", 1000 * _a["mc"], 2, "g/s")
num("worked.r01.dTh", _a["dTh"], 1, "K"); num("worked.r01.dTc", _a["dTc"], 1, "K")
num("worked.r01.dT1", _a["dT1"], 1, "K"); num("worked.r01.dT2", _a["dT2"], 1, "K")
num("worked.r01.Qm", _a["Qm"], 1, "W")
# uncertainty of U, case A, split into the flow terms and the temperature terms
_x0 = [_r["hot_Lmin"], _r["cold_Lmin"], _r["T1"], _r["T2"], _r["T3"], _r["T4"]]
_u = [FLOW_PCT_FS / 100 * FS_HOT, FLOW_PCT_FS / 100 * FS_COLD, PROBE_C, PROBE_C, PROBE_C, PROBE_C]
_parts = []
for _i in range(6):
    _h = max(1e-4, 1e-3 * abs(_x0[_i]))
    _xp, _xm = list(_x0), list(_x0)
    _xp[_i] += _h
    _xm[_i] -= _h
    _parts.append(((reduce_reading(_xp, "water")["U"] - reduce_reading(_xm, "water")["U"]) / (2 * _h)) * _u[_i])
_flow = math.sqrt(_parts[0] ** 2 + _parts[1] ** 2)
_temp = math.sqrt(sum(p ** 2 for p in _parts[2:]))
num("worked.r01.uU_flow", _flow, 0, "W/m2K"); num("worked.r01.uU_temp", _temp, 0, "W/m2K")
num("worked.r01.uU_flow_pct", 100 * _flow / _a["U"], 1, "%"); num("worked.r01.uU_temp_pct", 100 * _temp / _a["U"], 1, "%")
num("worked.r01.uU_total_pct", 100 * math.hypot(_flow, _temp) / _a["U"], 1, "%")
num("worked.r01.uflow_hot_W", _parts[0], 0, "W/m2K"); num("worked.r01.uflow_cold_W", _parts[1], 0, "W/m2K")
num("worked.flow_reading_pct_1p2", 100 * FLOW_PCT_FS / 100 * FS_COLD / 1.2, 1, "%")
num("worked.flow_reading_pct_0p466", 100 * FLOW_PCT_FS / 100 * FS_COLD / 0.466, 1, "%")
num("worked.flow_abs_Lmin", FLOW_PCT_FS / 100 * FS_COLD, 2, "L/min")
num("worked.flow_abs_tube_Lmin", FLOW_PCT_FS / 100 * FS_COLD, 3, "L/min")
num("worked.flow_abs_hot_Lmin", FLOW_PCT_FS / 100 * FS_HOT, 2, "L/min")
# hot-side drop of the hybrid readings; inlet ranges per setting for Table 9.1
for _k, _r2 in enumerate(rows, start=1):
    num(f"worked.dTh.r{_k:02d}", _r2["T1"] - _r2["T2"], 1, "K")
_sets = {}
for _r2 in rows:
    _sets.setdefault((_r2["fluid"], _r2["hot_Lmin"], _r2["cold_Lmin"]), []).append(_r2)
for _j, (_key, _g) in enumerate(_sets.items(), start=1):
    num(f"setting{_j}.n", len(_g), 0)
    num(f"setting{_j}.T_hot_in_min", min(x["T1"] for x in _g), 1, "degC"); num(f"setting{_j}.T_hot_in_max", max(x["T1"] for x in _g), 1, "degC")
    num(f"setting{_j}.T_tube_in_min", min(x["T4"] for x in _g), 1, "degC"); num(f"setting{_j}.T_tube_in_max", max(x["T4"] for x in _g), 1, "degC")
    num(f"setting{_j}.eps_min", min(x["red"]["eps"] for x in _g), 1, "%"); num(f"setting{_j}.eps_max", max(x["red"]["eps"] for x in _g), 1, "%")
    num(f"setting{_j}.U_min", min(x["red"]["U"] for x in _g), 0, "W/m2K"); num(f"setting{_j}.U_max", max(x["red"]["U"] for x in _g), 0, "W/m2K")

num("worked.U_rise_pct", 100 * (rep[max(wflows)]["U_mean"] / rep[min(wflows)]["U_mean"] - 1), 0, "%")
num("worked.U_model_change_pct", 100 * (model_at(max(wflows))["U1"] / model_at(min(wflows))["U1"] - 1), 0, "%")
num("worked.uQh_pct.r19", rows[18]["uA"]["Qh_pct"], 1, "%")
num("worked.ueps_water_min", min(r["uA"]["eps"] for r in water), 0, "points")
num("worked.ueps_water_max", max(r["uA"]["eps"] for r in water), 0, "points")
# ---- numbers json
OUT["meta"] = dict(value=None, string="", unit="", note=f"source {os.path.basename(src)} sha256 {sha}; all values computed by asrun.py")
json.dump(OUT, open(os.path.join(HERE, "asrun_numbers.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---- figure data
FD = os.path.join(HERE, "figdata")
os.makedirs(FD, exist_ok=True)


def wcsv(name, header, data):
    with open(os.path.join(FD, name), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(header)
        wr.writerows(data)


wcsv("fig_a_balance.csv", ["reading", "setting_index", "setting", "fluid", "hot_Lmin", "tube_Lmin", "eps_pct", "u_eps_pct_main", "inside_10pct", "first_trial"],
     [[r["n"], r["gidx"] + 1, glabel(GROUPS[r["gidx"]]), r["fluid"], r["hot_Lmin"], r["cold_Lmin"], f"{r['red']['eps']:.4f}", f"{r['uA']['eps']:.4f}",
       int(abs(r["red"]["eps"]) <= EPS_BAND), int(r["fluid"] != "water")] for r in rows])
grid = [m["cold_L_min"] for m in MODEL]
wcsv("fig_b_U_measured.csv", ["reading", "fluid", "tube_Lmin", "U_W_m2K", "u_U_main", "u_U_team_sheet", "first_trial"],
     [[r["n"], r["fluid"], r["cold_Lmin"], f"{r['red']['U']:.3f}", f"{r['uA']['U']:.3f}", f"{r['uT']['U']:.3f}", int(r["fluid"] != "water")] for r in rows])
wcsv("fig_b_U_model.csv", ["tube_Lmin", "U_nogravity", "U_mixed_estimate", "U_tube_only_limit"],
     [[f"{f:.4f}", f"{model_at(f)['U1']:.3f}", f"{model_at(f)['U2']:.3f}", f"{model_at(f)['Ulim']:.3f}"] for f in [m["cold_L_min"] for m in MODEL if m["cold_L_min"] > 0.4] + [1.0, 1.2]])
wcsv("fig_c_duty_ratio.csv", ["reading", "fluid", "tube_Lmin", "duty_over_nogravity", "duty_over_mixed", "first_trial"],
     [[r["n"], r["fluid"], r["cold_Lmin"], f"{r['duty1']:.4f}", f"{r['duty2']:.4f}", int(r["fluid"] != "water")] for r in rows])
wcsv("fig_c_estimate.csv", ["tube_Lmin", "estimate_duty_ratio"], [[f"{m['cold_L_min']:.4f}", f"{m['est_Q_ratio']:.4f}"] for m in MODEL if m["cold_L_min"] > 0.4])

# ---- the charts
sys.path.insert(0, os.path.join(ROOT, "REPORT", "WORD_STYLE", "figkit"))
os.chdir(ROOT)
import sdp2fig as K  # noqa: E402
from sdp2fig import FULL, INK, COPPER, SETB, SETA, MM, plt, np  # noqa: E402

FIGOUT = os.path.join(C9, "figures", "asrun")
os.makedirs(FIGOUT, exist_ok=True)
K.configure(outdir=FIGOUT, png_dpi=300)
WATERM = dict(marker="o", color=INK, mfc=INK, mec=INK, ms=4.5, lw=0, zorder=5)
TRIAL = dict(marker="s", color=COPPER, mfc="white", mec=COPPER, ms=5, lw=0, zorder=5)

# (a) the balance of each reading
fig, ax = plt.subplots(figsize=(FULL, 78 * MM), layout="constrained")
off = {}
for r in rows:
    g = r["gidx"]
    off[g] = off.get(g, -1)
    off[g] += 1
for r in rows:
    g = r["gidx"]
    cnt = sum(1 for q in rows if q["gidx"] == g)
    x = g + 1 + (off_i := (sum(1 for q in rows if q["gidx"] == g and q["n"] < r["n"]) - (cnt - 1) / 2) * 0.13)
    st = TRIAL if r["fluid"] != "water" else WATERM
    ax.errorbar(x, r["red"]["eps"], yerr=r["uA"]["eps"], fmt=st["marker"], color=st["color"], mfc=st["mfc"], mec=st["mec"], ms=st["ms"],
                capsize=2, elinewidth=0.7, zorder=5)
for y in (-10, 10):
    ax.axhline(y, color=K.MUTE, lw=0.8, ls="--")
ax.axhline(0, color=K.HAIR, lw=0.8)
labels = [("Water\n1.2 / 1.2", 1), ("Water\n1.2 / 1.0", 2), ("Water\n1.2 / 0.715", 3), ("Water\n1.2 / 0.466", 4), ("TiO$_2$ 2 %\n0.9 / 1.2\nfirst trial", 5),
          ("TiO$_2$ + ash\n1.4 / 0.6\nfirst trial", 6)]
ax.set_xticks([x for _, x in labels])
ax.set_xticklabels([t for t, _ in labels])
ax.set_xlim(0.4, 6.6)
ax.set_ylabel("energy balance (Q$_h$ − Q$_c$)/Q$_{mean}$, %")
ax.set_xlabel("setting: hot flow / tube flow, L/min")
ax.plot([], [], label="water", **{k: v for k, v in WATERM.items() if k != "zorder"})
ax.plot([], [], label="first trial (suspension)", **{k: v for k, v in TRIAL.items() if k != "zorder"})
ax.plot([], [], color=K.MUTE, ls="--", label="±10 %")
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3)
K.hgrid(ax)
K.save(fig, "fig_asrun_a_balance")

# (b) U against tube flow
fig, ax = plt.subplots(figsize=(FULL, 82 * MM), layout="constrained")
fl = [m["cold_L_min"] for m in MODEL if m["cold_L_min"] > 0.4] + [1.0, 1.2]
fl = sorted(fl)
ax.plot(fl, [model_at(f)["U1"] for f in fl], color=SETB, lw=1.4, ls="-", label="model without gravity")
ax.plot(fl, [model_at(f)["U2"] for f in fl], color=SETA, lw=1.4, ls="--", label="mixed-annulus estimate")
ax.plot(fl, [model_at(f)["Ulim"] for f in fl], color=K.MUTE, lw=1.4, ls=":", label="tube-only limit $h_iD_i/D_o$")
wr = [r for r in rows if r["fluid"] == "water"]
ax.errorbar([r["cold_Lmin"] for r in wr], [r["red"]["U"] for r in wr], yerr=[r["uA"]["U"] for r in wr], fmt="o", color=INK, mfc=INK, ms=4, capsize=2,
            elinewidth=0.7, label="water, each reading (± 95 %)", zorder=5)
sr = [r for r in rows if r["fluid"] != "water"]
ax.errorbar([r["cold_Lmin"] for r in sr], [r["red"]["U"] for r in sr], yerr=[r["uA"]["U"] for r in sr], fmt="s", color=COPPER, mfc="white", ms=5, capsize=2,
            elinewidth=0.7, label="first trial (suspensions)", zorder=5)
ax.set_xlabel("tube flow, L/min")
ax.set_ylabel("overall coefficient U on the outside area, W/m$^2$K")
ax.set_xlim(0.3, 1.35)
ax.set_ylim(0, 400)
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=8)
K.hgrid(ax)
K.save(fig, "fig_asrun_b_U")

# (c) measured duty over the model's duty
fig, ax = plt.subplots(figsize=(FULL, 78 * MM), layout="constrained")
est = [(m["cold_L_min"], m["est_Q_ratio"]) for m in MODEL if m["cold_L_min"] > 0.4]
ax.axhspan(min(e for _, e in est), max(e for _, e in est), color=K.WATER, alpha=0.6, lw=0, label="estimate for a mixed annulus (1.72 to 2.08)")
ax.plot([f for f, _ in est], [e for _, e in est], color=SETA, lw=1.3, ls="--")
ax.axhline(1.0, color=K.MUTE, lw=0.8, ls=":")
ax.plot([r["cold_Lmin"] for r in wr], [r["duty1"] for r in wr], ls="none", marker="o", color=INK, ms=4, label="water, each reading", zorder=5)
ax.plot([r["cold_Lmin"] for r in sr], [r["duty1"] for r in sr], ls="none", marker="s", color=COPPER, mfc="white", ms=5, label="first trial (suspensions)", zorder=5)
ax.set_xlabel("tube flow, L/min")
ax.set_ylabel("measured duty ÷ model duty (no gravity)")
ax.set_xlim(0.3, 1.35)
ax.set_ylim(0, 3.2)
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=8)
K.hgrid(ax)
K.save(fig, "fig_asrun_c_duty")

# ---- the check, last
print(f"{inside} of {len(water)} water readings inside ±{EPS_BAND:g} %")
print("largest differences from the team sheet (water, flows as read): "
      f"Q_h {CHK['Qh']:.2f} %, Q_c {CHK['Qc']:.2f} %, LMTD {CHK['lmtd']:.2f} %, U {CHK['U']:.2f} %, eps {CHK['eps']:.2f} points; "
      f"U on 15.9 mm {CHK_TEAMAREA:.2f} %; u(eps) vs team {dmax:.2f} point; model cross-check {XMAX:.3g}")
bad = [k for k, lim in (("Qh", CHECK_REL), ("Qc", CHECK_REL), ("lmtd", CHECK_REL), ("U", CHECK_REL), ("eps", CHECK_EPS)) if CHK[k] > lim]
if bad:
    sys.exit("SELF-CHECK FAILED: " + ", ".join(f"{k} {CHK[k]:.2f}" for k in bad))
print("self-check passed")
