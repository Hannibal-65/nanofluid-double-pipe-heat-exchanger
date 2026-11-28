#!/usr/bin/env python3
"""A06 comparison bases, for Chapter 8 (CH08 agent, 7 October 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a06_bases.py

Reads (read-only): the three ALL_RESULTS.csv files.
    same Re:               V2 B4 (TiO2, palm ash), V3 H (hybrid), V2 B3 (TiO2 5 %)
    equal volumetric flow: V3 E; the two hybrid rows at the Re-2000 flow from V4 block C (A01, Section 6)
    equal mass flow:       V3 EM; the set-B hybrid row at the Re-2000 flow from V4 block C
    equal pumping power:   computed here from the equal-volumetric-flow run and water's five solved flows
Writes into REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated/:
    a06_bases.csv, a06_water_curve.csv, a06_tio2_5pct.csv, a06_draft_bases.png, a06_report.txt

Shared helper for later analyses: load_campaigns() returns the three tables with the three early-stopped V3 rows
replaced by their V4 block-C re-solves, ratioed to the same V2 water.
"""
import os
import numpy as np
import pandas as pd

OUT = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
V2P = "SDP2_CFD_WINDOWS_COMPLETE/SDP2_CFD_Windows_Package_V2/WINDOWS_CFD_PACKAGE_V2/RESULTS_TO_BRING_BACK/data/ALL_RESULTS.csv"
V3P = "RESULTS_TO_BRING_BACK_V3/data/ALL_RESULTS.csv"
V4P = "RESULTS_TO_BRING_BACK_V4/data/ALL_RESULTS.csv"
UNDER = ("E_rig_HYB_WA_TiO2_p006_mA_eqQ_Re2000", "E_rig_HYB_WA_TiO2_p006_mB_eqQ_Re2000",
         "EM_rig_HYB_WA_TiO2_p006_mB_eqM_Re2000")
RESULT_COLS = ("rho_nf cp_nf k_nf mu_nf mdot_nf mdot_hw V_mean_m_s Pr Re_check Re_actual T_nf_out_K T_bulk_nf_K "
               "T_wall_i_K dT_wall_bulk_K dT_lm_K T_hw_out_K T_bulk_hw_K T_wall_o_K T_pvc_K Q_W Q_pvc_W h_W_m2K Nu "
               "h_ref_inlet_W_m2K Nu_ref_inlet h_lmtd_W_m2K Nu_lmtd h_o_W_m2K Nu_o dP_Pa pump_W U_i_W_m2K "
               "effectiveness iter_converged_last").split()
REF = {"h": "h_W_m2K", "Nu": "Nu", "Q": "Q_W", "dP": "dP_Pa", "pump": "pump_W", "mdot": "mdot_nf"}


def load_campaigns():
    v2, v3, v4 = pd.read_csv(V2P), pd.read_csv(V3P), pd.read_csv(V4P)
    v3 = v3.copy()
    v3["resolved_in"] = ""
    v4i = v4.set_index("case_id")
    for cid in UNDER:
        new = "C_" + cid.split("_", 1)[1]
        i = v3.index[v3.case_id == cid][0]
        n = v4i.loc[new]
        assert abs(v3.loc[i, "mdot_override_kg_s"] / n.mdot_override_kg_s - 1) < 1e-12
        for c in RESULT_COLS:
            v3.loc[i, c] = n[c]
        for k, col in REF.items():
            v3.loc[i, f"ref_ratio_{k}"] = n[col] / v3.loc[i, f"ref_{k}"]
        v3.loc[i, "resolved_in"] = new
    return v2, v3, v4


def water_curve(v2, block_filter):
    w = v2[block_filter & (v2.fluid == "water")].drop_duplicates("Re").sort_values("Re")
    return pd.DataFrame(dict(Re=w.Re.values, mdot=w.mdot_nf.values, h=w.h_W_m2K.values, Nu=w.Nu.values, Q=w.Q_W.values,
                             dP=w.dP_Pa.values, W=w.pump_W.values, rho=w.rho_nf.values, Re_check=w.Re_check.values))


def at_power(curve, W, col="h"):
    """Water's value at pumping power W: ln-ln linear between its solved flows (D-231). NaN outside the solved range."""
    lw = np.log(curve.W.values)
    if not (lw[0] <= np.log(W) <= lw[-1]):
        return np.nan
    return float(np.exp(np.interp(np.log(W), lw, np.log(curve[col].values))))


if __name__ == "__main__":
    _lines = []

    def say(*a):
        s = " ".join(str(x) for x in a)
        print(s)
        _lines.append(s)

    pd.set_option("display.width", 250)
    pd.set_option("display.max_rows", 200)
    V2, V3, V4 = load_campaigns()
    v2i = V2.set_index("case_id")
    WC = water_curve(V2, V2.block == "B4")
    WC.to_csv(os.path.join(OUT, "a06_water_curve.csv"), index=False)

    say("=" * 100)
    say("1. WATER ON THE RIG: the reference every basis is measured against (V2 B4, five flows)")
    WC["W_check"] = WC.dP * WC.mdot / WC.rho
    say(WC.to_string(index=False, float_format=lambda x: f"{x:.6g}"))
    lm, lh, lW, lp = np.log(WC.mdot), np.log(WC.h), np.log(WC.W), np.log(WC.dP)
    say(f"local exponents between successive flows: h ~ mdot^{np.round(np.diff(lh) / np.diff(lm), 3).tolist()}; "
        f"dP ~ mdot^{np.round(np.diff(lp) / np.diff(lm), 3).tolist()}; W ~ mdot^{np.round(np.diff(lW) / np.diff(lm), 3).tolist()}; "
        f"h ~ W^{np.round(np.diff(lh) / np.diff(lW), 3).tolist()}")
    say(f"pumping power recomputed as dP x volumetric flow agrees with the column within "
        f"{abs(WC.W_check / WC.W - 1).max():.1e}")

    say("\n" + "=" * 100)
    say("2. THE PROJECT'S FLUIDS AT 0.6 %: the same fluid on four bases (bulk-mean h, against rig water)")
    FL = {"TiO2": "TiO2_0p6", "palm ash": "WA_0p6", "hybrid": "HYB_WA_TiO2"}
    rows = []
    for name, tag in FL.items():
        for st, pm in (("A", "model_A"), ("B", "model_B")):
            for re_ in (400, 800, 1200, 1600, 2000):
                w = v2i.loc[f"B4_rig_water_p000_mB_Re{re_}"]
                # same Re
                if name == "hybrid":
                    s = V3[(V3.block == "H") & (V3.set == "rig") & (V3.prop_model == pm) & (V3.Re == re_)]
                else:
                    s = V2[(V2.block == "B4") & (V2.fluid == tag) & (V2.prop_model == pm) & (V2.Re == re_)]
                s = s.iloc[0]
                rec = dict(fluid=name, set=st, water_Re=re_, basis="same Re", case_id=s.case_id, solved="yes",
                           Re_fluid=s.Re_check, mdot_ratio=s.mdot_nf / w.mdot_nf,
                           V_ratio=(s.mdot_nf / s.rho_nf) / (w.mdot_nf / w.rho_nf), dP_ratio=s.dP_Pa / w.dP_Pa,
                           W_ratio=s.pump_W / w.pump_W, dh=100 * (s.h_W_m2K / w.h_W_m2K - 1), dNu=100 * (s.Nu / w.Nu - 1),
                           dQ=100 * (s.Q_W / w.Q_W - 1), k_ratio=s.k_nf / w.k_nf, mu_ratio=s.mu_nf / w.mu_nf,
                           rho_ratio=s.rho_nf / w.rho_nf, cp_ratio=s.cp_nf / w.cp_nf)
                rows.append(rec)
                if re_ not in (400, 1200, 2000):
                    continue
                for blk, bname in (("E", "equal volumetric flow"), ("EM", "equal mass flow")):
                    e = V3[(V3.block == blk) & (V3.set == "rig") & (V3.fluid == tag) & (V3.prop_model == pm) & (V3.Re == re_)].iloc[0]
                    rows.append(dict(fluid=name, set=st, water_Re=re_, basis=bname,
                                     case_id=e.resolved_in if e.resolved_in else e.case_id, solved="yes",
                                     Re_fluid=e.Re_actual, mdot_ratio=e.mdot_nf / w.mdot_nf,
                                     V_ratio=(e.mdot_nf / e.rho_nf) / (w.mdot_nf / w.rho_nf),
                                     dP_ratio=e.dP_Pa / w.dP_Pa, W_ratio=e.pump_W / w.pump_W,
                                     dh=100 * (e.h_W_m2K / w.h_W_m2K - 1), dNu=100 * (e.Nu / w.Nu - 1),
                                     dQ=100 * (e.Q_W / w.Q_W - 1), k_ratio=e.k_nf / w.k_nf, mu_ratio=e.mu_nf / w.mu_nf,
                                     rho_ratio=e.rho_nf / w.rho_nf, cp_ratio=e.cp_nf / w.cp_nf))
                    if blk == "E":
                        hw = at_power(WC, e.pump_W, "h")
                        qw = at_power(WC, e.pump_W, "Q")
                        mw = at_power(WC, e.pump_W, "mdot")
                        rew = at_power(WC, e.pump_W, "Re_check")
                        rows.append(dict(fluid=name, set=st, water_Re=re_, basis="equal pumping power",
                                         case_id=e.resolved_in if e.resolved_in else e.case_id,
                                         solved="yes" if hw == hw else "outside water's solved range",
                                         Re_fluid=e.Re_actual, mdot_ratio=e.mdot_nf / mw if hw == hw else np.nan,
                                         V_ratio=np.nan, dP_ratio=np.nan, W_ratio=1.0,
                                         dh=100 * (e.h_W_m2K / hw - 1) if hw == hw else np.nan, dNu=np.nan,
                                         dQ=100 * (e.Q_W / qw - 1) if hw == hw else np.nan, water_Re_at_that_power=rew,
                                         k_ratio=e.k_nf / w.k_nf, mu_ratio=e.mu_nf / w.mu_nf, rho_ratio=e.rho_nf / w.rho_nf,
                                         cp_ratio=e.cp_nf / w.cp_nf))
    BS = pd.DataFrame(rows)
    BS.to_csv(os.path.join(OUT, "a06_bases.csv"), index=False)
    for name in FL:
        for st in ("A", "B"):
            s = BS[(BS.fluid == name) & (BS.set == st)]
            say(f"--- {name}, set {st}: change in h [%] by basis and water point")
            p = s.pivot(index="basis", columns="water_Re", values="dh").reindex(
                ["same Re", "equal volumetric flow", "equal mass flow", "equal pumping power"])
            say(p.to_string(float_format=lambda x: f"{x:+.3f}", na_rep="   --"))
    say("\n--- TiO2 0.6 % at the Re-1200 water point: the flows, pressure drops and gains on each basis")
    s = BS[(BS.fluid == "TiO2") & (BS.water_Re == 1200)]
    say(s[["set", "basis", "Re_fluid", "mdot_ratio", "V_ratio", "dP_ratio", "W_ratio", "dh", "dNu", "dQ",
           "water_Re_at_that_power"]].to_string(index=False, float_format=lambda x: f"{x:.4g}"))
    say("\n--- property ratios of the three fluids at the Re-1200 point (final-pass bulk values)")
    s = BS[(BS.basis == "equal volumetric flow") & (BS.water_Re == 1200)]
    say(s[["fluid", "set", "k_ratio", "mu_ratio", "rho_ratio", "cp_ratio"]].to_string(index=False, float_format=lambda x: f"{x:.5f}"))
    say("\n--- equal pumping power: which comparisons fall outside water's solved range (Re 400 to 2000)")
    s = BS[BS.basis == "equal pumping power"]
    say(s[["fluid", "set", "water_Re", "solved", "dh", "water_Re_at_that_power"]].to_string(index=False, float_format=lambda x: f"{x:.4g}"))

    say("\n--- exactness checks of the basis algebra (TiO2 and palm ash; laminar scaling)")
    for name in ("TiO2", "palm ash"):
        for st in ("A", "B"):
            a = BS[(BS.fluid == name) & (BS.set == st) & (BS.water_Re == 1200)].set_index("basis")
            sr, ev, em = a.loc["same Re"], a.loc["equal volumetric flow"], a.loc["equal mass flow"]
            say(f"   {name} {st}: same Re: mdot ratio {sr.mdot_ratio:.4f} (mu_r {sr.mu_ratio:.4f}); dP ratio {sr.dP_ratio:.4f} "
                f"(mu_r^2/rho_r {sr.mu_ratio ** 2 / sr.rho_ratio:.4f}) | equal volume: mdot ratio {ev.mdot_ratio:.4f} "
                f"(rho_r at 22 C); dP ratio {ev.dP_ratio:.4f} (mu_r {ev.mu_ratio:.4f}) | "
                f"equal volume minus equal mass in h: {ev.dh - em.dh:+.3f} points "
                f"(0.31 x ln rho_r = {100 * 0.31 * np.log(ev.rho_ratio):+.3f})")

    # ---- TiO2 at 5 % ("ours" conditions, Re 800): the same comparison with a large signal
    say("\n" + "=" * 100)
    say("3. THE SAME COMPARISON AT 5 % TiO2 ('ours' conditions, water point Re 800)")
    WO = water_curve(V2, V2.block.isin(["B2", "B3"]) & (V2.set == "ours"))
    wo = V2[(V2.case_id == "B3_our_water_p000_mB_Re800")].iloc[0]
    t5 = []
    for st, pm, tag in (("A", "model_A", "mA"), ("B", "model_B", "mB")):
        s = v2i.loc[f"B3_our_TiO2_phi5_p050_{tag}_Re800"]
        e = V3[V3.case_id == f"E_our_TiO2_phi5_p050_{tag}_eqQ_Re800"].iloc[0]
        m = V3[V3.case_id == f"EM_our_TiO2_phi5_p050_{tag}_eqM_Re800"].iloc[0]
        hw = at_power(WO, e.pump_W, "h")
        for bname, r in (("same Re", s), ("equal volumetric flow", e), ("equal mass flow", m)):
            t5.append(dict(set=st, basis=bname, Re_fluid=r.Re_check, mdot_ratio=r.mdot_nf / wo.mdot_nf,
                           dP_ratio=r.dP_Pa / wo.dP_Pa, W_ratio=r.pump_W / wo.pump_W,
                           dh=100 * (r.h_W_m2K / wo.h_W_m2K - 1), dNu=100 * (r.Nu / wo.Nu - 1),
                           dQ=100 * (r.Q_W / wo.Q_W - 1), mu_ratio=r.mu_nf / wo.mu_nf, k_ratio=r.k_nf / wo.k_nf))
        t5.append(dict(set=st, basis="equal pumping power", Re_fluid=e.Re_check, mdot_ratio=np.nan, dP_ratio=np.nan,
                       W_ratio=1.0, dh=100 * (e.h_W_m2K / hw - 1) if hw == hw else np.nan, dNu=np.nan, dQ=np.nan,
                       mu_ratio=e.mu_nf / wo.mu_nf, k_ratio=e.k_nf / wo.k_nf,
                       water_Re_at_that_power=at_power(WO, e.pump_W, "Re_check")))
    T5 = pd.DataFrame(t5)
    T5.to_csv(os.path.join(OUT, "a06_tio2_5pct.csv"), index=False)
    say(T5.to_string(index=False, float_format=lambda x: f"{x:.4g}"))
    say("('ours' water was solved at Re 400, 800, 1200 and 2000; the equal-power value interpolates between them)")

    # ---- draft figure
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(1, 3, figsize=(13, 4.2), sharey=True)
    order = ["same Re", "equal volumetric flow", "equal mass flow", "equal pumping power"]
    lab = ["same\nRe", "same\nvolume flow", "same\nmass flow", "same\npumping power"]
    for a_, name in zip(ax, FL):
        for st, off, col in (("A", -0.18, "0.75"), ("B", 0.18, "0.3")):
            s = BS[(BS.fluid == name) & (BS.set == st) & (BS.water_Re == 1200)].set_index("basis").reindex(order)
            a_.bar(np.arange(4) + off, s.dh, width=0.36, color=col, edgecolor="k", lw=0.5, label=f"set {st}")
            for i, v in enumerate(s.dh):
                if v == v:
                    a_.text(i + off, v + (0.05 if v >= 0 else -0.16), f"{v:+.2f}", ha="center", fontsize=7.5)
        a_.axhline(0, color="k", lw=0.8)
        a_.set_xticks(range(4))
        a_.set_xticklabels(lab, fontsize=8)
        a_.set_title(f"{name} 0.6 %", fontsize=10)
        a_.spines[["top", "right"]].set_visible(False)
    ax[0].set_ylabel("change in h against water at the Re-1200 point [%]")
    ax[0].legend(fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "a06_draft_bases.png"), dpi=120)

    with open(os.path.join(OUT, "a06_report.txt"), "w") as fh:
        fh.write("\n".join(_lines) + "\n")
    print("\nwrote", OUT)
