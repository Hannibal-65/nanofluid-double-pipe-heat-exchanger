#!/usr/bin/env python3
"""Figure for Calculation 8.4 (Draft 3, 27 Nov 2026; the team asked for a diagram before the panel): the tube-side
cell at the wall with its four neighbors, the axial flow and the temperatures and coefficients the panel uses.
Every number is read from chapter/num/s8_02.tex; nothing is typed.

    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/scripts_word/w_fig8_cell.py \
            --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word_v3
"""
import re
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/figkit")
from sdp2fig import *  # noqa: E402,F401,F403
import matplotlib.patches as mp  # noqa: E402

CH = "REPORT/CHAPTERS/CH08_CFD_RESULTS"
M = {m.group(1): m.group(2) for m in (re.match(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}", l)
                                       for l in open(f"{CH}/chapter/num/s8_02.tex", encoding="utf-8")) if m}
v = lambda k: M[k].replace(r"\,", "\u2009")  # noqa: E731

fig = plt.figure(figsize=(FULL, 66 * MM))
ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
ax.set_xlim(0, 145)
ax.set_ylim(4, 70)
ax.axis("off")

W_, H_ = 34.0, 17.0          # drawn cell size, mm on the page
X0, Y0 = 55.5, 30.0           # lower left of the cell P
GREY = "#E9ECF1"


def cell(x, y, name, temp, coef=None, fill=GREY, bold=False):
    ax.add_patch(mp.Rectangle((x, y), W_, H_, facecolor=fill, edgecolor=INK, lw=0.9 if bold else 0.6))
    ax.text(x + W_ / 2, y + H_ - 4.2, name, ha="center", va="center", fontsize=9, color=INK,
            fontweight="bold" if bold else "normal")
    ax.text(x + W_ / 2, y + H_ / 2 - 1.5, r"$T$ = %s K" % temp, ha="center", va="center", fontsize=8.5, color=INK)
    if coef:
        ax.text(x + W_ / 2, y + 3.2, r"$a$ = %s $\times10^{-4}$ kg/s" % coef, ha="center", va="center", fontsize=8,
                color=MUTE)


# copper wall above, its face N on the cell
ax.add_patch(mp.Rectangle((X0 - W_, Y0 + H_), 3 * W_, 8.0, facecolor="#E6C7A6", edgecolor=COPPER, lw=0.8, hatch="////"))
ax.text(X0 - W_ - 2, Y0 + H_ + 4.0, "copper\nwall", ha="right", va="center", fontsize=9, color=COPPER, linespacing=1.1)
ax.plot([X0, X0 + W_], [Y0 + H_, Y0 + H_], color=COPPER, lw=2.2, solid_capstyle="butt", zorder=4)
ax.text(X0 + W_ / 2, Y0 + H_ + 13.0,
        r"wall face N: $T_\mathrm{wall}$ = %s K, $a_N$ = %s $\times10^{-4}$ kg/s" % (v("veCTN"), v("veCaN")),
        ha="center", va="center", fontsize=8.5, color=INK)
ax.annotate("", xy=(X0 + W_ / 2, Y0 + H_ + 0.6), xytext=(X0 + W_ / 2, Y0 + H_ + 10.0),
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color=COPPER, shrinkA=0, shrinkB=0))

cell(X0, Y0, "cell P", v("veCTP"), fill="#FFFFFF", bold=True)
ax.text(X0 + W_ / 2, Y0 + 3.2, "found by hand", ha="center", va="center", fontsize=8, color=MUTE)
cell(X0 - W_, Y0, "upstream W", v("veCTW"), v("veCaW"))
cell(X0 + W_, Y0, "downstream E", v("veCTE"), v("veCaE"))
cell(X0, Y0 - H_, "cell below S", v("veCTS"), v("veCaS"))

# flow and geometry
ax.annotate("", xy=(X0 + 2 * W_ + 10, Y0 - 9.0), xytext=(X0 + 2 * W_ - 6, Y0 - 9.0),
            arrowprops=dict(arrowstyle="-|>", lw=0.9, color=INK))
ax.text(X0 + 2 * W_ + 2, Y0 - 13.0, "water flows\nin $+x$", ha="center", va="top", fontsize=8.5, color=INK, linespacing=1.1)
ax.text(X0 - W_, Y0 - 9.0, r"$x$ = %s m" "\n" r"$r$ = %s to %s mm" % (v("veCx"), v("veCrLo"), v("veCrHi")),
        ha="left", va="center", fontsize=8.5, color=INK, linespacing=1.15)
ax.text(X0 + W_ / 2 + 2.5, Y0 - H_ - 4.5, "toward the axis of the tube", ha="left", va="center", fontsize=8, color=MUTE)
ax.annotate("", xy=(X0 + W_ / 2, Y0 - H_ - 7.5), xytext=(X0 + W_ / 2, Y0 - H_ - 1.0),
            arrowprops=dict(arrowstyle="-|>", lw=0.6, color=MUTE))
save(fig, "fig8_cell")
