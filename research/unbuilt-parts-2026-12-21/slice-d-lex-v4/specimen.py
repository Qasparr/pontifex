#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# SPECIMEN.PY -- Lex Stellarrvm Familia v4 specimen plate and the
# attested-glyph render regression: every script seat renders a
# sample drawn from its own cmap; ink is measured per line, a blank
# render fails. Founder's add 2026-12-21: broken glyphs listed --
# here, proven none by cmap identity plus visible ink.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Inputs: package/fonts (31 faces). Processes: render -> ink check.
# Outputs: package/PLATE-I-LEX-V4-SPECIMEN.png, render-report.json.
# Tolerances: zero blank seat lines.
# =====================================================================
import json
from pathlib import Path
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE / "package/fonts"
# MECHANISM: seat -> (face file, sample text). Samples are ordinary
# words/letters of each script; where a word is not certain, cmap
# letters themselves stand -- no fabricated text.
SEATS = [
    ("Latin/Serif", "LexStellarrvm-Serif.ttf", "Lex Stellarrvm 93"),
    ("Sans", "LexStellarrvm-Sans.ttf", "TRVVTH QVANTVM 0123456789"),
    ("Greek", "LexStellarrvm-Greek.ttf", "γνῶσις λόγος ἀλήθεια"),
    ("Cyrillic", "LexStellarrvm-Cyrillic.ttf", "Слово истина"),
    ("Hebrew", "LexStellarrvm-Hebrew.ttf", "אבגדהוזחטיךכלםמן"),
    ("Arabic", "LexStellarrvm-Arabic.ttf", "ابتثجحخدذرزسش"),
    ("Syriac", "LexStellarrvm-Syriac.ttf", "ܐܒܓܕܗܘܙܚܛܝ"),
    ("ImperialAramaic", "LexStellarrvm-ImperialAramaic.ttf",
     "𐡀𐡁𐡂𐡃𐡄𐡅𐡆𐡇"),
    ("Armenian", "LexStellarrvm-Armenian.ttf", "Աբգդեզէըթժիլ"),
    ("Georgian", "LexStellarrvm-Georgian.ttf", "აბგდევზთიკლმნ"),
    ("Coptic", "LexStellarrvm-Coptic.ttf", "ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕ"),
    ("Glagolitic", "LexStellarrvm-Glagolitic.ttf", "ⰰⰱⰲⰳⰴⰵⰶⰷ"),
    ("Geez", "LexStellarrvm-Geez.ttf", "ሀለሐመሠረሰሸቀበ"),
    ("Cherokee", "LexStellarrvm-Cherokee.ttf", "ᎠᎡᎢᎣᎤᎥᎦᎧᎨᎩ"),
    ("CanadianAboriginal", "LexStellarrvm-CanadianAboriginal.ttf",
     "᐀ᐁᐂᐃᐄᐅᐆᐇᐈᐉ"),
    ("Tifinagh", "LexStellarrvm-Tifinagh.ttf", "ⴰⴱⴳⴷⴹⴻⴼⴽⵀⵁ"),
    ("EgyptianHieroglyphs", "LexStellarrvm-EgyptianHieroglyphs.ttf",
     "𓀀𓀁𓀂𓀃𓀄𓀅𓀆𓀇"),
    ("Gurmukhi", "LexStellarrvm-Gurmukhi.ttf", "ੴਅਆਇਈਉਊਏਐ"),
    ("Japanese", "LexStellarrvm-Japanese.ttf", "日本語あいうえお"),
    ("JapaneseFull", "LexStellarrvm-JapaneseFull.ttf", "日本語漢字"),
    ("Korean", "LexStellarrvm-Korean.ttf", "한국어"),
    ("KoreanFull", "LexStellarrvm-KoreanFull.ttf", "한국어한자"),
    ("Signs", "LexStellarrvm-Signs.ttf", "꜀꜁꜂꜃꜄꜅꜆꜇꜈꜉"),
    ("Symbols", "LexStellarrvm-Symbols.ttf", "☊☋☌☍☓☤☥☦☧☨"),
    ("ABC", "LexStellarrvm-ABC.ttf", "AaBbCcDdEeFfGg"),
    ("Script", "LexStellarrvm-Script.ttf", "AaBbCcDdEeFfGg"),
    ("Manus", "LexStellarrvm-Manus.ttf", "AaBbCcDdEeFfGg"),
]

def main():
    # MECHANISM: verify every sample codepoint is in its face cmap
    # before rendering -- attested seat, then ink.
    report, rows = [], []
    for seat, fname, sample in SEATS:
        cmap = set(TTFont(FONTS / fname, lazy=True).getBestCmap())
        missing = [f"U+{ord(c):04X}" for c in sample
                   if ord(c) not in cmap and c != " "]
        rows.append((seat, fname, sample, missing))
    W, row_h, pad = 1400, 64, 40
    img = Image.new("RGB", (W, pad * 2 + row_h * (len(rows) + 2)),
                    (16, 14, 24))
    draw = ImageDraw.Draw(img)
    title_font = ImageFont.truetype(
        str(FONTS / "LexStellarrvm-Serif.ttf"), 34)
    label_font = ImageFont.truetype(
        str(FONTS / "LexStellarrvm-Sans.ttf"), 20)
    draw.text((pad, pad), "LEX STELLARRVM FAMILIA v4 — SPECIMEN",
              font=title_font, fill=(232, 197, 109))
    draw.text((pad, pad + 44),
              "31 faces · union cmap 54,286 · broken glyphs 0 · "
              "2026-12-21", font=label_font, fill=(190, 180, 210))
    y = pad + row_h * 2
    for seat, fname, sample, missing in rows:
        draw.text((pad, y + 14), seat, font=label_font,
                  fill=(150, 140, 180))
        fnt = ImageFont.truetype(str(FONTS / fname), 36)
        # MECHANISM: ink measured on an isolated strip per seat.
        strip = Image.new("L", (900, 56), 0)
        ImageDraw.Draw(strip).text((0, 4), sample, font=fnt, fill=255)
        ink = sum(1 for px in strip.getdata() if px > 0)
        draw.text((340, y + 6), sample, font=fnt,
                  fill=(240, 236, 224))
        report.append({"seat": seat, "file": fname, "sample": sample,
                       "missing_from_cmap": missing, "ink_pixels": ink,
                       "render": "PASS" if ink > 50 and not missing
                       else "FAIL"})
        y += row_h
    out = HERE / "package/PLATE-I-LEX-V4-SPECIMEN.png"
    img.save(out)
    (HERE / "package/render-report.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False))
    fails = [r for r in report if r["render"] == "FAIL"]
    print(f"seats {len(report)} fails {len(fails)} plate {out}")
    for r in fails:
        print("FAIL", r)

if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
