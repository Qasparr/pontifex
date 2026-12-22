#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
BUILD_PLATE.PY -- PLATE I, the eight strikes at a glance
=======================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: reads audit.json (the struck record, never recomputes
a court) and draws three panels: pooled pitch-class share
Design I vs II per tongue; legs fired per battery; nearest-seat
TVD against its chair ceiling and the frozen 0.10 floor.
DOCTRINE: a plate is a witness, not a verdict -- every number
on it is copied from audit.json, and UNBUILT prints on its face.
Inputs: audit.json. Outputs: PLATE-I-THE-EIGHT-STRIKES.png.
Tolerances: values labelled to the audit's own rounding.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import json
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent


def main():
    audit = json.loads((HERE / "audit.json").read_text(
        encoding="utf-8"))
    bat = audit["batteries"]
    fig, axes = plt.subplots(1, 3, figsize=(16, 5.2))
    fig.patch.set_facecolor("#101018")
    for ax in axes:
        ax.set_facecolor("#181824")
        ax.tick_params(colors="#e8e0c8", labelsize=8)
        for spine in ax.spines.values():
            spine.set_color("#8a7f5c")
        ax.title.set_color("#e8e0c8")

    # Panel 1: pooled A-G share, Design I vs II (expanded seat).
    ax = axes[0]
    labels = list("ABCDEFG")
    x = range(7)
    for i, (key, style) in enumerate((
            ("ojibwe/design-i/expanded", "-o"),
            ("ojibwe/design-ii/expanded", "-s"),
            ("mohawk/design-i/expanded", "--o"),
            ("mohawk/design-ii/expanded", "--s"))):
        pct = [bat[key]["pct"][L] for L in labels]
        ax.plot(x, pct, style, label=key.replace("/expanded", ""))
    ax.set_xticks(list(x), labels)
    ax.set_ylabel("pooled pitch-class %", color="#e8e0c8")
    ax.set_title("Pooled A-G: place (I) vs sonority (II)")
    ax.legend(fontsize=7, facecolor="#181824",
              labelcolor="#e8e0c8")

    # Panel 2: legs fired per battery (units), conjunction = 0.
    ax = axes[1]
    keys = list(bat)
    short = [k.replace("ojibwe", "oj").replace("mohawk", "moh")
             .replace("design-", "D").replace("original", "orig")
             .replace("expanded", "exp") for k in keys]
    for j, field in enumerate(("not_frequency_units", "key_units",
                               "phrase_units")):
        vals = [bat[k][field] for k in keys]
        ax.bar([i + (j - 1) * 0.27 for i in range(len(keys))],
               vals, width=0.27,
               label=field.replace("_units", ""))
    ax.set_xticks(range(len(keys)), short, rotation=38,
                  ha="right", fontsize=7)
    ax.set_ylabel("units firing leg", color="#e8e0c8")
    ax.set_title("Legs per battery -- conjunction 0/8 UNBUILT")
    ax.legend(fontsize=7, facecolor="#181824",
              labelcolor="#e8e0c8")

    # Panel 3: nearest seat TVD vs chair ceiling vs 0.10 floor.
    ax = axes[2]
    names, tvds, ceilings = [], [], []
    for key in keys:
        n = bat[key]["nearest"][0]
        names.append(n["unit"].replace("opd-speaker-", "oj-")
                     .replace("onasakenrat1880-", "")
                     .replace("hale1883-canienega-oratory",
                              "hale-oratory"))
        tvds.append(n["tvd"])
        ceilings.append(n["chair_tvd_ceiling"])
    y = range(len(keys))
    ax.barh([i + 0.2 for i in y], ceilings, height=0.4,
            label="chair TVD ceiling")
    ax.barh([i - 0.2 for i in y], tvds, height=0.4,
            label="nearest TVD struck")
    ax.axvline(0.10, color="#d4af37", linestyle="--",
               label="NOT-frequency floor 0.10 (frozen)")
    ax.set_yticks(list(y), names, fontsize=7)
    ax.set_xlabel("TVD vs pooled-other", color="#e8e0c8")
    ax.set_title("Nearest seats vs ceiling and floor")
    ax.legend(fontsize=7, facecolor="#181824",
              labelcolor="#e8e0c8")

    fig.suptitle(
        "PLATE I -- THE EIGHT STRIKES: Ojibwe/Mohawk Design I/II "
        "x original/expanded, frozen courts, composition "
        "UNBUILT 8/8\nJohnathan 'Qasparr' Monroe -ARR | "
        "Method of Science, Aim of Religion",
        color="#e8e0c8", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    out = HERE / "PLATE-I-THE-EIGHT-STRIKES.png"
    fig.savefig(out, dpi=170, facecolor=fig.get_facecolor())
    print("wrote", out)


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
