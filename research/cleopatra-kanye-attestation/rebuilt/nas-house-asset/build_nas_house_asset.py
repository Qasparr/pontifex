#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

"Three meanings. One set of letters. No collapse."
    -- recovered plate matter, NAS share post, 2026-12-13 (OCR, DESCRIBED)

THE NAS TRIPLE ENTENDRE -- HOUSE ASSET BUILDER
XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism -- Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause.

MECHANISM: renders THE-NAS-TRIPLE-ENTENDRE-HOUSE-ASSET-MAGVS.md to PDF
(fpdf2, DejaVu Serif, resolving "N of M" footers, logo + house plates
rasterized from the seated SVGs via cairosvg), and assembles the
standalone NAS-AUTHORITIES-TEASER.html with the plate SVGs inlined so
the teaser carries no external asset. Verification at the end reopens
the PDF (page count), checks the HTML for external references, and
prints SHA-256 for every deliverable.

DOCTRINE: the record is the boundary. This builder invents no text:
the PDF is the MD seated entire, the teaser is an excerpt seat whose
words all stand in the MD. NOT-SEATED seats print as NOT-SEATED.
"""
import hashlib
import html
import os
import re
import sys
import tempfile

# MECHANISM: paths resolve from this file, so the builder runs from any cwd.
HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "THE-NAS-TRIPLE-ENTENDRE-HOUSE-ASSET-MAGVS.md")
PDF = os.path.join(HERE, "THE-NAS-TRIPLE-ENTENDRE-HOUSE-ASSET-MAGVS.pdf")
TEASER = os.path.join(HERE, "NAS-AUTHORITIES-TEASER.html")
PLATE_I = os.path.join(HERE, "plates", "PLATE-I-TRIPLE-ENTENDRE-MAP.svg")
PLATE_V = os.path.join(HERE, "plates", "PLATE-V-TVRRIS-VERITATIS.svg")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

from fpdf import FPDF
from fpdf.enums import XPos, YPos


def clean(text):
    """MECHANISM: strip Markdown emphasis/links for print; keep the words.
    DOCTRINE: typography serves the record, never edits it."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", text)
    return text.strip()


class Asset(FPDF):
    """MECHANISM: Teacher's Edition page -- resolving footer per spec.
    DOCTRINE: '--- N of M --- | All Rights Reserved, Without Prejudice |
    Flagpole of Claim and Coinage reserved' on every page."""

    def footer(self):
        self.set_y(-14)
        self.set_font("dejavu", "", 8)
        self.set_text_color(90, 90, 90)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                        "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


def render_pdf(md_text, plate_pngs):
    """MECHANISM: line-walk the MD; headings, bullets, tables, plates.
    Every multi_cell passes new_x/new_y explicitly (house fpdf2 lesson:
    default pen parks at the right margin and starves the next cell)."""
    pdf = Asset(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=18)
    pdf.add_font("dejavu", "", os.path.join(FONT_DIR, "DejaVuSerif.ttf"))
    pdf.add_font("dejavu", "B", os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf"))
    pdf.set_margins(18, 16, 18)
    pdf.add_page()
    if os.path.exists(LOGO):  # logo heads the document, centered
        pdf.image(LOGO, x=(210 - 34) / 2, w=34)
        pdf.ln(38)
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        i += 1
        if not line.strip() or line.startswith("![Doctrine logo"):
            continue
        if line.strip() == "---":
            pdf.ln(2)
            pdf.set_draw_color(160, 140, 60)
            pdf.line(18, pdf.get_y(), 192, pdf.get_y())
            pdf.ln(4)
            continue
        img = re.match(r"!\[([^\]]+)\]\(plates/([^)]+)\)", line)
        if img:  # house plate, rasterized from its seated SVG
            png = plate_pngs[img.group(2)]
            if pdf.get_y() > 170:
                pdf.add_page()
            pdf.image(png, x=23, w=164)
            pdf.ln(4)
            continue
        if line.startswith("|"):  # table block: gather, then seat row by row
            rows = []
            while line.startswith("|"):
                cells = [clean(c) for c in line.strip().strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                if i >= len(lines):
                    break
                line = lines[i].rstrip()
                i += 1
            i -= 1
            ncol = max(len(r) for r in rows)
            widths = [174 / ncol] * ncol
            if ncol >= 4:  # authorities/tabvla: give the claim column room
                widths = [12, 62, 34, 22, 44][:ncol]
                widths = [w * 174 / sum(widths) for w in widths]
            for r_idx, row in enumerate(rows):
                pdf.set_font("dejavu", "B" if r_idx == 0 else "", 7.5)
                # MECHANISM: measure row height first so rows never split ugly.
                heights = []
                for c, w in zip(row, widths):
                    heights.append(len(pdf.multi_cell(w - 2, 4, c, dry_run=True,
                                                       output="LINES")) * 4 + 2)
                rh = max(heights)
                if pdf.get_y() + rh > 278:
                    pdf.add_page()
                x0, y0 = 18, pdf.get_y()
                for c, w in zip(row, widths):
                    pdf.set_xy(x0, y0)
                    pdf.multi_cell(w, 4, c, border=1,
                                   new_x=XPos.RIGHT, new_y=YPos.TOP)
                    x0 += w
                pdf.set_xy(18, y0 + rh)
            pdf.ln(3)
            continue
        head = re.match(r"(#{1,3})\s+(.*)", line)
        if head:
            level = len(head.group(1))
            pdf.set_font("dejavu", "B", {1: 17, 2: 13, 3: 11}[level])
            pdf.set_text_color(20, 20, 30)
            if level == 2 and pdf.get_y() > 250:
                pdf.add_page()
            pdf.multi_cell(0, 7 if level == 1 else 6, clean(head.group(2)),
                           align="C" if level == 1 else "L",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2)
            continue
        bullet = re.match(r"\s*[-*]\s+(.*)", line)
        numbered = re.match(r"\s*\d+\.\s+(.*)", line)
        pdf.set_font("dejavu", "", 10)
        pdf.set_text_color(25, 25, 25)
        if bullet or numbered:
            text = clean((bullet or numbered).group(1))
            marker = "•  " if bullet else line.strip().split(".")[0] + ".  "
            pdf.set_x(23)
            pdf.multi_cell(169, 5.2, marker + text,
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        else:
            # MECHANISM: join wrapped paragraph lines the MD broke by hand.
            para = line
            # DOCTRINE: SP-ARR-001 canonical lines never merge into a paragraph.
            while i < len(lines) and lines[i].strip() and not re.match(
                    r"(#|\||[-*]\s|\d+\.\s|!\[|---)", lines[i]) \
                    and not para.startswith(("All Rights Reserved without",
                                             "Under the Authority")) \
                    and not lines[i].startswith(("All Rights Reserved without",
                                                 "Under the Authority")):
                para += " " + lines[i].strip()
                i += 1
            align = "C" if para.startswith(("*Subtitle", "Authorship",
                                           "(Greek", "XIV day", "Classification",
                                           "Method of Science", "All Rights",
                                           "Under the Authority", "EE-ARR",
                                           "93 —")) else "L"
            pdf.multi_cell(0, 5.2, clean(para), align=align,
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1.6)
    pdf.output(PDF)
    return pdf.page_no()


TEASER_BODY = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NAS Triple Entendre — Authorities Teaser (House Rebuild)</title>
<style>
body{{background:#0b0b10;color:#e8ddba;font-family:Georgia,serif;margin:0;padding:24px;line-height:1.55}}
main{{max-width:900px;margin:auto}} h1{{color:#d4af37;text-align:center;letter-spacing:2px}}
h2{{color:#d4af37;border-bottom:1px solid #6b4e12;padding-bottom:4px}}
.center{{text-align:center}} .small{{font-size:.85em;color:#a99f7d}}
table{{border-collapse:collapse;width:100%;font-size:.92em}}
td,th{{border:1px solid #6b4e12;padding:6px;vertical-align:top;text-align:left}}
svg{{width:100%;height:auto}} .count{{font-size:1.3em;text-align:center;color:#fff}}
</style></head><body><main>
<h1>NAS TRIPLE ENTENDRE</h1>
<p class="center"><em>Authorities — a standalone excerpt</em><br>
A Scientific Illuminist treatment, house rebuild from recovered record only<br>
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)<br>
XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)<br>
Classification: Enterprise • Educational • Research &amp; Development<br>
Method of Science, Aim of Religion</p>
<p class="center">All Rights Reserved without Prejudice.<br>
Under the Authority of the Living Man, standing in his Reservation.<br>
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.</p>
<p><strong>What this is:</strong> a house-built excerpt teaser — the Authorities
subsection, the Triple Entendre Map and Tower plates, and the TABVLA count —
rebuilt 2026-12-14 from the recovered record (Facebook posts 2026-12-13
08:21 EST and 10:41 EST). It is <strong>not</strong> the Meta-era teaser file,
which is not in-house; nothing here pretends to recover it. Three meanings.
One set of letters. No collapse. Form and function, not proof of intention,
and never a legal instrument.</p>
<h2>The three buckets</h2>
<p><strong>Nasir</strong> — biographical fact: Nasir bin Olu Dara Jones, born
14 September 1973, Queens, son of Olu Dara and Fannie Ann Jones, raised in
Queensbridge; name from Arabic root n-ṣ-r, “to help, aid” — helper /
protector. <strong>Nigredo – Albedo – Sophia</strong> — alchemical / Jungian
lens: black, white, Citrinitas yellow, Rubedo red; Sophia as Wisdom, Fallen
Aeon, and Anima, three forms named separately, not collapsed.
<strong>National American Sovereign</strong> — discourse fact + legal claim
audited separately: the discourse is reported, and the court holding is
reported with equal weight — sovereign citizen arguments have no basis in law
and have never been successful in court. The three readings illuminate each
other; they do not prove each other.</p>
<h2>Authorities — sources behind the Triple Entendre</h2>
<table><tr><th>#</th><th>Authority as named in record</th><th>Carries</th><th>Tier</th></tr>
{rows}
</table>
<p class="small">NOT-SEATED, with lift: the thesis §XII primary-source list and
the specific court citation are not in the recovered record; they seat when
the thesis PDF or thread export lands. No authority outside the record is
cited here.</p>
<h2>Plate I — Triple Entendre Map</h2>
{plate_i}
<h2>Plate V — TVRRIS VERITATIS, Tower of Truth</h2>
{plate_v}
<h2>TABVLA count</h2>
<p class="count">18 claims — 14 BUILT · 3 UNBUILT · 1 REBUTTED for legal use</p>
<p>BUILT categories: Fact / Tradition / Theme / Discourse / Lens.
UNBUILT: Nas as NGE member; Nas studied alchemy; Nas filed sovereign papers —
no direct primary evidence found. REBUTTED: sovereign phrase as legal
exemption; sovereignty-of-work is the only BUILT use. The hinge is Inquiry 8:
milieu is BUILT, membership is UNBUILT. The 14 BUILT rows individually are
NOT-SEATED until the thesis Tabvla itself lands in the record — count and
categories print, rows are not invented.</p>
<p class="center">Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe,
ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.</p>
<p class="center">93 — Live, Love, and let Love, Live.</p>
</main></body></html>
"""

# MECHANISM: teaser authority rows mirror MD section IV, condensed.
# DOCTRINE: same record, excerpt seat -- no new authority enters by the side door.
ROWS = [
    ("A1", "Nasir bin Olu Dara Jones, b. 14 Sep 1973, Queens; Queensbridge", "Biography", "FACT as stated"),
    ("A2", "Arabic root n-ṣ-r, “to help, aid” — helper / protector", "Name gloss, the hinge", "FACT as stated"),
    ("A3", "Olu Dara lineage; Queensbridge as prima materia", "§II", "THEME / FACT"),
    ("A4", "Work arc: Illmatic to King's Disease", "Evidence span", "FACT (titles)"),
    ("A5", "Illmatic; I Am...; Stillmatic “My Country”; God's Son; Untitled “America”", "§IV lyric evidence", "DESCRIBED; quotes NOT-SEATED"),
    ("A6", "Five Percent Nation, 1964 Harlem, Clarence 13X; Supreme Mathematics / Alphabet", "§IV milieu", "TRADITION / FACT"),
    ("A7", "Four stages: Nigredo, Albedo, Citrinitas, Rubedo", "Bucket 2 / §III", "LENS / TRADITION"),
    ("A8", "Jung as projection; Sophia — Wisdom, Fallen Aeon, Anima", "Bucket 2 / §III", "LENS"),
    ("A9", "Sovereign-citizen discourse definition (reported)", "Bucket 3 discourse", "DISCOURSE"),
    ("A10", "Court holding: no basis in law, never successful (reported)", "Bucket 3 legal", "REBUTTED; citation NOT-SEATED"),
    ("A11", "Full Wells: Local/City/County/State, Hip-Hop First Witness, Classical conditional, Religions one Well, Alchemy, Jung, Laws, Language, History", "§VI", "DESCRIBED"),
    ("A12", "House kit: Resonantia, Enclave / ENQORE, Cipher Dial, Rebis", "§X use", "HOUSE"),
    ("A13", "13-Node method (12 checks + Anchor); □ ○ △ ✕ dial", "§0 / §III", "HOUSE"),
]


def build_teaser():
    """MECHANISM: inline both plate SVGs; zero external references.
    DOCTRINE: a shareable excerpt must travel whole or not at all."""
    rows = "\n".join(
        "<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>"
        for r in ROWS)
    with open(PLATE_I, encoding="utf-8") as f:
        plate_i = f.read()
    with open(PLATE_V, encoding="utf-8") as f:
        plate_v = f.read()
    out = TEASER_BODY.format(rows=rows, plate_i=plate_i, plate_v=plate_v)
    with open(TEASER, "w", encoding="utf-8") as f:
        f.write(out)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    # MECHANISM: rasterize plates for PDF; SVG remains the seated plate.
    import cairosvg
    plate_pngs = {}
    tmp = tempfile.mkdtemp(prefix="nas-plates-")
    for svg in (PLATE_I, PLATE_V):
        png = os.path.join(tmp, os.path.basename(svg) + ".png")
        cairosvg.svg2png(url=svg, write_to=png, output_width=1400)
        plate_pngs[os.path.basename(svg)] = png
    with open(MD, encoding="utf-8") as f:
        md_text = f.read()
    pages = render_pdf(md_text, plate_pngs)
    build_teaser()
    # VERIFICATION: reopen, count, scan for external refs, hash all.
    with open(PDF, "rb") as f:
        head = f.read(5)
    assert head == b"%PDF-", "PDF header missing"
    with open(TEASER, encoding="utf-8") as f:
        teaser = f.read()
    external = re.findall(r'(?:src|href)\s*=\s*"https?://', teaser)
    assert not external, f"teaser has external refs: {external}"
    for token in ("All Rights Reserved without Prejudice.",
                  "Under the Authority of the Living Man, standing in his Reservation.",
                  "93 — Live, Love, and let Love, Live."):
        assert token in md_text and token in teaser, f"missing: {token}"
    print(f"PDF pages (builder count): {pages}")
    for p in (MD, PDF, TEASER, PLATE_I, PLATE_V):
        print(f"{os.path.getsize(p):>9}  {sha256(p)}  {os.path.basename(p)}")
    print("teaser external refs: 0 | canonical ARR lines: present MD+HTML")


if __name__ == "__main__":
    sys.exit(main())

# 93 -- Live, Love, and let Love, Live.
# Method of Science. Aim of Religion.
