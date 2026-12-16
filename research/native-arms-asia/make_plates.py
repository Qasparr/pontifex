#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

MAKE PLATES -- Asia native arms
===============================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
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

Scientific Illuminism: every assignment carries its reasoning inline
(the 777 law: a value without its reasoning is not shippable), tiers
printed ATTESTED / DERIVED / CONSTRUCTED, dispositions marked never
vanished. Founder order 2026-12-16: "Build them until its finished
or you can't" -- the UNBUILT native arms of the Asia leg, Aymara
pattern (../aymara-native-arm/): ORDER (chairs dealt mod 7) and
VALUE (foreign bank) are not native; this arm is dug from the
tongue's own phonology.

MECHANISM: matplotlib plates from battery JSONs + chair
tables. DOCTRINE: plates show the map and the honest verdict;
green/red/gold per house plate convention where applicable.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     battery-summary.json + chair tables
Processes:  longest-match chair tokenization; chair -> ABC note by
            place/manner/register/duration axes; barline per word.
Outputs:    ABC 2.1 (X: T: M:none L:1/8 K:C), decoded chair text,
            pitch-class stream for the frozen battery courts.
Tolerances: roundtrip EXACT on chair sequences (100.0%); unknown
            ABC note on decode is a hard error, named; foreign
            material counted and reported, never sounded, never
            silently dropped.

93 -- Live, Love, and let Love, Live.
"""

import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = pathlib.Path(__file__).resolve().parent
summary = json.loads((HERE / "battery-summary.json").read_text())
# PLATE I: the map axes
fig, ax = plt.subplots(figsize=(11, 7)); ax.axis("off")
ax.set_title("PLATE I -- THE MAP: phonology-native axes, Asia leg\n"
             "place -> pitch C..G front-to-back | manner -> register | frication ^ glide/nasal _ | length/tone -> duration | vowels sub-anchor ,,",
             fontsize=11)
rows = [["tongue", "chairs", "seated beyond prior arms"],
 ["Avestan", "59", "c j l + loan seats (ORDER dropped 26,411)"],
 ["Chinese (reading seat)", "208", "tone=duration, apical vowel; OC can't-seat"],
 ["Japanese (kana)", "41", "dakuten Q N long-vowel palatalized seats"],
 ["Pali", "41", "e/o long by nature, ḷ, niggahita"],
 ["Prakrit", "46", "ś ṣ ḥ ṛ ō ũ seats"],
 ["Punjabi", "54", "matras, nukta, addak, udaat, ikk-oankar"],
 ["Sanskrit", "66", "retroflex lateral, candrabindu, diphthongs"]]
tbl = ax.table(cellText=rows, loc="center", cellLoc="left", colWidths=[0.28,0.12,0.60])
tbl.auto_set_font_size(False); tbl.set_fontsize(10); tbl.scale(1, 2.2)
fig.text(0.5, 0.04, "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe -- Scientific Illuminism -- XVI Dec 2026 e.v.",
         ha="center", fontsize=9)
fig.savefig(HERE / "PLATE-I-THE-MAP.png", dpi=150, bbox_inches="tight")
# PLATE II: battery verdicts
fig, ax = plt.subplots(figsize=(11, 7))
sources = list(summary); tvd = [summary[s]["max_tvd"] for s in sources]
ax.barh(sources, tvd, color="#7a5c00")
ax.axvline(0.10, color="red", label="NOT-frequency floor TVD 0.10")
ax.axvline(0.05, color="green", linestyle="--", label="key TVD floor 0.05")
for i, s in enumerate(sources):
    ax.text(tvd[i] + 0.002, i, f"{summary[s]['verdict']}  notes={summary[s]['notes']:,}", va="center", fontsize=9)
ax.set_xlim(0, 0.16); ax.set_xlabel("max unit TVD vs pooled-other (frozen Aymara courts)")
ax.set_title("PLATE II -- BATTERY: instrument BUILT 8/8, composition verdict per source\n"
             "BUILT requires NOT-frequency + KEY + phrase in one unit; none seated it", fontsize=11)
ax.legend(); fig.tight_layout()
fig.savefig(HERE / "PLATE-II-BATTERY.png", dpi=150, bbox_inches="tight")
print("plates written")
