#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# BUILD_PDF.PY — THE AFRICA CLAIM VS THE RECORD MAGVS, Teacher's
# Edition renderer (skeleton seated 2026-12-14; coordinator finalizes
# THE-AFRICA-CLAIM-VS-RECORD-MAGVS.md, this builder renders it whole).
# Modelled on mirror-phonetics/build_magvs_pdf.py and the psychic-
# healing builder of the same day. Rendering only; no number altered.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: markdown -> fpdf2. Logo heads the title block;
Flagpole + SP-ARR-001 v1.2 invocation injected front AND back if
the source lacks them (byte-exact, two lines, two periods);
Roman sections are the source's ## headings, rendered in order;
tables as ruled rows; plates/*.png embedded where referenced,
else appended. Every multi_cell passes new_x=LMARGIN/new_y=NEXT
(fpdf2 pen gotcha, AGENTS.md 2026-10-04). Footers resolve N of M
via the {nb} alias. Missing source => skeleton issue printed with
the NOT-SEATED seat stated, never a crash, never silent.
DOCTRINE: Teacher's Edition entire — logo, title block, Flagpole
front/back, ARR/WP footer, colophon, closing 93."""

import re
import sys
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = Path(__file__).resolve().parent
SRC = HERE / "THE-AFRICA-CLAIM-VS-RECORD-MAGVS.md"
OUT = Path.home() / "workspace/your_files/THE-AFRICA-CLAIM-VS-RECORD-MAGVS.pdf"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
PLATES = HERE / "plates"
F = "/usr/share/fonts/truetype/noto/"
SERIF, SERIF_B, SERIF_I = F+"NotoSerif-Regular.ttf", F+"NotoSerif-Bold.ttf", F+"NotoSerif-Italic.ttf"

# MECHANISM: SP-ARR-001 v1.2 canonical invocation, byte-for-byte.
# DOCTRINE: two lines, two periods; EE-ARR-FR 1.2 binds by default.
SP_LINES = ["All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in his Reservation."]
EE_LINE = "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause"
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")
TITLE = "THE AFRICA CLAIM VS THE RECORD"
SUBTITLE = ("A Scientific Illuminist treatment of the Africa leg entire — "
            "eight sources, 284 claims, claim weighed against record")
DATE_LINE = ("XIV day of December, Dies Lunae, Sol in Sagittarius, "
             "Anno V:xii e.n. (2026 e.v.)")


class Magvs(FPDF):
    """MECHANISM: resolving footer on every page via {nb}.
    DOCTRINE: Teacher's Edition §7 footer, verbatim."""
    def footer(self):
        self.set_y(-15)
        self.set_font("serif", "", 8)
        self.cell(0, 10,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


def clean(text: str) -> str:
    """MECHANISM: strip markdown dress, keep words; glyphs Noto
    Serif lacks (Tifinagh/Arabic/Ethiopic/arrows) print as their
    transliteration kin in body text — true glyphs live on the
    plates, drawn in their own fonts. DOCTRINE: never tofu."""
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", text)
    for glyph, kin in {"↔": "<->", "→": "->", "←": "<-", "≥": ">=",
                       "≈": "~", "≠": "!=", "⟨": "<", "⟩": ">",
                       "−": "-", "∥": "||", "⟷": "<->",
                       "ⴰⵎⴰⵣⵉⵖ": "Amazigh [Tifinagh, Plate II/IV]",
                       "هرقل": "Hiraql [Arabic, Plate II/IV]",
                       "ሀኖክ": "Henok [Ge'ez, Plate II/IV]"}.items():
        text = text.replace(glyph, kin)
    # MECHANISM: any remaining non-Latin script runs are marked,
    # not dropped silently and never rendered as tofu boxes.
    text = re.sub(r"[ⵜ-⵿؀-ۿሀ-፿]+", "[native script — see plates]", text)
    return text.strip()


def para(pdf, text, size=10.5, style="", align="J", lh=5.4, x=None, w=0):
    """MECHANISM: the one paragraph road — pen always reset to the
    left margin, so chained calls can never die on zero width."""
    pdf.set_font("serif", style, size)
    if x is not None:
        pdf.set_x(x)
    pdf.multi_cell(w, lh, clean(text), align=align,
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.2)


def title_block(pdf):
    """DOCTRINE: logo, title, subtitle, authorship, Thelemic date,
    Classification, Flagpole, SP-ARR-001, EE-ARR-FR — in order."""
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 42) / 2, w=42)
        pdf.ln(4)
    para(pdf, TITLE, 20, "B", "C", 9)
    para(pdf, SUBTITLE, 11, "I", "C", 6)
    para(pdf, "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
              "(Greek, -ARR, All Rights Reserved, Without Prejudice)", 10.5, "", "C")
    para(pdf, DATE_LINE, 10.5, "", "C")
    para(pdf, "Classification: Enterprise • Educational • Research & Development", 10.5, "", "C")
    para(pdf, "Method of Science, Aim of Religion", 10.5, "I", "C")
    para(pdf, FLAGPOLE, 10.5, "", "C")
    for line in SP_LINES:  # byte-exact, centred, unaltered
        pdf.set_font("serif", "", 10.5)
        pdf.multi_cell(0, 5.4, line, align="C",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    para(pdf, EE_LINE, 10.5, "", "C")


def closing_block(pdf):
    """DOCTRINE: Flagpole closes as it opened; colophon; 93."""
    pdf.ln(4)
    para(pdf, "COLOPHON", 13, "B", "L", 6.5)
    para(pdf, "Generated by build_pdf.py from the markdown of record; "
              "plates house-drawn by build_plates.py (SVG of record, PNG twins). "
              "Exclusive authorship as above. Method of Science. Aim of Religion.")
    para(pdf, FLAGPOLE, 10.5, "", "C")
    for line in SP_LINES:
        pdf.set_font("serif", "", 10.5)
        pdf.multi_cell(0, 5.4, line, align="C",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    para(pdf, EE_LINE, 10.5, "", "C")
    para(pdf, "93 — Live, Love, and let Love, Live.", 11, "B", "C")


def render_table(pdf, rows):
    """MECHANISM: ruled text rows, height from the tallest cell,
    page-break before a row that would overrun the footer."""
    if not rows:
        return
    ncol = max(len(r) for r in rows)
    width = 170 / ncol
    for r in rows:
        r = r + [""] * (ncol - len(r))
        pdf.set_font("serif", "B" if r is rows[0] else "", 7.2)
        heights = [max(1, len(pdf.multi_cell(width - 2, 3.4, c, dry_run=True,
                                             output="LINES"))) for c in r]
        h = max(heights) * 3.4 + 1.2
        if pdf.get_y() + h > 277:
            pdf.add_page()
        x0, y0 = 20, pdf.get_y()
        for j, c in enumerate(r):
            pdf.set_xy(x0 + j * width, y0)
            pdf.multi_cell(width - 1, 3.4, c, new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.set_xy(x0, y0 + h)
        pdf.set_draw_color(190, 190, 190)
        pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(2)


def embed_plate(pdf, img: Path):
    if img.exists():
        if pdf.get_y() > 150:
            pdf.add_page()
        pdf.image(str(img), x=25, w=160)
        pdf.ln(3)


def main() -> int:
    pdf = Magvs(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=20)
    pdf.set_margins(20, 18, 20)
    for style, path in [("", SERIF), ("B", SERIF_B), ("I", SERIF_I)]:
        pdf.add_font("serif", style, path)
    pdf.set_title(TITLE + " — Teacher's Edition")
    pdf.set_author("Johnathan 'Qasparr' Monroe")
    pdf.add_page()
    title_block(pdf)

    if not SRC.exists():
        # MECHANISM: skeleton issue — seat stated with its lift.
        # DOCTRINE: a gate without proof is a CLAIM; this prints both.
        para(pdf, "I. THE SEAT, NOT-SEATED", 13, "B", "L", 6.5)
        para(pdf, f"Source {SRC.name} not yet seated beside this builder; "
                  "coordinator finalizes content. Lift: seat the markdown "
                  "of record and re-run — title block, plates, Flagpole "
                  "front/back and footers already resolve.")
        for png in sorted(PLATES.glob("*.png")):
            embed_plate(pdf, png)
        closing_block(pdf)
        OUT.parent.mkdir(parents=True, exist_ok=True)
        pdf.output(str(OUT))
        print(f"SKELETON wrote {OUT} pages={pdf.page_no()} (source NOT-SEATED)")
        return 0

    lines = SRC.read_text(encoding="utf-8").splitlines()
    # MECHANISM: if the source carries its own title block, skip its
    # duplicate head lines; builder's block above is canonical.
    body_started = False
    referenced_plates = set()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip(); i += 1
        if line.startswith("<!--") or line.startswith("![Doctrine logo"):
            continue
        m_img = re.match(r"!\[([^\]]*)\]\((plates/[^)]+)\)", line)
        if m_img:
            referenced_plates.add(Path(m_img.group(2)).name)
            embed_plate(pdf, HERE / m_img.group(2))
            body_started = True
            continue
        if not body_started and (line.startswith("# ")
                or line.startswith(("Authorship attributed", "Classification:",
                                    "Flagpole of Claim", "All Rights Reserved without",
                                    "Under the Authority", "EE-ARR-FR"))
                or "day of December" in line or "Scientific Illuminist" in line):
            continue
        if not line.strip():
            pdf.ln(2.2); continue
        if line.strip() == "---":
            pdf.ln(1); pdf.set_draw_color(120, 120, 120)
            pdf.line(20, pdf.get_y(), 190, pdf.get_y()); pdf.ln(3); continue
        if line.startswith("|"):
            rows = []
            while line.startswith("|"):
                cells = [clean(c) for c in line.strip().strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                if i >= len(lines): break
                line = lines[i].rstrip(); i += 1
            i -= 1
            render_table(pdf, rows); body_started = True; continue
        if line.startswith("# "):
            para(pdf, line[2:], 18, "B", "C", 8); body_started = True; continue
        if line.startswith("## "):  # Roman sections, in source order
            pdf.ln(3); para(pdf, line[3:], 13, "B", "L", 6.5)
            body_started = True; continue
        if line.startswith("### "):
            para(pdf, line[4:], 11.5, "B", "L", 6); body_started = True; continue
        if line.startswith("> "):
            para(pdf, line[2:], 10, "I", "L", 5.2, x=28, w=154)
            body_started = True; continue
        block = [line]
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|---)", lines[i]):
            block.append(lines[i].rstrip()); i += 1
        para(pdf, " ".join(block)); body_started = True

    # MECHANISM: plates the source never referenced still ship.
    for png in sorted(PLATES.glob("*.png")):
        if png.name not in referenced_plates:
            embed_plate(pdf, png)
    closing_block(pdf)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(f"wrote {OUT} pages={pdf.page_no()}")
    return 0


# Method of Science. Aim of Religion.
if __name__ == "__main__":
    sys.exit(main())
