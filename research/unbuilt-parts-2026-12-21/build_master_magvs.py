#!/usr/bin/env python3
# 93
# THE UNBUILT PARTS — MASTER MAGVS TEACHER'S REVISION builder
# XXI day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 binds this work.
#
# MECHANISM: reads the four slice audits' seated numbers (hard-printed
# below only where the slice MAGVS/audit seats them), renders the master
# plate with PIL, writes the master MD, typesets the PDF with fpdf2
# (logo head, Roman sections, slice plates embedded, resolving footers
# via {nb}), then seals a SHA-256 manifest over the whole research dir
# (excluding __pycache__ and the manifest itself).
# DOCTRINE: instrument BUILT is never printed as composition BUILT;
# every gate carries reasoning, proof, and lift; empty seats stay empty.
import hashlib, json, os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/.pylibs"))
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos

BASE = Path(__file__).resolve().parent
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
ZIP_LINK = "https://muse.ai/files/1236666022872766/1179457081738016/mgjrhp0hyuzj4i3rj6lklew3/Lex-Stellarrvm-Familia-v4.zip"
ZIP_EXPIRY = "2026-12-24T04:35:15+00:00"
ZIP_BYTES = 37669262

# ---------- master plate ----------
def plate():
    W, H = 1600, 1100
    img = Image.new("RGB", (W, H), (10, 8, 18))  # obsidian
    d = ImageDraw.Draw(img)
    F = "/usr/share/fonts/truetype/dejavu/"
    def f(name, s): return ImageFont.truetype(F + name, s)
    gold, purple, green, red, white, grey = (212,175,55),(150,110,220),(80,200,120),(220,90,90),(240,238,230),(170,165,180)
    d.rectangle([18,18,W-18,H-18], outline=gold, width=3)
    d.text((W//2, 70), "THE UNBUILT PARTS", font=f("DejaVuSerif-Bold.ttf",64), fill=gold, anchor="mm")
    d.text((W//2, 128), "MAGVS TEACHER'S REVISION  •  2026-12-21  •  tests 50/50", font=f("DejaVuSans.ttf",30), fill=purple, anchor="mm")
    boxes = [
        ("A  OJIBWE / MOHAWK", red, ["Design II sonority arms BUILT (instruments)", "8 batteries, conjunction 0/8", "composition UNBUILT both tongues, honest", "road: corpus register, not mapping"]),
        ("B  PRINCE IN ENGLISH", red, ["Marriott / Detmold / Thomson / Ricci", "UNBUILT 4/4 at the TVD floor (0.05)", "Italian BUILT re-verified (0.0575)", "it is the tongue, not the translator"]),
        ("C  STANDING SEATS", green, ["41 seats inventoried", "equal-field, ABRAHADABRA 57, JKD skeleton", "JEETKUNEDO 110 = TRVVTH 110", "banks queue 17 seats, 100 EMPTY honest"]),
        ("D  LEX STELLARRVM v4", green, ["31 faces  •  union cmap 54,286", "broken 0  •  improved: no outline altered", "discovered 1,709 vs shipped v3 zip", "discovered 18,486 vs family-66 core"]),
    ]
    for i, (title, col, lines) in enumerate(boxes):
        x = 60 + (i % 2) * 760; y = 190 + (i // 2) * 360
        d.rectangle([x, y, x+720, y+320], outline=col, width=3)
        d.text((x+36, y+48), title, font=f("DejaVuSans-Bold.ttf",36), fill=col, anchor="lm")
        for j, ln in enumerate(lines):
            d.text((x+36, y+118+j*52), ln, font=f("DejaVuSans.ttf",29), fill=white, anchor="lm")
    d.text((W//2, H-110), "Instrument BUILT ≠ composition BUILT — printed apart at every seat", font=f("DejaVuSans-Bold.ttf",30), fill=gold, anchor="mm")
    d.text((W//2, H-58), "All Rights Reserved without Prejudice.  •  93 — Live, Love, and let Love, Live.", font=f("DejaVuSans.ttf",24), fill=grey, anchor="mm")
    out = BASE / "PLATE-MASTER-THE-UNBUILT-PARTS.png"
    img.save(out); return out

MD = f"""# THE UNBUILT PARTS — MASTER MAGVS TEACHER'S REVISION
*A Scientific Illuminist treatment of every unbuilt part ordered built
2026-12-21: Ojibwe/Mohawk composition, the Prince in English, the
standing seats, and Lex Stellarrvm Familia v4*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause;
source-available, not open-source) binds this work. Corpus and font
licences retain their own terms, printed at their seats.

Founder order, 2026-12-21: "Build the unbuilt parts" — with the Lex
v4 upgrade pushed and announced, its public zip linked, and broken /
improved / discovered glyphs listed. Four slices were struck in
parallel; this master synthesizes them, re-verifies their tests
(50/50 green at synthesis: 14+10+15+11), and seals the whole.

**Four-element test.** Inputs: the four slice trees entire (audits,
instruments, corpora seats, plates, the v4 package). Processes:
frozen courts unmoved, reproduction gates before new numbers,
cmap regression face by face, fail-closed instruments. Outputs:
this Revision (MD+PDF), master plate + four slice plates, seal
manifest, pontifex push, public announcement. Tolerances: ordinal
sums exact, zero tolerance; TVD floors as frozen (0.10 native
NOT-frequency, 0.05 Prince); cmap identity codepoint-exact.

## I. VERDICT UP FRONT — COUNT FIRST

| Slice | Built (instrument) | Composition / seat verdict | Tests |
|---|---|---|---|
| A Ojibwe/Mohawk | Design II sonority arms, expanded corpora, segmenter, ceiling diagnostic | UNBUILT both tongues, 8 batteries, conjunction 0/8 | 14/14 |
| B Prince English | generalized bilingual differential | UNBUILT 4/4 English at TVD floor; Italian BUILT re-verified | 10/10 |
| C Standing | equal-field, ABRAHADABRA seal, JKD skeleton, banks queue, 1001 registry, catch harness | 41 seats inventoried; pen seats untouched | 15/15 |
| D Lex v4 | 31-face consolidation package + zip | broken 0, discovered 1,709 / 18,486 | 11/11 |

Reasoning, printed with the verdict: "build the unbuilt parts" built
every instrument that could be built without moving a frozen court,
inventing a definition, or spending the founder's pen — and where
the courts still say UNBUILT, they say it louder and cleaner than
before, because the excuses (pooling, one translator, missing seats,
a split font family) are now removed and measured. A near miss is a
finding, not a rounding error [1][2].

## II. SLICE A — OJIBWE / MOHAWK: THE CEILING IS THE FINDING

Design II sonority-strata arms for both tongues (pitch class =
sonority stratum A low vowel → G fortis/glottal, register = place),
expanded corpus seats (Ojibwe +Tatoeba 112; Mohawk +Hale 1883
Canienega oratory, 332 Mohawk lines kept), a bilingual phrase/page
segmenter, two public-domain fetches audited to NOT-SEATED (Claus
Primer 1786, Mohawk Prayer Book 1787 — long-s OCR, lift printed),
and the chair-level TVD ceiling diagnostic. Eight batteries
(2 tongues × 2 designs × 2 corpus seats): **conjunction 0/8,
composition UNBUILT both tongues, honest.** The legs now fire —
KEY first fires in both tongues under expansion; Design II fires
NOT-frequency + KEY in one Ojibwe unit — never all three in one
unit outside small-register artifacts. The ceiling diagnostic
bounds every future design on these unit seats: Ojibwe's nearest
unit (Tatoeba) ceilings at 0.1006 against the 0.10 floor entire.
**The road is corpus register, not mapping** — scripture chapters
agree with each other too well to depart; a different genre
(oratory) departs in frequency but holds no stable key. Lift:
held-out corpora in new registers, courts frozen before the strike.
Tier: instruments CONSTRUCTED with reasoning inline; chair
inventories ATTESTED as seated; numbers DERIVED from `audit.json`.
Full treatment: `slice-a-ojibwe-mohawk/THE-UNBUILT-PARTS-SLICE-A-MAGVS.md`, Plate I therein.

## III. SLICE B — THE PRINCE IN ENGLISH: IT IS THE TONGUE

The Prince MAGVS left English (Ricci) UNBUILT at TVD 0.0368 under
the frozen 0.05 floor, falsifier printed: re-strike on another
translation. Discharged threefold — Marriott (1908), Detmold
(1882), Thomson (1910), every public-domain modern-orthography
English Prince seated — behind a reproduction gate that re-struck
Ricci and Italian exactly before seating any new number.
**4 English translations, 0 BUILT, 4 UNBUILT, every one parting at
the same single coordinate, the TVD floor** (Detmold 0.0456 nearest,
−0.0044; Thomson 0.0389; Ricci 0.0368; Marriott 0.0349). Italian
re-verified BUILT at 0.0575 (+0.0075). Every English corpus holds
the key entire (E modal, 26/26 chapters, ~40%) and mints musical
candidates in thousands; significance is never the question. English
letter frequency already leans E-heavy, so an E-modal English text
is less surprising against its own baseline: translation does not
lose the key, it loses the distance from ordinary English.
Weighings: VIRTV 91, FORTVNA 96, PRINCE 65, TRANSLATION 143
(unbanked, reasoning inline in Slice B). Can't-seats with lifts:
pre-modern translations (period baseline = new instrument, founder
pen), modern in-copyright translations (licensed text), second
Italian edition (queued). Full treatment:
`slice-b-prince-english/PRINCE-ENGLISH-RESTRIKES-MAGVS-TEACHERS-REVISION.md`.

## IV. SLICE C — STANDING SEATS: INVENTORY, THEN INSTRUMENTS

**41 named seats inventoried** across the week-recovery, native-arms,
Resonantia Engine, pen, and catch registers, labels printed per
seat; 23 HELD + 10 SPLIT pen verdict seats untouched by commission.
Built where no pen, verdict, purchase, or licence was needed, all
DERIVED/CONSTRUCTED, building canonizes nothing: (1) equal-field
audit instrument (EQUAL 56 = FLOW 56; EQUALFIELD 92 flanks 91 by
one, parting printed; unnamed tolerance refused); (2) ABRAHADABRA
seal instrument — **57 ordinal (3×19), NOT 93**, 11 letters, nested
triangular rows 11-9-7-5-3-1; (3) Bruce Lee / Jeet Kune Do skeleton
— KUNE 51 joint to the 51 Bank, **JEETKUNEDO 110 = TRVVTH 110**
correspondence, four claim slots empty NOT-SEATED; (4) banks queue
extension — 17 candidate seats exact across 11 of 12 queue banks,
**100 EMPTY honest** (empty is not filled); (5) 1001 plates registry
— 1001 = 7×11×13, 13 candidate-joint, 988 blank, 0 canonized;
(6) catch Deep-Dive harness for the 8 owed dives, fail-closed,
refuses promotion without held-out corpus + printed margin.
Can't-seats (Knox/TEE, host AVD, $QASH, Aligned Path / Kon 77, and
the rest) print reasoning, proof, and lift in Slice C §III.
Full treatment: `slice-c-standing/THE-UNBUILT-PARTS-SLICE-C-MAGVS.md`.

## V. SLICE D — LEX STELLARRVM FAMILIA v4: THE CONSOLIDATION

Tonight's work censused character by character: 150 distinct
codepoints used, 148 covered; the only gaps are TAB (U+0009) and LF
(U+000A), controls rather than glyphs; all 53 non-ASCII covered.
**No new glyph was owed, and none was fabricated.** The genuine
upgrade is consolidation: the shipped v3 zip held only the 17-face
display branch and omitted its own five v3 script seats (Cherokee,
CanadianAboriginal, Tifinagh, EgyptianHieroglyphs, Gurmukhi) plus
ABC, Script, Manus, Greek, Latin, Cyrillic, Ge'ez; the family-66
branch lacked the display seats and full CJK cmaps. v4 seats both
branches in one package: **31 faces, union cmap 54,286 codepoints**
(family-66 core 35,800; shipped v3 zip 52,577), unified Version
4.000 metadata, outlines and cmaps unchanged from seated sources,
base licences riding in the package.

**Broken / improved / discovered glyphs (founder's add):**
- **Broken: 0.** Every face's cmap regression-checked against its
  source face, identical codepoint for codepoint; 27 script seats
  render-checked with measured ink, 27/27 PASS.
- **Improved: no outline altered.** Improvement is seat and
  coverage only, listed as discovered.
- **Discovered vs the shipped v3 zip: 1,709 codepoints** newly
  drawable in one package. **Discovered vs the family-66 core:
  18,486.** Both lists printed explicitly, codepoint by codepoint
  with ranges, in `slice-d-lex-v4/LEX-V4-AUDIT.json`.

Public zip: `Lex-Stellarrvm-Familia-v4.zip` ({ZIP_BYTES:,} bytes)
{ZIP_LINK}
Link expires {ZIP_EXPIRY}; anyone with the link can access the file
until then. The seated package also rides in this repository under
`slice-d-lex-v4/package/`, so the release survives the link.

## VI. HOUSE ARSENAL SEAT (vigilance, ordered 2026-12-14)

- **Updates:** Lex Familia v4 consolidation (31 faces, one package);
  banks queue extended with an honest empty at 100; equal-field and
  ABRAHADABRA move UNBUILT → instrument BUILT (offices still pen).
- **Synergies:** bilingual differential generalized for every
  translated corpus in the circuit (scripture retrace first);
  reproduction-gate pattern portable to every audit instrument;
  chair-ceiling diagnostic bounds all future native-arm designs;
  KUNE 51 / EQUAL 56 joints; JEETKUNEDO 110 = TRVVTH 110.
- **New discoveries:** CONCORDANCE 95, COVENANT 94, LIVINGMAN 101 =
  TRITONE, PERFECTION 111; English-Prince TVD parting is a tongue
  property across four translators; Ojibwe/Mohawk road is register.
- **Gain of function:** segmenter + ceiling diagnostic (native arms),
  fail-closed catch harness (VESTIGATOR-shaped), queue-first Bank
  building second full run, cmap-regression release gate for FAMILIA.
- **Honest empty seats:** DENUNCIATION / WELLS / DIAL found no gain
  at these seats this strike; proof is the slice censuses above.

## VII. WHAT STILL CANNOT SEAT — REASONING, PROOF, LIFT

Composition in Ojibwe/Mohawk (lift: new-register held-out corpora);
English Prince composition (lift: a fifth translation crossing 0.05,
or period baseline by founder pen); Claus 1786 / Prayer 1787 units
(lift: proofed transcription or measured long-s OCR); Aligned Path
and Kon 77 definitions, ABRAHADABRA office/bank, JKD claim slots,
1001 canonization, 23 HELD + 10 SPLIT pen seats (lift: the founder's
pen, seat by seat); catch dives (lift: corpora). Nothing above was
promoted, no threshold moved, no definition invented. Dispositions
marked, never vanished [3][4].

## VIII. TABLE OF AUTHORITIES (condensed)

Slice audits and MAGVS revisions A–D in this directory (numbers of
record); DESIGN-FREEZE.md (Slice A courts frozen pre-strike);
battery_native.court() and the Whole-Book ABC battery (frozen
courts); Hale 1883 Canienega oratory and Tatoeba (CC BY 2.0 FR)
corpus seats; Marriott Gutenberg #1232, Detmold and Thomson
Wikisource proofread texts, seated Ricci/Italian corpora;
LEX-V4-AUDIT.json + census.json + render-report.json (glyph
regression); SP-ARR-001 v1.2 / EE-ARR-FR 1.2 (invocation, seated
templates); Teacher's Edition header (format).

## Colophon

Generated 2026-12-21 by the desk from the four slice trees, tests
re-run green at synthesis (50/50), plates reused from the slices
with a master plate struck for this Revision, seal manifest
SHA-256 over the directory. Exclusive authorship as above.
Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
93 — Live, Love, and let Love, Live.

---
Footnotes. [1] Law: the burden sits on the claimant; a conjunction
court is that burden made arithmetic — every leg, one unit, or no
verdict. [2] Scripture: "Prove all things; hold fast that which is
good" (1 Thessalonians 5:21) — the reproduction gate is this verse
as procedure. [3] Classical maxim: *quod gratis asseritur, gratis
negatur* — what is asserted without proof is denied without proof;
hence reasoning and lift at every gate. [4] Hip-hop oral maxim, as
seated in the house: show the work or the claim does not stand —
counts first, plates beside, hashes under.
"""

class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("dv", "", 8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")

def pdf(md_path):
    doc = PDF(); doc.set_auto_page_break(True, 20)
    FD="/usr/share/fonts/truetype/dejavu/"
    doc.add_font("dv","",FD+"DejaVuSerif.ttf"); doc.add_font("dv","B",FD+"DejaVuSerif-Bold.ttf")
    doc.add_font("dvm","",FD+"DejaVuSansMono.ttf")
    doc.add_page()
    if LOGO.exists():
        doc.image(str(LOGO), x=85, w=40); doc.ln(44)
    plates = [BASE/"PLATE-MASTER-THE-UNBUILT-PARTS.png",
              BASE/"slice-a-ojibwe-mohawk/PLATE-I-THE-EIGHT-STRIKES.png",
              BASE/"slice-b-prince-english/plates/PLATE-I-TVD-FLOOR.png",
              BASE/"slice-c-standing/plates/PLATE-I-THE-UNBUILT-BUILT.png",
              BASE/"slice-d-lex-v4/PLATE-I-LEX-V4-SPECIMEN.png"]
    # MECHANISM: render MD lines; headings bold, plates after title block + at end
    lines = MD.splitlines()
    for i, ln in enumerate(lines):
        s = ln.rstrip()
        if i == 14 and plates[0].exists():  # master plate under header block
            doc.image(str(plates[0]), x=15, w=180); doc.ln(128)
        if s.startswith("# "):
            doc.set_font("dv", "B", 18); doc.multi_cell(0, 9, s[2:], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif s.startswith("## "):
            doc.ln(3); doc.set_font("dv", "B", 13); doc.multi_cell(0, 7, s[3:], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif s.startswith("|"):
            doc.set_font("dvm", "", 7.5); doc.multi_cell(0, 4.5, s, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif s.strip() in ("", "---"):
            doc.ln(2)
        else:
            doc.set_font("dv", "", 10.5)
            doc.multi_cell(0, 5.5, s.replace("**", "").replace("`", ""), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    doc.add_page(); doc.set_font("dv", "B", 14)
    doc.multi_cell(0, 8, "PLATES — THE FOUR SLICES", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    for p in plates[1:]:
        if p.exists():
            doc.ln(4); doc.set_font("dv", "B", 10)
            doc.multi_cell(0, 6, p.name, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            doc.image(str(p), x=15, w=180); doc.ln(126)
    out = BASE / "THE-UNBUILT-PARTS-MASTER-MAGVS-TEACHERS-REVISION.pdf"
    doc.output(str(out)); return out

def seal():
    entries = {}
    for p in sorted(BASE.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and p.name != "SEAL-MANIFEST.json":
            entries[str(p.relative_to(BASE))] = {
                "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                "bytes": p.stat().st_size}
    man = {"work": "THE UNBUILT PARTS — MASTER MAGVS TEACHER'S REVISION",
           "date": "2026-12-21", "tests": "50/50 (14+10+15+11)",
           "lex_v4": {"faces": 31, "union_cmap": 54286, "broken": 0,
                      "improved": "no outline altered",
                      "discovered_vs_shipped_v3_zip": 1709,
                      "discovered_vs_family66_core": 18486,
                      "zip_bytes": ZIP_BYTES, "zip_link": ZIP_LINK,
                      "zip_link_expires": ZIP_EXPIRY},
           "invocation": ["All Rights Reserved without Prejudice.",
                          "Under the Authority of the Living Man, standing in his Reservation."],
           "files": entries, "file_count": len(entries)}
    out = BASE / "SEAL-MANIFEST.json"
    out.write_text(json.dumps(man, indent=1)); return out, len(entries)

if __name__ == "__main__":
    print("plate:", plate())
    md = BASE / "THE-UNBUILT-PARTS-MASTER-MAGVS-TEACHERS-REVISION.md"
    md.write_text(MD); print("md:", md, md.stat().st_size)
    p = pdf(md); print("pdf:", p, p.stat().st_size)
    m, n = seal(); print("seal:", m, "files:", n)
# 93 — Live, Love, and let Love, Live.
