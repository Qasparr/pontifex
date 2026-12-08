#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_DD_PDF.PY — builds THE-EEEEEEEE-COLLISION-DEEP-DIVE-MAGVS
# .pdf from THE-EEEEEEEE-COLLISION-DEEP-DIVE.md (Teacher's
# Edition instrument, Source 7 Extension deep dive).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Dies Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: fpdf2, A4, 12 mm margins. Two faces are seated —
# DejaVu Sans / DejaVu Sans Bold for Latin and Noto Sans Coptic
# for Coptic — because no single face on this bench covers both
# scripts (checked by cmap). A run-splitting writer measures and
# wraps every paragraph word by word, switching face at each
# script boundary, so no Coptic glyph is ever substituted.
# Markdown tables render as ruled small-type rows, except the
# TABVLA, which renders as one block per occurrence (locus line,
# Coptic span, source words). Plates DD-I / DD-II embed as a
# plates gathering before Section VIII. Page footers carry the
# resolving form: page count, ARR line, Flagpole reservation.
# GOTCHA (house record): multi_cell leaves the pen at the RIGHT
# margin — every multi_cell below passes new_x=XPos.LMARGIN,
# new_y=YPos.NEXT explicitly.
# DOCTRINE: the PDF prints the instrument's text; it adds no
# number of its own.
# =====================================================================

import re
from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = Path(__file__).resolve().parent
MD = HERE / "THE-EEEEEEEE-COLLISION-DEEP-DIVE.md"
OUT = HERE / "THE-EEEEEEEE-COLLISION-DEEP-DIVE-MAGVS.pdf"
PLATE1 = HERE / "deep-dive" / "PLATE-DD-I-RUN-LENGTHS.png"
PLATE2 = HERE / "deep-dive" / "PLATE-DD-II-LOGION-STRIP.png"

DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COPTIC = "/usr/share/fonts/truetype/noto/NotoSansCoptic-Regular.ttf"

GOLD = (146, 110, 0)
DARK = (25, 25, 30)
GREY = (90, 90, 100)


def is_coptic(ch):
    o = ord(ch)
    return 0x2C80 <= o <= 0x2CFF or 0x03E2 <= o <= 0x03EF


def runs_of(word):
    """Split a word into (is_coptic, text) runs."""
    out, cur, state = [], "", None
    for ch in word:
        s = is_coptic(ch)
        if state is None or s == state:
            cur += ch
            state = s
        else:
            out.append((state, cur))
            cur, state = ch, s
    if cur:
        out.append((state, cur))
    return out


class DD(FPDF):
    def footer(self):
        self.set_y(-12)
        self.set_font("dejavu", "", 7.5)
        self.set_text_color(*GREY)
        self.cell(0, 6,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  f"Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # -- run-splitting paragraph writer ------------------------------
    def para(self, text, size=10, bold=False, color=DARK, lh=5.2,
             align="L", space_after=2.5):
        self.set_font("dejavu", "B" if bold else "", size)
        self.set_text_color(*color)
        maxw = self.epw
        # tokenize into words, each a list of runs
        words = []
        for w in text.split(" "):
            if w == "":
                continue
            rs = runs_of(w)
            width = 0.0
            for cop, t in rs:
                self.set_font("coptic" if cop else "dejavu",
                              "" if cop else ("B" if bold else ""), size)
                width += self.get_string_width(t)
            words.append((rs, width))
        self.set_font("dejavu", "B" if bold else "", size)
        space_w = self.get_string_width(" ")
        lines, cur, curw = [], [], 0.0
        for rs, w in words:
            add = w if not cur else w + space_w
            if cur and curw + add > maxw:
                lines.append(cur)
                cur, curw = [(rs, w)], w
            else:
                cur.append((rs, w))
                curw += add
        if cur:
            lines.append(cur)
        for li, line in enumerate(lines):
            if self.get_y() > self.h - 20:
                self.add_page()
            total = sum(w for _, w in line) + space_w * (len(line) - 1)
            x = self.l_margin
            if align == "C":
                x += (maxw - total) / 2
            y = self.get_y()
            cx = x
            for rs, w in line:
                for cop, t in rs:
                    self.set_font("coptic" if cop else "dejavu",
                                  "" if cop else ("B" if bold else ""), size)
                    tw = self.get_string_width(t)
                    self.text(cx, y + lh - 1.2, t)
                    cx += tw
                cx += space_w
            self.set_y(y + lh)
        self.set_y(self.get_y() + space_after)

    def heading(self, text):
        if self.get_y() > self.h - 30:
            self.add_page()
        self.para(text, size=13, bold=True, color=GOLD, lh=7,
                  space_after=3.5)


def clean(s):
    return s.replace("**", "").replace("*", "").strip()


def main():
    pdf = DD(orientation="P", unit="mm", format="A4")
    pdf.set_margins(12, 12, 12)
    pdf.set_auto_page_break(True, margin=16)
    pdf.add_font("dejavu", "", DEJAVU)
    pdf.add_font("dejavu", "B", DEJAVU_B)
    pdf.add_font("coptic", "", COPTIC)
    pdf.add_page()

    lines = MD.read_text(encoding="utf-8").splitlines()
    i = 0
    in_tabvla = False
    plates_done = False
    while i < len(lines):
        ln = lines[i]
        i += 1
        s = ln.strip()
        if not s or s == "---":
            if s == "---":
                pdf.set_y(pdf.get_y() + 2)
            continue
        if s.startswith("[LOGO"):
            pdf.para("✦", size=14, bold=True, color=GOLD, align="C",
                     space_after=2)
            continue
        if s.startswith("## "):
            title = clean(s[3:])
            if title.startswith("VIII.") and not plates_done:
                pdf.add_page()
                pdf.heading("PLATES")
                for pth, cap in (
                        (PLATE1, "Plate DD-I — run-length distributions by note."),
                        (PLATE2, "Plate DD-II — the per-logion occurrence strip for the 37.")):
                    pdf.image(str(pth), x=pdf.l_margin, w=pdf.epw)
                    pdf.para(cap, size=8.5, color=GREY, align="C",
                             space_after=5)
                plates_done = True
                pdf.add_page()
            pdf.heading(title)
            in_tabvla = title.startswith("VI.")
            continue
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(set(c) <= set("-: ") for c in cells):
                continue
            if in_tabvla:
                if cells[0] == "#":
                    continue
                num, logion, genre, nidx, span, words, slen = cells[:7]
                pdf.para(f"#{num} · Logion {logion} · {genre} · note index "
                         f"{nidx} · span {slen} raw letters",
                         size=9, bold=True, lh=4.8, space_after=0.5)
                pdf.para(f"Span: {span}", size=8.5, lh=4.6, space_after=0.5)
                pdf.para(f"Words: {words}", size=8.5, color=GREY, lh=4.6,
                         space_after=3)
            else:
                pdf.para(" | ".join(cells), size=8.5, lh=4.6,
                         space_after=1.5)
            continue
        if s.startswith("- "):
            pdf.para("• " + clean(s[2:]), size=10, lh=5.2, space_after=2)
            continue
        # title block: first bold lines get display treatment
        if pdf.page_no() == 1 and s.startswith("**THE EEEEEEEE"):
            pdf.para(clean(s), size=16, bold=True, color=GOLD, lh=8,
                     align="C", space_after=3)
            continue
        bold = s.startswith("**") and s.endswith("**") and len(s) < 400
        pdf.para(clean(s), size=10.5 if bold else 10, bold=bold,
                 lh=5.4 if bold else 5.2)
    pdf.output(str(OUT))
    print(f"built {OUT} — {pdf.pages_count} pages")
    print("93 — Live, Love, and let Love, Live.")


if __name__ == "__main__":
    main()
