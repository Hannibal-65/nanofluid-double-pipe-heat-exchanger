#!/usr/bin/env python3
"""A07 the project's fluids, for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a07_project_fluids.py

Reads (read-only): the three ALL_RESULTS.csv files, through a06_bases.load_campaigns() (which puts the three V4
block-C re-solves in place of the early-stopped V3 rows).
    same Re:                 V2 B4 (TiO2 and palm ash at 0.3 and 0.6 %), V3 H (hybrid 0.6 %)
    equal volumetric / mass: V3 E, EM (0.6 % at the Re-400, 1200, 2000 water points)
    exponents:               V4 block D; rig water's five flows
Not used: V2 B4_rig_TiO2_0p3_p003_mB_Re2000 (stopped early, finding F-507).
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a07_equal_flow_all.csv, a07_interp_check.csv, a07_hybrid.csv, a07_gap.csv, a07_duty.csv,
    a07_draft_fluids.png, a07_report.txt
"""
import os, sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a06_bases import load_campaigns, water_curve, at_power  # noqa: E402

OUT = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 300)
V2, V3, V4 = load_campaigns()
v2i = V2.set_index("case_id")
RES = (400, 800, 1200, 1600, 2000)
WAT = {r: v2i.loc[f"B4_rig_water_p000_mB_Re{r}"] for r in RES}
WC = water_curve(V2, V2.block == "B4")
EXCLUDE = {"B4_rig_TiO2_0p3_p003_mB_Re2000"}
RHO_W22 = -3e-3 * 295.15 ** 2 + 1.505 * 295.15 + 816.781


def fixed_re_rows(tag, pm):
    if tag == "HYB_WA_TiO2":
        s = V3[(V3.block == "H") & (V3.set == "rig") & (V3.prop_model == pm)]
    else:
        s = V2[(V2.block == "B4") & (V2.fluid == tag) & (V2.prop_model == pm)]
    return s[~s.case_id.isin(EXCLUDE)].sort_values("Re")


def interp_to(rows, mdot_target, col):
    """Interpolation of a fluid's fixed-Re solves to a target mass flow: a shape-preserving cubic (PCHIP) through
    ln(value) against ln(mass flow). A straight line between neighbours is too coarse here: water's own exponent
    moves from 0.27 to 0.33 across the range, and the line then misses by up to 0.06 point (tested below)."""
    from scipy.interpolate import PchipInterpolator
    lm, lv = np.log(rows.mdot_nf.values), np.log(rows[col].values)
    lt = np.log(mdot_target)
    f = PchipInterpolator(lm, lv, extrapolate=True)
    if lm[0] <= lt <= lm[-1]:
        return float(np.exp(f(lt))), "interpolated"
    ext = 100 * (np.exp(abs(lt - (lm[0] if lt < lm[0] else lm[-1]))) - 1)
    return float(np.exp(f(lt))), f"extrapolated {ext:.1f} % in flow"


def interp_linear(rows, mdot_target, col):
    lm, lv = np.log(rows.mdot_nf.values), np.log(rows[col].values)
    return float(np.exp(np.interp(np.log(mdot_target), lm, lv)))


FLUIDS = [("TiO2", 0.6, "TiO2_0p6"), ("palm ash", 0.6, "WA_0p6"), ("hybrid", 0.6, "HYB_WA_TiO2"),
          ("TiO2", 0.3, "TiO2_0p3"), ("palm ash", 0.3, "WA_0p3")]

# =========================================================================== 1. equal volumetric flow, all cells
say("=" * 100)
say("1. CHANGE IN h AT WATER'S VOLUMETRIC FLOW: solved cells (V3 block E, V4 block C) and interpolated cells")
allrows, chk = [], []
for name, phi, tag in FLUIDS:
    for st, pm in (("A", "model_A"), ("B", "model_B")):
        fr = fixed_re_rows(tag, pm)
        rho22 = fr.iloc[0].mdot_nf  # placeholder, replaced below
        for re_ in RES:
            w = WAT[re_]
            e = V3[(V3.block == "E") & (V3.set == "rig") & (V3.fluid == tag) & (V3.prop_model == pm) & (V3.Re == re_)]
            # density ratio at 22 C: from a solved E row of the same fluid if there is one, else from the mixture rule
            if len(e):
                e = e.iloc[0]
                mt = e.mdot_nf
            else:
                eref = V3[(V3.block == "E") & (V3.set == "rig") & (V3.prop_model == pm)
                          & (V3.fluid == tag.replace("0p3", "0p6"))]
                rr06 = (eref.iloc[0].mdot_nf / WAT[int(eref.iloc[0].Re)].mdot_nf) if len(eref) else np.nan
                rr = 1 + (rr06 - 1) * (phi / 0.6) if phi != 0.6 else rr06
                mt = rr * w.mdot_nf
            hi, how = interp_to(fr, mt, "h_W_m2K")
            qi, _ = interp_to(fr, mt, "Q_W")
            ni, _ = interp_to(fr, mt, "Nu")
            pi_, _ = interp_to(fr, mt, "dP_Pa")
            rec = dict(fluid=name, phi_pct=phi, set=st, water_Re=re_, mdot_ratio=mt / w.mdot_nf,
                       dh_interp=100 * (hi / w.h_W_m2K - 1), dQ_interp=100 * (qi / w.Q_W - 1),
                       dNu_interp=100 * (ni / w.Nu - 1), ddP_interp=100 * (pi_ / w.dP_Pa - 1), how=how,
                       n_fixed_Re_rows=len(fr))
            if isinstance(e, pd.Series):
                rec.update(dh_solved=100 * (e.h_W_m2K / w.h_W_m2K - 1), dQ_solved=100 * (e.Q_W / w.Q_W - 1),
                           dNu_solved=100 * (e.Nu / w.Nu - 1), ddP_solved=100 * (e.dP_Pa / w.dP_Pa - 1),
                           source=e.resolved_in if e.resolved_in else e.case_id)
                chk.append(dict(fluid=name, set=st, water_Re=re_, dh_solved=rec["dh_solved"], dh_interp=rec["dh_interp"],
                                diff_pts=rec["dh_interp"] - rec["dh_solved"], dQ_solved=rec["dQ_solved"],
                                dQ_interp=rec["dQ_interp"], dQ_diff_pts=rec["dQ_interp"] - rec["dQ_solved"],
                                straight_line_diff_pts=100 * (interp_linear(fr, mt, "h_W_m2K") / w.h_W_m2K - 1)
                                - rec["dh_solved"], how=how))
            rec["dh"] = rec.get("dh_solved", rec["dh_interp"])
            rec["dQ"] = rec.get("dQ_solved", rec["dQ_interp"])
            rec["dNu"] = rec.get("dNu_solved", rec["dNu_interp"])
            rec["cell"] = "solved" if "dh_solved" in rec else how
            allrows.append(rec)
AL = pd.DataFrame(allrows)
CK = pd.DataFrame(chk)
# Cells outside the fluid's solved range: extrapolation is poor (tested below: up to 0.07 point). For those cells of
# the 0.3 % fluids, scale the 0.6 % cell of the same fluid, set and water point by the 0.3 %/0.6 % ratio that the
# cells inside the range give for that fluid and set.
for (name, st), g in AL[AL.phi_pct == 0.3].groupby(["fluid", "set"]):
    six = AL[(AL.fluid == name) & (AL.phi_pct == 0.6) & (AL.set == st)].set_index("water_Re")
    inside = g[g.cell == "interpolated"]
    for q in ("dh", "dQ", "dNu"):
        ratio = float(np.mean([r[q] / six.loc[r.water_Re, q] for _, r in inside.iterrows()]))
        for idx, r in g[g.cell != "interpolated"].iterrows():
            AL.loc[idx, q] = ratio * six.loc[r.water_Re, q]
            if q == "dh":
                AL.loc[idx, "cell"] = f"scaled from 0.6 % by {ratio:.3f}"
AL.to_csv(os.path.join(OUT, "a07_equal_flow_all.csv"), index=False)
CK.to_csv(os.path.join(OUT, "a07_interp_check.csv"), index=False)
say("--- test of the interpolation route on the 18 cells that were also solved (0.6 %)")
say(CK.to_string(index=False, float_format=lambda x: f"{x:+.4f}"))
ins = CK[CK.how == "interpolated"]
out_ = CK[CK.how != "interpolated"]
say(f"inside the fluid's solved range: {len(ins)} cells, |interpolated - solved|: h largest {ins.diff_pts.abs().max():.4f} "
    f"point, median {ins.diff_pts.abs().median():.4f}; Q largest {ins.dQ_diff_pts.abs().max():.4f}; "
    f"a straight line instead of the cubic: h largest {ins.straight_line_diff_pts.abs().max():.4f}")
say(f"outside it (up to 6.9 % in flow): {len(out_)} cells, h largest {out_.diff_pts.abs().max():.4f} point, "
    f"Q largest {out_.dQ_diff_pts.abs().max():.4f}")
for name, phi, tag in FLUIDS:
    s = AL[(AL.fluid == name) & (AL.phi_pct == phi)]
    say(f"--- {name} {phi} %: change in h [%] at water's volumetric flow; * interpolated, ** extrapolated, *** scaled from 0.6 %")
    t = s.pivot(index="set", columns="water_Re", values="dh")
    c = s.pivot(index="set", columns="water_Re", values="cell")
    for st in ("A", "B"):
        cells = []
        for r in RES:
            mark = "" if c.loc[st, r] == "solved" else ("*" if c.loc[st, r] == "interpolated" else
                                                        ("***" if c.loc[st, r].startswith("scaled") else "**"))
            cells.append(f"{t.loc[st, r]:+.3f}{mark}")
        say(f"    set {st}: " + "   ".join(cells) + f"    mean of five: {t.loc[st].mean():+.3f}")
say("--- Re-averaged change in h, in Q and their ratio (mean of the five water points)")
avg = AL.groupby(["fluid", "phi_pct", "set"]).agg(dh=("dh", "mean"), dQ=("dQ", "mean"), dNu=("dNu", "mean")).reset_index()
avg["dQ_over_dh"] = avg.dQ / avg.dh
say(avg.to_string(index=False, float_format=lambda x: f"{x:+.3f}"))
say("--- 0.3 % against 0.6 % at equal volumetric flow (ratio of the changes in h)")
for name in ("TiO2", "palm ash"):
    for st in ("A", "B"):
        a = AL[(AL.fluid == name) & (AL.phi_pct == 0.3) & (AL.set == st)].set_index("water_Re").dh
        b = AL[(AL.fluid == name) & (AL.phi_pct == 0.6) & (AL.set == st)].set_index("water_Re").dh
        say(f"    {name} set {st}: " + "  ".join(f"{a[r] / b[r]:.3f}" for r in RES))

# =========================================================================== 2. the hybrid and its parents
say("\n" + "=" * 100)
say("2. THE HYBRID (0.3 % palm ash + 0.3 % TiO2) AGAINST THE MEAN OF ITS PARENTS AT 0.6 %")
hy = []
for blk, bname, key in (("H", "same Re", "fixed"), ("E", "equal volumetric flow", "E"), ("EM", "equal mass flow", "EM")):
    for st, pm in (("A", "model_A"), ("B", "model_B")):
        for re_ in RES:
            w = WAT[re_]
            if key == "fixed":
                h_ = V3[(V3.block == "H") & (V3.set == "rig") & (V3.prop_model == pm) & (V3.Re == re_)]
                t_ = V2[(V2.block == "B4") & (V2.fluid == "TiO2_0p6") & (V2.prop_model == pm) & (V2.Re == re_)]
                a_ = V2[(V2.block == "B4") & (V2.fluid == "WA_0p6") & (V2.prop_model == pm) & (V2.Re == re_)]
            else:
                sel = lambda tag: V3[(V3.block == blk) & (V3.set == "rig") & (V3.fluid == tag) & (V3.prop_model == pm) & (V3.Re == re_)]
                h_, t_, a_ = sel("HYB_WA_TiO2"), sel("TiO2_0p6"), sel("WA_0p6")
            if not (len(h_) and len(t_) and len(a_)):
                continue
            h_, t_, a_ = h_.iloc[0], t_.iloc[0], a_.iloc[0]
            rec = dict(basis=bname, set=st, water_Re=re_)
            for q, col in (("h", "h_W_m2K"), ("Nu", "Nu"), ("Q", "Q_W"), ("dP", "dP_Pa")):
                dh, dt, da = (100 * (x[col] / w[col] - 1) for x in (h_, t_, a_))
                rec.update({f"hyb_{q}": dh, f"TiO2_{q}": dt, f"ash_{q}": da, f"hyb_minus_mean_{q}": dh - 0.5 * (dt + da)})
            hy.append(rec)
HY = pd.DataFrame(hy)
HY.to_csv(os.path.join(OUT, "a07_hybrid.csv"), index=False)
say(HY[["basis", "set", "water_Re", "TiO2_h", "ash_h", "hyb_h", "hyb_minus_mean_h", "hyb_minus_mean_Nu",
        "hyb_minus_mean_Q", "hyb_minus_mean_dP"]].to_string(index=False, float_format=lambda x: f"{x:+.4f}"))
say(f"rows: {len(HY)}; largest |hybrid - mean of parents|: h {HY.hyb_minus_mean_h.abs().max():.4f}, "
    f"Nu {HY.hyb_minus_mean_Nu.abs().max():.4f}, Q {HY.hyb_minus_mean_Q.abs().max():.4f}, "
    f"dP {HY.hyb_minus_mean_dP.abs().max():.4f} point")
say("by basis, largest |difference| in h:", HY.groupby("basis").hyb_minus_mean_h.apply(lambda s: round(s.abs().max(), 4)).to_dict())
say(f"the hybrid lies between its parents in h in {int(((HY.hyb_h - HY.TiO2_h) * (HY.hyb_h - HY.ash_h) <= 0).sum())} of {len(HY)} rows")

# =========================================================================== 3. the gap between the two sets
say("\n" + "=" * 100)
say("3. SET A MINUS SET B AT EQUAL VOLUMETRIC FLOW, AND THE PROPERTY BEHIND IT")
Dm = V4[V4.block == "D"]
Wd = Dm[(Dm.k_ratio == 1.0) & (Dm.mu_ratio == 1.0)].set_index("Re")
expo = {}
lm, lh = np.log(WC.mdot.values), np.log(WC.h.values)
beta = np.diff(lh) / np.diff(lm)
for i, r in enumerate(RES):
    k11 = Dm[(Dm.Re == r) & (Dm.k_ratio == 1.1) & (Dm.mu_ratio == 1.0)].iloc[0]
    m15 = Dm[(Dm.Re == r) & (Dm.k_ratio == 1.0) & (Dm.mu_ratio == 1.5)].iloc[0]
    a = np.log(k11.h_W_m2K / Wd.loc[r].h_W_m2K) / np.log(1.1)
    c = np.log(m15.h_W_m2K / Wd.loc[r].h_W_m2K) / np.log(1.5)
    b = beta[0] if i == 0 else (beta[-1] if i == len(RES) - 1 else 0.5 * (beta[i - 1] + beta[i]))
    expo[r] = (a, b, c)
say("exponents of h at a fixed volumetric flow: a for k (block D), b for rho c_p (water's own flow exponent), c for mu (block D)")
say(pd.DataFrame(expo, index=["a", "b", "c"]).T.to_string(float_format=lambda x: f"{x:+.4f}"))
gp = []
for name, tag in (("TiO2", "TiO2_0p6"), ("palm ash", "WA_0p6"), ("hybrid", "HYB_WA_TiO2")):
    for re_ in (400, 1200, 2000):
        w = WAT[re_]
        sel = lambda pm: V3[(V3.block == "E") & (V3.set == "rig") & (V3.fluid == tag) & (V3.prop_model == pm) & (V3.Re == re_)].iloc[0]
        A, B = sel("model_A"), sel("model_B")
        a, b, c = expo[re_]
        gk = 100 * a * np.log(A.k_nf / B.k_nf)
        gc = 100 * b * np.log((A.rho_nf * A.cp_nf) / (B.rho_nf * B.cp_nf))
        gm = 100 * c * np.log(A.mu_nf / B.mu_nf)
        solved = 100 * np.log(A.h_W_m2K / B.h_W_m2K)
        gp.append(dict(fluid=name, water_Re=re_, dh_A=100 * (A.h_W_m2K / w.h_W_m2K - 1), dh_B=100 * (B.h_W_m2K / w.h_W_m2K - 1),
                       gap_pts=100 * (A.h_W_m2K - B.h_W_m2K) / w.h_W_m2K, from_k=gk, from_cp=gc, from_mu=gm,
                       sum=gk + gc + gm, solved_log=solved, misfit=gk + gc + gm - solved,
                       kA=A.k_nf / w.k_nf, kB=B.k_nf / w.k_nf, muA=A.mu_nf / w.mu_nf, muB=B.mu_nf / w.mu_nf,
                       cpA=A.cp_nf / w.cp_nf, cpB=B.cp_nf / w.cp_nf, rho=A.rho_nf / w.rho_nf))
GP = pd.DataFrame(gp)
GP.to_csv(os.path.join(OUT, "a07_gap.csv"), index=False)
say(GP[["fluid", "water_Re", "dh_A", "dh_B", "gap_pts", "from_k", "from_cp", "from_mu", "sum", "misfit"]]
    .to_string(index=False, float_format=lambda x: f"{x:+.3f}"))
say("property ratios to water at the Re-1200 point (final-pass bulk values):")
say(GP[GP.water_Re == 1200][["fluid", "kA", "kB", "muA", "muB", "cpA", "cpB", "rho"]].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
say("--- the same exponents as a prediction of each fluid's change in h (not only of the gap)")
pr = []
for name, tag in (("TiO2", "TiO2_0p6"), ("palm ash", "WA_0p6"), ("hybrid", "HYB_WA_TiO2")):
    for st, pm in (("A", "model_A"), ("B", "model_B")):
        for re_ in (400, 1200, 2000):
            w = WAT[re_]
            e = V3[(V3.block == "E") & (V3.set == "rig") & (V3.fluid == tag) & (V3.prop_model == pm) & (V3.Re == re_)].iloc[0]
            a, b, c = expo[re_]
            pk = 100 * a * np.log(e.k_nf / w.k_nf)
            pc = 100 * b * np.log(e.rho_nf * e.cp_nf / (w.rho_nf * w.cp_nf))
            pm_ = 100 * c * np.log(e.mu_nf / w.mu_nf)
            pr.append(dict(fluid=name, set=st, water_Re=re_, from_k=pk, from_rhocp=pc, from_mu=pm_, law=pk + pc + pm_,
                           solved=100 * np.log(e.h_W_m2K / w.h_W_m2K)))
PRD = pd.DataFrame(pr)
PRD["law_minus_solved"] = PRD.law - PRD.solved
say(PRD.to_string(index=False, float_format=lambda x: f"{x:+.3f}"))
say(f"largest |law - solved|: {PRD.law_minus_solved.abs().max():.3f}")

# =========================================================================== 4. duty against h
say("\n" + "=" * 100)
say("4. HEAT DUTY AGAINST h AT EQUAL VOLUMETRIC FLOW (the 18 solved runs at 0.6 %)")
du = []
for _, e in V3[(V3.block == "E") & (V3.set == "rig")].iterrows():
    w = WAT[int(e.Re)]
    dh, dq = 100 * (e.h_W_m2K / w.h_W_m2K - 1), 100 * (e.Q_W / w.Q_W - 1)
    ri = (w.T_wall_i_K - w.T_bulk_nf_K) / w.Q_W
    rt = (w.T_bulk_hw_K - w.T_bulk_nf_K) / w.Q_W
    du.append(dict(fluid=e.fluid, set=e.prop_model[-1], water_Re=int(e.Re), dh=dh, dQ=dq, dQ_over_dh=dq / dh,
                   tube_share=ri / rt, dTout_mK=1000 * (e.T_nf_out_K - w.T_nf_out_K),
                   dTwall_mK=1000 * (e.T_wall_i_K - w.T_wall_i_K), dCap=100 * (e.mdot_nf * e.cp_nf / (w.mdot_nf * w.cp_nf) - 1)))
DU = pd.DataFrame(du)
DU.to_csv(os.path.join(OUT, "a07_duty.csv"), index=False)
say(DU.to_string(index=False, float_format=lambda x: f"{x:+.3f}"))
pos = DU[DU.dh.abs() > 0.3]
say(f"range of the change in h: {DU.dh.min():+.2f} to {DU.dh.max():+.2f} %; in Q: {DU.dQ.min():+.2f} to {DU.dQ.max():+.2f} %")
say(f"dQ/dh over the {len(pos)} runs with |dh| > 0.3 %: {pos.dQ_over_dh.min():.2f} to {pos.dQ_over_dh.max():.2f}, median "
    f"{pos.dQ_over_dh.median():.2f}; tube-side share of the resistance {DU.tube_share.min():.2f} to {DU.tube_share.max():.2f}")
say(f"what the rig's sensors would see: outlet temperature moves {DU.dTout_mK.min():+.0f} to {DU.dTout_mK.max():+.0f} mK, "
    f"mean wall temperature {DU.dTwall_mK.min():+.0f} to {DU.dTwall_mK.max():+.0f} mK")

# =========================================================================== 5. draft figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 3, figsize=(13, 4.0), sharey=True)
for a_, (name, phi) in zip(ax, (("TiO2", 0.6), ("palm ash", 0.6), ("hybrid", 0.6))):
    for st, col, mk in (("A", "0.6", "o"), ("B", "k", "D")):
        s = AL[(AL.fluid == name) & (AL.phi_pct == phi) & (AL.set == st)].sort_values("water_Re")
        a_.plot(s.water_Re, s.dh, "-", color=col, lw=1)
        sol = s[s.cell == "solved"]
        a_.plot(sol.water_Re, sol.dh, mk, color=col, label=f"set {st}, h (solved)")
        oth = s[s.cell != "solved"]
        a_.plot(oth.water_Re, oth.dh, mk, color=col, mfc="white", label=f"set {st}, h (interpolated)")
        a_.plot(s.water_Re, s.dQ, "--", color=col, lw=1)
    sa = AL[(AL.fluid == name) & (AL.phi_pct == phi) & (AL.set == "A")].sort_values("water_Re")
    sb = AL[(AL.fluid == name) & (AL.phi_pct == phi) & (AL.set == "B")].sort_values("water_Re")
    a_.fill_between(sa.water_Re, sa.dh, sb.dh, color="0.9", zorder=0)
    a_.axhline(0, color="k", lw=0.8)
    a_.set_title(f"{name} {phi} %", fontsize=10)
    a_.set_xlabel("water flow at which the fluid runs, named by water's Re")
    a_.set_xticks(RES)
    a_.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("change against water at the same volumetric flow [%]")
ax[0].legend(fontsize=7, frameon=False)
ax[2].text(1250, 0.12, "dashed: heat duty Q", fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "a07_draft_fluids.png"), dpi=120)

with open(os.path.join(OUT, "a07_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
