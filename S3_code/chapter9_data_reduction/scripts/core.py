"""Chapter 9 data reduction: Chapter 4's equations by number.

Everything here is a pure function of dataframes, so the same code runs on real input files and on the
synthetic campaign. Equation numbers are those of Chapter 4, Version 2 (DATA_REDUCTION_EQUATIONS.md).
"""
import math
import os
import warnings

warnings.simplefilter("ignore", FutureWarning)

import numpy as np
import pandas as pd

from props import (A_I, D_I, L, R_WALL, boiling_point, cp_w, k_w, lam_param, mu_w, nu_hausen,
                   nu_printed, rho_w)
from schema import BLOCK_COLS, CAL_COLS, CHANNELS, EFFLUX_COLS, FILES, FLOW_RE, OPTIONAL_FILES, SESSION_COLS

REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reference")


class PipelineError(Exception):
    pass


# ----------------------------------------------------------------------------------------- fixed rules
# Chapter 4, Tables 4.5, 4.7, 4.9 and Section 4.10. None of these is chosen after seeing data.
RULES = dict(
    eps_c_limit=10.0,        # %, Equation (4.7) gate
    flow_gate=2.0,           # %, flow within this of the setting / of water's measured flow
    mix_limit=1.3,           # r = Qh/Qc, at the Re-800 flow and above
    ice_limit=0.2,           # K, probe in fresh ice after calibration
    iso_spread=0.4,          # K, four probes, no heat
    iso_dev=0.2,             # K, each probe from the mean of the four
    e_timed=1.0, e_weighed=0.4, e_rotameter=2.0,     # % reading error of one flow (Table 4.5)
    U_bias=0.15, U_prop=0.07, U_temp=0.10,           # % (Section 4.10)
    sigma_d_planned=0.020,   # K, used only until >= 3 sessions have an isothermal reading
    t95=2.0, t95_single=4.30,
    KT={400: 1.00, 800: 0.89, 1200: 0.83, 1600: 0.80, 2000: 0.78},   # % conductivity term, Section 4.10
    dens_excess_frac=0.80,   # measured excess density at least 80 % of phi (rho_p - rho_w), Section 4.3
    wall_pos=1.0, area=0.5, rhocp=0.5, k_water=1.0, k_susp=1.2,
)


# ----------------------------------------------------------------------------------------- reading files
def _num(df, cols, fname):
    for c in cols:
        if c not in df.columns:
            continue
        raw = df[c]
        conv = pd.to_numeric(raw, errors="coerce")
        bad = raw.notna() & conv.isna() & (raw.astype(str).str.strip() != "")
        if bad.any():
            i = bad.idxmax()
            raise PipelineError(f"{fname}: column {c}, file row {i + 2}: '{raw[i]}' is not a number. "
                                f"Type the number only (no unit, no 'N/A'); leave the cell empty if not measured.")
        df[c] = conv
    return df


NUMERIC = {
    "calibration": ["T_ice_read_C", "T_boil_read_C", "P_kPa"],
    "sessions": ["session", "phi_tio2_pct", "phi_ash_pct", "T_amb_C", "hot_curve_gain", "hot_curve_offset_L_min",
                 "iso_TC1_raw_C", "iso_TC2_raw_C", "iso_TC3_raw_C", "iso_TC4_raw_C", "iso_TCW_raw_C",
                 "iso_sd_TC1_C", "iso_sd_TC2_C", "iso_sd_TC3_C", "iso_sd_TC4_C", "iso_sd_TCW_C", "iso_n_samples",
                 "wall_check_TC1_raw_C", "wall_check_TC2_raw_C", "wall_check_TCW_raw_C",
                 "ice_check_raw_C", "ice_check_end_raw_C", "density_water_g_mL", "density_fluid_g_mL"],
    "blocks": ["session", "Re_target", "rep", "TC1_raw_C", "TC2_raw_C", "TC3_raw_C", "TC4_raw_C", "TCW_raw_C",
               "rot_cold_start_L_min", "rot_cold_mid_L_min", "rot_cold_end_L_min",
               "rot_hot_start_L_min", "rot_hot_mid_L_min", "rot_hot_end_L_min",
               "V_target_L_min", "sample_mL", "sample_time_s", "sample_mass_g", "sample_T_C"],
    "iso_record": ["session", "TC1_raw_C", "TC2_raw_C", "TC3_raw_C", "TC4_raw_C", "TCW_raw_C"],
    "efflux": ["session", "T_water_C", "T_batch_C", "water_s_1", "water_s_2", "water_s_3",
               "batch_s_1", "batch_s_2", "batch_s_3"],
}


def load_inputs(folder, prefix=""):
    out = {}
    for k, cols in FILES.items():
        p = os.path.join(folder, f"{prefix}{k}.csv")
        if not os.path.exists(p):
            if k in OPTIONAL_FILES:
                out[k] = pd.DataFrame(columns=cols)
                continue
            raise PipelineError(f"input file missing: {p}. Copy templates/{k}.csv there and fill it "
                                f"(INPUT_FORMAT.md says how).")
        df = pd.read_csv(p, comment="#", skipinitialspace=True, dtype=str, keep_default_na=False)
        df = df.replace(r"^\s*$", np.nan, regex=True)
        miss = [c for c in cols if c not in df.columns]
        if miss:
            raise PipelineError(f"{p}: missing column(s) {miss}. The first line of the file must carry every "
                                f"column of templates/{k}.csv.")
        df = _num(df, NUMERIC[k], os.path.basename(p))
        for c in df.columns:
            if df[c].dtype == object:
                df[c] = df[c].where(df[c].isna(), df[c].astype(str).str.strip())
        df["_row"] = np.arange(len(df)) + 2
        out[k] = df
    return out


def particles():
    p = pd.read_csv(os.path.join(REF, "particles.csv"))
    return {"TiO2": (float(p[p.particle == "TiO2"].rho_p_kg_m3.iloc[0]), float(p[p.particle == "TiO2"].cp_p_J_kgK.iloc[0])),
            "Ash": (float(p[p.particle == "Ash"].rho_p_kg_m3.iloc[0]), float(p[p.particle == "Ash"].cp_p_J_kgK.iloc[0]))}


# ----------------------------------------------------------------------------------------- Equation (4.2)
def cal_table(cal):
    """(4.2): T = (T_read - a) G, G = T_B / (T_boil - a). One entry per (cal_id, channel)."""
    tab = {}
    for _, r in cal.iterrows():
        ch = str(r.channel).strip().upper().replace("TC-", "TC")
        if ch not in CHANNELS:
            raise PipelineError(f"calibration.csv row {r._row}: channel '{r.channel}' is not one of {CHANNELS}")
        for c in ("T_ice_read_C", "T_boil_read_C", "P_kPa"):
            if pd.isna(r[c]):
                raise PipelineError(f"calibration.csv row {r._row} ({ch}): {c} is empty")
        a, tb_read = float(r.T_ice_read_C), float(r.T_boil_read_C)
        TB = boiling_point(float(r.P_kPa))
        if tb_read - a < 50:
            raise PipelineError(f"calibration.csv row {r._row} ({ch}): boiling reading {tb_read} and ice reading {a} are "
                                f"closer than 50 K; check that they are not swapped")
        tab[(str(r.cal_id), ch)] = dict(a=a, T_boil=tb_read, TB=TB, G=TB / (tb_read - a), row=int(r._row))
    return tab


def cal_apply(x, e):
    return (x - e["a"]) * e["G"]


def cal_for_session(caltab, cal_id, fname="sessions.csv"):
    out = {}
    for ch in CHANNELS:
        if (str(cal_id), ch) not in caltab:
            raise PipelineError(f"{fname}: cal_id '{cal_id}' has no calibration row for {ch}. Every one of TC1, TC2, "
                                f"TC3, TC4 and TCW needs its ice and boiling readings (Section 4.4).")
        out[ch] = caltab[(str(cal_id), ch)]
    return out


# ----------------------------------------------------------------------------------------- session context
def iso_noise_from_record(rec_df, sc):
    """Noise of the mean of each probe's isothermal record, K. Rule: lag-1 autocorrelation rho (clipped at 0), n_eff = n (1 - rho)/(1 + rho),
    noise = scatter / sqrt(n_eff); fewer than 20 readings: the scatter itself."""
    out, means, case = {}, {}, "record, autocorrelation-corrected"
    for ch in CHANNELS:
        x = rec_df[f"{ch}_raw_C"].dropna().values.astype(float)
        n = len(x)
        means[ch] = float(x.mean())
        sd = float(x.std(ddof=1)) * sc["cal"][ch]["G"]
        if n < 20:
            out[ch], case = sd, "record with fewer than 20 readings: the scatter itself, no division"
            continue
        d = x - x.mean()
        rho = max(0.0, float(np.sum(d[1:] * d[:-1]) / np.sum(d * d)))
        out[ch] = sd / math.sqrt(n * (1 - rho) / (1 + rho))
    return out, means, case


def session_context(srow, caltab, parts, iso_record=None):
    sc = dict(session=int(srow.session), fluid=str(srow.fluid), row=int(srow._row))
    if sc["fluid"] not in ("Water", "TiO2", "PalmAsh", "Hybrid"):
        raise PipelineError(f"sessions.csv row {srow._row}: fluid '{srow.fluid}' must be Water, TiO2, PalmAsh or Hybrid")
    sc["phi_t"] = float(srow.phi_tio2_pct) / 100.0 if pd.notna(srow.phi_tio2_pct) else 0.0
    sc["phi_a"] = float(srow.phi_ash_pct) / 100.0 if pd.notna(srow.phi_ash_pct) else 0.0
    if sc["fluid"] == "Water" and (sc["phi_t"] or sc["phi_a"]):
        raise PipelineError(f"sessions.csv row {srow._row}: Water with a loading")
    sc["parts"] = parts
    sc["cal"] = cal_for_session(caltab, srow.cal_id)
    sc["cal_id"] = str(srow.cal_id)
    sc["hot_gain"] = float(srow.hot_curve_gain) if pd.notna(srow.hot_curve_gain) else 1.0
    sc["hot_off"] = float(srow.hot_curve_offset_L_min) if pd.notna(srow.hot_curve_offset_L_min) else 0.0
    sc["sample_point"] = str(srow.sample_point).upper() if pd.notna(srow.sample_point) else "UNKNOWN"
    iso_raw = {ch: srow.get(f"iso_{ch}_raw_C") for ch in CHANNELS}
    rec_df = None
    if iso_record is not None and len(iso_record):
        rec_df = iso_record[iso_record.session == sc["session"]]
        if rec_df.empty:
            rec_df = None
    noise_k, noise_case = None, "none"
    if rec_df is not None:
        noise_k, rec_means, noise_case = iso_noise_from_record(rec_df, sc)
        iso_raw = rec_means                           # the mean of the record replaces a typed mean
    sc["have_iso"] = all(pd.notna(v) for v in iso_raw.values())
    sc["probe_off"], sc["probe_off_applied"], sc["wall_basis"], sc["noise_case"] = None, None, "", "none"
    sc["sigma_iso_c"] = sc["sigma_iso_w"] = float("nan")
    if sc["have_iso"]:
        iso = {ch: cal_apply(float(iso_raw[ch]), sc["cal"][ch]) for ch in CHANNELS}
        sc["iso"] = iso
        m4 = float(np.mean([iso[c] for c in ("TC1", "TC2", "TC3", "TC4")]))
        off = {c: iso[c] - m4 for c in ("TC1", "TC2", "TC3", "TC4")}         # each bulk probe to the mean of the four
        wc = [srow.get("wall_check_TC1_raw_C"), srow.get("wall_check_TC2_raw_C"), srow.get("wall_check_TCW_raw_C")]
        if all(pd.notna(v) for v in wc):                                      # the wall's own check, cold pump stopped
            t1 = cal_apply(float(wc[0]), sc["cal"]["TC1"]) - off["TC1"]
            t2 = cal_apply(float(wc[1]), sc["cal"]["TC2"]) - off["TC2"]
            off["TCW"] = cal_apply(float(wc[2]), sc["cal"]["TCW"]) - 0.5 * (t1 + t2)
            sc["wall_basis"] = "wall check: TC-W against the mean of TC-1 and TC-2, cold pump stopped"
        else:                                                                 # fallback: section B reading against the four-probe mean
            off["TCW"] = iso["TCW"] - m4
            sc["wall_basis"] = "section B reading of TC-W against the mean of the four bulk probes"
        sc["probe_off"] = off
        sc["delta_c"] = off["TC4"] - off["TC3"]                               # offset of dT_c, read directly
        sc["delta_w"] = off["TCW"] - 0.5 * (off["TC3"] + off["TC4"])           # offset of T_W - T_b
        sc["delta_h"] = off["TC2"] - off["TC1"]                               # diagnostic only
        four = np.array([iso[c] for c in ("TC1", "TC2", "TC3", "TC4")])
        sc["iso_spread"] = float(four.max() - four.min())
        sc["iso_maxdev"] = float(np.abs(four - four.mean()).max())
        sds = {ch: srow.get(f"iso_sd_{ch}_C") for ch in CHANNELS}
        if noise_k is None and all(pd.notna(v) for v in sds.values()):
            # no record to compute rho from: the typed scatter itself, no division (flagged)
            noise_k = {ch: float(sds[ch]) * sc["cal"][ch]["G"] for ch in CHANNELS}
            noise_case = "typed mean and scatter, no record: the scatter itself, no division (flagged)"
        if noise_k is not None:
            sc["sigma_iso_c"] = math.sqrt(noise_k["TC3"] ** 2 + noise_k["TC4"] ** 2)
            sc["sigma_iso_w"] = math.sqrt(noise_k["TCW"] ** 2 + 0.25 * (noise_k["TC3"] ** 2 + noise_k["TC4"] ** 2))
        sc["noise_case"] = noise_case
    else:
        sc["iso"] = None
        sc["delta_c"] = sc["delta_w"] = sc["delta_h"] = float("nan")
        sc["iso_spread"] = sc["iso_maxdev"] = float("nan")
    # ice check of one probe in fresh ice, after calibration
    if pd.notna(srow.ice_check_raw_C) and pd.notna(srow.ice_check_channel):
        ch = str(srow.ice_check_channel).strip().upper().replace("TC-", "TC")
        sc["ice_check_C"] = cal_apply(float(srow.ice_check_raw_C), sc["cal"][ch])
        sc["ice_change_K"] = (cal_apply(float(srow.ice_check_end_raw_C), sc["cal"][ch]) - sc["ice_check_C"]) if pd.notna(srow.ice_check_end_raw_C) else float("nan")
    else:
        sc["ice_check_C"] = float("nan")
        sc["ice_change_K"] = float("nan")
    sc["dens_w"], sc["dens_f"] = srow.density_water_g_mL, srow.density_fluid_g_mL
    return sc


def session_gates(sc):
    """Table 4.4 step 1 and Section 4.3: the gates that belong to a session, not to a block."""
    g = {}
    g["ICE"] = None if math.isnan(sc["ice_check_C"]) else abs(sc["ice_check_C"]) <= RULES["ice_limit"]
    if math.isnan(sc["iso_spread"]):
        g["ISO4"] = None
    else:
        g["ISO4"] = sc["iso_spread"] <= RULES["iso_spread"] and sc["iso_maxdev"] <= RULES["iso_dev"] + 1e-9
    phi_p = sc["phi_t"] * sc["parts"]["TiO2"][0] + sc["phi_a"] * sc["parts"]["Ash"][0] - (sc["phi_t"] + sc["phi_a"]) * 998.0
    if sc["fluid"] != "Water" and pd.notna(sc["dens_w"]) and pd.notna(sc["dens_f"]):
        exc = (sc["dens_f"] - sc["dens_w"]) * 1000.0
        g["DENSITY"] = exc >= RULES["dens_excess_frac"] * phi_p
        sc["excess_density_kg_m3"] = exc
        sc["excess_expected_kg_m3"] = phi_p
    else:
        g["DENSITY"] = None
        sc["excess_density_kg_m3"] = float("nan")
        sc["excess_expected_kg_m3"] = phi_p if sc["fluid"] != "Water" else float("nan")
    sc["gates"] = g
    return g


# ----------------------------------------------------------------------------------------- Equations (4.3) to (4.11)
def rho_rhocp(Ts, Tb, phi_t, phi_a, parts):
    """(4.6): (rho cp)_nf = (1-phi)(rho cp)_w + sum phi_p (rho cp)_p, mixed by volume; rho_nf by the same rule."""
    rw, cw = rho_w(Ts), cp_w(Tb)
    phi = phi_t + phi_a
    rt, ct = parts["TiO2"]
    ra, ca = parts["Ash"]
    rho_nf = (1 - phi) * rw + phi_t * rt + phi_a * ra
    rcp = (1 - phi) * rw * cw + phi_t * rt * ct + phi_a * ra * ca
    return rho_nf, rcp


def fill_samples(b):
    """A timed sample is taken once per condition; copy it to the other blocks of the condition, and say so."""
    b = b.copy()
    b["flow_filled"] = False
    for (_, _, _), g in b.groupby(["session", "block_type", "Re_target"], dropna=False):
        for c in ("sample_mL", "sample_time_s", "sample_mass_g", "sample_T_C"):
            have = g[c].dropna()
            if len(have) and g[c].isna().any():
                b.loc[g.index[g[c].isna()], c] = have.mean()
                if c == "sample_mL":
                    b.loc[g.index[g[c].isna()], "flow_filled"] = True
    return b


def block_row(r, sc, dc, dw, fixed_target=None):
    """Reduce one logging block. dc, dw are the offsets of (4.28) that are applied (0 when below the limit)."""
    o = dict(session=sc["session"], block_type=r.block_type, Re_target=int(r.Re_target), rep=r.rep,
             fluid_block=("Water" if r.block_type != "MAIN" else sc["fluid"]), file_row=int(r._row))
    T = {}
    for ch in CHANNELS:
        v = r[f"{ch}_raw_C"]
        if pd.isna(v):
            o["incomplete"] = f"{ch}_raw_C empty"
            return o
        T[ch] = cal_apply(float(v), sc["cal"][ch])
        if sc.get("probe_off_applied"):
            T[ch] -= sc["probe_off_applied"].get(ch, 0.0)      # this session's own isothermal correction, in kelvin
    o["incomplete"] = ""
    T1, T2, T3, T4, TW = (T[c] for c in CHANNELS)
    o.update(T1=T1, T2=T2, T3=T3, T4=T4, TW=TW)
    Tb = 0.5 * (T3 + T4)                                                       # (4.8)
    o["Tb"] = Tb
    o["dTc_raw"] = T4 - T3
    o["dTc"] = (T4 - T3) - dc                                                  # (4.28)
    o["dTw"] = (TW - Tb) - dw
    o["dTh"] = T1 - T2
    # fluid for this block: bracket blocks are water whatever the session fluid is
    if r.block_type == "MAIN":
        phi_t, phi_a = sc["phi_t"], sc["phi_a"]
    else:
        phi_t = phi_a = 0.0
    # (4.3) flow
    ts = float(r.sample_time_s) if pd.notna(r.sample_time_s) else 60.0
    Ts_assumed = pd.isna(r.sample_T_C)
    Ts = T3 if Ts_assumed else float(r.sample_T_C)
    o["T_sample"] = Ts
    o["T_sample_assumed_T3"] = bool(Ts_assumed)
    rho_nf, rcp_nf = rho_rhocp(Ts, Tb, phi_t, phi_a, sc["parts"])
    if pd.notna(r.sample_mass_g) and pd.notna(r.sample_mL):
        o["flow_basis"], o["e_flow"] = "WEIGHED", RULES["e_weighed"]
        mdot = float(r.sample_mass_g) / 1000.0 / ts
        V = mdot / rho_nf * 60000.0
        o["density_sample_kg_m3"] = float(r.sample_mass_g) / float(r.sample_mL) * 1000.0
    elif pd.notna(r.sample_mass_g):
        o["flow_basis"], o["e_flow"] = "WEIGHED", RULES["e_weighed"]
        mdot = float(r.sample_mass_g) / 1000.0 / ts
        V = mdot / rho_nf * 60000.0
    elif pd.notna(r.sample_mL):
        o["flow_basis"], o["e_flow"] = "TIMED", RULES["e_timed"]
        V = float(r.sample_mL) / 1000.0 / (ts / 60.0)
        mdot = rho_nf * V / 60000.0
    else:
        rots = [r.rot_cold_start_L_min, r.rot_cold_mid_L_min, r.rot_cold_end_L_min]
        rots = [x for x in rots if pd.notna(x)]
        if not rots:
            o["incomplete"] = "no timed sample and no rotameter reading"
            return o
        o["flow_basis"], o["e_flow"] = "ROTAMETER", RULES["e_rotameter"]
        V = float(np.mean(rots))
        mdot = rho_nf * V / 60000.0
    o.update(V=V, mdot=mdot, rho_nf=rho_nf, rcp_nf=rcp_nf, cp_nf=rcp_nf / rho_nf)
    o["V_flow_filled"] = bool(r.get("flow_filled", False))
    # (4.5) heat rates
    o["Qc"] = V / 60000.0 * rcp_nf * o["dTc"]
    hot = [r.rot_hot_start_L_min, r.rot_hot_mid_L_min, r.rot_hot_end_L_min]
    hot = [x for x in hot if pd.notna(x)]
    if not hot:
        o["incomplete"] = "no hot rotameter reading"
        return o
    Vh = sc["hot_gain"] * float(np.mean(hot)) + sc["hot_off"]
    Th = 0.5 * (T1 + T2)
    mh = rho_w(T1) * Vh / 60000.0
    o.update(Vh=Vh, mdot_h=mh, cp_h=cp_w(Th))
    o["Qh"] = mh * cp_w(Th) * o["dTh"]
    Qc, Qh = o["Qc"], o["Qh"]
    o["QhQc"] = Qh - Qc
    o["r"] = Qh / Qc if Qc != 0 else float("nan")
    o["eps_EB"] = abs(Qh - Qc) / (0.5 * (Qh + Qc)) * 100.0                     # (4.7)
    # (4.8) wall, (4.9) h
    Q = Qc
    o["Q"] = Q
    o["Tw_i_minus_Tb"] = o["dTw"] - Q * R_WALL
    o["h"] = Q / (A_I * o["Tw_i_minus_Tb"]) if o["Tw_i_minus_Tb"] > 0 else float("nan")
    o["k_w_Tb"] = k_w(Tb)
    o["Nu_k_water"] = o["h"] * D_I / o["k_w_Tb"]        # Nu on water's k; a suspension's Nu names its property set later
    o["mu_w_Tb"] = mu_w(Tb)
    o["Re_k_water"] = 4.0 * mdot / (math.pi * D_I * o["mu_w_Tb"])
    o["Pr_w"] = o["mu_w_Tb"] * cp_w(Tb) / o["k_w_Tb"]
    o["lam"] = lam_param(mdot, o["cp_nf"], o["k_w_Tb"])
    # (4.11) log-mean difference cross-check, counter-flow
    d1, d2 = T1 - T4, T2 - T3
    o["dTlm"] = (d2 - d1) / math.log(d2 / d1) if d1 > 0 and d2 > 0 and abs(d2 - d1) > 1e-9 else float("nan")
    o["U_lm"] = Q / (A_I * o["dTlm"]) if o["dTlm"] == o["dTlm"] else float("nan")
    return o


def nominal_flow(Re):
    n = pd.read_csv(os.path.join(REF, "nominal_flows.csv"))
    return float(n[n.Re_target == Re].V_nominal_L_min.iloc[0])


def reduce_blocks(blocks_s, sc, dc, dw, target_of=None, typed_first=True):
    """All blocks of one session, no gates yet. target_of(Re, block_type, row) gives the flow target in L/min."""
    b = fill_samples(blocks_s)
    rows = []
    for _, r in b.iterrows():
        if r.block_type not in ("MAIN", "BR_OPEN", "BR_CLOSE"):
            raise PipelineError(f"blocks.csv row {r._row}: block_type '{r.block_type}' must be MAIN, BR_OPEN or BR_CLOSE")
        if pd.isna(r.Re_target) or int(r.Re_target) not in FLOW_RE:
            raise PipelineError(f"blocks.csv row {r._row}: Re_target must be one of {FLOW_RE}")
        if r.block_type != "MAIN" and int(r.Re_target) != 1200:
            raise PipelineError(f"blocks.csv row {r._row}: a bracket block is at Re_target 1200")
        o = block_row(r, sc, dc, dw)
        o["operator_verdict"] = str(r.operator_verdict).upper() if pd.notna(r.operator_verdict) else ""
        o["time"] = r.time
        o["data_file"] = r.data_file
        tgt = None
        if typed_first and pd.notna(r.V_target_L_min):
            tgt = float(r.V_target_L_min)
        elif target_of is not None:
            tgt = target_of(int(r.Re_target), r.block_type)
        o["V_target"] = tgt
        rows.append(o)
    return pd.DataFrame(rows)


def gates_nonenergy(df):
    """Table 4.7 gates other than energy, plus the stop rules of Table 4.4 step 6."""
    flags = []
    for _, o in df.iterrows():
        f = []
        if o.get("incomplete"):
            f.append("INCOMPLETE")
        else:
            if not (o["T4"] > o["T3"] and o["T2"] < o["T1"]):
                f.append("ORDER")
            if not (o["Tb"] < o["TW"] < 0.5 * (o["T1"] + o["T2"])):
                f.append("WALL")
            if o["V_target"] is not None and pd.notna(o["V_target"]):
                if abs(o["V"] - o["V_target"]) / o["V_target"] * 100.0 > RULES["flow_gate"]:
                    f.append("FLOW")
            if o["Re_target"] >= 800 and o["r"] > RULES["mix_limit"]:
                f.append("MIX")
        if o.get("operator_verdict") == "REJECT":
            f.append("OPERATOR")
        flags.append(f)
    return flags


def gates_energy(df, Qloss_of):
    out = []
    for _, o in df.iterrows():
        ql = Qloss_of(int(o["Re_target"]))
        if o.get("incomplete") or ql is None:
            out.append(float("nan"))
            continue
        out.append(abs(o["Qh"] - o["Qc"] - ql) / (0.5 * (o["Qh"] + o["Qc"])) * 100.0)
    return out


# ----------------------------------------------------------------------------------------- aggregation
def slope_ln(y, x):
    """Local slope of ln y on ln x over the flows present (central differences, np.gradient)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 2:
        return np.full(len(x), np.nan)
    return np.gradient(np.log(y), np.log(x))


def pooled_s(df_incl):
    """s: block scatter of the difference of two channels, T4 - T3, pooled over every condition with two or more blocks."""
    num, dof, per = 0.0, 0, {}
    for key, g in df_incl.groupby(["session", "block_type", "Re_target"]):
        if len(g) >= 2:
            v = float(np.var(g["dTc_raw"].values, ddof=1))
            num += v * (len(g) - 1)
            dof += len(g) - 1
            per[key] = math.sqrt(v)
    return (math.sqrt(num / dof) if dof else float("nan")), dof, per


def aggregate(df_incl):
    rows = []
    for (ses, bt, re_), g in df_incl.groupby(["session", "block_type", "Re_target"]):
        a = dict(session=ses, block_type=bt, Re_target=re_, N=len(g))
        for c in ("V", "mdot", "Tb", "T1", "T2", "T3", "T4", "TW", "dTc", "dTw", "dTh", "Qc", "Qh", "Q", "h",
                  "Nu_k_water", "Re_k_water", "Pr_w", "lam", "r", "eps_EB", "dTlm", "U_lm", "T_sample", "rcp_nf", "rho_nf", "cp_nf"):
            a[c] = float(g[c].mean())
        a["sd_dTc"] = float(g["dTc_raw"].std(ddof=1)) if len(g) > 1 else float("nan")
        a["sd_h"] = float(g["h"].std(ddof=1)) if len(g) > 1 else float("nan")
        a["QhQc"] = float(g["QhQc"].mean())
        a["e_flow"] = float(min(g["e_flow"].max(), 100.0))
        a["flow_basis"] = ",".join(sorted(set(g["flow_basis"])))
        a["weighed_all"] = bool((g["flow_basis"] == "WEIGHED").all())
        a["T4_minus_Tsample"] = float((g["T4"] - g["T_sample"]).mean())
        a["file_rows"] = f"{int(g.file_row.min())}-{int(g.file_row.max())}" if len(g) > 1 else str(int(g.file_row.iloc[0]))
        rows.append(a)
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------- uncertainty, (4.24)-(4.27)
def band_terms(dTc, dTw, n, Nnf, Nw, e_nf, e_w, s, sigma_d, Re, t=None, Ubias=None, Uprop=None, Utemp=None, KT=None):
    """Arrays over the flows present. Returns per-flow terms and the mean-of-flows band, per cent, 95 %."""
    t = RULES["t95"] if t is None else t
    dTc, dTw, n = (np.asarray(v, float) for v in (dTc, dTw, n))
    Nnf, Nw = np.asarray(Nnf, float), np.asarray(Nw, float)
    e_nf, e_w = np.asarray(e_nf, float), np.asarray(e_w, float)
    g = np.sqrt(1.0 / dTc ** 2 + 0.75 / dTw ** 2)
    Urand = 100.0 * t * s * np.sqrt(1.0 / Nnf + 1.0 / Nw) * g                  # (4.24)
    Uflow = (1.0 - n) * np.sqrt(e_nf ** 2 + e_w ** 2)                          # (4.25)
    Udrift = 100.0 * t * sigma_d * g                                           # (4.26)
    Ubias = RULES["U_bias"] if Ubias is None else Ubias
    Uprop = RULES["U_prop"] if Uprop is None else Uprop
    Utemp = RULES["U_temp"] if Utemp is None else Utemp
    com = math.sqrt(Ubias ** 2 + Uprop ** 2 + Utemp ** 2)
    Ui = np.sqrt(Urand ** 2 + Uflow ** 2 + com ** 2 + Udrift ** 2)
    nf = len(dTc)
    drift_mean = (100.0 * t * sigma_d) ** 2 * (np.mean(1.0 / dTc) ** 2 + 0.75 * np.mean(1.0 / dTw) ** 2)
    ind = np.sum(Urand ** 2 + Uflow ** 2) / nf ** 2
    Umean = math.sqrt(ind + com ** 2 + drift_mean)                             # (4.27)
    KT = np.array([RULES["KT"][int(r)] for r in Re]) if KT is None else np.asarray(KT, float)
    Uk = float(np.mean(KT))
    return dict(Urand=Urand, Uflow=Uflow, Udrift=Udrift, Ui=Ui, Ui_comp=np.sqrt(Ui ** 2 + KT ** 2),
                Umean=Umean, Uk=Uk, Ucomp=math.sqrt(Umean ** 2 + Uk ** 2),
                Umean_random_part=math.sqrt(ind + drift_mean))


def abs_unc(dTc, dTw, s, N, e_flow, t=None, k_pct=1.0):
    """Section 4.7: 95 % uncertainty on absolute h (and Nu with k_pct), one flow, N blocks, per cent."""
    t = RULES["t95"] if t is None else t
    bc = 100.0 * 0.2 * math.sqrt(2.0) / dTc
    bw = 100.0 * 0.2 * math.sqrt(1.5) / dTw
    rn = 100.0 * t * s / math.sqrt(N) * math.sqrt(1.0 / dTc ** 2 + 0.75 / dTw ** 2)
    uh = math.sqrt(bc ** 2 + bw ** 2 + rn ** 2 + e_flow ** 2 + RULES["rhocp"] ** 2 + RULES["area"] ** 2 + RULES["wall_pos"] ** 2)
    return uh, math.hypot(uh, k_pct)


def session_sigma_d(ctxs):
    """sigma_d of each session, K, relative to session 1 (feeds Equations 4.26 and 4.27). Sets sc['sigma_d_i'] and sc['drift_basis'].
    1. isothermal noise: the logger scatter of the five minutes, for the session and for session 1;
    2. plus, where the end-of-session ice check exists, the change of the ice reading between start and end (one probe, so x sqrt 2 on dT_c);
    3. a session with no isothermal reading: the RMS of the isothermal differences between neighbouring sessions that have one;
    4. nothing measured at all: the planned 20 mK, said so."""
    by = {c["session"]: c for c in ctxs}
    ref = by.get(1)
    iso_sessions = sorted(c["session"] for c in ctxs if c["have_iso"])
    diffs = []
    for a_, b_ in zip(iso_sessions[:-1], iso_sessions[1:]):
        dc_, dw_ = by[b_]["delta_c"] - by[a_]["delta_c"], by[b_]["delta_w"] - by[a_]["delta_w"]
        diffs.append(math.sqrt(0.5 * (dc_ ** 2 + dw_ ** 2)))
    for c in ctxs:
        c["no_isothermal"] = not c["have_iso"]
        if c["session"] == 1:
            c["sigma_d_i"], c["drift_basis"] = float("nan"), "reference session"
            continue
        if c["have_iso"] and c["sigma_iso_c"] == c["sigma_iso_c"] and ref is not None and ref["sigma_iso_c"] == ref["sigma_iso_c"]:
            sc_ = c["sigma_iso_c"] ** 2 + ref["sigma_iso_c"] ** 2
            sw_ = c["sigma_iso_w"] ** 2 + ref["sigma_iso_w"] ** 2
            basis = "isothermal noise"
            if c.get("ice_change_K") == c.get("ice_change_K"):
                sc_ += 2.0 * c["ice_change_K"] ** 2
                basis = "isothermal noise and the start-to-end change of the ice check"
            c["sigma_d_i"], c["drift_basis"] = math.sqrt(0.5 * (sc_ + sw_)), basis
        elif not c["have_iso"] and diffs:
            c["sigma_d_i"], c["drift_basis"] = float(np.sqrt(np.mean(np.square(diffs)))), "neighbouring sessions' isothermal differences (no isothermal reading in this session)"
        else:
            c["sigma_d_i"], c["drift_basis"] = RULES["sigma_d_planned"], "planned 20 mK (no isothermal noise typed, no neighbouring sessions)"


def detection_limit(s, dTc1200, m_dTc, e_flow, N_br=3, N_1200=10, t=None):
    """Section 4.11: the smallest offset the water bracket can detect, K. m_dTc = d ln(dT_c)/d ln(V) at the Re-1200 flow."""
    t = RULES["t95"] if t is None else t
    flow_part = abs(m_dTc) * e_flow / 100.0 * dTc1200 * math.sqrt(2.0)
    rand_part = t * s * math.sqrt(1.0 / N_br + 1.0 / N_1200)
    return math.hypot(flow_part, rand_part), flow_part, rand_part


# ----------------------------------------------------------------------------------------- terms not from the data
# Ported from REVISION_V3/band_recheck/band_at_2pct.py (that file runs as a script, so its functions are copied, not imported;
# run_tests.py checks the ported values against its printed output).
KT_N = np.array([0.1844, 0.2646, 0.3061, 0.3306, 0.3461])   # slope of ln Nu on ln lambda at the five flows (ANALYSIS/02 s5.4)
RHO_C_W22 = 999.64 * 4181.0


def prop_term(parts):
    """U_prop, per cent. parts = [(phi, rho_p, cp_p)]; c_p,p +/-15 %, rho_p +/-4 %, phi +/-5 %, independent."""
    a = b = 0.0
    for phi, rp, cp in parts:
        r = rp * cp / RHO_C_W22
        a += (100 * phi * r * math.hypot(0.15, 0.04)) ** 2
        b += (100 * 0.05 * phi * abs(1 - r)) ** 2
    return math.sqrt(a + b)


def temp_term(n_mean):
    """U_temp, per cent: inlet within 0.5 K between sessions, h moves with k at fixed flow."""
    return 100 * (1 - n_mean) * (0.0017 / 0.607) * 0.5


def uk_per_flow(kA, kB, Re):
    """U_k = (1 - n_Nu) x sqrt(spread^2 + 1^2), spread = |k_r(A) - k_r(B)| in per cent; printed values if one set is missing."""
    if kA is None or kB is None:
        return np.array([RULES["KT"][int(r)] for r in Re]), "printed per-flow values (a set's k ratio missing)"
    delta = math.hypot(abs(kA - kB) * 100, 1.0)
    idx = {400: 0, 800: 1, 1200: 2, 1600: 3, 2000: 4}
    return np.array([(1 - KT_N[idx[int(r)]]) * delta for r in Re]), f"(1 - n_Nu) x {delta:.3f} %"
