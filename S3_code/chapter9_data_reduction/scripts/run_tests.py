"""The two tests of A02_pipeline_and_tests.md, plus checks of the ported terms. Everything it writes is SYNTHETIC.

  python3 REPORT/CHAPTERS/CH09_EXPERIMENTAL_RESULTS/analysis/scripts/ch09.py test [--reps N]
"""
import json
import math
import os
import sys
import time

import numpy as np
import pandas as pd

import make_synthetic as ms
from core import (KT_N, PipelineError, abs_unc, band_terms, load_inputs, prop_term, slope_ln, temp_term, uk_per_flow)
from props import cp_w, k_w, lam_param, mu_w, nu_hausen, nu_printed, rho_w
from stages import compute_corrections, reduce_campaign
from report import write_corrections, write_outputs

ANALYSIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ANALYSIS, "output_SYNTHETIC", "tests")
SYN = os.path.join(ANALYSIS, "synthetic")
ROOT = os.path.abspath(os.path.join(ANALYSIS, "..", "..", "..", ".."))
results = []


def check(name, got, printed, tol, unit=""):
    ok = abs(got - printed) <= tol
    results.append(dict(test=name, computed=got, printed=printed, tol=tol, unit=unit, ok=bool(ok)))
    return ok


# ------------------------------------------------------------------------------------------------ Test 1
def worked_example_files():
    W = pd.read_csv(os.path.join(ms.REF, "predicted_water_CH08_a09_water.csv")).set_index("Re").loc[800]
    cal = pd.DataFrame([dict(cal_id="CAL-X", date="SYNTHETIC", operator="SYNTHETIC", channel=c, probe_serial="SYNTHETIC",
                             T_ice_read_C=0.0, T_boil_read_C=100.0, P_kPa=101.325, notes="SYNTHETIC: a = 0, G = 1, so readings equal temperatures")
                        for c in ("TC1", "TC2", "TC3", "TC4", "TCW")])
    ses = pd.DataFrame([dict(session=1, date="SYNTHETIC", operator="SYNTHETIC", fluid="Water", phi_tio2_pct=0, phi_ash_pct=0, batch_id="SYNTHETIC",
                             cal_id="CAL-X", sample_point="OUTLET", hot_curve_gain=1.0, hot_curve_offset_L_min=0.0, notes="SYNTHETIC")])
    blk = pd.DataFrame([dict(session=1, block_type="MAIN", Re_target=800, rep=1, time="SYNTHETIC",
                             TC1_raw_C=55.0, TC2_raw_C=W.T_hw_out_C, TC3_raw_C=22.0, TC4_raw_C=W.T_out_C, TCW_raw_C=W.T_od_090_C,
                             rot_hot_start_L_min=W.hot_L_min, rot_hot_mid_L_min=W.hot_L_min, rot_hot_end_L_min=W.hot_L_min,
                             V_target_L_min=0.466, sample_mL=W.cold_L_min * 1000.0, sample_time_s=60.0, sample_T_C=22.0,
                             operator_verdict="ACCEPT", data_file="SYNTHETIC", notes="SYNTHETIC: predicted values typed as readings")])
    os.makedirs(SYN, exist_ok=True)
    from schema import FILES
    for nm, df in (("calibration", cal), ("sessions", ses), ("blocks", blk)):
        df = df.reindex(columns=FILES[nm])
        df.to_csv(os.path.join(SYN, f"SYNTHETIC_worked_example_4_6_{nm}.csv"), index=False)
    return W


def test1():
    W = worked_example_files()
    # run through the same file reader and the same corrections stage as a real run
    import shutil, tempfile
    tmp = tempfile.mkdtemp()
    for nm in ("calibration", "sessions", "blocks"):
        shutil.copy(os.path.join(SYN, f"SYNTHETIC_worked_example_4_6_{nm}.csv"), os.path.join(tmp, f"SYNTHETIC_{nm}.csv"))
    inp = load_inputs(tmp, "SYNTHETIC_")
    rec, dfB, agg = compute_corrections(inp)
    o = dfB.iloc[0]
    f = rec["flows"]["800"]
    ping = []
    T3, T4, T1, T2 = o.T3, o.T4, o.T1, o.T2
    d1, d2 = T1 - T4, T2 - T3
    check("m_c, kg/s x1e3", 1e3 * o.mdot, 7.758, 0.0005)
    check("T_b, C", o.Tb, 25.49, 0.005)
    check("c_p cold, J/kg K", o.cp_nf, 4179.9, 0.05)
    check("dT_c, K", o.dTc, 6.972, 0.0005)
    check("Q_c, W", o.Qc, 226.1, 0.05)
    check("m_h, kg/s x1e3", 1e3 * o.mdot_h, 30.05, 0.005)
    check("c_p hot, J/kg K", o.cp_h, 4182.1, 0.05)
    check("dT_h, K", o.dTh, 1.929, 0.0005)
    check("Q_h, W", o.Qh, 242.4, 0.05)
    check("Q_h - Q_c, W", o.QhQc, 16.3, 0.05)
    check("eps_EB, %", o.eps_EB, 7.0, 0.05)
    check("eps_c, %", float(dfB.eps_c.iloc[0]), 0.0, 0.05)
    check("T_W - T_b, K", o.TW - o.Tb, 10.220, 0.0005)
    check("copper drop, mK", 1000 * o.Q * 3.067e-5, 6.9, 0.05)
    check("h, W/m2K", o.h, 279.6, 0.05)
    check("k, W/m K", o.k_w_Tb, 0.6070, 0.00005)
    check("Nu", o.Nu_k_water, 6.45, 0.005)
    check("mu x1e4, Pa s", 1e4 * o.mu_w_Tb, 8.806, 0.0005)
    check("Re", o.Re_k_water, 801, 0.5)
    check("Pr", o.Pr_w, 6.06, 0.005)
    check("dT_1, K", d1, 26.03, 0.005)
    check("dT_2, K", d2, 31.07, 0.005)
    check("dT_lm, K", o.dTlm, 28.47, 0.005)
    check("U, W/m2K", o.U_lm, 100.3, 0.05)
    # Section 4.11: C near 0.93 to 0.96 at the predicted values
    check("C at the Re-800 flow (printed form)", f["C"], 0.955, 0.01)
    # five predicted flows: Nu_corr 4.80 .. 8.48, C 0.93 .. 0.96
    Wp = pd.read_csv(os.path.join(ms.REF, "predicted_water_CH08_a09_water.csv"))
    Cs, nus = [], []
    for _, w in Wp.iterrows():
        Tb = 22 + w.dT_c / 2
        lam = lam_param(w.cold_g_s / 1000, cp_w(Tb), k_w(Tb))
        nus.append(nu_printed(lam))
        Cs.append(nu_printed(lam) / w.Nu_tc)
    check("Nu_corr at the Re-400 flow", nus[0], 4.80, 0.005)
    check("Nu_corr at the Re-2000 flow", nus[4], 8.48, 0.005)
    check("C lowest of five", min(Cs), 0.93, 0.005)
    check("C highest of five", max(Cs), 0.96, 0.005)
    return rec


def test1b():
    """(4.24)-(4.27) reproduce Table 4.8, and Section 4.7's band on absolute h."""
    W = pd.read_csv(os.path.join(ms.REF, "predicted_water_CH08_a09_water.csv"))
    n = slope_ln(W.h_tc.values, W.cold_L_min.values)
    rowsets = {"no-gravity": (W.dT_c.values, W.dT_wall_bulk_tc.values),
               "self-mixing": (W.est_dT_c.values, W.est_T_od_C.values - (22 + 0.5 * W.est_dT_c.values))}
    printed = [("self-mixing", 0.05, 0.80, 1.17), ("no-gravity", 0.05, 1.34, 1.59), ("no-gravity", 0.15, 2.81, 2.94)]
    for sc, s, pm, pc in printed:
        dtc, dtw = rowsets[sc]
        b = band_terms(dtc, dtw, n, [3] * 5, [3] * 5, [1.0] * 5, [1.0] * 5, s, 0.020, W.Re.values, Utemp=0.0955)
        check(f"Table 4.8 measured alone, {sc}, s {s}", b["Umean"], pm, 0.006, "%")
        check(f"Table 4.8 with prediction, {sc}, s {s}", b["Ucomp"], pc, 0.006, "%")
    dtc, dtw = rowsets["no-gravity"]
    for i, (lo_s, hi_s) in enumerate([((3.6, 4.1)), (10.0, 11.4)] if False else [(3.6, 4.1), (None, None)]):
        pass
    for idx, (pl, ph) in ((0, (3.6, 4.1)), (4, (10.0, 11.4))):
        u1, _ = abs_unc(dtc[idx], dtw[idx], 0.05, 3, 1.0)
        u2, _ = abs_unc(dtc[idx], dtw[idx], 0.15, 3, 1.0)
        check(f"Section 4.7 absolute-h band, flow {W.Re[idx]}, s 0.05", u1, pl, 0.06, "%")
        check(f"Section 4.7 absolute-h band, flow {W.Re[idx]}, s 0.15", u2, ph, 0.06, "%")


def test1c():
    """The terms ported from band_at_2pct.py give its printed values."""
    parts = {"TiO2 2 %": [(0.02, 4250, 686)], "palm ash 2 %": [(0.02, 1886, 795)], "hybrid 1+1 %": [(0.01, 4250, 686), (0.01, 1886, 795)]}
    for nm, pr in zip(parts, (0.2187, 0.1285, 0.1268)):
        check(f"U_prop {nm}", prop_term(parts[nm]), pr, 0.0006, "%")
    n_mean = float(np.mean([0.288, 0.301, 0.32, 0.337, 0.343]))
    check("U_temp", temp_term(n_mean), 0.0955, 0.0006, "%")
    for nm, (kA, kB), uk in (("TiO2 2 %", (1.0275, 1.0495), 1.725), ("palm ash 2 %", (1.0275, 0.9965), 2.325), ("hybrid 1+1 %", (1.0275, 1.0230), 0.783)):
        v, _ = uk_per_flow(kA, kB, [400, 800, 1200, 1600, 2000])
        check(f"U_k mean {nm}", float(v.mean()), uk, 0.002, "%")
    # water polynomials against the CFD campaign's property module, when it is on disk
    p = os.path.join(ROOT, "WINDOWS_CFD_PACKAGE_V4", "scripts", "04_PROPERTY_CALCULATOR_CORRECTED.py")
    if os.path.exists(p):
        import importlib.util
        spec = importlib.util.spec_from_file_location("campaign_props", p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        worst = max(abs(a(T + 273.15) / b(T) - 1) for T in (20, 30, 40, 55) for a, b in
                    ((m.rho_water, rho_w), (m.cp_water, cp_w), (m.mu_water, mu_w), (m.k_water, k_w)))
        check("water polynomials against the campaign module, worst relative difference", worst, 0.0, 1e-12)


# ------------------------------------------------------------------------------------------------ Test 2
def one_replicate(seed, rule, s_block, iso_noise=0.015, drop_iso=(), use_record=True, **kw):
    rng = np.random.default_rng(seed)
    frames, truth = ms.build_frames(rng, s_block=s_block, iso_noise=iso_noise, drop_iso=drop_iso, **kw)
    if not use_record:
        frames = {k: v for k, v in frames.items() if k != "iso_record"}
    inp = ms.as_loaded(frames)
    rec, _, _ = compute_corrections(inp, rule)
    res = reduce_campaign(inp, rec, True)
    out = {}
    for ses, sc in res["sessions"].items():
        if sc.get("ratio") is None:
            continue
        b = sc["bands"]
        out[sc["fluid"]] = dict(mean=sc["band"]["mean_dh"], per_flow=dict(zip(sc["ratio"].Re_target.astype(int), sc["ratio"].dh_pct)), nflows=int(len(sc["ratio"])),
                                U1={k: v["Umean"] for k, v in b.items()}, U2={k: v["Ucomp"] for k, v in b.items()},
                                Urand={k: v["Umean_random_part"] for k, v in b.items()},
                                resolved={k: v["resolved"] for k, v in b.items()},
                                nblocks=int(len(sc["incl"])), nexcl=int(len(sc["df"]) - len(sc["incl"])),
                                dh_no421=sc["band"]["mean_dh_no421"])
    out["_s"], out["_sigd"] = res["s_pooled"], float(np.mean([c["sigma_d_i"] for c in res["sessions"].values() if c["session"] > 1]))
    return out, truth


def test2(reps, rule, s_block, iso_noise=0.015, drop_iso=(), use_record=True, label="", seed0=1000, **kw):
    t0 = time.time()
    acc = {}
    truth = None
    for i in range(reps):
        o, truth = one_replicate(seed0 + i, rule, s_block, iso_noise, drop_iso, use_record, **kw)
        for fl, v in o.items():
            if fl.startswith("_"):
                acc.setdefault(fl, []).append(v)
            else:
                acc.setdefault(fl, []).append(v)
    summ = {"label": label, "uses_isothermal_record": use_record, "drop_iso_sessions": list(drop_iso), "rule": rule, "s_block": s_block,  "reps": reps, "seconds": round(time.time() - t0, 1),
            "s_measured_mean": float(np.mean(acc["_s"])), "sigma_d_mean_mK": float(1000 * np.mean(acc["_sigd"])), "fluids": {}}
    for fl in ("TiO2", "PalmAsh", "Hybrid"):
        rows = acc[fl]
        tmean = truth[fl]["mean"]
        est = np.array([r["mean"] for r in rows])
        err = est - tmean
        sd = float(est.std(ddof=1))
        se = sd / math.sqrt(len(est))
        pf = np.array([[r["per_flow"].get(k, np.nan) for k in (400, 800, 1200, 1600, 2000)] for r in rows])
        tpf = np.array(truth[fl]["dh_pct"])
        fl_d = dict(truth_mean=tmean, est_mean=float(est.mean()), bias=float(err.mean()), bias_z=float(err.mean() / se), sd_replicates=sd,
                    per_flow_bias=(np.nanmean(pf, 0) - tpf).round(3).tolist(), per_flow_sd=np.nanstd(pf, 0, ddof=1).round(3).tolist(), replicates_with_fewer_than_5_flows=int(sum(r["nflows"] < 5 for r in rows)),
                    blocks_excluded_mean=float(np.mean([r["nexcl"] for r in rows])))
        for st in ("A", "B"):
            U1 = np.array([r["U1"][st] for r in rows]); U2 = np.array([r["U2"][st] for r in rows]); Ur = np.array([r["Urand"][st] for r in rows])
            fl_d[f"set{st}"] = dict(U1_mean=float(U1.mean()), U2_mean=float(U2.mean()), Urandom_part_mean=float(Ur.mean()),
                                    predicted_sd_from_U1=float(U1.mean() / 2), predicted_sd_random_part=float(Ur.mean() / 2),
                                    sd_over_random_part=float(sd / (Ur.mean() / 2)), sd_over_U1=float(sd / (U1.mean() / 2)),
                                    coverage_U1=float(np.mean(np.abs(err) <= U1)), coverage_random_part=float(np.mean(np.abs(err) <= Ur)),
                                    fraction_resolved=float(np.mean([r["resolved"][st] for r in rows])))
        summ["fluids"][fl] = fl_d
    return summ


def file_vs_frames():
    """The CSV route and the in-memory route give the same slots (same code path)."""
    from ch09 import paths
    import ch09
    return None


def main(argv=None):
    reps = 120
    argv = sys.argv[1:] if argv is None else argv
    if "--reps" in argv:
        reps = int(argv[argv.index("--reps") + 1])
    os.makedirs(OUT, exist_ok=True)
    test1()
    test1b()
    test1c()
    n_ok = sum(r["ok"] for r in results)
    print(f"Test 1 and term checks: {n_ok} of {len(results)} pass")
    for r in results:
        if not r["ok"]:
            print("  FAIL", r)
    json.dump(dict(SYNTHETIC=True, checks=results), open(os.path.join(OUT, "SYNTHETIC_test1_results.json"), "w"), indent=1)
    t2 = []
    scen = [("always", 0.05, (), True, "record, rho 0.6, sample SD 40 mK (noise of the mean about 10 mK)"),
            ("always", 0.15, (), True, "record, rho 0.6, sample SD 40 mK"),
            ("always", 0.05, (), False, "typed mean and scatter only, same data: scatter used with no division"),
            ("always", 0.05, (), True, "record, white noise (rho 0), sample SD 15 mK", dict(iso_rho=0.0, iso_sample_sd=0.015)),
            ("always", 0.05, (3,), True, "record, rho 0.6; palm ash session without an isothermal reading"),
            ("threshold", 0.05, (), True, "threshold rule for comparison, record, rho 0.6")]
    for k_, sc_ in enumerate(scen):
        rule, s_b, drop, use_rec, label = sc_[:5]
        kw = sc_[5] if len(sc_) > 5 else {}
        r = test2(reps, rule, s_b, 0.015, drop, use_rec, label, seed0=100000 * (k_ + 1), **kw)   # fresh seeds per scenario
        t2.append(r)
        print(f"Test 2, rule {rule}, s {s_b} K, {label}: {r['seconds']} s")
        for fl, d in r["fluids"].items():
            print(f"  {fl}: truth {d['truth_mean']:+.2f}  mean estimate {d['est_mean']:+.2f}  bias {d['bias']:+.3f} (z {d['bias_z']:+.1f})  SD {d['sd_replicates']:.3f}  "
                  f"setB band1/2 {d['setB']['U1_mean']:.2f}/{d['setB']['U2_mean']:.2f}  SD/(random part/2) {d['setB']['sd_over_random_part']:.2f}  coverage of band 1 {d['setB']['coverage_U1']:.2f}  resolved {d['setB']['fraction_resolved']:.2f}")
    json.dump(dict(SYNTHETIC=True, test2=t2), open(os.path.join(OUT, "SYNTHETIC_test2_results.json"), "w"), indent=1)
    return 0 if n_ok == len(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
