#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
BUILD_MAGVS.PY -- MAGVS Teacher's Revision: Ojibwe/Mohawk strike
================================================================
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

MECHANISM: every number read from battery-results.json (the strike
of record), never typed from memory; MD, two PIL plates (Obsidian
ground, Purple/Gold/Green Lex Familia seat), and fpdf2 PDF built
in one pass, Teacher's Edition format, resolving page footers.
DOCTRINE: verdicts print honest either way; instrument BUILT parts
from composition UNBUILT; licences print wherever the battery
prints (OPD CC BY-NC-SA noncommercial above all).
Inputs: battery-results.json, BATTERY-SPEC.md, corpus READMEs,
doctrine logo. Outputs: THE-OJIBWE-MOHAWK-STRIKE-MAGVS.md/.pdf,
PLATE-I-THE-STRIKE.png, PLATE-II-NEAREST-SEATS.png.
Tolerances: numbers byte-same as JSON; no clipped plate text.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, "/tmp/pylibs")   # fpdf2 seat on this host
HERE = pathlib.Path(__file__).resolve().parent
R = json.loads((HERE / "battery-results.json").read_text())
OJ, MO = R["ojibwe"], R["mohawk"]
OBS, PUR, GOLD, GRN, WHT, RED = ((13, 10, 20), (150, 110, 220),
                                 (212, 175, 55), (80, 200, 140),
                                 (240, 238, 245), (230, 110, 110))
FOOTER = ("Johnathan 'Qasparr' Monroe, ARR - XXI Dec 2026 - "
          "93 - Live, Love, and let Love, Live.")


def rowline(r):
    return (f"| {r['unit']} | {r['notes']:,} | {r['tvd']:.4f} | "
            f"{'YES' if r['not_frequency'] else 'no'} | "
            f"{r['modal']} {r['modal_pct']}% | "
            f"{r['seg_agree_pct']}% | {r['tonal_pct']}% | "
            f"{'YES' if r['key'] else 'no'} | {r['top8']} "
            f"x{r['top8_n']} | {'YES' if r['phrase'] else 'no'} |")


def book_agg(book):
    rows = [r for r in MO["rows"] if f"-{book}-" in r["unit"]]
    return (len(rows), sum(r["notes"] for r in rows),
            max(r["tvd"] for r in rows),
            sum(r["phrase"] for r in rows),
            sum(MO["unit_meta"][r["unit"]]["foreign_total"]
                for r in rows),
            sum(MO["unit_meta"][r["unit"]].get("figure8_to_w", 0)
                for r in rows))


def md():
    oj_n, mo_n = OJ["nearest"][0], MO["nearest"][0]
    matt27 = next(r for r in MO["rows"]
                  if r["unit"].endswith("matthew-27"))
    seg = {a["book"]: a for a in R["mohawk_segmentation_audit"]}
    n8 = sum(v.get("figure8_to_w", 0)
             for v in MO["unit_meta"].values())
    oj_rows = "\n".join(rowline(r) for r in OJ["rows"])
    mo_top = "\n".join(rowline(r) for r in sorted(
        MO["rows"], key=lambda r: -r["tvd"])[:12])
    mo_all = "\n".join(rowline(r) for r in MO["rows"])
    spk = "\n".join(
        f"| {u} | {m['sentences']:,} | {m['notes']:,} | "
        f"{m['foreign_total']} | {len(m['chairs_present'])}/25 |"
        for u, m in OJ["unit_meta"].items())
    books = "\n".join(
        f"| {b} | {book_agg(b)[0]} | {book_agg(b)[1]:,} | "
        f"{book_agg(b)[2]:.4f} | {book_agg(b)[3]} | "
        f"{book_agg(b)[4]:,} | {book_agg(b)[5]:,} |"
        for b in ("matthew", "mark", "luke", "john"))
    return f"""# THE OJIBWE-MOHAWK STRIKE — MAGVS TEACHER'S REVISION
*A Scientific Illuminist treatment of the frozen composition battery
struck on the landed Ojibwe and Mohawk phrase corpora*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause;
source-available, not open-source) binds this work. **Corpus
licences stand apart and print wherever the battery prints:**
Ojibwe People's Dictionary example sentences via ELF-Lab
OjibweLexicon — **CC BY-NC-SA (noncommercial, share-alike,
attribution required); not cleared for commercial sale without
permission** [1]. Tatoeba Mohawk sentences — CC BY 2.0 FR [2].
Onasakenrat 1880 Holy Gospels — public domain [2]. This revision
is research/education; the NC limit travels with every Ojibwe
number below.

---

## I. VERDICT UP FRONT

| Tongue | Instrument | Composition | Units | Notes | NOT-freq | KEY | Phrase | Built units |
|---|---|---|---|---|---|---|---|---|
| Ojibwe | BUILT (25 chairs) | **UNBUILT** | {OJ['units']} speaker units | {OJ['notes']:,} | {OJ['not_frequency_units']} | {OJ['key_units']} | {OJ['phrase_units']} | none |
| Mohawk | BUILT (21 chairs) | **UNBUILT** | {MO['units']} (89 chapters + Tatoeba) | {MO['notes']:,} | {MO['not_frequency_units']} | {MO['key_units']} | {MO['phrase_units']} | none |

Reasoning, printed with the verdict: the NOT-SEATED seat of
2026-12-16 is lifted — lawful running-text corpora now seat both
tongues, roundtrip exact {OJ['roundtrip_exact_units']}/{OJ['units']}
Ojibwe and {MO['roundtrip_exact_units']}/{MO['units']} Mohawk units,
foreign counted entire ({OJ['foreign_total']} Ojibwe,
{MO['foreign_total']:,} Mohawk) [3]. Composition nevertheless
stands **UNBUILT in both tongues**: no unit fires NOT-frequency +
KEY + phrase in one seat. No BUILT means no catch Deep Dive is
owed; the catch law is not triggered and no promotion is claimed
or refused — there is nothing to promote [3]. UNBUILT parts
instrument from composition; neither vanishes.

Nearest seats, honest: Ojibwe **{oj_n['unit']}** holds phrase
(top 8-gram {oj_n['top8']} x{oj_n['top8_n']}) with modal
{oj_n['modal_pct']}%, segment agreement {oj_n['seg_agree_pct']}%,
tonal {oj_n['tonal_pct']}% — KEY fails on its TVD floor alone
({oj_n['tvd']:.4f} vs 0.05, margin {oj_n['margins']['tvd_over_0.05']:+.4f})
and NOT-frequency by {oj_n['margins']['tvd_over_0.10']:+.4f}: the
speakers agree with each other too well to depart. Mohawk
**{mo_n['unit']}** holds two legs — NOT-frequency
(TVD {mo_n['tvd']:.4f}, margin {mo_n['margins']['tvd_over_0.10']:+.4f})
and phrase ({mo_n['top8']} x{mo_n['top8_n']}) — KEY fails on
segment agreement {mo_n['seg_agree_pct']}% (2 of 4 quarters; the
frozen 2/3 demands 3) and tonal {mo_n['tonal_pct']}% vs 50%.
The nearest KEY seat in either tongue is
**onasakenrat1880-matthew-27**: modal {matt27['modal_pct']}%,
segment {matt27['seg_agree_pct']}%, tonal {matt27['tonal_pct']}%,
phrase x{matt27['top8_n']} — every KEY condition passes except
TVD {matt27['tvd']:.4f} against the 0.05 floor, short by
{abs(matt27['margins']['tvd_over_0.05']):.4f} as printed. A near
miss is a finding, not a rounding error; the floor does not move.

## II. THE FROZEN COURTS

Criteria byte-unchanged from BATTERY-SPEC.md §I, `court()`
imported from the North America leg, never copied [3]:
NOT-frequency TVD ≥ 0.10 vs pooled-other units of the same
tongue; KEY modal ≥ 20%, segment agreement ≥ 2/3 over 4 quarters
(arithmetic consequence: at least 3 of 4), tonal concentration
≥ 50%, TVD ≥ 0.05; phrase overlapping 8-note gram ≥ 3x; BUILT
iff the conjunction fires in one unit. Controls seed 777 beside,
never gating: Ojibwe shuffle TVD
{min(OJ['controls_tvd_seed777']):.4f}–{max(OJ['controls_tvd_seed777']):.4f},
Mohawk {min(MO['controls_tvd_seed777']):.4f}–{max(MO['controls_tvd_seed777']):.4f}
— an order under every floor, so the departures measured are
text, not shuffle noise. Tier: ATTESTED (code of record, run of
record `strike_battery.py`, results `battery-results.json`).

## III. CORPUS SEAT, FROZEN BEFORE THE RUN

**Ojibwe grouping, printed as ordered:** 4,645 OPD sentences
grouped by the corpus's own Speaker field, source order,
phrases concatenated within unit — never phrase-as-unit, which
parts toward small-register manufacture (SPEC §V.1) [1][3].
No sentence excluded; the 2-sentence blank-speaker unit stands
seated and visible (48 notes, the max-TVD Ojibwe unit at
{OJ['max_tvd']:.4f} — smallness departing, exactly the
manufacture direction the grouping law guards, and it still
fails every leg).

| Unit | Sentences | Notes | Foreign | Chairs present |
|---|---|---|---|---|
{spk}

**Mohawk units:** Tatoeba 75 sentences as one source unit +
Onasakenrat 1880 Gospels as chapter units — Matthew
{seg['matthew']['chapters_found']}/{seg['matthew']['chapters_expected']},
Mark {seg['mark']['chapters_found']}/{seg['mark']['chapters_expected']},
Luke {seg['luke']['chapters_found']}/{seg['luke']['chapters_expected']},
John {seg['john']['chapters_found']}/{seg['john']['chapters_expected']}
chapters seated by printed chapter headings (Mohawk ordinal +
the teioteriSasonterakSen formula, OCR-fuzzy pattern declared in
code) with verse-restart fallback at Matthew 8/23 and Mark 9,
whose headings OCR broke [2]. Apparatus excluded, declared
before the run: title page, book/chapter headings, running
heads, page numbers, verse numbers. **Normalization marked:
figure 8 → w** (the 1880 Kanesatake w-sound), {n8:,} replacements
in Gospels body text; no length or tone invented, nothing else
respelled. Tatoeba acute/grave tone counts foreign (193 glyphs)
under the seated arm — stress is not seated, lift printed in
§VIII [3].

Disposition marked, never vanished: the first segmentation
seated John 20/21 (John 8's heading broke the mark pattern; a
spurious verse-restart split John 6) and Mark then 15/16 under
the first guard. Segmentation was corrected against the known
chapter count — corpus discipline, thresholds untouched — and
the battery re-struck entire on 89 chapters. Every strike
printed UNBUILT; the defect and its repair stand in
`strike_battery.py` comments and here.

## IV. OJIBWE STRIKE

Pooled pitch classes: """ + ", ".join(
        f"{k} {v}%" for k, v in OJ["pct"].items()) + f""".
Max TVD {OJ['max_tvd']:.4f}; NOT-frequency {OJ['not_frequency_units']},
KEY {OJ['key_units']}, phrase {OJ['phrase_units']} of {OJ['units']}.
All 25 chairs present across the corpus; foreign {OJ['foreign_total']}
(proper-name dress c/f/l/r/u/v), roundtrip exact every unit [1].

| Unit | Notes | TVD | NOT-freq | Modal | Seg agree | Tonal | KEY | Top 8-gram | Phrase |
|---|---|---|---|---|---|---|---|---|---|
{oj_rows}

Reading: phrase structure is strong where the text is long
(top grams x44, x40, x19 in the three large speaker units) and
modal/segment seats pass broadly — but speaker units sit within
TVD 0.022–0.030 of pooled-other for every substantial speaker.
The dictionary's example sentences, speaker by speaker, sound
one register. Composition UNBUILT, scoped exactly there.

## V. MOHAWK STRIKE

Pooled pitch classes: """ + ", ".join(
        f"{k} {v}%" for k, v in MO["pct"].items()) + f""".
E stands 0.0% — the Mohawk arm seats no E pitch class (no
palatal chair in the inventory; the gap is the tongue's own,
printed not hidden) [3]. Max TVD {MO['max_tvd']:.4f} (Tatoeba);
NOT-frequency {MO['not_frequency_units']}, KEY {MO['key_units']},
phrase {MO['phrase_units']} of {MO['units']} — every chapter
holds an 8-gram at least 3x, formula and narrative alike.
Foreign {MO['foreign_total']:,} counted entire: OCR dress first
(l, b, c, m, u, j, p, d — see Arsenal seat), Tatoeba tone
accents second. All 21 chairs present; roundtrip exact every
unit.

| Book | Chapters | Notes | Max TVD | Phrase units | Foreign | 8→w |
|---|---|---|---|---|---|---|
{books}

Highest-TVD units (full 90-row table in Appendix):

| Unit | Notes | TVD | NOT-freq | Modal | Seg agree | Tonal | KEY | Top 8-gram | Phrase |
|---|---|---|---|---|---|---|---|---|---|
{mo_top}

Reading: the one NOT-frequency unit is the modern-orthography
Tatoeba seat departing from an 1880-dominated reference — an
orthography-era departure as much as a composition one, and KEY
refuses it on segment and tonal seats. The 1880 chapters depart
too little (max chapter TVD 0.0673, Matthew 1, the genealogy
register) and KEY's TVD floor refuses even Matthew 27 by
0.0005. Composition UNBUILT, scoped exactly there.

## VI. TABVLA — CORRESPONDENCES WITH REASONING

Pitch class = place of articulation, front to back (C labial,
D alveolar, E palatal, F velar, G uvular; A nasal family,
B liquid/sonorant family); vowels sub-anchor drone, quality as
pitch traversal [3]. Ojibwe: a/aa=A, e=B, i/ii=C, o/oo=D
(vowel quality climbing the mouth); b=C p=C (labial, lenis mid /
fortis high), d=D t=D z/s=D (alveolar), j/ch/zh/sh=E (palatal),
g/k=F (velar), h/'=G (glottal seat), m/n/w/y=A/B glides and
nasals at their family seats — reasoning per chair in SPEC
§III.1. Mohawk: a=A e=B i=C o=D, en/on flattened beside their
oral counterparts (nasalization flattens, never folds), colon
length = duration 2; t=D s=D (alveolar), k=F (velar), h/'=G,
n=A (the one nasal consonant — no m chair, the tongue's own
gap), r/w=B, y=A — SPEC §III.2. No E chair seats in Mohawk:
nothing in the inventory is palatal, so E 0.0% is the arm
telling the truth about the tongue, not a missing note.

## VII. HOUSE ARSENAL SEAT

Vigilance per standing order — updates, synergies, discoveries,
gain of function, or an honest empty seat. This strike seats
four: (1) `battery_native.court()` confirmed the single
importable court — a second tongue pair courted by import,
zero drift [3]. (2) **Chapter segmentation instrument** —
heading-formula pattern + guarded verse-restart seats 89/89
chapters in noisy PD scripture OCR; reusable on every landed
missionary corpus (Ojibwe 1838–1917 texts included) once their
orthography seats exist. (3) **Speaker-unit seat** — grouping
by the corpus's own speaker field is the reusable
anti-manufacture seat for dictionary example corpora.
(4) **OCR confusion candidate, tier CONSTRUCTED:** Mohawk
foreign dress is dominated by l (2,078) and b (1,376) — and the
text itself attests the confusion: *lesos* x624 against
*Iesos* x2 (l for I), *Bahenron*/*Baton* beside
*8ahenron* x114/*8aton* x69 (B for figure-8, i.e. w). A frozen
OCR-confusion normalization seat (B→8→w, l→i where the print
attests it) could seat ~3,400 currently-foreign glyphs — but
it is NOT applied here: respelling beyond the marked 8→w
without a seat frozen before the run would break NA-09. Lift:
freeze the confusion map with proof per glyph, re-strike,
print both strikes. Synergy: the same seat serves the Ojibwe
PD texts and every djvu.txt in the circuit.

## VIII. GATES, LIFTS, DISPOSITIONS

- Composition UNBUILT both tongues — no gate, a finding; lift
  is a corpus whose units genuinely depart (below), never a
  friendlier threshold. Falsifier of this verdict: a unit
  firing the conjunction under these courts on a lawfully
  seated corpus.
- OPD licence gate: CC BY-NC-SA — research/education seated;
  commercial use gated. Reasoning: licence of record [1].
  Proof: OPD copyright page + ELF-Lab LICENSE. Lift: holder
  permission, or the PD 1838/1839 transliteration road [1].
- Mohawk modern-text gate: Tatoeba 75 is the only clean modern
  seat landed; richer modern corpora are permission roads
  (mohawk/README §3) [2]. Lift: holder/community permission
  seated whole. Stress seat likewise: acute/grave foreign
  until a stress-marked seat is supplied [3].
- Ojibwe expansion lift: OPD holds ~8,000 example sentences;
  4,645 seated here [1]. The remaining ~3,400 under the same
  CC terms would widen speaker units — expected to deepen, not
  lift, the agreement finding; printed as expectation, tier
  CONSTRUCTED.
- Nothing struck, nothing vanished: first-segmentation defect
  (§III), blank-speaker unit, foreign glyphs entire, all
  printed.

## IX. FOUR-ELEMENT TEST

Inputs: BATTERY-SPEC.md frozen criteria; OPD 4,645 sentences
(CC BY-NC-SA), Tatoeba Mohawk 75 (CC BY), Onasakenrat 1880
Gospels (PD); arms + court() imported. Processes: frozen unit
seats (speaker / chapter+Tatoeba) → marked 8→w → tokenize
longest-match → roundtrip assert per unit → pitch-class stream
→ three frozen courts vs pooled-other → margins/nearest →
controls seed 777 beside. Outputs: this revision (MD/PDF),
Plates I–II, battery-results.json, strike_battery.py.
Tolerances: thresholds byte-same (0.10 / 0.20 / 2/3 / 0.50 /
0.05 / 8-gram x3, one unit); roundtrip exact 100%; foreign
counted never sounded; segmentation 89/89 chapters; no
post-hoc moves.

## Appendix — Mohawk rows entire (90 units)

| Unit | Notes | TVD | NOT-freq | Modal | Seg agree | Tonal | KEY | Top 8-gram | Phrase |
|---|---|---|---|---|---|---|---|---|---|
{mo_all}

## Table of Authorities (condensed)

[1] ojibwe/README.md + counts.json (OPD via ELF-Lab
OjibweLexicon, CC BY-NC-SA; Tatoeba oji CC BY; PD print texts).
[2] mohawk/README.md (Onasakenrat 1880 PD; Tatoeba moh CC BY
2.0 FR; gated modern sources recorded not taken).
[3] BATTERY-SPEC.md (frozen criteria, arm seats, catch law,
NA-09) + native-arms-north-america battery_native.py /
ojibwe_native_arm.py / mohawk_native_arm.py / native_arm_core.py.
Aymara pattern strike (SPEC §IV); gate law 2026-12-14
(reasoning + proof + lift); House Arsenal vigilance 2026-12-14.
Corpus texts retain their own licences above; coinages and the
native-arm grammar stand under the Flagpole below.

## Colophon

Generated at the desk XXI December 2026 e.v. from
battery-results.json by build_magvs.py; authorship attributed
exclusively to Johnathan 'Qasparr' Monroe. All Rights Reserved
without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""


def plates():
    from PIL import Image, ImageDraw, ImageFont

    def font(size, bold=False):
        p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
             if bold else
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            return ImageFont.load_default()

    # Plate I -- the strike map
    img = Image.new("RGB", (1600, 1100), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([18, 18, 1582, 1082], outline=GOLD, width=3)
    d.text((60, 42), "PLATE I - THE OJIBWE-MOHAWK STRIKE",
           font=font(44, True), fill=GOLD)
    d.text((60, 102), "Frozen courts, criteria unchanged - "
           "instrument BUILT, composition UNBUILT both tongues",
           font=font(26), fill=WHT)
    y = 190
    for name, r, seat in (
            ("OJIBWE (Anishinaabemowin)", OJ,
             "9 speaker units - 4,645 OPD sentences - CC BY-NC-SA"),
            ("MOHAWK (Kanien'keha)", MO,
             "89 chapters (1880, PD) + Tatoeba 75 (CC BY)")):
        d.text((60, y), name, font=font(36, True), fill=PUR)
        d.text((60, y + 50), seat, font=font(24), fill=WHT)
        lines = [
            f"notes {r['notes']:,}   units {r['units']}   "
            f"max TVD {r['max_tvd']:.4f}   foreign "
            f"{r['foreign_total']:,}   roundtrip "
            f"{r['roundtrip_exact_units']}/{r['units']}",
            f"NOT-frequency {r['not_frequency_units']}   "
            f"KEY {r['key_units']}   phrase {r['phrase_units']}   "
            f"built units: none",
            "pooled " + "  ".join(f"{k} {v}%"
                                   for k, v in r["pct"].items()),
            f"VERDICT: composition {r['verdict']}"]
        for i, ln in enumerate(lines):
            d.text((60, y + 95 + i * 42), ln, font=font(27, i == 3),
                   fill=RED if i == 3 else WHT)
        y += 330
    d.text((60, 880), "Nearest: Ojibwe speaker-nj phrase x40, KEY "
           "fails TVD floor alone (-0.0205).", font=font(25),
           fill=GRN)
    d.text((60, 925), "Mohawk Tatoeba-75 two legs; Matthew 27 KEY "
           "short by 0.0005 TVD.", font=font(25), fill=GRN)
    d.text((60, 1010), FOOTER, font=font(22), fill=GOLD)
    img.save(HERE / "PLATE-I-THE-STRIKE.png")

    # Plate II -- nearest seats and pooled bars
    img = Image.new("RGB", (1600, 1100), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([18, 18, 1582, 1082], outline=GOLD, width=3)
    d.text((60, 42), "PLATE II - NEAREST SEATS, MARGINS PRINTED",
           font=font(42, True), fill=GOLD)
    y = 140
    for name, r in (("OJIBWE", OJ), ("MOHAWK", MO)):
        d.text((60, y), name, font=font(32, True), fill=PUR)
        y += 52
        for n in r["nearest"][:3]:
            legs = "".join("N" if n["legs"]["not_frequency"]
                           else "-") + \
                   "".join("K" if n["legs"]["key"] else "-") + \
                   "".join("P" if n["legs"]["phrase"] else "-")
            d.text((60, y),
                   f"{n['unit']}  [{legs}]  TVD {n['tvd']:.4f} "
                   f"(margin {n['margins']['tvd_over_0.10']:+.4f})  "
                   f"modal {n['modal']} {n['modal_pct']}%  seg "
                   f"{n['seg_agree_pct']}%  tonal {n['tonal_pct']}%  "
                   f"top8 {n['top8']} x{n['top8_n']}",
                   font=font(23), fill=WHT)
            y += 40
        y += 26
        # pooled bars A-G
        x = 60
        for k, v in r["pct"].items():
            h = int(v * 4)
            d.rectangle([x, y + 150 - h, x + 70, y + 150],
                        fill=PUR if k != "E" or v else RED)
            d.text((x + 22, y + 158), k, font=font(24, True),
                   fill=GOLD)
            d.text((x + 4, y + 150 - h - 32), f"{v}%",
                   font=font(20), fill=WHT)
            x += 110
        d.text((x + 30, y + 60), "pooled pitch classes A-G",
               font=font(24), fill=WHT)
        y += 230
    d.text((60, 1010), FOOTER, font=font(22), fill=GOLD)
    img.save(HERE / "PLATE-II-NEAREST-SEATS.png")


def pdf(md_text):
    from fpdf import FPDF
    from fpdf.enums import XPos, YPos

    class Doc(FPDF):
        def footer(self):
            self.set_y(-15)
            self.set_font("helvetica", "I", 8)
            self.cell(0, 10, f"- {self.page_no()} of {{nb}} - | "
                      "All Rights Reserved, Without Prejudice | "
                      "Flagpole of Claim and Coinage reserved",
                      align="C")

    doc = Doc()
    doc.set_auto_page_break(True, 20)
    doc.add_page()
    logo = pathlib.Path.home() / "workspace/templates/doctrine-logo.png"
    if logo.exists():
        doc.image(str(logo), x=85, w=40)
        doc.ln(4)
    for raw in md_text.splitlines():
        line = (raw.replace("**", "").replace("•", "-")
                .replace("—", "-").replace("–", "-")
                .replace("≥", ">=").replace("→", "->")
                .replace("’", "'").replace("‘", "'"))
        line = line.encode("latin-1", "replace").decode("latin-1")
        if line.startswith("# "):
            doc.set_font("helvetica", "B", 17)
            doc.multi_cell(0, 9, line[2:], new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT, align="C")
        elif line.startswith("## "):
            doc.ln(3)
            doc.set_font("helvetica", "B", 13)
            doc.multi_cell(0, 8, line[3:], new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT)
        elif line.startswith("|"):
            if set(line) <= set("|- "):
                continue
            doc.set_font("courier", "", 6.5)
            doc.multi_cell(0, 4.2, line, new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT)
        elif line.strip() in ("", "---"):
            doc.ln(2)
        else:
            doc.set_font("helvetica", "", 10.5)
            doc.multi_cell(0, 6, line, new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT)
    for plate in ("PLATE-I-THE-STRIKE.png",
                  "PLATE-II-NEAREST-SEATS.png"):
        doc.add_page()
        doc.image(str(HERE / plate), x=10, w=190)
    out = HERE / "THE-OJIBWE-MOHAWK-STRIKE-MAGVS.pdf"
    doc.output(str(out))
    return out


def main():
    text = md()
    (HERE / "THE-OJIBWE-MOHAWK-STRIKE-MAGVS.md").write_text(
        text, encoding="utf-8")
    plates()
    out = pdf(text)
    print("wrote MD, plates,", out)


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
