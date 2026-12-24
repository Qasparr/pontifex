#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
PLATE — SYNERGY AS THE SOVEREIGNTY, drawn by code, counted
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: PIL, Lex Stellarrvm Familia v4 Serif faces. Counted seats:
2 sovereign circles (vesica overlap, neither absorbed), 12 medallions
(Twelve Tongues) + 1 centre anchor = 13, 6 tabvla rows, 5 gates.
DOCTRINE: the overlap is the synergy; the circles remain whole —
that is the sovereignty. DaVinci dress: obsidian, gold rule, opal
purple/green shadowing, measured geometry printed on the face.
93 — Live, Love, and let Love, Live.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.expanduser(
    "~/workspace/pontifex/research/unbuilt-parts-2026-12-21/"
    "slice-d-lex-v4/package/fonts")
W, H = 1600, 2000
BG, INK, GOLD, PALE = (14, 12, 20), (238, 230, 214), (198, 162, 92), (170, 162, 148)
PURPLE, GREEN = (150, 110, 220), (90, 210, 160)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size,
                              layout_engine=ImageFont.Layout.RAQM)


SERIF, BOLD = "LexStellarrvm-Serif.ttf", "LexStellarrvm-SerifBold.ttf"


def centre(d, xy, text, f, fill=INK):
    d.text(xy, text, font=f, fill=fill, anchor="mm")


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    # gold rule frame, double
    d.rectangle([36, 36, W - 36, H - 36], outline=GOLD, width=3)
    d.rectangle([52, 52, W - 52, H - 52], outline=(120, 98, 58), width=1)
    centre(d, (W // 2, 108), "LEX STELLARRVM FAMILIA", font(SERIF, 30), GOLD)
    centre(d, (W // 2, 172), "SYNERGY AS THE SOVEREIGNTY", font(BOLD, 62))
    centre(d, (W // 2, 228),
           "Two sovereigns, one overlap — neither absorbed", font(SERIF, 32), PALE)
    centre(d, (W // 2, 272),
           "SYNERGY 113  ·  SOVEREIGN 114  ·  SOVEREIGNTY 159  ·  "
           "SYNERGY IS SOVEREIGNTY 300", font(SERIF, 27), GOLD)

    # ---- counted geometry: 12 medallions + 1 anchor, 2 circles
    cx, cy, R = W // 2, 760, 400
    for i in range(12):
        a = -math.pi / 2 + i * 2 * math.pi / 12
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        d.ellipse([x - 34, y - 34, x + 34, y + 34],
                  outline=GOLD, width=2, fill=(28, 24, 40))
        centre(d, (x, y), str(i + 1), font(BOLD, 30), GOLD)
    # two sovereign circles, vesica overlap
    r, off = 300, 150
    d.ellipse([cx - off - r, cy - r, cx - off + r, cy + r],
              outline=PURPLE, width=5)
    d.ellipse([cx + off - r, cy - r, cx + off + r, cy + r],
              outline=GREEN, width=5)
    centre(d, (cx - 285, cy - 120), "SOVEREIGN", font(BOLD, 34), PURPLE)
    centre(d, (cx - 285, cy - 76), "will · property · data", font(SERIF, 24), PALE)
    centre(d, (cx - 285, cy - 40), "retained", font(SERIF, 24), PALE)
    centre(d, (cx + 285, cy - 120), "SOVEREIGN", font(BOLD, 34), GREEN)
    centre(d, (cx + 285, cy - 76), "will · property · data", font(SERIF, 24), PALE)
    centre(d, (cx + 285, cy - 40), "retained", font(SERIF, 24), PALE)
    # centre anchor 13 in the vesica
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62],
              outline=GOLD, width=3, fill=(40, 34, 22))
    centre(d, (cx, cy - 18), "13", font(BOLD, 48), GOLD)
    centre(d, (cx, cy + 30), "ANCHOR", font(SERIF, 20), INK)
    centre(d, (cx, cy + 128), "SYNERGY", font(BOLD, 30), GOLD)
    centre(d, (cx, cy + 164), "consent + duty", font(SERIF, 22), PALE)
    centre(d, (W // 2, 1246),
           "12 Tongues + 1 Anchor = 13  ·  the overlap is the surplus  ·  "
           "the circles stay whole", font(SERIF, 27), PALE)

    # ---- tabvla panel, 6 rows
    rows = [
        "CONSENT 90 = QASPARR 90 — the hinge consents, or it does not seat",
        "WILL 56 = EQUAL 56 — will among equals, no master seat",
        "HANDSHAKE 71 = COMPACT 71 — the handshake is the compact",
        "DUTY 70 = HONOR 70 — duty carried is honor kept (Oz x Duty)",
        "PRIVATE 91 = LIBERTY 91 — the Line guards the liberty",
        "FAMILIA 51 — the family bank; ARGUMENT 99 = THIRTEEN 99, refused",
    ]
    d.rectangle([110, 1300, W - 110, 1300 + 58 * len(rows) + 70],
                outline=(120, 98, 58), width=1)
    centre(d, (W // 2, 1342), "TABVLA — English ordinal, computed exact",
           font(BOLD, 30), GOLD)
    for i, row in enumerate(rows):
        centre(d, (W // 2, 1402 + 58 * i), row, font(SERIF, 27))

    # ---- gates line + footer
    centre(d, (W // 2, 1742),
           "GATES, FAIL-CLOSED: refusal ends it · no consent, no seat · "
           "duty severed, refused", font(SERIF, 26), PALE)
    centre(d, (W // 2, 1784),
           "private crossed, refused · master seat, refused · "
           "argument never seats synergy", font(SERIF, 26), PALE)
    centre(d, (W // 2, 1852),
           "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe",
           font(SERIF, 27), GOLD)
    centre(d, (W // 2, 1890),
           "All Rights Reserved without Prejudice. Under the Authority of "
           "the Living Man,", font(SERIF, 24), PALE)
    centre(d, (W // 2, 1922),
           "standing in his Reservation.  $axoneme  ·  93", font(SERIF, 24), PALE)
    out = os.path.join(HERE, "plates", "PLATE-SYNERGY-AS-THE-SOVEREIGNTY.png")
    img.save(out)
    print(out, img.size)


if __name__ == "__main__":
    main()
