#!/usr/bin/env python3
# 93 -- Plates for the South America native arms.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice), XVI Dec 2026.
# Scientific Illuminism -- Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2. Inputs: battery-native.json + arm modules.
# Processes: recompute Tabvla rows from the JSON, draw two plates.
# Outputs: PLATE-I-THE-MAP.png, PLATE-II-VERIFICATION.png.
# Tolerances: every number on a plate recomputed, never copied.
import json, pathlib, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
res = json.loads((HERE / "battery-native.json").read_text())

# Plate I: pitch-class economy per battery (the place skeleton).
names = list(res)
fig, ax = plt.subplots(figsize=(11, 6))
bottom = [0] * len(names)
colors = ["#7b2d8b", "#c9a227", "#2e7d4f", "#b03a2e",
          "#2471a3", "#ca6f1e", "#616a6b"]
for i, L in enumerate("ABCDEFG"):
    vals = [res[n]["pct"].get(L, 0) for n in names]
    ax.bar(names, vals, bottom=bottom, label=L, color=colors[i])
    bottom = [b + v for b, v in zip(bottom, vals)]
ax.set_ylabel("pitch-class share % (place/family skeleton)")
ax.set_title("PLATE I -- THE MAP SOUNDED: native-arm pitch-class economy\n"
             "South America leg, frozen battery units (Aymara DONE, not re-struck)")
ax.legend(title="pitch class", ncol=7, loc="upper center",
          bbox_to_anchor=(0.5, -0.14))
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
fig.savefig(HERE / "PLATE-I-THE-MAP.png", dpi=150)
plt.close(fig)

# Plate II: verification -- max TVD vs floor, verdict per battery.
fig, ax = plt.subplots(figsize=(11, 6))
tvd = [res[n]["max_tvd"] for n in names]
cols = ["#2e7d4f" if res[n]["verdict"] == "BUILT" else "#616a6b"
        for n in names]
ax.bar(names, tvd, color=cols)
ax.axhline(0.10, color="#b03a2e", linestyle="--",
           label="NOT-frequency floor TVD 0.10 (frozen)")
for i, n in enumerate(names):
    r = res[n]
    ax.text(i, tvd[i] + 0.012,
            f"{r['verdict']}\n{r['notes']} notes\n"
            f"NOTf {r['not_frequency_units']} key {r['key_units']} "
            f"phrase {r['phrase_units']}",
            ha="center", fontsize=8)
ax.set_ylabel("max unit TVD vs pooled-other")
ax.set_ylim(0, max(tvd) * 1.35)
ax.set_title("PLATE II -- VERIFICATION: frozen courts, honest verdicts\n"
             "green = composition BUILT in court (Deep Dive gate stands); "
             "grey = UNBUILT")
ax.legend()
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
fig.savefig(HERE / "PLATE-II-VERIFICATION.png", dpi=150)
plt.close(fig)
print("plates written")
# 93 -- Live, Love, and let Love, Live.
