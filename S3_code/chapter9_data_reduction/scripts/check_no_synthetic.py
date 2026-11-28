#!/usr/bin/env python3
"""The Word build calls this before filling any slot. Exit 0 only if no slot comes from a synthetic file.

    python3 REPORT/CHAPTERS/CH09_EXPERIMENTAL_RESULTS/analysis/scripts/check_no_synthetic.py [path/to/slots.json]

Fails (exit 1) if the file is under output_SYNTHETIC, has SYNTHETIC in its name, says synthetic = true at the top, or if any slot
is flagged synthetic or carries a source file with SYNTHETIC in its name.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
default = os.path.join(os.path.dirname(HERE), "output", "slots.json")
path = sys.argv[1] if len(sys.argv) > 1 else default
bad = []
if "SYNTHETIC" in os.path.abspath(path).upper():
    bad.append(f"path {path} has SYNTHETIC in it")
if not os.path.exists(path):
    print(f"FAIL: {path} does not exist")
    sys.exit(1)
d = json.load(open(path))
if d.get("synthetic"):
    bad.append("top-level synthetic = true")
for s in d.get("slots", []):
    if s.get("synthetic") or "SYNTHETIC" in str(s.get("slot", "")).upper() or "SYNTHETIC" in str(s.get("source_file", "")).upper():
        bad.append(f"slot {s.get('slot')}")
        if len(bad) > 10:
            break
if bad:
    print("FAIL: synthetic content in the slots:", *bad[:10], sep="\n  ")
    sys.exit(1)
print(f"OK: {len(d.get('slots', []))} slots, none synthetic")
