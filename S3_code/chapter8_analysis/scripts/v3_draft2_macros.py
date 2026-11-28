#!/usr/bin/env python3
"""Draft 2 of Chapter 8 (25 November 2026): the numbers of the new Section 8.9.

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/v3_draft2_macros.py

Writes chapter/num/s8_14.tex (prefix dz), chapter/ledger/s8_14.csv, and appends to analysis/NUMBER_LEDGER_V3.md.

1. What a mixed annulus does to the predicted duty, from the model's own coefficients:
   - the model's thermal resistances at each flow (analysis/generated/a03_resistance.csv, rig set): tube side
     1/(h_i A_i), copper wall, annulus 1/(h_o A_o), from each run's mean temperatures;
   - the basis of the mixed-annulus estimate of the prediction file (Table P-3): an annulus coefficient h_mixed
     on the outer surface of the copper, from forced and natural convection combined (Churchill and Chu, n = 3),
     ANALYSIS/CFD_V2_STUDY/C_physics_rig/derived/C3_conjugate_1d_buoyant_annulus.csv;
   - the stream capacity rates of each model run, C_c = Q/dT_c and C_h = (Q + Q_loss)/dT_h (a09_water.csv);
   - counter-flow effectiveness, eps = (1 - e)/(1 - C_r e), e = exp(-NTU (1 - C_r)), NTU = UA/C_min.
   For a small change in the tube-side coefficient h_i, the overall conductance UA changes by the tube side's
   share s of the resistance, and the duty by s times S = d ln eps / d ln NTU. Three cases: the annulus as
   modeled (no gravity), the annulus mixed (h_mixed), and the limit of an annulus with no resistance.
   Assumption: the tube side behaves as modeled in all three.
2. Measured numbers quoted from Chapter 9, read from its analysis package
   (REPORT/CHAPTERS/CH09_EXPERIMENTAL_RESULTS/analysis/asrun/asrun_numbers.json).
"""
import csv
import json
import os
import re

import numpy as np
import pandas as pd

ROOT = os.getcwd()
CH = os.path.join(ROOT, "REPORT", "CHAPTERS", "CH08_CFD_RESULTS")
G = os.path.join(CH, "analysis", "generated")
C3P = os.path.join(ROOT, "ANALYSIS", "CFD_V2_STUDY", "C_physics_rig", "derived", "C3_conjugate_1d_buoyant_annulus.csv")
JS = os.path.join(ROOT, "REPORT", "CHAPTERS", "CH09_EXPERIMENTAL_RESULTS", "analysis", "asrun", "asrun_numbers.json")
assert os.path.exists(C3P) and os.path.exists(JS), "run from the project root"

items = []


def put(name, value, source):
    assert re.fullmatch(r"dz[A-Za-z]+", name), name
    assert name not in [i[0] for i in items], name
    items.append((name, value, source))


FL = dict(zip((400, 800, 1200, 1600, 2000), "ABCDE"))
R = pd.read_csv(os.path.join(G, "a03_resistance.csv"))
R = R[R.set == "rig"].set_index("Re")
W = pd.read_csv(os.path.join(G, "a09_water.csv")).set_index("Re")
C3 = pd.read_csv(C3P).set_index("Re")
A_O = np.pi * 0.016 * 1.8


def eff(ntu, cr):
    e = np.exp(-ntu * (1 - cr))
    return (1 - e) / (1 - cr * e)


def slope(ntu, cr, d=1e-5):
    return (np.log(eff(ntu * (1 + d), cr)) - np.log(eff(ntu * (1 - d), cr))) / (np.log(1 + d) - np.log(1 - d))


rows = []
for re_, L in FL.items():
    r, w = R.loc[re_], W.loc[re_]
    cc, ch = w.Q_W / w.dT_c, (w.Q_W + w.Q_loss_W) / w.dT_h
    cmin, cr = min(cc, ch), min(cc, ch) / max(cc, ch)
    hmix = C3.loc[re_].h_mixed
    assert abs(C3.loc[re_].Q_ratio_scen - w.est_Q_ratio) < 1e-9          # the estimate of Table P-3
    out = dict(Re=re_, cc=cc, ch=ch, cr=cr, hmix=hmix, ho=r.h_o, Rt=r.R_tube_K_per_W, Rw=r.R_wall, Ra=r.R_annulus,
               Rm=1 / (hmix * A_O))
    for tag, rann in (("mod", r.R_annulus), ("mix", 1 / (hmix * A_O)), ("lim", 0.0)):
        rtot = r.R_tube_K_per_W + r.R_wall + rann
        s = r.R_tube_K_per_W / rtot
        ntu = 1 / rtot / cmin
        out[tag] = dict(s=s, ntu=ntu, S=slope(ntu, cr), f=s * slope(ntu, cr))
    assert abs(100 * out["mod"]["s"] - r.share_tube_pct) < 1e-9
    rows.append(out)
    put(f"dzEst{L}", f"{w.est_Q_ratio:.2f}", f"a09_water.csv, Re {re_}, est_Q_ratio (prediction file, Table P-3)")
    put(f"dzEstRise{L}", f"{w.est_dT_c:.1f}", f"a09_water.csv, Re {re_}, est_dT_c (prediction file, Table P-3)")
    put(f"dzHmix{L}", f"{hmix:.0f}", f"C3_conjugate_1d_buoyant_annulus.csv, Re {re_}, h_mixed, W/m2K on the outer surface")
    put(f"dzHo{L}", f"{r.h_o:.0f}", f"a03_resistance.csv, rig, Re {re_}, h_o, W/m2K")
    put(f"dzSmix{L}", f"{100 * out['mix']['s']:.1f}", "tube side's share of the resistance, annulus mixed, %")
    put(f"dzFmod{L}", f"{out['mod']['f']:.2f}", "fraction of a change in h reaching the duty, annulus as modeled")
    put(f"dzFmix{L}", f"{out['mix']['f']:.2f}", "fraction of a change in h reaching the duty, annulus mixed")
    put(f"dzFlim{L}", f"{out['lim']['f']:.2f}", "fraction of a change in h reaching the duty, annulus with no resistance")
    put(f"dzSlim{L}", f"{100 * out['lim']['s']:.1f}", "tube side's share, annulus with no resistance (tube and wall only), %")

T = pd.DataFrame([dict(Re=o["Re"], smod=o["mod"]["s"], smix=o["mix"]["s"], fmod=o["mod"]["f"], fmix=o["mix"]["f"],
                       flim=o["lim"]["f"]) for o in rows])
T.to_csv(os.path.join(G, "v3_mixed_annulus.csv"), index=False)
for col, nm, k, nd in (("smix", "Smix", 100, 0), ("fmod", "Fmod", 1, 2), ("fmix", "Fmix", 1, 2), ("flim", "Flim", 1, 2)):
    put(f"dz{nm}Lo", f"{k * T[col].min():.{nd}f}", f"v3_mixed_annulus.csv, smallest {col} over five flows")
    put(f"dz{nm}Hi", f"{k * T[col].max():.{nd}f}", f"v3_mixed_annulus.csv, largest {col} over five flows")
put("dzHmixLo", f"{T.shape[0] and min(o['hmix'] for o in rows):.0f}", "smallest h_mixed")
put("dzHmixHi", f"{max(o['hmix'] for o in rows):.0f}", "largest h_mixed")
put("dzHoLo", f"{min(o['ho'] for o in rows):.0f}", "smallest h_o, model")
put("dzHoHi", f"{max(o['ho'] for o in rows):.0f}", "largest h_o, model")

# worked calculation at the Re-800 flow; inputs printed rounded, steps repeat on a calculator
o = [x for x in rows if x["Re"] == 800][0]
rt, rw, ra, rm = o["Rt"], o["Rw"], o["Ra"], o["Rm"]
put("dzCRt", f"{1e3 * rt:.2f}", "a03_resistance.csv, rig, Re 800, R_tube, in mK/W")
put("dzCRw", f"{1e3 * rw:.3f}", "a03_resistance.csv, rig, Re 800, R_wall, in mK/W")
put("dzCRa", f"{1e3 * ra:.2f}", "a03_resistance.csv, rig, Re 800, R_annulus, in mK/W")
put("dzCAo", f"{A_O:.5f}", "pi x 0.016 x 1.8, m2")
put("dzCHmix", f"{o['hmix']:.0f}", "h_mixed at Re 800")
put("dzCRm", f"{1e3 * rm:.2f}", "1/(h_mixed A_o) at Re 800, mK/W")
put("dzCSmod", f"{100 * o['mod']['s']:.1f}", "share, annulus as modeled, Re 800, %")
put("dzCSmix", f"{100 * o['mix']['s']:.1f}", "share, annulus mixed, Re 800, %")
put("dzCCc", f"{o['cc']:.1f}", "a09_water.csv, Re 800: Q/dT_c, W/K")
put("dzCCh", f"{o['ch']:.1f}", "a09_water.csv, Re 800: (Q + Q_loss)/dT_h, W/K")
put("dzCCr", f"{o['cr']:.3f}", "C_min/C_max at Re 800")
put("dzCUAmix", f"{1 / (rt + rw + rm):.1f}", "1/(R_tube + R_wall + R_mixed) at Re 800, W/K")
put("dzCUAmod", f"{1 / (rt + rw + ra):.1f}", "1/(R_tube + R_wall + R_annulus) at Re 800, W/K")
put("dzCNTUmod", f"{o['mod']['ntu']:.3f}", "NTU, annulus as modeled, Re 800")
put("dzCNTUmix", f"{o['mix']['ntu']:.3f}", "NTU, annulus mixed, Re 800")
put("dzCSmodS", f"{o['mod']['S']:.3f}", "d ln eps / d ln NTU, annulus as modeled, Re 800")
put("dzCSmixS", f"{o['mix']['S']:.3f}", "d ln eps / d ln NTU, annulus mixed, Re 800")
put("dzCFmod", f"{o['mod']['f']:.2f}", "fraction to the duty, annulus as modeled, Re 800")
put("dzCFmix", f"{o['mix']['f']:.2f}", "fraction to the duty, annulus mixed, Re 800")
# repeat the printed arithmetic on the rounded inputs
s_mix = float(items[[i[0] for i in items].index("dzCRt")][1]) / (float(items[[i[0] for i in items].index("dzCRt")][1])
                                                                + float(items[[i[0] for i in items].index("dzCRw")][1])
                                                                + float(items[[i[0] for i in items].index("dzCRm")][1]))
assert abs(100 * s_mix - 100 * o["mix"]["s"]) < 0.06, (s_mix, o["mix"]["s"])
assert abs(o["mix"]["s"] * round(o["mix"]["S"], 3) - o["mix"]["f"]) < 0.005

# ---------------------------------------------------------------- measured, from Chapter 9's package
J = json.load(open(JS, encoding="utf-8"))


def js(path):
    return J[path]["string"]                        # the package keys are flat, "section.name"


SRCJ = "CH09 asrun_numbers.json, "
for nm, p in (("MeasN", "water.n"), ("MeasIn", "water.inside10"), ("MeasEpsLo", "water.eps_min"),
              ("MeasEpsHi", "water.eps_max"), ("MeasDutyLo", "cmp.duty_over_nogravity_min"),
              ("MeasDutyHi", "cmp.duty_over_nogravity_max"), ("MeasEstLo", "cmp.estimate_ratio_min"),
              ("MeasEstHi", "cmp.estimate_ratio_max"), ("MeasUlo", "flow0p466.U_mean"), ("MeasUhi", "flow1p2.U_mean"),
              ("MeasULimLo", "cmp1.U_over_limit"), ("MeasULimHi", "cmp0p715.U_over_limit"),
              ("MeasUncLo", "unc.U_pct_main_water_min"), ("MeasUncHi", "unc.U_pct_main_water_max"),
              ("MeasFlowPct", "worked.flow_reading_pct_1p2"), ("MeasFlowPctLow", "worked.flow_reading_pct_0p466"),
              ("MeasHotPct", "flow1p2.flowerr_hot_pct")):
    v = js(p)
    put(f"dz{nm}", v.replace("-", r"\ensuremath{-}") if v.startswith("-") else v, SRCJ + p)
assert js("cmp1.U_over_limit") == "0.87" and js("cmp0p715.U_over_limit") == "1.00"

MAT = os.path.join(CH, "task0", "WINDOWS_CFD_PACKAGE_V5", "campaign", "campaign_matrix.csv")
put("dzVfiveN", str(len(pd.read_csv(MAT))), "task0/WINDOWS_CFD_PACKAGE_V5/campaign/campaign_matrix.csv, number of cases (not solved as of 27 Nov 2026)")

with open(os.path.join(CH, "chapter", "num", "s8_14.tex"), "w", encoding="utf-8") as f:
    f.write("% generated by analysis/scripts/v3_draft2_macros.py (Draft 2, 25 Nov 2026); do not edit. Sources: ledger/s8_14.csv\n")
    for m, v, _ in items:
        f.write("\\newcommand{\\%s}{%s}\n" % (m, v))
with open(os.path.join(CH, "chapter", "ledger", "s8_14.csv"), "w", newline="", encoding="utf-8") as f:
    w_ = csv.writer(f)
    w_.writerow(["macro", "value", "source"])
    w_.writerows(items)
led = os.path.join(CH, "analysis", "NUMBER_LEDGER_V3.md")
txt = open(led, encoding="utf-8").read().split("\n## Draft 2")[0]
txt += "\n## Draft 2 (25 November 2026): `chapter/num/s8_14.tex`, written by `analysis/scripts/v3_draft2_macros.py`\n\n| Macro | Value | Source |\n|---|---|---|\n"
txt += "".join(f"| {m} | {v} | {s.replace('|', '/')} |\n" for m, v, s in items)
open(led, "w", encoding="utf-8").write(txt)
print(len(items), "macros")
for m, v, _ in items:
    print(" ", m, "=", v)
