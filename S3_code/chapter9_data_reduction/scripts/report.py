"""Writers: the corrections record, the reduced tables, slots.json and the reduction report."""
import json
import math
import os

import numpy as np
import pandas as pd

from core import RULES
from stages import jf

BANNER = ("SYNTHETIC: this file comes from a synthetic campaign built from the frozen predictions. "
          "It holds no measurement and must never reach the report.")


def pfx(synthetic):
    return "SYNTHETIC_" if synthetic else ""


def f(x, nd=2):
    return "n/a" if x is None or (isinstance(x, float) and x != x) else f"{x:.{nd}f}"


# ----------------------------------------------------------------------------------------- corrections record
def write_corrections(rec, outdir, synthetic):
    p = pfx(synthetic)
    jpath = os.path.join(outdir, f"{p}CORRECTIONS_RECORD.json")
    mpath = os.path.join(outdir, f"{p}CORRECTIONS_RECORD.md")
    rec = dict(rec, synthetic=bool(synthetic))
    with open(jpath, "w") as fh:
        json.dump(rec, fh, indent=1)
    s1 = rec["session1"]
    L = []
    if synthetic:
        L += [f"> **{BANNER}**", ""]
    L += ["# Corrections record: the four corrections of Section 4.11, fixed from the calibration and the water session alone", "",
          f"**Computed:** {rec['time_local']}  ({rec['time_utc']})",
          "",
          "This file is written by the pipeline's `corrections` command from the calibration rows and the session-1 (pure water) rows "
          "only. The `reduce` command refuses to reduce a suspension session until this file exists and the water inputs it was "
          "computed from are unchanged. The time above is the time of the run, so the report can state that the corrections were "
          "fixed before any suspension reading was reduced.", "",
          f"**Inputs hashed (SHA-256):** calibration rows `{rec['input_hash']['calibration'][:16]}…`, session 1 row "
          f"`{rec['input_hash']['session_1'][:16]}…`, session 1 blocks `{rec['input_hash']['blocks_session_1'][:16]}…`", "",
          f"**Offset rule in force:** `{rec.get('offset_rule')}`, set {rec.get('offset_rule_set', 'n/a')}. "
          + ("In every session each bulk probe is set, in kelvin and whatever the size of its offset, to the mean of the four bulk probes at that session's isothermal reading (both pumps running, no heating); there is no detection threshold. The wall thermocouple has its own check." if rec.get('offset_rule') == 'always' else "The earlier threshold rule: an offset is corrected only above the detection limit.")
          + " A session with no isothermal reading falls back to the threshold rule on the water bracket's drift and is flagged. "
          "**Noise of the isothermal reading:** from the exported record, the lag-1 autocorrelation ρ of each probe (clipped at 0), n_eff = n (1 − ρ)/(1 + ρ) and noise = scatter/√n_eff; a record of fewer than 20 readings, or typed mean and scatter with no record, uses the scatter itself with no division (the second case is flagged).", "",
          f"Blocks of session 1: {rec['blocks_included']} of {rec['blocks_total']} pass every gate."
          + (f" Flows missing from the water session: {rec['flows_missing']}." if rec["flows_missing"] else ""), ""]
    # 1. thermocouples
    L += ["## Correction 1: thermocouple offset and gain, Equation (4.2) and Equation (4.28)", "",
          f"Calibration event `{rec['cal_id']}`. T = (T_read − a) G with G = T_B/(T_boil − a).", "",
          "| Channel | Ice reading a, °C | Boiling reading, °C | T_B on the day, °C | Gain G | calibration.csv row |",
          "|---|---:|---:|---:|---:|---:|"]
    for ch, e in rec["cal"].items():
        L.append(f"| {ch} | {e['a']:.3f} | {e['T_boil']:.3f} | {e['TB']:.3f} | {e['G']:.5f} | {e['row']} |")
    L += [""]
    iso = s1["iso"]
    if iso:
        po = s1["probe_off"]
        L += [f"Isothermal check of session 1 after Equation (4.2): "
              + ", ".join(f"{k} {v:.3f} °C" for k, v in iso.items()) + f". Spread of the four probes {s1['iso_spread']:.3f} K "
              f"(limit {RULES['iso_spread']} K), largest deviation from their mean {s1['iso_maxdev']:.3f} K (limit {RULES['iso_dev']} K). "
              "Offset of each probe from the mean of the four: " + ", ".join(f"{k} {1000 * v:+.0f} mK" for k, v in po.items()) + f" (TC-W basis: {s1['wall_basis']}). "
              f"Resulting offsets of the differences: δ_c = T4 − T3 = {1000 * s1['delta_c']:+.0f} mK, δ_w = T_W − (T3 + T4)/2 = {1000 * s1['delta_w']:+.0f} mK. "
              f"Mode applied in session 1: **{s1['offset_mode']}**.", ""]
    else:
        L += ["No isothermal reading typed for session 1: the offsets are unknown and none is applied; session 1 is flagged.", ""]
    if rec["limit_K"] is not None:
        L += [f"Detection limit of the water bracket, from the measured scatter: **{1000 * rec['limit_K']:.0f} mK** "
              f"(flow part {1000 * rec['limit_flow_part_K']:.0f} mK, scatter part {1000 * rec['limit_rand_part_K']:.0f} mK; "
              f"pooled s = {rec['s_pooled']:.4f} K on {rec['s_dof']} degrees of freedom, t = {RULES['t95']}). Under the rule in force it is the pass limit of the "
              "bracket check and the threshold of the fallback, not a threshold for correcting probes.", ""]
    else:
        L += [f"**Detection limit not computable.** {rec['limit_note']}", ""]
    # 2. heat loss
    L += ["## Correction 2: heat loss, measured on water in session 1", "",
          "Q_loss = Q_h − Q_c, mean of the blocks that pass the other gates. Used in the energy gate ε_c of Equation (4.7) only, never in h.", "",
          "| Flow | Blocks | Q_c, W | Q_h, W | Q_loss = Q_h − Q_c, W | r = Q_h/Q_c | raw ε_EB, % | session 1 rows |", "|---|---:|---:|---:|---:|---:|---:|---|"]
    for k, v in rec["flows"].items():
        L.append(f"| Re-{k} | {v['N']} | {v['Qc']:.1f} | {v['Qh']:.1f} | {v['Q_loss']:.1f} | {v['r']:.3f} | {v['eps_EB']:.1f} | {v['rows']} |")
    # 3. flow
    L += ["", "## Correction 3: flow, Equations (4.3) and (4.21)", "",
          "Every flow is the timed sample of the block. Water's own five points give the slope n of ln h on ln V̇ that carries water's h to a "
          "suspension's measured flow.", "",
          "| Flow | Water's measured flow V̇_w, L/min | ṁ, g/s | h, W/m²K | slope n | d ln ΔT_c/d ln V̇ | flow reading error e, % |", "|---|---:|---:|---:|---:|---:|---:|"]
    for k, v in rec["flows"].items():
        L.append(f"| Re-{k} | {v['V']:.4f} | {1000 * v['mdot']:.3f} | {v['h']:.1f} | {f(v['n'], 3)} | {f(v['m_dTc'], 3)} | {v['e_flow']:.1f} |")
    # 4. factor C
    L += ["", "## Correction 4: factor C, Equation (4.29)", "",
          "C_i = Nu_corr,i / Nu_w,meas,i, with Nu_corr = 1.86 λ^0.33 (the form printed by the reference study, Eq. 19) and Hausen beside it, "
          "λ = Re Pr D/L at the measured flow and bulk temperature. C multiplies the absolute Nu (and h) of water and of every suspension at that "
          "flow and divides out of the ratio.", "",
          "| Flow | λ | Nu measured | Nu printed form | C | Nu Hausen | C Hausen |", "|---|---:|---:|---:|---:|---:|---:|"]
    for k, v in rec["flows"].items():
        L.append(f"| Re-{k} | {v['lam']:.2f} | {v['Nu']:.3f} | {v['Nu_corr']:.3f} | {v['C']:.4f} | {v['Nu_hausen']:.3f} | {v['C_hausen']:.4f} |")
    Cs = [v["C"] for v in rec["flows"].values()]
    L += ["", f"Range of C: {min(Cs):.3f} to {max(Cs):.3f}. Section 4.11: a factor outside about 0.8 to 1.2 points to a fault, found before dosing"
          + ("; **THIS RANGE IS OUTSIDE IT**." if (min(Cs) < 0.8 or max(Cs) > 1.2) else "; this range is inside it."), ""]
    if rec["excluded"]:
        L += ["## Session-1 blocks left out", "", "| blocks.csv row | Flow | Gates failed |", "|---|---|---|"]
        for e in rec["excluded"]:
            L.append(f"| {e['file_row']} | Re-{e['Re']} | {', '.join(e['gate_flags'])} |")
        L.append("")
    L += ["## Rules held fixed from here on", "",
          "Gates: ε_c ≤ 10 %, flow within 2 %, r ≤ 1.3 from the Re-800 flow, wall between the bulk temperatures, TC-4 above TC-3 and TC-2 below TC-1. "
          "No factor, offset, property value or discarded point is chosen after a suspension reading is seen.", "",
          "## Open questions", "",
          "1. The detection limit assumes three bracket blocks (N = 3) against the number of session-1 blocks at the Re-1200 flow; "
          "a bracket of another size changes the limit."]
    open(mpath, "w").write("\n".join(L) + "\n")
    return mpath, jpath


# ----------------------------------------------------------------------------------------- slots
class Slots:
    def __init__(self, synthetic):
        self.synth, self.items = synthetic, []

    def add(self, name, value, unit, file, rows, note=""):
        if isinstance(value, (np.floating, np.integer)):
            value = value.item()
        if isinstance(value, float) and value != value:
            value = None
        self.items.append(dict(slot=("SYNTHETIC." if self.synth else "") + name, value=value, unit=unit,
                               source_file=file, source_rows=str(rows), note=note, synthetic=bool(self.synth)))


def fluid_key(sc):
    fl = sc["fluid"]
    if fl == "TiO2":
        return f"tio2_{sc['phi_t'] * 100:g}"
    if fl == "PalmAsh":
        return f"ash_{sc['phi_a'] * 100:g}"
    if fl == "Hybrid":
        return f"hybrid_{sc['phi_t'] * 100:g}_{sc['phi_a'] * 100:g}"
    return "water"


def make_slots(res, rec, synthetic):
    S = Slots(synthetic)
    ref = res["ref"]
    # --- corrections
    S.add("corr.time_local", rec["time_local"], "text", "CORRECTIONS_RECORD.json", "time_local")
    S.add("corr.time_utc", rec["time_utc"], "text", "CORRECTIONS_RECORD.json", "time_utc")
    for ch, e in rec["cal"].items():
        S.add(f"corr.cal.{ch}.a", e["a"], "degC", "calibration.csv", e["row"])
        S.add(f"corr.cal.{ch}.gain", e["G"], "1", "calibration.csv", e["row"])
        S.add(f"corr.cal.{ch}.T_B", e["TB"], "degC", "calibration.csv", e["row"])
    s1 = rec["session1"]
    S.add("corr.iso.delta_c", None if s1["delta_c"] is None else 1000 * s1["delta_c"], "mK", "sessions.csv", "session 1")
    S.add("corr.iso.delta_w", None if s1["delta_w"] is None else 1000 * s1["delta_w"], "mK", "sessions.csv", "session 1")
    S.add("corr.iso.spread", s1["iso_spread"], "K", "sessions.csv", "session 1")
    S.add("corr.s_pooled", rec["s_pooled"], "K", "blocks.csv", "session 1 blocks")
    S.add("corr.limit", None if rec["limit_K"] is None else 1000 * rec["limit_K"], "mK", "blocks.csv", "session 1 blocks")
    for k, v in rec["flows"].items():
        r = f"Re{k}"
        S.add(f"corr.Qloss.{r}", v["Q_loss"], "W", "blocks.csv", v["rows"])
        S.add(f"corr.n.{r}", v["n"], "1", "blocks.csv", v["rows"])
        S.add(f"corr.C.{r}", v["C"], "1", "blocks.csv", v["rows"])
        S.add(f"corr.C_hausen.{r}", v["C_hausen"], "1", "blocks.csv", v["rows"])
        S.add(f"corr.Nu_corr.{r}", v["Nu_corr"], "1", "blocks.csv", v["rows"])
        S.add(f"corr.V_water.{r}", v["V"], "L/min", "blocks.csv", v["rows"])
    # --- global band inputs
    S.add("band.s_pooled", res["s_pooled"], "K", "blocks.csv", "all accepted blocks", f"{res['s_dof']} degrees of freedom")
    S.add("corr.offset_rule", rec.get("offset_rule"), "text", "CORRECTIONS_RECORD.json", "offset_rule")
    S.add("corr.offset_rule_set", rec.get("offset_rule_set"), "text", "CORRECTIONS_RECORD.json", "offset_rule_set")
    # --- sessions
    for ses, sc in res["sessions"].items():
        key = fluid_key(sc)
        sroot = f"{key}"
        g = sc["gates"]
        S.add(f"{sroot}.session.number", ses, "1", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.blocks_included", int(len(sc["incl"])), "1", "blocks.csv", f"session {ses}")
        S.add(f"{sroot}.session.blocks_total", int(len(sc["df"])), "1", "blocks.csv", f"session {ses}")
        S.add(f"{sroot}.session.delta_c", 1000 * sc["delta_c"] if sc["delta_c"] == sc["delta_c"] else None, "mK", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.delta_w", 1000 * sc["delta_w"] if sc["delta_w"] == sc["delta_w"] else None, "mK", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.offset_mode", sc["offset_mode"], "text", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.no_isothermal_flag", bool(sc["no_isothermal"]), "bool", "sessions.csv", sc["row"],
              "true: fallback to the threshold rule on the bracket drift; the chapter says so in one sentence")
        S.add(f"{sroot}.session.drift_basis", sc["drift_basis"], "text", "sessions.csv", sc["row"], "which evidence the drift term of the band used")
        S.add(f"{sroot}.session.iso_noise_case", sc["noise_case"], "text", "sessions.csv / iso_record.csv", sc["row"],
              "how the noise of the isothermal reading was estimated: record with lag-1 autocorrelation, short record, or typed scatter with no division")
        S.add(f"{sroot}.session.sigma_d", None if sc["sigma_d_i"] != sc["sigma_d_i"] else 1000 * sc["sigma_d_i"], "mK", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.ice_change_start_to_end", None if sc.get("ice_change_K") != sc.get("ice_change_K") else 1000 * sc["ice_change_K"], "mK", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.gate_ICE", g["ICE"], "bool", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.gate_ISO4", g["ISO4"], "bool", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.gate_DENSITY", g["DENSITY"], "bool", "sessions.csv", sc["row"])
        S.add(f"{sroot}.session.excess_density", sc["excess_density_kg_m3"], "kg/m3", "sessions.csv", sc["row"])
        for b in sc.get("bracket", []):
            S.add(f"{sroot}.bracket.{b['type']}.drift", 1000 * b["drift_K"], "mK", "blocks.csv", b["rows"])
            S.add(f"{sroot}.bracket.{b['type']}.ok", b["ok"], "bool", "blocks.csv", b["rows"])
        cond = sc.get("cond")
        if cond is None:
            continue
        for _, c in cond.iterrows():
            r = f"Re{int(c.Re_target)}"
            rows = c.file_rows
            for nm, un, col in (("V", "L/min", "V"), ("T4", "degC", "T4"), ("TW", "degC", "TW"), ("Tb", "degC", "Tb"), ("dTc", "K", "dTc"),
                                ("dTw", "K", "dTw"), ("Qc", "W", "Qc"), ("Qh", "W", "Qh"), ("r", "1", "r"), ("eps_EB", "percent", "eps_EB"),
                                ("QhQc", "W", "QhQc"), ("h", "W/m2K", "h"), ("h_C", "W/m2K", "h_C"), ("U_lm", "W/m2K", "U_lm"),
                                ("U_h_pct", "percent", "U_h_pct"), ("T4_minus_Tsample", "K", "T4_minus_Tsample"), ("N", "1", "N")):
                S.add(f"{sroot}.cond.{nm}.{r}", c[col], un, "blocks.csv", f"session {ses} rows {rows}")
            if sc["fluid"] == "Water":
                for nm, col in (("Nu", "Nu"), ("Nu_C", "Nu_C"), ("Re", "Re"), ("Pr", "Pr"), ("U_Nu_pct", "U_Nu_pct")):
                    S.add(f"{sroot}.cond.{nm}.{r}", c[col], "percent" if "U_" in nm else "1", "blocks.csv", f"session {ses} rows {rows}")
            else:
                for sname in sc["sets"]:
                    S.add(f"{sroot}.cond.Nu_set{sname}.{r}", c[f"Nu_{sname}"], "1", "blocks.csv", f"session {ses} rows {rows}", f"property set {sname}")
                    S.add(f"{sroot}.cond.Nu_C_set{sname}.{r}", c[f"Nu_C_{sname}"], "1", "blocks.csv", f"session {ses} rows {rows}")
                    if f"Pr_{sname}" in c:
                        S.add(f"{sroot}.cond.Pr_set{sname}.{r}", c[f"Pr_{sname}"], "1", "blocks.csv", f"session {ses} rows {rows}")
                S.add(f"{sroot}.cond.Re.{r}", c.Re, "1", "blocks.csv + efflux.csv", f"session {ses} rows {rows}")
                S.add(f"{sroot}.cond.U_Nu_pct.{r}", c.U_Nu_pct, "percent", "blocks.csv", f"session {ses} rows {rows}")
        if sc["fluid"] == "Water":
            wp = ref["water"]
            for _, c in cond.iterrows():
                re_ = int(c.Re_target)
                if re_ not in wp.index:
                    continue
                p = wp.loc[re_]
                r = f"Re{re_}"
                nu_pred, nu_sm = float(p.Nu_tc), float(p.Nu_tc * p.est_Nu_rig_ratio)
                S.add(f"water.pred.Nu_nogravity.{r}", nu_pred, "1", "CH08 PREDICTIONS_FOR_THE_RIG.md Table P-2", re_, "frozen")
                S.add(f"water.pred.Nu_selfmix.{r}", nu_sm, "1", "CH08 PREDICTIONS_FOR_THE_RIG.md Table P-3", re_, "estimate, not a CFD result")
                S.add(f"water.pred.h_nogravity.{r}", float(p.h_tc), "W/m2K", "CH08 PREDICTIONS_FOR_THE_RIG.md Table P-2", re_, "frozen")
                S.add(f"water.pred.T4.{r}", float(p.T_out_C), "degC", "CH08 PREDICTIONS_FOR_THE_RIG.md Table P-2", re_, "frozen")
                S.add(f"water.pred.TW_nogravity.{r}", float(p.T_od_090_C), "degC", "CH08 PREDICTIONS_FOR_THE_RIG.md Table P-2", re_, "frozen")
                S.add(f"water.pred.TW_selfmix.{r}", float(p.est_T_od_C), "degC", "CH08 PREDICTIONS_FOR_THE_RIG.md Table P-3", re_, "estimate")
                S.add(f"water.cmp.Nu_over_pred.{r}", float(c.Nu / nu_pred), "1", "blocks.csv + Table P-2", f"session {ses} rows {c.file_rows}")
                S.add(f"water.cmp.Nu_within_band_nogravity.{r}", bool(abs(c.Nu / nu_pred - 1) * 100 <= c.U_Nu_pct), "bool", "blocks.csv + Table P-2", f"session {ses} rows {c.file_rows}")
                S.add(f"water.cmp.Nu_within_band_selfmix.{r}", bool(abs(c.Nu / nu_sm - 1) * 100 <= c.U_Nu_pct), "bool", "blocks.csv + Table P-3", f"session {ses} rows {c.file_rows}")
            lo = cond[cond.Re_target == 400]
            if len(lo) and 400 in wp.index:
                tw, a, b = float(lo.TW.iloc[0]), float(wp.loc[400].T_od_090_C), float(wp.loc[400].est_T_od_C)
                regime = ("the model without gravity holds" if abs(tw - a) <= 3 else "the annulus self-mixes" if abs(tw - b) <= 3
                          else "partly mixed" if a < tw < b else "outside both")
                S.add("water.regime_text", regime, "text", "blocks.csv", f"session {ses} rows {lo.file_rows.iloc[0]}",
                      f"TC-W {tw:.2f} C at the Re-400 flow; {a:.2f} C (no gravity), {b:.1f} C (self-mixing)")
            continue
        # ---- suspension: efflux, ratio, band, comparison
        e = sc.get("effl")
        if e:
            S.add(f"{sroot}.efflux.time_ratio", e["time_ratio"], "1", "efflux.csv", e["row"])
            S.add(f"{sroot}.efflux.time_ratio_U95", e["time_ratio_U95"], "1", "efflux.csv", e["row"], e["time_ratio_U_note"])
            S.add(f"{sroot}.efflux.mu_r", e["mu_r"], "1", "efflux.csv", e["row"], e["rho_src"])
            for nm in ("expect_A", "expect_B", "expect_Bc"):
                if nm in e:
                    S.add(f"{sroot}.efflux.{nm}", e[nm], "1", "reference/efflux_expected.csv", "", "prediction")
            if "closer_set" in e:
                S.add(f"{sroot}.efflux.closer_set", e["closer_set"], "text", "efflux.csv", e["row"])
        ratio, band, bands = sc["ratio"], sc["band"], sc["bands"]
        if ratio is None:
            continue
        for _, r_ in ratio.iterrows():
            r = f"Re{int(r_.Re_target)}"
            src = f"session 1 rows {rec['flows'][str(int(r_.Re_target))]['rows']}; session {ses} rows {cond.set_index('Re_target').loc[int(r_.Re_target), 'file_rows']}"
            for nm, un, col in (("dh", "percent", "dh_pct"), ("dh_no421", "percent", "dh_no421_pct"), ("dh_equal_mass", "percent", "dh_equal_mass_pct"),
                                ("R", "1", "R"), ("flow_gap", "percent", "flow_gap_pct"), ("h_w_at_Vnf", "W/m2K", "h_w_at_Vnf")):
                S.add(f"{sroot}.ratio.{nm}.{r}", r_[col], un, "blocks.csv", src)
            for st in ("A", "B"):
                S.add(f"{sroot}.band.set{st}.U_per_flow.{r}", r_[f"U_total_{st}"], "percent", "blocks.csv", src, "all terms but U_k")
                S.add(f"{sroot}.band.set{st}.U_per_flow_with_k.{r}", r_[f"U_total_with_k_{st}"], "percent", "blocks.csv", src, "with U_k at this flow")
        S.add(f"{sroot}.ratio.dh_mean", band["mean_dh"], "percent", "blocks.csv", f"sessions 1 and {ses}", f"mean of {band['n_flows']} flows")
        S.add(f"{sroot}.ratio.dh_no421_mean", band["mean_dh_no421"], "percent", "blocks.csv", f"sessions 1 and {ses}")
        S.add(f"{sroot}.ratio.dh_equal_mass_mean", band["mean_dh_equal_mass"], "percent", "blocks.csv", f"sessions 1 and {ses}")
        for st, b_ in bands.items():
            pre = f"{sroot}.band.set{st}"
            where = f"sessions 1 and {ses}"
            S.add(f"{pre}.smallest_resolvable_change", b_["Umean"], "percent", "blocks.csv", where,
                  "band 1: Equations (4.24)-(4.27), measured ratio alone, t = 2; U_bias, U_prop, U_temp from the planning values")
            S.add(f"{pre}.band_for_comparison", b_["Ucomp"], "percent", "blocks.csv", where,
                  "band 2: band 1 plus U_k in quadrature, for comparison with a set " + st + " prediction")
            S.add(f"{pre}.U_k_mean", b_["Uk"], "percent", "reference/property_sets.csv", "", b_["Uk_src"])
            S.add(f"{pre}.U_bias", b_["Ubias"], "percent", "reference/band_planning.csv", "", b_["Ubias_src"])
            S.add(f"{pre}.U_prop", b_["Uprop"], "percent", "core.prop_term", "")
            S.add(f"{pre}.U_temp", b_["Utemp"], "percent", "core.temp_term", "")
            S.add(f"{pre}.random_part", b_["Umean_random_part"], "percent", "blocks.csv", where, "scatter, flow and drift terms only")
            S.add(f"{pre}.smallest_resolvable_change_t430", b_["Umean_t430"], "percent", "blocks.csv", where, "t = 4.30, three blocks alone")
            S.add(f"{pre}.band_for_comparison_t430", b_["Ucomp_t430"], "percent", "blocks.csv", where, "t = 4.30")
            S.add(f"{pre}.resolved", b_["resolved"], "bool", "blocks.csv", where, "|mean change| larger than band 1")
            S.add(f"{pre}.resolved_text", "resolved" if b_["resolved"] else "not resolved at this loading", "text", "blocks.csv", where)
            S.add(f"{pre}.margin", b_["margin"], "1", "blocks.csv", where, "|mean change| / band 1")
            for c in b_["pred_rows"]:
                tag = f"{pre}.pred" + (f"_{c['variant']}" if c["variant"] else "")
                S.add(f"{tag}.mean", c["pred"], "percent", c["source"], "", c["status"])
                S.add(f"{tag}.status", c["status"], "text", c["source"], "")
                S.add(f"{tag}.diff", c["diff"], "percent", "blocks.csv + " + c["source"], "")
                S.add(f"{tag}.within_band", c["within"], "bool", "blocks.csv + " + c["source"], "")
            S.add(f"{pre}.verdict_text", b_["verdict"]["text"], "text", "blocks.csv + predictions", "",
                  "verdict of the measured mean against this set's prediction and band 2")
            S.add(f"{pre}.verdict_amount", b_["verdict"]["amount"], "percent", "blocks.csv + predictions", "", "points outside the nearest prediction's band; 0 if within")
    if "hybrid_vs_parents" in res:
        h = res["hybrid_vs_parents"]
        S.add("hybrid.vs_parents.mean_difference", h["mean"], "percent", "blocks.csv", "hybrid, TiO2 and ash sessions")
        S.add("hybrid.vs_parents.U", h["U"], "percent", "blocks.csv", "hybrid, TiO2 and ash sessions", h["note"])
        S.add("hybrid.vs_parents.within", h["within"], "bool", "blocks.csv", "hybrid, TiO2 and ash sessions")
    return S


# ----------------------------------------------------------------------------------------- tables and report
def write_outputs(res, rec, outdir, synthetic):
    p = pfx(synthetic)
    os.makedirs(outdir, exist_ok=True)
    flag = "SYNTHETIC" if synthetic else ""
    blocks = pd.concat([c["df"].assign(gflags=c["df"]["gflags"].apply(lambda x: ";".join(x)), included=c["df"]["gflags"].apply(len) == 0)
                        for c in res["sessions"].values()], ignore_index=True)
    blocks.insert(0, "synthetic_flag", flag)
    blocks.drop(columns=[c for c in ("incomplete",) if c in blocks.columns and False]).to_csv(os.path.join(outdir, f"{p}reduced_blocks.csv"), index=False)
    conds = pd.concat([c["cond"] for c in res["sessions"].values() if c.get("cond") is not None], ignore_index=True)
    conds.insert(0, "synthetic_flag", flag)
    conds.to_csv(os.path.join(outdir, f"{p}reduced_conditions.csv"), index=False)
    rat = [c["ratio"] for c in res["sessions"].values() if c.get("ratio") is not None]
    if rat:
        rr = pd.concat(rat, ignore_index=True)
        rr.insert(0, "synthetic_flag", flag)
        rr.to_csv(os.path.join(outdir, f"{p}ratios.csv"), index=False)
    slots = make_slots(res, rec, synthetic)
    payload = dict(synthetic=bool(synthetic), banner=BANNER if synthetic else "", corrections_time_local=rec["time_local"],
                   corrections_time_utc=rec["time_utc"], n_slots=len(slots.items), slots=jf(slots.items))
    with open(os.path.join(outdir, f"{p}slots.json"), "w") as fh:
        json.dump(payload, fh, indent=1)
    # report
    L = []
    if synthetic:
        L += [f"> **{BANNER}**", ""]
    L += ["# Reduction report", "", f"Corrections fixed: {rec['time_local']}. Pooled scatter s = {res['s_pooled']:.4f} K ({res['s_dof']} dof); "
          f"offset rule {rec.get('offset_rule')} (set {rec.get('offset_rule_set')}); detection limit "
          + (f"{1000 * res['limit']:.0f} mK" if res['limit'] == res['limit'] else "n/a") + ".", ""]
    for n in res["notes"]:
        L.append(f"- {n}")
    L.append("")
    L += ["## Sessions", "", "| Session | Fluid | Blocks in / total | ICE | ISO4 | DENSITY | δ_c, mK | δ_w, mK | Offset mode | σ_d, mK and its basis |", "|---|---|---|---|---|---|---:|---:|---|---|"]
    for ses, sc in res["sessions"].items():
        g = sc["gates"]
        L.append(f"| {ses} | {sc['fluid']} | {len(sc['incl'])} / {len(sc['df'])} | {g['ICE']} | {g['ISO4']} | {g['DENSITY']} | "
                 f"{f(1000 * sc['delta_c'], 0)} | {f(1000 * sc['delta_w'], 0)} | {sc['offset_mode']} | {f(1000 * sc['sigma_d_i'], 0)}; {sc['drift_basis']} |")
    L += ["", "## Brackets against session 1 (corrected, referred to session 1's flow)", "", "| Session | Bracket | Blocks | Drift in ΔT_c, mK | Within the limit |", "|---|---|---:|---:|---|"]
    for ses, sc in res["sessions"].items():
        for b in sc.get("bracket", []):
            L.append(f"| {ses} | {b['type']} | {b['N']} | {1000 * b['drift_K']:+.0f} | {b['ok']} |")
    L += ["", "## Ratio to water at the same measured flow (Equations 4.21 to 4.23)", ""]
    for ses, sc in res["sessions"].items():
        if sc.get("ratio") is None:
            continue
        r, b, bands = sc["ratio"], sc["band"], sc["bands"]
        L += [f"### Session {ses}: {sc['fluid']} ({sc['phi_t'] * 100:g} % TiO2, {sc['phi_a'] * 100:g} % ash)", "",
              "| Flow | Δh, % | without (4.21), % | equal mass, % | flow gap, % | U per flow, set A, % | set B, % |", "|---|---:|---:|---:|---:|---:|---:|"]
        for _, x in r.iterrows():
            L.append(f"| Re-{int(x.Re_target)} | {x.dh_pct:+.2f} | {x.dh_no421_pct:+.2f} | {x.dh_equal_mass_pct:+.2f} | {x.flow_gap_pct:+.2f} | {x.U_total_A:.2f} | {x.U_total_B:.2f} |")
        L += ["", f"Mean of {b['n_flows']} flows: **{b['mean_dh']:+.2f} %**. Annulus regime for the bias term: {res.get('annulus_regime')}.", "",
              "| Set | Smallest change the rig can resolve (band 1), % | Resolved? | Band for comparison with a prediction (band 2), % | Prediction | Verdict |", "|---|---:|---|---:|---|---|"]
        for st, b_ in bands.items():
            pr_txt = "; ".join(f"{c['pred']:+.2f} % {c['variant']} ({c['status']})" for c in b_["pred_rows"]) or "none on file"
            vd = b_["verdict"]
            vt = vd["text"] + (f" by {vd['amount']:.2f} points" if vd.get("kind") in ("above", "below", "between") else "")
            L.append(f"| {st} | {b_['Umean']:.2f} | {'resolved' if b_['resolved'] else 'not resolved at this loading'} | {b_['Ucomp']:.2f} | {pr_txt} | {vt} |")
        L.append("")
    if "hybrid_vs_parents" in res:
        h = res["hybrid_vs_parents"]
        L += [f"Hybrid minus the mean of its two parents: {h['mean']:+.2f} points, band {h['U']:.2f} (within: {h['within']}).", ""]
    bad = blocks[blocks.gflags != ""]
    L += ["## Blocks left out", ""]
    if bad.empty:
        L.append("None.")
    else:
        L += ["| Session | blocks.csv row | Flow | Gates failed |", "|---|---:|---|---|"]
        for _, o in bad.iterrows():
            L.append(f"| {o.session} | {o.file_row} | Re-{o.Re_target} {o.block_type} | {o.gflags} |")
    open(os.path.join(outdir, f"{p}REDUCTION_REPORT.md"), "w").write("\n".join(L) + "\n")
    return slots
