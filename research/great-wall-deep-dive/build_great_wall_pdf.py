#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
# 93
#
# Epigraph: "Except the LORD build the house, they labour in vain that
# build it: except the LORD keep the city, the watchman waketh but in
# vain." — Psalm 127:1 (KJV), weighed beside §VII of the study herein.
#
# BUILD SCRIPT — THE GREAT WALL OF CHINA, DEEP DIVE
# A MAGVS Audit and Teacher's Revision, rendered as a Teacher's Edition PDF.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Date of build: 2026-12-08 e.v.
# Classification: Enterprise • Educational • Research & Development
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# ----------------------------------------------------------------------------
# MECHANISM (what this script does, step by step)
#   1. Reads the seated study text THE-GREAT-WALL-DEEP-DIVE.md ENTIRE —
#      no abridgement, no rewording. The Markdown is parsed into blocks
#      (headings, paragraphs, list items, per-section endnotes).
#   2. Renders the Teacher's Edition title block by hand from the MD's
#      own head (logo, title, subtitle, authorship, Thelemic date face,
#      Classification, Flagpole, the two SP-ARR-001 v1.2 lines).
#   3. Converts the founder's Da Vinci-manner sketch (WebP) to PNG with
#      PIL and seats it as PLATE I inside section XIII, captioned.
#   4. Builds the PDF TWICE (two-pass): pass 1 learns the page count,
#      pass 2 prints every footer as "— N of M —" with M resolved.
#
# DOCTRINE (why it is done this way)
#   * Footnotes 1-5 of the MD sit at the end of their own sections in the
#     source; they are therefore rendered as ENDNOTES PER SECTION, in
#     place, in a smaller face under a short rule — never dropped, never
#     moved to a foreign section, never renumbered.
#   * Fonts are chosen by COVERAGE, audited with fontTools before a
#     single page is drawn: Noto Serif carries the Latin/Greek body;
#     DejaVu Sans is the fallback for Hebrew graphs and the ≈ sign;
#     Noto Sans CJK (SC face extracted from the system TTC) carries
#     萬里長城 and 夯土. No glyph may fall to tofu.
#   * Hebrew runs are reversed into visual (RTL) order before drawing,
#     because fpdf2 lays glyphs in logical order; a Hebrew word printed
#     in logical order reads backwards on the page.
#   * fpdf2 GOTCHA (house law, AGENTS.md 2026-10-04): multi_cell(w=0)
#     leaves the pen at the RIGHT margin; every chained multi_cell in
#     this script passes new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# ============================================================================

import re
import sys
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image

# ---------------------------------------------------------------------------
# Paths — MECHANISM: every seat of the build is named once, here.
# ---------------------------------------------------------------------------
STUDY_DIR = Path(__file__).resolve().parent
SOURCE_MD = STUDY_DIR / "THE-GREAT-WALL-DEEP-DIVE.md"
LOGO_PNG = Path.home() / "workspace" / "templates" / "doctrine-logo.png"
PLATE_WEBP = (
    Path.home() / "workspace" / "imagine_media"
    / "media-generation-make-a-visual-in-da-vinci-sket-"
      "0-9b0bdbb2-cfe7-42c4-9ba0-c9210e9313fc.webp"
)
PLATE_PNG = STUDY_DIR / "plate-davinci-sketch.png"
CJK_TTF = STUDY_DIR / "NotoSansCJK-Regular.ttf"
OUTPUT_PDF = Path.home() / "workspace" / "your_files" / (
    "THE-GREAT-WALL-OF-CHINA-DEEP-DIVE-MAGVS.pdf"
)

# System font seats — DOCTRINE: coverage audited, see FONT_AUDIT below.
NOTO_SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
NOTO_SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
NOTO_SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
NOTO_SERIF_BI = "/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf"
DEJAVU_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CJK_TTC = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

FOOTER_TEXT = (
    "| All Rights Reserved, Without Prejudice "
    "| Flagpole of Claim and Coinage reserved"
)
PLATE_CAPTION = (
    "PLATE I — The Great Wall of China. A house rendering in the Da Vinci "
    "sketch manner, struck 2026-12-08 at the founder's order. DESCRIBED: "
    "a work of this house, never a historical artifact."
)

# ---------------------------------------------------------------------------
# Asset preparation
# ---------------------------------------------------------------------------

def ensure_cjk_ttf() -> None:
    """MECHANISM: fpdf2 cannot address one face inside a .ttc collection,
    so the SC face (index 2) of NotoSansCJK-Regular.ttc is extracted once
    into the study folder as a standalone TTF and reused thereafter.
    DOCTRINE: the extracted face is a tool of the build, seated beside
    the study it serves; the system TTC is never modified."""
    if CJK_TTF.exists():
        return
    from fontTools.ttLib import TTCollection

    ttc = TTCollection(CJK_TTC)
    # Index 2 == "Noto Sans CJK SC" (verified against the collection's
    # name table at first build: JP 0, KR 1, SC 2, TC 3, HK 4, ...).
    ttc.fonts[2].save(str(CJK_TTF))


def ensure_plate_png() -> None:
    """MECHANISM: PIL opens the founder's WebP sketch and writes it as
    PNG (fpdf2 embeds PNG natively). DOCTRINE: the plate is converted,
    never redrawn — the pixels seated are the pixels struck."""
    if PLATE_PNG.exists():
        return
    with Image.open(PLATE_WEBP) as im:
        im.convert("RGB").save(PLATE_PNG, "PNG")


# ---------------------------------------------------------------------------
# Markdown parsing — MECHANISM: block split, then inline-run split.
# DOCTRINE: the parser strips Markdown SIGNS only; every word of the
# study survives. Bold **...**, italic *...*, code `...` become styled
# runs; all other characters pass through byte for byte.
# ---------------------------------------------------------------------------

HEBREW_RUN = re.compile(r"[\u0590-\u05FF]+")


def visual_order(text: str) -> str:
    """MECHANISM: reverse each maximal run of Hebrew characters so the
    LTR pen of fpdf2 prints the word in its true RTL reading order."""
    return HEBREW_RUN.sub(lambda m: m.group(0)[::-1], text)


def parse_inline(text: str):
    """Return a list of (text, bold, italic, code) runs."""
    runs = []
    # Tokenise on **bold**, *italic*, `code` — bold first (longest sign).
    pattern = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)")
    for part in pattern.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            # MECHANISM: recurse into the bold span — the study nests
            # italics inside bold (e.g. **... in *Wired*, 1997**), and a
            # flat pass would print the inner asterisks as literals.
            for t, _b, i, c in parse_inline(part[2:-2]):
                runs.append((t, True, i, c))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            runs.append((part[1:-1], False, True, False))
        elif part.startswith("`") and part.endswith("`"):
            runs.append((part[1:-1], False, False, True))
        else:
            runs.append((part, False, False, False))
    return runs


def parse_blocks(md_text: str):
    """Split the MD into typed blocks after the head.

    Returns list of dicts: kind in {heading, para, item, note, rule}.
    The head (everything before '## I.') is rendered by hand and skipped
    here. Lines that are exactly '---' become 'rule' markers and are
    otherwise discarded (the PDF draws its own rules sparingly)."""
    lines = md_text.splitlines()
    # Find the first section heading; the head precedes it.
    start = next(
        i for i, ln in enumerate(lines) if ln.startswith("## I. ")
    )
    body_lines = lines[start:]

    raw_blocks, current = [], []
    for ln in body_lines:
        if ln.strip() == "":
            if current:
                raw_blocks.append(current)
                current = []
        else:
            current.append(ln)
    if current:
        raw_blocks.append(current)

    blocks = []
    for raw in raw_blocks:
        first = raw[0].strip()
        if first == "---":
            continue
        if first.startswith("## "):
            blocks.append({"kind": "heading", "text": first[3:].strip()})
            continue
        if re.match(r"^[¹²³⁴⁵]\s", first):
            # Per-section endnote: kept in place, at its section's foot.
            blocks.append(
                {"kind": "note", "text": " ".join(x.strip() for x in raw)}
            )
            continue
        # List handling: a block may hold several items; wrapped lines
        # continue the item they follow.
        items, cur = [], None
        for ln in raw:
            s = ln.strip()
            m = re.match(r"^(-\s+|\d+\.\s+)(.*)$", s)
            if m:
                if cur is not None:
                    items.append(cur)
                cur = (m.group(1).strip(), m.group(2))
            elif cur is not None:
                cur = (cur[0], cur[1] + " " + s)
            else:
                cur = ("", s)
        if cur is not None:
            items.append(cur)
        if len(items) == 1 and items[0][0] == "":
            blocks.append({"kind": "para", "text": items[0][1]})
        else:
            for marker, text in items:
                blocks.append(
                    {"kind": "item", "marker": marker, "text": text}
                )
    return blocks


# ---------------------------------------------------------------------------
# The PDF builder
# ---------------------------------------------------------------------------

class GreatWallPDF(FPDF):
    """MECHANISM: an FPDF subclass whose only override is the footer.
    DOCTRINE: the footer is house law (Teacher's Edition format item 7)
    and must stand on EVERY page, page 1 included, with N of M resolved
    by the two-pass build in main()."""

    total_pages = 0  # seated by pass 1; read by every footer in pass 2

    def footer(self):
        self.set_y(-14)
        self.set_font("serif", "", 7.5)
        self.set_text_color(90, 90, 90)
        self.cell(
            0,
            6,
            f"— {self.page_no()} of {self.total_pages} — {FOOTER_TEXT}",
            align="C",
        )


class Renderer:
    """MECHANISM: holds the pen state (fonts, sizes, leading) and turns
    parsed blocks into pages. write() is used for body text so styled
    runs can switch fonts mid-paragraph; multi_cell (with the XPos/YPos
    fix) is used for centred and single-style lines."""

    BODY_SIZE = 10.5
    BODY_LEAD = 5.7

    def __init__(self, pdf: GreatWallPDF):
        self.pdf = pdf

    # -- low-level run writer -------------------------------------------
    def write_runs(self, runs, size=None, lead=None, base_bold=False,
                   base_italic=False):
        pdf = self.pdf
        size = size or self.BODY_SIZE
        lead = lead or self.BODY_LEAD
        for text, bold, italic, code in runs:
            if code:
                pdf.set_font("mono", "", size - 0.5)
            else:
                style = ""
                if bold or base_bold:
                    style += "B"
                if italic or base_italic:
                    style += "I"
                pdf.set_font("serif", style, size)
            pdf.write(lead, visual_order(text))

    def para(self, text, size=None, lead=None, space_after=2.6,
             align_left_indent=0.0):
        pdf = self.pdf
        if align_left_indent:
            pdf.set_x(pdf.l_margin + align_left_indent)
        self.write_runs(parse_inline(text), size=size, lead=lead)
        pdf.ln((lead or self.BODY_LEAD) + space_after)

    def line(self, text, style="", size=10.5, lead=6.0, align="L",
             space_after=2.0):
        """Single-style centred/left line via multi_cell — with the
        house XPos/YPos fix so the pen returns to the left margin."""
        pdf = self.pdf
        pdf.set_font("serif", style, size)
        pdf.multi_cell(0, lead, visual_order(text), align=align,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(space_after)

    def rule(self, width=170.0, space_before=1.0, space_after=3.0):
        pdf = self.pdf
        pdf.ln(space_before)
        x = (pdf.w - width) / 2
        y = pdf.get_y()
        pdf.set_draw_color(120, 120, 120)
        pdf.line(x, y, x + width, y)
        pdf.ln(space_after)

    # -- title block ------------------------------------------------------
    def title_block(self):
        pdf = self.pdf
        # Logo — MECHANISM: centred, 34 mm wide, at the head of page 1.
        logo_w = 34.0
        pdf.image(str(LOGO_PNG), x=(pdf.w - logo_w) / 2, w=logo_w)
        pdf.ln(4)
        # Document title and audit line, exactly as the MD's head.
        self.line("THE GREAT WALL OF CHINA — DEEP DIVE", style="B",
                  size=17, lead=8, align="C", space_after=1)
        self.line("A MAGVS Audit and Teacher's Revision", style="I",
                  size=12.5, lead=6.5, align="C", space_after=2)
        self.rule(width=120.0)
        self.line("THE GREAT WALL OF CHINA", style="B", size=13,
                  lead=7, align="C", space_after=1)
        # Subtitle — italic lead word, roman remainder, as printed.
        pdf.set_font("serif", "I", 11)
        pdf.write(6, "Subtitle: ")
        pdf.set_font("serif", "", 11)
        pdf.write(
            6,
            "A Scientific Illuminist treatment of the longest linked "
            "work of human hands — its name, its measure, its wars, "
            "its legends, and its weights",
        )
        pdf.ln(9)
        self.line(
            "Authorship attributed exclusively to Johnathan 'Qasparr' "
            "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
            size=10, lead=5.5, align="C", space_after=1)
        # The Thelemic date face, byte for byte as the MD prints it.
        self.line(
            "Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in "
            "13° 01' Sagittarius (253° 01' ecliptical), dies Martis, "
            "Moon 10 / Day 12 of 28, Anno V:xii e.n.",
            size=10, lead=5.5, align="C", space_after=2)
        self.line("Classification: Enterprise • Educational • Research "
                  "& Development", size=10.5, lead=5.5, align="C",
                  space_after=0.5)
        self.line("Method of Science, Aim of Religion", style="I",
                  size=10.5, lead=5.5, align="C", space_after=2)
        self.para(
            "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
            "ARR, All Rights Reserved, Without Prejudice. Right of claim "
            "hereby reserved and coined under the authority of the "
            "Living Man.", size=10, lead=5.5, space_after=1)
        # The two SP-ARR-001 v1.2 lines, byte for byte.
        self.line("All Rights Reserved without Prejudice.", style="B",
                  size=10.5, lead=5.5, align="C", space_after=0.5)
        self.line("Under the Authority of the Living Man, standing in "
                  "his Reservation.", style="B", size=10.5, lead=5.5,
                  align="C", space_after=1)
        self.rule()

    # -- body -------------------------------------------------------------
    def heading(self, text):
        pdf = self.pdf
        # Keep a heading with at least two lines of its body.
        if pdf.get_y() > pdf.h - pdf.b_margin - 30:
            pdf.add_page()
        pdf.ln(3.5)
        self.write_runs(parse_inline(text), size=13, lead=7,
                        base_bold=True)
        pdf.ln(9.5)

    def note(self, text):
        """Per-section endnote: small face, indented, under a short rule.
        DOCTRINE: the note keeps the MD's own number and wording entire."""
        pdf = self.pdf
        if pdf.get_y() > pdf.h - pdf.b_margin - 24:
            pdf.add_page()
        y = pdf.get_y() + 1
        pdf.set_draw_color(120, 120, 120)
        pdf.line(pdf.l_margin, y, pdf.l_margin + 28, y)
        pdf.ln(3)
        pdf.set_x(pdf.l_margin + 4)
        self.write_runs(parse_inline(text), size=8.5, lead=4.6)
        pdf.ln(7)

    def item(self, marker, text):
        pdf = self.pdf
        indent = 7.0
        pdf.set_x(pdf.l_margin + 2)
        pdf.set_font("serif", "B" if marker.endswith(".") else "",
                     self.BODY_SIZE)
        pdf.write(self.BODY_LEAD, (marker + " ") if marker else "• ")
        self.write_runs(parse_inline(text))
        pdf.ln(self.BODY_LEAD + 1.6)
        _ = indent  # hanging indent is approximated by the marker run

    def plate(self):
        """PLATE I at §XIII — MECHANISM: the portrait sketch is seated
        118 mm wide (147.5 mm tall) centred; if it cannot fit whole on
        the current page it takes a fresh page, so the plate is never
        split. DOCTRINE: captioned DESCRIBED, as the task orders."""
        pdf = self.pdf
        img_w, img_h = 118.0, 118.0 * 1760 / 1408
        need = img_h + 16
        if pdf.get_y() + need > pdf.h - pdf.b_margin:
            pdf.add_page()
        pdf.image(str(PLATE_PNG), x=(pdf.w - img_w) / 2, w=img_w)
        pdf.ln(3)
        pdf.set_font("serif", "I", 9)
        pdf.multi_cell(0, 4.8, PLATE_CAPTION, align="C",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(4)


def build(total_pages: int) -> GreatWallPDF:
    """One full pass over the study. MECHANISM: fonts are registered
    with a fallback chain (DejaVu Sans for Hebrew/≈, Noto Sans CJK for
    the Chinese graphs) so any glyph the serif lacks is drawn by a face
    that carries it."""
    pdf = GreatWallPDF(orientation="P", unit="mm", format="A4")
    pdf.total_pages = total_pages
    pdf.set_margins(20, 18, 20)
    pdf.set_auto_page_break(True, margin=18)
    pdf.set_title("The Great Wall of China — Deep Dive: "
                  "A MAGVS Audit and Teacher's Revision")
    pdf.set_author("Johnathan 'Qasparr' Monroe")

    pdf.add_font("serif", "", NOTO_SERIF)
    pdf.add_font("serif", "B", NOTO_SERIF_B)
    pdf.add_font("serif", "I", NOTO_SERIF_I)
    pdf.add_font("serif", "BI", NOTO_SERIF_BI)
    pdf.add_font("mono", "", "/usr/share/fonts/truetype/dejavu/"
                             "DejaVuSansMono.ttf")
    pdf.add_font("dejavusans", "", DEJAVU_SANS)
    # MECHANISM: fpdf2 only falls back to a fallback face whose STYLE
    # matches the run being drawn — a regular-only registration leaves
    # bold headings (e.g. §II's, which carries 萬里長城) with no fallback
    # and the glyphs are dropped. Every style is therefore registered;
    # the CJK face has one weight, seated under all four styles.
    pdf.add_font("dejavusans", "B",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    pdf.add_font("dejavusans", "I", DEJAVU_SANS)
    pdf.add_font("dejavusans", "BI",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    for style in ("", "B", "I", "BI"):
        pdf.add_font("cjk", style, str(CJK_TTF))
    pdf.set_fallback_fonts(["dejavusans", "cjk"])

    r = Renderer(pdf)
    pdf.add_page()
    r.title_block()

    blocks = parse_blocks(SOURCE_MD.read_text(encoding="utf-8"))
    in_plate_section = False
    plate_done = False
    for block in blocks:
        kind = block["kind"]
        if kind == "heading":
            in_plate_section = block["text"].startswith("XIII.")
            r.heading(block["text"])
            if in_plate_section and not plate_done:
                r.plate()
                plate_done = True
        elif kind == "para":
            r.para(block["text"])
        elif kind == "item":
            r.item(block["marker"], block["text"])
        elif kind == "note":
            r.note(block["text"])
    return pdf


def main() -> int:
    ensure_cjk_ttf()
    ensure_plate_png()
    # Pass 1 — learn M. Pass 2 — print "— N of M —" resolved on all pages.
    first = build(total_pages=0)
    total = first.page_no()
    second = build(total_pages=total)
    OUTPUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    second.output(str(OUTPUT_PDF))
    print(f"Built {OUTPUT_PDF} — {total} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# ============================================================================
# 93 — Live, Love, and let Love, Live.
# Closing motto of the house, seated at the foot of every script.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice.
# ============================================================================
