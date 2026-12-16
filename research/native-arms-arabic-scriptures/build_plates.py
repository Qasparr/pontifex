#!/usr/bin/env python3
# =====================================================================
# 93 -- BUILD_PLATES.PY: two plates from battery-summary.json.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI Dec 2026 e.v. Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2. Inputs battery JSON. Processes matplotlib bars.
# Outputs PLATE-I/II png. Tolerances numbers read, never typed.
# =====================================================================
import json
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
S = json.loads((HERE / "battery-summary.json").read_text())
SEATS = ["quran", "hadith", "arabic-bible", "shams-al-maarif",
         "nag-hammadi", "suhuf"]
LABELS = ["Quran\nBUILT S.91", "Hadith\nUNBUILT", "Arabic Bible\nUNBUILT",
          "Shams OCR\nUNBUILT", "Thomas Coptic\nUNBUILT",
          "Suhuf micro\nNO CORPUS*"]

# Plate I: pitch-class distributions pooled per seat.
fig, axes = plt.subplots(2, 3, figsize=(13, 7), sharey=True)
fig.suptitle("PLATE I -- Native-arm pitch-class distributions (pooled)\n"
             "place/manner seats, not ORDER mod-7 / VALUE abjad",
             fontsize=13, weight="bold")
for ax, seat, label in zip(axes.flat, SEATS, LABELS):
    pct = S[seat]["pct"]
    ax.bar(list(pct), list(pct.values()),
           color=["#6a0dad" if L == "A" else "#c9a227" if L == "B"
                  else "#2e7d32" for L in pct])
    ax.set_title(f"{label}\n{S[seat]['notes']:,} notes", fontsize=10)
    ax.set_xlabel("pitch class"); ax.grid(axis="y", alpha=.3)
axes[0][0].set_ylabel("% of notes")
fig.tight_layout(rect=(0, 0, 1, .92))
fig.savefig(HERE / "PLATE-I-DISTRIBUTIONS.png", dpi=160)
plt.close(fig)

# Plate II: court legs per seat (units passing each frozen leg).
fig, ax = plt.subplots(figsize=(13, 6.5))
x = range(len(SEATS))
w = .25
for i, (key, lab, col) in enumerate([
        ("not_frequency_units", "NOT-frequency TVD>=0.10", "#6a0dad"),
        ("key_units", "KEY", "#c9a227"),
        ("phrase_units", "PHRASE 8-gram>=3", "#2e7d32")]):
    vals = [S[s].get(key, 0) for s in SEATS]
    ax.bar([v + (i-1)*w for v in x], vals, width=w, label=lab, color=col)
for i, s in enumerate(SEATS):
    ax.annotate(f"{S[s]['units']} units\nmaxTVD {S[s]['max_tvd']}",
                (i, max(S[s].get(k, 0) for k in
                        ("not_frequency_units", "key_units",
                         "phrase_units")) + 2), ha="center", fontsize=9)
ax.set_xticks(list(x)); ax.set_xticklabels(LABELS)
ax.set_ylabel("units passing leg")
ax.set_title("PLATE II -- Frozen courts per seat: BUILT only where all "
             "three legs meet in ONE unit\n(Quran Surah 91 alone; "
             "*Suhuf descriptive, scrolls NO CORPUS; "
             "Barnabas/Picatrix NOT-SEATED, no bars)",
             fontsize=12, weight="bold")
ax.legend(); ax.grid(axis="y", alpha=.3)
fig.tight_layout()
fig.savefig(HERE / "PLATE-II-COURTS.png", dpi=160)
print("plates written")
# 93 -- Live, Love, and let Love, Live.
