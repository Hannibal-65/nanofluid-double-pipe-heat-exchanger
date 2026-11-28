#!/usr/bin/env python3
"""A05: uncertainty on absolute h and Nu and on the ratio h_nf/h_w, recomputed term by term.

Run from the project root:
    python3 REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/scripts/a05_uncertainty.py

Reads (read-only):
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_water.csv     predicted water and the self-mixing estimate
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_sensors.csv   predicted shifts against water
    REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/a09_band_avg.csv  Chapter 8's band, to reproduce it first
Typed inputs, each with its source:
    t = 2, n = 3 blocks, s = 0.05 and 0.15 K: PREDICTIONS_FOR_THE_RIG.md Table P-6
    k term 1.00 / 0.89 / 0.83 / 0.80 / 0.78 %: ANALYSIS/02_UNCERTAINTY_ON_THE_RATIO.md section 5.4
    thermocouple +/-0.2 K, flow 1 % per fluid: ANALYSIS/02 section 3
    h_air 11.03 W/m2K: Semester 1 section 3.5.1 (FINAL_REPORT_SEM1.txt line 2218)
Writes:
    REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/generated/a05_report.txt, a05_terms.csv, a05_band.csv
"""
import math
import os

import numpy as np
import pandas as pd

G8 = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
OUT = "REPORT/CHAPTERS/CH04_METHODOLOGY/analysis/generated"
os.makedirs(OUT, exist_ok=True)
lines = []


def say(s=""):
    print(s)
    lines.append(s)


W = pd.read_csv(f"{G8}/a09_water.csv")
S = pd.read_csv(f"{G8}/a09_sensors.csv")
AV = pd.read_csv(f"{G8}/a09_band_avg.csv")
RE = W.Re.values
T3 = 22.0
SC = {
    "no-gravity": (W.dT_c.values, W.dT_wall_bulk_tc.values),
    "self-mixing": (W.est_dT_c.values, W.est_T_od_C.values - (T3 + 0.5 * W.est_dT_c.values)),
}
KT = np.array([1.00, 0.89, 0.83, 0.80, 0.78])
OLD_BIAS = np.array([0.26, 0.53, 0.80, 1.09, 1.41])
OLD_DTC = np.array([8.29, 4.45, 3.08, 2.37, 1.93])
T95, N = 2.0, 3
V = W.cold_L_min.values
h = W.h_tc.values


def slope():
    """local slope of ln h on ln V at each of the five flows, from water's own curve"""
    x, y = np.log(V), np.log(h)
    return np.gradient(y, x)


n = slope()


def rand(s, dtc, dtw, sigW=None, nblocks=N):
    """random term per flow, per cent. sigW is the block-mean scatter of TC-W alone; None means the same as the others."""
    sig2 = s ** 2 / 2  # s is on a difference of two channels
    wvar = (sig2 if sigW is None else sigW ** 2) + sig2 / 2
    return 100 * T95 * math.sqrt(2 / nblocks) * np.sqrt(s ** 2 / dtc ** 2 + wvar / dtw ** 2)


def mean5(ind, com=0.0):
    """the mean of five flows: independent terms fall by sqrt 5, common terms do not"""
    return float(np.sqrt((np.sqrt((ind ** 2).sum()) / 5) ** 2 + np.mean(com) ** 2))


# ---------------------------------------------------------------- step 1: reproduce Chapter 8's band
say("1. Reproducing Table P-6 with Chapter 8's own terms")
rows = []
for sc, (dtc, dtw) in SC.items():
    for s in (0.05, 0.15):
        r = rand(s, dtc, dtw)
        ind = np.sqrt(r ** 2 + 1.45 ** 2)
        bias = OLD_BIAS * OLD_DTC / dtc
        um = mean5(ind, bias)
        uk = mean5(ind, np.sqrt(bias ** 2 + KT ** 2))
        ref = AV[(AV.scenario.str.startswith(sc[:4])) & (AV.s_K == s)].iloc[0]
        say(f"   {sc:12s} s={s:.2f}: measurement {um:.2f} (file {ref.U_h_avg:.2f}); with k term {uk:.2f} (file {ref.U_Nu_avg:.2f})")

# ---------------------------------------------------------------- step 2: the terms re-derived
say("\n2. Terms re-derived at equal measured volumetric flow, on the current flows")
say(f"   local slope n at the five flows: {np.round(n,3)}")
e = 1.0  # per cent, reading of one flow, one fluid
flow_new = (1 - n) * math.sqrt(2) * e
say(f"   flow, reading error of 1 % per fluid, after D-279 and the physics: (1-n) sqrt2 e = {np.round(flow_new,2)} %  (Chapter 8: 1.45 %)")
say(f"   flow, if each sample is weighed so that e = 0.4 %: {np.round((1-n)*math.sqrt(2)*0.4,2)} %")
gap = [100 * (1.02 ** x - 1) for x in n]
say(f"   flow gap of 2 % left uncorrected moves h by: {np.round(gap,2)} %")

# bias residual from the predicted shifts, largest over the 0.3 and 0.6 % fluids that were solved
rig = S[(S.mdot_ratio < 1.02)]
b_dtc, b_dtw = math.sqrt(2) * 0.2, math.sqrt(1.5) * 0.2
bias_new = {}
for sc, (dtc, dtw) in SC.items():
    res = []
    for i, re_ in enumerate(RE):
        g = rig[rig.water_Re == re_]
        if len(g) == 0:
            res.append(np.nan)
            continue
        dc = g.dT_out_mK.abs().max() / 1000
        dw = (g.dT_od_090_mK - 0.5 * g.dT_out_mK).abs().max() / 1000
        res.append(100 * math.hypot(b_dtc * dc / dtc[i] ** 2, b_dtw * dw / dtw[i] ** 2))
    bias_new[sc] = np.array(res)
    say(f"   bias left after cancellation, {sc}: {np.round(bias_new[sc],3)} % (nan = no solved row at that flow)")
say(f"   (Chapter 8 scaled from the fixed-Re budget: 0.2 to 0.9 %)")
BIAS = 0.15  # bound carried on all flows, per cent, above the largest computed value

# property term
RHO_C_W = 999.64 * 4181
for name, phi, rp, cp in (("TiO2 0.6 %", 0.006, 4250, 686), ("palm ash 0.6 %", 0.006, 2200, 795)):
    r_ = rp * cp / RHO_C_W
    t = 100 * phi * r_ * math.hypot(0.15, 0.04)
    t2 = 100 * 0.05 * phi * abs(1 - r_)
    say(f"   (rho cp) ratio, {name}: r = {r_:.3f}; ratio {1+phi*(r_-1):.4f}; c_p,p +/-15 %, rho_p +/-4 %: {t:.3f} %; phi +/-5 %: {t2:.3f} %")
PROP = 0.07

# inlet temperature
k_slope = 0.0017 / 0.607
for i_n in (n[0], n[-1]):
    say(f"   h against T_b at fixed flow: (1-n) dlnk/dT = {100*(1-i_n)*k_slope:.2f} %/K")
TEMP = 100 * (1 - n.mean()) * k_slope * 0.5
say(f"   inlet temperatures within 0.5 K between water and nanofluid sessions: {TEMP:.2f} %")

# TC-W read by hand
say("\n3. TC-W read three times per block on its own meter")
for sc, (dtc, dtw) in SC.items():
    for s in (0.05, 0.15):
        base = mean5(np.sqrt(rand(s, dtc, dtw) ** 2 + flow_new ** 2), np.full(5, math.sqrt(BIAS ** 2 + PROP ** 2 + TEMP ** 2)))
        out = []
        for inst, reads in ((0.1, 3), (0.15, 3), (0.1, 6), (0.15, 6)):
            # block-level scatter shared with the other channels, plus the noise of a few hand readings
            sigW = math.sqrt(s ** 2 / 2 + inst ** 2 / reads)
            out.append(f"{inst}K/{reads}: {mean5(np.sqrt(rand(s,dtc,dtw,sigW)**2+flow_new**2), np.full(5, math.sqrt(BIAS**2+PROP**2+TEMP**2))):.2f}")
        say(f"   {sc:12s} s={s:.2f}: equal scatter {base:.2f} %; {'; '.join(out)}")

# drift
say("\n4. Session drift: an offset in K, common to the five flows")
for sc, (dtc, dtw) in SC.items():
    mc, mw = np.mean(1 / dtc), np.mean(1 / dtw)
    g = math.sqrt(mc ** 2 + 0.75 * mw ** 2)
    say(f"   {sc:12s}: mean 1/dT_c {mc:.4f}, mean 1/dT_w {mw:.4f}; 1 K of offset on dT_c (with its wall share) = {100*g:.1f} % on the mean of five")
    for s in (0.05, 0.15):
        lim = T95 * s * math.sqrt(1 / 3 + 1 / 10)
        say(f"      s={s:.2f}: bracket detects {lim*1000:.0f} mK at 95 %; that many mK on the mean of five = {100*g*lim:.2f} %")
dtc0, dtw0 = SC["no-gravity"]
br = int(np.where(RE == 1200)[0][0])
sl = np.gradient(np.log(dtc0), np.log(V))
for e_ in (1.0, 0.4):
    fl = abs(sl[br]) * e_ / 100 * dtc0[br] * math.sqrt(2)
    say(f"   bracket limit with flow reading e = {e_} %, slope {sl[br]:.2f}: flow part {1000*fl:.0f} mK; limit {[round(1000*math.hypot(fl, T95*s_*math.sqrt(1/3+1/10))) for s_ in (0.05, 0.15)]} mK")
say("   a multiplicative factor against an additive offset, for 0.10 K of offset found at the bracket:")
f = 0.10 / dtc0[br]
say(f"      factor {1+f:.4f}; at the five flows it removes {np.round(f*dtc0*1000,0)} mK, where the offset is 100 mK")

# ---------------------------------------------------------------- step 5: the band
say("\n5. The band on the mean of five flows, per cent")
rows = []
for sc, (dtc, dtw) in SC.items():
    mc, mw = np.mean(1 / dtc), np.mean(1 / dtw)
    g = math.sqrt(mc ** 2 + 0.75 * mw ** 2)
    for s in (0.05, 0.15):
        r = rand(s, dtc, dtw)
        ind = np.sqrt(r ** 2 + flow_new ** 2)
        com0 = math.sqrt(BIAS ** 2 + PROP ** 2 + TEMP ** 2)
        for sd_mK in (0, 10, 20, 30, 50):
            drift = 100 * g * T95 * sd_mK / 1000
            um = mean5(ind, np.full(5, math.hypot(com0, drift)))
            uk = mean5(ind, np.sqrt(com0 ** 2 + drift ** 2 + KT ** 2))
            rows.append(dict(annulus=sc, s_K=s, drift_mK=sd_mK, per_flow_min=float(np.sqrt(ind**2).min()),
                             per_flow_max=float(ind.max()), measurement=um, with_k=uk, drift_term=drift))
B = pd.DataFrame(rows)
B.to_csv(f"{OUT}/a05_band.csv", index=False)
say(B.to_string(index=False, float_format=lambda x: f"{x:.2f}"))

# terms per flow for the budget figure
T = []
for sc, (dtc, dtw) in SC.items():
    for s in (0.05, 0.15):
        r = rand(s, dtc, dtw)
        for i, re_ in enumerate(RE):
            T.append(dict(annulus=sc, s_K=s, flow=re_, dT_c=dtc[i], dT_w=dtw[i], random=r[i], flow_term=flow_new[i],
                          bias=BIAS, prop=PROP, temp=TEMP, k=KT[i]))
pd.DataFrame(T).to_csv(f"{OUT}/a05_terms.csv", index=False)

say("\n   per flow, all terms and the conductivity term, drift 20 mK (95 %: 40 mK), per cent")
for sc, (dtc, dtw) in SC.items():
    for s in (0.05, 0.15):
        r = rand(s, dtc, dtw)
        com0 = math.sqrt(BIAS ** 2 + PROP ** 2 + TEMP ** 2)
        dr = 100 * T95 * 0.020 * np.sqrt(1 / dtc ** 2 + 0.75 / dtw ** 2)
        tot = np.sqrt(r ** 2 + flow_new ** 2 + com0 ** 2 + dr ** 2 + KT ** 2)
        say(f"   {sc:12s} s={s:.2f}: {np.round(tot,2)}")

# ---------------------------------------------------------------- step 6: absolute h and Nu
say("\n6. Absolute h and Nu, 95 %, one flow, three blocks")
for sc, (dtc, dtw) in SC.items():
    for s in (0.05, 0.15):
        out = []
        for i in range(5):
            bc = 100 * b_dtc / dtc[i]
            bw = 100 * b_dtw / dtw[i]
            rn = 100 * T95 * s / math.sqrt(N) * math.sqrt(1 / dtc[i] ** 2 + 0.75 / dtw[i] ** 2)
            uh = math.sqrt(bc ** 2 + bw ** 2 + rn ** 2 + 1.0 ** 2 + 0.5 ** 2 + 0.5 ** 2 + 1.0 ** 2)
            un = math.hypot(uh, 1.0)
            unf = math.hypot(uh, math.hypot(1.0, 1.2))
            out.append((round(uh, 1), round(un, 1), round(unf, 1)))
        say(f"   {sc:12s} s={s:.2f}: (h, Nu water, Nu nanofluid) {out}")
for i in range(5):
    say(f"   flow {RE[i]}: bias on dT_c {100*b_dtc/dtc0[i]:.1f} %, on T_w-T_b {100*b_dtw/dtw0[i]:.1f} %")

# ---------------------------------------------------------------- step 7: the short stretch between end cap and probe
say("\n7. Probe tees about one finger (taken as 20 mm) from the end caps")
Hair, Dfit, Lfit = 11.03, 0.020, 0.020
UA = Hair * math.pi * Dfit * Lfit
Cc = W.cold_g_s.values / 1000 * 4180
Ch = 1.83 * 68.9
say(f"   bare UA = {UA:.4f} W/K")
for i in (0, 4):
    dT = W.T_out_C.values[i] - 25
    say(f"   cold outlet, flow {RE[i]}: {UA*dT:.3f} W, {1000*UA*dT/Cc[i]:.1f} mK bare")
say(f"   hot inlet: {UA*30:.3f} W, {1000*UA*30/Ch:.1f} mK bare")

# ---------------------------------------------------------------- step 8: reading a timed sample
say("\n8. Reading a 60 s timed sample, 95 %")
for vol in (219, 466, 715, 965):
    v1 = 100 * 5 / vol
    t = 100 * 0.2 / 60
    say(f"   {vol} mL: 1 L cylinder, 10 mL marks: {math.hypot(v1,t):.2f} %; 250 mL or matched cylinder, half a mark 1 mL: {math.hypot(100*1/vol,t):.2f} %; weighed: {t:.2f} %")

with open(f"{OUT}/a05_report.txt", "w") as f:
    f.write("\n".join(lines) + "\n")
