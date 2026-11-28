"""SYNTHETIC campaign built from the frozen predictions, with noise at the stated uncertainties.

Nothing here is a measurement. Files written carry SYNTHETIC in their names (analysis/synthetic/SYNTHETIC_*.csv).

Truth model
  Water: the five solved points of Table P-2 (reference/predicted_water_CH08_a09_water.csv: cold rise and wall-minus-bulk
         difference against flow), joined in ln-ln by a 4th-degree polynomial; Q, h and T2 follow from the same equations as the
         pipeline (4.5), (4.8), (4.9), with the foam loss 16.4 W on the hot side.
  Fluid: its true change in h at equal flow is the prediction mean of the chosen set at each flow (TiO2 2 %, set B dispersed, solved;
         palm ash 2 %, set B, estimate; hybrid 1+1 %, set A, estimate). The duty changes by kappa_i x that change, kappa_i taken from the
         solved TiO2 2 % rows of Annex A (duty / h). The cold rise and the wall difference then follow from Q and h.
Noise
  channel scatter between blocks sigma = s/sqrt(2), s = 0.05 K (the low end of the planned 0.05 to 0.15 K; build_frames takes s_block to change it); probe offset between sessions
  20 mK (1 sigma); calibration points read to 0.05 K; flow reading 1 % at 95 % (0.5 % 1 sigma); flow set within 2 % of water's.
  One deliberate fault: session 4 (hybrid) has TC-4 reading +0.15 K high, which the isothermal check must find and Equation (4.28) remove.
"""
import math
import os

import numpy as np
import pandas as pd

from core import REF, rho_rhocp
from props import A_I, R_WALL, cp_w, rho_w
from schema import ISO_RECORD_COLS, BLOCK_COLS, CAL_COLS, CHANNELS, EFFLUX_COLS, SESSION_COLS

A_TRUE = dict(TC1=0.42, TC2=-0.31, TC3=0.18, TC4=0.55, TCW=-0.12)
G_TRUE = dict(TC1=1.0134, TC2=0.9962, TC3=1.0051, TC4=1.0089, TCW=0.9975)
P_KPA = 101.1
S_BLOCK = 0.05            # K, s of a difference of two channels
SIG_D = 0.020             # K, offset between sessions, 1 sigma
SIG_CAL = 0.03            # K, one calibration point
SIG_FLOW = 0.005          # 1 sigma of one flow reading (1 % at 95 %)
QLOSS = 16.4
KAPPA = np.array([1.05 / 3.99, 0.95 / 3.70, 0.86 / 3.54, 0.80 / 3.45, 0.75 / 3.40])
FLUIDS = [  # session, fluid, phi_t %, phi_ash %, prediction (family, set, variant), efflux truth ratio
    (2, "TiO2", 2.0, 0.0, ("TiO2", "B", "dispersed"), 0.9876),
    (3, "PalmAsh", 0.0, 2.0, ("PalmAsh", "B", ""), 1.2052),
    (4, "Hybrid", 1.0, 1.0, ("Hybrid", "A", ""), 1.2011),
]
FLOWS = [400, 800, 1200, 1600, 2000]


class Water:
    def __init__(self):
        W = pd.read_csv(os.path.join(REF, "predicted_water_CH08_a09_water.csv"))
        self.V = W.cold_L_min.values
        lv = np.log(self.V)
        self.cT = np.polyfit(lv, np.log(W.dT_c.values), 4)
        self.cW = np.polyfit(lv, np.log(W.dT_wall_bulk_tc.values), 4)

    def dTc(self, V):
        return math.exp(np.polyval(self.cT, math.log(V)))

    def dTw(self, V):
        return math.exp(np.polyval(self.cW, math.log(V)))


def state(Wt, V, phi_t, phi_a, parts, dh=0.0, kappa=0.0, Vh=1.83):
    """True state of the rig at cold flow V (L/min, at the sample temperature) for water (dh = 0) or a fluid with a true change dh (fraction)."""
    dTc_w, dTw_w = Wt.dTc(V), Wt.dTw(V)
    Tb = 22 + dTc_w / 2
    T4 = 22 + dTc_w
    _, rcp_w = rho_rhocp(T4, Tb, 0, 0, parts)
    Qw = V / 60000 * rcp_w * dTc_w
    hw = Qw / (A_I * (dTw_w - Qw * R_WALL))
    Q = Qw * (1 + kappa * dh)
    h = hw * (1 + dh)
    dTc = dTc_w
    for _ in range(8):
        T4 = 22 + dTc
        Tb = 22 + dTc / 2
        _, rcp = rho_rhocp(T4, Tb, phi_t, phi_a, parts)
        dTc = Q / (V / 60000 * rcp)
    dTw = Q / (A_I * h) + Q * R_WALL
    T4, Tb = 22 + dTc, 22 + dTc / 2
    T1 = 55.0
    Qh = Q + QLOSS
    mh = rho_w(T1) * Vh / 60000
    T2 = T1 - Qh / (mh * cp_w(T1 - 1.0))
    for _ in range(3):
        T2 = T1 - Qh / (mh * cp_w(0.5 * (T1 + T2)))
    return dict(T1=T1, T2=T2, T3=22.0, T4=T4, TW=Tb + dTw, Ts=T4, V=V, Q=Q, h=h, hw=hw, Vh=Vh)


def to_raw(T, ch, off):
    return T / G_TRUE[ch] + A_TRUE[ch] + off


def build_frames(rng, s_block=S_BLOCK, sigma_d=SIG_D, fault=True, reps_1200=10, iso_noise=0.015, drop_iso=(), ice_end=True, iso_record=True, iso_sample_sd=0.04, iso_rho=0.6, dh_scale=1.0, flow_sigma=0.005, n_iso=60):
    from core import particles
    parts = particles()
    Wt = Water()
    pred = pd.read_csv(os.path.join(REF, "predictions.csv"))
    sig = s_block / math.sqrt(2.0)

    # calibration
    cal = []
    for ch in CHANNELS:
        a_read = A_TRUE[ch] + rng.normal(0, SIG_CAL)
        TB = 100 + 0.282 * (P_KPA - 101.325)
        b_read = TB / G_TRUE[ch] + A_TRUE[ch] + rng.normal(0, SIG_CAL)
        cal.append(dict(cal_id="CAL-1", date="SYNTHETIC", operator="SYNTHETIC", channel=ch, probe_serial="SYNTHETIC",
                        T_ice_read_C=round(a_read, 3), T_boil_read_C=round(b_read, 3), P_kPa=P_KPA, notes="SYNTHETIC"))
    sess, blocks, effl, truth, isorec = [], [], [], {}, []
    # session offsets
    all_ses = [(1, "Water", 0.0, 0.0, None, None)] + [(f[0], f[1], f[2], f[3], f[4], f[5]) for f in FLUIDS]
    t_flow_w = {}
    for ses, fl, pt, pa, pr, ex in all_ses:
        off = {ch: rng.normal(0, sigma_d) for ch in CHANNELS}
        if fault and ses == 4:
            off["TC4"] += 0.15
        if iso_record:
            # the logged five minutes of section B: AR(1) noise per probe, sample SD iso_sample_sd, lag-1 autocorrelation iso_rho
            iso, iso_sd = {}, {}
            series = {}
            for ch in CHANNELS:
                x = np.zeros(n_iso)
                x[0] = rng.normal(0, iso_sample_sd)
                for t_ in range(1, n_iso):
                    x[t_] = iso_rho * x[t_ - 1] + math.sqrt(1 - iso_rho ** 2) * rng.normal(0, iso_sample_sd)
                series[ch] = [to_raw(25.0 + v, ch, off[ch]) for v in x]
                iso[ch] = round(float(np.mean(series[ch])), 3)
                iso_sd[ch] = round(float(np.std(series[ch], ddof=1)), 4)
            if ses not in drop_iso:
                for t_ in range(n_iso):
                    isorec.append(dict(session=ses, time=t_ * 5, **{f"{ch}_raw_C": round(series[ch][t_], 3) for ch in CHANNELS}))
        else:
            iso = {ch: round(to_raw(25.0 + rng.normal(0, iso_noise), ch, off[ch]), 3) for ch in CHANNELS}
            iso_sd = {ch: round(iso_noise * math.sqrt(60), 4) for ch in CHANNELS}
        ice = round(to_raw(0.0 + rng.normal(0, 0.005), "TC3", off["TC3"]), 3)
        if ses in drop_iso:
            iso = {ch: None for ch in CHANNELS}
        rho_nf22, _ = rho_rhocp(22.0, 22.0, pt / 100, pa / 100, parts)
        sess.append(dict(session=ses, date="SYNTHETIC", operator="SYNTHETIC", fluid=fl, phi_tio2_pct=pt, phi_ash_pct=pa,
                         batch_id="SYNTHETIC", cal_id="CAL-1", T_amb_C=25.0, sample_point="OUTLET", hot_curve_gain=1.0,
                         hot_curve_offset_L_min=0.0, iso_TC1_raw_C=iso["TC1"], iso_TC2_raw_C=iso["TC2"], iso_TC3_raw_C=iso["TC3"],
                         iso_TC4_raw_C=iso["TC4"], iso_TCW_raw_C=iso["TCW"], ice_check_channel="TC3", ice_check_raw_C=ice,
                         iso_sd_TC1_C=iso_sd["TC1"], iso_sd_TC2_C=iso_sd["TC2"], iso_sd_TC3_C=iso_sd["TC3"], iso_sd_TC4_C=iso_sd["TC4"], iso_sd_TCW_C=iso_sd["TCW"], iso_n_samples=n_iso,
                         ice_check_end_raw_C=(round(to_raw(0.0 + rng.normal(0, 0.005 + 0.0), "TC3", off["TC3"]), 3) if ice_end else None),
                         density_water_g_mL=round(0.9978 + rng.normal(0, 0.0003), 4) if ses > 1 else 0.9978,
                         density_fluid_g_mL=round(rho_nf22 / 1000 + rng.normal(0, 0.0005), 4) if ses > 1 else None,
                         anything_disturbed="NO", not_sonicated="NO", notes="SYNTHETIC"))

        def add_block(bt, re_, rep, st, V_meas_mL, Vtarget):
            raw = {}
            for ch, key in zip(CHANNELS, ("T1", "T2", "T3", "T4", "TW")):
                raw[ch] = round(to_raw(st[key] + rng.normal(0, sig), ch, off[ch]), 3)
            hot = round(st["Vh"] * (1 + rng.normal(0, 0.003)), 4)
            blocks.append(dict(session=ses, block_type=bt, Re_target=re_, rep=rep, time="SYNTHETIC",
                               TC1_raw_C=raw["TC1"], TC2_raw_C=raw["TC2"], TC3_raw_C=raw["TC3"], TC4_raw_C=raw["TC4"], TCW_raw_C=raw["TCW"],
                               rot_cold_start_L_min=None, rot_cold_mid_L_min=None, rot_cold_end_L_min=None,
                               rot_hot_start_L_min=hot, rot_hot_mid_L_min=hot, rot_hot_end_L_min=hot,
                               V_target_L_min=Vtarget, sample_mL=V_meas_mL, sample_time_s=60.0, sample_mass_g=None,
                               sample_T_C=round(st["Ts"] + rng.normal(0, 0.2), 2), operator_verdict="ACCEPT",
                               data_file="SYNTHETIC", notes="SYNTHETIC"))

        nom = dict(zip(FLOWS, Wt.V))
        if ses == 1:
            for i, re_ in enumerate(FLOWS):
                Vtrue = nom[re_] * (1 + rng.normal(0, 0.005))
                Vmeas = Vtrue * (1 + rng.normal(0, SIG_FLOW))
                st = state(Wt, Vtrue, 0, 0, parts)
                t_flow_w[re_] = (Vtrue, Vmeas)
                for rep in range(1, (reps_1200 if re_ == 1200 else 3) + 1):
                    add_block("MAIN", re_, rep, st, round(Vmeas * 1000, 1), round(nom[re_], 3))
            truth["water"] = {str(re_): dict(V=state(Wt, t_flow_w[re_][0], 0, 0, parts)["V"], h=state(Wt, t_flow_w[re_][0], 0, 0, parts)["h"]) for re_ in FLOWS}
            continue
        # bracket before dosing: water at the Re-1200 flow, set to water's measured value
        def bracket(bt):
            Vtrue = t_flow_w[1200][0] * (1 + rng.normal(0, 0.003))
            Vmeas = Vtrue * (1 + rng.normal(0, SIG_FLOW))
            st = state(Wt, Vtrue, 0, 0, parts)
            for rep in range(1, 4):
                add_block(bt, 1200, rep, st, round(Vmeas * 1000, 1), None)
        bracket("BR_OPEN")
        fam, setn, var = pr
        p = pred[(pred.family == fam) & (pred.set == setn) & (np.isclose(pred.phi_tio2_pct, pt)) & (np.isclose(pred.phi_ash_pct, pa))]
        if var:
            p = p[p.variant == var]
        p = p.iloc[0]
        dh_true = dh_scale * np.array([p.Re400, p.Re800, p.Re1200, p.Re1600, p.Re2000]) / 100.0
        truth[fl] = dict(dh_pct=[float(x) * 100 for x in dh_true], mean=float(dh_true.mean() * 100), prediction=f"{fam} set {setn} {var}".strip())
        for i, re_ in enumerate(FLOWS):
            Vw_true, Vw_meas = t_flow_w[re_]
            while True:                                       # the team re-trims until the timed sample is within 1.8 % of water's
                f = rng.normal(0, flow_sigma)
                Vtrue = Vw_true * (1 + f)
                Vmeas = Vtrue * (1 + rng.normal(0, SIG_FLOW))
                if abs(Vmeas / Vw_meas - 1) <= 0.018:
                    break
            st = state(Wt, Vtrue, pt / 100, pa / 100, parts, dh=dh_true[i], kappa=KAPPA[i])
            for rep in range(1, 4):
                add_block("MAIN", re_, rep, st, round(Vmeas * 1000, 1), None)
        if ses == 4:
            bracket("BR_CLOSE")
        tw = 100 * (1 + rng.normal(0, 0.005, 3))
        tb = tw * ex * (1 + rng.normal(0, 0.005, 3))
        effl.append(dict(session=ses, date="SYNTHETIC", T_water_C=22.0, T_batch_C=22.1, water_s_1=round(tw[0], 1), water_s_2=round(tw[1], 1),
                         water_s_3=round(tw[2], 1), batch_s_1=round(tb[0], 1), batch_s_2=round(tb[1], 1), batch_s_3=round(tb[2], 1), notes="SYNTHETIC"))
    frames = dict(calibration=pd.DataFrame(cal, columns=CAL_COLS), sessions=pd.DataFrame(sess, columns=SESSION_COLS),
                  blocks=pd.DataFrame(blocks, columns=BLOCK_COLS), efflux=pd.DataFrame(effl, columns=EFFLUX_COLS),
                  iso_record=pd.DataFrame(isorec, columns=ISO_RECORD_COLS))
    for k, df in frames.items():
        for c in df.columns:
            if c in ("session", "Re_target", "rep") or df[c].dtype == object:
                continue
        df["_row"] = np.arange(len(df)) + 2
    return frames, truth


def as_loaded(frames):
    """Make a dataframe set look exactly like load_inputs() output (numbers as floats, blanks as NaN)."""
    out = {}
    for k, df in frames.items():
        d = df.copy()
        d = d.where(d.notna(), np.nan)
        for c in d.columns:
            if c == "_row":
                continue
            conv = pd.to_numeric(d[c], errors="coerce")
            if conv.notna().sum() == d[c].notna().sum() and d[c].notna().any():
                d[c] = conv
        out[k] = d
    return out


def build_files(folder, seed=20261123):
    import json
    os.makedirs(folder, exist_ok=True)
    rng = np.random.default_rng(seed)
    frames, truth = build_frames(rng)
    for k, df in frames.items():
        df.drop(columns=["_row"]).to_csv(os.path.join(folder, f"SYNTHETIC_{k}.csv"), index=False)
    json.dump(dict(SYNTHETIC=True, seed=seed, truth=truth, note="the values put into SYNTHETIC_*.csv; the pipeline must recover them"),
              open(os.path.join(folder, "SYNTHETIC_truth.json"), "w"), indent=1)
    return truth
