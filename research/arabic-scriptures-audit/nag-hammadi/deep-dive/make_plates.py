#!/usr/bin/env python3
# =====================================================================
# 93
# MAKE_PLATES.PY — Plates DD-I and DD-II for the EEEEEEEE deep
# dive. Every figure traces to dd_battery.py's printed numbers
# (dd_stats.json). House style: obsidian ground, purple #4B0082,
# gold #FFD700, green. PIL only.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Dies Martis, Moon 10 / Day 12, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# MECHANISM: Plate DD-I draws the maximal run-length
# distribution of each note A-G (counts from dd_stats.json,
# log-scaled bars so the rare long E runs stay visible beside
# the mass at length 1). Plate DD-II draws the per-logion strip:
# one cell per logion 0-114, gold height = occurrence count,
# colour = genre class of the logion (kingdom-parable frame /
# other parable / saying-dialogue), the 97-98 seam run marked.
# DOCTRINE: a plate prints only what the battery computed.
# =====================================================================
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
S = json.loads((HERE / "dd_stats.json").read_text(encoding="utf-8"))

OBS = (11, 11, 16)
PURPLE = (75, 0, 130)
PURPLE_L = (147, 112, 219)
GOLD = (255, 215, 0)
GREEN = (60, 200, 120)
GREY = (170, 170, 180)
WHITE = (240, 240, 245)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(sz, bold=False):
    return ImageFont.truetype(FDB if bold else FD, sz)


# ---------------- Plate DD-I -------------------------------------
def plate1():
    W, H = 1500, 950
    img = Image.new("RGB", (W, H), OBS)
    d = ImageDraw.Draw(img)
    d.text((60, 35), "PLATE DD-I — RUN-LENGTH DISTRIBUTIONS BY NOTE",
           font=font(30, True), fill=GOLD)
    d.text((60, 80), "Maximal runs in the ABC projection of the Coptic Gospel of Thomas entire "
                     "(4,765 notes). Log-scaled counts.",
           font=font(19), fill=GREY)
    d.text((60, 108), "Only E reaches length 8 and beyond: 7 runs of 8, 5 of 9, 4 of 10, 1 of 15 — "
                      "17 runs carrying the 37 windows.",
           font=font(19), fill=GREY)
    notes = "ABCDEFG"
    colours = {"A": PURPLE_L, "B": PURPLE_L, "C": PURPLE_L, "D": PURPLE_L,
               "E": GOLD, "F": PURPLE_L, "G": GREEN}
    maxlen = 15
    x0, y0, x1, y1 = 90, 190, 1440, 800
    plotw, ploth = x1 - x0, y1 - y0
    import math
    maxlog = math.log10(698 + 1)
    # gridlines
    for v in (1, 10, 100):
        yy = y1 - (math.log10(v + 1) / maxlog) * ploth
        d.line([(x0, yy), (x1, yy)], fill=(60, 60, 75), width=1)
        d.text((30, yy - 10), str(v), font=font(16), fill=GREY)
    groupw = plotw / 7
    barw = groupw / (maxlen + 1)
    for gi, note in enumerate(notes):
        dist = {int(k): v for k, v in S["rundist"][note].items()}
        gx = x0 + gi * groupw
        for L in range(1, maxlen + 1):
            c = dist.get(L, 0)
            if c == 0:
                continue
            bh = (math.log10(c + 1) / maxlog) * ploth
            bx = gx + (L - 1) * barw
            d.rectangle([bx, y1 - bh, bx + barw - 1, y1],
                        fill=colours[note])
            if note == "E" and L >= 8:
                d.text((bx - 2, y1 - bh - 24), str(c), font=font(15, True),
                       fill=GOLD)
        d.text((gx + groupw / 2 - 10, y1 + 14), note, font=font(24, True),
               fill=colours[note])
        d.text((gx + 4, y1 + 48), "run lengths 1-15 ->", font=font(13),
               fill=GREY)
    d.line([(x0, y1), (x1, y1)], fill=GREY, width=2)
    d.text((60, H - 60), "Source: dd_battery.py run-length distributions (dd_stats.json). "
                         "No other note forms a run longer than 7 (A).",
           font=font(17), fill=GREY)
    img.save(HERE / "PLATE-DD-I-RUN-LENGTHS.png")
    print("PLATE-DD-I saved")


# ---------------- Plate DD-II ------------------------------------
def plate2():
    W, H = 1500, 820
    img = Image.new("RGB", (W, H), OBS)
    d = ImageDraw.Draw(img)
    d.text((60, 35), "PLATE DD-II — THE 37 OCCURRENCES BY LOGION",
           font=font(30, True), fill=GOLD)
    d.text((60, 80), "One column per logion (0-114). Bar height = EEEEEEEE windows whose first note "
                     "stands in that logion (37 total).",
           font=font(19), fill=GREY)
    occ = {int(k): v for k, v in S["occ_by_logion"].items()}
    kingdom = {97, 98, 106, 107, 108, 109}
    parable = {63, 65}
    x0, y0, x1, y1 = 80, 200, 1450, 620
    plotw = x1 - x0
    colw = plotw / 115
    unit = (y1 - y0) / 4.6
    for lg in range(115):
        x = x0 + lg * colw
        if lg in occ:
            c = occ[lg]
            col = GOLD if lg in kingdom else (GREEN if lg in parable else PURPLE_L)
            d.rectangle([x + 1, y1 - c * unit, x + colw - 1, y1], fill=col)
            d.text((x, y1 - c * unit - 26), str(c), font=font(16, True), fill=col)
            d.text((x - 2, y1 + 10), str(lg), font=font(13), fill=GREY)
        elif lg % 10 == 0:
            d.text((x - 2, y1 + 10), str(lg), font=font(13), fill=(110, 110, 120))
    d.line([(x0, y1), (x1, y1)], fill=GREY, width=2)
    # seam annotation: the 97/98 run of 15
    xa = x0 + 97 * colw
    xb = x0 + 99 * colw
    d.line([(xa, 168), (xb, 168)], fill=GOLD, width=3)
    d.text((xa - 700, 140), "ONE run of 15 crosses the 97/98 seam:",
           font=font(17, True), fill=GOLD)
    d.text((xa - 700, 186 - 74), "", font=font(17), fill=GOLD)
    ly = H - 150
    for i, (col, lab) in enumerate([
            (GOLD, "kingdom-parable frame logia"),
            (GREEN, "other parable (63, 65)"),
            (PURPLE_L, "saying / dialogue logia")]):
        x = 60 + (i % 2) * 720
        yy = ly + (i // 2) * 34
        d.rectangle([x, yy, x + 26, yy + 18], fill=col)
        d.text((x + 34, yy - 2), lab, font=font(16), fill=WHITE)
    d.text((60, H - 55), "Its 8 windows print as 97 x4 + 98 x4. 10 of the 17 maximal runs cross a logion boundary "
                         "(no separator note). Source: dd_battery.py.",
           font=font(16), fill=GREY)
    img.save(HERE / "PLATE-DD-II-LOGION-STRIP.png")
    print("PLATE-DD-II saved")


if __name__ == "__main__":
    plate1()
    plate2()
    print("93 — Live, Love, and let Love, Live.")
