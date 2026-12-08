#!/usr/bin/env python3
# =============================================================================
# "Numbers end arguments." — the desk's standing maxim
#
# Thelemic date: VIII day of December, Dies Martis, Anno V:xii e.n.
#
# 93.
#
# build_issue2_pdf.py — SECOND-ISSUE builder for the Hadith Collections
# Audit MAGVS PDF (Arabic Scriptures Audit Program).
#
# DOCTRINE: the first issue (21 pp) was struck while sibling instrument B
# (PONTIFEX-AND-ABC.md) was still running, so its s.IV stood NOT-SEATED
# with an empty-seat Plate III. B has landed. This builder re-issues the
# PDF with s.IV seated entire from SECTION-IV-SEATED.md (itself seated
# from B's instrument), Plate III re-struck to seat the verdict alongside
# its first strike, and a colophon that records the second issue and the
# first issue's NOT-SEATED state — marked, never vanished. The first
# issue is preserved entire as THE-HADITH-COLLECTIONS-AUDIT-MAGVS-ISSUE-1.pdf
# before any overwrite (this script refuses to run if that preservation
# is absent).
#
# MECHANISM (surgical re-issue, not a rebuild):
#   1. Plate III is re-struck with PIL: the first-strike plate file is
#      preserved as plate-iii-abc-seat-first-strike.png, then the verdict
#      block is drawn into the plate's empty lower field.
#   2. Three fragment PDFs are rendered with fpdf2 in the house style
#      (Lex Stellarrvm Familia Serif; A4; 14 mm margins): the seated
#      s.IV (from SECTION-IV-SEATED.md), the plates section s.V (Plate I
#      + II on one page, re-struck Plate III on the next, its caption
#      updated), and s.VI + colophon (from
#      SECTION-VI-COLOPHON-ISSUE2.md).
#   3. pypdf assembles: issue-1 pages 1-17 (title, MAGVS audit, TABVLA,
#      VESTIGATOR — byte-identical pages, as built) + s.IV fragments +
#      plates fragments + s.VI/colophon fragment.
#   4. Footers are re-stamped on EVERY page by an fpdf2 overlay merged
#      with pypdf: a white band covers the first issue's footer line and
#      the resolving footer ("— N of M — | All Rights Reserved, Without
#      Prejudice | Flagpole of Claim and Coinage reserved") is stamped
#      with the NEW total. Page 1's overlay additionally corrects the
#      content-test Processes line (sibling B "NOT-SEATED in this issue"
#      -> "seated entire in this second issue, s.IV"), the one
#      first-issue statement the seating falsifies on the title page;
#      the correction's coordinates are those measured from the first
#      issue itself (text origin x=53.9 pt, 10.5 pt face).
#   fpdf2 multi_cell calls pass new_x=XPos.LMARGIN, new_y=YPos.NEXT
#   throughout (the standing pen gotcha).
#
# NEEDS: pypdf, fpdf2, Pillow (this strike ran under /tmp/pdfvenv).
# Usage: python3 build_issue2_pdf.py
#
# By Johnathan 'Qasparr' Monroe. All Rights Reserved, Without Prejudice.
# Live, Love, and let Love, Live. — 93.
# =============================================================================

import io
import re
import sys
from pathlib import Path

from fpdf import FPDF, XPos, YPos
from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader, PdfWriter

BASE = Path(__file__).resolve().parent
ISSUE1 = BASE / "THE-HADITH-COLLECTIONS-AUDIT-MAGVS-ISSUE-1.pdf"
OUT = BASE / "THE-HADITH-COLLECTIONS-AUDIT-MAGVS.pdf"
PLATES = BASE / "plates"
FONTDIR = Path("/home/hatch/workspace/pontifex/fonts/lex-stellarrvm")
DJ = "/usr/share/fonts/truetype/dejavu"

LEX = {
    ("lex", ""): FONTDIR / "LexStellarrvm-Serif.ttf",
    ("lex", "B"): FONTDIR / "LexStellarrvm-SerifBold.ttf",
    ("lex", "I"): FONTDIR / "LexStellarrvm-Oblique.ttf",
}
FALLBACKS = [f"{DJ}/DejaVuSans.ttf", f"{DJ}/DejaVuSans-Bold.ttf"]

RICH_RE = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*)")
NUM_RE = re.compile(r"^(\d+)[.)]\s+")
FOOTER = ("— {p} of {t} — | All Rights Reserved, Without Prejudice "
          "| Flagpole of Claim and Coinage reserved")


def new_pdf():
    """MECHANISM: one house-style document shell for every fragment."""
    pdf = FPDF(format="A4", unit="mm")
    pdf.set_auto_page_break(True, margin=18)
    pdf.set_margins(14, 16, 14)
    for (fam, style), path in LEX.items():
        pdf.add_font(fam, style, str(path))
    for i, fb in enumerate(FALLBACKS):
        pdf.add_font(f"fb{i}", "", fb)
    pdf.set_fallback_fonts([f"fb{i}" for i in range(len(FALLBACKS))])
    pdf.set_text_shaping(True)
    return pdf


def write_rich(pdf, text, size=10, lh=5.5):
    """MECHANISM: **bold** / *italic* honored via alternating write()
    calls (the barnabas builder's pattern). DOCTRINE: markers are
    consumed, never printed."""
    pdf.set_font("lex", "", size)
    for chunk in RICH_RE.split(text):
        if not chunk:
            continue
        if chunk.startswith("**") and chunk.endswith("**") and len(chunk) > 4:
            pdf.set_font("lex", "B", size)
            pdf.write(lh, chunk[2:-2])
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            pdf.set_font("lex", "I", size)
            pdf.write(lh, chunk[1:-1])
        else:
            pdf.set_font("lex", "", size)
            pdf.write(lh, chunk)
    pdf.ln(7)


def render_table(pdf, rows):
    """MECHANISM: pdf.table(), last column double width (verdict/notes
    seat), as in the house builder."""
    if not rows:
        return
    # MECHANISM: pdf.table() prints cell text literally, so inline
    # markdown markers are stripped here (rich text lives in body flow).
    rows = [[c.replace("**", "").replace("*", "") for c in r] for r in rows]
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    usable = 182.0
    unit = usable / (ncols + 1)
    widths = [unit] * (ncols - 1) + [unit * 2]
    pdf.set_font("lex", "", 8)
    with pdf.table(col_widths=widths, line_height=5) as table:
        hr = table.row()
        for h in rows[0]:
            hr.cell(h)
        for r in rows[1:]:
            row = table.row()
            for c in r:
                row.cell(c)
    pdf.ln(4)


def render_md(pdf, md_path):
    """MECHANISM: the house markdown subset (## / ### headings, tables,
    bullets, numbered items, paragraphs) rendered block by block. The
    markdown is the source of truth; this invents nothing."""
    lines = Path(md_path).read_text(encoding="utf-8").splitlines()
    para, items, table = [], [], []
    in_table = False

    def flush_para():
        if para:
            write_rich(pdf, " ".join(para))
            para.clear()

    def flush_items():
        for marker, text in items:
            pdf.set_font("lex", "", 10)
            pdf.set_x(pdf.l_margin + 6)
            pdf.write(5.5, marker + " ")
            write_rich(pdf, text, size=10)
        items.clear()

    def flush_table():
        if table:
            render_table(pdf, table)
            table.clear()

    for raw in lines:
        stripped = raw.strip()
        if not stripped:
            flush_para()
            flush_items()
            continue
        if stripped.startswith("|"):
            flush_para()
            flush_items()
            in_table = True
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                table.append(cells)
            continue
        if in_table:
            flush_table()
            in_table = False
        if stripped.startswith("## "):
            flush_para(); flush_items()
            if pdf.get_y() > 240:
                pdf.add_page()
            pdf.set_font("lex", "B", 13)
            pdf.multi_cell(0, 7, stripped[3:], new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT)
            pdf.ln(1)
        elif stripped.startswith("### "):
            flush_para(); flush_items()
            if pdf.get_y() > 248:
                pdf.add_page()
            pdf.set_font("lex", "B", 11)
            pdf.multi_cell(0, 6.5, stripped[4:], new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT)
            pdf.ln(1)
        elif stripped == "---":
            flush_para(); flush_items()
            pdf.ln(2)
            pdf.line(14, pdf.get_y(), 196, pdf.get_y())
            pdf.ln(4)
        elif stripped.startswith("- "):
            flush_para()
            items.append(("•", stripped[2:]))
        elif NUM_RE.match(stripped):
            flush_para()
            m = NUM_RE.match(stripped)
            items.append((m.group(1) + ".", stripped[m.end():]))
        else:
            flush_items()
            para.append(stripped)
    flush_para()
    flush_items()
    flush_table()
    return pdf


def restrike_plate_iii():
    """MECHANISM: draw the seated-verdict block into Plate III's empty
    lower field. DOCTRINE: the first strike stands untouched above it
    and is preserved entire as its own file before the re-strike."""
    src = PLATES / "plate-iii-abc-seat.png"
    keep = PLATES / "plate-iii-abc-seat-first-strike.png"
    if not keep.exists():
        keep.write_bytes(src.read_bytes())
    im = Image.open(keep).convert("RGB")  # re-strike FROM the first strike
    d = ImageDraw.Draw(im)
    gold = (255, 215, 0)
    white = (232, 232, 232)
    green = (80, 220, 140)
    fb = f"{DJ}/DejaVuSerif-Bold.ttf"
    fr = f"{DJ}/DejaVuSerif.ttf"
    lines = [
        (fb, 33, gold, "SECOND ISSUE — THE VERDICT IS NOW SEATED AT THIS COORDINATE (s.IV)"),
        (fb, 40, white, "VERDICT: UNBUILT as a hidden ABC tune — at the seat processed"),
        (fr, 28, white, "Sahih al-Bukhari entire · English translation layer · script coordinate printed at s.IV"),
        (fr, 28, white, "Test 3' ENGLISH FREQUENCY (TVD 0.0891 < 0.10) · Test 1' NO KEY · Test 2' no musical phrase"),
        (fr, 25, green, "First strike preserved, marked, never vanished: at first issue this seat stood NOT-SEATED;"),
        (fr, 25, green, "the HADITH anchor's 519 first strike (ha seated 5) stands corrected to 522 (ha = 8) — V-6, s.IV."),
    ]
    y = 712
    for font_path, size, color, text in lines:
        f = ImageFont.truetype(font_path, size)
        w = d.textlength(text, font=f)
        d.text(((1800 - w) / 2, y), text, font=f, fill=color)
        y += size + 14
    im.save(src)
    print(f"plate III re-struck: {src}")


def build_plates_fragment():
    """MECHANISM: s.V as built in the first issue — Plate I and Plate II
    on one page, Plate III on the next — with Plate III's caption and a
    short note updated for the seating."""
    pdf = new_pdf()
    pdf.add_page()
    pdf.set_font("lex", "B", 13)
    pdf.multi_cell(0, 7, "V. THE PLATES", new_x=XPos.LMARGIN,
                   new_y=YPos.NEXT)
    pdf.ln(4)
    pdf.image(str(PLATES / "plate-i-ten-collections-census.png"),
              x=20, w=170)
    pdf.ln(3)
    pdf.set_font("lex", "I", 9)
    pdf.multi_cell(0, 5.5, "Plate I — The Ten Collections census plate.",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.ln(4)
    pdf.image(str(PLATES / "plate-ii-isnad-chain.png"), x=20, w=170)
    pdf.ln(3)
    pdf.set_font("lex", "I", 9)
    pdf.multi_cell(0, 5.5, "Plate II — The Isnad Chain plate.",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.add_page()
    pdf.image(str(PLATES / "plate-iii-abc-seat.png"), x=14, w=182)
    pdf.ln(3)
    pdf.set_font("lex", "I", 9)
    pdf.multi_cell(0, 5.5,
                   "Plate III — The ABC Seat plate (verdict seated at "
                   "s.IV in this second issue: UNBUILT as a hidden ABC "
                   "tune at the seat processed).",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.ln(3)
    write_rich(pdf, "Plate III as re-struck for the second issue: the "
                    "verdict is seated on the plate itself, below its "
                    "first strike, which stands marked and never "
                    "vanished — at first issue the seat stood empty and "
                    "NOT-SEATED, and the plate's HADITH anchor carried "
                    "its 519 first strike, corrected to 522 at "
                    "VESTIGATOR V-6. The first-strike plate is preserved "
                    "entire at plates/plate-iii-abc-seat-first-strike.png.",
               size=9)
    return pdf


def overlay_pdf(total, page_no):
    """MECHANISM: one A4 overlay page — white band over the old footer
    line, the resolving footer stamped with the new total; page 1 also
    carries the content-test Processes correction at the coordinates
    measured from the first issue (x=53.9 pt, baselines 264.4..218.5 pt,
    10.5 pt face). Returned as a pypdf page."""
    pdf = FPDF(format="A4", unit="pt")
    pdf.set_auto_page_break(False)
    pdf.set_margins(0, 0, 0)
    for (fam, style), path in LEX.items():
        pdf.add_font(fam, style, str(path))
    for i, fb in enumerate(FALLBACKS):
        pdf.add_font(f"fb{i}", "", fb)
    pdf.set_fallback_fonts([f"fb{i}" for i in range(len(FALLBACKS))])
    pdf.set_text_shaping(True)
    pdf.add_page()
    pdf.set_fill_color(255, 255, 255)
    # footer band: covers y 18..38 pt (bottom-origin) of the old line
    pdf.rect(0, 841.89 - 38, 595.28, 20, style="F")
    pdf.set_font("lex", "", 8)
    pdf.set_xy(22, 841.89 - 31)
    pdf.cell(551, 10, FOOTER.format(p=page_no, t=total), align="C")
    if page_no == 1:
        # Processes paragraph: cover y 208..272 pt (bottom-origin)
        pdf.rect(50, 841.89 - 272, 495, 64, style="F")
        pdf.set_font("lex", "", 10.5)
        pdf.set_xy(53.9, 841.89 - 272)
        pdf.multi_cell(487, 15.3,
                       "Processes: census under named counting conventions "
                       "(TABVLA); independent arithmetic recomputation and "
                       "cross-source proofing (VESTIGATOR); claim-by-claim "
                       "weighing (MAGVS audit, sibling A); abjad weighing "
                       "and ABC Notation verdict (Pontifex, sibling B — "
                       "seated entire in this second issue, s.IV).",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="J")
    buf = io.BytesIO(pdf.output())
    return PdfReader(buf).pages[0]


def main():
    # DOCTRINE: fail closed — the first issue must stand preserved
    # before this builder touches anything.
    if not ISSUE1.exists():
        raise SystemExit(f"issue-1 preservation missing: {ISSUE1}")
    src = PdfReader(str(ISSUE1))
    if len(src.pages) != 21:
        raise SystemExit(f"issue 1 expected 21 pages, found {len(src.pages)}")

    restrike_plate_iii()

    iv = new_pdf(); iv.add_page()
    render_md(iv, BASE / "SECTION-IV-SEATED.md")
    plates = build_plates_fragment()
    vi = new_pdf(); vi.add_page()
    render_md(vi, BASE / "SECTION-VI-COLOPHON-ISSUE2.md")

    frags = []
    for frag in (iv, plates, vi):
        frags.append(PdfReader(io.BytesIO(frag.output())))
    n_iv = len(frags[0].pages)
    total = 17 + sum(len(f.pages) for f in frags)

    writer = PdfWriter()
    for i in range(17):                      # issue-1 pp.1-17, as built
        writer.add_page(src.pages[i])
    for frag in frags:                       # s.IV, s.V plates, s.VI
        for p in frag.pages:
            writer.add_page(p)
    # footers re-stamped with the new total, page 1 corrected
    for idx in range(total):
        writer.pages[idx].merge_page(overlay_pdf(total, idx + 1))

    with open(OUT, "wb") as fh:
        writer.write(fh)
    print(f"wrote {OUT}: {total} pages (s.IV fragments: {n_iv} pp.)")


if __name__ == "__main__":
    main()

# Live, Love, and let Love, Live. — 93.
# All Rights Reserved, Without Prejudice.
