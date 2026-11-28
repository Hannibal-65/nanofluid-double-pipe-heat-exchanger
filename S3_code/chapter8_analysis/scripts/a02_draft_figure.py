#!/usr/bin/env python3
"""Draft figure for A02 (not the final Figure 8.3). Run from the project root, after a02_verification.py:
    python3 REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/scripts/a02_draft_figure.py
Reads analysis/generated/a02_grid_runs.csv, a02_gci.csv, a02_block_M.csv. Writes analysis/generated/a02_draft_mesh.png
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

G = "REPORT/CHAPTERS/CH08_CFD_RESULTS/analysis/generated"
gr = pd.read_csv(os.path.join(G, "a02_grid_runs.csv"))
gci = pd.read_csv(os.path.join(G, "a02_gci.csv"))
mb = pd.read_csv(os.path.join(G, "a02_block_M.csv"))
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))

a = gr[(gr.fluid == "CuO") & (gr.branch == "A")].sort_values("N_x")
ext = gci[(gci.fluid == "CuO") & (gci.quantity == "Nu") & (gci.medium == "A05") & (gci.coarse == "A02")].iloc[0]
dev = 100 * (a.Nu / ext.extrapolated - 1)
quiet = a.wall_drift_pct_of_dT < 0.01
ax[0].plot(a.cells / 1000, dev, "-", color="0.6", lw=1)
ax[0].plot(a.cells[quiet] / 1000, dev[quiet], "o", color="k", label="run at rest (wall drift < 0.01 % of ΔT per 100 it.)")
ax[0].plot(a.cells[~quiet] / 1000, dev[~quiet], "o", mfc="white", color="k", label="run still moving when stopped")
ax[0].axhline(0, color="k", lw=0.8, ls="--")
ax[0].annotate("extrapolated value\n(Celik et al., 2008)", (45, 0.004), fontsize=8)
ax[0].annotate(f"A10: {dev.iloc[-1]:+.3f} %", (a.cells.iloc[-1] / 1000, dev.iloc[-1]), xytext=(-70, 18),
               textcoords="offset points", fontsize=9, arrowprops=dict(arrowstyle="-", lw=0.6))
ax[0].set_xlabel("cells in the mesh [thousands] (axial count 300 to 1150, 140 across)")
ax[0].set_ylabel("Nu above the extrapolated value [%]")
ax[0].set_title("(a) Axial refinement, CuO 5 %, Re 800", fontsize=10)
ax[0].legend(fontsize=7.5, frameon=False, loc="upper right")

steps = [("70 → 140 across\n(grid study, water)", 0.158889), ("70 → 140 across\n(grid study, CuO 5 %)", 0.160877)]
w = mb[(mb.fluid == "water") & (mb.quantity == "Nu")].change_pct.iloc[0]
t = mb[(mb.fluid == "TiO2_0p6") & (mb.quantity == "Nu")].change_pct.iloc[0]
steps += [("140 → 210 across\n(block M, water)", w), ("140 → 210 across\n(block M, TiO₂ 0.6 %)", t)]
ax[1].bar(range(4), [s[1] for s in steps], color=["0.75", "0.45", "0.75", "0.45"], edgecolor="k", lw=0.6)
for i, s in enumerate(steps):
    ax[1].text(i, s[1] + 0.004, f"+{s[1]:.3f} %", ha="center", fontsize=9)
ax[1].set_xticks(range(4))
ax[1].set_xticklabels([s[0] for s in steps], fontsize=8)
ax[1].set_ylabel("change of Nu on the finer mesh [%]")
ax[1].set_title("(b) Radial refinement, Re 800: fluid and water move together", fontsize=10)
for x in ax:
    x.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(G, "a02_draft_mesh.png"), dpi=130)
print("wrote", os.path.join(G, "a02_draft_mesh.png"))
