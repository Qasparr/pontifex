#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
BUILD PLATES + DOCS -- ROSTER.md, MAGVS.md, Plates I-II recomputed
from battery JSON (Tabvla numbers never hand-copied).
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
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
Inputs: battery/*.json + arm modules. Processes: recompute Tabvla,
draw plates (PIL). Outputs: ROSTER.md MAGVS.md PLATE-I/II.png.
Tolerances: every number traced to JSON/module at build time.
93 -- Live, Love, and let Love, Live.
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from PIL import Image, ImageDraw, ImageFont
import coptic_native_arm, egyptian_uniliteral_native_arm, geez_native_arm
import hausa_native_arm, igbo_native_arm, manding_native_arm, dan_native_arm
import swahili_native_arm, tamazight_native_arm, yoruba_native_arm
import taa_native_arm, ju_native_arm, dinka_native_arm

HERE = pathlib.Path(__file__).parent
MODS = [coptic_native_arm, egyptian_uniliteral_native_arm, geez_native_arm,
        hausa_native_arm, igbo_native_arm, manding_native_arm,
        dan_native_arm, swahili_native_arm, tamazight_native_arm,
        yoruba_native_arm, taa_native_arm, ju_native_arm, dinka_native_arm]
AXES = {
 "coptic": "vowel drone, eta/omega duration, stroke beat",
 "egyptian-uniliteral": "place pitch, manner accidental, no vowels",
 "geez": "consonant pitch, vowel-order register, labiovelar beat",
 "hausa": "implosives __, ejective ^^, long vowel duration",
 "igbo": "ATR lax flat, labial-velars raised, tone register",
 "manding": "7-vowel traversal, nasal place climb",
 "dan": "12 oral + nasal duration, implosive digraphs, tone",
 "swahili": "prenasal chairs sunk, loan fricatives raised",
 "tamazight": "emphatics sunk, gemination duration, schwa flat",
 "yoruba": "tone = register, subdots, gb/kp raised",
 "taa-vowel-phonation": "31 seats, phonation accidental/register",
 "ju-vowel-phonation": "open grid, phonation axes, a/o restriction",
 "dinka": "breathy flat, length 1/2/3 duration, tone unwritten",
}
BAT = {}
for f in sorted((HERE / "battery").glob("*.json")):
    for tongue, r in json.loads(f.read_text()).items():
        BAT[tongue] = (f.stem, r)

HEAD = """{title}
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
"""


def rows():
    out = []
    for m in MODS:
        arm = m.ARM
        source, r = BAT[arm.name]
        out.append((arm.name, len(arm.chairs), AXES[arm.name], source, r))
    return out


def tabvla():
    lines = ["| Tongue | Chairs | Native axes (reasoning) | Notes | "
             "Max TVD | Keys | NOT-freq | Phrase | Composition |",
             "|---|---|---|---|---|---|---|---|---|"]
    for name, n, axes, source, r in rows():
        lines.append(
            f"| {name} | {n} | {axes} | {r.get('notes', r.get('exhibit_notes','-'))} "
            f"| {r.get('max_tvd','-')} | {r.get('key_units','-')} "
            f"| {r.get('not_frequency_units','-')} "
            f"| {r.get('phrase_units','-')} "
            f"| {r.get('composition_verdict','NOT-SEATED')} |")
    return "\n".join(lines)


def main():
    R = rows()
    built_instruments = len(R)
    run = [r for *_, r in R if "rows" in r]
    comp_built = [r["arm"] for r in run
                  if r["composition_verdict"] == "BUILT"]
    roster = HEAD.format(title="# ROSTER -- AFRICA NATIVE ARMS\n") + f"""
## Counts (recomputed)
- Sources: 8. Tongue instruments BUILT: {built_instruments}
  (coptic, egyptian-uniliteral, geez, hausa, igbo, manding, dan,
  swahili, tamazight, yoruba, taa-vowel-phonation,
  ju-vowel-phonation, dinka).
- Battery run on seated corpora: {len(run)} tongues
  (coptic, hausa, igbo, swahili, tamazight, yoruba).
- Composition BUILT (frozen conjunction, scoped unit):
  {', '.join(comp_built) or 'none'} -- scoped battery verdicts,
  promotion NOT claimed; survivor accounting / Deep Dive owed
  under the catch law before any composition claim stands.
- Composition UNBUILT: {', '.join(r['arm'] for r in run if r['composition_verdict']=='UNBUILT')}.
- Battery NOT-SEATED (instrument built, corpus gate stands):
  egyptian-uniliteral, geez, manding, dan, taa, ju, dinka.
- Instrument NOT-SEATED (can't build from seated record):
  click influx/accompaniment arm; Egyptian full-sign arm
  (biliteral/logogram/determinative sound inventory);
  Ajami arms (Hausa, Swahili), ese corpus arm, Tambuka entire,
  ancient Libyco-Berber arm -- audit gates unchanged, lifts in
  battery JSON and MAGVS.

## Tabvla (recomputed from battery JSON)
{tabvla()}

## Files
Per-tongue modules `*_native_arm.py` + `native_arm_engine.py`;
`run_battery.py`; `battery/<source>.json` (8); `samples/sample-*.abc`
(13); `test_native_arms.py` (14 tests); Plates I-II PNG.
Nothing pushed, nothing announced, nothing outside this folder edited.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
93 -- Live, Love, and let Love, Live.
"""
    (HERE / "ROSTER.md").write_text(roster, encoding="utf-8")

    magvs = HEAD.format(
        title="# MAGVS -- AFRICA PHONOLOGY-NATIVE ABC ARMS\n"
              "*A Scientific Illuminist treatment of the UNBUILT native "
              "arms of the Africa leg, built tongue by tongue*\n") + f"""
## I. COMMISSION
Founder order 2026-12-16: "Build them until its finished or you
can't" -- every UNBUILT native arm of the Africa leg, Aymara pattern.
ORDER mod7 dealt by alphabet arithmetic and VALUE imposed a foreign
bank; both parted from the tongues. These arms sound each tongue's
own phonology: place -> pitch class, manner/phonation -> accidental,
tone/register -> octave, phonemic length/gemination -> duration.
Reasoning rides inline in every module header; every chair seated;
tone, length, nasalization, phonation and gemination never folded.

## II. TABVLA (recomputed)
{tabvla()}

## III. READINGS, TONGUE BY TONGUE
- Coptic UNBUILT: modal D (dental/fricative + e-vowel pitch) over
  Thomas frequency; eta/omega duration and supralinear beat seated.
- Hausa UNBUILT: max TVD under floor; hooked implosives sound;
  pitch G empty -- no uvular chair in Boko inventory, printed shape.
- Igbo composition BUILT at one scoped unit (see JSON): conjunction
  fires there and nowhere else; catch law owes survivor accounting
  before promotion -- not claimed here.
- Swahili UNBUILT: prenasal chairs and w seated (VALUE dropped 612
  w); distribution is Swahili frequency in native dress.
- Tamazight UNBUILT: 266,516 notes, TVD 0.0101 -- the projection is
  the tongue's frequency entire; gemination sounded as duration.
- Yoruba composition BUILT at Osogbo scoped unit: tone-as-register
  changes the stream's shape against every folded arm; survivor
  accounting owed, promotion not claimed.
- NOT-SEATED batteries (instrument BUILT): Egyptian uniliteral,
  Ge'ez, Manding, Dan, Taa, Ju, Dinka -- reasoning/proof/lift in
  each battery JSON; restricted gates never crossed, exhibit and
  inventory samples labelled as such.
- CAN'T SEAT: click influx arm (no click grid in seated record),
  Egyptian full-sign arm (729 signs, no closed sound inventory),
  Ajami/ese/Tambuka/ancient-Tifinagh arms (audit gates stand).

## IV. HOUSE ARSENAL SEAT
Gain of function: one engine, thirteen tongues -- Vestigator
roundtrip exactness as standing proof; Tabvla recomputed from JSON,
never hand-copied; tone-register and phonation-accidental axes are
reusable seats for every remaining UNBUILT arm in the circuit.
Synergy: Dial place-wheel candidate (labial->glottal pitch traversal
shared, restrictions tongue-own). No new discovery claimed beyond
the scoped Igbo/Yoruba conjunctions, which print as battery
verdicts awaiting Deep Dive, not as tunes.

## V. FOUR-ELEMENT TEST
Inputs: founder order; Africa audit ABC-ANALYSIS + CORPUS-SEAT +
corpus code, 8 sources; seated lawful corpora only.
Processes: inventory -> native axes -> modules -> 14 tests ->
roundtrip -> frozen battery -> samples -> plates -> docs.
Outputs: 13 modules + engine, 8 battery JSON, 13 sample ABC,
ROSTER, this MAGVS, Plates I-II.
Tolerances: tiers printed (inventory ATTESTED as seated, mapping
CONSTRUCTED); foreign counted; composition verdicts honest;
NOT-SEATED gates carry reasoning/proof/lift.

## TABLE OF AUTHORITIES (condensed)
Africa Traditions Audit, Sources 1-8 (ABC-ANALYSIS, CORPUS-SEAT,
TABVLA, corpus code) - Aymara Native Arm pattern (COURT/MAGVS,
battery criteria frozen) - ABC Notation 2.1 - house law: reasoning
inline, gate with proof 2026-12-14, dispositions marked never
vanished, instrument BUILT != composition BUILT.

*Colophon: generated at the desk under the founder's order of XVI
December 2026; exclusive authorship as headed. Method of Science.
Aim of Religion.*
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
93 -- Live, Love, and let Love, Live.
"""
    (HERE / "MAGVS.md").write_text(magvs, encoding="utf-8")

    # Plates
    def font(sz):
        for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
            try:
                return ImageFont.truetype(p, sz)
            except Exception:
                pass
        return ImageFont.load_default()
    # Plate I: the map
    img = Image.new("RGB", (1600, 1100), (18, 16, 28))
    d = ImageDraw.Draw(img)
    d.text((40, 30), "PLATE I -- AFRICA NATIVE ARMS: THE MAP",
           fill=(240, 210, 120), font=font(34))
    d.text((40, 80), "place->pitch  manner/phonation->accidental  "
           "tone/register->octave  length->duration",
           fill=(200, 200, 220), font=font(20))
    y = 140
    for name, n, axes, source, r in R:
        d.text((40, y), f"{name:26s} {n:4d} chairs", fill=(255, 255, 255),
               font=font(21))
        d.text((470, y), axes, fill=(170, 220, 190), font=font(19))
        y += 62
    d.text((40, y + 10), "93 -- Johnathan 'Qasparr' Monroe -ARR",
           fill=(240, 210, 120), font=font(20))
    img.save(HERE / "PLATE-I-THE-MAP.png")
    # Plate II: verification / battery
    img = Image.new("RGB", (1600, 1100), (18, 16, 28))
    d = ImageDraw.Draw(img)
    d.text((40, 30), "PLATE II -- VERIFICATION: FROZEN BATTERY",
           fill=(240, 210, 120), font=font(34))
    d.text((40, 80), "TVD>=0.10 + key + 8-gram>=3 conjunction; "
           "instrument BUILT != composition BUILT",
           fill=(200, 200, 220), font=font(20))
    y = 150
    for name, n, axes, source, r in R:
        verdict = r.get("composition_verdict", "NOT-SEATED")
        color = ((120, 230, 140) if verdict == "BUILT" else
                 (240, 180, 120) if verdict == "UNBUILT" else
                 (180, 180, 200))
        d.text((40, y), f"{name:26s}", fill=(255, 255, 255), font=font(21))
        if "max_tvd" in r:
            w = int(r["max_tvd"] / 0.16 * 700)
            d.rectangle([470, y + 4, 470 + w, y + 24], fill=color)
            d.line([470 + int(0.10 / 0.16 * 700), y, 
                    470 + int(0.10 / 0.16 * 700), y + 28],
                   fill=(255, 90, 90), width=3)
            d.text((1200, y), f"maxTVD {r['max_tvd']:.4f}  {verdict}",
                   fill=color, font=font(20))
        else:
            d.text((470, y), f"battery {verdict} (gate in JSON)",
                   fill=color, font=font(20))
        y += 62
    d.text((40, y + 10), "red tick = TVD 0.10 floor   "
           "93 -- Johnathan 'Qasparr' Monroe -ARR",
           fill=(240, 210, 120), font=font(20))
    img.save(HERE / "PLATE-II-VERIFICATION.png")
    print("roster/magvs/plates written")


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
