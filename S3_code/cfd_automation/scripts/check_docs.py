#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_docs.py  --  campaign V3, with the campaign-V4 changes marked "# V4:"
========================================================================
Checks every generated document in RESULTS_TO_BRING_BACK/docs/ for the
faults that nobody notices because nobody re-reads a generated file:

  * a markdown table whose header and separator disagree on column count
  * a literal '%%' left over from a format string
  * the '%*' / '%.*' trap, checked against the GENERATOR SOURCE (in the
    rendered document "5 %." is correct, so the rule belongs upstream)
  * a 'nan' that reached a document
  * an empty document
  V4: * a block document whose agent notes (docs/notes/<X>_NOTES.md) were
        never written, or have no "Open questions" section
  V4: * data/V4_SUMMARY.md is checked with the same rules
  V4: * TBD cells are COUNTED and printed (a cut block legitimately has them)

Exits 0 if clean, 1 otherwise, so it can gate the deliverable.

  Senior Design Project 2, Yanbu Industrial College -- 25 September 2026
  V4 30 September 2026
========================================================================
"""
import glob
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "RESULTS_TO_BRING_BACK")
if not os.path.isdir(RES) and os.path.isdir(os.path.join(PKG, "docs")):
    RES = PKG
DOCS = os.path.join(RES, "docs")
GENERATORS = ("make_v4_block_docs.py", "make_v4_summary.py")  # V4: the V4 generators (V3: make_v3_block_docs.py)
NOTES_MISSING = "TBD: the notes file docs/notes/"  # V4: the marker make_v4_block_docs.py writes


def check(path, block_doc=True):  # V4: block_doc=False for V4_SUMMARY.md
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    bad = []
    if not text.strip():
        bad.append("the file is empty")
    for i, l in enumerate(lines, 1):
        if l.startswith("|---") and i >= 2:
            hdr = lines[i - 2]
            if hdr.count("|") != l.count("|"):
                bad.append("line %d: table header has %d columns, separator has %d"
                           % (i, hdr.count("|") - 1, l.count("|") - 1))
        if "%%" in l:
            bad.append("line %d: literal '%%%%' left in the text" % i)
        # NOTE: '%*' and '%.' are checked in the GENERATOR source, not here --
        # in rendered markdown "5 %." and "0.6 %**" are perfectly correct.
        if re.search(r"\bnan\b", l) or "NaN" in l:
            bad.append("line %d: a NaN reached the document" % i)
    if block_doc:  # V4
        if NOTES_MISSING in text:  # V4: the agent's words are part of the deliverable
            bad.append("the agent's notes file was never written (docs/notes/<X>_NOTES.md)")  # V4
        elif not re.search(r"^#+\s*Open questions", text, re.M | re.I):  # V4
            bad.append("no 'Open questions' section (put one in docs/notes/<X>_NOTES.md)")  # V4
    return bad, text.count("TBD")  # V4: TBDs counted, not failed


def check_source():
    """The '%*' trap, checked where it actually is a bug: in a format string."""
    bad = []
    for name in GENERATORS:  # V4: both V4 generators
        src = os.path.join(HERE, name)
        if not os.path.exists(src):
            continue
        for i, l in enumerate(open(src, encoding="utf-8").read().splitlines(), 1):
            for m in re.finditer(r"(?<!%)%(?=[\*])", l):
                bad.append("%s:%d  '%%*' will be read as a width specifier" % (name, i))
    return bad


def main():
    if not os.path.isdir(DOCS):
        print("no docs directory at", DOCS)
        return 1
    files = sorted(glob.glob(os.path.join(DOCS, "*.md")))
    if not files:
        print("no documents in", DOCS)
        return 1
    total = 0
    extra = os.path.join(RES, "data", "V4_SUMMARY.md")  # V4
    for f, is_block in [(x, True) for x in files] + ([(extra, False)] if os.path.exists(extra) else []):  # V4
        bad, tbd = check(f, is_block)
        n = len(open(f, encoding="utf-8").read().splitlines())
        print("  %-30s %4d lines  %3d TBD   %s"
              % (os.path.basename(f), n, tbd, "ok" if not bad else "%d PROBLEM(S)" % len(bad)))
        for b in bad[:10]:
            print("      " + b)
        total += len(bad)
    src = check_source()
    for b in src:
        print("  " + b)
    total += len(src)
    print("\n  %d document(s), %s" % (len(files), "all clean" if not total else "%d problem(s)" % total))
    return 0 if total == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
