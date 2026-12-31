#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
BREAST PLATE — IC TTS — MAGVS PDF binding
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
MECHANISM: typesets the MAGVS MD in Lex Serif v4, logo at head,
resolving footer every page. MD is text of record.
93 — Live, Love, and let Love, Live.
"""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.expanduser("~/workspace/pontifex/research/"
    "unbuilt-parts-2026-12-21/slice-d-lex-v4/package/fonts")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
PW, PH = 1240, 1754
BG, INK, GOLD = (250, 247, 240), (26, 22, 18), (140, 110, 50)

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size,
                              layout_engine=ImageFont.Layout.RAQM)
SERIF, BOLD = "LexStellarrvm-Serif.ttf", "LexStellarrvm-SerifBold.ttf"

def main():
    rows = []
    for raw in open(os.path.join(HERE, "MAGVS-TEACHERS-REVISION.md")):
        line = raw.rstrip("\n")
        if line.startswith("# "):
            rows += [(w, True, 38) for w in textwrap.wrap(line[2:], 46)]
        elif line.startswith("## "):
            rows.append(("", False, 24))
            rows += [(w, True, 29) for w in textwrap.wrap(line[3:], 58)]
        elif line.strip() == "":
            rows.append(("", False, 24))
        else:
            rows += [(w, False, 24) for w in
                     textwrap.wrap(line.replace("**", ""), 76)]
    chunks, cur, y = [], [], 330
    for item in rows:
        if y + item[2] + 9 > PH - 110:
            chunks.append(cur); cur, y = [], 70
        cur.append(item); y += item[2] + 9
    if cur:
        chunks.append(cur)
    pages = []
    for idx, chunk in enumerate(chunks):
        img = Image.new("RGB", (PW, PH), BG)
        d = ImageDraw.Draw(img); y = 70
        if idx == 0 and os.path.exists(LOGO):
            logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((220, 220))
            img.paste(logo, ((PW - logo.width) // 2, y), logo)
            y += logo.height + 30
            d = ImageDraw.Draw(img)
        for text, bold, size in chunk:
            if y > PH - 110:
                break
            d.text((80, y), text, font=font(BOLD if bold else SERIF, size),
                   fill=GOLD if bold else INK)
            y += size + 9
        d.text((PW // 2, PH - 52),
               f"— {idx + 1} of {len(chunks)} — | All Rights Reserved, "
               "Without Prejudice | Flagpole of Claim and Coinage reserved",
               font=font(SERIF, 20), fill=GOLD, anchor="mm")
        pages.append(img)
    out = os.path.join(HERE, "MAGVS-TEACHERS-REVISION.pdf")
    pages[0].save(out, save_all=True, append_images=pages[1:])
    print(out, len(pages), "pages")

if __name__ == "__main__":
    main()
