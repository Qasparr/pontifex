#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
ADVOKE / EVOKE — DAVINCI NOTATIONS, WEIGHTS AND MEASURES DRAWN
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: Spike convention — notations drawn by code, exact,
dimension lines and counted stations, never generated lettering.
Ladder 58-67-76-85 step nine dimensioned; frame 62-77-91 outer
measure; pair chords equal weight; founder seal at the heart.
DOCTRINE: art attests nothing; the measures attest and recompute.
DAVINCI 62 = DEVOKE 62, correspondence printed.
93 — Live, Love, and let Love, Live.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.expanduser("~/workspace/pontifex/research/"
    "unbuilt-parts-2026-12-21/slice-d-lex-v4/package/fonts")
SERIF = os.path.join(FONTS, "LexStellarrvm-Serif.ttf")
BOLD = os.path.join(FONTS, "LexStellarrvm-SerifBold.ttf")
W, H = 2000, 1400
PARCH = (232, 220, 196); INK = (58, 44, 30); SEPIA = (110, 82, 52)
RED = (140, 40, 36); GREEN = (46, 96, 58); PURPLE = (92, 58, 128)

def font(path, size):
    return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)

def center(d, x, y, text, f, fill=INK):
    d.text((x, y), text, font=f, fill=fill, anchor="mm")

def dim(d, x1, y1, x2, y2, label, f, fill=SEPIA):
    d.line([x1, y1, x2, y2], fill=fill, width=2)
    for (x, y, a) in [(x1, y1, math.atan2(y2-y1, x2-x1)),
                      (x2, y2, math.atan2(y1-y2, x1-x2))]:
        for da in (0.42, -0.42):
            d.line([x, y, x+18*math.cos(a+da), y+18*math.sin(a+da)],
                   fill=fill, width=2)
    center(d, (x1+x2)//2, (y1+y2)//2 - 24, label, f, fill)

def main():
    img = Image.new("RGB", (W, H), PARCH)
    d = ImageDraw.Draw(img)
    # aged-paper hatching, construction circles (study-sheet ground)
    for i in range(0, W, 46):
        d.line([i, H, i+220, 0], fill=(224, 210, 182), width=1)
    cx, cy = 1000, 690
    for r in (180, 300, 430, 540):
        d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(196, 176, 140), width=2)
    d.rectangle([36, 36, W-36, H-36], outline=SEPIA, width=3)
    d.rectangle([52, 52, W-52, H-52], outline=SEPIA, width=1)
    center(d, cx, 110, "ADVOKE · EVOKE — WEIGHTS AND MEASURES", font(BOLD, 52))
    center(d, cx, 168, "DaVinci notations drawn by code · ladder 58-67-76-85 · frame 62-77-91",
           font(SERIF, 30), SEPIA)
    # ladder rungs, dimensioned step nine
    rungs = [(58, "ADVOKE = EVOKE", "witness beside · effect forth"),
             (67, "SILENCE · SOUL · HONEY", "the rest — no verb lands"),
             (76, "INVOKE = REVOKE", "authority · recall, one weight"),
             (85, "CONVOKE = VISUALA", "assembly · seal · seen")]
    xs = [300, 700, 1100, 1500]; y = 1080
    for i, ((n, name, note), x) in enumerate(zip(rungs, xs)):
        d.ellipse([x-105, y-105, x+105, y+105], outline=INK, width=3)
        center(d, x, y-28, str(n), font(BOLD, 64))
        center(d, x, y+38, f"root {sum(map(int,str(n)))%9 or 9}", font(SERIF, 26), SEPIA)
        center(d, x, y+150, name, font(BOLD, 27))
        center(d, x, y+192, note, font(SERIF, 24), SEPIA)
        if i:
            dim(d, xs[i-1]+115, y, x-115, y, "+9", font(BOLD, 34), RED)
    # frame stations above
    frame = [(62, "DEVOKE · DAVINCI"), (77, "AXONEME · COURT"), (91, "LIBERTY · DETROIT")]
    fxs = [420, 1000, 1580]; fy = 420
    for (n, name), x in zip(frame, fxs):
        d.rectangle([x-170, fy-78, x+170, fy+78], outline=PURPLE, width=3)
        center(d, x, fy-26, str(n), font(BOLD, 56), PURPLE)
        center(d, x, fy+34, name, font(BOLD, 25))
    dim(d, fxs[0]+180, fy, fxs[1]-180, fy, "+15", font(BOLD, 32), PURPLE)
    dim(d, fxs[1]+180, fy, fxs[2]-180, fy, "+14", font(BOLD, 32), PURPLE)
    # HIS SEAL at the heart
    seal = Image.open(os.path.expanduser(
        "~/workspace/templates/doctrine-logo.png")).convert("RGB").resize((300, 300))
    mask = Image.new("L", (300, 300), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 300, 300], fill=255)
    img.paste(seal, (cx-150, 560), mask)
    d = ImageDraw.Draw(img)
    d.ellipse([cx-154, 556, cx+154, 864], outline=INK, width=4)
    center(d, cx, 905, "TVRRIS VERITATIS — HIS SEAL", font(BOLD, 28))
    center(d, 300, 300, "58 = 58", font(BOLD, 40), GREEN)
    center(d, 1700, 300, "76 = 76", font(BOLD, 40), GREEN)
    center(d, cx, H-92, "All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation.",
           font(SERIF, 25), SEPIA)
    center(d, cx, H-60, "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",
           font(SERIF, 24), SEPIA)
    out = os.path.join(HERE, "plates", "DAVINCI-NOTATIONS-BANKS-WEIGHTS-MEASURES.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out)
    print(out, img.size)

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
