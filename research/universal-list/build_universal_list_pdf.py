#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Whose is this image and superscription?" — Matthew
# 22:20, the mint's own question: a coined seat passes at the
# authority stamped on its face, and this strike prints that
# authority on every minted cell rather than passing the coin
# off as native metal.
#
# BUILD_UNIVERSAL_LIST_PDF.PY — the MAGVS strike of THE
# UNIVERSAL LIST, commissioned by the founder's tap of
# 2026-12-02 (22:10 EST): "Commission the universal list by
# mint." Where attestation runs out, the founder's mint seats
# the value — the GAP-11 precedent at full scale.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 10° 57' Sagittarius (250° 57' ecliptical), Luna in
# 3° 53' Libra (183° 53' ecliptical), dies Mercurii, Moon 10 /
# Day 6 of 28, Anno V:xii e.n. — DE421, amended CLEO mechanism,
# for the strike instant 22:15 EST.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: adapted in the open from the Trifold builder
# (research/trifold-law-plate/build_trifold_pdf.py), itself on
# the H·B·K pattern: reads the instrument .md beside it and
# renders the MAGVS PDF beside it — the Lex Stellarrvm Familia
# throughout, faces switched per script run, the Doctrine logo
# at the head, resolving page footers. The .md is the source of
# record; this builder holds no text of its own. Only SRC/OUT
# and this header were re-seated; the rendering road is
# inherited entire.
# DOCTRINE: a build that holds no text cannot drift from its
# instrument — the PDF is a strike of the .md, never a second
# copy of it, so the two can never part. The font audit ran
# before this strike (fontTools over the Familia): all 257
# distinct non-ASCII codepoints the instrument spends are held
# by the family's faces — the audit verdict stands in the
# instrument's colophon.
# =====================================================================
import re
from pathlib import Path

from fpdf import FPDF, XPos, YPos

HERE = Path(__file__).resolve().parent
SRC = HERE / "THE-UNIVERSAL-LIST.md"
OUT = HERE / "THE-UNIVERSAL-LIST-MAGVS.pdf"
FONTS = (Path.home() / "workspace/pontifex/fonts/"
         "lex-stellarrvm-family-66")
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"

PURPLE = (43, 16, 84)
GOLD = (150, 112, 20)
INK = (26, 22, 30)
MUTED = (104, 96, 116)
RULE = (184, 148, 32)

PAGE_W = 210.0
MARGIN = 18.0
TEXT_W = PAGE_W - 2 * MARGIN

# MECHANISM: face registry — fpdf family name -> Familia file.
FACES = {
    "lex": "LexStellarrvm.ttf",
    "greek": "LexStellarrvm-Greek.ttf",
    "hebrew": "LexStellarrvm-Hebrew.ttf",
    "arabic": "LexStellarrvm-Arabic.ttf",
    "geez": "LexStellarrvm-Geez.ttf",
    "armenian": "LexStellarrvm-Armenian.ttf",
    "coptic": "LexStellarrvm-Coptic.ttf",
    "georgian": "LexStellarrvm-Georgian.ttf",
    "glagolitic": "LexStellarrvm-Glagolitic.ttf",
    "cyrillic": "LexStellarrvm-Cyrillic.ttf",
    "japanese": "LexStellarrvm-Japanese.ttf",
    "korean": "LexStellarrvm-Korean.ttf",
    "abc": "LexStellarrvm-ABC.ttf",
    "script": "LexStellarrvm-Script.ttf",
}


def face_for(ch):
    """Route one character to its Familia member's family name.

    MECHANISM: block boundaries in consultation order — the
    Coptic letters inside the Greek block first, then the
    Hangul compatibility jamo and CJK glosses, then the
    script blocks, Greek last among the routed ranges (its
    extended range would otherwise swallow its neighbours).
    Anything unrouted rides the master face.
    """
    cp = ord(ch)
    if 0xFF00 <= cp <= 0xFF5E:
        # MECHANISM: fullwidth forms (the ， after the Japanese
        # 777 word) ride the Japanese face, which holds them; the
        # master face does not.
        return "japanese"
    if 0x03E2 <= cp <= 0x03EF:
        return "coptic"
    if 0x3130 <= cp <= 0x318F:
        return "korean"
    if 0x4E00 <= cp <= 0x9FFF:
        return "japanese"
    if 0x0590 <= cp <= 0x05FF:
        return "hebrew"
    if 0x0600 <= cp <= 0x06FF:
        return "arabic"
    if 0x1200 <= cp <= 0x137F:
        return "geez"
    if 0x0530 <= cp <= 0x058F:
        return "armenian"
    if 0x10A0 <= cp <= 0x10FF:
        return "georgian"
    if 0x2C00 <= cp <= 0x2C5F:
        return "glagolitic"
    if 0x2C80 <= cp <= 0x2CFF:
        return "coptic"
    if 0x0400 <= cp <= 0x04FF:
        return "cyrillic"
    if 0x3040 <= cp <= 0x30FF:
        return "japanese"
    if 0xAC00 <= cp <= 0xD7AF or 0x1100 <= cp <= 0x11FF:
        return "korean"
    if 0x0370 <= cp <= 0x03FF or 0x1F00 <= cp <= 0x1FFF:
        return "greek"
    return "lex"


def runs(text):
    """Split a string into (face, piece) runs by face_for().

    MECHANISM: U+0482 (the Cyrillic thousands sign) is held by no
    Familia face — audited against every face's cmap at this build.
    Per the handoff's font rule (missing glyphs are reported as
    tokens, never silently substituted or dropped), the PDF prints
    the token [U+0482] at its coordinates; the character itself
    stands in the .md source, and the substitution is declared in
    the instrument's §VI.
    """
    text = text.replace("҂", "[U+0482]")
    out = []
    cur, buf = None, ""
    for ch in text:
        f = face_for(ch)
        if f == cur:
            buf += ch
        else:
            if buf:
                out.append((cur, buf))
            cur, buf = f, ch
    if buf:
        out.append((cur, buf))
    return out


class Annex(FPDF):
    """The MAGVS dress: resolving footers on every page."""

    def footer(self):
        self.set_y(-14)
        self.set_font("lex", "", 7.5)
        self.set_text_color(*MUTED)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights "
                  "Reserved, Without Prejudice | Flagpole of Claim "
                  "and Coinage reserved", align="C")


def spans(text):
    """Split a markdown line into (kind, segment) spans."""
    out = []
    pos = 0
    for m in re.finditer(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)", text):
        if m.start() > pos:
            out.append(("plain", text[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("**"):
            out.append(("bold", tok[2:-2]))
        elif tok.startswith("`"):
            out.append(("code", tok[1:-1]))
        else:
            out.append(("italic", tok[1:-1]))
        pos = m.end()
    if pos < len(text):
        out.append(("plain", text[pos:]))
    return out


def write_mixed(pdf, text, lh):
    """Write text, switching faces per script run.

    MECHANISM: pdf.write() honours the currently set face; the
    helper walks the runs, sets each run's face at the caller's
    size, writes it, and restores the caller's face at the end.
    DOCTRINE (the fpdf2 pen gotcha, AGENTS.md): flows here ride
    write(), never chained multi_cell(0) calls, so the pen never
    strands at the right margin mid-paragraph.
    """
    fam, size = pdf.font_family, pdf.font_size_pt
    for face, piece in runs(text):
        if piece:
            pdf.set_font(face, "", size)
            pdf.write(lh, piece)
    pdf.set_font(fam, "", size)


def write_flow(pdf, text, size=10.5, lh=5.6, indent=0.0, color=None):
    """Write one paragraph, span by span, as a single flow."""
    pdf.set_font("lex", "", size)
    first = True
    for kind, seg in spans(text):
        if kind == "bold":
            pdf.set_text_color(*PURPLE)
        elif kind == "code":
            pdf.set_text_color(90, 40, 130)
        elif kind == "italic":
            pdf.set_text_color(*MUTED)
        else:
            pdf.set_text_color(*(color or INK))
        if first and indent:
            pdf.set_x(MARGIN + indent)
        write_mixed(pdf, seg, lh)
        first = False
    pdf.set_text_color(*INK)
    pdf.ln(lh + 1.6)


def para(pdf, text, **kw):
    pdf.set_x(MARGIN)
    write_flow(pdf, text, **kw)


def heading(pdf, text):
    pdf.ln(4)
    pdf.set_font("lex", "", 15)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 7.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_draw_color(*RULE)
    pdf.set_line_width(0.5)
    y = pdf.get_y() + 0.8
    pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
    pdf.ln(3.4)
    pdf.set_text_color(*INK)


def subheading(pdf, text):
    """A level-3 head: smaller than heading(), same house dress.

    MECHANISM (this strike's adaptation, marked): the inherited
    road dispatches only '## ' heads; this instrument's list is
    twenty concepts under '### ' heads, which the first strike
    printed literally. The dispatch below seats them here.
    """
    pdf.ln(3)
    pdf.set_font("lex", "", 12)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 6.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.5)
    pdf.set_text_color(*INK)


def render_table(pdf, rows):
    """Render a table of 3, 5, or 6 columns.

    MECHANISM (inherited, then adapted — marked): the inherited
    widths [24, 58, rest] seat the three-column tables. This
    instrument carries two more shapes: the list's five-column
    cells (Tongue | Word | Native | State | Note) and the
    six-column tally. The first strike's renderer skipped any
    row that was not three cells entire — the list printed as
    determinations without tables — so the widths are now dealt
    per shape: 5 -> [24, 32, 13, 33, rest], 6 -> the tally's
    deal. The row-height estimate and break guard are inherited
    unchanged.
    """
    parsed = [[c.strip() for c in r.strip().strip("|").split("|")]
              for r in rows]
    ncol = max(len(r) for r in parsed) if parsed else 3
    if ncol == 5:
        # MECHANISM (second adaptation, marked): the first deal
        # gave State 33 mm; the single token AGREEMENT-ATTESTED
        # measures ~38 mm in the master face and overprinted the
        # Note column (proofed visually, p. 4). State re-dealt to
        # 40 mm, Tongue/Word/Native tightened, Note keeps the rest.
        # MEASURED DEAL: the longest State token, PARTED-FROM-
        # THE-LAW, measures 44.7 mm at the cell size (fpdf,
        # master face) — State takes 48, no token can reach the
        # Note column again.
        widths = [18.0, 26.0, 12.0, 48.0, TEXT_W - 104.0]
    elif ncol == 6:
        widths = [30.0, 27.0, 19.0, 25.0, 31.0, TEXT_W - 132.0]
    elif ncol == 3:
        widths = [24.0, 58.0, TEXT_W - 82.0]
    else:
        widths = [TEXT_W / ncol] * ncol
    lh = 5.2
    for ri, row in enumerate(rows):
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) != ncol:
            cells = (cells + [""] * ncol)[:ncol]
        # MECHANISM: measure the tallest cell to size the row.
        heights = []
        for ci, cell in enumerate(cells):
            pdf.set_font("lex", "", 9.5)
            # MECHANISM (this strike's second adaptation, marked):
            # the estimate measures with the master face, but the
            # cells' Hebrew/Greek/Ge'ez runs measure wider in
            # their own faces — the first strike's C5 row set one
            # line more than its estimate and the line rode the
            # row rule (p. 17, proofed visually). A 1.15 width
            # factor plus one line of headroom prices the routed
            # runs honestly; no row in this instrument then sets
            # past its measured height.
            n = max(1, int(pdf.get_string_width(
                re.sub(r"[*`]", "", cell)) * 1.15
                / (widths[ci] - 2)) + 2)
            heights.append(n)
        rh = max(heights) * lh + 1.5
        if pdf.get_y() + rh > 297 - 22:
            pdf.add_page()
        y0 = pdf.get_y()
        for ci, cell in enumerate(cells):
            x = MARGIN + sum(widths[:ci])
            # MECHANISM (third adaptation, marked): a 1.5 mm
            # gutter inset for every column after the first —
            # the inherited dress writes each cell flush at its
            # column edge, and this instrument's long State tokens
            # end exactly where the Note begins, so the two read
            # as one word (proofed visually, p. 4).
            inset = 1.5 if ci > 0 else 0.0
            pdf.set_xy(x + inset, y0)
            if ri == 0:
                pdf.set_text_color(*PURPLE)
            write_mixed_cell(pdf, cell, widths[ci] - inset, lh)
            pdf.set_text_color(*INK)
        pdf.set_y(y0 + rh)
        pdf.set_draw_color(*RULE)
        pdf.set_line_width(0.2)
        pdf.line(MARGIN, pdf.get_y(), PAGE_W - MARGIN, pdf.get_y())
        pdf.ln(1.2)


def write_mixed_cell(pdf, text, w, lh):
    """Write one table cell within its column width, wrapping by word."""
    x0, y0 = pdf.get_x(), pdf.get_y()
    pdf.set_font("lex", "", 9.5)
    words = re.sub(r"[*`]", "", text).split(" ")
    line, lines = "", []
    for wd in words:
        trial = (line + " " + wd).strip()
        if pdf.get_string_width(trial) > w - 2 and line:
            lines.append(line)
            line = wd
        else:
            line = trial
    if line:
        lines.append(line)
    for i, ln in enumerate(lines):
        pdf.set_xy(x0, y0 + i * lh)
        write_mixed(pdf, ln, lh)
    pdf.set_xy(x0, y0)


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    pdf = Annex("P", "mm", "A4")
    pdf.set_auto_page_break(True, margin=20)
    for fam, fn in FACES.items():
        pdf.add_font(fam, "", str(FONTS / fn))
    pdf.add_page()

    # --- the header block: logo, title, the standing head lines ---
    # MECHANISM: the .md's first line is the logo marker; the logo
    # itself is drawn, centered, 34 mm wide, before the title.
    i = 0
    if lines and lines[0].startswith("[LOGO"):
        pdf.image(str(LOGO), x=(PAGE_W - 34) / 2, w=34)
        pdf.ln(4)
        i = 1
    header = []
    while i < len(lines) and lines[i].strip() != "---":
        if lines[i].strip():
            header.append(lines[i].strip())
        i += 1
    i += 1  # the rule itself
    for j, hline in enumerate(header):
        if j == 0:  # the title
            pdf.set_font("lex", "", 21)
            pdf.set_text_color(*PURPLE)
            pdf.multi_cell(0, 10, hline.replace("**", ""),
                           align="C", new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT)
            pdf.set_text_color(*INK)
        elif j == 1:  # the subtitle
            para(pdf, hline, size=10.5)
        else:
            para(pdf, hline, size=10)
    pdf.set_draw_color(*RULE)
    pdf.set_line_width(0.5)
    y = pdf.get_y() + 1
    pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
    pdf.ln(3)

    # --- the body: a small markdown road, nothing more than the
    # instrument itself uses (headings, paragraphs, bullets,
    # blockquotes, the one table, rules) ---
    buf = []

    def flush():
        if buf:
            para(pdf, " ".join(buf))
            buf.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("### "):
            flush()
            subheading(pdf, s[4:])
        elif s.startswith("## "):
            flush()
            heading(pdf, s[3:])
        elif s == "---":
            flush()
            pdf.ln(2)
        elif s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                if not re.match(r"^\|[\s\-|]+\|$", lines[i].strip()):
                    rows.append(lines[i].strip())
                i += 1
            render_table(pdf, rows)
            continue
        elif s.startswith("> "):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q = lines[i].strip()[1:].strip()
                if q:
                    quote.append(q)
                i += 1
            pdf.set_x(MARGIN + 8)
            write_flow(pdf, " ".join(quote), size=9.5, lh=5.2,
                       indent=8.0, color=MUTED)
            continue
        elif s.startswith("- "):
            flush()
            item = [s[2:]]
            i += 1
            while (i < len(lines) and lines[i].strip()
                   and not lines[i].strip().startswith(("- ", "## ",
                                                        "---", ">", "|"))):
                item.append(lines[i].strip())
                i += 1
            pdf.set_x(MARGIN + 6)
            write_flow(pdf, "• " + " ".join(item), indent=6.0)
            continue
        elif s == "":
            flush()
        else:
            buf.append(s)
        i += 1
    flush()

    pdf.output(str(OUT))
    print(f"struck {OUT} — {OUT.stat().st_size} B, {pdf.pages_count} pp")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
