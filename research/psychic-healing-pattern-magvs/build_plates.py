#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# BUILD_PLATES.PY — house-drawn plates for THE PSYCHIC HEALING
# PATTERN MAGVS. No plate of the source post is copied; the triad,
# the provenance chain, and the weighing are drawn from the record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: PIL drawing on parchment ground, serif type, ruled
frames. DOCTRINE: plates carry reasoning on their face — values with
their seats, provenance with its dates, flank never rounded."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PLATES = HERE / "plates"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
BG, INK, GOLD = (244, 238, 224), (38, 32, 24), (150, 116, 44)

def font(size, bold=False):
    return ImageFont.truetype(SERIF_B if bold else SERIF, size)

def canvas(title, subtitle):
    img = Image.new("RGB", (1200, 850), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([30, 30, 1170, 820], outline=GOLD, width=3)
    d.rectangle([44, 44, 1156, 806], outline=INK, width=1)
    d.text((600, 95), title, font=font(44, True), fill=INK, anchor="mm")
    d.text((600, 150), subtitle, font=font(26), fill=INK, anchor="mm")
    d.text((600, 775), "Flagpole of Claim and Coinage reserved — ARR, Without Prejudice",
           font=font(20), fill=INK, anchor="mm")
    return img, d

# Plate I — the triad triangle
img, d = canvas("PLATE I — THE TRIAD", "Desire · Image · Concentration — Lesson XX, 1916")
pts = [(600, 250), (330, 620), (870, 620)]
d.polygon(pts, outline=INK, width=3)
for (x, y), label, val in zip(pts, ["DESIRE", "IMAGE", "CONCENTRATION"], ["60", "35", "151"]):
    d.ellipse([x-135, y-52, x+135, y+52], fill=BG, outline=GOLD, width=3)
    d.text((x, y-14), label, font=font(27, True), fill=INK, anchor="mm")
    d.text((x, y+22), val, font=font(24), fill=INK, anchor="mm")
d.text((600, 500), "246 entire", font=font(30, True), fill=INK, anchor="mm")
d.text((600, 545), "force · direction · focus", font=font(24), fill=INK, anchor="mm")
img.save(PLATES / "PLATE-I-THE-TRIAD.png")

# Plate II — provenance chain
img, d = canvas("PLATE II — PROVENANCE CHAIN", "1916 lesson to 2026 plate, seats printed")
rows = [("1916", "Panchadasi, Clairvoyance and Occult Powers, Lesson XX"),
        ("1916+", "in print; public-domain libraries; Weiser reissue 2011"),
        ("2026", "Madalina666 numbered plates 08/09 — paraphrase, slogans, art"),
        ("2026", "sales frame: buried/burned papers — FAILS for the book"),
        ("gate", "44-page document NOT-SEATED; identity NOT-SEATED")]
y = 260
for when, what in rows:
    d.text((180, y), when, font=font(28, True), fill=INK, anchor="mm")
    d.text((700, y), what, font=font(25), fill=INK, anchor="mm")
    d.line([120, y+42, 1080, y+42], fill=GOLD, width=1)
    y += 95
img.save(PLATES / "PLATE-II-PROVENANCE-CHAIN.png")

# Plate III — the weighing
img, d = canvas("PLATE III — THE WEIGHING", "English ordinal, correspondence tier")
bars = [("PATTERN", 94), ("INTENTION", 120), ("BLUEPRINT", 117),
        ("PSYCHIC", 83), ("ASTRAL", 71), ("SECRET", 70),
        ("HEALING = WILL = LIGHT", 56), ("FAITH", 44)]
y = 240
for label, val in bars:
    d.text((420, y), label, font=font(24), fill=INK, anchor="rm")
    d.rectangle([440, y-16, 440 + val*4, y+16], fill=GOLD)
    d.text((455 + val*4, y), str(val), font=font(24, True), fill=INK, anchor="lm")
    y += 62
d.line([440+93*4, 215, 440+93*4, 720], fill=(160, 40, 40), width=2)
d.text((440+93*4, 205), "93", font=font(22, True), fill=(160, 40, 40), anchor="mm")
d.text((600, 735), "PATTERN 94 — flank printed, never rounded", font=font(23), fill=INK, anchor="mm")
img.save(PLATES / "PLATE-III-THE-WEIGHING.png")
print("plates drawn: 3")
