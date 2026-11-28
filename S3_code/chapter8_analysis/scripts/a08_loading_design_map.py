#!/usr/bin/env python3
"""A08 higher loadings and the design map, for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a08_loading_design_map.py

Reads (read-only): V4 ALL_RESULTS.csv blocks T (TiO2 1-15 %, two viscosity rules) and D (generic fluid);
    V2 ALL_RESULTS.csv block B4 water (the five water flows); V3 block E (the project's fluids at 0.6 %).
    V4_T_LOADING.csv and V4_D_BREAKEVEN.csv are read only to compare with what the PC shipped.
Equal pumping power follows decision D-231 (a06_bases.at_power): water's h at the fluid's pumping power, ln-ln
linear between water's five solved flows, and NO value outside water's solved range (Re 400 to 2000).
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a08_T.csv, a08_T_summary.csv, a08_D.csv, a08_breakeven.csv, a08_rule.csv, a08_apply_rule.csv,
    a08_draft_loading.png, a08_report.txt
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


pd.set_option("display.width", 260)
pd.set_option("display.max_rows", 300)
V2, V3, V4 = load_campaigns()
v2i = V2.set_index("case_id")
RES = (400, 800, 1200, 1600, 2000)
WAT = {r: v2i.loc[f"B4_rig_water_p000_mB_Re{r}"] for r in RES}
WC = water_curve(V2, V2.block == "B4")
W_MAX = WC.W.max()


def at_power_pchip(curve, W, col="h"):
    from scipy.interpolate import PchipInterpolator
    lw = np.log(curve.W.values)
    if not (lw[0] <= np.log(W) <= lw[-1]):
        return np.nan
    return float(np.exp(PchipInterpolator(lw, np.log(curve[col].values))(np.log(W))))


# =========================================================================== 1. block T
say("=" * 100)
say("1. TiO2 FROM 1 TO 15 % UNDER TWO VISCOSITY RULES (V4 block T, set B otherwise), rig conditions")
T = V4[V4.block == "T"].copy()
rows = []
for _, r in T.iterrows():
    w = WAT[int(r.Re)]
    hw = at_power(WC, r.pump_W, "h")
    qw = at_power(WC, r.pump_W, "Q")
    rows.append(dict(phi_pct=round(100 * r.phi, 3), rule=r.mu_rule_override, water_Re=int(r.Re), Re_fluid=r.Re_actual,
                     k_r=r.k_nf / w.k_nf, mu_r=r.mu_nf / w.mu_nf, rho_r=r.rho_nf / w.rho_nf, cp_r=r.cp_nf / w.cp_nf,
                     dh_eqV=100 * (r.h_W_m2K / w.h_W_m2K - 1), dNu_eqV=100 * (r.Nu / w.Nu - 1),
                     dQ_eqV=100 * (r.Q_W / w.Q_W - 1), dP_r=r.dP_Pa / w.dP_Pa, W_r=r.pump_W / w.pump_W,
                     W_over_water_max=r.pump_W / W_MAX,
                     dh_eqW=100 * (r.h_W_m2K / hw - 1) if hw == hw else np.nan,
                     dh_eqW_pchip=100 * (r.h_W_m2K / at_power_pchip(WC, r.pump_W) - 1) if hw == hw else np.nan,
                     dQ_eqW=100 * (r.Q_W / qw - 1) if hw == hw else np.nan,
                     water_Re_at_power=at_power(WC, r.pump_W, "Re_check"),
                     in_range=bool(hw == hw), dP_Pa=r.dP_Pa, h=r.h_W_m2K, case_id=r.case_id))
TT = pd.DataFrame(rows)
TT.to_csv(os.path.join(OUT, "a08_T.csv"), index=False)
say("property ratios at the Re-1200 point:")
say(TT[TT.water_Re == 1200].pivot(index="phi_pct", columns="rule", values="mu_r").join(
    TT[(TT.water_Re == 1200) & (TT.rule == "brinkman")].set_index("phi_pct")[["k_r", "rho_r", "cp_r"]])
    .to_string(float_format=lambda x: f"{x:.4f}"))
summ = []
for (phi, rule), g in TT.groupby(["phi_pct", "rule"]):
    gi = g[g.in_range]
    summ.append(dict(phi_pct=phi, rule=rule, mu_r=g.mu_r.mean(), dh_eqV_min=g.dh_eqV.min(), dh_eqV_max=g.dh_eqV.max(),
                     dh_eqV_mean=g.dh_eqV.mean(), dQ_eqV_min=g.dQ_eqV.min(), dQ_eqV_max=g.dQ_eqV.max(),
                     dQ_eqV_mean=g.dQ_eqV.mean(), dP_r_min=g.dP_r.min(), dP_r_max=g.dP_r.max(),
                     flows_in_range=len(gi), flows_in_range_list=",".join(str(x) for x in sorted(gi.water_Re)),
                     dh_eqW_min=gi.dh_eqW.min(), dh_eqW_max=gi.dh_eqW.max(),
                     pchip_max_diff=(gi.dh_eqW - gi.dh_eqW_pchip).abs().max(),
                     dh_over_dQ_min=(g.dh_eqV / g.dQ_eqV).min(), dh_over_dQ_max=(g.dh_eqV / g.dQ_eqV).max()))
TS = pd.DataFrame(summ)
TS.to_csv(os.path.join(OUT, "a08_T_summary.csv"), index=False)
say("\n--- equal volumetric flow: change in h and Q over the five flows; pressure-drop ratio")
say(TS[["phi_pct", "rule", "mu_r", "dh_eqV_min", "dh_eqV_max", "dh_eqV_mean", "dQ_eqV_min", "dQ_eqV_max", "dP_r_min",
        "dP_r_max", "dh_over_dQ_min", "dh_over_dQ_max"]].to_string(index=False, float_format=lambda x: f"{x:.3f}"))
say("\n--- brinkman minus kd_agg3 at equal volumetric flow, points of h (Re-400 flow ... Re-2000 flow)")
pv = TT.pivot_table(index=["phi_pct", "water_Re"], columns="rule", values="dh_eqV")
pv["diff"] = pv.brinkman - pv.kd_agg3
say(pv["diff"].unstack().to_string(float_format=lambda x: f"{x:.3f}"))
say("\n--- equal pumping power, inside water's solved range only")
say(TS[["phi_pct", "rule", "flows_in_range", "flows_in_range_list", "dh_eqW_min", "dh_eqW_max", "pchip_max_diff"]]
    .to_string(index=False, float_format=lambda x: f"{x:.3f}"))
say(f"rows outside water's solved range: {int((~TT.in_range).sum())} of {len(TT)}")
say(TT[~TT.in_range][["phi_pct", "rule", "water_Re", "W_over_water_max"]].to_string(index=False, float_format=lambda x: f"{x:.3f}"))
say("\n--- every in-range equal-power cell (change in h, %)")
say(TT.pivot_table(index=["phi_pct", "rule"], columns="water_Re", values="dh_eqW").to_string(float_format=lambda x: f"{x:+.2f}", na_rep="    --"))
ship = pd.read_csv("RESULTS_TO_BRING_BACK_V4/data/V4_T_LOADING.csv")
m = TT.merge(ship[["case_id", "dh_pct_eqV", "dh_pct_eqW", "eqW_how"]], on="case_id")
say(f"\nagainst the PC's V4_T_LOADING.csv: equal flow, largest difference {abs(m.dh_eqV - m.dh_pct_eqV).max():.1e} point; "
    f"equal power on the rows it marks 'interp', largest difference "
    f"{abs(m[m.eqW_how == 'interp'].dh_eqW - m[m.eqW_how == 'interp'].dh_pct_eqW).max():.1e}; rows it marks 'extrap': "
    f"{int((m.eqW_how == 'extrap').sum())}, all outside the range here: {bool((~m[m.eqW_how == 'extrap'].in_range).all())}")

# =========================================================================== 2. block D
say("\n" + "=" * 100)
say("2. THE GENERIC FLUID (V4 block D): k and mu set by hand, rho and c_p of water, at water's five flows")
Dm = V4[V4.block == "D"].copy()
drows = []
for _, r in Dm.iterrows():
    w = WAT[int(r.Re)]
    hw = at_power(WC, r.pump_W, "h")
    drows.append(dict(water_Re=int(r.Re), k_r=r.k_ratio, mu_r=r.mu_ratio, dh_eqV=100 * (r.h_W_m2K / w.h_W_m2K - 1),
                      dQ_eqV=100 * (r.Q_W / w.Q_W - 1), dP_r=r.dP_Pa / w.dP_Pa, W_r=r.pump_W / w.pump_W,
                      dh_eqW=100 * (r.h_W_m2K / hw - 1) if hw == hw else np.nan, in_range=bool(hw == hw),
                      h_r=r.h_W_m2K / w.h_W_m2K))
DD = pd.DataFrame(drows)
DD.to_csv(os.path.join(OUT, "a08_D.csv"), index=False)
for kr in (1.0, 1.1, 1.2, 1.4):
    say(f"--- k ratio {kr}: change in h at equal volumetric flow / at equal pumping power, by mu ratio and flow")
    a = DD[DD.k_r == kr].pivot(index="mu_r", columns="water_Re", values="dh_eqV")
    b = DD[DD.k_r == kr].pivot(index="mu_r", columns="water_Re", values="dh_eqW")
    say(a.to_string(float_format=lambda x: f"{x:+.2f}"))
    say(b.to_string(float_format=lambda x: f"{x:+.2f}", na_rep="    --"))
say(f"block D rows outside water's solved range: {int((~DD.in_range).sum())} of {len(DD)}")

# break-even viscosity ratio: where the equal-power gain crosses zero, between two IN-RANGE points
be = []
for kr in (1.1, 1.2, 1.4):
    for re_ in RES:
        g = DD[(DD.k_r == kr) & (DD.water_Re == re_)].sort_values("mu_r")
        val, how = np.nan, "not bracketed inside water's solved range"
        for i in range(len(g) - 1):
            p, q = g.iloc[i], g.iloc[i + 1]
            if p.in_range and q.in_range and p.dh_eqW > 0 >= q.dh_eqW:
                t = p.dh_eqW / (p.dh_eqW - q.dh_eqW)
                val = float(np.exp(np.log(p.mu_r) + t * (np.log(q.mu_r) - np.log(p.mu_r))))
                how = f"between mu ratio {p.mu_r:g} and {q.mu_r:g}, both in range"
        be.append(dict(k_r=kr, water_Re=re_, mu_breakeven=val, m=np.log(val) / np.log(kr) if val == val else np.nan, how=how))
BE = pd.DataFrame(be)
ship_be = pd.read_csv("RESULTS_TO_BRING_BACK_V4/data/V4_D_BREAKEVEN.csv")
BE.to_csv(os.path.join(OUT, "a08_breakeven.csv"), index=False)
say("\n--- break-even viscosity ratio at equal pumping power, cells bracketed inside water's solved range")
say(BE.pivot(index="k_r", columns="water_Re", values="mu_breakeven").to_string(float_format=lambda x: f"{x:.2f}", na_rep="  --"))
say("    the exponent m = ln(mu_breakeven)/ln(k_r) of those cells")
say(BE.pivot(index="k_r", columns="water_Re", values="m").to_string(float_format=lambda x: f"{x:.2f}", na_rep="  --"))
say(f"    cells solved inside the range: {int(BE.mu_breakeven.notna().sum())} of {len(BE)}")
say("    the PC's shipped table (uses water extrapolated beyond Re 2000 in some cells):")
say(ship_be[["k_r", "flow", "breakeven_mu_r", "note"]].to_string(index=False)[:1600])

# =========================================================================== 3. the rule from the exponents
say("\n" + "=" * 100)
say("3. THE RULE mu_r < k_r^m FROM FOUR MEASURED EXPONENTS, each taken inside the solved range")
say("   at water's volumetric flow: h ~ k^a mu^c, W ~ mu^d; water alone: h ~ W^beta; equal power: m = a / (beta d - c)")
lW, lh = np.log(WC.W.values), np.log(WC.h.values)
seg = np.diff(lh) / np.diff(lW)
rule = []
for i, re_ in enumerate(RES):
    w = WAT[re_]
    g = lambda kr, mr: Dm[(Dm.Re == re_) & (Dm.k_ratio == kr) & (Dm.mu_ratio == mr)].iloc[0]
    w0 = g(1.0, 1.0)
    a = np.log(g(1.1, 1.0).h_W_m2K / w0.h_W_m2K) / np.log(1.1)
    c = np.log(g(1.0, 1.5).h_W_m2K / w0.h_W_m2K) / np.log(1.5)
    d = np.log(g(1.0, 1.5).pump_W / w0.pump_W) / np.log(1.5)
    c3 = np.log(g(1.0, 3.0).h_W_m2K / w0.h_W_m2K) / np.log(3.0)
    d3 = np.log(g(1.0, 3.0).pump_W / w0.pump_W) / np.log(3.0)
    beta_up = seg[i] if i < len(seg) else np.nan           # slope of water's curve towards higher power
    beta_dn = seg[i - 1] if i > 0 else np.nan              # towards lower power
    beta = beta_up if beta_up == beta_up else beta_dn      # a more viscous fluid needs MORE power: use the upward
    rule.append(dict(water_Re=re_, a=a, c_mu15=c, d_mu15=d, c_mu3=c3, d_mu3=d3, beta_towards_higher_power=beta_up,
                     beta_towards_lower_power=beta_dn, beta_used=beta,
                     beta_note="segment above" if beta_up == beta_up else "segment below (no solved water above Re 2000)",
                     m_mu15=a / (beta * d - c), m_mu3=a / (beta * d3 - c3)))
RL = pd.DataFrame(rule)
RL.to_csv(os.path.join(OUT, "a08_rule.csv"), index=False)
say(RL.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
say("comparison with the break-even cells solved directly (k ratio 1.1 and 1.2):")
for re_ in RES:
    cells = BE[(BE.water_Re == re_) & BE.m.notna()]
    r_ = RL[RL.water_Re == re_].iloc[0]
    say(f"   Re-{re_} flow: m from exponents {r_.m_mu15:.2f} (mu 1.5) / {r_.m_mu3:.2f} (mu 3); direct cells "
        f"{[round(x, 2) for x in cells.m.tolist()] if len(cells) else 'none inside the range'}")

# =========================================================================== 4. applying the rule to real fluids
say("\n" + "=" * 100)
say("4. THE RULE APPLIED: k_eff = k_r (rho c_p)_r^(b/a); the fluid pays at equal pumping power if mu_r < k_eff^m")
lm_ = np.log(WC.mdot.values)
bseg = np.diff(lh) / np.diff(lm_)
ap = []


def b_at(i):
    return bseg[0] if i == 0 else (bseg[-1] if i == len(RES) - 1 else 0.5 * (bseg[i - 1] + bseg[i]))


for i, re_ in enumerate(RES):
    r_ = RL[RL.water_Re == re_].iloc[0]
    for _, t in TT[TT.water_Re == re_].iterrows():
        keff = t.k_r * (t.rho_r * t.cp_r) ** (b_at(i) / r_.a)
        ap.append(dict(fluid=f"TiO2 {t.phi_pct:g} % {t.rule}", water_Re=re_, k_r=t.k_r, rhocp_r=t.rho_r * t.cp_r,
                       k_eff=keff, mu_r=t.mu_r, mu_breakeven_rule=keff ** r_.m_mu15, rule_says="gain" if t.mu_r < keff ** r_.m_mu15 else "no gain",
                       solved_dh_eqW=t.dh_eqW))
    for _, e in V3[(V3.block == "E") & (V3.set == "rig") & (V3.Re == re_)].iterrows():
        w = WAT[re_]
        kr, mr, rc = e.k_nf / w.k_nf, e.mu_nf / w.mu_nf, e.rho_nf * e.cp_nf / (w.rho_nf * w.cp_nf)
        keff = kr * rc ** (b_at(i) / r_.a)
        hw = at_power(WC, e.pump_W, "h")
        ap.append(dict(fluid=f"{e.fluid} set {e.prop_model[-1]}", water_Re=re_, k_r=kr, rhocp_r=rc, k_eff=keff, mu_r=mr,
                       mu_breakeven_rule=keff ** r_.m_mu15 if keff > 0 else np.nan,
                       rule_says="gain" if mr < keff ** r_.m_mu15 else "no gain",
                       solved_dh_eqW=100 * (e.h_W_m2K / hw - 1) if hw == hw else np.nan))
AP = pd.DataFrame(ap)
AP["agrees"] = [("n/a" if not (s == s) else ("yes" if ((s > 0) == (r == "gain")) else "NO"))
                for s, r in zip(AP.solved_dh_eqW, AP.rule_says)]
AP.to_csv(os.path.join(OUT, "a08_apply_rule.csv"), index=False)
say(AP[AP.water_Re.isin([400, 1200])].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
tested = AP[AP.agrees != "n/a"]
say(f"cells where the solved equal-power gain exists: {len(tested)}; the rule gives the right sign in {int((tested.agrees == 'yes').sum())}")
say(tested[tested.agrees == "NO"][["fluid", "water_Re", "mu_r", "mu_breakeven_rule", "solved_dh_eqW"]].to_string(index=False, float_format=lambda x: f"{x:.4f}"))

# =========================================================================== 5. draft figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 3, figsize=(15, 4.3))
for rule_, col, mk, lab in (("brinkman", "k", "o", "dispersed (Brinkman)"), ("kd_agg3", "0.55", "s", "clumped (aggregates)")):
    s = TS[TS.rule == rule_].sort_values("phi_pct")
    ax[0].fill_between(s.phi_pct, s.dh_eqV_min, s.dh_eqV_max, color=col, alpha=0.25)
    ax[0].plot(s.phi_pct, s.dh_eqV_mean, mk + "-", color=col, label=lab)
    ax[1].fill_between(s.phi_pct, s.dh_eqW_min, s.dh_eqW_max, color=col, alpha=0.25)
    ax[1].plot(s.phi_pct, 0.5 * (s.dh_eqW_min + s.dh_eqW_max), mk + "-", color=col, label=lab)
    for _, r in s.iterrows():
        ax[1].text(r.phi_pct + 0.2, r.dh_eqW_max, f"{int(r.flows_in_range)}", fontsize=7)
for a_, ttl in ((ax[0], "(a) Same volumetric flow as water"), (ax[1], "(b) Same pumping power as water\n(small numbers: flows inside water's solved range)")):
    a_.axhline(0, color="k", lw=0.8)
    a_.set_xlabel("TiO₂ volume fraction [%]")
    a_.set_ylabel("change in h against water [%]")
    a_.set_title(ttl, fontsize=10)
    a_.legend(fontsize=8, frameon=False)
    a_.spines[["top", "right"]].set_visible(False)
kk = np.linspace(1.0, 1.45, 50)
for re_, col in ((400, "0.7"), (1200, "0.4"), (2000, "k")):
    m_ = RL[RL.water_Re == re_].m_mu15.iloc[0]
    ax[2].plot(kk, kk ** m_, color=col, label=f"break-even at the Re-{re_} flow (m = {m_:.1f})")
bb = BE[BE.mu_breakeven.notna()]
ax[2].plot(bb.k_r, bb.mu_breakeven, "ko", mfc="white", ms=6, label="solved break-even cells")
t12 = TT[TT.water_Re == 1200]
for rule_, mk in (("brinkman", "^"), ("kd_agg3", "v")):
    s = t12[t12.rule == rule_]
    ax[2].plot(s.k_r, s.mu_r, mk + "--", color="0.3", ms=5, label=f"TiO₂ 1–15 %, {rule_}")
ax[2].set_yscale("log")
ax[2].set_xlabel("conductivity ratio k/k_water")
ax[2].set_ylabel("viscosity ratio μ/μ_water")
ax[2].set_title("(c) Below a line the fluid beats water at equal pumping power", fontsize=10)
ax[2].legend(fontsize=7, frameon=False)
ax[2].spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "a08_draft_loading.png"), dpi=120)

with open(os.path.join(OUT, "a08_report.txt"), "w") as fh:
    fh.write("\n".join(_lines) + "\n")
print("\nwrote", OUT)
