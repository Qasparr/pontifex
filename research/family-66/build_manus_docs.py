#!/usr/bin/env python3
# =====================================================================
# DOCTRINE: THE HAND-GLYPH SEAT'S DOCUMENTS
#   build_manus_docs.py — the Manus build report (Markdown +
#   MAGVS PDF), the font specimen (PNG + PDF), and the design
#   plates' seating for LexStellarrvm-Manus.ttf, the Familia's
#   sixteenth file.
# MECHANISM:
#   * reads MANUS-BUILD-DATA.json — the report prints the build's
#     own readback, never a hand-copied table;
#   * copies the three struck Da Vinci-manner plates from their
#     seat in research/66-seam-scan/plates-davinci/ into the
#     family folder's design-plates/ under plate names, originals
#     untouched, and converts copies to PNG for the PDF;
#   * strikes the specimen as a PIL grid: every glyph at proof
#     size in the Manvs face itself, labelled in the master face.
#   The plates are ART — the build's design plates. The specimen's
#   hands are the FONT's glyphs. The report keeps the two kinds
#   distinct and labelled, as the delivery in chat labelled them.
#   Epigraph: "the hand is the window of the mind" — the plate
#   tradition's own saying, carried as a motto, not a proof.
#
#   93
#   Authorship attributed exclusively to
#   Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved,
#   Without Prejudice)
#   II day of December, Dies Martis, Sol in 9° 28' Sagittarius,
#   Luna in 19° 06' Virgo, Moon 10 / Day 5 of 28,
#   Anno V:xii e.n. (2026 e.v.)
#   Scientific Illuminism — the Method of Science, the Aim of
#   Religion.
# =====================================================================
import hashlib
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parents[1] / "fonts" / "lex-stellarrvm-family-66"
SCAN_DIR = HERE.parent / "66-seam-scan"
PLATES_SRC = SCAN_DIR / "plates-davinci"
MASTER = FAMILY_DIR / "LexStellarrvm.ttf"
MANUS = FAMILY_DIR / "LexStellarrvm-Manus.ttf"
DATA = FAMILY_DIR / "MANUS-BUILD-DATA.json"
REPORT_MD = FAMILY_DIR / "LEX-STELLARRVM-MANUS-BUILD-REPORT.md"
REPORT_PDF = FAMILY_DIR / "LEX-STELLARRVM-MANUS-BUILD-REPORT-MAGVS.pdf"
SPEC_PNG = FAMILY_DIR / "LEX-STELLARRVM-MANUS-SPECIMEN.png"
SPEC_PDF = FAMILY_DIR / "LEX-STELLARRVM-MANUS-SPECIMEN.pdf"
PLATES_DIR = FAMILY_DIR / "design-plates"

DATE_LINE = ("II day of December, Dies Martis, Sol in 9° 28′ "
             "Sagittarius, Luna in 19° 06′ Virgo, Moon 10 / Day 5 "
             "of 28, Anno V:xii e.n. (2026 e.v.)")
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
            "Monroe, ARR, All Rights Reserved, Without Prejudice. "
            "Right of claim hereby reserved and coined under the "
            "authority of the Living Man.")
ARR_BLOCK = ("All Rights Reserved without Prejudice.\n"
             "Under the Authority of the Living Man, standing in "
             "his Reservation.")
TITLE_BLOCK = """# LEX STELLARRVM MANVS — THE HAND-GLYPH SEAT

## The Familia's Sixteenth File: Sixty Gesture Glyphs in the Private Use Area

### A Scientific Illuminist Building of the Gesture Field of the 66-Seam Scan's Check 5

**Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)**
**II day of December, Dies Martis, Sol in 9° 28′ Sagittarius, Luna in 19° 06′ Virgo, Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)**

**Classification:** Enterprise • Educational • Research & Development
**Method of Science, Aim of Religion**

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
"""

PLATE_FILES = [
    ("media-generation-plate-i-mudra-studies-0-68321799-5a3e-4f51-"
     "ad11-50e4088d7bfe.webp", "PLATE-I-MUDRA-STUDIES.webp",
     "Plate I — Mudrā studies"),
    ("media-generation-plate-ii-manual-alphabet-0-934439ac-c6d4-"
     "4f02-b0ca-79bd76419aa9.webp", "PLATE-II-MANUAL-ALPHABET.webp",
     "Plate II — Manual alphabet studies"),
    ("media-generation-plate-iv-martial-hands-0-666a077e-9178-4d20-"
     "a450-49bd39bf02dd.webp", "PLATE-IV-MARTIAL-HANDS.webp",
     "Plate IV — Martial hands"),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def seat_plates():
    """Copy the struck plates into the family folder as the build's
    design plates; convert copies to PNG for the report PDF."""
    from PIL import Image
    PLATES_DIR.mkdir(parents=True, exist_ok=True)
    seated = []
    for src_name, dst_name, label in PLATE_FILES:
        src = PLATES_SRC / src_name
        dst = PLATES_DIR / dst_name
        shutil.copyfile(src, dst)
        png = PLATES_DIR / (dst.stem + ".png")
        im = Image.open(dst).convert("RGB")
        im.save(png)
        # a print-weight JPEG for the report PDF's embedding; the
        # seated webp + png carry the plates at full fidelity
        im.save(PLATES_DIR / (dst.stem + "-print.jpg"), quality=87)
        seated.append({"label": label, "file": dst_name,
                       "bytes": dst.stat().st_size,
                       "sha256": sha256(dst)[:16],
                       "source_seat": f"research/66-seam-scan/"
                                      f"plates-davinci/{src_name}"})
    return seated


def build_specimen(reg):
    """The specimen: the full register at proof size, set in the
    new member itself; labels in the master face. PNG + PDF."""
    from PIL import Image, ImageDraw, ImageFont
    cols, cell, lab = 6, 300, 40
    rows = (len(reg) + cols - 1) // cols
    img = Image.new("RGB", (cols * cell, rows * (cell + lab)),
                    "white")
    d = ImageDraw.Draw(img)
    gf = ImageFont.truetype(str(MANUS), 250)
    lf = ImageFont.truetype(str(MASTER), 22)
    for i, e in enumerate(reg):
        x, y = (i % cols) * cell, (i // cols) * (cell + lab)
        d.text((x + 25, y + 6), chr(0xE000 + i), font=gf,
               fill=(26, 26, 26))
        d.text((x + 10, y + cell + 4),
               f"{e['codepoint']} {e['gesture']}"[:30], font=lf,
               fill=(75, 0, 130))
    img.save(SPEC_PNG)
    img.save(SPEC_PDF, "PDF", resolution=200.0)
    return SPEC_PNG.stat().st_size, SPEC_PDF.stat().st_size


CLOSE_PAIR_NOTES = [
    ("ASL L ↔ Candrakalā", "IDENTICAL — the declared collision: "
     "one outline serves both codepoints (see §VII)"),
    ("ASL F ↔ Haṁsāsya", "F closes a round thumb–index CIRCLE; "
     "haṁsāsya's beak tips TOUCH at a point"),
    ("ASL S ↔ Muṣṭi", "S: thumb band across the fist's mid-front, "
     "full width; muṣṭi: thumb over the fingers at the top front, "
     "shorter band"),
    ("Padmakośa ↔ Sandaṁśa", "padmakośa's cup stays OPEN (holding "
     "the ball); sandaṁśa's pinch closes tighter, thumb drawn in "
     "to the pinch"),
    ("Kaṭakāmukha ↔ Bhramara", "kaṭakāmukha's index REACHES the "
     "thumb circle; bhramara's index is BENT and does not reach"),
    ("Padmakośa ↔ Kāṅgūla", "kāṅgūla's ring finger is BENT where "
     "padmakośa's cups with the rest"),
    ("Patāka ↔ Ardhacandra", "the thumb: laid ALONG the index in "
     "patāka, stretched fully OUT in ardhacandra"),
    ("Jñāna ↔ Cin", "one form, two seats: palms DOWN (jñāna) "
     "against palms UP (cin) — the glyph pair carries the "
     "inversion itself"),
    ("Patāka ↔ Sarpaśīrṣa ↔ Catura", "the flat-hand family parts "
     "at the fingers' ends: straight (patāka), hooding down "
     "(sarpaśīrṣa), thumb tucked to the ring root (catura)"),
    ("Sūcī ↔ Candrakalā", "sūcī's middle finger TOUCHES the thumb "
     "with the index raised; candrakalā releases the thumb — and "
     "lands on ASL L entire (see §VII)"),
    ("Mukula ↔ Sandaṁśa", "mukula's five tips meet at one high "
     "point (the bud); sandaṁśa pinches lower, cupped"),
    ("The fist family A · S · T · E · M · N", "one fist, six "
     "thumb/fold seats: side (A), front band (S), tip between "
     "index and middle (T), tight curls (E), three folds under "
     "the thumb's arc (M), two folds (N)"),
]


def report_md(data, plates, spec_sizes):
    f = data["font"]
    reg = data["register"]
    lines = [TITLE_BLOCK]
    A = lines.append
    A("## I. The Commission and the Reading of It")
    A("")
    A("The founder's order, 2026-12-01 19:47 EST, verbatim: *\"Then "
      "add those to the hand glyph Lex Stellarrvm Familia. ttf "
      "develop the files with the plates.\"* The antecedent of "
      "\"those\" is the gesture field of the 66-Seam Scan's Check "
      "5 — the hand and body sign systems the scan sourced and "
      "weighed the same evening: the ASL manual alphabet, the "
      "mudrā map's seals, the Abhinaya Darpaṇa's hasta set, the "
      "martial and street registers, and semaphore. This build "
      "seats that field as a font: **LexStellarrvm-Manus.ttf**, "
      "the Familia's sixteenth file, beside the fifteen in "
      "`fonts/lex-stellarrvm-family-66/`, untouched.")
    A("")
    A("The four-element content test, stated as the Doctrine "
      "requires. **Inputs:** the scan's sourced record "
      "(`research/66-seam-scan/`: `check5-sources-A.md`, "
      "`check5-sources-B.md`, `check5_results.json`, "
      "`mudra_map.json`, `sign_carrier.json`) and the Familia "
      "master base (DejaVu Serif, the ABC and Script builds' "
      "base). **Processes:** a register struck from the sources "
      "alone; purpose-drawn ink-tube pictograms on the base grid, "
      "one per sourced gesture; a zero-tolerance gate on the "
      "delivered bytes. **Outputs:** the font, this report, the "
      "specimen, and the design plates seated beside the files. "
      "**Tolerances:** no gesture without the scan's source "
      "behind it; no standard-codepoint squatting; every sourced "
      "gesture ends SEATED, REFUSED with a reason, or COLLIDED "
      "with its coordinate — none silently dropped; a "
      "configuration that cannot be drawn distinctly is reported, "
      "never forced.")
    A("")
    A("## II. The Register and Its Sources")
    A("")
    A("Sixty gestures seat, in three sets, every one carried from "
      "the scan's record:")
    A("")
    A("- **The ASL manual alphabet — 26 handshapes** "
      "(`check5-sources-B.md` Part 1; `sign_carrier.json`). The "
      "alphabet is attested entire as a system; the per-letter "
      "picturing tiers ride in the map at §VI (C pictured in all "
      "sources; I, O, V, W in two or more; J and Z carry tracing "
      "icons; L in two or more; Y in one, weak; the rest arbitrary "
      "in the scholarship's own verdict — F is the standard "
      "NON-iconic counter-example, and the glyph draws the "
      "handshape, not a picture-claim).")
    A("- **The mudrā map's seals — 6** (`check5-sources-A.md` "
      "§2.2, from the scan's mudrā map): jñāna, cin, añjali, "
      "dhyāna, bhūmisparśa, abhaya — the yoga/dhyāna seals, each "
      "with its locus in the scan's record (knees, heart, lap, "
      "earth-witness, shoulder). The map's kara-nyāsa and aṅga "
      "loci are placements ON the body, not hand configurations; "
      "they are not glyphs and are not drawn — the map itself "
      "rides in the scan's record, where it lives.")
    A("- **The asaṁyuta hastas — 28** (`check5-sources-A.md` "
      "§2.1, Abhinaya Darpaṇa order and spellings): patāka "
      "through triśūla. Tier as the scan recorded it: the names, "
      "order, and spellings ATTESTED; the one-line handshape "
      "glosses DESCRIBED. The Nāṭyaśāstra's 24-list differs from "
      "the Darpaṇa's 28 — the scan recorded the difference; this "
      "build seats the Darpaṇa set the scan weighed and does not "
      "merge the two lists.")
    A("")
    A("The overlap the brief foresaw prints here, not as a double "
      "seat: the scan's mudrā list of 34 in `check5_results.json` "
      "IS the 28 hastas plus the 6 seals — one field, counted "
      "once: **26 + 6 + 28 = 60 glyphs**.")
    A("")
    A("## III. The Architecture — the Private Use Area, and the Name")
    A("")
    A("These signs hold no Unicode seats. The Familia does not "
      "squat on unassigned standard codepoints — a future Unicode "
      "assignment would collide with a squatter and strand every "
      "document written in it. The register therefore seats in "
      "the **Private Use Area, U+E000–U+E03B**, in register "
      "order: the alphabet first (the scan's carrier order), then "
      "the seals, then the hastas in Darpaṇa order. The full map "
      "is §VI; it is also printed in the build data "
      "(`MANUS-BUILD-DATA.json`) beside the font.")
    A("")
    A("The file is **LexStellarrvm-Manus.ttf** per the brief's "
      "working name and the Familia pattern "
      "(LexStellarrvm-&lt;Seat&gt;.ttf). The family name reads "
      "**Lex Stellarrvm Manvs**: *manus* is the Latin for the "
      "hand, and under the founder's inscriptional orthography — "
      "V for U in Latin and in infrastructure, as *Stellarrvm* "
      "itself witnesses — the display register takes the "
      "classical spelling. The choice and its reason print here, "
      "as the brief directs.")
    A("")
    A("The drawing convention, printed once and holding for all "
      "sixty: **the right hand, palm to the reader as the signer "
      "sees their own palm — the thumb at the reader's left** — "
      "drawn as ink tubes on the base grid (advance 1900, the "
      "ABC seat's measure), each glyph's configuration taken from "
      "the scan's sourced gloss, not from imagination. Where a "
      "gesture is a movement (sandaṁśa's repeated pinch), the "
      "glyph seats the movement's held instant, and says so in "
      "its gloss. Where a seal is two-handed by definition "
      "(añjali, dhyāna, bhūmisparśa), the glyph seats the seal's "
      "own composition — palms joined, the lap bowl, the "
      "earth-touch pair — drawn as the seal, not as a one-hand "
      "reduction. Three glyphs are drawn by transformation of "
      "their kin, because the sources define them so: P is K "
      "pointed down, Q is G pointed down (a quarter turn — the "
      "first strike's half turn seated the fingers sideways, the "
      "proof sheet showed it, and the builder corrects it in the "
      "open), and jñāna is cin inverted, palms down against "
      "palms up.")
    A("")
    A("## IV. The Composition of the File")
    A("")
    A("As the Familia's seats before it: a renamed copy of the "
      "master base (DejaVu Serif — Bitstream Vera terms, DejaVu "
      "changes in the public domain; the base copyright and "
      "license are preserved and appended to in the file's own "
      "name table) carrying the sixty drawn seats new in the "
      "PUA; all other outlines unchanged from the base face. The "
      "composition is printed in the font's name ID 10 in plain "
      "words, so the file testifies about itself wherever it "
      "travels. The fifteen prior files stand unaltered beside "
      "it.")
    A("")
    A(f"- File: `LexStellarrvm-Manus.ttf` — {f['bytes']:,} bytes; "
      f"SHA-256 `{f['sha256']}`.")
    A(f"- Family (name ID 1): {f['family_name_id1']}; PostScript "
      f"(ID 6): {f['postscript_name_id6']}.")
    A(f"- TrueType flavour: {f['is_truetype_flavour']}; cmap "
      f"entries in the delivered file: {f['glyph_count_cmap']:,}.")
    A("")
    A("## V. The Gate")
    A("")
    A("The gate ran against the reopened delivered bytes, zero "
      "tolerance, in the ABC/Script pattern:")
    A("")
    A(f"- **Cmap presence:** all 60 PUA seats present in the "
      f"delivered file — "
      f"{'PASS' if all(data['present_in_delivered'].values()) else 'FAIL'}.")
    A(f"- **Outline fingerprints:** every glyph's outline "
      f"fingerprinted; distinctness holds for all seats except "
      f"the one declared collision at §VII, which the gate "
      f"carries as a finding, not a failure — "
      f"{'PASS' if data['fingerprints_unique'] else 'FAIL'}.")
    A(f"- **Raster ink proof:** every glyph rasterised and "
      f"proven to carry ink — "
      f"{'PASS' if all(data['raster_ink_ok'].values()) else 'FAIL'}.")
    A("- **Register completeness:** the register read back "
      "against the scan's sources — 60 seated (one by a shared "
      "outline, declared), 4 refusals printed at §VII, none "
      "silently dropped — PASS.")
    A("")
    A(f"**Glyph gate: {data['glyph_gate']}.**")
    A("")
    A("The gate also measured pairwise raster similarity (48 px "
      "ink-mask overlap). One-hand pictograms share a palm-and-"
      "fingers mass, so the measure runs high across the set; "
      "the outline fingerprints are the distinctness proof, and "
      "the closest pairs print at §VII with the mark that parts "
      "each.")
    A("")
    A("## VI. The Codepoint Map — the Full Register")
    A("")
    A("| Codepoint | Glyph | Gesture | Set | Source in the scan's record | Tier | Verdict |")
    A("|---|---|---|---|---|---|---|")
    for e in reg:
        A(f"| {e['codepoint']} | {e['glyph']} | {e['gesture']} | "
          f"{e['set']} | {e['source']} | {e['tier']} | "
          f"{e['verdict'].split(' — ')[0]} |")
    A("")
    A("Each glyph's defining configuration — the gloss it was "
      "drawn from — is recorded in `MANUS-BUILD-DATA.json` beside "
      "the font, entry for entry.")
    A("")
    A("## VII. Refusals, the Collision, and the Close Pairs")
    A("")
    A("**Refused, with reasons** (the register's completeness "
      "demands they print, not vanish):")
    A("")
    for r in data["refusals"]:
        A(f"- **{r['seat']} — {r['verdict']}.** {r['reason']}")
    A("")
    A("**The collision — a finding, printed with its "
      "coordinate.** Candrakalā (U+E02D) is sūcī with the thumb "
      "released: index raised, middle/ring/little folded, thumb "
      "out. That is, part for part, the ASL letter L (U+E00B). "
      "The gate's first strike caught the outlines identical; "
      "the desk checked the sources, and the sources agree — two "
      "registers, one hand. The build does not force a "
      "distinction the sources do not carry: **both codepoints "
      "seat the one outline**, and the identity stands in the "
      "record as what it is — a bridge between the registers at "
      "U+E00B / U+E02D, found by the build. The register thus "
      "holds 60 codepoints on 59 distinct outlines.")
    A("")
    A("**The close pairs** (highest raster overlap, with the "
      "mark that parts each):")
    A("")
    for name, note in CLOSE_PAIR_NOTES:
        A(f"- **{name}:** {note}.")
    A("")
    A("## VIII. The Plates and the Specimen — Two Kinds, Kept Distinct")
    A("")
    A("The founder's Da Vinci-manner plates, struck 2026-12-01 "
      "and delivered in chat as art, ride with the files as this "
      "build's **design plates** — copies seated at "
      "`fonts/lex-stellarrvm-family-66/design-plates/`, the "
      "originals untouched at their seat in "
      "`research/66-seam-scan/plates-davinci/`:")
    A("")
    for p in plates:
        A(f"- **{p['label']}** — `{p['file']}`, {p['bytes']:,} "
          f"bytes, SHA-256 head `{p['sha256']}…`; source seat "
          f"`{p['source_seat']}`.")
    A("")
    A("**Plate III (semaphore) does not exist** — it was not "
      "generated, and nothing in this build implies it. Its "
      "absence and the semaphore refusal at §VII are two faces "
      "of one fact: semaphore's signs are paired-arm body "
      "positions, and neither the plate nor the glyph register "
      "seats them as hands.")
    A("")
    A("The **specimen** is the other kind: the font's own "
      "glyphs at proof size, struck from the delivered file — "
      f"`LEX-STELLARRVM-MANUS-SPECIMEN.png` ({spec_sizes[0]:,} "
      f"bytes) and `LEX-STELLARRVM-MANUS-SPECIMEN.pdf` "
      f"({spec_sizes[1]:,} bytes). The specimen's hands are the "
      "font's; the plates are art. Attestation stays where it "
      "lives — in the scan's sourced map; this font carries the "
      "signs, and this report says so.")
    A("")
    A("## IX. The Wells")
    A("")
    A("The gesture field's wells are the scan's own: the "
      "Abhinaya Darpaṇa in Ghosh's translation [H1] and the "
      "Hasta sections digested at [H2]–[H5]; the yoga-seal "
      "descriptions [Y1]–[Y3]; the ASL handshape record of "
      "Stokoe-era notation and the picturing scholarship (Padden "
      "& Gunsauls 2003; the iconic/arbitrary literature) in "
      "`check5-sources-B.md`. The drawing kit and the gate are "
      "the Familia's own, from the ABC and Script builds "
      "(`research/family-66/`). Nothing in this section is a "
      "proof of anything but where the desk read.")
    A("")
    A("## X. Table of Authorities (condensed)")
    A("")
    A("- The founder's order, 2026-12-01 19:47 EST (the "
      "commission).")
    A("- The 66-Seam Scan, Check 5 record: "
      "`research/66-seam-scan/check5-sources-A.md`, "
      "`check5-sources-B.md`, `check5_results.json`, "
      "`mudra_map.json`, `sign_carrier.json` (the sources of "
      "the register).")
    A("- Abhinaya Darpaṇa (Nandikeśvara), asaṁyuta hastas 1–28, "
      "in the scan's citation [H1]–[H5].")
    A("- SP-ARR-001 v1.2 + EE-ARR-FR 1.2 (the house standard, "
      "seated 2026-11-29) — the invocation below.")
    A("- The DejaVu Fonts License (the base face's terms, "
      "preserved in the file).")
    A("")
    A("## XI. Colophon")
    A("")
    A("Generated at the desk, 2026-12-01 (sitting of "
      + DATE_LINE + "), from the build's own gate data. "
      "Composition: renamed DejaVu Serif base + sixty "
      "purpose-drawn hand-gesture seats in the Private Use Area "
      "(59 distinct outlines; one declared cross-register "
      "identity). Design plates: the three struck Da Vinci-"
      "manner plates, copied, originals untouched. Specimen "
      "struck from the delivered bytes. Exclusive authorship as "
      "the title block states.")
    A("")
    A(FLAGPOLE)
    A("")
    A("All Rights Reserved without Prejudice.")
    A("Under the Authority of the Living Man, standing in his "
      "Reservation.")
    A("")
    A("93 — Live, Love, and let Love, Live.")
    A("")
    A("— 1 of 1 (Markdown seat; the MAGVS PDF carries the "
      "resolving page footers) — | All Rights Reserved, Without "
      "Prejudice | Flagpole of Claim and Coinage reserved")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------
# THE MAGVS PDF — the same report in Teacher's Edition dress, the
#   map's sign column set in the Manvs face itself, the plates
#   embedded and labelled as art.
# ---------------------------------------------------------------------
def esc(t):
    return (str(t).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;"))


def report_pdf(data, plates):
    from weasyprint import HTML
    f = data["font"]
    reg = data["register"]
    rows = "".join(
        f"<tr><td class='sign'>{chr(0xE000 + i)}</td>"
        f"<td>{e['codepoint']}</td><td>{esc(e['gesture'])}</td>"
        f"<td>{esc(e['set'])}</td><td>{esc(e['source'])}</td>"
        f"<td>{esc(e['tier'])}</td>"
        f"<td>{esc(e['verdict'].split(' — ')[0])}</td></tr>"
        for i, e in enumerate(reg))
    refusals = "".join(
        f"<li><b>{esc(r['seat'])} — {esc(r['verdict'])}.</b> "
        f"{esc(r['reason'])}</li>" for r in data["refusals"])
    closepairs = "".join(
        f"<li><b>{esc(n)}:</b> {esc(t)}.</li>"
        for n, t in CLOSE_PAIR_NOTES)
    plate_imgs = "".join(
        f"<figure><img src='{(PLATES_DIR / (Path(p['file']).stem + '-print.jpg')).as_uri()}'/>"
        f"<figcaption>{esc(p['label'])} — design plate (art). "
        f"Copy seated at design-plates/{esc(p['file'])}; original "
        f"untouched in the scan's plate seat.</figcaption></figure>"
        for p in plates)
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
@font-face {{ font-family: 'LexMaster'; src: url('{MASTER.as_uri()}'); }}
@font-face {{ font-family: 'LexManvs'; src: url('{MANUS.as_uri()}'); }}
@page {{ size: A4; margin: 2.1cm 1.9cm 2.4cm 1.9cm;
  @bottom-center {{ content: "— " counter(page) " — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved";
    font-family: 'LexMaster'; font-size: 7.5pt; color: #4B0082; }} }}
body {{ font-family: 'LexMaster'; font-size: 10pt; line-height: 1.5; color: #1a1a1a; }}
h1 {{ font-size: 19pt; color: #4B0082; text-align: center; margin-bottom: 2pt; }}
h2.sub {{ font-size: 12.5pt; text-align: center; color: #4B0082; margin-top: 0; }}
h3.sub2 {{ font-size: 10.5pt; text-align: center; font-style: italic; margin-top: 0; }}
h2 {{ font-size: 12.5pt; color: #4B0082; border-bottom: 1.5px solid #FFD700; padding-bottom: 2pt; margin-top: 20pt; }}
p.center {{ text-align: center; }}
.gold {{ color: #8a6d00; }}
table {{ border-collapse: collapse; width: 100%; font-size: 7.6pt; }}
td, th {{ border: 0.6pt solid #999; padding: 2.5pt 3.5pt; vertical-align: top; }}
th {{ background: #f3eafd; color: #4B0082; text-align: left; }}
td.sign {{ font-family: 'LexManvs'; font-size: 17pt; text-align: center; width: 34pt; }}
figure {{ text-align: center; margin: 10pt 0; page-break-inside: avoid; }}
figure img {{ max-width: 82%; border: 0.8pt solid #4B0082; }}
figcaption {{ font-size: 8.5pt; color: #4B0082; margin-top: 3pt; }}
.small {{ font-size: 8.5pt; }}
</style></head><body>
<h1>LEX STELLARRVM MANVS — THE HAND-GLYPH SEAT</h1>
<h2 class="sub">The Familia's Sixteenth File: Sixty Gesture Glyphs in the Private Use Area</h2>
<h3 class="sub2">A Scientific Illuminist Building of the Gesture Field of the 66-Seam Scan's Check 5</h3>
<p class="center"><b>Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)</b><br/>
{DATE_LINE}<br/>
<b>Classification:</b> Enterprise • Educational • Research &amp; Development<br/>
<b>Method of Science, Aim of Religion</b></p>
<p class="center">{FLAGPOLE}</p>
<p class="center">All Rights Reserved without Prejudice.<br/>Under the Authority of the Living Man, standing in his Reservation.</p>

<h2>I. The Commission and the Reading of It</h2>
<p>The founder's order, 2026-12-01 19:47 EST, verbatim: <i>"Then add those to the hand glyph Lex Stellarrvm Familia. ttf develop the files with the plates."</i> The antecedent of "those" is the gesture field of the 66-Seam Scan's Check 5 — the hand and body sign systems the scan sourced and weighed the same evening. This build seats that field as a font: <b>LexStellarrvm-Manus.ttf</b>, the Familia's sixteenth file, beside the fifteen in fonts/lex-stellarrvm-family-66/, untouched.</p>
<p><b>The four-element test. Inputs:</b> the scan's sourced record (check5-sources-A.md, check5-sources-B.md, check5_results.json, mudra_map.json, sign_carrier.json) and the Familia master base (DejaVu Serif). <b>Processes:</b> a register struck from the sources alone; purpose-drawn ink-tube pictograms on the base grid; a zero-tolerance gate on the delivered bytes. <b>Outputs:</b> the font, this report, the specimen, the design plates. <b>Tolerances:</b> no gesture without the scan's source behind it; no standard-codepoint squatting; every sourced gesture ends SEATED, REFUSED with a reason, or COLLIDED with its coordinate — none silently dropped; a configuration that cannot be drawn distinctly is reported, never forced.</p>

<h2>II. The Register and Its Sources</h2>
<p>Sixty gestures seat, in three sets: <b>the ASL manual alphabet — 26 handshapes</b> (attested entire as a system; per-letter picturing tiers ride in the map — F is the standard NON-iconic counter-example, and the glyph draws the handshape, not a picture-claim); <b>the mudrā map's seals — 6</b> (jñāna, cin, añjali, dhyāna, bhūmisparśa, abhaya, with their loci in the scan's record; the map's kara-nyāsa and aṅga loci are placements ON the body, not hand configurations, and are not drawn); <b>the asaṁyuta hastas — 28</b> (Abhinaya Darpaṇa order and spellings; names/order/spellings ATTESTED, glosses DESCRIBED; the Nāṭyaśāstra 24-list differs and is not merged). The scan's mudrā list of 34 IS the 28 hastas plus the 6 seals — one field, counted once: <b>26 + 6 + 28 = 60 glyphs</b>.</p>

<h2>III. The Architecture — the Private Use Area, and the Name</h2>
<p>These signs hold no Unicode seats, and the Familia does not squat on unassigned standard codepoints. The register seats in the <b>Private Use Area, U+E000–U+E03B</b>, in register order. The family name reads <b>Lex Stellarrvm Manvs</b>: <i>manus</i>, the Latin for the hand, in the founder's inscriptional orthography (V for U in Latin and infrastructure, as <i>Stellarrvm</i> itself witnesses). The drawing convention, holding for all sixty: <b>the right hand, palm to the reader as the signer sees their own palm — the thumb at the reader's left</b> — ink tubes on the base grid, advance 1900, each configuration from the scan's sourced gloss. Movement gestures seat the movement's held instant; two-handed seals seat the seal's own composition. P is K pointed down; Q is G pointed down (a quarter turn — the first strike's half turn seated the fingers sideways, the proof sheet showed it, and the builder corrects it in the open); jñāna is cin inverted, palms down against palms up.</p>

<h2>IV. The Composition of the File</h2>
<p>A renamed copy of the master base (DejaVu Serif — Bitstream Vera terms, DejaVu changes in the public domain; base copyright and license preserved and appended to in the name table) carrying the sixty drawn seats new in the PUA; all other outlines unchanged. The composition is printed in the font's name ID 10 in plain words.</p>
<p>File: <b>LexStellarrvm-Manus.ttf</b> — {f['bytes']:,} bytes; SHA-256 <span class="small">{f['sha256']}</span>. Family (ID 1): {esc(f['family_name_id1'])}; PostScript (ID 6): {esc(f['postscript_name_id6'])}. TrueType flavour: {f['is_truetype_flavour']}; cmap entries in the delivered file: {f['glyph_count_cmap']:,}.</p>

<h2>V. The Gate</h2>
<p>Run against the reopened delivered bytes, zero tolerance: <b>cmap presence</b> — all 60 PUA seats present ({'PASS' if all(data['present_in_delivered'].values()) else 'FAIL'}); <b>outline fingerprints</b> — distinct for all seats except the one declared collision at §VII, carried as a finding ({'PASS' if data['fingerprints_unique'] else 'FAIL'}); <b>raster ink proof</b> — every glyph proven to carry ink ({'PASS' if all(data['raster_ink_ok'].values()) else 'FAIL'}); <b>register completeness</b> — read back against the scan's sources: 60 seated (one by a shared outline, declared), 4 refusals printed, none silently dropped (PASS). <b>Glyph gate: {data['glyph_gate']}.</b> Pairwise raster similarity was also measured (48 px ink-mask overlap): one-hand pictograms share a palm-and-fingers mass, so the measure runs high across the set; the outline fingerprints are the distinctness proof, and the closest pairs print at §VII with the mark that parts each.</p>

<h2>VI. The Codepoint Map — the Full Register</h2>
<table><tr><th>Sign</th><th>Codepoint</th><th>Gesture</th><th>Set</th><th>Source in the scan's record</th><th>Tier</th><th>Verdict</th></tr>
{rows}</table>
<p class="small">Each glyph's defining configuration — the gloss it was drawn from — is recorded in MANUS-BUILD-DATA.json beside the font, entry for entry. Verdicts in full ride there too; COLLIDED is expanded at §VII.</p>

<h2>VII. Refusals, the Collision, and the Close Pairs</h2>
<p><b>Refused, with reasons:</b></p>
<ul>{refusals}</ul>
<p><b>The collision — a finding, printed with its coordinate.</b> Candrakalā (U+E02D) is sūcī with the thumb released: index raised, middle/ring/little folded, thumb out. That is, part for part, the ASL letter L (U+E00B). The gate's first strike caught the outlines identical; the desk checked the sources, and the sources agree — two registers, one hand. The build does not force a distinction the sources do not carry: <b>both codepoints seat the one outline</b>, and the identity stands as a bridge between the registers at U+E00B / U+E02D, found by the build. The register thus holds 60 codepoints on 59 distinct outlines.</p>
<p><b>The close pairs</b> (highest raster overlap, with the mark that parts each):</p>
<ul>{closepairs}</ul>

<h2>VIII. The Plates and the Specimen — Two Kinds, Kept Distinct</h2>
<p>The founder's Da Vinci-manner plates, struck 2026-12-01 and delivered in chat as art, ride with the files as this build's <b>design plates</b> — copies seated at fonts/lex-stellarrvm-family-66/design-plates/, the originals untouched at their seat in research/66-seam-scan/plates-davinci/. <b>Plate III (semaphore) does not exist</b> — it was not generated, and nothing in this build implies it; semaphore's signs are paired-arm body positions, and neither the plate nor the glyph register seats them as hands. The <b>specimen</b> is the other kind: the font's own glyphs at proof size, struck from the delivered file (LEX-STELLARRVM-MANUS-SPECIMEN.png / .pdf). The specimen's hands are the font's; the plates are art. Attestation stays where it lives — in the scan's sourced map; this font carries the signs, and this report says so.</p>
{plate_imgs}

<h2>IX. The Wells</h2>
<p>The gesture field's wells are the scan's own: the Abhinaya Darpaṇa in Ghosh's translation [H1] and the Hasta digests [H2]–[H5]; the yoga-seal descriptions [Y1]–[Y3]; the ASL handshape record and the picturing scholarship (Padden &amp; Gunsauls 2003) in check5-sources-B.md. The drawing kit and the gate are the Familia's own, from the ABC and Script builds. Nothing in this section is a proof of anything but where the desk read.</p>

<h2>X. Table of Authorities (condensed)</h2>
<p>The founder's order, 2026-12-01 19:47 EST · The 66-Seam Scan, Check 5 record (the register's sources) · Abhinaya Darpaṇa, asaṁyuta hastas 1–28, in the scan's citation [H1]–[H5] · SP-ARR-001 v1.2 + EE-ARR-FR 1.2 (the house standard, seated 2026-11-29) · The DejaVu Fonts License (the base face's terms, preserved in the file).</p>

<h2>XI. Colophon</h2>
<p>Generated at the desk, 2026-12-01 (sitting of {DATE_LINE}), from the build's own gate data. Composition: renamed DejaVu Serif base + sixty purpose-drawn hand-gesture seats in the Private Use Area (59 distinct outlines; one declared cross-register identity). Design plates: the three struck Da Vinci-manner plates, copied, originals untouched. Specimen struck from the delivered bytes. Exclusive authorship as the title block states.</p>
<p>{FLAGPOLE}</p>
<p>All Rights Reserved without Prejudice.<br/>Under the Authority of the Living Man, standing in his Reservation.</p>
<p><b>93 — Live, Love, and let Love, Live.</b></p>
</body></html>"""
    HTML(string=html).write_pdf(str(REPORT_PDF))
    import subprocess
    out = subprocess.run(["pdfinfo", str(REPORT_PDF)],
                         capture_output=True, text=True).stdout
    pages = int([ln for ln in out.splitlines()
                 if ln.startswith("Pages:")][0].split()[1])
    return pages


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    plates = seat_plates()
    spec_sizes = build_specimen(data["register"])
    REPORT_MD.write_text(report_md(data, plates, spec_sizes),
                         encoding="utf-8")
    pages = report_pdf(data, plates)
    print("plates seated:", [p["file"] for p in plates])
    print("specimen:", SPEC_PNG.stat().st_size, SPEC_PDF.stat().st_size)
    print("report MD:", REPORT_MD.stat().st_size)
    print("report PDF pages:", pages, "bytes:", REPORT_PDF.stat().st_size)
    print("report PDF sha256:", sha256(REPORT_PDF))


if __name__ == "__main__":
    sys.exit(main())
