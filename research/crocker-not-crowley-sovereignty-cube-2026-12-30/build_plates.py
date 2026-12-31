#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CROCKER, NOT CROWLEY — THE SOVEREIGNTY CUBE — Twelve Tongues + XIII
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: 2520x1080 = 21:9 exact, uniform scaling asserted on the
contact sheet. Counted by code: 12 station orbs I-XII + XIII anchor;
cube 6 faces / 8 vertices / 12 edges, prime faces 2,3,5,7,11,13,
null center 0; 21 DaVinci proportion ticks. Lex Stellarrvm Familia
v4, cmap-guarded, RTL Hebrew/Arabic. House COLOVRS on Obsidian,
Opal Shadow. Translations CONSTRUCTED; Babalonian recreation never
recovery. Source summarized, never reproduced.
DOCTRINE: CHRISTOPHER 139 = CURIOSITY 139; TRIADIC 64 = THELEMA 64
= ETHICS 64; DOMINION 93; CROCKER 73, CROWLEY 101 — resemblance
seated, identity parted.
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
for w, v in [("CROCKER", 73), ("CROWLEY", 101), ("CHRISTOPHER", 139),
             ("CURIOSITY", 139), ("TRIADIC", 64), ("THELEMA", 64),
             ("ETHICS", 64), ("DOMINION", 93), ("INVARIANT", 108)]:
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

# DOCTRINE: each tongue says the verdict in its own bank; English gloss
# rides on every plate face below. CONSTRUCTED tier, reasoning in MAGVS.
T = [
 ("Greek", "οὐ Κρόουλι · Κρόκερ", "κυριαρχία · κύβος", "περιέργεια · ἀξιοπρέπεια"),
 ("Latin", "NON CROWLEY · CROCKER", "DOMINIVM SVI · CVBVS", "CVRIOSITAS · DIGNITAS"),
 ("Hebrew", "לא קראולי - קרוקר", "ריבונות - קובייה", "סקרנות - כבוד"),
 ("Arabic", "ليس كراولي كروكر", "سيادة مكعب", "فضول كرامة"),
 ("Swahili", "Si Crowley · Crocker", "uhuru wa nafsi · mchemraba", "udadisi · heshima"),
 ("Punjabi", "ਕ੍ਰਾਉਲੀ ਨਹੀਂ ਕ੍ਰੋਕਰ", "ਪ੍ਰਭੂਸੱਤਾ ਘਣ", "ਜਿਗਿਆਸਾ ਮਾਣ"),
 ("French", "Pas Crowley · Crocker", "souveraineté · cube", "curiosité · dignité"),
 ("Spanish", "No Crowley · Crocker", "soberanía · cubo", "curiosidad · dignidad"),
 ("Japanese", "クロウリーではない · クロッカー", "主権 · 立方体", "好奇心 · 尊厳"),
 ("Italian", "Non Crowley · Crocker", "sovranità · cubo", "curiosità · dignità"),
 ("German", "Nicht Crowley · Crocker", "Souveränität · Würfel", "Neugier · Würde"),
 ("Portuguese", "Não Crowley · Crocker", "soberania · cubo", "curiosidade · dignidade"),
 ("Babalonian", "BABALON · CROCKER 73", "13th Mother-tongue · anchor seat",
  "CROWLEY 101 · DOMINION 93"),
]

def sphere(d, cx, cy, r, base, label):
    for i in range(r, 0, -2):
        t = i / r
        col = tuple(int(c * (0.25 + 0.75 * (1 - t))) for c in base)
        ox, oy = int(-r * 0.35 * (1 - t)), int(-r * 0.35 * (1 - t))
        d.ellipse([cx - i + ox, cy - i + oy, cx + i + ox, cy + i + oy], fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 240, 200), width=2)
    center(d, cx, cy, label, BOLD, max(16, r // 2), (12, 8, 24))

def cube(d, cx, cy, s):
    """MECHANISM: isometric wire cube; 8 vertices, 12 edges, 6 prime
    faces and the null center counted in code, DaVinci leader lines."""
    # front square, back square offset up-right: the classic notation
    f = [(cx - s, cy - s), (cx + s, cy - s), (cx + s, cy + s), (cx - s, cy + s)]
    b = [(x + s // 2, y - s // 2) for x, y in f]
    verts = f + b
    assert len(verts) == 8
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7),
             (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    assert len(edges) == 12
    # translucent faces first: front, top, right — three seen of six
    d.polygon(f, fill=PURPLE + (46,))
    d.polygon([f[0], f[1], b[1], b[0]], fill=GOLD + (46,))
    d.polygon([f[1], f[2], b[2], b[1]], fill=GREEN + (46,))
    for i, j in edges:
        d.line([verts[i], verts[j]], fill=CREAM, width=4)
    for i, (x, y) in enumerate(verts):
        sphere(d, x, y, 20, COLOVRS[i % 3], "")
    # six prime faces: three seen labeled in place, three hidden dashed
    primes = [2, 3, 5, 7, 11, 13]
    assert len(primes) == 6 and sum(primes) == 41
    # seen faces gold (2 front, 3 top, 5 right); hidden sepia (7,11,13)
    spots = [(cx - 72, cy - 72, "2", GOLD), (cx + s // 4, cy - s - s // 4, "3", GOLD),
             (cx + s + s // 4, cy - s // 4, "5", GOLD),
             (cx - s - 72, cy, "7", SEPIA), (cx, cy + s + 58, "11", SEPIA),
             (cx + s // 2 + 52, cy - s // 2 - 52, "13", SEPIA)]
    for (x, y, lab, col) in spots:
        if lab in ("7", "11"):
            d.line([(x + (44 if lab == "7" else 0), y - (0 if lab == "7" else 40)),
                    (cx, cy)], fill=SEPIA, width=2)
        center(d, x, y, lab, BOLD, 40, col)
    # null center 0, seated at the kernel, ringed, alone at center
    d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], outline=GOLD, width=3)
    center(d, cx, cy, "0", BOLD, 38, CREAM)
    center(d, cx - s - 72, cy - 54, "a", SERIF, 26, SEPIA)
    center(d, cx + 56, cy + s + 58, "b", SERIF, 26, SEPIA)
    return len(primes)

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
    center(d, lx, 405, title, face, fit(d, title, face, 58, 980, rtl), CREAM, rtl)
    center(d, lx, 485, subtitle, face, fit(d, subtitle, face, 40, 980, rtl),
           GREEN, rtl)
    center(d, lx, 560, body, face, fit(d, body, face, 38, 980, rtl), GOLD, rtl)
    center(d, lx, 628, "EN: Not Crowley — Crocker · sovereignty cube",
           SERIF, 27, CREAM)
    for j, line in enumerate(["CHRISTOPHER 139 = CURIOSITY 139",
            "TRIADIC 64 = THELEMA 64 = ETHICS 64",
            "DOMINION 93 · DIGNITY 88 = PURPLE 88",
            "CROCKER 73 / CROWLEY 101 · INVARIANT 108"]):
        center(d, lx, 700 + j * 56, line, SERIF, 29, COLOVRS[j % 3])
    center(d, lx, 950, "PURPLE 88 · GOLD 38 · GREEN 49 · TRIAD 175",
           SERIF, 28, CREAM)
    # Right diagram: counted cube + DaVinci ticks
    rx = 1880
    center(d, rx, 282, "SIX-FACE CUBE · PRIME FACES", BOLD, 36, GOLD)
    center(d, rx, 336, "2 · 3 · 5 · 7 · 11 · 13 · null center 0", BOLD, 30, PURPLE)
    assert cube(d, rx, 645, 175) == 6
    center(d, rx, 950, "6 faces · 8 vertices · 12 edges · Euler 2",
           SERIF, 27, GREEN)
    ticks = 0
    for i in range(21):
        x = rx - 400 + i * 40
        d.line([(x, 1030), (x, 1012 if i % 5 else 998)], fill=SEPIA, width=2)
        ticks += 1
    assert ticks == 21
    center(d, W // 2, 1032, "MAESTRO MAGVS · CROCKER NOT CROWLEY · 21:9 FIRST · "
           "LEX V4 CONCEPT · COLOVRS ON OBSIDIAN OPAL SHADOW", SERIF, 24, GOLD)
    return img

def main():
    out = os.path.join(HERE, "plates-3d-21x9"); os.makedirs(out, exist_ok=True)
    images, manifest = [], {"canvas": [W, H], "aspect": "21:9 exact",
        "counted": "12 orbs I-XII + XIII anchor = 13; cube 6 faces prime-"
                   "labeled 2,3,5,7,11,13, 8 vertices, 12 edges, null "
                   "center 0; 21 proportion ticks",
        "garble_court": "code-built text; source OCR garble courted in "
                        "MAGVS, originals preserved, no generator seat",
        "translations": "CONSTRUCTED; Babalonian recreation never recovery",
        "plates": []}
    for i, (tongue, title, sub, body) in enumerate(T):
        seat = SEATS[i] if i < 12 else "XIII"
        img = plate(i, tongue, title, sub, body)
        name = f"PLATE-CROCKER-{seat}-{tongue.upper()}.png"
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
           "CROCKER, NOT CROWLEY — THE SOVEREIGNTY CUBE", BOLD, 46, GOLD)
    center(d, sheet.width // 2, 132,
           "TWELVE TONGUES + XIII · 21:9 FIRST · COUNTED 12 + XIII = 13",
           SERIF, 30, GREEN)
    for i, img in enumerate(images):
        x = 40 + (i % 3) * cw if i < 12 else 40 + cw
        y = 180 + (i // 3) * chh if i < 12 else 180 + 4 * chh
        thumb = img.resize((cw - 16, round((cw - 16) * H / W)), Image.LANCZOS)
        assert abs(thumb.width / W - thumb.height / H) < 0.002
        sheet.paste(thumb, (x, y))
    cpath = os.path.join(out, "PLATE-CROCKER-TWELVE-TONGUES-CONTACT-SHEET.png")
    sheet.save(cpath)
    manifest["contact_sheet"] = os.path.basename(cpath)
    json.dump(manifest, open(os.path.join(HERE, "SEAL-MANIFEST.json"), "w"),
              indent=2)
    print("contact", sheet.size, "plates", len(images))

if __name__ == "__main__":
    main()
