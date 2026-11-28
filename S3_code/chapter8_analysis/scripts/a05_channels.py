#!/usr/bin/env python3
"""A05 what each property does, for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a05_channels.py

Reads (read-only):
    RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv   blocks S1, S2 (the reference study's five fluids, two c_p rules)
    RESULTS_TO_BRING_BACK_V4/data/ALL_RESULTS.csv   block D (generic fluid: k and mu changed one at a time)
    V2 ALL_RESULTS.csv                              block B4 water (the rig's five water flows)
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a05_pr_exponent.csv, a05_fit.csv, a05_channels.csv, a05_blockD.csv, a05_nu_vs_h.csv, a05_draft_channels.png,
    a05_report.txt
"""
import os
import numpy as np
import pandas as pd

OUT = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
V2D = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data"
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)
V2 = pd.read_csv(os.path.join(V2D, "ALL_RESULTS.csv"))
V3 = pd.read_csv("RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv")
V4 = pd.read_csv("RESULTS_TO_BRING_BACK_V4/data/ALL_RESULTS.csv")
S1, S2 = V3[V3.block == "S1"], V3[V3.block == "S2"]
ORDER = ["Cu", "CuO", "Al2O3", "SiO2", "FlyAsh"]
RES = (400, 800, 1200, 1600, 2000)

# =========================================================================== 1. the Prandtl exponent, measured
say("=" * 100)
say("1. HOW STRONGLY Nu FOLLOWS THE PRANDTL NUMBER AT A FIXED Re: S1 and S2 differ in c_p only")
say("   n = ln(Nu_S2/Nu_S1) / ln(Pr_S2/Pr_S1), same fluid, same Re, same k, mu, rho and flow")
rows = []
for re_ in RES:
    for p in ORDER:
        a = S1[(S1.particle == p) & (S1.Re == re_)].iloc[0]
        b = S2[(S2.particle == p) & (S2.Re == re_)].iloc[0]
        assert a.k_nf == b.k_nf and a.mu_nf == b.mu_nf and a.mdot_nf == b.mdot_nf
        rows.append(dict(Re=re_, fluid=p, Pr_S1=a.Pr, Pr_S2=b.Pr, n=np.log(b.Nu / a.Nu) / np.log(b.Pr / a.Pr),
                         n_lm=np.log(b.Nu_lmtd / a.Nu_lmtd) / np.log(b.Pr / a.Pr)))
NE = pd.DataFrame(rows)
NE.to_csv(os.path.join(OUT, "a05_pr_exponent.csv"), index=False)
t = NE.pivot(index="Re", columns="fluid", values="n")[ORDER]
t["mean (Cu to SiO2)"] = t[["Cu", "CuO", "Al2O3", "SiO2"]].mean(axis=1)
say(t.to_string(float_format=lambda x: f"{x:.3f}"))
say("(fly ash: the two rules give c_p within 1.6 % of each other, so its exponent rests on a small difference)")

# =========================================================================== 2. a law in Pr and k, fitted per Re
say("\n" + "=" * 100)
say("2. A LAW FOR THE TEN RUNS AT EACH Re: ln(Nu/Nu_w) = a x + b x^2 + m y,  x = ln(Pr/Pr_w), y = ln(k/k_w)")
fits = {}
frows = []
for re_ in RES:
    w = S1[(S1.fluid == "water") & (S1.Re == re_)].iloc[0]
    pts = pd.concat([S1[(S1.Re == re_) & (S1.fluid != "water")], S2[S2.Re == re_]])
    x = np.log(pts.Pr / w.Pr).values
    y = np.log(pts.k_nf / w.k_nf).values
    z = np.log(pts.Nu / w.Nu).values
    A = np.column_stack([x, x ** 2, y])
    coef, *_ = np.linalg.lstsq(A, z, rcond=None)
    res = z - A @ coef
    fits[re_] = coef
    frows.append(dict(Re=re_, a=coef[0], b=coef[1], m=coef[2], max_residual_logpct=100 * np.abs(res).max(),
                      rms_residual_logpct=100 * np.sqrt((res ** 2).mean()),
                      local_Pr_exponent_at_water=coef[0], k_exponent_of_Nu_at_water=coef[2] - coef[0],
                      k_exponent_of_h_at_water=1 + coef[2] - coef[0]))
FT = pd.DataFrame(frows)
FT.to_csv(os.path.join(OUT, "a05_fit.csv"), index=False)
say(FT.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
say("(a: exponent of Pr at water's Pr; m: what conductivity does beyond its place in Pr, through the wall coupling;")
say(" 'k exponent of Nu' = m - a: raising k alone lowers Pr; 'k exponent of h' = 1 + m - a)")

# =========================================================================== 3. the channels of the five fluids
say("\n" + "=" * 100)
say("3. THE FIVE PUBLISHED FLUIDS (S1, c_p by mass): the change of Nu split into viscosity, c_p and conductivity")


def F(coef, x, y):
    return coef[0] * x + coef[1] * x ** 2 + coef[2] * y


ch = []
for re_ in RES:
    coef = fits[re_]
    w = S1[(S1.fluid == "water") & (S1.Re == re_)].iloc[0]
    for p in ORDER:
        a = S1[(S1.particle == p) & (S1.Re == re_)].iloc[0]
        lm, lc, lk = np.log(a.mu_nf / w.mu_nf), np.log(a.cp_nf / w.cp_nf), np.log(a.k_nf / w.k_nf)
        # order 1: viscosity, then c_p, then conductivity
        v1 = F(coef, lm, 0)
        c1 = F(coef, lm + lc, 0) - v1
        k1 = F(coef, lm + lc - lk, lk) - F(coef, lm + lc, 0)
        # order 2: conductivity, then c_p, then viscosity
        k2 = F(coef, -lk, lk)
        c2 = F(coef, lc - lk, lk) - k2
        v2 = F(coef, lm + lc - lk, lk) - F(coef, lc - lk, lk)
        ch.append(dict(Re=re_, fluid=p, rho_p=a.rho_nf, solved_logpct=100 * np.log(a.Nu / w.Nu),
                       law_logpct=100 * F(coef, lm + lc - lk, lk), visc_1=100 * v1, cp_1=100 * c1, k_1=100 * k1,
                       visc_2=100 * v2, cp_2=100 * c2, k_2=100 * k2, solved_pct=100 * (a.Nu / w.Nu - 1),
                       V_ratio=a.V_mean_m_s / w.V_mean_m_s, cp_ratio=a.cp_nf / w.cp_nf, k_ratio=a.k_nf / w.k_nf,
                       mu_ratio=a.mu_nf / w.mu_nf, rho_ratio=a.rho_nf / w.rho_nf))
CH = pd.DataFrame(ch)
CH.to_csv(os.path.join(OUT, "a05_channels.csv"), index=False)
for re_ in (2000, 400):
    c = CH[CH.Re == re_].set_index("fluid").loc[ORDER]
    say(f"--- Re {re_}, contributions in log-per cent (100 ln of the ratio); order 1 = viscosity, c_p, conductivity")
    say(c[["solved_pct", "solved_logpct", "law_logpct", "visc_1", "cp_1", "k_1", "visc_2", "cp_2", "k_2"]]
        .to_string(float_format=lambda x: f"{x:.2f}"))
    sp = c.solved_logpct["FlyAsh"] - c.solved_logpct["Cu"]
    for o in ("1", "2"):
        say(f"    spread Cu to fly ash {sp:.2f} log-%: c_p carries {100 * (c['cp_' + o]['FlyAsh'] - c['cp_' + o]['Cu']) / sp:.0f} %, "
            f"conductivity {100 * (c['k_' + o]['FlyAsh'] - c['k_' + o]['Cu']) / sp:.0f} %, viscosity "
            f"{100 * (c['visc_' + o]['FlyAsh'] - c['visc_' + o]['Cu']) / sp:.0f} % (order {o})")
c = CH[CH.Re == 2000].set_index("fluid").loc[ORDER]
say(f"correlation at Re 2000 between the c_p contribution and the mixture density: "
    f"{np.corrcoef(c.cp_1, c.rho_ratio)[0, 1]:.4f}; between the solved gain and the mean velocity: "
    f"{np.corrcoef(c.solved_pct, c.V_ratio)[0, 1]:.4f}")

say("\n--- the velocity test: S1 and S2 have the same density, viscosity and flow, so the same velocities")
vt = []
w = S1[(S1.fluid == "water") & (S1.Re == 2000)].iloc[0]
for p in ORDER:
    a = S1[(S1.particle == p) & (S1.Re == 2000)].iloc[0]
    b = S2[(S2.particle == p) & (S2.Re == 2000)].iloc[0]
    vt.append(dict(fluid=p, velocity_ratio_S1=a.V_mean_m_s / w.V_mean_m_s, velocity_ratio_S2=b.V_mean_m_s / w.V_mean_m_s,
                   cp_ratio_S1=a.cp_nf / w.cp_nf, cp_ratio_S2=b.cp_nf / w.cp_nf, gain_S1=100 * (a.Nu / w.Nu - 1),
                   gain_S2=100 * (b.Nu / w.Nu - 1)))
VT = pd.DataFrame(vt)
say(VT.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
say(f"velocity runs from {VT.velocity_ratio_S1.min():.2f} to {VT.velocity_ratio_S1.max():.2f} times water's in both blocks; "
    f"the spread of the gain is {VT.gain_S1.max() - VT.gain_S1.min():.2f} points in S1 and "
    f"{VT.gain_S2.max() - VT.gain_S2.min():.2f} in S2")

# =========================================================================== 4. block D: one property at a time
say("\n" + "=" * 100)
say("4. BLOCK D (V4): a generic fluid with water's density and c_p, k and mu changed one at a time,")
say("   at water's own flow (rig conditions). With mu_r = 1 the Reynolds number is water's own.")
Dm = V4[V4.block == "D"].copy()
Wd = Dm[(Dm.k_ratio == 1.0) & (Dm.mu_ratio == 1.0)].set_index("Re")
drows = []
for _, r in Dm.iterrows():
    w = Wd.loc[r.Re]
    drows.append(dict(flow_Re=int(r.Re), k_r=r.k_ratio, mu_r=r.mu_ratio, Re_actual=r.Re_actual,
                      h_r=r.h_W_m2K / w.h_W_m2K, Nu_r=r.Nu / w.Nu, Q_r=r.Q_W / w.Q_W, dP_r=r.dP_Pa / w.dP_Pa))
DD = pd.DataFrame(drows)
DD["ln_h"] = np.log(DD.h_r)
DD["ln_Nu"] = np.log(DD.Nu_r)
DD.to_csv(os.path.join(OUT, "a05_blockD.csv"), index=False)
kk = DD[(DD.mu_r == 1.0) & (DD.k_r > 1.0)].copy()
kk["a_h"] = kk.ln_h / np.log(kk.k_r)
kk["a_Nu"] = kk.ln_Nu / np.log(kk.k_r)
say("--- conductivity alone (mu_r = 1, same Re as water): exponent of k in h and in Nu")
say(kk.pivot(index="flow_Re", columns="k_r", values="a_h").to_string(float_format=lambda x: f"{x:.3f}"))
say(kk.pivot(index="flow_Re", columns="k_r", values="a_Nu").to_string(float_format=lambda x: f"{x:.3f}"))
mm = DD[(DD.k_r == 1.0) & (DD.mu_r > 1.0)].copy()
mm["c_h"] = mm.ln_h / np.log(mm.mu_r)
mm["d_dP"] = np.log(mm.dP_r) / np.log(mm.mu_r)
say("--- viscosity alone (k_r = 1) at water's flow: exponent of mu in h and in the pressure drop")
say(mm.pivot(index="flow_Re", columns="mu_r", values="c_h").to_string(float_format=lambda x: f"{x:.4f}"))
say(mm.pivot(index="flow_Re", columns="mu_r", values="d_dP").to_string(float_format=lambda x: f"{x:.3f}"))
Wt = V2[(V2.block == "B4") & (V2.fluid == "water")].sort_values("Re")
lnh, lnm = np.log(Wt.h_W_m2K.values), np.log(Wt.mdot_nf.values)
beta = np.diff(lnh) / np.diff(lnm)
say(f"--- water's own h against its flow (rig, five flows): local exponent d ln h / d ln mdot between successive flows "
    f"{np.round(beta, 3).tolist()}; one fit {np.polyfit(lnm, lnh, 1)[0]:.3f}")
say("--- cross-check of the two data sets: exponent of k in h at water's Re")
cmp_ = pd.DataFrame(dict(Re=list(RES), from_S_fit=[1 + fits[r][2] - fits[r][0] for r in RES],
                         from_block_D_k110=[kk[(kk.flow_Re == r) & (kk.k_r == 1.1)].a_h.iloc[0] for r in RES]))
cmp_["difference"] = cmp_.from_S_fit - cmp_.from_block_D_k110
say(cmp_.to_string(index=False, float_format=lambda x: f"{x:.3f}"))
say("    and the exponent of viscosity in h at a fixed Re = (exponent at fixed flow) + (flow exponent of h):")
for i, r in enumerate(RES):
    c_h = mm[(mm.flow_Re == r) & (mm.mu_r == 1.5)].c_h.iloc[0]
    b_loc = beta[min(i, len(beta) - 1)] if i > 0 else beta[0]
    b_use = beta[i - 1] if i == len(RES) - 1 else (beta[i] if i == 0 else 0.5 * (beta[i - 1] + beta[i]))
    say(f"      Re {r}: block D {c_h:+.4f} + water {b_use:.3f} = {c_h + b_use:.3f}; Prandtl exponent from the S fit {fits[r][0]:.3f}")

# =========================================================================== 5. Nu against h
say("\n" + "=" * 100)
say("5. Nu AND h: the same runs, two answers (h = Nu k / D)")
nh = []
for re_ in (2000,):
    w = S1[(S1.fluid == "water") & (S1.Re == re_)].iloc[0]
    for p in ORDER:
        a = S1[(S1.particle == p) & (S1.Re == re_)].iloc[0]
        nh.append(dict(case=f"S1 {p} 5 %, same Re 2000", k_ratio=a.k_nf / w.k_nf, dNu=100 * (a.Nu / w.Nu - 1),
                       dh=100 * (a.h_W_m2K / w.h_W_m2K - 1),
                       identity=(a.h_W_m2K / w.h_W_m2K) / ((a.Nu / w.Nu) * (a.k_nf / w.k_nf)) - 1))
for kr in (1.1, 1.2, 1.4):
    r = DD[(DD.flow_Re == 1200) & (DD.k_r == kr) & (DD.mu_r == 1.0)].iloc[0]
    nh.append(dict(case=f"generic fluid, k ratio {kr}, same Re 1200", k_ratio=kr, dNu=100 * (r.Nu_r - 1),
                   dh=100 * (r.h_r - 1), identity=np.nan))
E = V3[(V3.block == "E") & (V3.Re == 1200) & (V3.set == "rig")]
for _, r in E.iterrows():
    nh.append(dict(case=f"{r.fluid} {r.prop_model}, equal volumetric flow, Re-1200 point", k_ratio=np.nan,
                   dNu=100 * (r.ref_ratio_Nu - 1), dh=100 * (r.ref_ratio_h - 1), identity=np.nan))
NH = pd.DataFrame(nh)
NH.to_csv(os.path.join(OUT, "a05_nu_vs_h.csv"), index=False)
say(NH.to_string(index=False, float_format=lambda x: f"{x:.4g}"))

# =========================================================================== 6. draft figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.3))
x = np.arange(5)
ax[0].bar(x, c.visc_1, color="0.8", edgecolor="k", lw=0.5, label="viscosity")
ax[0].bar(x, c.cp_1, color="0.45", edgecolor="k", lw=0.5, label="specific heat per kilogram")
ax[0].bar(x, c.k_1, bottom=c.cp_1, color="0.15", edgecolor="k", lw=0.5, label="conductivity")
ax[0].plot(x, c.solved_logpct, "o", mfc="white", color="k", ms=8, label="solved change of Nu")
for i in range(5):
    ax[0].text(i, c.visc_1.iloc[i] + 0.4, f"{c.visc_1.iloc[i]:.1f}", ha="center", fontsize=8)
    ax[0].text(i + 0.33, c.solved_logpct.iloc[i], f"{c.solved_logpct.iloc[i]:.1f}", fontsize=8, va="center")
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xticks(x)
ax[0].set_xticklabels(["Cu\n8978", "CuO\n6500", "Al₂O₃\n3600", "SiO₂\n2200", "fly ash\n600"])
ax[0].set_ylabel("contribution to the change of Nu [100 × ln of the ratio]")
ax[0].set_title("(a) Re 2000: what each property contributes", fontsize=10)
ax[0].legend(fontsize=8, frameon=False, loc="lower right")
ax[1].plot(VT.velocity_ratio_S1, VT.gain_S1, "s-", color="k", label="c_p by mass")
ax[1].plot(VT.velocity_ratio_S2, VT.gain_S2, "^--", color="0.5", label="c_p by volume (Eq. 10 as printed)")
for i, p in enumerate(["Cu", "CuO", "Al₂O₃", "SiO₂", "fly ash"]):
    ax[1].annotate(p, (VT.velocity_ratio_S1.iloc[i], VT.gain_S1.iloc[i]), xytext=(4, -10), textcoords="offset points",
                   fontsize=8)
ax[1].set_xlabel("mean velocity against water at Re 2000")
ax[1].set_ylabel("change of Nu against water [%]")
ax[1].set_title("(b) Same velocities, different specific heat: the spread goes with c_p", fontsize=10)
ax[1].legend(fontsize=8, frameon=False)
for a_ in ax:
    a_.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "a05_draft_channels.png"), dpi=120)

with open(os.path.join(OUT, "a05_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
