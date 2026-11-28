#!/usr/bin/env python3
"""Figure for Calculation 8.12 (Draft 3, 27 Nov 2026): the three thermal resistances between the hot water and the
water in the tube at the Re-800 flow, as the model has them and with the annulus mixed. Bar lengths are drawn to
scale. Every number is read from chapter/num/s8_14.tex.

    python3 REPORT/WORD_STYLE/figkit/run_with_kit.py REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/scripts_word/w_fig8_resist.py \
            --out REPORT/CHAPTERS/CH08_CFD_RESULTS/figures/word_v3
"""
import re
import sys

sys.path.insert(0, "REPORT/WORD_STYLE/figkit")
from sdp2fig import *  # noqa: E402,F401,F403
import matplotlib.patches as mp  # noqa: E402

CH = "REPORT/CHAPTERS/CH08_CFD_RESULTS"
M = {m.group(1): m.group(2) for m in (re.match(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}", l)
                                       for l in open(f"{CH}/chapter/num/s8_14.tex", encoding="utf-8")) if m}
Rt, Rw, Ra, Rm = (float(M[k]) for k in ("dzCRt", "dzCRw", "dzCRa", "dzCRm"))

fig = plt.figure(figsize=(FULL, 50 * MM))
ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
ax.set_xlim(0, 145)
ax.set_ylim(0, 50)
ax.axis("off")
SC = 80.0 / (Rt + Rw + Ra)          # mm per mK/W, so the model's chain is 80 mm long
X0 = 34.0
TUBE, ANN = "#2A78D6", "#9AA4B2"


def chain(y, ra, rlab, label, share):
    x = X0
    for r, col, nm, txt in ((Rt, TUBE, "tube side", M["dzCRt"]), (Rw, COPPER, "", ""), (ra, ANN, "annulus", rlab)):
        w = max(r * SC, 0.6)
        ax.add_patch(mp.Rectangle((x, y), w, 7.0, facecolor=col, edgecolor="white", lw=0.6))
        if nm and w > 22:
            ax.text(x + w / 2, y + 3.5, "%s\n%s mK/W" % (nm, txt), ha="center", va="center", fontsize=8, color="white",
                    linespacing=1.05)
        elif nm:
            ax.text(x + w + 2, y + 3.5, "%s\n%s mK/W" % (nm, txt), ha="left", va="center", fontsize=8, color=INK,
                    linespacing=1.05)
        x += w
    ax.text(X0 - 3, y + 3.5, label, ha="right", va="center", fontsize=9, color=INK, linespacing=1.1)
    ax.text(X0, y - 2.2, "tube side: %s %% of the total" % share, ha="left", va="center", fontsize=8, color=MUTE)


chain(31.0, Ra, M["dzCRa"], "model,\nno gravity", M["dzCSmod"])
chain(13.0, Rm, M["dzCRm"], "annulus mixed\n(estimate)", M["dzCSmix"])
ax.text(X0, 45.0, "water in the tube", ha="left", va="center", fontsize=8.5, color=INK)
ax.text(X0 + 80, 45.0, "hot water", ha="right", va="center", fontsize=8.5, color=INK)
ax.annotate("", xy=(X0 + 30, 45.0), xytext=(X0 + 58, 45.0), arrowprops=dict(arrowstyle="-|>", lw=0.7, color=MUTE))
ax.text(X0 + 44, 47.6, "heat", ha="center", va="center", fontsize=8, color=MUTE)
ax.text(X0 + 80, 4.0, "copper wall between the two sides: %s mK/W, too thin to see at this scale" % M["dzCRw"],
        ha="right", va="center", fontsize=8, color=COPPER)
save(fig, "fig8_resist")
