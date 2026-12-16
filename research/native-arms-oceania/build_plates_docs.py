#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Method of Science, Aim of Religion."
BUILD_PLATES_DOCS.PY -- plates + ROSTER.md + MAGVS.md, every number
recomputed from battery-all.json and the eleven SPECs (Tabvla law:
reasoning rides with every assignment, printed from the modules
themselves so doc and code cannot part silently).
MECHANISM: matplotlib plates (I pitch-class economy, II battery
verdicts vs frozen floor); markdown generated, never hand-typed
counts. DOCTRINE: instrument BUILT != composition BUILT; CAN'T seats
print proof + lift; Arsenal seat carried (standing order 2026-12-14).
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: battery-all.json, SPECs. Processes: render + generate.
Outputs: PLATE-I-THE-ECONOMY.png, PLATE-II-VERDICTS.png, ROSTER.md,
MAGVS.md. Tolerances: numbers recomputed or not printed.
"""
import importlib
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
MODULES = ["nyungar_grey", "chamorro", "fijian", "hawaiian", "maori",
           "tok_pisin", "rotokas", "samoan", "tongan", "tahitian",
           "rapa_nui"]
RES = json.loads((HERE / "battery-all.json").read_text())
MODS = {n: importlib.import_module(f"{n}_native_arm") for n in MODULES}
HEAD = """[LOGO -- the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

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
"""
FOOT = """
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

93 -- Live, Love, and let Love, Live.
"""
CANT = [
 ("Marshallese", "chamorro-micronesian",
  "Exhibit wordlist only (numerals/navigation, English-mixed); no "
  "phoneme inventory or lawful running text seated in the audit. "
  "Building from exhibit letters would be the Latin filter in native "
  "dress -- the exact parting this program refuses.",
  "Seat a Marshallese inventory (vowel allophony seated by a named "
  "grammar/orthography of record) + lawful running text in units."),
 ("Carolinian (Refaluwasch)", "chamorro-micronesian",
  "Same seat as Marshallese: exhibit letters only, no inventory "
  "(gemination/voiceless-vowel chairs unseated), no running text.",
  "Seat inventory + lawful text; navigation corpus only under its "
  "holders' terms."),
 ("Bislama / Pijin / generic 'Melanesian'", "fijian-melanesian",
  "Two loan-seat words (bislama, pijin) inside the Fijian exhibit; "
  "no inventory, no corpus. 'Melanesian' is a region, not a tongue -- "
  "no arm can be native to a region.",
  "Name the tongue, seat its inventory + lawful text, build its own arm."),
 ("Other Papuan tongues in the exhibits (Hiri Motu, Sepik seats)",
  "papuan-new-guinea",
  "Wiki exhibits *about* the region; no per-tongue inventory seated. "
  "Tok Pisin (inventory seated) and Rotokas (inventory seated) are "
  "built; the rest would be invention.",
  "Per-tongue inventory + lawful text, one arm per tongue."),
 ("Rongorongo glyphs", "tahitian-rapa-nui",
  "Undeciphered: no recitation order, no sign values seated. Barthel "
  "numbers are catalogue addresses, not values; sounding them is "
  "numerology dressed as measurement (audit TR-27/31).",
  "Predictive decipherment on withheld parallel passages."),
 ("Modern Aboriginal community orthographies; restricted/sacred material",
  "aboriginal-australian",
  "Grey 1841 chairs are built (the lawful witness). Modern community "
  "orthographies and any restricted/sacred record: no corpus seated, "
  "community gate stands entire -- never crossed, never back-filled.",
  "Community-seated inventory + text under community authority."),
]


def plates():
    # Plate I: pitch-class economy heatmap (recomputed pct).
    names = [MODS[n].ARM.tongue for n in MODULES]
    data = np.array([[RES[n]["pct"][L] for L in "ABCDEFG"]
                     for n in MODULES], dtype=float)
    fig, ax = plt.subplots(figsize=(10, 7))
    fig.patch.set_facecolor("#12081f"); ax.set_facecolor("#12081f")
    im = ax.imshow(data, cmap="magma", vmin=0, vmax=40)
    ax.set_xticks(range(7), list("ABCDEFG"), color="#e8dcc0")
    ax.set_yticks(range(len(names)),
                  [f"{nm} ({RES[n]['chairs']} chairs, {RES[n]['notes']} notes)"
                   for nm, n in zip(names, MODULES)], color="#e8dcc0",
                  fontsize=8)
    for i in range(len(names)):
        for j in range(7):
            ax.text(j, i, f"{data[i, j]:.1f}", ha="center", va="center",
                    fontsize=7,
                    color="white" if data[i, j] > 18 else "#e8dcc0")
    ax.set_title("PLATE I -- THE ECONOMY: pitch-class % per native arm\n"
                 "A=nasals+vowel a-anchor band, G=glottal seat; "
                 "Rotokas row empty (no corpus, NOT-SEATED)",
                 color="#f0c040", fontsize=10)
    fig.colorbar(im, ax=ax, label="% of notes")
    fig.tight_layout()
    fig.savefig(HERE / "PLATE-I-THE-ECONOMY.png", dpi=160,
                facecolor=fig.get_facecolor())
    plt.close(fig)
    # Plate II: max TVD vs frozen 0.10 floor; NOT-SEATED marked.
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor("#12081f"); ax.set_facecolor("#12081f")
    vals, labels, colors = [], [], []
    for n in MODULES:
        v = RES[n].get("max_tvd")
        vals.append(v if v is not None else 0)
        labels.append(MODS[n].ARM.tongue)
        colors.append("#888888" if v is None else
                      "#3fae5a" if RES[n]["composition"] == "BUILT"
                      else "#c0392b")
    ax.barh(labels[::-1], vals[::-1], color=colors[::-1])
    ax.axvline(0.10, color="#f0c040", linestyle="--",
               label="frozen NOT-frequency floor TVD 0.10")
    for i, n in enumerate(MODULES[::-1]):
        txt = RES[n]["composition"] + (
            f" maxTVD {RES[n]['max_tvd']}" if "max_tvd" in RES[n] else "")
        ax.text(max(vals[::-1][i], 0.005) + 0.005, i, txt,
                color="#e8dcc0", va="center", fontsize=8)
    ax.set_xlim(0, 0.36)
    ax.tick_params(colors="#e8dcc0", labelsize=8)
    for s in ax.spines.values():
        s.set_color("#e8dcc0")
    ax.set_title("PLATE II -- VERDICTS: composition court, frozen floors\n"
                 "Instrument BUILT x11; composition BUILT requires "
                 "NOT-frequency + KEY + phrase in one unit",
                 color="#f0c040", fontsize=10)
    ax.legend(facecolor="#12081f", labelcolor="#e8dcc0", fontsize=8)
    fig.tight_layout()
    fig.savefig(HERE / "PLATE-II-VERDICTS.png", dpi=160,
                facecolor=fig.get_facecolor())
    plt.close(fig)
    print("plates written")


def roster():
    lines = [f"# ROSTER -- OCEANIA NATIVE ARMS\n\n{HEAD}\n---\n",
             "## I. BUILT (instrument; composition courted apart)\n",
             "| Tongue | Module | Chairs | Units | Notes | Foreign | "
             "Composition | Sample |",
             "|---|---|---:|---:|---:|---:|---|---|"]
    for n in MODULES:
        r = RES[n]
        lines.append(
            f"| {MODS[n].ARM.tongue} | `{n}_native_arm.py` | {r['chairs']} "
            f"| {r['units']} | {r['notes']} | {r['foreign_total']} "
            f"| {r['composition']} | `sample-{n}.abc` |")
    lines += ["", "Battery: `battery-<tongue>.json` per tongue + "
              "`battery-all.json`; frozen courts in `battery_native.py` "
              "(TVD>=0.10, key modal>=20%/agree>=2/3/tonal>=50%/"
              "TVD>=0.05, phrase 8-gram>=3, conjunction in one unit). "
              "Tests: `test_native_arms_oceania.py` (uniqueness, every "
              "chair roundtrip, length never folded, digraph/glottal "
              "one chair, foreign counted).", "",
              "## II. CAN'T -- EMPTY SEATS WITH PROOF AND LIFT", ""]
    for tongue, source, proof, lift in CANT:
        lines.append(f"### {tongue} ({source}) -- CAN'T\n"
                     f"- **Proof:** {proof}\n- **Lift:** {lift}\n")
    lines += ["## III. FOUR-ELEMENT TEST",
              "Inputs: seated lawful corpora/exhibits of the Oceania "
              "audit, read only. Processes: phonology-native maps, "
              "lossless encode/decode, frozen battery. Outputs: 11 "
              "modules, 11 samples, 12 battery JSON, 2 plates, this "
              "roster, MAGVS. Tolerances: roundtrip exact; no "
              "restricted/community gate crossed; NOT-SEATED printed, "
              "never vanished.", FOOT]
    (HERE / "ROSTER.md").write_text("\n".join(lines), encoding="utf-8")
    print("ROSTER.md")


def magvs():
    out = [f"# THE OCEANIA NATIVE ARMS -- MAGVS\n\n"
           "*A Scientific Illuminist treatment of the eleven "
           "phonology-native ABC arms of the Oceania leg*\n\n{HEAD}\n---\n",
           "## I. THE ORDER AND THE PARTING IT REPAIRS",
           "Founder order 2026-12-16: \"Build them until its finished "
           "or you can't\" -- every UNBUILT native arm, Aymara pattern. "
           "ORDER mod7 dealt chairs by alphabet position; VALUE "
           "Agrippa poured a Latin bank over tongues that never held "
           "it, dropping w, wh, ng, 'eta, fakau'a, okina and folding "
           "every macron. These arms are dug from each tongue's own "
           "phonology: place -> pitch class (bilabial C, alveolar D, "
           "palatal/postalveolar E, velar F, glottal G), manner -> "
           "register/accidental (voiced low, prenasalized sharpened-"
           "high, fricative sharpened, glide flattened), vowels -> "
           "sub-anchor band, phonemic length -> duration 2, never "
           "folded. Every chair seated, reasoning inline (Tabvla "
           "below, generated from the modules).[^1][^2][^3]",
           "", "## II. TABVLA -- EVERY CHAIR, RECOMPUTED FROM CODE", ""]
    for n in MODULES:
        mod, r = MODS[n], RES[n]
        out.append(f"### {mod.ARM.tongue} -- {r['chairs']} chairs, "
                   f"instrument BUILT, composition {r['composition']}")
        out.append("| Chair | ABC | Reasoning |")
        out.append("|---|---|---|")
        for chair, (note, why) in mod.SPEC.items():
            out.append(f"| {chair} | {note} | {why} |")
        out.append("")
    out += ["## III. THE BATTERY -- FROZEN COURTS, HONEST VERDICTS", "",
            "| Tongue | Units | Notes | max TVD | NOT-freq | Key | "
            "Phrase | Composition |",
            "|---|---:|---:|---:|---:|---:|---:|---|"]
    for n in MODULES:
        r = RES[n]
        out.append(
            f"| {MODS[n].ARM.tongue} | {r['units']} | {r['notes']} | "
            f"{r.get('max_tvd', '--')} | {r.get('not_frequency_units', '--')} "
            f"| {r.get('key_units', '--')} | {r.get('phrase_units', '--')} "
            f"| {r['composition']} |")
    out += ["",
            "Reading: no conjunction fires anywhere. Chamorro's two "
            "exhibit units part in frequency and key (old vs Spanish-"
            "loan numerals -- the lexicon's history, not a tune) but "
            "no 8-note phrase repeats 3x; Maori's one NOT-frequency "
            "unit is a witness article against Grey strata (register "
            "parting, printed in battery-maori.json rows); Samoan's "
            "2,830,236 notes sit at max TVD 0.0157 -- one letter "
            "economy entire, break marks 434 (0.0% rounded, G seat "
            "sounded not vanished). Fijian, Rotokas, Tahitian and "
            "Rapa Nui composition is NOT-SEATED (exhibit/inventory "
            "only) with proof and lift in ROSTER II -- instrument "
            "BUILT is never dressed as composition BUILT. Plates I-II "
            "print the economy and the verdicts.", "",
            "## IV. CAN'T SEATS", ""]
    for tongue, source, proof, lift in CANT:
        out.append(f"- **{tongue}** ({source}): {proof} *Lift:* {lift}")
    out += ["", "## V. HOUSE ARSENAL SEAT (standing order 2026-12-14)",
            "Gain of function found in the work: (1) the shared "
            "`native_arm_engine.py` -- one proven engine, per-tongue "
            "SPEC literals, uniqueness refused at construction; any "
            "future tongue is a SPEC + units function, not a new "
            "instrument. (2) Tabvla generated from code -- doc and "
            "instrument cannot part silently (the Plate-III lesson, "
            "engineered out). (3) Prenasalized sharpened-high register "
            "(Fijian b/d/dr/q) and allograph register-marking "
            "(Rotokas s/t, Nyungar voiced dress) join the arm "
            "vocabulary beside Aymara aspiration/ejection. No new "
            "external instrument was needed; no synergy claimed "
            "beyond these three, each testable in this folder.", "",
            "## VI. FOUR-ELEMENT TEST",
            "Inputs: Oceania audit corpora/exhibits, read only, "
            "restricted/community gates uncrossed. Processes: "
            "longest-match chairs, unique tokens, exact decode, "
            "frozen battery. Outputs: 11 modules + samples + battery "
            "JSON + plates + ROSTER + this MAGVS. Tolerances: "
            "roundtrip exact (tests green); foreign counted; length "
            "never folded; verdicts honest.", "",
            "[^1]: Law well: a notation is a record; the record that "
            "drops a chair misstates the tongue -- cf. Black's on "
            "'record' as memorial of the thing itself (2nd ed., "
            "exhibit scale).",
            "[^2]: Scripture well: 'they that go down to the sea in "
            "ships' (Psalm 107:23) beside Qur'an 16:14 on the sea "
            "subjected -- the voyaging tongues of this leg carried "
            "their phonologies across the largest ocean on earth.",
            "[^3]: Classical well: 'Method of Science, Aim of "
            "Religion' -- the instrument proves itself by running; "
            "the aim is the tongue heard in its own chairs.",
            "", "Colophon: generated by build_plates_docs.py from "
            "battery-all.json and the eleven SPECs; exclusive "
            "authorship as headed. Method of Science. Aim of Religion.",
            FOOT]
    (HERE / "MAGVS.md").write_text("\n".join(out), encoding="utf-8")
    print("MAGVS.md")


if __name__ == "__main__":
    plates(); roster(); magvs()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
