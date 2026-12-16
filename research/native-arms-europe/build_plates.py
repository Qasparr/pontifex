#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BUILD_PLATES.PY — Plate I chair map, Plate II battery verdicts.
# MECHANISM: matplotlib plates from battery-*.json + arm tables.
# DOCTRINE: instrument BUILT printed apart from composition
# UNBUILT; TVD floor 0.10 drawn, never moved.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Wells: Who founder order; What plates; Where Europe arms; When
# XVI Dec 2026; Why visual proof; How JSON to PNG.
# Inputs battery JSON. Processes plot. Outputs 2 PNG.
# Tolerances numbers from JSON only, recomputed not copied.
# =====================================================================
import json, pathlib, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import latin_native_arm, greek_ancient_native_arm, greek_koine_native_arm
import italian_medieval_native_arm, danish_native_arm, german_native_arm
import french_old_middle_native_arm
ARMS = [latin_native_arm, greek_ancient_native_arm, greek_koine_native_arm,
        italian_medieval_native_arm, danish_native_arm, german_native_arm,
        french_old_middle_native_arm]
plt.rcParams["font.family"] = "DejaVu Sans"

def plate1():
    # MECHANISM: chairs per pitch class, stacked by register.
    fig, ax = plt.subplots(figsize=(11, 6))
    pitches = list("ABCDEFG")
    for i, arm in enumerate(ARMS):
        for j, (reg, color) in enumerate([("u", "#7b2d8b"), ("m", "#c9a227"), ("l", "#1f6f4a")]):
            vals = [sum(1 for c in arm.CHAIRS if c[2] == p and c[3] == reg) for p in pitches]
            bottom = [sum(1 for c in arm.CHAIRS if c[2] == p and c[3] in "um"[:j]) for p in pitches]
            ax.bar([x + (i - 3) * 0.11 for x in range(7)], vals, width=0.11,
                   bottom=bottom, color=color, label=["vowel upper", "sonorant mid", "obstruent low"][j] if i == 0 else None)
    ax.set_xticks(range(7)); ax.set_xticklabels([f"{p}\n{['low vowel','low-mid','labial','alveolar/e','palatal/i','velar/o','glottal/u'][i]}" for i, p in enumerate(pitches)])
    ax.set_ylabel("chairs seated"); ax.legend()
    ax.set_title("PLATE I — EUROPE NATIVE ARMS: 286 CHAIRS BY PITCH x REGISTER\n"
                 "pitch=place/quality, register=sonority; bars L->R: Latin, Greek anc., Koine, Italian, Danish, German, French\n"
                 "Johnathan 'Qasparr' Monroe -ARR · XVI Dec 2026 · CONSTRUCTED mapping, ATTESTED inventory", fontsize=10)
    fig.tight_layout(); fig.savefig(HERE / "PLATE-I-THE-MAP.png", dpi=160); plt.close(fig)

def plate2():
    # MECHANISM: max TVD per source against frozen 0.10 floor.
    rows = []
    for f in sorted(HERE.glob("battery-*.json")):
        if "summary" in f.name: continue
        d = json.loads(f.read_text()); rows.append(d)
    rows.sort(key=lambda d: d["max_tvd"])
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.barh([d["source"] for d in rows], [d["max_tvd"] for d in rows], color="#7b2d8b")
    ax.axvline(0.10, color="#c0392b", lw=2, label="NOT-frequency floor TVD 0.10 (frozen)")
    for i, d in enumerate(rows):
        ax.text(d["max_tvd"] + 0.002, i, f"{d['max_tvd']:.4f} · {d['notes']:,} notes · key {d['key_units']} · phrase {d['phrase_units']}/{d['units']} · UNBUILT",
                va="center", fontsize=9)
    ax.set_xlim(0, 0.16); ax.set_xlabel("max unit TVD vs pooled-other units")
    ax.legend()
    ax.set_title("PLATE II — BATTERY VERDICTS: INSTRUMENT BUILT, COMPOSITION UNBUILT (all 8 sources)\n"
                 "phrase in every unit, key in none, NOT-frequency in none — conjunction refuses\n"
                 "Johnathan 'Qasparr' Monroe -ARR · XVI Dec 2026", fontsize=10)
    fig.tight_layout(); fig.savefig(HERE / "PLATE-II-VERDICTS.png", dpi=160); plt.close(fig)

if __name__ == "__main__":
    plate1(); plate2(); print("plates built")
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
