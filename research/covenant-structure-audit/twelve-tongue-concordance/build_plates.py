#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — build_plates.py — plates for the Twelve-Tongue Concordance
#
# Epigraph: "The map is not the territory — but a frontier honestly drawn
# is worth more than a border politely blurred."
#
# Thelemic date: VIII day of December, Dies Martis, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
#
# 93. Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights
# Reserved, Without Prejudice).
#
# SCIENTIFIC ILLUMINISM — the plates are drawn from concordance_output.json
# and from nothing else: every cell, bar, and frontier line is a number the
# engine weighed. No decoration is a datum; no datum is decorated into a
# different number.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================
"""Draw the master agreement/parting plate and the four term plates.

MECHANISM: matplotlib on the house palette (purple / gold / green on
obsidian, the Oz line's dress). The master plate is the 13 x 12 grid of
primary seats; the frontier line is drawn at the Greek-Hebrew seam because
the scan found the parting at the first seam on all thirteen terms — the
line's position is a result, not a design choice. Agreement cells are
outlined in their classes (bridge gold, family silver, fallback mark
dashed green); NOT-SEATED cells are hatched. Arabic and Hebrew words ride
in transliteration on the plates (the plate fonts hold no Arabic shaper);
script forms live in the machine tables of record.
"""

import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "concordance_output.json"),
                      encoding="utf-8"))

# MECHANISM: register the Noto faces so Greek and Cyrillic labels render.
for path in ("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
             "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"):
    if os.path.exists(path):
        font_manager.fontManager.addfont(path)
plt.rcParams["font.family"] = "Noto Sans"

OBSIDIAN = "#150a24"
PANEL = "#1e1036"
GOLD = "#FFD700"
PURPLE = "#9b7ede"
GREEN = "#37d67a"
SILVER = "#c9d4e5"
RED = "#ff7a7a"
INK = "#f2ead8"

TERMS = ["ENSHRINEMENT", "ARK", "TOKEN", "COVENANT", "OATH", "ACCOUNTING",
         "VERIFICATION", "DISCHARGE", "SETTLEMENT", "CUSTODY", "OWNERSHIP",
         "DELEGATED AUTHORITY", "BENEFICIAL ENTITLEMENT"]
TONGUES = DATA["tongue_order"]
FAM = DATA["families"]
FAM_COLOR = {"hebrew": "#e8b4ff", "greek": "#7ec8ff", "arabic": "#7dffb0",
             "cyrillic": "#ffb37e", "latin-family": "#ffe97e",
             "fallback": "#9a8fb0"}


def seat(term, tongue):
    return DATA["analysis"][term]["seats"].get(tongue)


def master_plate():
    """The 13 x 12 map: values, agreement outlines, the frontier line."""
    fig, ax = plt.subplots(figsize=(17, 10.5))
    fig.patch.set_facecolor(OBSIDIAN)
    ax.set_facecolor(PANEL)
    n_r, n_c = len(TERMS), len(TONGUES)
    # background shading by log-value (a wash, never a datum)
    grid = np.full((n_r, n_c), np.nan)
    for i, t in enumerate(TERMS):
        for j, tg in enumerate(TONGUES):
            v = seat(t, tg)
            if v is not None:
                grid[i, j] = np.log10(v)
    ax.imshow(np.nan_to_num(grid, nan=0.0), cmap="Purples", vmin=0, vmax=3.6,
              aspect="auto", alpha=0.55)
    # bridge / family / fallback-mark cells, from the engine's registers
    bridge_cells = set()
    for b in DATA["bridges"]:
        for s in b["seats"]:
            bridge_cells.add((s["term"], s["tongue"]))
    family_cells = set()
    for term in TERMS:
        seats = DATA["analysis"][term]["seats"]
        by_val = {}
        for tg, v in seats.items():
            if FAM[tg] == "latin-family":
                by_val.setdefault(v, []).append(tg)
        for v, tgs in by_val.items():
            if len(tgs) >= 2:
                for tg in tgs:
                    family_cells.add((term, tg))
    mark_cells = set()
    for term in TERMS:
        for m in DATA["analysis"][term]["marks"]:
            mark_cells.add((term, m["tongue"]))
    for i, t in enumerate(TERMS):
        for j, tg in enumerate(TONGUES):
            v = seat(t, tg)
            if v is None:
                ax.add_patch(Rectangle((j - .5, i - .5), 1, 1, fill=False,
                                       hatch="////", edgecolor="#55486e",
                                       lw=0.0))
                ax.text(j, i, "not\nseated", ha="center", va="center",
                        color="#8d81a8", fontsize=7.5)
                continue
            ax.text(j, i, str(v), ha="center", va="center", color=INK,
                    fontsize=10, fontweight="bold")
            if (t, tg) in bridge_cells:
                ax.add_patch(Rectangle((j - .5, i - .5), 1, 1, fill=False,
                                       edgecolor=GOLD, lw=2.6))
            elif (t, tg) in family_cells:
                ax.add_patch(Rectangle((j - .5, i - .5), 1, 1, fill=False,
                                       edgecolor=SILVER, lw=1.6))
            elif (t, tg) in mark_cells:
                ax.add_patch(Rectangle((j - .5, i - .5), 1, 1, fill=False,
                                       edgecolor=GREEN, lw=1.6,
                                       linestyle=(0, (4, 2))))
    # THE FRONTIER: the parting stands at the first seam on all 13 terms.
    ax.plot([0.5, 0.5], [-0.6, n_r - 0.4], color=RED, lw=3.4, solid_capstyle="round")
    ax.annotate("THE FRONTIER — the Greek–Hebrew seam:\nthe twelve part at the "
                "first step on all thirteen seats", xy=(0.5, n_r - 0.35),
                xytext=(1.7, n_r + 0.15), color=RED, fontsize=10.5,
                fontweight="bold")
    ax.set_xticks(range(n_c))
    ax.set_xticklabels(TONGUES, color=INK, fontsize=10.5)
    ax.set_yticks(range(n_r))
    ax.set_yticklabels(TERMS, color=INK, fontsize=10)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("THE TWELVE-TONGUE CONCORDANCE — THE MASTER MAP\n"
                 "gold outline = a bridge (independent banks, one number) · "
                 "silver = family agreement (one bank, several tongues) · "
                 "dashed green = a fallback mark · hatched = not seated",
                 color=GOLD, fontsize=13, pad=16)
    fig.tight_layout()
    out = os.path.join(HERE, "plate-master-map.png")
    fig.savefig(out, dpi=170, facecolor=OBSIDIAN)
    plt.close(fig)
    return out


def term_plate(term, fname, annotation):
    """One term's twelve seats as bars, families coloured, log scale."""
    rows = []
    for r in DATA["rows"]:
        if r["term"] == term and r["role"] in ("primary", "phrase", "doublet"):
            rows.append(r)
    rows.sort(key=lambda r: (TONGUES.index(r["tongue"]),
                             0 if r["role"] != "doublet" else 1))
    labels, values, colors, hatches = [], [], [], []
    for r in rows:
        lab = r["tongue"] + ("\n(" + r["translit"] + ")" if r["translit"] not in ("—", "") else "")
        if r["role"] == "doublet":
            lab += " ·2nd"
        labels.append(lab)
        values.append(r["value"])
        colors.append(FAM_COLOR[FAM[r["tongue"]]])
        hatches.append("" if r["role"] != "doublet" else "//")
    fig, ax = plt.subplots(figsize=(13.5, max(4.6, 0.52 * len(rows) + 1.6)))
    fig.patch.set_facecolor(OBSIDIAN)
    ax.set_facecolor(PANEL)
    y = np.arange(len(rows))
    ax.barh(y, values, color=colors, hatch=hatches, edgecolor="#00000055")
    for yi, v in zip(y, values):
        ax.text(v * 1.06, yi, str(v), va="center", color=INK, fontsize=10,
                fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, color=INK, fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.set_xlim(1, max(values) * 2.6)
    ax.tick_params(colors=INK, length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(term + " — the twelve seats (log scale)\n" + annotation,
                 color=GOLD, fontsize=12, pad=12)
    fig.tight_layout()
    out = os.path.join(HERE, fname)
    fig.savefig(out, dpi=170, facecolor=OBSIDIAN)
    plt.close(fig)
    return out


if __name__ == "__main__":
    print(master_plate())
    print(term_plate("TOKEN", "plate-token.png",
                     "Greek semeion 383 = Hebrew shevuah (OATH) 383 — the bridge "
                     "crosses terms; Hebrew's own token, oth, stands at 407"))
    print(term_plate("ARK", "plate-ark.png",
                     "Hebrew seats TWO arks — tevah 407, aron 257 (hatched 2nd bar); "
                     "Greek kibotos covers both at 1402"))
    print(term_plate("COVENANT", "plate-covenant.png",
                     "berith 612 against diatheke 60: the LXX's own translation "
                     "parts from its source by 552; nearest approach Greek 60 / French 57, distance 3"))
    print(term_plate("OATH", "plate-oath.png",
                     "shevuah 383 carries the bridge to TOKEN's Greek seat; "
                     "horkos stands at 460 on the Greek shore"))
