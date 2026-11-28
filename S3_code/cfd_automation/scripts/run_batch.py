#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_batch.py  --  campaign V2
========================================================================
Run a block (or the whole campaign) through run_case.py, in the order
00_PROTOCOL.md §4 prescribes.

  Senior Design Project 2, Yanbu Industrial College -- 23 September 2026

  * ONE Fluent session at a time. A second is refused by the licence
    ("Unexpected license problem; exiting" -- re-tested 23 Sep, both
    parallel and serial).
  * RESUMABLE: a case whose summary.json says PASS is skipped, so an
    interrupted night restarts with the same command. --force re-runs.
  * A FAIL never stops the batch. It is logged and listed at the end.
  * Order (V3): R -> H -> E -> S1 -> S2 -> EM -> M, by value.  R is the
    hard stop; H and E are priority 1 and never cut; the cut order is M,
    then EM, then S2, then S1 (00_PROTOCOL.md s7).  [V2: B0 B1 B3 B2 B4.]
  * Order (V4): R -> C -> T -> D -> P.  R is the hard stop; R, C and T are
    never cut.  Inside D the five water-check rows (priority 1) run first and
    the mu_r = 1.5 rows (priority 3) last.  The published cut is P, then D's
    mu_r = 1.5 rows AND its mu_r = 6.0 rows (priority 2, named _mu600_):
    --max-priority 2 --exclude mu600 applies it.  (Every V4 change is marked "# V4:".)
  * Within a block: priority 0, then 1, then 2, 3, 4; and inside a
    priority, cheap cases first (frozen before variable, low phi before
    high) so that the most cases are finished per hour of machine time.

USAGE
  python run_batch.py --block R             # V4 block names: R C T D P
  python run_batch.py --block D --max-priority 2 --exclude mu600   # V4: D's 40 core rows (the cut applied)
  python run_batch.py --all --dry-list
  python run_batch.py --all                 # the whole campaign, resumable
  python run_batch.py --block H --force
========================================================================
"""

import argparse
import csv
import datetime
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
MATRIX = os.path.join(PKG, "campaign", "campaign_matrix.csv")
DATA = os.path.join(PKG, "RESULTS_TO_BRING_BACK", "data")
BLOCK_ORDER = ["R", "C", "T", "D", "P"]  # V4: campaign V4 blocks, in 00_PROTOCOL.md s4 order (V3: R H E S1 S2 EM M)


def rows():
    with open(MATRIX, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def summary_path(r):
    return os.path.join(DATA, r["block"], r["case_id"], "summary.json")


def status_of(r):
    p = summary_path(r)
    if not os.path.exists(p):
        return None
    try:
        return json.load(open(p, encoding="utf-8")).get("status")
    except (OSError, ValueError):
        return "UNREADABLE"


def sort_key(r):
    """priority first, then cheap before expensive."""
    return (int(r["priority"]), 0 if r["basefluid"] in ("frozen", "frozen_inlet") else 1,  # V3: frozen_inlet is cheap too
            float(r["phi"] or 0), int(r["Re_inner"]), r["case_id"])


def plan(blocks, max_priority=None, exclude=()):  # V4: max_priority and exclude apply the published cut
    out = []
    for b in blocks:
        out += sorted([r for r in rows() if r["block"] == b
                       and (max_priority is None or int(r["priority"]) <= max_priority)  # V4
                       and not any(x and x in r["case_id"] for x in exclude)],  # V4: e.g. mu600
                      key=sort_key)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--block", action="append", help="R C T D P; repeatable")  # V4: block names
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-list", action="store_true")
    ap.add_argument("--iters", type=int, default=6000)  # V4: the V4 cap for every row (was 4000)
    ap.add_argument("--max-priority", type=int, default=None,  # V4: the published cut, as a flag
                    help="skip rows whose priority is above N (2 = D without its mu_r = 1.5 rows)")  # V4
    ap.add_argument("--exclude", default="",  # V4: comma-separated case_id substrings to skip
                    help="skip rows whose case_id contains any of these, e.g. mu600")  # V4
    ap.add_argument("--max-cases", type=int, default=0, help="stop after N cases (0 = no limit)")
    a = ap.parse_args(argv)
    blocks = BLOCK_ORDER if a.all else (a.block or [])
    if not blocks:
        ap.error("give --block B1 (repeatable) or --all")
    jobs = plan(blocks, a.max_priority, [x.strip() for x in a.exclude.split(",") if x.strip()])  # V4

    if a.dry_list:
        for i, r in enumerate(jobs, 1):
            print("%4d  %-38s pri %s  %-12s %-8s tier %s   %s"
                  % (i, r["case_id"], r["priority"], r["prop_model"], r["basefluid"],
                     r["export_tier"], status_of(r) or ""))
        print("\n%d cases" % len(jobs))
        return 0

    os.makedirs(os.path.join(DATA, "batch_logs"), exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    logp = os.path.join(DATA, "batch_logs", "%s_%s.log" % ("-".join(blocks), stamp))
    log = open(logp, "w", encoding="utf-8")

    def say(s):
        print(s, flush=True)
        log.write(s + "\n")
        log.flush()

    say("BATCH %s  started %s  %d cases" % (",".join(blocks), stamp, len(jobs)))
    t_all = time.time()
    done = []
    for i, r in enumerate(jobs, 1):
        if a.max_cases and len(done) >= a.max_cases:
            say("stopping: --max-cases %d reached" % a.max_cases)
            break
        st = status_of(r)
        if st == "PASS" and not a.force:
            say("[%3d/%d] SKIP  %-38s already PASS" % (i, len(jobs), r["case_id"]))
            continue
        say("[%3d/%d] RUN   %-38s %-12s %-8s  %s"
            % (i, len(jobs), r["case_id"], r["prop_model"], r["basefluid"],
               time.strftime("%H:%M:%S")))
        t0 = time.time()
        p = subprocess.run([sys.executable, os.path.join(HERE, "run_case.py"),
                            "--case", r["case_id"], "--iters", str(a.iters)],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           text=True, encoding="utf-8", errors="replace")
        dt = time.time() - t0
        log.write(p.stdout)
        st = status_of(r) or "NO-SUMMARY"
        say("          -> %s in %.0f s (exit %d)" % (st, dt, p.returncode))
        done.append((r, st, dt))

    say("\n" + "=" * 72)
    el = (time.time() - t_all) / 3600.0
    say("BATCH finished: %d cases in %.2f h" % (len(done), el))
    if done:
        mean = sum(d for _, _, d in done) / len(done)
        say("mean %.0f s/case -> projection for the remaining matrix at this rate:" % mean)
        left = sum(1 for r in rows() if status_of(r) != "PASS")
        say("   %d cases not yet PASS  ->  %.1f h" % (left, left * mean / 3600.0))
    for k in ("PASS", "FAIL", "ERROR", "NO-SUMMARY"):
        n = sum(1 for _, s, _ in done if s == k)
        if n:
            say("  %-10s %d" % (k, n))
    bad = [(r, s) for r, s, _ in done if s != "PASS"]
    for r, s in bad:
        say("  !! %-8s %s -> %s" % (s, r["case_id"], summary_path(r)))
    say("log: %s" % logp)
    log.close()
    subprocess.run([sys.executable, os.path.join(HERE, "collect_results.py")])
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
