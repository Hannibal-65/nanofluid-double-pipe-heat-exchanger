#!/usr/bin/env python3
"""Phase W inputs of Chapter 8: the merged number ledger and the chapter's Harvard list (6 November 2026).

Run from the project root:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/w01_ledger_refs.py
Reads:  chapter/ledger/s8_*.csv (macro, value, source; written by the figure scripts of chapter/figs/),
        chapter/num/s8_*.tex (the macros as the chapter prints them), chapter/sec/*.tex (where each macro is used),
        chapter/refs.bib and the cited keys of chapter/sec/, through the converter's own functions
        (REPORT/WORD_STYLE/tools/latex_to_docx_ch8.py: bib_entries, harvard, cited_keys, chapter_order; only read)
Writes: analysis/NUMBER_LEDGER.md, word/_refs_harvard.json (input to draft/REFERENCES_CH08.md)
"""
import csv, glob, json, os, re, sys

CHD = "REPORT/CHAPTERS/CH08_CFD_RESULTS"
sys.path.insert(0, "REPORT/WORD_STYLE/tools")
import latex_to_docx_ch8 as C  # noqa: E402

SEC_NAMES = {"s8_01": "8.1", "s8_02": "8.2", "s8_03": "8.3", "s8_04": "8.4", "s8_05": "8.5", "s8_06": "8.6",
             "s8_07": "8.7", "s8_08": "8.8", "s8_09": "8.9", "s8_10": "8.10", "s8_11": "8.11", "s8_12": "8.9", "s8_99": "8.A", "s8_00": "opening"}
order = C.chapter_order()
src = {s: open(f"{CHD}/chapter/sec/{s}.tex", encoding="utf-8").read() for s in order}
UNIT = re.compile(r"^(?:\{\})?\s*(?:~|\\,|\\\s)?\s*(\\%|\\degC|\\pp|W/m\$\^2\$K|W/m\$\^\{?2\}?\$\\?,?K|W/m\^?2K|"
                  r"W/m\\,K|W|K|mK|kg/s|g/s|L/min|mL|Pa|kPa|mm|m|h|s|J/kg\\,K|kg/m\$\^3\$)(?![A-Za-z])")
PRINT = {"\\%": "%", "\\degC": "°C", "\\pp": "percentage point", "W/m$^2$K": "W/m²K", "W/m\\,K": "W/m·K",
         "J/kg\\,K": "J/kg·K", "kg/m$^3$": "kg/m³"}

rows, n_used, n_unit = [], 0, 0
for f in sorted(glob.glob(f"{CHD}/chapter/ledger/s8_*.csv")):
    sec = os.path.basename(f)[:-4]
    mac = {}
    numf = f"{CHD}/chapter/num/{sec}.tex"
    if os.path.exists(numf):
        for ln in open(numf, encoding="utf-8"):
            mo = re.match(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}\s*$", ln)
            if mo:
                mac[mo.group(1)] = mo.group(2).replace("\\ensuremath{-}", "\u2212")
    for r in csv.DictReader(open(f, encoding="utf-8")):
        m = r["macro"]
        used, units = [], set()
        for s, t in src.items():
            for mo in re.finditer(r"\\" + m + r"(?![A-Za-z])", t):
                if SEC_NAMES[s] not in used:
                    used.append(SEC_NAMES[s])
                um = UNIT.match(t[mo.end():mo.end() + 24])
                if um:
                    units.add(PRINT.get(um.group(1), um.group(1)))
        n_used += bool(used)
        n_unit += bool(units)
        printed = mac.get(m, r["value"])
        assert printed.replace("\u2212", "-") == r["value"].replace("\u2212", "-") or m not in mac, (m, printed, r["value"])
        rows.append((SEC_NAMES[sec], m, printed, "; ".join(sorted(units)) or "", ", ".join(used) or "not printed",
                     r["source"].replace("|", "/")))

with open(f"{CHD}/analysis/NUMBER_LEDGER.md", "w", encoding="utf-8") as o:
    o.write("# Number ledger of Chapter 8\n\n")
    o.write("**What this is:** every computed number of Chapter 8, one row per number macro: the value as the chapter "
            "prints it, the unit printed beside it, the section that computes it, the sections that print it, and "
            "its source. **For:** the number audit, the Word build (Phase W) and the Chapter 0 agent. "
            "**Written by:** CH08 agent · **Date:** 6 November 2026, regenerated for Version 2 · **Status:** generated; merged from "
            "`chapter/ledger/s8_*.csv`, which the figure scripts of `chapter/figs/` write together with the macros "
            "of `chapter/num/`.\n")
    o.write("**Script:** `analysis/scripts/w01_ledger_refs.py`. Correct the figure script, never this file.\n\n")
    o.write(f"{len(rows)} numbers; {n_used} printed in the chapter; {n_unit} with a unit printed beside them. "
            "A blank unit means the number is a ratio, a count, a Reynolds number or a percentage written out in "
            "the text (\"per cent\" follows the macro after a space the scan does not read). Numbers typed into the "
            "text as settings of the model (0.6 %, Re = 400, 22 °C and the like) are inputs, listed in "
            "`draft/NUMERICAL_METHOD_FOR_CH4.md`, not here. The numbers of the opener and the summary panel of "
            "the Word build are checked against this file in `draft/WORD_OPENER.md`.\n\n")
    o.write("| Computed in | Macro | Value as printed | Unit | Printed in | Source |\n|---|---|---|---|---|---|\n")
    for r in rows:
        o.write("| " + " | ".join(r) + " |\n")

entries = C.bib_entries()
body = [x for x in order if x not in ("s8_00",)]
keys = C.cited_keys(body)
refs = {k: C.harvard(k, entries[k]) for k in keys}
used_in = {k: [SEC_NAMES.get(s, s) for s in order if s in src and re.search(r"\\cite\w*(?:\[[^\]]*\])?\{[^}]*\b" + re.escape(k) + r"\b", src[s])] for k in keys}
json.dump({"refs": refs, "used_in": used_in, "not_cited": sorted(set(entries) - set(keys))},
          open(f"{CHD}/word/_refs_harvard.json", "w"), indent=1, ensure_ascii=False)
print("ledger rows", len(rows), "printed", n_used, "with unit", n_unit, "; cited keys", len(keys),
      "; in bib not cited", sorted(set(entries) - set(keys)))
