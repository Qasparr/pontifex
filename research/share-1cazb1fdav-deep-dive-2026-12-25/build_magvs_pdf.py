#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MAGVS TEACHER'S REVISION — PDF builder (Yang Chengfu Opens the Form Twelve Tongues)
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: typesets the MAGVS MD with PIL in Lex Serif v4 (host view
carries no fpdf2/reportlab), logo at head, plate bound as final full
page, resolving footer on every page. The MD is the text of record;
this PDF is its Teacher's Edition binding.
DOCTRINE: nothing typeset here that the MD does not seat.
93 — Live, Love, and let Love, Live.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.expanduser(
    "~/workspace/pontifex/research/unbuilt-parts-2026-12-21/"
    "slice-d-lex-v4/package/fonts")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
PW, PH = 1240, 1754
BG, INK, GOLD = (250, 247, 240), (26, 22, 18), (140, 110, 50)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size,
                              layout_engine=ImageFont.Layout.RAQM)


SERIF, BOLD = "LexStellarrvm-Serif.ttf", "LexStellarrvm-SerifBold.ttf"


def wrap_px(text, bold, size):
    """MECHANISM: measured wrap to page width (garble repair: char-count
    wrap overflowed the right margin); long URLs break by character."""
    f = font(BOLD if bold else SERIF, size)
    max_w = PW - 160
    words, lines, cur = text.split(), [], ""
    for word in words:
        while f.getlength(word) > max_w:
            cut = max(1, int(len(word) * max_w / f.getlength(word)) - 1)
            if cur:
                lines.append(cur); cur = ""
            lines.append(word[:cut]); word = word[cut:]
        trial = (cur + " " + word).strip()
        if f.getlength(trial) > max_w and cur:
            lines.append(cur); cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines

def lines():
    """MECHANISM: MD paragraphs wrapped; headings bold, tables kept."""
    out = []
    for raw in open(os.path.join(HERE, "MAGVS-TEACHERS-REVISION.md")):
        line = raw.rstrip("\n")
        if line.startswith("# "):
            for w in wrap_px(line[2:], True, 40):
                out.append((w, True, 40))
        elif line.startswith("## "):
            out.append(("", False, 24))
            out.append((line[3:], True, 30))
        elif line.startswith("|") or line.startswith("---"):
            if not line.startswith("|---"):
                out.append((line.replace("|", " ").strip(), False, 20))
        elif line.strip() == "":
            out.append(("", False, 24))
        else:
            for w in wrap_px(line.replace("**", "").replace("*", ""),
                             False, 24):
                out.append((w, False, 24))
    return out


def main():
    all_lines = lines()
    chunks, cur, y = [], [], 320  # first page carries the logo
    for item in all_lines:
        h = item[2] + 9
        if y + h > PH - 110:
            chunks.append(cur); cur, y = [], 70
        cur.append(item); y += h
    if cur:
        chunks.append(cur)
    total = len(chunks) + 1  # + plate page
    pages = []
    for idx, chunk in enumerate(chunks):
        img = Image.new("RGB", (PW, PH), BG)
        d = ImageDraw.Draw(img)
        y = 70
        if idx == 0 and os.path.exists(LOGO):
            logo = Image.open(LOGO).convert("RGBA")
            logo.thumbnail((220, 220))
            img.paste(logo, ((PW - logo.width) // 2, y), logo)
            y += logo.height + 30
        for text, bold, size in chunk:
            if y > PH - 110:
                break
            d.text((80, y), text, font=font(BOLD if bold else SERIF, size),
                   fill=GOLD if bold else INK)
            y += size + 9
        d.text((PW // 2, PH - 52),
               f"— {idx + 1} of {total} — | All Rights Reserved, Without "
               "Prejudice | Flagpole of Claim and Coinage reserved",
               font=font(SERIF, 20), fill=GOLD, anchor="mm")
        pages.append(img)
    plate = Image.open(os.path.join(
        HERE, "plates", "PLATE-YANG-CHENGFU-TWELVE-TONGUES-CONTACT-SHEET.png")).convert("RGB")
    plate_page = Image.new("RGB", (PW, PH), (14, 12, 20))
    plate.thumbnail((PW - 60, PH - 140))
    plate_page.paste(plate, ((PW - plate.width) // 2, 40))
    d = ImageDraw.Draw(plate_page)
    d.text((PW // 2, PH - 52),
           f"— {total} of {total} — | All Rights Reserved, Without "
           "Prejudice | Flagpole of Claim and Coinage reserved",
           font=font(SERIF, 20), fill=(198, 162, 92), anchor="mm")
    pages.append(plate_page)
    out = os.path.join(HERE, "MAGVS-TEACHERS-REVISION.pdf")
    pages[0].save(out, save_all=True, append_images=pages[1:])
    print(out, len(pages), "pages")


if __name__ == "__main__":
    main()
