#!/usr/bin/env python3
"""A04 reproduction of the reference study, Alhulaifi (2025), for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a04_reproduction.py

Reads (read-only):
    RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv          blocks S1 (c_p by mass) and S2 (c_p as its Eq. 10 prints)
    V2 ALL_RESULTS.csv                                     block B1 (as published at the solved bulk; set B)
    RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study/GRID_RESULTS.csv   the ten axial grids of its Table 1
Published numbers typed here, each with its place in the paper
    (sem 1 work/Research papers/Numerical characterization of the performance of counter-flow double-pipe.pdf):
    Table 1 (p. 3), Table 2 (p. 4), Eqs. 9-12 (p. 4), Eq. 29 and Eq. 31 (p. 9), the five enhancements of Section 4.1 (p. 5).
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a04_properties.csv, a04_enhancements.csv, a04_table1.csv, a04_dp.csv, a04_setB.csv, a04_eq31.csv,
    a04_draft_reproduction.png, a04_report.txt
"""
import os
import numpy as np
import pandas as pd

OUT = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
V2D = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data"
V3D = "RESULTS_TO_BRING_BACK_V3/data"
GRID = "RESULTS_TO_BRING_BACK_FROM_PC_V2/data/grid_study/GRID_RESULTS.csv"
D_I, L = 0.014, 1.8
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)

# ---- published values -------------------------------------------------------------------------------------------
PUB = {"Cu": 2.52, "CuO": 6.84, "Al2O3": 10.55, "SiO2": 13.79, "FlyAsh": 17.16}       # Section 4.1, p. 5, Re 2000
TABLE2 = {  # rho [kg/m3], k [W/m.K], cp [J/kg.K]; Table 2, p. 4, at 295.15 K
    "water": (999.641, 0.601102627, 4181.029), "Al2O3": (3600, 36, 765), "CuO": (6500, 20, 535.6),
    "SiO2": (2200, 1.2, 703), "FlyAsh": (600, 0.071, 795), "Cu": (8978, 387.6, 381)}
MU_W = 0.000954776
TABLE1 = [  # grid, nodes, elements, h, Nu; Table 1, p. 3
    (1, 42441, 42000, 268.1961585, 5.683094118), (2, 49491, 49000, 268.114539, 5.681364595),
    (3, 63591, 63000, 267.9986966, 5.678909886), (4, 77691, 77000, 267.9435176, 5.677740639),
    (5, 91791, 91000, 267.8981578, 5.676779463), (6, 105891, 105000, 267.8615806, 5.676004389),
    (7, 119991, 119000, 267.8415016, 5.675578914), (8, 134091, 133000, 267.8145718, 5.675008271),
    (9, 148191, 147000, 267.8234987, 5.675197433), (10, 162291, 161000, 267.816981, 5.675059321)]
ORDER = ["Cu", "CuO", "Al2O3", "SiO2", "FlyAsh"]
PHI, T_C, DP_NM = 0.05, 22.0, 40.0

V2 = pd.read_csv(os.path.join(V2D, "ALL_RESULTS.csv"))
V3 = pd.read_csv(os.path.join(V3D, "ALL_RESULTS.csv"))
S1 = V3[V3.block == "S1"]
S2 = V3[V3.block == "S2"]

# =========================================================================== 1. properties from Eqs. 9-12
say("=" * 100)
say("1. THE FIVE FLUIDS' PROPERTIES FROM THE STUDY'S OWN EQS. 9-12 AT 295.15 K, 5 %, 40 nm (hand calculation)")
rw, kw, cw = TABLE2["water"]
alpha_w = kw / (rw * cw)
pr = []
for p in ORDER:
    rp, kp, cp = TABLE2[p]
    rho = (1 - PHI) * rw + PHI * rp                                                    # Eq. 9
    cp_vol = (1 - PHI) * cw + PHI * cp                                                 # Eq. 10 as printed
    cp_mass = ((1 - PHI) * rw * cw + PHI * rp * cp) / rho                              # energy balance
    alpha_p = kp / (rp * cp)
    k_ratio = 0.8938 * (1 + PHI) ** 1.37 * (1 + T_C / 70) ** 0.2777 * (1 + DP_NM / 150) ** -0.0336 \
        * (alpha_p / alpha_w) ** 0.01737                                               # Eq. 11
    mu_ratio = (1 + PHI) ** 11.3 * (1 + T_C / 70) ** -0.038 * (1 + DP_NM / 170) ** -0.061   # Eq. 12
    k, mu = k_ratio * kw, mu_ratio * MU_W
    a = S1[(S1.particle == p) & (S1.Re == 2000)].iloc[0]
    b = S2[(S2.particle == p) & (S2.Re == 2000)].iloc[0]
    pr.append(dict(fluid=p, rho_p=rp, k_p=kp, cp_p=cp, rho_nf=rho, rho_ratio=rho / rw, k_nf=k, k_ratio=k_ratio,
                   mu_nf=mu, mu_ratio=mu_ratio, cp_mass=cp_mass, cp_vol=cp_vol, cp_mass_ratio=cp_mass / cw,
                   cp_vol_ratio=cp_vol / cw, Pr_mass=mu * cp_mass / k, Pr_vol=mu * cp_vol / k,
                   rhocp_ratio=rho * cp_mass / (rw * cw),
                   chk_rho=a.rho_nf / rho - 1, chk_k=a.k_nf / k - 1, chk_mu=a.mu_nf / mu - 1,
                   chk_cp_S1=a.cp_nf / cp_mass - 1, chk_cp_S2=b.cp_nf / cp_vol - 1,
                   only_cp_differs=bool(a.rho_nf == b.rho_nf and a.k_nf == b.k_nf and a.mu_nf == b.mu_nf)))
PR = pd.DataFrame(pr)
PR.to_csv(os.path.join(OUT, "a04_properties.csv"), index=False)
say(PR[["fluid", "rho_p", "k_p", "rho_ratio", "k_ratio", "mu_ratio", "cp_mass", "cp_vol", "cp_mass_ratio",
        "cp_vol_ratio", "Pr_mass", "Pr_vol", "rhocp_ratio"]].to_string(index=False, float_format=lambda x: f"{x:.5g}"))
say(f"water: Pr {MU_W * cw / kw:.4f}")
say(f"hand values against the values in the run table: largest relative difference "
    f"{PR[['chk_rho', 'chk_k', 'chk_mu', 'chk_cp_S1', 'chk_cp_S2']].abs().max().max():.1e}; "
    f"S1 and S2 differ in c_p only: {PR.only_cp_differs.all()}")

# =========================================================================== 2. the enhancements
say("\n" + "=" * 100)
say("2. CHANGE OF Nu AGAINST WATER AT THE SAME Re (bulk-mean; properties as published; water = S1 water)")
enh = []
for re_ in (400, 800, 1200, 1600, 2000):
    w = S1[(S1.fluid == "water") & (S1.Re == re_)].iloc[0]
    for p in ORDER:
        a = S1[(S1.particle == p) & (S1.Re == re_)].iloc[0]
        b = S2[(S2.particle == p) & (S2.Re == re_)].iloc[0]
        enh.append(dict(Re=re_, fluid=p, published=PUB[p] if re_ == 2000 else np.nan,
                        S1_dNu=100 * (a.Nu / w.Nu - 1), S2_dNu=100 * (b.Nu / w.Nu - 1),
                        S1_dh=100 * (a.h_W_m2K / w.h_W_m2K - 1), S2_dh=100 * (b.h_W_m2K / w.h_W_m2K - 1),
                        S1_dNu_inlet=100 * (a.Nu_ref_inlet / w.Nu_ref_inlet - 1),
                        S1_dNu_lm=100 * (a.Nu_lmtd / w.Nu_lmtd - 1),
                        S1_dQ=100 * (a.Q_W / w.Q_W - 1), S1_ddP=100 * (a.dP_Pa / w.dP_Pa - 1), S1_dP=a.dP_Pa,
                        S1_V=a.V_mean_m_s / w.V_mean_m_s, S1_mdot=a.mdot_nf / w.mdot_nf,
                        S1_pump=a.pump_W / w.pump_W, water_dP=w.dP_Pa, water_Nu=w.Nu, S1_Nu=a.Nu, S2_Nu=b.Nu))
EN = pd.DataFrame(enh)
EN.to_csv(os.path.join(OUT, "a04_enhancements.csv"), index=False)
for col, name in (("S1_dNu", "c_p by mass (S1)"), ("S2_dNu", "c_p as Eq. 10 is printed (S2)")):
    t = EN.pivot(index="Re", columns="fluid", values=col)[ORDER]
    t["spread"] = t.max(axis=1) - t.min(axis=1)
    t["order"] = [" < ".join(t.loc[i, ORDER].sort_values().index) for i in t.index]
    say(f"--- {name}")
    say(t.to_string(float_format=lambda x: f"{x:.2f}"))
e = EN[EN.Re == 2000].set_index("fluid").loc[ORDER]
say("--- Re 2000 against the published values (Section 4.1 of the study)")
cmp_ = pd.DataFrame(dict(published=e.published, S1=e.S1_dNu, S1_minus_pub=e.S1_dNu - e.published, S2=e.S2_dNu,
                         S2_minus_pub=e.S2_dNu - e.published))
say(cmp_.to_string(float_format=lambda x: f"{x:.2f}"))
say(f"spread: published {e.published.max() - e.published.min():.2f}; S1 {e.S1_dNu.max() - e.S1_dNu.min():.2f}; "
    f"S2 {e.S2_dNu.max() - e.S2_dNu.min():.2f}")
say(f"S1: largest |difference| {abs(e.S1_dNu - e.published).max():.2f}, rms "
    f"{np.sqrt(((e.S1_dNu - e.published) ** 2).mean()):.2f}, mean {(e.S1_dNu - e.published).mean():+.2f}, correlation "
    f"{np.corrcoef(e.S1_dNu, e.published)[0, 1]:.4f}")
say(f"S2: largest |difference| {abs(e.S2_dNu - e.published).max():.2f}, rms "
    f"{np.sqrt(((e.S2_dNu - e.published) ** 2).mean()):.2f}, correlation {np.corrcoef(e.S2_dNu, e.published)[0, 1]:.4f}")
say("--- the same S1 runs in h, in Nu on the other two definitions, and in duty (Re 2000)")
say(e[["S1_dNu", "S1_dh", "S1_dNu_inlet", "S1_dNu_lm", "S1_dQ"]].to_string(float_format=lambda x: f"{x:.2f}"))
say("the study's statement 'from 400 to 2000 ... up to 65 %' (Section 4.3): Nu(Re 2000)/Nu(Re 400) - 1 in S1:")
for p in ["water"] + ORDER:
    s = S1[S1.fluid == "water"] if p == "water" else S1[S1.particle == p]
    s = s.set_index("Re")
    say(f"   {p:7s} {100 * (s.loc[2000, 'Nu'] / s.loc[400, 'Nu'] - 1):.1f} %")

# =========================================================================== 3. Table 1
say("\n" + "=" * 100)
say("3. TABLE 1 OF THE STUDY (grid 10: h 267.816981, Nu 5.675059321) UNDER ITS TWO READINGS")
h10, nu10 = TABLE1[-1][3], TABLE1[-1][4]
say(f"conductivity implied by Table 1, k = h D / Nu = {h10 * D_I / nu10:.5f} W/m.K; Eq. 11 for CuO 5 % at 295.15 K gives "
    f"{PR.set_index('fluid').loc['CuO', 'k_nf']:.5f}; water {kw:.5f}")
t1 = []
a = V2[V2.case_id == "B1_alh_CuO_p050_asp_Re800"].iloc[0]
t1.append(dict(reading="A: Re 800, h referred to the inlet temperature, properties at the solved bulk (V2 B1)",
               h=a.h_ref_inlet_W_m2K, Nu=a.Nu_ref_inlet, k=a.k_nf))
b = S1[(S1.particle == "CuO") & (S1.Re == 400)].iloc[0]
t1.append(dict(reading="B: Re 400, bulk-mean h (its Eqs. 13, 17), properties at 295.15 K, c_p by mass (V3 S1)",
               h=b.h_W_m2K, Nu=b.Nu, k=b.k_nf))
c = S2[(S2.particle == "CuO") & (S2.Re == 400)].iloc[0]
t1.append(dict(reading="B': as B with c_p as Eq. 10 is printed (V3 S2)", h=c.h_W_m2K, Nu=c.Nu, k=c.k_nf))
d = S1[(S1.particle == "CuO") & (S1.Re == 800)].iloc[0]
t1.append(dict(reading="(for contrast) Re 800, bulk-mean, S1", h=d.h_W_m2K, Nu=d.Nu, k=d.k_nf))
d2 = S1[(S1.particle == "CuO") & (S1.Re == 800)].iloc[0]
t1.append(dict(reading="(for contrast) Re 800, inlet-referenced, S1", h=d2.h_ref_inlet_W_m2K, Nu=d2.Nu_ref_inlet,
               k=d2.k_nf))
T1 = pd.DataFrame(t1)
T1["h_vs_Table1_pct"] = 100 * (T1.h / h10 - 1)
T1["Nu_vs_Table1_pct"] = 100 * (T1.Nu / nu10 - 1)
T1.to_csv(os.path.join(OUT, "a04_table1.csv"), index=False)
say(T1.to_string(index=False, float_format=lambda x: f"{x:.5g}"))
G = pd.read_csv(GRID)
ga = G[(G.fluid == "CuO") & (G.branch == "A")].sort_values("N_x").reset_index(drop=True)
lad = pd.DataFrame(dict(grid=[t[0] for t in TABLE1], elements=[t[2] for t in TABLE1], cells_ours=ga.cells,
                        Nu_study=[t[4] for t in TABLE1], Nu_ours_inlet=ga.Nu_ref_inlet,
                        h_study=[t[3] for t in TABLE1], h_ours_inlet=ga.h_ref_inlet_W_m2K))
lad["Nu_diff_pct"] = 100 * (lad.Nu_ours_inlet / lad.Nu_study - 1)
lad["h_diff_pct"] = 100 * (lad.h_ours_inlet / lad.h_study - 1)
say("--- the ten grids, reading A (22 September grid study, CuO 5 %, Re 800, inlet-referenced)")
say(lad.to_string(index=False, float_format=lambda x: f"{x:.6g}"))
say(f"cell counts equal on all ten grids: {(lad.elements == lad.cells_ours).all()}; change of Nu from grid 1 to grid 10: "
    f"study {100 * (lad.Nu_study.iloc[-1] / lad.Nu_study.iloc[0] - 1):.3f} %, ours "
    f"{100 * (lad.Nu_ours_inlet.iloc[-1] / lad.Nu_ours_inlet.iloc[0] - 1):.3f} %")

# =========================================================================== 4. pressure drop and pumping power
say("\n" + "=" * 100)
say("4. PRESSURE DROP AND PUMPING POWER (S1; the study's Figs. 6 and 7 and Section 4.2)")
dp = EN[EN.Re.isin([400, 2000])][["Re", "fluid", "S1_dP", "water_dP", "S1_ddP", "S1_V", "S1_mdot", "S1_pump"]].copy()
prm = PR.set_index("fluid")
dp["mu_r2_over_rho_r"] = [prm.loc[f, "mu_ratio"] ** 2 / prm.loc[f, "rho_ratio"] for f in dp.fluid]
dp["dP_ratio"] = 1 + dp.S1_ddP / 100
dp["mu_r_over_rho_r"] = [prm.loc[f, "mu_ratio"] / prm.loc[f, "rho_ratio"] for f in dp.fluid]
dp.to_csv(os.path.join(OUT, "a04_dp.csv"), index=False)
say(dp.to_string(index=False, float_format=lambda x: f"{x:.5g}"))
say("(at the same Re in the same tube: velocity ratio = mu_r/rho_r, pressure-drop ratio = mu_r^2/rho_r)")

# =========================================================================== 5. set B on the five fluids
say("\n" + "=" * 100)
say("5. THE STUDY'S FIVE FLUIDS UNDER SET B (V2 B1, properties follow temperature), Re 800 and 2000")
B = V2[(V2.block == "B1") & (V2.prop_model == "model_B")]
sb = []
for re_ in (800, 2000):
    w = B[(B.fluid == "water") & (B.Re == re_)].iloc[0]
    for p in ORDER:
        a = B[(B.particle == p) & (B.Re == re_)].iloc[0]
        sb.append(dict(Re=re_, fluid=p, k_ratio=a.k_nf / w.k_nf, mu_ratio=a.mu_nf / w.mu_nf, cp_ratio=a.cp_nf / w.cp_nf,
                       rho_ratio=a.rho_nf / w.rho_nf, dNu=100 * (a.Nu / w.Nu - 1), dh=100 * (a.h_W_m2K / w.h_W_m2K - 1),
                       ddP=100 * (a.dP_Pa / w.dP_Pa - 1)))
SB = pd.DataFrame(sb)
SB.to_csv(os.path.join(OUT, "a04_setB.csv"), index=False)
say(SB.to_string(index=False, float_format=lambda x: f"{x:.4g}"))

# =========================================================================== 6. Eq. 31 as published
say("\n" + "=" * 100)
say("6. THE STUDY'S CORRELATION, Eq. 31: Nu = 5.8648 Lambda^0.1542, with Lambda of Eq. 29")
say("   Lambda = (mdot c_p / (k L))^2 (A_tube / A); A = pi D L (its Eq. 13); A_tube = pi D^2 / 4 (the tube's cross-section)")
A_SURF, A_TUBE = np.pi * D_I * L, np.pi * D_I ** 2 / 4
q = []
for blk, df in (("S1", S1), ("S2", S2)):
    for _, r in df.iterrows():
        lam = (r.mdot_nf * r.cp_nf / (r.k_nf * L)) ** 2 * (A_TUBE / A_SURF)
        nu31 = 5.8648 * lam ** 0.1542
        q.append(dict(block=blk, fluid=r.fluid, Re=int(r.Re), Lambda=lam, Nu_eq31=nu31, Nu_cfd=r.Nu,
                      cfd_vs_eq31_pct=100 * (r.Nu / nu31 - 1)))
Q = pd.DataFrame(q)
Q.to_csv(os.path.join(OUT, "a04_eq31.csv"), index=False)
for blk in ("S1", "S2"):
    s = Q[Q.block == blk]
    say(f"--- {blk}: {len(s)} runs; Lambda {s.Lambda.min():.3f} to {s.Lambda.max():.3f}; CFD against Eq. 31: "
        f"{s.cfd_vs_eq31_pct.min():+.2f} to {s.cfd_vs_eq31_pct.max():+.2f} %, rms {np.sqrt((s.cfd_vs_eq31_pct ** 2).mean()):.2f} %")
    say(s.pivot(index="fluid", columns="Re", values="cfd_vs_eq31_pct").to_string(float_format=lambda x: f"{x:+.2f}"))
s = Q[Q.block == "S1"]
fit = np.polyfit(np.log(s.Lambda), np.log(s.Nu_cfd), 1)
res = np.log(s.Nu_cfd) - np.polyval(fit, np.log(s.Lambda))
r2 = 1 - res.var() / np.log(s.Nu_cfd).var()
say(f"a power law fitted to our 30 S1 runs in the same variable: Nu = {np.exp(fit[1]):.4f} Lambda^{fit[0]:.4f}, "
    f"R^2 {r2:.4f} (published: 5.8648, 0.1542, R^2 above 0.99)")

# =========================================================================== 7. draft figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.3))
x = np.arange(5)
ax[0].plot(x, e.published, "o", ms=11, mfc="white", color="k", label="published (Section 4.1 of the study)")
ax[0].plot(x, e.S1_dNu, "s", color="k", label="re-run, c_p weighted by mass")
ax[0].plot(x, e.S2_dNu, "^", color="0.55", label="re-run, c_p as Eq. 10 is printed")
ax[0].set_xticks(x)
ax[0].set_xticklabels(["Cu\n8978", "CuO\n6500", "Al₂O₃\n3600", "SiO₂\n2200", "fly ash\n600"])
ax[0].set_xlabel("particle, with its density in kg/m³ (densest on the left)")
ax[0].set_ylabel("change of Nu against water at Re 2000 [%]")
ax[0].set_ylim(0, 19)
ax[0].legend(fontsize=8, frameon=False, loc="lower right")
ax[0].set_title("(a) The five published values and the two re-runs", fontsize=10)
s1 = Q[Q.block == "S1"].sort_values("Lambda")
lam = np.linspace(s1.Lambda.min() * 0.9, s1.Lambda.max() * 1.1, 100)
ax[1].plot(lam, 5.8648 * lam ** 0.1542, color="0.5", label="Eq. 31 of the study")
for f, m in (("water", "o"), ("Cu", "s"), ("CuO", "^"), ("Al2O3", "v"), ("SiO2", "D"), ("FlyAsh", "P")):
    t = s1[s1.fluid == f]
    ax[1].plot(t.Lambda, t.Nu_cfd, m, mfc="white" if f != "water" else "k", color="k", ms=5, label=f)
ax[1].set_xscale("log")
ax[1].set_xlabel("Λ of the study's Eq. 29")
ax[1].set_ylabel("Nusselt number (bulk-mean)")
ax[1].legend(fontsize=7.5, frameon=False, ncol=2)
ax[1].set_title("(b) The 30 re-runs against the published correlation", fontsize=10)
for a_ in ax:
    a_.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "a04_draft_reproduction.png"), dpi=120)

with open(os.path.join(OUT, "a04_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
