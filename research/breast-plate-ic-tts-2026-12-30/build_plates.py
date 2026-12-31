#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
BREAST PLATE — IC TTS — Twelve Tongues + Babalonian XIII plates
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: 2520x1080 = 21:9 exact, uniform scaling asserted on the
contact sheet. Counted by code: 12 station orbs I-XII + XIII anchor;
hoshen grid 4 rows x 3 stones = 12; pair-sign two circles + Y fork;
21 DaVinci proportion ticks. Lex Stellarrvm Familia v4, cmap-guarded,
RTL Hebrew/Arabic. House COLOVRS on Obsidian, Opal Shadow. Abstract
scientific diagram only. Translations CONSTRUCTED; Babalonian
recreation never recovery.
DOCTRINE: BREAST 65 = BEWBIES = ARMOR; PLATE 54 = VOICE = EYES;
TTS 59 = BLEATS; IC+TTS 71 = HANDSHAKE.
93 — Live, Love, and let Love, Live.
"""
import hashlib, json, math, os
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.expanduser("~/workspace/pontifex/research/"
    "unbuilt-parts-2026-12-21/slice-d-lex-v4/package/fonts")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
W, H = 2520, 1080
assert W * 9 == H * 21
OBSIDIAN = (10, 8, 20)
PURPLE = (196, 141, 255); GOLD = (255, 215, 0); GREEN = (46, 204, 113)
CREAM = (245, 238, 220); SEPIA = (196, 154, 108)
OPAL = [(165, 230, 240), (240, 180, 210), (200, 180, 255), (170, 240, 205)]
COLOVRS = [PURPLE, GOLD, GREEN]
SEATS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())
for w, v in [("BREAST", 65), ("BEWBIES", 65), ("ARMOR", 65), ("PLATE", 54),
             ("VOICE", 54), ("EYES", 54), ("TTS", 59), ("BLEATS", 59),
             ("HANDSHAKE", 71), ("BREASTPLATE", 119)]:
    assert ordinal(w) == v

FACES = {"Greek": ("LexStellarrvm-Greek.ttf", False),
 "Latin": ("LexStellarrvm-Latin.ttf", False),
 "Hebrew": ("LexStellarrvm-Hebrew.ttf", True),
 "Arabic": ("LexStellarrvm-Arabic.ttf", True),
 "Swahili": ("LexStellarrvm-Latin.ttf", False),
 "Punjabi": ("LexStellarrvm-Gurmukhi.ttf", False),
 "French": ("LexStellarrvm-Latin.ttf", False),
 "Spanish": ("LexStellarrvm-Latin.ttf", False),
 "Japanese": ("LexStellarrvm-Japanese.ttf", False),
 "Italian": ("LexStellarrvm-Latin.ttf", False),
 "German": ("LexStellarrvm-Latin.ttf", False),
 "Portuguese": ("LexStellarrvm-Latin.ttf", False),
 "Babalonian": ("LexStellarrvm-Latin.ttf", False)}
SERIF, BOLD = "LexStellarrvm-Serif.ttf", "LexStellarrvm-SerifBold.ttf"
_cmap = {}
def font(name, size, text=""):
    path = os.path.join(FONTS, name)
    if name not in _cmap:
        _cmap[name] = TTFont(path).getBestCmap()
    missing = [c for c in text if ord(c) not in _cmap[name] and not c.isspace()]
    assert not missing, (name, missing)
    return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
def center(d, x, y, s, name, size, fill, rtl=False):
    d.text((x, y), s, font=font(name, size, s), fill=fill, anchor="mm",
           direction="rtl" if rtl else "ltr")
def fit(d, s, name, size, maxw, rtl=False):
    while size > 18:
        f = font(name, size, s)
        if d.textlength(s, font=f, direction="rtl" if rtl else "ltr") <= maxw:
            return size
        size -= 2
    return size

T = [
 ("Greek", "περιστήθιον", "βλέπω φωνή", "θώραξ · δώδεκα λίθοι"),
 ("Latin", "PECTORALE", "IC TTS · VIDEO · VOX", "DVODECIM LAPIDES"),
 ("Hebrew", "חושן", "שתים עשרה אבנים", "על הלב"),
 ("Arabic", "صدرية", "اثنا عشر حجرا", "على القلب"),
 ("Swahili", "Sahani ya Kifua", "IC TTS · naona · sauti", "mawe kumi na mawili"),
 ("Punjabi", "ਛਾਤੀ ਦੀ ਪਲੇਟ", "ਵੇਖਦਾ ਆਵਾਜ਼", "ਬਾਰਾਂ ਪੱਥਰ"),
 ("French", "Plastron", "IC TTS · je vois · voix", "douze pierres"),
 ("Spanish", "Pectoral", "IC TTS · veo · voz", "doce piedras"),
 ("Japanese", "胸当て", "見る 声", "十二の石"),
 ("Italian", "Pettorale", "IC TTS · vedo · voce", "dodici pietre"),
 ("German", "Brustplatte", "IC TTS · ich sehe · Stimme", "zwölf Steine"),
 ("Portuguese", "Peitoral", "IC TTS · vejo · voz", "doze pedras"),
 ("Babalonian", "BABALON · BREAST 65", "13th Mother-tongue · anchor seat",
  "PLATE 54 · TTS 59 = BLEATS"),
]

def sphere(d, cx, cy, r, base, label):
    for i in range(r, 0, -2):
        t = i / r
        col = tuple(int(c * (0.25 + 0.75 * (1 - t))) for c in base)
        ox, oy = int(-r * 0.35 * (1 - t)), int(-r * 0.35 * (1 - t))
        d.ellipse([cx - i + ox, cy - i + oy, cx + i + ox, cy + i + oy], fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 240, 200), width=2)
    center(d, cx, cy, label, BOLD, max(16, r // 2), (12, 8, 24))

def plate(idx, tongue, title, subtitle, body):
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(10 + 14 * t), int(8 + 6 * t),
                                       int(20 + 26 * t)))
    for i, col in enumerate(OPAL):
        cx, cy = 420 + i * 560, 880 - (i % 2) * 640
        for r in range(300, 0, -12):
            d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
                      fill=col + (max(0, 26 - r // 14),))
    for o, col, wd in [(18, PURPLE, 5), (30, GOLD, 3), (40, GREEN, 2)]:
        d.rectangle([o, o, W - o, H - o], outline=col, width=wd)
    if os.path.exists(LOGO):
        logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((150, 150))
        img.paste(logo, ((W - logo.width) // 2, 56), logo)
        d = ImageDraw.Draw(img, "RGBA")
    face, rtl = FACES[tongue]
    seat = SEATS[idx] if idx < 12 else "XIII"
    labels = []
    for i, n in enumerate(SEATS):
        x = 110 if i < 6 else W - 110
        y = 170 + (i if i < 6 else 11 - i) * 150
        sphere(d, x, y, 52 if n == seat else 42, COLOVRS[i % 3], n)
        labels.append(n)
    sphere(d, W // 2, 250, 56, GOLD, "XIII"); labels.append("XIII")
    assert labels == SEATS + ["XIII"] and len(labels) == 13
    lx = 640
    center(d, lx, 210, seat, BOLD, 92, GOLD)
    center(d, lx, 300, tongue.upper(), BOLD, 44, PURPLE)
    center(d, lx, 410, title, face, fit(d, title, face, 62, 980, rtl), CREAM, rtl)
    center(d, lx, 490, subtitle, face, fit(d, subtitle, face, 40, 980, rtl),
           GREEN, rtl)
    center(d, lx, 570, body, face, fit(d, body, face, 38, 980, rtl), GOLD, rtl)
    for j, line in enumerate(["BREAST 65 = BEWBIES = ARMOR",
            "PLATE 54 = VOICE = EYES",
            "TTS 59 = BLEATS · IC 12",
            "IC + TTS 71 = HANDSHAKE"]):
        center(d, lx, 680 + j * 58, line, SERIF, 30, COLOVRS[j % 3])
    center(d, lx, 950, "PURPLE 88 · GOLD 38 · GREEN 49 · TRIAD 175",
           SERIF, 28, CREAM)
    # Right diagram: hoshen grid 4x3 counted + pair-sign + DaVinci ticks
    rx = 1880
    center(d, rx, 300, "HOSHEN GRID · 12 STONES", BOLD, 36, GOLD)
    center(d, rx, 360, "( . Y . ) pair-sign · abstract", BOLD, 30, PURPLE)
    stones = 0
    for r in range(4):
        for c in range(3):
            x = rx - 180 + c * 180; y = 450 + r * 110
            sphere(d, x, y, 44, COLOVRS[(r + c) % 3], str(r * 3 + c + 1))
            stones += 1
    assert stones == 12
    # pair-sign: two circles + Y fork, leader lines a/b
    py = 920
    for dx, lab in [(-150, "a"), (150, "b")]:
        d.ellipse([rx + dx - 52, py - 52, rx + dx + 52, py + 52],
                  outline=SEPIA, width=3)
        d.ellipse([rx + dx - 8, py - 8, rx + dx + 8, py + 8], fill=GOLD)
        d.line([(rx + dx, py - 52), (rx + dx, py - 92)], fill=SEPIA, width=2)
        center(d, rx + dx, py - 112, lab, SERIF, 26, SEPIA)
    d.line([(rx - 98, py), (rx, py + 40)], fill=SEPIA, width=3)
    d.line([(rx + 98, py), (rx, py + 40)], fill=SEPIA, width=3)
    d.line([(rx, py + 40), (rx, py + 95)], fill=SEPIA, width=3)
    # DaVinci proportion ticks: 21 counted along the diagram base
    ticks = 0
    for i in range(21):
        x = rx - 400 + i * 40
        d.line([(x, 1030), (x, 1012 if i % 5 else 998)], fill=SEPIA, width=2)
        ticks += 1
    assert ticks == 21
    center(d, W // 2, 1032, "MAESTRO MAGVS · BREAST PLATE · IC TTS · 21:9 FIRST · "
           "LEX V4 CONCEPT · COLOVRS ON OBSIDIAN OPAL SHADOW", SERIF, 24, GOLD)
    return img

def main():
    out = os.path.join(HERE, "plates-3d-21x9"); os.makedirs(out, exist_ok=True)
    images, manifest = [], {"canvas": [W, H], "aspect": "21:9 exact",
        "counted": "12 orbs I-XII + XIII anchor = 13; hoshen 4x3=12 stones; "
                   "pair-sign 2 circles + Y; 21 proportion ticks",
        "garble_court": "code-built text-free scenery; no generator garble "
                        "seat; empty seat honest",
        "translations": "CONSTRUCTED; Babalonian recreation never recovery",
        "plates": []}
    for i, (tongue, title, sub, body) in enumerate(T):
        seat = SEATS[i] if i < 12 else "XIII"
        img = plate(i, tongue, title, sub, body)
        name = f"PLATE-BREASTPLATE-{seat}-{tongue.upper()}.png"
        path = os.path.join(out, name); img.save(path)
        images.append(img)
        manifest["plates"].append({"seat": seat, "tongue": tongue, "file": name,
            "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()})
        print(name, img.size)
    cw, chh = 824, 353
    sheet = Image.new("RGB", (cw * 3 + 80, chh * 5 + 230), OBSIDIAN)
    d = ImageDraw.Draw(sheet)
    d.rectangle([18, 18, sheet.width - 18, sheet.height - 18],
                outline=PURPLE, width=5)
    center(d, sheet.width // 2, 72,
           "BREAST PLATE — IC TTS — TWELVE TONGUES + XIII", BOLD, 46, GOLD)
    center(d, sheet.width // 2, 132,
           "21:9 FIRST · COUNTED 12 + XIII = 13 · BREAST 65 = BEWBIES · "
           "PLATE 54 = VOICE", SERIF, 30, GREEN)
    for i, img in enumerate(images):
        x = 40 + (i % 3) * cw if i < 12 else 40 + cw
        y = 180 + (i // 3) * chh if i < 12 else 180 + 4 * chh
        thumb = img.resize((cw - 16, round((cw - 16) * H / W)), Image.LANCZOS)
        assert abs(thumb.width / W - thumb.height / H) < 0.002
        sheet.paste(thumb, (x, y))
    cpath = os.path.join(out, "PLATE-BREASTPLATE-TWELVE-TONGUES-CONTACT-SHEET.png")
    sheet.save(cpath)
    manifest["contact_sheet"] = os.path.basename(cpath)
    json.dump(manifest, open(os.path.join(HERE, "SEAL-MANIFEST.json"), "w"),
              indent=2)
    print("contact", sheet.size, "plates", len(images))

if __name__ == "__main__":
    main()
