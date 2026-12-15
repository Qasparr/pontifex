#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "What made the joke is precisely what the transform
# dismantles first." — THE MIRROR-PHONETICS SEAT, §IV (2026-12-14).
#
# BUILD_PLATES.PY — house-drawn plates for THE MIRROR-PHONETICS
# MAGVS (founder order 2026-12-14 14:05 EST): Plate I the mirror
# frame, Plate II transform-destruction, Plate III the weighing.
# Every number drawn is read from results.json / the seat; nothing
# is re-measured here and nothing is invented for the drawing.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: three SVG plates emitted from seated data only —
frame seats, denunciation pairs, ordinal weights. DOCTRINE: a
plate is a drawing of the record, never a second record; where
the record parts (MI'KMAQ pronunciation), the plate prints the
parting rather than harmonizing it away."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLATES = HERE / "plates"
RESULTS = json.loads((HERE / "results.json").read_text(encoding="utf-8"))

INK = "#1a1a2e"
GOLD = "#b8860b"
PAPER = "#f7f2e7"
RED = "#8b1a1a"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def plate(title: str, subtitle: str, body: str, h: int = 620) -> str:
    """MECHANISM: common plate dress. DOCTRINE: Flagpole footer on
    every plate; the mark travels with the drawing."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}">
<rect width="900" height="{h}" fill="{PAPER}"/>
<rect x="18" y="18" width="864" height="{h-36}" fill="none" stroke="{GOLD}" stroke-width="2"/>
<text x="450" y="64" text-anchor="middle" font-family="serif" font-size="30" font-weight="bold" fill="{INK}">{esc(title)}</text>
<text x="450" y="94" text-anchor="middle" font-family="serif" font-size="16" font-style="italic" fill="{INK}">{esc(subtitle)}</text>
{body}
<text x="450" y="{h-34}" text-anchor="middle" font-family="serif" font-size="12" fill="{INK}">Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice</text>
</svg>
"""


def txt(x, y, s, size=20, anchor="middle", fill=INK, bold=False, italic=False):
    w = ' font-weight="bold"' if bold else ""
    i = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="serif" '
            f'font-size="{size}" fill="{fill}"{w}{i}>{esc(s)}</text>')


def plate_one() -> str:
    """Plate I — the mirror frame: kV.kV held, MI'KMAQ parted."""
    b = []
    # two mirror drums
    for cx, word, ipa, v in [(270, "CUCKOO", "/ˈkʊk.uː/", "ʊ · uː"),
                              (630, "COCOA", "/ˈkoʊ.koʊ/", "oʊ · oʊ")]:
        b.append(f'<circle cx="{cx}" cy="250" r="105" fill="none" stroke="{INK}" stroke-width="2"/>')
        b.append(txt(cx, 215, word, 30, bold=True))
        b.append(txt(cx, 250, ipa, 20))
        b.append(txt(cx, 290, "k V . k V", 24, fill=GOLD, bold=True))
        b.append(txt(cx, 322, v, 17, italic=True))
    b.append(txt(450, 258, "⟷", 34, fill=GOLD, bold=True))
    b.append(txt(450, 400, "one frame entire — the vowel office traded, the consonant architecture identical", 16, italic=True))
    b.append(txt(450, 452, "MI'KMAQ  /ˈmiːɡəˌmɑː/  —  m-ɡ-m, no kV.kV, no reduplication", 20, fill=RED, bold=True))
    b.append(txt(450, 486, "\"MI KMAQ\" split spelling manufactures the two-beat hard-k shape", 16, italic=True))
    b.append(txt(450, 524, "ZERO POINT: the mirror holds in the orthographic frame, parts at the pronunciation", 15, bold=True))
    # Marked revision 2026-12-15: founder's OU argument courted, founder correct.
    b.append(txt(450, 556, "CORRECTION (2026-12-15): ou is seated — ou·ou, the O→U trajectory seated twice", 14, fill=RED, bold=True))
    b.append(txt(450, 578, "OU = OV under inscriptional law (36→37) · OV = COCOA = GLIDE 37 exact", 14, italic=True))
    return plate("PLATE I — THE MIRROR FRAME",
                 "kV.kV reduplication, and where it parts", "\n".join(b), h=660)


def plate_two() -> str:
    """Plate II — transform-destruction: denunciation pairs."""
    b = [txt(450, 140, "DENUNCIATION (Pig Latin calibration instrument, unmodified)", 15, bold=True)]
    y = 195
    for row in RESULTS["set"]:
        b.append(txt(300, y, row["term"], 22, anchor="end", bold=True))
        b.append(txt(450, y, "→", 22, fill=GOLD, bold=True))
        b.append(txt(600, y, row["denunciation"], 22, anchor="start"))
        y += 52
    b.append(txt(450, y + 8, "initial letter changed 6/6 · kV.kV drum broken in every transform", 16, italic=True))
    b.append(txt(450, y + 40, "apostrophe seat survives 0/1 — the mark that made the name correct is destroyed", 16, fill=RED, italic=True))
    return plate("PLATE II — TRANSFORM-DESTRUCTION",
                 "what the denunciation distinguishes, and what it pays", "\n".join(b), h=660)


def plate_three() -> str:
    """Plate III — the weighing: ordinal bank, tiers printed."""
    rows = [("CUCKOO", 68, "DERIVED — English ordinal, native bank"),
            ("PUFFS", 68, "DERIVED — bird and puffs weigh equal; correspondence"),
            ("MI'KMAQ / MI KMAQ", 64, "CONSTRUCTED — bridge; split invisible to the bank"),
            ("COCOA", 37, "DERIVED"),
            ("CACAO", 23, "DERIVED — elder form weighs least")]
    b = []
    y = 185
    for term, val, note in rows:
        b.append(txt(330, y, term, 21, anchor="end", bold=True))
        # bar scaled to 93 seat for honest proportion
        w = int(val / 93 * 300)
        b.append(f'<rect x="360" y="{y-17}" width="{w}" height="20" fill="{GOLD}" opacity="0.75"/>')
        b.append(txt(360 + w + 14, y, str(val), 21, anchor="start", bold=True))
        b.append(txt(450, y + 26, note, 13.5, italic=True))
        y += 72
    b.append(f'<line x1="{360+300}" y1="150" x2="{360+300}" y2="{y-40}" stroke="{RED}" stroke-dasharray="5,4"/>')
    b.append(txt(360 + 300, 140, "93", 16, fill=RED, bold=True))
    b.append(txt(450, y + 6, "no 93 seat; none manufactured — apostrophe and space weigh nothing", 15, italic=True))
    return plate("PLATE III — THE WEIGHING",
                 "English ordinal bank, tiers printed, reasoning inline in the text", "\n".join(b), h=680)


def png_twins() -> None:
    """MECHANISM: PIL raster twins for PDF embedding (no SVG
    rasterizer on this host); same seated data, same dress.
    DOCTRINE: twin, not replacement — SVG remains of record."""
    from PIL import Image, ImageDraw, ImageFont

    F = "/usr/share/fonts/truetype/noto/NotoSerif-%s.ttf"
    def font(style="Regular", size=30):
        return ImageFont.truetype(F % style, size)

    ink, gold, paper, red = (26, 26, 46), (184, 134, 11), (247, 242, 231), (139, 26, 26)
    W = 1350

    def canvas(h, title, subtitle):
        img = Image.new("RGB", (W, h), paper)
        d = ImageDraw.Draw(img)
        d.rectangle([27, 27, W - 27, h - 27], outline=gold, width=3)
        d.text((W // 2, 70), title, font=font("Bold", 44), fill=ink, anchor="mm")
        d.text((W // 2, 128), subtitle, font=font("Italic", 25), fill=ink, anchor="mm")
        d.text((W // 2, h - 52),
               "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
               "All Rights Reserved, Without Prejudice",
               font=font("Regular", 18), fill=ink, anchor="mm")
        return img, d

    # Plate I
    img, d = canvas(990, "PLATE I — THE MIRROR FRAME",
                    "kV.kV reduplication, and where it parts")
    for cx, word, ipa, v in [(405, "CUCKOO", "/ˈkʊk.uː/", "ʊ · uː"),
                              (945, "COCOA", "/ˈkoʊ.koʊ/", "oʊ · oʊ")]:
        d.ellipse([cx - 158, 217, cx + 158, 533], outline=ink, width=3)
        d.text((cx, 315), word, font=font("Bold", 46), fill=ink, anchor="mm")
        d.text((cx, 375), ipa, font=font("Regular", 32), fill=ink, anchor="mm")
        d.text((cx, 435), "k V . k V", font=font("Bold", 38), fill=gold, anchor="mm")
        d.text((cx, 483), v, font=font("Italic", 27), fill=ink, anchor="mm")
    d.text((W // 2, 375), "<->", font=font("Bold", 40), fill=gold, anchor="mm")
    d.text((W // 2, 600), "one frame entire — the vowel office traded, the consonant architecture identical",
           font=font("Italic", 24), fill=ink, anchor="mm")
    d.text((W // 2, 678), "MI'KMAQ  /ˈmiːɡəˌmɑː/  —  m-ɡ-m, no kV.kV, no reduplication",
           font=font("Bold", 30), fill=red, anchor="mm")
    d.text((W // 2, 729), "\"MI KMAQ\" split spelling manufactures the two-beat hard-k shape",
           font=font("Italic", 24), fill=ink, anchor="mm")
    d.text((W // 2, 786), "ZERO POINT: the mirror holds in the orthographic frame, parts at the pronunciation",
           font=font("Bold", 22), fill=ink, anchor="mm")
    # Marked revision 2026-12-15: founder's OU argument courted, founder correct.
    d.text((W // 2, 834), "CORRECTION (2026-12-15): ou is seated — ou·ou, the O->U trajectory seated twice",
           font=font("Bold", 21), fill=red, anchor="mm")
    d.text((W // 2, 868), "OU = OV under inscriptional law (36->37) · OV = COCOA = GLIDE 37 exact",
           font=font("Italic", 21), fill=ink, anchor="mm")
    img.save(PLATES / "PLATE-I-MIRROR-FRAME.png")

    # Plate II
    img, d = canvas(990, "PLATE II — TRANSFORM-DESTRUCTION",
                    "what the denunciation distinguishes, and what it pays")
    d.text((W // 2, 195), "DENUNCIATION (Pig Latin calibration instrument, unmodified)",
           font=font("Bold", 23), fill=ink, anchor="mm")
    y = 278
    for row in RESULTS["set"]:
        d.text((450, y), row["term"], font=font("Bold", 34), fill=ink, anchor="rm")
        d.text((W // 2, y), "->", font=font("Bold", 34), fill=gold, anchor="mm")
        d.text((900, y), row["denunciation"], font=font("Regular", 34), fill=ink, anchor="lm")
        y += 78
    d.text((W // 2, y + 12), "initial letter changed 6/6 · kV.kV drum broken in every transform",
           font=font("Italic", 24), fill=ink, anchor="mm")
    d.text((W // 2, y + 60), "apostrophe seat survives 0/1 — the mark that made the name correct is destroyed",
           font=font("Italic", 24), fill=red, anchor="mm")
    img.save(PLATES / "PLATE-II-TRANSFORM-DESTRUCTION.png")

    # Plate III
    img, d = canvas(1020, "PLATE III — THE WEIGHING",
                    "English ordinal bank, tiers printed, reasoning inline in the text")
    rows = [("CUCKOO", 68, "DERIVED — English ordinal, native bank"),
            ("PUFFS", 68, "DERIVED — bird and puffs weigh equal; correspondence"),
            ("MI'KMAQ / MI KMAQ", 64, "CONSTRUCTED — bridge; split invisible to the bank"),
            ("COCOA", 37, "DERIVED"),
            ("CACAO", 23, "DERIVED — elder form weighs least")]
    y = 268
    for term, val, note in rows:
        d.text((495, y), term, font=font("Bold", 32), fill=ink, anchor="rm")
        w = int(val / 93 * 450)
        d.rectangle([540, y - 16, 540 + w, y + 16], fill=(212, 175, 55))
        d.text((540 + w + 18, y), str(val), font=font("Bold", 32), fill=ink, anchor="lm")
        d.text((W // 2, y + 42), note, font=font("Italic", 20), fill=ink, anchor="mm")
        y += 108
    d.line([990, 215, 990, y - 60], fill=red, width=2)
    d.text((990, 195), "93", font=font("Bold", 25), fill=red, anchor="mm")
    d.text((W // 2, y + 9), "no 93 seat; none manufactured — apostrophe and space weigh nothing",
           font=font("Italic", 23), fill=ink, anchor="mm")
    img.save(PLATES / "PLATE-III-THE-WEIGHING.png")
    print("wrote PNG twins")


def main() -> None:
    PLATES.mkdir(exist_ok=True)
    for name, svg in [("PLATE-I-MIRROR-FRAME.svg", plate_one()),
                      ("PLATE-II-TRANSFORM-DESTRUCTION.svg", plate_two()),
                      ("PLATE-III-THE-WEIGHING.svg", plate_three())]:
        (PLATES / name).write_text(svg, encoding="utf-8")
        print("wrote", PLATES / name)
    png_twins()


# Method of Science. Aim of Religion.
if __name__ == "__main__":
    main()
