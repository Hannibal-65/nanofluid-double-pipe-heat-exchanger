#!/usr/bin/env python3
"""Version 3 of Chapter 8 (24 November 2026): the numbers that are new in Version 3.

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/v3_band_macros.py

Writes chapter/num/s8_13.tex (prefix vt), chapter/ledger/s8_13.csv and analysis/NUMBER_LEDGER_V3.md.

1. The two named bands (master's ruling of 23 November, D-418). Chapter 4 owns every band number (Section 4.10,
   Table 4.7). They are read here from the output of the recheck script that Chapter 4's table reproduces,
   REPORT/REVISION_V3/band_recheck/band_at_2pct_output.txt, and rounded as Chapter 4 prints them. No band
   number is computed in Chapter 8.
2. The predicted change as a share of each band, from the chapter's own predicted changes (num/s8_09.tex,
   num/s8_12.tex) and the printed (one-decimal) band ends, so that a reader repeats each share on a calculator.
3. The slope b of water's h against mass flow at each of the five flows (the exponents table of Section 8.8.2),
   as a10_comparison.py computes it (monotone cubic through water's five runs).
4. The settling fall of the ash at the measured particle density (1886 kg/m3), with the inputs of fig8_lit.py.
"""
import csv
import os
import re

import numpy as np
import pandas as pd
from scipy.interpolate import PchipInterpolator

ROOT = os.getcwd()
CH = os.path.join(ROOT, "REPORT", "CHAPTERS", "CH08_CFD_RESULTS")
BR = os.path.join(ROOT, "REPORT", "REVISION_V3", "band_recheck", "band_at_2pct_output.txt")
G = os.path.join(CH, "analysis", "generated")
assert os.path.exists(BR), "run from the project root"

items = []          # (macro, value, source)


def put(name, value, source):
    assert re.fullmatch(r"vt[A-Za-z]+", name), name
    assert name not in [i[0] for i in items], name
    items.append((name, value, source))


def macros(f):
    d = {}
    for ln in open(os.path.join(CH, "chapter", "num", f), encoding="utf-8"):
        mo = re.match(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}\s*$", ln)
        if mo:
            d[mo.group(1)] = mo.group(2)
    return d


def num(s):
    return float(s.replace(r"\ensuremath{-}", "-"))


def one(x):
    return f"{x:.1f}"


# ---------------------------------------------------------------- 1. the bands, from Chapter 4's source
txt = open(BR, encoding="utf-8").read()
sec43 = txt.split("### 4.3 Range to quote")[1].split("###")[0]
rows = {}
for ln in sec43.splitlines():
    mo = re.match(r"\| (TiO2 2 %|palm ash 2 %|hybrid 1\+1 %) \| (.+?) \((.+?)\) \| (.+?) \((.+?)\) \| (.+?) \((.+?)\) \| (.+?) \((.+?)\) \|", ln)
    if mo:
        g = mo.groups()
        rows[g[0]] = dict(alone_old=g[1], alone_new=g[3], comp_old=g[5], comp_new=g[7],
                          comp_new_raw=[float(x) for x in g[8].split(",")])
assert len(rows) == 3, rows
SRC = "REVISION_V3/band_recheck/band_at_2pct_output.txt, Section 4.3 (Chapter 4, Section 4.10, Table 4.7)"
first = {r["alone_new"] for r in rows.values()} | {r["alone_old"] for r in rows.values()}
assert first == {"0.8 to 2.8 %"}, first                         # the same for every fluid and at both loadings
put("vtFirstLo", "0.8", SRC + ": measured ratio alone, every fluid, 2 % and 0.6 %")
put("vtFirstHi", "2.8", SRC + ": measured ratio alone, every fluid, 2 % and 0.6 %")
plan = {r["comp_old"] for r in rows.values()}
assert plan == {"1.2 to 2.9 %"}, plan
put("vtPlanLo", "1.2", SRC + ": compared with a prediction at 0.6 % (the loading the campaign was planned on)")
put("vtPlanHi", "2.9", SRC + ": compared with a prediction at 0.6 %")
for key, tag in (("TiO2 2 %", "Ti"), ("palm ash 2 %", "Ash"), ("hybrid 1+1 %", "Hyb")):
    lo, hi = rows[key]["comp_new"].replace(" %", "").split(" to ")
    put(f"vtComp{tag}Lo", lo, SRC + f": compared with a prediction, {key}")
    put(f"vtComp{tag}Hi", hi, SRC + f": compared with a prediction, {key}")
assert [i[1] for i in items[-6:]] == ["1.9", "3.3", "2.5", "3.6", "1.1", "2.9"]   # the values of D-418

mo = re.search(r"### 4.3 Range to quote .*?sigma_d = (\d+) mK", txt)
put("vtDrift", mo.group(1), SRC + ": the drift between sessions the bands hold for, mK")
sec51 = txt.split("### 5.1 Chapter 4's basis, old loading")[1].split("###")[0]
mo = re.search(r"smallest ([\d.]+), largest ([\d.]+)", sec51)
put("vtSingleSixLo", one(float(mo.group(1))), SRC.replace("Section 4.3", "Section 5.1") + ": one flow, 0.6 %, smallest")
put("vtSingleSixHi", one(float(mo.group(2))), SRC.replace("Section 4.3", "Section 5.1") + ": one flow, 0.6 %, largest")
sec53 = txt.split("### 5.3 At 2 %, Chapter 4's basis, per flow")[1].split("##")[0]
vals = [(float(a_), float(b_)) for a_, b_ in re.findall(r"\| (?:TiO2 2 %|palm ash 2 %|hybrid 1\+1 %) \| ([\d.]+) \| ([\d.]+) \|", sec53)]
assert len(vals) == 3
put("vtSingleLo", f"{min(v[0] for v in vals):.2f}", SRC.replace("Section 4.3", "Section 5.3") + ": one flow, smallest over the three fluids at 2 %")
put("vtSingleHi", f"{max(v[1] for v in vals):.2f}", SRC.replace("Section 4.3", "Section 5.3") + ": one flow, largest over the three fluids at 2 %")
# per-flow band at 0.6 % on Chapter 4's basis, for Figure 8.10a (the narrowest and the widest case)
PERFLOW = {}
for ln in sec51.splitlines():
    mo = re.match(r"\s+(self-mixing|no-gravity)\s+s=(0\.\d+): \[(.+)\]", ln)
    if mo:
        PERFLOW[(mo.group(1), float(mo.group(2)))] = [float(x) for x in mo.group(3).split(",")]
assert len(PERFLOW) == 4
pd.DataFrame([dict(scenario=k[0], s_K=k[1], Re=re_, U=v[i]) for k, v in PERFLOW.items()
              for i, re_ in enumerate((400, 800, 1200, 1600, 2000))]).to_csv(
    os.path.join(G, "v3_band_per_flow_ch4.csv"), index=False)
sec42 = txt.split("### 4.2 The three rows of Table 4.8")[1].split("###")[0]
r42 = re.findall(r"\| (TiO2 2 %|palm ash 2 %|hybrid 1\+1 %) \| (Mixed by natural convection|Model without gravity) \| (0\.\d+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", sec42)
pd.DataFrame([dict(fluid=a, annulus=b, s_K=float(c), alone_old=float(d), alone_new=float(e), comp_old=float(f),
                   comp_new=float(g)) for a, b, c, d, e, f, g in r42]).to_csv(
    os.path.join(G, "v3_band_rows_ch4.csv"), index=False)

# ---------------------------------------------------------------- 2. shares of the bands
# Shares use the band ends of Chapter 4's Table 4.7 to two decimals (the unrounded bands of Chapter 4's own
# v3_numbers.py, Section 10, give the same printed shares; coordinator's correction of 24 November).
rg, nv = macros("s8_09.tex"), macros("s8_12.tex")
R42 = pd.read_csv(os.path.join(G, "v3_band_rows_ch4.csv"))


def ends(fluid, col):
    d = R42[R42.fluid == fluid][col]
    return float(d.min()), float(d.max())


F6 = ends("TiO2 2 %", "alone_old")          # 0.80 to 2.81, the planned column (same for every fluid)
P6 = ends("TiO2 2 %", "comp_old")           # 1.17 to 2.94
FT, CT = ends("TiO2 2 %", "alone_new"), ends("TiO2 2 %", "comp_new")
FA, CA = ends("palm ash 2 %", "alone_new"), ends("palm ash 2 %", "comp_new")
FH, CH_ = ends("hybrid 1+1 %", "alone_new"), ends("hybrid 1+1 %", "comp_new")
assert (FT, CT) == ((0.81, 2.84), (1.91, 3.32)) and P6 == (1.17, 2.94) and F6 == (0.80, 2.81)
CH4 = os.path.join(ROOT, "REPORT", "CHAPTERS", "CH04_METHODOLOGY", "analysis", "generated", "v3_numbers_output.txt")
c4 = open(CH4, encoding="utf-8").read().split("## 10.")[1]
mo = re.search(r"smallest resolvable ([\d.]+) to ([\d.]+); comparison ([\d.]+) to ([\d.]+)", c4)
UNR = [float(x) for x in mo.groups()]
for a_, b_ in zip(UNR, FT + CT):
    assert abs(a_ - b_) < 0.006


def f(x):
    return f"{x:.2f}" if x < 1 else f"{x:.1f}"


def share(dh, lo_hi):
    a = abs(dh)
    return f"{a / lo_hi[1]:.1f} to {a / lo_hi[0]:.1f}"


T47 = "Chapter 4, Table 4.7 (two decimals; band_at_2pct_output.txt Section 4.2)"
for nm, (lo_, hi_) in (("FirstSix", F6), ("PlanSix", P6), ("FirstTi", FT), ("CompTi", CT)):
    put(f"vtTab{nm}Lo", f"{lo_:.2f}", T47)
    put(f"vtTab{nm}Hi", f"{hi_:.2f}", T47)
TAB = [("TiSixA", "rgDhTiSixA", P6), ("TiSixB", "rgDhTiSixB", P6), ("HybA", "rgDhHybA", P6),
       ("HybB", "rgDhHybB", P6), ("AshSixA", "rgDhAshSixA", P6), ("AshSixB", "rgDhAshSixB", P6),
       ("TiOneD", "rgDhTiOneD", None), ("TiOneC", "rgDhTiOneC", None), ("TiTwoD", "rgDhTiTwoD", CT),
       ("TiTwoC", "rgDhTiTwoC", CT)]
for tag, m, comp in TAB:
    dh = num(rg[m])
    fb = FT if tag.startswith("TiTwo") else F6
    put(f"vtFs{tag}", share(dh, fb), f"|{m}| = {abs(dh)} over the first band {fb} %, Table 4.7")
    if comp is not None:
        put(f"vtCs{tag}", share(dh, comp), f"|{m}| over the comparison band {comp} %, Table 4.7")
for st, m in (("B", "nvTiBFm"), ("A", "nvTiAFm")):
    dh = num(nv[m])
    put(f"vtTi{st}FirstLo", f(dh / FT[1]), f"{m} / {FT[1]}")
    put(f"vtTi{st}FirstHi", f(dh / FT[0]), f"{m} / {FT[0]}")
    put(f"vtTi{st}CompLo", f(dh / CT[1]), f"{m} / {CT[1]}")
    put(f"vtTi{st}CompHi", f(dh / CT[0]), f"{m} / {CT[0]}")
    put(f"vtTi{st}Abs", f"{dh:.2f}", f"{m}, without sign")
got = {i[0]: i[1] for i in items}
assert [got[k] for k in ("vtTiBFirstLo", "vtTiBFirstHi", "vtTiBCompLo", "vtTiBCompHi")] == ["1.3", "4.5", "1.1", "1.9"]
assert [got[k] for k in ("vtTiAFirstLo", "vtTiAFirstHi", "vtTiACompLo", "vtTiACompHi")] == ["1.1", "4.0", "0.98", "1.7"]   # Chapter 4, Section 4.10
for tag, mA, mB, fb, cb in (("Ash", "nvAshAFm", "nvAshBFm", FA, CA), ("Hyb", "nvHybAFm", "nvHybBFm", FH, CH_)):
    for st, m in (("A", mA), ("B", mB)):
        dh = num(nv[m])
        put(f"vt{tag}{st}Comp", share(dh, cb), f"|{m}| over the comparison band of the fluid at 2 %, {cb} %, Table 4.7")
        put(f"vt{tag}{st}First", share(dh, fb), f"|{m}| over the first band {fb} %, Table 4.7")

# ---------------------------------------------------------------- 2b. per-set ranges of Table 8.6 (reader pass, 24 Nov:
# the two sets are never merged into one range). Taken from the printed cells (num/s8_07.tex).
pf = macros("s8_07.tex")
for st in ("A", "B"):
    cells = [(m, pf[m]) for fl in ("Ti", "Ash", "Hyb") for m in [f"pf{fl}{st}hF{x}" for x in "abcde"]]
    lo = min(cells, key=lambda c: num(c[1])); hi = max(cells, key=lambda c: num(c[1]))
    put(f"vtSet{st}hMin", lo[1], f"smallest of the fifteen h cells of Table 8.6 under set {st}: {lo[0]}")
    put(f"vtSet{st}hMax", hi[1], f"largest of the fifteen h cells of Table 8.6 under set {st}: {hi[0]}")
    ash = [(m, pf[m]) for m in [f"pfAsh{st}hF{x}" for x in "abcde"]]
    lo = min(ash, key=lambda c: num(c[1])); hi = max(ash, key=lambda c: num(c[1]))
    put(f"vtAsh{st}hMin", lo[1], f"palm ash 0.6 %, set {st}, smallest of the five h cells of Table 8.6: {lo[0]}")
    put(f"vtAsh{st}hMax", hi[1], f"palm ash 0.6 %, set {st}, largest of the five h cells of Table 8.6: {hi[0]}")

# ---------------------------------------------------------------- 2c. Table 8.11 "this model" cells by set (as fig8_lit.py, split by set)
def sgn(x, nd):
    v = f"{x:+.{nd}f}"
    return v.replace("-", r"\ensuremath{-}") if v.startswith("-") else v


D7 = pd.read_csv(os.path.join(G, "a07_duty.csv"))
B6 = pd.read_csv(os.path.join(G, "a06_bases.csv"))
for st in ("A", "B"):
    d = D7[D7.set == st]
    put(f"vtDuty{st}Lo", sgn(d.dQ.min(), 2), f"a07_duty.csv, three fluids at 0.6 %, set {st}, equal volumetric flow, min of dQ")
    put(f"vtDuty{st}Hi", sgn(d.dQ.max(), 2), f"a07_duty.csv, three fluids at 0.6 %, set {st}, equal volumetric flow, max of dQ")
    em = B6[(B6.basis == "equal mass flow") & (B6.solved == "yes") & (B6.set == st)]
    put(f"vtDutyM{st}Lo", sgn(em.dQ.min(), 2), f"a06_bases.csv, equal mass flow, solved, set {st}, min of dQ")
    put(f"vtDutyM{st}Hi", sgn(em.dQ.max(), 2), f"a06_bases.csv, equal mass flow, solved, set {st}, max of dQ")
    t6 = B6[(B6.fluid == "TiO2") & (B6.basis == "same Re") & (B6.solved == "yes") & (B6.set == st)]
    put(f"vtThird{st}Lo", sgn(t6.dh.min() / 3, 1), f"a06_bases.csv, TiO2, same Re, solved, set {st}, min of dh / 3")
    put(f"vtThird{st}Hi", sgn(t6.dh.max() / 3, 1), f"a06_bases.csv, TiO2, same Re, solved, set {st}, max of dh / 3")

# ---------------------------------------------------------------- 3. b at the five flows
wc = pd.read_csv(os.path.join(G, "a06_water_curve.csv")).set_index("Re")
ln_m, ln_h = np.log(wc.mdot.values), np.log(wc.h.values)
b_at = PchipInterpolator(ln_m, ln_h).derivative()(ln_m)
for k, L in enumerate("ABCDE"):
    put(f"vtB{L}", f"{b_at[k]:.4f}", f"a06_water_curve.csv: d ln h / d ln mdot of the monotone cubic through water's five flows, "
        f"at Re {wc.index[k]} (as a10_comparison.py line 49)")
li = macros("s8_10.tex")
assert f"{b_at[1]:.3f}" == li["liEb"], (b_at[1], li["liEb"])     # the b of Calculation 8.11

# ---------------------------------------------------------------- 4. settling at the measured density
G_, D_I, L_T, T_IN = 9.81, 0.014, 1.8, 295.15                       # as fig8_lit.py line 504
rho_w22 = -3e-3 * T_IN ** 2 + 1.505 * T_IN + 816.781
mu_w22 = 2.414e-5 * 10 ** (247.8 / (T_IN - 140.0))
RHO = float(nv["nvAshRho"])
PT = pd.read_csv(os.path.join(G, "a11_particles.csv")).set_index(["particle", "Re"])
t400 = PT.loc[("palm ash, 5 um", 400), "residence_s"]
t2000 = PT.loc[("palm ash, 5 um", 2000), "residence_s"]
assert f"{t400:.1f}" == li["liTres"]
for d_um, tag in ((5, "A"), (8, "B")):
    vs = (RHO - rho_w22) * G_ * (d_um * 1e-6) ** 2 / (18 * mu_w22)
    f400, f2000 = 1000 * vs * t400, 1000 * vs * t2000
    src = f"settling (rho_p - rho_w) g d^2 / (18 mu) at rho_p = nvAshRho {RHO:.0f} kg/m3, d = {d_um} um, water at 295.15 K (fig8_lit.py)"
    if tag == "A":
        put("vtVsMeas", f"{1e6 * vs:.1f}", src + ", um/s")
    put(f"vtFall{tag}lo", f"{f400:.1f}", src + f"; times the residence {t400:.1f} s at the Re-400 flow, mm")
    put(f"vtFall{tag}pct", f"{100 * f400 / (1000 * D_I):.0f}", "the fall above over the 14 mm bore, %")
    put(f"vtFall{tag}hiRe", f"{f2000:.2f}" if tag == "A" else f"{f2000:.1f}", src + f"; residence {t2000:.1f} s at the Re-2000 flow, mm")

# Draft 3 (27 Nov 2026): the ash was sieved at 75 um (team answer, ledger R53); its size distribution was not measured.
# A grain at the sieve size, by the same Stokes relation; its particle Reynolds number checks that Stokes holds.
D_SIEVE = 75e-6
vs75 = (RHO - rho_w22) * G_ * D_SIEVE ** 2 / (18 * mu_w22)
put("vtSieve", "75", "team answer of 27 Nov 2026 (ledger R53): the ash was sieved at 75 um")
put("vtVsSieve", f"{1e3 * vs75:.1f}", "Stokes settling of a 75 um grain at nvAshRho, water at 295.15 K, mm/s")
put("vtCrossSieve", f"{D_I / vs75:.0f}", "time for a 75 um grain to fall the 14 mm bore, s")
rep_p = rho_w22 * vs75 * D_SIEVE / mu_w22
assert rep_p < 1, rep_p
put("vtRepSieve", f"{rep_p:.2f}", "particle Reynolds number of the 75 um grain at its settling velocity (Stokes needs < 1)")

# ---------------------------------------------------------------- write
with open(os.path.join(CH, "chapter", "num", "s8_13.tex"), "w", encoding="utf-8") as f:
    f.write("% generated by analysis/scripts/v3_band_macros.py (Version 3, 24 Nov 2026); do not edit. Sources: ledger/s8_13.csv\n")
    for m, v, _ in items:
        f.write("\\newcommand{\\%s}{%s}\n" % (m, v.replace("-", r"\ensuremath{-}") if v.startswith("-") else v))
with open(os.path.join(CH, "chapter", "ledger", "s8_13.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["macro", "value", "source"])
    w.writerows(items)
with open(os.path.join(CH, "analysis", "NUMBER_LEDGER_V3.md"), "w", encoding="utf-8") as f:
    f.write("# Number ledger, Version 3 additions (Chapter 8)\n\n")
    f.write("**What this is:** every number that is new in Version 3 of Chapter 8, with its source. Written by "
            "`analysis/scripts/v3_band_macros.py`; the macros are `chapter/num/s8_13.tex`. Numbers restored from "
            "Version 1 come from macros that already existed (ledger `analysis/NUMBER_LEDGER.md`) and are listed "
            "at the end. **Date:** 24 November 2026.\n\n| Macro | Value | Source |\n|---|---|---|\n")
    for m, v, s in items:
        f.write(f"| {m} | {v} | {s.replace('|', '/')} |\n")
    f.write("\n## Restored from Version 1 (existing macros, no new number)\n\n"
            "| Where | Macros |\n|---|---|\n"
            "| Calculation of f Re (Section 8.2) | veFRe, veFrho, veFvel, veFdyn, veFpts, veFxLo, veFxHi, veFdpdx, caBoreM, veFReLong, veFf, veFReB |\n"
            "| Calculation of one wall cell (Section 8.2) | veCRe, veCcell, veCx, veCrLo, veCrHi, veCk, veCcp, veCaN..veCaP, veCTN..veCTW, veCdTn, veCdTe, veCdTw, veCrise, veCTS, veCTP, veCTfield, veCdiff, veCstepPct, veCstep |\n"
            "| Automatic checks (Section 8.2) | veGatesLo, veGatesHi |\n"
            "| Table 8.3, two columns | rgWTcA..E, rgWHtcA..E |\n"
            "| Properties following temperature (Section 8.3) | waPropNuLo, waPropNuHi, waPropDpLo, waPropDpHi |\n"
            "| Exponents table (Section 8.8.2) | dmAA..dmAE, dmCA..dmCE, dmDA..dmDE, dmBetaA..dmBetaE, dmMA..dmME |\n"
            "| Table 8.9 at five flows | nvTiAFa..nvHybBFe (all already in s8_12) |\n")
print("written", len(items), "macros")
for m, v, _ in items:
    print(f"  {m} = {v}")
