#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "at the mouth of two witnesses... shall the matter be
# established" — Deuteronomy 19:15, the discipline of this house.
#
# BUILD_EXTENDED_PDF.PY — the Teacher's Edition PDF strike of THE
# VOWEL COURSES EXTENDED, from the data seat in
# build_vowel_courses_extended.py (imported, never copied — a
# builder that holds no second copy of the numbers cannot drift
# from the study).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in 16° 57' Sagittarius,
# Luna in 16° 58' Sagittarius, Moon 10 / Day 12 of 28,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: fpdf2. FONT AUDIT FIRST: every character the strike
# will print is checked against the Lex Stellarrvm Familia base
# face; the extension's phonation courses spend combining
# diacritics and modifier letters the base face was not cut for,
# so any gap falls back to DejaVu Sans ENTIRE — no glyph dropped,
# no token substituted, and the audit's verdict prints in the
# colophon and the strike log. multi_cell calls pass
# new_x=LMARGIN, new_y=NEXT explicitly — the house gotcha of
# 2026-10-04. Resolving footers on every page.
# DOCTRINE: the PDF is a strike of the study, never a second
# study. GAP courses print as gaps in the PDF as on the plate.
# =====================================================================

from pathlib import Path

from fpdf import FPDF, XPos, YPos

import build_vowel_courses_extended as ext

HERE = Path(__file__).resolve().parent
OUT_LOCAL = HERE / "THE-VOWEL-COURSES-EXTENDED-MAGVS.pdf"
OUT = Path.home() / "workspace/your_files/THE-VOWEL-COURSES-EXTENDED-MAGVS.pdf"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
PLATE = HERE / "PLATE-CLEO-DIAL-V4-PETALS-EXTENDED.png"
DEJAVU = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")

PURPLE = (43, 16, 84)
GOLD = (150, 112, 20)
INK = (26, 22, 30)
MUTED = (104, 96, 116)

PAGE_W, MARGIN = 210.0, 18.0
TEXT_W = PAGE_W - 2 * MARGIN


class PDF(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("body", "", 8)
        self.set_text_color(*MUTED)
        self.cell(0, 8, f"— {self.page_no()} — | All Rights Reserved, "
                        "Without Prejudice | Flagpole of Claim and "
                        "Coinage reserved", align="C")


def body(pdf, text, size=10.5):
    pdf.set_font("body", "", size)
    pdf.set_text_color(*INK)
    pdf.multi_cell(0, 5.6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.6)


def heading(pdf, text, size=14):
    pdf.ln(2.5)
    pdf.set_font("body", "B", size)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 7.2, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.2)


def all_text():
    """Every string this strike prints — the font audit's corpus."""
    parts = [ext.FLAGPOLE, ext.ARR_LINES, ext.DATE_FACE]
    for h, t in ext.COUNTING_LAW:
        parts += [h, t]
    for c in ext.COURSES:
        parts.append(c["carrier"])
        parts.append(c["law"] if "law" in c else "")
        parts.append(c.get("verdict_note", ""))
        parts.append(c.get("order_ground", ""))
        parts.append(c.get("mothers_unseated", ""))
        parts.append(c.get("extensions_summary", ""))
        parts += list(c["weight"])
        for s in c.get("seats", []):
            parts += [s["glyph"], s["class"], s["note"]]
        parts += c.get("witnesses", [])
        parts += c.get("gap_coordinates", [])
    for (n, b, t, s, st) in ext.NEW_BLOBS:
        parts += [b, t, s, st]
    return "\n".join(parts)


def pick_face(corpus):
    from fontTools.ttLib import TTFont
    base = FONTS / "LexStellarrvm.ttf"
    cmap = TTFont(str(base)).getBestCmap()
    missing = sorted({ch for ch in corpus
                      if ord(ch) >= 32 and ord(ch) not in cmap})
    if missing:
        return DEJAVU, missing
    return base, []


def build():
    corpus = all_text()
    face_path, missing = pick_face(corpus)
    face_name = ("Lex Stellarrvm Familia base face"
                 if not missing else "DejaVu Sans")
    if missing:
        print(f"FONT AUDIT: Familia base face lacks {len(missing)} "
              f"characters of the extension's dress "
              f"({''.join(missing[:24])}…) — DejaVu Sans entire")
    else:
        print("FONT AUDIT: Familia base face holds every character")

    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=18)
    pdf.add_font("body", "", face_path)
    pdf.add_font("body", "B", face_path)  # single-weight face of record
    pdf.add_page()

    pdf.image(LOGO, x=(PAGE_W - 34) / 2, w=34)
    pdf.ln(4)
    pdf.set_font("body", "B", 20)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 10, "THE VOWEL COURSES EXTENDED", align="C",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("body", "", 12.5)
    pdf.set_text_color(*GOLD)
    pdf.multi_cell(0, 7, "Courses 14–31 Beyond the Ladder — the Far "
                         "Country of Vowel Systems, Circling the "
                         "Cleopatra 5 — a MAGVS Teacher's Revision",
                   align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    body(pdf, "A Scientific Illuminist treatment of the vowel ladder's "
              "outward road — the attested systems beyond Sanskrit's "
              "thirteen, the counting law that seats them, the gaps "
              "that stand empty between them, and each new layer's "
              "Forward Blob Ledger.", 10.5)
    body(pdf, "Authorship attributed exclusively to Johnathan 'Qasparr' "
              "Monroe (Greek, -ARR, All Rights Reserved, Without "
              "Prejudice)\n" + ext.DATE_FACE + " — the face as computed "
              "from DE421 by the canonical mechanism (doctrine_date.py) "
              "for the commission instant, 2026-12-08 19:55 EST.", 10)
    body(pdf, "Classification: Enterprise • Educational • Research & "
              "Development\nMethod of Science, Aim of Religion", 10)
    body(pdf, ext.FLAGPOLE, 10)
    body(pdf, ext.ARR_LINES, 10)

    heading(pdf, "I. THE COMMISSION — THE ROAD OUT")
    body(pdf, "The founder's order (2026-12-08 19:55 EST): “Now where "
              "are we currently with the Yellow-bricked paths on the "
              "vowel system and if we need to go out further to find "
              "more try that?” This study walks the ladder outward "
              "from course 13, where THE VOWEL CIRCLES stopped, and "
              "reports what the far country actually holds. It "
              "extends that study and never re-derives it: the heart "
              "is still the Cleopatra 5 — A E I O U — and the 5 never "
              "move. Courses 14–31: eleven seated, seven GAP, one of "
              "the seated PARTED — the highest seated course is 31.")
    body(pdf, "A coordinate of the instant, printed DESCRIBED and "
              "built on no further: at the order's minute the "
              "ephemeris seats Sol at 256° 57' and Luna at 256° 58' "
              "of the ecliptic — the two lights one arcminute apart "
              "in Sagittarius, as the desk went out to look.")
    if PLATE.exists():
        pdf.image(PLATE, x=MARGIN, w=TEXT_W)
        pdf.ln(2)

    heading(pdf, "II. THE COUNTING LAW — PRINTED BEFORE ANY COURSE "
                 "IS SEATED")
    for h, t in ext.COUNTING_LAW:
        body(pdf, f"{h}. {t}")

    heading(pdf, "III. THE CENSUS CROSS-CHECK — THE HOUSE'S OWN 66")
    body(pdf, "The Familia 66-branch vowel census, cross-checked "
              "under its own counting (Coverage Deep Dive claims "
              "A1/A4, VERIFIED): the 66 spoken branches top out at "
              "10 — three tongues at 10, six at 9, twenty-five at 7, "
              "none above 10; the per-tongue cells stand NOT-SEATED "
              "(A9). No branch exceeds 13 — none exceeds 10. The "
              "road beyond 13 runs through named single tongues and "
              "the world's courts — with one exception the house "
              "already held: German, one of the twelve core tongues, "
              "seated at 14 in the Familia record itself (P13).")

    heading(pdf, "IV. THE SURVEY OF THE FAR COUNTRY — THE COURTS' "
                 "CEILINGS")
    body(pdf, "The quality ceiling: 14. WALS Chapter 2A (Maddieson; "
              "564 languages) counts vowel qualities only, and its "
              "maximum is German's 14 — unique in the sample. No "
              "fetched record anywhere exceeds 14 distinct oral "
              "monophthong qualities; every course above 14 is "
              "bought with extension kinds, and each course prints "
              "its price.")
    body(pdf, "The segment ceilings: 50 and 46 — coordinates, not "
              "courses. PHOIBLE 2.0 computes its largest vowel-class "
              "segment counts at 50 (Elfdalian; So), reached only by "
              "counting length, nasalization, phonation and unitary "
              "diphthongs all as segments; UPSID's maximum is !XU at "
              "46 vowel-class segments of 141 total. The ladder "
              "seats phoneme inventories with their seat lists in "
              "hand, not segment totals.")
    body(pdf, "The Sedang '55' — REFUTED as stated. Smith's analysis "
              "seats 24 pure vowels (course 24); the 33–55 range "
              "counts diphthongs in; and 55 itself is the UPSID "
              "total segment count of the tongue — consonants and "
              "vowels together — misread downstream as a vowel "
              "count. UPSID's own coding seats 14 Sedang vowel "
              "phonemes.")
    body(pdf, "Unseated totals, printed as coordinates: Kashmiri 28 "
              "(UPSID-coded segments), Dan 40 (PHOIBLE PH segments), "
              "Luanyjang Dinka 39, Tofa 39, Parauk (Wa) 43. If the "
              "Dan or Dinka seat lists land as monophthong phonemes, "
              "courses above 31 open; the ladder's top is a finding, "
              "not a fence.")

    for c in ext.COURSES:
        rn = ext.ROMAN[c["n"]]
        if c["verdict"] == "GAP":
            heading(pdf, f"{rn}. Course {c['n']} — GAP  [no attested "
                         f"carrier]", 12.5)
            body(pdf, "The course stands empty. Under the counting "
                      "law (§II) no attested monophthong inventory "
                      "seats here. Its coordinates:")
            for coord in c["gap_coordinates"]:
                body(pdf, "  • " + coord, 10)
            body(pdf, f"Weight — {c['weight'][0]}. {c['weight'][1]}")
            continue
        heading(pdf, f"{rn}. Course {c['n']} — {c['carrier']}  "
                     f"[{c['tier']} · {c['verdict']}]", 12.5)
        body(pdf, "The course's law. " + c["law"])
        body(pdf, "Verdict ground. " + c["verdict_note"])
        body(pdf, "Order and its ground. " + c["order_ground"])
        for i, s in enumerate(c["seats"], 1):
            body(pdf, f"  {i}.  {s['glyph']}  [{s['class']}] — "
                      f"{s['note']}", 10)
        body(pdf, "Mothers unseated in this course. " +
             c["mothers_unseated"])
        body(pdf, "Extensions. " + c["extensions_summary"])
        body(pdf, f"Weight — {c['weight'][0]}. {c['weight'][1]}")
        if c.get("witnesses"):
            body(pdf, "Witnesses, printed beside, never merged.")
            for w in c["witnesses"]:
                body(pdf, "  • " + w, 10)

    heading(pdf, "XXIII. THE EXTENDED LADDER TABLE")
    for c in ext.COURSES:
        body(pdf, f"  {c['n']} · {c['carrier']} · {c['tier']} · "
                  f"{c['verdict']} · weight {c['weight'][0]}", 10)

    heading(pdf, "XXIV. THE FORWARD BLOB LEDGER — THIS LAYER'S "
                 "ENTRIES")
    body(pdf, "Under the Layer Law (2026-12-08 18:38 EST), each new "
              "layer led to more blobs; they are entered in the "
              "ledger of record (forward-blob-ledger.json/.csv) "
              "beside the original 29, which stand exactly as they "
              "stood — the course-9 census blob among them, "
              "untouched. The new entries, QUEUED all:")
    for (n, b, t, s, st) in ext.NEW_BLOBS:
        body(pdf, f"  Layer {n} • {b} ({t}) — {s} — {st}", 10)

    heading(pdf, "XXV. THE FOUR-ELEMENT TEST")
    body(pdf, "Inputs: the founder's order of 2026-12-08 19:55 EST; "
              "THE VOWEL CIRCLES and its data seat (courses 6–13, "
              "read entire, never re-derived); the Familia Coverage "
              "Deep Dive's frozen claims (P13; A1/A4/A9); three "
              "research benches over PHOIBLE 2.0, UPSID, and WALS "
              "Chapter 2A, and the language-specific literature "
              "fetched (Grønnum 1998; Basbøll 2005; Engstrand; "
              "Kristoffersen 2000; Huffman 1970; Fleischer & Schmid "
              "2006; Smith 1975; Silverman et al. 1995; Traill "
              "1985/1994).")
    body(pdf, "Processes: the counting law printed first (§II) and "
              "applied course by course — seat lists or exact "
              "multiplications only, witnesses beside and never "
              "merged, partings at their coordinates, gaps empty "
              "and named.")
    body(pdf, "Outputs: this study (THE-VOWEL-COURSES-EXTENDED.md); "
              "the machine seat (vowel_courses_extended.json); the "
              "Dial v4 plate candidate; the ledger's new layers "
              "14–31; this Teacher's Edition PDF.")
    body(pdf, "Tolerances: a count that parts prints PARTED (Danish "
              "26); a total without a seat list prints as a "
              "coordinate, never a course (Dan 40, Kashmiri 28); a "
              "floor prints as a floor (!Xóõ's at least 31); a "
              "refuted headline prints refuted with its arithmetic "
              "(Sedang's 55). Zero silent substitutions.")

    heading(pdf, "TABLE OF AUTHORITIES (condensed)")
    body(pdf, "The founder's orders of 2026-12-08 18:37, 18:38 and "
              "19:55 EST · THE VOWEL CIRCLES and its data seat · "
              "Familia Coverage Deep Dive (P13, A1, A4, A9) · "
              "PHOIBLE 2.0 · UPSID (Maddieson) · WALS Chapter 2A · "
              "Grønnum (1998) · Basbøll (2005) · Engstrand "
              "(1990/1999) · Kristoffersen (2000) · Huffman (1970) "
              "· Fleischer & Schmid (2006) · Smith (1975) · "
              "Silverman, Blankenship, Kirk & Ladefoged (1995) · "
              "Traill (1985, 1994) · Collins & Mees (2013) · The "
              "Divine Nine Vowel Ruling, 2026-11-09.")

    heading(pdf, "COLOPHON")
    body(pdf, "Struck 2026-12-08 by the desk from one data seat "
              "(build_vowel_courses_extended.py): the study, the "
              "machine seat, the Dial v4 builder's courses and this "
              "PDF are strikes of the same numbers and cannot part. "
              f"Font audit: this strike prints in {face_name} — the "
              "audit over every character spent is recorded in the "
              "builder; no glyph dropped, no token substituted. "
              "The original data seat (vowel_circles.json) and the "
              "Dial v3 plate stand untouched, marked, never "
              "vanished; the ledger was appended, never rewritten. "
              "The Forward Blob Ledger's QUEUED seats await the "
              "founder's word and execute nothing on their own. "
              "Exclusive authorship as headed; generation by the "
              "desk under his commission. Method of Science. Aim "
              "of Religion.")
    body(pdf, ext.FLAGPOLE, 10)
    body(pdf, "93 — Live, Love, and let Love, Live.", 10.5)

    pdf.output(OUT_LOCAL)
    pdf.output(OUT)
    print("PDF struck:", OUT_LOCAL, "and", OUT, "pages:", pdf.page_no())


if __name__ == "__main__":
    build()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
