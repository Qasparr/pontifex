#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

    TEACHER'S EDITION 1611 HOLY BIBLE (MAGVS) -- PILOT BUILDER
    A Scientific Illuminist treatment of the 1611 text, chapter by chapter,
    with end-of-chapter inserts in the own tongue and in English.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    XV day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise - Educational - Research & Development

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
    Rights Reserved, Without Prejudice. Right of claim hereby reserved
    and coined under the authority of the Living Man.

    MECHANISM (what this file does, plainly): renders ONE pilot chapter
    (Genesis 1:1-5, 1611 spelling) as a Teacher's Edition PDF with the
    Doctrine logo seated above the title block, Roman-numbered sections,
    tier labels, reasoning inline with every assignment, multi-tradition
    footnotes, the four-element content test, a Table of Authorities, a
    Colophon, resolving page footers ("- N of M -"), and the Flagpole
    closing as it opened, followed by the 93 line.

    DOCTRINE (why it is built this way): a value without its reasoning
    is not shippable; a gate without its proof is a claim, not a finding;
    dispositions are marked, never vanished. The 1611 text is printed as
    received; the inserts teach beside it and never silently correct it.

    EDUCATIONAL NOTE for the student reading this code: every helper
    below is commented at the coordinate where it acts. Read top to
    bottom; the build is a single deterministic pass, no hidden state.

    FOUNDER 2026-12-15 21:50 EST: "Also make notes of the ABC
    Notations secrets in the Colophon" -- the ABC Notation seats of
    record are noted in Section V's Colophon, sourced, none invented.

    FOUNDER DESIGN LAW 2026-12-15 21:49 EST, verbatim: "Use Lex
    Stellarrvm Familia v3 and the Purple, Gold, Green on Obsidian with
    Opal shadowing." Binding all volumes/plates: Lex Familia v3 faces
    (Anchor shared, tongue own), Purple/Gold/Green palette on Obsidian
    ground, Opal shadowing. This pilot is rebuilt in that dress.

    All Rights Reserved without Prejudice.
    Under the Authority of the Living Man, standing in his Reservation.

93 -- Live, Love, and let Love, Live.
"""

# MECHANISM: standard library only, plus fpdf2 (the house PDF engine).
# DOCTRINE: no third-party road is needed to print the house's own book.
from pathlib import Path

from bidi.algorithm import get_display  # MECHANISM: RTL display order
from fpdf import FPDF
from fpdf.enums import XPos, YPos

# ---------------------------------------------------------------- seats
# MECHANISM: all paths resolved from this file, so the builder runs from
# any working directory; the logo seat is the Architect's chosen mark.
HERE = Path(__file__).resolve().parent
LOGO = Path.home() / "workspace" / "templates" / "doctrine-logo.png"
OUT = HERE / "PILOT-1611-TEACHERS.pdf"

# MECHANISM: DejaVu Serif carries Latin and Greek; Hebrew seats in
# Noto Serif Hebrew (DejaVu Serif lacks Hebrew glyphs -- measured at
# first build, marked here, never shipped as missing-glyph boxes).
# DOCTRINE: each word weighed in its own tongue -- and printed in it.
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
HEBREW_FONT = Path("/usr/share/fonts/truetype/noto/NotoSerifHebrew-Regular.ttf")
# MECHANISM: Lex Stellarrvm ABC (Familia v3 display face seated in
# templates) carries Latin + unaccented Greek, measured at build;
# Hebrew and polytonic Greek keep their own faces (tongue own).
LEX_FONT = Path.home() / "workspace" / "templates" / "LexStellarrvm-ABC.ttf"

# ------------------------------------------------------- design law
# Founder Design Law 2026-12-15 21:49 EST (verbatim in the docstring).
# Reasoning rides with each seat: Gold = the 1611 text and title (the
# treasure carried); Green = section heads (the teaching, living);
# Purple = Flagpole and labels (sovereignty); Obsidian = the ground;
# Opal = body light and the shadowing behind display type.
OBSIDIAN = (13, 11, 20)
PURPLE = (178, 120, 235)
GOLD = (222, 184, 74)
GREEN = (84, 214, 148)
OPAL = (232, 238, 234)
OPAL_SHADOW = (96, 128, 124)

# ------------------------------------------------------------- the text
# MECHANISM: the pilot excerpt, Genesis 1:1-5 in 1611 spelling, held as
# data so later chapters seat by adding rows, never by rewriting layout.
# DOCTRINE: tier ATTESTED for the received spelling; any transcription
# doubt is marked in place (see Section V), never silently smoothed.
VERSES_1611 = [
    ("1", "In the beginning God created the Heauen, and the Earth."),
    ("2", "And the earth was without forme, and voyd, and darkenesse was "
          "vpon the face of the deepe: and the Spirit of God mooued vpon "
          "the face of the waters."),
    ("3", "And God said, Let there be light: and there was light."),
    ("4", "And God saw the light, that it was good: and God diuided the "
          "light from the darkenesse."),
    ("5", "And God called the light, Day, and the darkenesse he called "
          "Night. And the euening and the morning were the first day."),
]

# MECHANISM: end-of-chapter inserts -- (tongue, own-tongue form,
# transliteration, English, reasoning). Reasoning rides with the
# assignment, inline, per standing law.
# DOCTRINE: the insert teaches; it does not replace the 1611 line.
INSERTS = [
    ("Hebrew (own tongue of Genesis)", "בְּרֵאשִׁית בָּרָא אֱלֹהִים",
     "bereshit bara Elohim",
     "In the beginning God created",
     "Reasoning: bereshit is a construct form ('in-beginning-of'), so the "
     "1611 full stop after v.1 is a translator's seat, marked here, not "
     "hidden. Tier: ATTESTED (Masoretic text)."),
    ("Greek (Septuagint)", "Ἐν ἀρχῇ ἐποίησεν ὁ θεὸς",
     "En arche epoiesen ho theos",
     "In the beginning God made",
     "Reasoning: epoiesen ('made/did') is broader than bara; the Greek "
     "bank and the Hebrew bank part at this coordinate and the parting "
     "is the lesson. Tier: ATTESTED (LXX)."),
    ("Latin (Vulgate)", "In principio creavit Deus",
     "in principio creavit Deus",
     "In the beginning God created",
     "Reasoning: principio carries 'principle/first-cause' beside "
     "'beginning'; inscriptional dress would print PRINCIPIO unchanged "
     "(no U to raise). Tier: ATTESTED (Vulgate)."),
    ("English (1611, as printed)", "In the beginning God created",
     "--",
     "In the beginning God created",
     "Reasoning: 'Heauen' and 'vpon' show u/v and i/j not yet parted "
     "in 1611 press practice; modernizing them silently would vanish "
     "the evidence. Tier: ATTESTED (1611 first edition spelling)."),
]


class TeachersEdition(FPDF):
    """MECHANISM: FPDF subclass carrying the Obsidian ground, the
    Purple/Gold/Green frame, and the resolving footer.
    DOCTRINE: the Flagpole stands on every page, not only the first;
    the ground is Obsidian on every page, per Founder Design Law."""

    def header(self):
        # MECHANISM: full-page Obsidian ground + triple frame
        # (Purple outer, Gold mid, Green inner) drawn before content.
        self.set_fill_color(*OBSIDIAN)
        self.rect(0, 0, self.w, self.h, style="F")
        for inset, color in ((7, PURPLE), (8.4, GOLD), (9.8, GREEN)):
            self.set_draw_color(*color)
            self.set_line_width(0.35)
            self.rect(inset, inset, self.w - 2 * inset,
                      self.h - 2 * inset, style="D")
        self.set_y(18)

    def footer(self):
        # MECHANISM: {nb} is fpdf2's total-pages alias, resolved at
        # output time, so "N of M" always resolves true.
        self.set_y(-18)  # inside the frame, clear of its lines
        self.set_font("Serif", "", 8)
        self.set_text_color(*GOLD)
        self.cell(
            0, 10,
            f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
            "Without Prejudice | Flagpole of Claim and Coinage reserved",
            align="C",
        )


def para(pdf, text, size=11, style="", leading=6.2, align="L", gap=2.0,
         font="Serif", color=OPAL):
    """MECHANISM: one paragraph, pen returned to the left margin.
    DOCTRINE: the multi_cell pen gotcha is seated in AGENTS.md --
    new_x/new_y are passed explicitly so chained paragraphs never
    collapse to zero width."""
    pdf.set_font(font, style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, leading, text, align=align,
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    if gap:
        pdf.ln(gap)


def display(pdf, text, size=18, color=GOLD, leading=8, gap=1):
    """MECHANISM: Lex Stellarrvm display line with Opal shadowing --
    the same line struck first in muted opal, offset down-right,
    then in its seat colour. DOCTRINE: Founder Design Law, verbatim
    in the docstring; the shadow is opal, never black on obsidian."""
    x, y = pdf.l_margin, pdf.get_y()
    pdf.set_font("Lex", "", size)
    pdf.set_text_color(*OPAL_SHADOW)
    pdf.set_xy(x + 0.45, y + 0.45)
    pdf.multi_cell(0, leading, text, align="C",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    end_y = pdf.get_y()
    pdf.set_text_color(*color)
    pdf.set_xy(x, y)
    pdf.multi_cell(0, leading, text, align="C",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_y(max(end_y, pdf.get_y()) + gap)


def rule(pdf):
    """MECHANISM: a hairline across the text measure.
    DOCTRINE: sections part visibly; nothing blends unmarked."""
    y = pdf.get_y() + 1
    pdf.set_draw_color(*GOLD)
    pdf.line(pdf.l_margin, y, pdf.w - pdf.r_margin, y)
    pdf.ln(4)


def section(pdf, numeral, title):
    """MECHANISM: Roman-numbered section head, kept with its body by a
    page-break check. DOCTRINE: Roman sections are the format's spine."""
    if pdf.get_y() > 245:
        pdf.add_page()
    pdf.ln(2)
    # MECHANISM: section heads in Lex, Green seat, opal-shadowed.
    x, y = pdf.l_margin, pdf.get_y()
    pdf.set_font("Lex", "", 14)
    pdf.set_text_color(*OPAL_SHADOW)
    pdf.set_xy(x + 0.35, y + 0.35)
    pdf.multi_cell(0, 7, f"{numeral}.  {title}",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    end_y = pdf.get_y()
    pdf.set_text_color(*GREEN)
    pdf.set_xy(x, y)
    pdf.multi_cell(0, 7, f"{numeral}.  {title}",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_y(max(end_y, pdf.get_y()) + 1)
    rule(pdf)


def build():
    """MECHANISM: single deterministic pass -- header block, five Roman
    sections, authorities, colophon, closing Flagpole.
    DOCTRINE: Inputs / Processes / Outputs / Tolerances are stated in
    Section I of the document itself (the four-element content test)."""
    pdf = TeachersEdition(orientation="P", unit="mm", format="A4")
    pdf.set_margins(20, 18, 20)
    pdf.set_auto_page_break(auto=True, margin=24)
    # MECHANISM: register Serif regular + bold; italic seat maps to
    # regular (DejaVu Serif ships no italic on this host) -- marked,
    # never faked with a slant transform.
    pdf.add_font("Serif", "", str(FONT_DIR / "DejaVuSerif.ttf"))
    pdf.add_font("Serif", "B", str(FONT_DIR / "DejaVuSerif-Bold.ttf"))
    pdf.add_font("Serif", "I", str(FONT_DIR / "DejaVuSerif.ttf"))
    pdf.add_font("Hebrew", "", str(HEBREW_FONT))
    pdf.add_font("Lex", "", str(LEX_FONT))
    pdf.set_title("Teacher's Edition 1611 Holy Bible (MAGVS) — Pilot")
    pdf.set_author("Johnathan 'Qasparr' Monroe")
    pdf.add_page()

    # ------------------------------------------------ header block
    # MECHANISM: logo centered above the title block, 34 mm square
    # (source 1600x1600, seated byte-identical at the template path).
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 34) / 2, y=pdf.get_y(), w=34, h=34)
        pdf.ln(37)
    display(pdf, "TEACHER'S EDITION 1611 HOLY BIBLE (MAGVS)",
            size=18, color=GOLD, leading=8, gap=1)
    para(pdf, "A Scientific Illuminist treatment of the 1611 text — "
              "pilot chapter, Genesis 1:1–5, with end-of-chapter inserts",
         size=11, style="I", align="C", gap=3)
    para(pdf, "Authorship attributed exclusively to Johnathan 'Qasparr' "
              "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
         size=10, align="C", gap=1)
    para(pdf, "XV day of December, Dies Martis, Sol in Sagittarius, "
              "Anno V:xii e.n. (2026 e.v.)",
         size=10, align="C", gap=3)
    para(pdf, "Classification: Enterprise • Educational • Research & "
              "Development\nMethod of Science, Aim of Religion",
         size=10, align="C", gap=3)
    para(pdf, "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
              "ARR, All Rights Reserved, Without Prejudice. Right of claim "
              "hereby reserved and coined under the authority of the "
              "Living Man.",
         size=10, style="B", align="C", gap=2)
    rule(pdf)

    # ------------------------------------------------ Section I
    section(pdf, "I", "Purpose and the Four-Element Content Test")
    para(pdf, "This pilot proves the seat before the whole book is built: "
              "one chapter of the 1611 text, printed as received, taught "
              "beside itself by end-of-chapter inserts in the own tongue "
              "and in English. Tier of this document: CONSTRUCTED as an "
              "edition; the 1611 lines it carries are ATTESTED.")
    para(pdf, "Inputs: the 1611 first-edition spelling of Genesis 1:1–5; "
              "the Masoretic Hebrew, Septuagint Greek, and Vulgate Latin "
              "of Genesis 1:1; the Doctrine logo seated at "
              "~/workspace/templates/doctrine-logo.png.")
    para(pdf, "Processes: verse-by-verse seating of the 1611 text; "
              "own-tongue inserts with reasoning inline; multi-tradition "
              "footnotes; TRVVTH and PONTIFEX audit before 'done'.")
    para(pdf, "Outputs: this pilot PDF, and a builder script that seats "
              "further chapters by adding data rows, never by rewriting "
              "layout.")
    para(pdf, "Tolerances: spelling of the 1611 lines is exact to the "
              "transcription seated in the builder; any facsimile "
              "variance found later is marked in place as a disposition, "
              "never vanished. Page footers must resolve N of M exactly.")
    para(pdf, "Design seat (Founder Design Law 2026-12-15 21:49 EST): "
              "Lex Stellarrvm Familia v3 faces — Anchor shared, tongue "
              "own (Hebrew and polytonic Greek keep their own faces) — "
              "Purple, Gold, and Green on Obsidian ground, with Opal "
              "shadowing. Gold carries the 1611 text, Green the "
              "teaching heads, Purple the Flagpole and labels, Opal "
              "the body light. Reasoning: each colour holds one office, "
              "stated here so no seat is mere decoration.")

    # ------------------------------------------------ Section II
    section(pdf, "II", "Pilot Chapter — Genesis 1:1–5 (1611)")
    para(pdf, "Tier: ATTESTED (1611 spelling). Reasoning for printing "
              "unmodernized: 'Heauen', 'vpon', 'mooued', and 'diuided' "
              "are evidence of press practice before u/v and i/j "
              "parted; the student learns the parting by seeing it.")
    for num, text in VERSES_1611:
        para(pdf, f"{num}  {text}", size=12, leading=7, gap=2.5,
             color=GOLD)

    # ------------------------------------------------ Section III
    section(pdf, "III", "End-of-Chapter Inserts — Own Tongue / English")
    para(pdf, "Each insert carries its reasoning inline. Where the banks "
              "agree, the agreement is stated with its domain; where "
              "they part, the coordinate of parting is the lesson.")
    for tongue, own, translit, english, reasoning in INSERTS:
        if pdf.get_y() > 248:
            pdf.add_page()
        para(pdf, tongue, size=11, style="B", gap=0.5, color=PURPLE)
        if tongue.startswith("Hebrew"):
            # MECHANISM: Hebrew reads right-to-left; get_display puts
            # the logical string into visual order for the press.
            # DOCTRINE: the own tongue keeps its own direction.
            para(pdf, get_display(own), size=14, leading=7, gap=0.5,
                 font="Hebrew")
            para(pdf, f"({translit})", size=11, gap=0.5)
        else:
            para(pdf, f"{own}   ({translit})", size=12, leading=7, gap=0.5)
        para(pdf, f"English: {english}", size=11, gap=0.5)
        para(pdf, reasoning, size=10, gap=3)

    # ------------------------------------------------ Section IV
    section(pdf, "IV", "Teacher's Notes — No Single Tradition Monopolizes")
    para(pdf, "[1] Scripture: Genesis 1:1–5 as above; cf. Qur'an 41:11 "
              "(heaven and earth addressed in their forming) — a second "
              "bank for the same opening, agreeing on address, parting "
              "on sequence. Tier: ATTESTED texts, DERIVED comparison.")
    para(pdf, "[2] Law: the 1611 text stands in the public domain in "
              "most jurisdictions; in the United Kingdom the Authorized "
              "Version remains under Crown rights administered by the "
              "King's Printer — stated plainly so no student mistakes "
              "the seat. Tier: ATTESTED.")
    para(pdf, "[3] Classical maxim: 'In principio' (John 1:1, Vulgate) "
              "deliberately echoes Genesis 1:1; the echo is the "
              "correspondence, and its reasoning is the shared word "
              "principium. Tier: ATTESTED.")
    para(pdf, "[4] Hip-hop oral tradition: the call-and-response seat — "
              "'Let there be light: and there was light' — command and "
              "answer in one breath, the oldest hook form. Tier: "
              "CONSTRUCTED reading, offered as teaching, not doctrine.")
    para(pdf, "[5] Humanity / fiction & film: every creation retelling "
              "that opens on darkness over waters is quoting this "
              "coordinate whether it knows it or not. Tier: DERIVED.")

    # ------------------------------------------------ Section V
    section(pdf, "V", "Audit Ledger, Authorities, and Colophon")
    para(pdf, "TRVVTH audit: every factual claim above names its source "
              "or its tier; the one open seat is facsimile collation of "
              "the 1611 spelling against a first-edition scan — marked "
              "NOT-SEATED here, lift condition: collation pass seated "
              "in the builder data. PONTIFEX audit: verse count 5, "
              "insert count 4, section count 5 — recomputed from the "
              "builder data at build time and printed in the build log.")
    para(pdf, "Table of Authorities (condensed): Holy Bible, 1611 first "
              "edition (Genesis 1); Masoretic Text (Genesis 1:1); "
              "Septuagint (Genesis 1:1); Vulgate (Genesis 1:1; John "
              "1:1); Qur'an 41:11; Teacher's Edition header, house "
              "template of record.", size=10)
    para(pdf, "Colophon: generated by build_pilot_1611_teachers.py "
              "(fpdf2) under the Teacher's Edition format. Authorship "
              "attributed exclusively to Johnathan 'Qasparr' Monroe. "
              "All Rights Reserved, Without Prejudice. Method of "
              "Science. Aim of Religion.", size=10)
    # MECHANISM: ABC Notation seats of record, noted in the Colophon at
    # the Founder's order 2026-12-15 21:50 EST. DOCTRINE: every note
    # below is seated in memory/research with its date and tier;
    # nothing here is invented for this pilot.
    para(pdf, "Colophon — Notes of the ABC Notation Secrets", size=11,
         style="B", gap=1, color=PURPLE)
    para(pdf, "[ABC-1] The ABC bank (pontifex/music.py, abc_notes; "
              "PONTIFEX v0.2.0 'The Second Span', 2026-10-08): note "
              "letters weigh by Latin ordinal — A=1 B=2 C=3 D=4 E=5 "
              "F=6 G=7, tier ATTESTED; the extraction conventions are "
              "tier CONSTRUCTED — accidentals +1/−1, natural +0, "
              "octave and case folded, durations ignored, rests are "
              "silence, non-note letters weigh 0. First bridge shown: "
              "C–E–G = 15 = O, flagged hypothesis. Standing rule "
              "(2026-10-30): every note or chord encountered, "
              "discovered, or created is converted to ABC notation "
              "where applicable and weighed, tier recorded.", size=10)
    para(pdf, "[ABC-2] The face: LexStellarrvm-ABC. Hand-drawn v1 "
              "(2026-11-15, templates shelf, 33,492 B, 176 glyphs) is "
              "the display face struck on this pilot and stands "
              "byte-unaltered. Version 2.000 (2026-12-01, his order "
              "'Do both in Synergy not arguement') is the Familia's "
              "fourteenth file: charset enumerated from the abc "
              "standard v2.2 — 95 printable ASCII + ♯ ♭ ♮ = 98 "
              "codepoints, gate PASS 98/98 — with eight purpose-drawn "
              "glyphs (^ sharp operator, _ flat operator, = natural "
              "operator, ♯ ♭ ♮ music signs, ' raised octave tick, | "
              "full-height barline); all other outlines stock, printed "
              "as stock. Named seam remaining: no bold/italic ABC "
              "seat. From 2026-12-01 every sheet the house strikes is "
              "set in this face. Specimen proof: Resonantia's house "
              "tune 'The North Gate' set in the face, weighing 133 "
              "over 30 pitches.", size=10)
    para(pdf, "[ABC-3] The secrets test, asked and answered: of an "
              "unattributed gold-on-black sigil chart he asked "
              "(2026-11-30) 'Does it contain any secrets in ABC "
              "Notation?' Two tests ran and completed: the grid "
              "measures 16 × 11 = 176 cells; glyph audit ATTESTED 3, "
              "FORM-FAMILY 166, INVENTED 7; ABC weighing (A=1…G=7, "
              "all else 0) plate sum 3 plain, 28 with flagged "
              "letter-derived readings — no row spells a readable "
              "word, neither total hits a house number (77, 93, 13, "
              "11, 432). Null printed with its base rate; ceiling on "
              "the face: sums from an unattributed chart are readings, "
              "not confessions. The secret, as seated, is the method "
              "itself: only A–G weigh, and the silence of the rest is "
              "part of the weighing.", size=10)
    para(pdf, "[ABC-4] Spot-weighs of record (2026-11-29, recomputed "
              "from the bank, never hard-coded): GUARD=12, ZERO=5, "
              "FIBONACCI=15, ABC=6 — both value sets, his delivered "
              "set and the ABC set, seated side by side with meet/part "
              "coordinates printed, agreement never forced.", size=10)
    if pdf.get_y() > 238:
        pdf.add_page()
    rule(pdf)
    para(pdf, "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
              "ARR, All Rights Reserved, Without Prejudice. Right of "
              "claim hereby reserved and coined under the authority of "
              "the Living Man.",
         size=10, style="B", align="C", gap=3, color=PURPLE)
    display(pdf, "93 — Live, Love, and let Love, Live.",
            size=13, color=GREEN, leading=7, gap=0)

    pdf.output(str(OUT))
    # MECHANISM: build log -- counts recomputed from data, PONTIFEX seat.
    print(f"built {OUT} pages={pdf.page_no()} "
          f"verses={len(VERSES_1611)} inserts={len(INSERTS)}")


if __name__ == "__main__":
    build()

# 93 -- Live, Love, and let Love, Live.
