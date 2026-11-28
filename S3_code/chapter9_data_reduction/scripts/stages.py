"""The two stages of the pipeline.

Stage 1, compute_corrections: the four corrections of Section 4.11, from the calibration and the water session alone.
Stage 2, reduce_campaign: every session, with the corrections held fixed, to h, Nu, the ratio, the bands and the comparison.
"""
import datetime as dt
import hashlib
import math

import numpy as np
import pandas as pd

from core import (prop_term, temp_term, uk_per_flow, RULES, PipelineError, aggregate, band_terms, abs_unc, cal_table, detection_limit, gates_energy,
                  gates_nonenergy, nominal_flow, particles, pooled_s, reduce_blocks, session_context,
                  session_gates, session_sigma_d, slope_ln, REF)
from props import D_I, k_w, mu_w, nu_hausen, nu_printed, rho_w
import os


def jf(x):
    if isinstance(x, (np.floating, float)):
        return None if (x != x) else float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.bool_,)):
        return bool(x)
    if isinstance(x, dict):
        return {str(k): jf(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jf(v) for v in x]
    return x


def hash_rows(df):
    d = df.drop(columns=["_row"], errors="ignore")
    return hashlib.sha256(d.to_csv(index=False).encode()).hexdigest()


def water_hashes(inp):
    """What the corrections were computed from: session 1's rows and the calibration rows of its cal_id."""
    S = inp["sessions"]
    s1 = S[S.session == 1]
    cal = inp["calibration"][inp["calibration"].cal_id.astype(str).isin(s1.cal_id.astype(str))]
    return dict(calibration=hash_rows(cal), session_1=hash_rows(s1),
                blocks_session_1=hash_rows(inp["blocks"][inp["blocks"].session == 1]))


RULE_SET = "23 November 2026 (decision D-419)"


def set_offsets(sc, limit, rule):
    """The offset rule in force. 'always' (default, set 23 Nov 2026): in every session each bulk probe is set to the mean of the four at
    that session's isothermal reading, in kelvin, whatever its size; the wall thermocouple has its own check. 'threshold' is Chapter 4's
    earlier rule: correct dT_c and dT_w only above the detection limit. A session with no isothermal reading falls back to the threshold
    rule on the water bracket's drift (set in reduce_campaign). Returns (dc, dw) for the delta-based modes."""
    sc["probe_off_applied"] = None
    dc = dw = 0.0
    if sc["have_iso"] and rule == "always":
        sc["probe_off_applied"] = sc["probe_off"]
        sc["offset_mode"] = "always"
        dc, dw = sc["delta_c"], sc["delta_w"]          # shown in the tables; the probes themselves are corrected
    elif sc["have_iso"]:
        sc["offset_mode"] = "threshold"
        if limit == limit:
            if abs(sc["delta_c"]) > limit:
                dc = sc["delta_c"]
            if abs(sc["delta_w"]) > limit:
                dw = sc["delta_w"]
    else:
        sc["offset_mode"] = "fallback" if sc["session"] != 1 else "none"
    return dc, dw


# ============================================================================================ stage 1
def _session1_pass(sc, b1, dc, dw):
    tgt = lambda Re, bt: nominal_flow(Re)
    df = reduce_blocks(b1, sc, dc, dw, tgt, typed_first=True)
    df["gflags"] = gates_nonenergy(df)
    return df


def compute_corrections(inp, offset_rule="always"):
    parts = particles()
    caltab = cal_table(inp["calibration"])
    S, B = inp["sessions"], inp["blocks"]
    if (S.session == 1).sum() != 1:
        raise PipelineError("sessions.csv must hold exactly one row with session = 1 (the pure-water session).")
    srow = S[S.session == 1].iloc[0]
    if srow.fluid != "Water":
        raise PipelineError("session 1 must be the Water session; the corrections are computed from it alone.")
    sc = session_context(srow, caltab, parts, inp.get("iso_record"))
    session_gates(sc)
    b1 = B[B.session == 1]
    if b1.empty:
        raise PipelineError("blocks.csv has no rows for session 1: nothing to compute the corrections from.")
    if (b1.block_type != "MAIN").any():
        raise PipelineError("session 1 holds MAIN blocks only (brackets belong to the later sessions).")

    # pass A: no offsets, to get s and the detection limit
    dfA = _session1_pass(sc, b1, 0.0, 0.0)
    inclA = dfA[dfA.gflags.apply(len) == 0]
    if inclA.empty:
        raise PipelineError("no session-1 block passes the non-energy gates; see the table of gate failures: "
                            + "; ".join(f"row {int(r.file_row)}: {','.join(r.gflags)}" for _, r in dfA.iterrows()))
    s_pool, dof, per = pooled_s(inclA)
    aggA = aggregate(inclA).sort_values("Re_target").reset_index(drop=True)
    limit = lim_flow = lim_rand = float("nan")
    note_limit = ""
    if (aggA.Re_target == 1200).any() and len(aggA) >= 2 and s_pool == s_pool:
        mA = slope_ln(aggA.dTc, aggA.V)
        i12 = int(np.where(aggA.Re_target == 1200)[0][0])
        limit, lim_flow, lim_rand = detection_limit(s_pool, float(aggA.dTc[i12]), float(mA[i12]),
                                                    float(aggA.e_flow[i12]), 3, int(aggA.N[i12]))
    else:
        note_limit = ("Detection limit not computable: needs the Re-1200 flow, another flow for the slope, and at least "
                      "two blocks at some flow for s. No offset is applied (Equation 4.28).")
    # offsets of (4.28), applied only above the limit
    dc_app, dw_app = set_offsets(sc, limit, offset_rule)
    dc_pass, dw_pass = (0.0, 0.0) if sc["probe_off_applied"] else (dc_app, dw_app)

    # pass B: with the offsets; then the loss measured on water, then the energy gate
    dfB = _session1_pass(sc, b1, dc_pass, dw_pass)
    okB = dfB[dfB.gflags.apply(len) == 0]
    qloss = {int(re_): float(g.QhQc.mean()) for re_, g in okB.groupby("Re_target")}
    dfB["eps_c"] = gates_energy(dfB, lambda re_: qloss.get(re_))
    for i, o in dfB.iterrows():
        if o["eps_c"] == o["eps_c"] and o["eps_c"] > RULES["eps_c_limit"]:
            dfB.at[i, "gflags"] = list(o["gflags"]) + ["ENERGY"]
    incl = dfB[dfB.gflags.apply(len) == 0]
    if incl.empty:
        raise PipelineError("no session-1 block passes every gate.")
    agg = aggregate(incl).sort_values("Re_target").reset_index(drop=True)
    qloss = {int(r.Re_target): float(r.QhQc) for _, r in agg.iterrows()}      # from the blocks that pass
    s_pool, dof, per = pooled_s(incl)
    V, h = agg.V.values, agg.h.values
    n = slope_ln(h, V)
    m_dTc = slope_ln(agg.dTc.values, V)
    flows = {}
    for i, r in agg.iterrows():
        re_ = int(r.Re_target)
        nu_corr, nu_h = nu_printed(r.lam), nu_hausen(r.lam)
        flows[str(re_)] = dict(
            Re_target=re_, N=int(r.N), V=r.V, mdot=r.mdot, e_flow=r.e_flow, weighed_all=bool(r.weighed_all), h=r.h,
            sd_h=r.sd_h, Nu=r.Nu_k_water, dTc=r.dTc, dTw=r.dTw, Tb=r.Tb, Qc=r.Qc, Qh=r.Qh, r=r.r, eps_EB=r.eps_EB,
            Q_loss=qloss[re_], n=n[i], m_dTc=m_dTc[i], lam=r.lam, Re_meas=r.Re_k_water, Pr=r.Pr_w, TW=r.TW, T4=r.T4,
            T2=r.T2, T3=r.T3, T1=r.T1, Nu_corr=nu_corr, Nu_hausen=nu_h, C=nu_corr / r.Nu_k_water,
            C_hausen=nu_h / r.Nu_k_water, rows=r.file_rows, T4_minus_Tsample=r.T4_minus_Tsample, dTlm=r.dTlm, U_lm=r.U_lm)
    now = dt.datetime.now().astimezone()
    rec = dict(
        time_local=now.strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)"),
        time_utc=now.astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        input_hash=water_hashes(inp), cal_id=sc["cal_id"], offset_rule=offset_rule, offset_rule_set=RULE_SET,
        cal={ch: dict(a=e["a"], T_boil=e["T_boil"], TB=e["TB"], G=e["G"], row=e["row"]) for ch, e in sc["cal"].items()},
        session1=dict(delta_c=sc["delta_c"], delta_w=sc["delta_w"], delta_h=sc["delta_h"], iso=sc["iso"],
                      iso_spread=sc["iso_spread"], iso_maxdev=sc["iso_maxdev"], ice_check_C=sc["ice_check_C"],
                      applied_dc=dc_app, applied_dw=dw_app, gates=sc["gates"], sample_point=sc["sample_point"],
                      offset_mode=sc["offset_mode"], probe_off=sc["probe_off"], wall_basis=sc["wall_basis"]),
        s_pooled=s_pool, s_dof=dof, s_per_condition={f"{k[2]}": v for k, v in per.items()},
        limit_K=limit, limit_flow_part_K=lim_flow, limit_rand_part_K=lim_rand, limit_note=note_limit,
        flows=flows, Re_list=[int(x) for x in agg.Re_target],
        blocks_total=int(len(dfB)), blocks_included=int(len(incl)),
        excluded=[dict(file_row=int(r.file_row), Re=int(r.Re_target), gate_flags=list(r.gflags)) for _, r in dfB.iterrows() if len(r.gflags)],
        rules=dict(RULES, KT=RULES["KT"]),
    )
    rec["flows_missing"] = [x for x in (400, 800, 1200, 1600, 2000) if x not in rec["Re_list"]]
    return jf(rec), dfB, agg


# ============================================================================================ stage 2
def _load_ref():
    ref = dict(
        pred=pd.read_csv(os.path.join(REF, "predictions.csv")),
        pset=pd.read_csv(os.path.join(REF, "property_sets.csv")),
        eff=pd.read_csv(os.path.join(REF, "efflux_expected.csv")),
        water=pd.read_csv(os.path.join(REF, "predicted_water_CH08_a09_water.csv")).set_index("Re"),
    )
    return ref


def _match(df, phi_t, phi_a, family=None):
    m = (np.isclose(df.phi_tio2_pct, phi_t * 100)) & (np.isclose(df.phi_ash_pct, phi_a * 100))
    if family is not None:
        m &= (df.family == family)
    return df[m]


T_TABLE = {1: 12.71, 2: 4.30, 3: 3.18, 4: 2.78, 5: 2.57, 6: 2.45, 7: 2.36, 8: 2.31, 9: 2.26, 10: 2.23}


def efflux_for(inp, ses, sc, ref):
    E = inp["efflux"]
    e = E[E.session == ses]
    if e.empty:
        return None
    r = e.iloc[0]
    tw = np.array([r.water_s_1, r.water_s_2, r.water_s_3], float)
    tb = np.array([r.batch_s_1, r.batch_s_2, r.batch_s_3], float)
    tw, tb = tw[~np.isnan(tw)], tb[~np.isnan(tb)]
    if len(tw) < 1 or len(tb) < 1:
        return None
    ratio_t = tb.mean() / tw.mean()
    if pd.notna(sc["dens_w"]) and pd.notna(sc["dens_f"]):
        rho_ratio, rho_src = sc["dens_f"] / sc["dens_w"], "measured densities"
    else:
        from core import rho_rhocp
        rn, _ = rho_rhocp(22.0, 22.0, sc["phi_t"], sc["phi_a"], sc["parts"])
        rho_ratio, rho_src = rn / rho_w(22.0), "mixing rule at 22 C (densities not typed)"
    mu_r = ratio_t * rho_ratio
    out = dict(time_ratio=ratio_t, rho_ratio=rho_ratio, rho_src=rho_src, mu_r=mu_r, n_water=len(tw), n_batch=len(tb),
              T_diff=float(r.T_batch_C - r.T_water_C) if pd.notna(r.T_batch_C) and pd.notna(r.T_water_C) else float("nan"),
              row=int(r._row))
    if len(tw) >= 2 and len(tb) >= 2:
        se = math.sqrt((tb.std(ddof=1) ** 2 / len(tb)) / tb.mean() ** 2 + (tw.std(ddof=1) ** 2 / len(tw)) / tw.mean() ** 2)
        dof = len(tw) + len(tb) - 2
        out["time_ratio_U95"] = T_TABLE.get(dof, 2.0) * se * ratio_t
        out["time_ratio_U_note"] = f"t = {T_TABLE.get(dof, 2.0)} for {dof} degrees of freedom"
    else:
        out["time_ratio_U95"] = float("nan")
        out["time_ratio_U_note"] = "single timings: no scatter"
    ex = _match(ref["eff"], sc["phi_t"], sc["phi_a"])
    ex = ex[ex.family == {"TiO2": "TiO2", "PalmAsh": "PalmAsh", "Hybrid": "Hybrid"}[sc["fluid"]]]
    if len(ex):
        x = ex.iloc[0]
        out.update(expect_A=x.expect_set_A, expect_B=x.expect_set_B, expect_Bc=x.expect_set_B_clumped)
        dA = abs(ratio_t - x.expect_set_A) if pd.notna(x.expect_set_A) else float("nan")
        dB = abs(ratio_t - x.expect_set_B) if pd.notna(x.expect_set_B) else float("nan")
        out["closer_set"] = ("A" if dA < dB else "B") if (dA == dA and dB == dB) else "n/a"
    return out


def reduce_campaign(inp, rec, synthetic=False):
    """rec: the corrections record (a dict). Nothing in it is changed here."""
    parts = particles()
    ref = _load_ref()
    caltab = cal_table(inp["calibration"])
    S, B = inp["sessions"], inp["blocks"]
    flows_w = rec["flows"]
    limit = rec["limit_K"] if rec["limit_K"] is not None else float("nan")
    qloss = {int(k): v["Q_loss"] for k, v in flows_w.items()}
    Vw = {int(k): v["V"] for k, v in flows_w.items()}
    res = dict(sessions={}, notes=[], ref=ref)
    # ---- reduce every session's blocks
    ctxs = []
    for _, srow in S.sort_values("session").iterrows():
        sc = session_context(srow, caltab, parts, inp.get("iso_record"))
        session_gates(sc)
        ses = sc["session"]
        bs = B[B.session == ses]
        if bs.empty:
            res["notes"].append(f"session {ses} ({sc['fluid']}): no rows in blocks.csv")
            continue
        dc, dw = set_offsets(sc, limit, rec.get("offset_rule", "always"))
        sc["applied_dc"], sc["applied_dw"] = dc, dw
        if ses == 1:
            tgt, typed = (lambda Re, bt: nominal_flow(Re)), True
        else:
            tgt, typed = (lambda Re, bt: Vw.get(1200 if bt != "MAIN" else Re)), False

        def reduce_session(dc_, dw_):
            df = reduce_blocks(bs, sc, 0.0 if sc["probe_off_applied"] else dc_, 0.0 if sc["probe_off_applied"] else dw_, tgt, typed_first=typed)
            df["gflags"] = gates_nonenergy(df)
            df["eps_c"] = gates_energy(df, lambda re_: qloss.get(re_))
            for i, o in df.iterrows():
                if o["eps_c"] == o["eps_c"] and o["eps_c"] > RULES["eps_c_limit"]:
                    df.at[i, "gflags"] = list(o["gflags"]) + ["ENERGY"]
                elif o["eps_c"] != o["eps_c"] and not o.get("incomplete") and int(o["Re_target"]) not in qloss:
                    df.at[i, "gflags"] = list(df.at[i, "gflags"]) + ["NO_WATER_LOSS_AT_THIS_FLOW"]
            return df, df[df.gflags.apply(len) == 0]

        df, incl = reduce_session(dc, dw)
        if sc["offset_mode"] == "fallback":
            # no isothermal reading: the threshold rule, on the water bracket's drift in dT_c (the only offset evidence left)
            f12 = flows_w.get("1200")
            g = incl[incl.block_type == "BR_OPEN"]
            if f12 is not None and not g.empty and limit == limit:
                m_ = f12["m_dTc"] if f12["m_dTc"] is not None else -0.85
                drift0 = float(g.dTc.mean()) * (f12["V"] / float(g.V.mean())) ** m_ - f12["dTc"]
                if abs(drift0) > limit:
                    dc = drift0
                    sc["applied_dc"] = dc
                    df, incl = reduce_session(dc, dw)
            res["notes"].append(f"session {ses} ({sc['fluid']}): no isothermal reading; the threshold rule was used on the bracket drift "
                                f"(applied {1000 * dc:+.0f} mK to dT_c) and the band uses a drift from the neighbouring sessions")
        # session-level gates that exclude the whole session
        sess_fail = [k for k, v in sc["gates"].items() if v is False and k in ("ICE", "ISO4")]
        if sess_fail and ses != 1:
            df["gflags"] = df["gflags"].apply(lambda f: list(f) + ["SESSION_" + "_".join(sess_fail)])
        elif sess_fail and ses == 1:
            res["notes"].append("session 1 failed " + ",".join(sess_fail) + ": Table 4.4 step 1 says no data that day; "
                                "the corrections record was computed from it all the same and is flagged")
        incl = df[df.gflags.apply(len) == 0]
        sc["df"], sc["incl"] = df, incl
        sc["agg"] = aggregate(incl) if len(incl) else pd.DataFrame()
        ctxs.append(sc)
        res["sessions"][ses] = sc
    # ---- pooled scatter over every accepted condition, drift between sessions
    allincl = pd.concat([c["incl"] for c in ctxs if len(c["incl"])], ignore_index=True)
    s_all, dof_all, per_all = pooled_s(allincl)
    session_sigma_d(ctxs)
    res.update(s_pooled=s_all, s_dof=dof_all, limit=limit)
    # ---- bracket checks against session 1
    f1200 = flows_w.get("1200")
    for sc in ctxs:
        sc["bracket"] = []
        if sc["session"] == 1 or f1200 is None:
            continue
        for bt in ("BR_OPEN", "BR_CLOSE"):
            g = sc["incl"][sc["incl"].block_type == bt]
            if g.empty:
                continue
            V_br, dTc_br = float(g.V.mean()), float(g.dTc.mean())
            m = f1200["m_dTc"] if f1200["m_dTc"] is not None else -0.85
            ref_dTc = dTc_br * (f1200["V"] / V_br) ** m          # referred to session 1's flow, water's slope
            drift = ref_dTc - f1200["dTc"]
            ok = abs(drift) <= limit if limit == limit else None
            sc["bracket"].append(dict(type=bt, N=len(g), V=V_br, dTc=dTc_br, dTc_ref=ref_dTc, drift_K=drift, ok=ok,
                                      rows=f"{int(g.file_row.min())}-{int(g.file_row.max())}"))
    # ---- conditions with Nu sets, C, absolute U; ratios for suspension sessions
    for sc in ctxs:
        ses, fl = sc["session"], sc["fluid"]
        agg = sc["agg"]
        sc["cond"], sc["ratio"], sc["band"], sc["effl"], sc["bands"] = None, None, None, None, None
        if agg.empty:
            continue
        a = agg[agg.block_type == "MAIN"].sort_values("Re_target").reset_index(drop=True)
        if a.empty:
            continue
        eff = efflux_for(inp, ses, sc, ref) if fl != "Water" else None
        sc["effl"] = eff
        sets = {}
        if fl != "Water":
            ps = _match(ref["pset"], sc["phi_t"], sc["phi_a"])
            ps = ps[ps.family == fl]
            sets = {r.set: float(r.k_ratio_22C) for _, r in ps.iterrows()}
        sc["sets"] = sets
        rows = []
        for _, r in a.iterrows():
            re_ = int(r.Re_target)
            c = dict(session=ses, fluid=fl, Re_target=re_, N=int(r.N), V=r.V, mdot=r.mdot, Tb=r.Tb, T1=r.T1, T2=r.T2, T3=r.T3,
                     T4=r.T4, TW=r.TW, dTc=r.dTc, dTw=r.dTw, Qc=r.Qc, Qh=r.Qh, r=r.r, eps_EB=r.eps_EB, QhQc=r.QhQc,
                     h=r.h, sd_h=r.sd_h, dTlm=r.dTlm, U_lm=r.U_lm, e_flow=r.e_flow, flow_basis=r.flow_basis,
                     T_sample=r.T_sample, T4_minus_Tsample=r.T4_minus_Tsample, file_rows=r.file_rows, lam=r.lam)
            fw = flows_w.get(str(re_))
            Cc = fw["C"] if fw else float("nan")
            Ch = fw["C_hausen"] if fw else float("nan")
            c["C"], c["C_hausen"] = Cc, Ch
            c["h_C"] = r.h * Cc
            if fl == "Water":
                c["Nu"], c["Nu_C"], c["Nu_set"] = r.Nu_k_water, r.Nu_k_water * Cc, "water k"
                c["Re"], c["Pr"] = r.Re_k_water, r.Pr_w
                c["Nu_hausen_corr"] = r.Nu_k_water * Ch
            else:
                for sname, kr in sets.items():
                    nu = r.h * D_I / (kr * k_w(r.Tb))
                    c[f"Nu_{sname}"], c[f"Nu_C_{sname}"] = nu, nu * Cc
                if eff:
                    mu_nf = eff["mu_r"] * mu_w(r.Tb)
                    c["Re"] = 4 * r.mdot / (math.pi * D_I * mu_nf)
                    for sname, kr in sets.items():
                        c[f"Pr_{sname}"] = mu_nf * r.cp_nf / (kr * k_w(r.Tb))
                else:
                    c["Re"] = float("nan")
            nN = r.N
            uh, un = abs_unc(r.dTc, r.dTw, s_all, nN, r.e_flow, k_pct=(RULES["k_water"] if fl == "Water" else math.hypot(RULES["k_water"], RULES["k_susp"])))
            c["U_h_pct"], c["U_Nu_pct"] = uh, un
            rows.append(c)
        cond = pd.DataFrame(rows)
        sc["cond"] = cond
        # ---- the ratio, (4.21) to (4.23)
        if fl == "Water":
            continue
        rr = []
        Rev = [int(x) for x in cond.Re_target if str(int(x)) in flows_w]
        if not Rev:
            continue
        hn = cond.set_index("Re_target")
        nn_slope = slope_ln(cond.h.values, cond.mdot.values) if len(cond) >= 2 else np.full(len(cond), np.nan)
        nn = dict(zip(cond.Re_target.astype(int), nn_slope))
        for re_ in Rev:
            w = flows_w[str(re_)]
            h_nf, V_nf, m_nf = float(hn.loc[re_, "h"]), float(hn.loc[re_, "V"]), float(hn.loc[re_, "mdot"])
            n_ = w["n"] if w["n"] is not None else float("nan")
            hw_at = w["h"] * (V_nf / w["V"]) ** n_ if n_ == n_ else float("nan")     # (4.21)
            R = h_nf / hw_at                                                         # (4.22)
            Rraw = h_nf / w["h"]
            d = (R - 1) * 100.0                                                      # (4.23)
            dr = (Rraw - 1) * 100.0
            nne = nn.get(re_, float("nan"))
            h_eqm = h_nf * (w["mdot"] / m_nf) ** nne if nne == nne else float("nan")
            deq = (h_eqm / w["h"] - 1) * 100.0 if h_eqm == h_eqm else float("nan")
            rr.append(dict(session=ses, fluid=fl, Re_target=re_, V_nf=V_nf, V_w=w["V"], flow_gap_pct=(V_nf / w["V"] - 1) * 100,
                           n_water=n_, h_nf=h_nf, h_w=w["h"], h_w_at_Vnf=hw_at, R=R, dh_pct=d, R_no421=Rraw, dh_no421_pct=dr,
                           dh_equal_mass_pct=deq, N_nf=int(hn.loc[re_, "N"]), N_w=w["N"], e_nf=float(hn.loc[re_, "e_flow"]),
                           e_w=w["e_flow"], dTc_w=w["dTc"], dTw_w=w["dTw"]))
        ratio = pd.DataFrame(rr).sort_values("Re_target").reset_index(drop=True)
        sc["ratio"] = ratio
        mean_dh = float(ratio.dh_pct.mean())
        sc["band"] = dict(mean_dh=mean_dh, mean_dh_no421=float(ratio.dh_no421_pct.mean()),
                          mean_dh_equal_mass=float(ratio.dh_equal_mass_pct.mean()), n_flows=len(ratio))
        # ---- two named bands per fluid, each under property set A and set B separately (never merged)
        #  (1) the smallest change from water the rig can resolve: (4.24)-(4.27), measured ratio alone
        #  (2) the band for comparison with a prediction: the same with U_k added in quadrature
        Rev_arr = ratio.Re_target.values
        parts_list = []
        if sc["phi_t"] > 0:
            parts_list.append((sc["phi_t"], *parts["TiO2"]))
        if sc["phi_a"] > 0:
            parts_list.append((sc["phi_a"], *parts["Ash"]))
        Uprop = prop_term(parts_list)
        n_mean = float(np.nanmean([flows_w[k]["n"] for k in flows_w if flows_w[k]["n"] is not None]))
        Utemp = temp_term(n_mean)
        tw400 = flows_w.get("400", {}).get("TW")
        regime = "no-gravity"
        if tw400 is not None and 400 in ref["water"].index:
            pa_, pb_ = float(ref["water"].loc[400].T_od_090_C), float(ref["water"].loc[400].est_T_od_C)
            regime = "self-mixing" if abs(tw400 - pb_) < abs(tw400 - pa_) else "no-gravity"
        res["annulus_regime"] = regime
        bp = pd.read_csv(os.path.join(REF, "band_planning.csv"))
        bp = _match(bp, sc["phi_t"], sc["phi_a"], fl)
        pr_all = _match(ref["pred"], sc["phi_t"], sc["phi_a"])
        pr_all = pr_all[pr_all.family == fl]
        bands = {}
        for st in ("A", "B"):
            bb = bp[(bp.set == st) & (bp.regime == regime)]
            if bb.empty:
                Ubias, bsrc = RULES["U_bias"], "planned bound 0.15 % (no planning row for this loading)"
            else:
                Ubias, bsrc = float(bb.U_bias_pct.iloc[0]), f"planning value, {regime}"
            KT, ksrc = uk_per_flow(sets.get("A"), sets.get("B"), Rev_arr)
            kw = dict(Ubias=Ubias, Uprop=Uprop, Utemp=Utemp, KT=KT)
            bt = band_terms(ratio.dTc_w, ratio.dTw_w, ratio.n_water, ratio.N_nf, ratio.N_w, ratio.e_nf, ratio.e_w,
                            s_all, sc["sigma_d_i"], Rev_arr, **kw)
            bt430 = band_terms(ratio.dTc_w, ratio.dTw_w, ratio.n_water, ratio.N_nf, ratio.N_w, ratio.e_nf, ratio.e_w,
                               s_all, sc["sigma_d_i"], Rev_arr, t=RULES["t95_single"], **kw)
            # prediction rows of this set only
            cmp_rows = []
            for _, p in pr_all[pr_all.set == st].iterrows():
                diff = mean_dh - float(p.mean5)
                cmp_rows.append(dict(set=p.set, variant=p.variant if isinstance(p.variant, str) else "", status=p.status,
                                     pred=float(p.mean5), diff=diff, within=bool(abs(diff) <= bt["Ucomp"]), source=p.source,
                                     per_flow={int(k.replace("Re", "")): float(p[k]) for k in ("Re400", "Re800", "Re1200", "Re1600", "Re2000")}))
            U = bt["Ucomp"]
            if not cmp_rows:
                verdict = dict(text=f"no set {st} prediction on file for this loading", amount=float("nan"), kind="none")
            else:
                lo, hi = min(c["pred"] for c in cmp_rows), max(c["pred"] for c in cmp_rows)
                hit = [c for c in cmp_rows if c["within"]]
                if hit:
                    verdict = dict(text=f"within the band of set {st}", amount=0.0, kind="within")
                elif mean_dh > hi + U:
                    verdict = dict(text=f"above set {st}", amount=mean_dh - hi, kind="above")
                elif mean_dh < lo - U:
                    verdict = dict(text=f"below set {st}", amount=lo - mean_dh, kind="below")
                else:
                    verdict = dict(text=f"between the set {st} variants, outside the band of each", amount=min(abs(c["diff"]) for c in cmp_rows), kind="between")
            bands[st] = dict(bt, Ubias=Ubias, Ubias_src=bsrc, Uprop=Uprop, Utemp=Utemp, Uk_src=ksrc, KT=KT, t=RULES["t95"],
                             Umean_t430=bt430["Umean"], Ucomp_t430=bt430["Ucomp"],
                             resolved=bool(abs(mean_dh) > bt["Umean"]), margin=abs(mean_dh) / bt["Umean"],
                             pred_rows=cmp_rows, verdict=verdict)
        sc["bands"] = bands
        stA = bands["A"]
        for k_ in ("Urand", "Uflow", "Udrift"):
            ratio["%s_A" % k_] = stA[k_]
        ratio["U_total_A"], ratio["U_total_with_k_A"] = stA["Ui"], stA["Ui_comp"]
        ratio["U_total_B"], ratio["U_total_with_k_B"] = bands["B"]["Ui"], bands["B"]["Ui_comp"]
    # ---- the hybrid against the mean of its two parents
    byfl = {c["fluid"]: c for c in ctxs if c.get("ratio") is not None}
    if all(k in byfl for k in ("Hybrid", "TiO2", "PalmAsh")):
        H, T, A = (byfl[k] for k in ("Hybrid", "TiO2", "PalmAsh"))
        m = H["ratio"].merge(T["ratio"][["Re_target", "dh_pct"]], on="Re_target", suffixes=("", "_t")).merge(
            A["ratio"][["Re_target", "dh_pct"]].rename(columns={"dh_pct": "dh_pct_a"}), on="Re_target")
        diff = m.dh_pct - 0.5 * (m.dh_pct_t + m.dh_pct_a)
        U = math.sqrt(H["bands"]["A"]["Umean"] ** 2 + 0.25 * (T["bands"]["A"]["Umean"] ** 2 + A["bands"]["A"]["Umean"] ** 2))
        res["hybrid_vs_parents"] = dict(per_flow=dict(zip(m.Re_target.astype(int), diff)), mean=float(diff.mean()), U=U,
                                        within=bool(abs(diff.mean()) <= U),
                                        note="band by quadrature of the three Umean values; conservative, since the water reference is shared")
    return res
