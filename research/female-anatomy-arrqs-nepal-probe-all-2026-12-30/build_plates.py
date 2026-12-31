#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
PROBE ALL — FEMALE ANATOMY · ARRQS · NEPAL — 3D plates, DaVinci notations
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

MECHANISM: canvas 2520x1080 = 21:9 exact, uniform scaling asserted.
Counted by code: 12 station orbs I-XII + XIII anchor = 13; twin
wells 7+7; DaVinci notation layer — proportion circle + square,
golden-section navel line, measurement ticks, leader-line callouts
with lettered seats a-e — drawn as code geometry, never generator
text. 3D seat: shaded spheres, extruded Himalaya ridge with light
face/shadow face, vesica (two arcs) as abstract anatomy sign,
uterus schematic as abstract pear + twin arcs (scientific diagram,
no explicit depiction). Lex Stellarrvm Familia v4, cmap-guarded,
RTL Hebrew/Arabic. House COLOVRS on Obsidian, Opal Shadow.
Translations CONSTRUCTED; Babalonian recreation never recovery.
DOCTRINE: ARRQS 73 = GODDESS = KUMARI; ANATOMY 89 = OVARIES =
SAGARMATHA; KATHMANDU 93; FEMALE 42 = NEER; BREAST 65 = BEWBIES.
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
CREAM = (245, 238, 220); SEPIA = (214, 178, 128)
OPAL = [(165,230,240),(240,180,210),(200,180,255),(170,240,205)]
COLOVRS = [PURPLE, GOLD, GREEN]
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
ANIMA = [2,1,1,1,2,2,3]; ANIMVS = [3,2,2,1,1,1,2]

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
for w, v in [("ARRQS",73),("GODDESS",73),("KUMARI",73),("ANATOMY",89),
             ("SAGARMATHA",89),("KATHMANDU",93),("FEMALE",42),
             ("BREAST",65),("BEWBIES",65),("NEPAL",48),("YONI",63),
             ("UTERUS",104),("STUPA",77),("AXONEME",77)]:
    assert ordinal(w) == v

FACES = {"Greek":("LexStellarrvm-Greek.ttf",False),
 "Latin":("LexStellarrvm-Latin.ttf",False),
 "Hebrew":("LexStellarrvm-Hebrew.ttf",True),
 "Arabic":("LexStellarrvm-Arabic.ttf",True),
 "Swahili":("LexStellarrvm-Latin.ttf",False),
 "Punjabi":("LexStellarrvm-Gurmukhi.ttf",False),
 "French":("LexStellarrvm-Latin.ttf",False),
 "Spanish":("LexStellarrvm-Latin.ttf",False),
 "Japanese":("LexStellarrvm-Japanese.ttf",False),
 "Italian":("LexStellarrvm-Latin.ttf",False),
 "German":("LexStellarrvm-Latin.ttf",False),
 "Portuguese":("LexStellarrvm-Latin.ttf",False),
 "Babalonian":("LexStellarrvm-Latin.ttf",False)}
SERIF, BOLD = "LexStellarrvm-Serif.ttf", "LexStellarrvm-SerifBold.ttf"
_cmap = {}
def font(name, size, text=""):
    path = os.path.join(FONTS, name)
    if name not in _cmap:
        _cmap[name] = TTFont(path).getBestCmap()
    missing = [c for c in text if ord(c) not in _cmap[name]
               and not c.isspace()]
    assert not missing, (name, missing)
    return ImageFont.truetype(path, size,
                              layout_engine=ImageFont.Layout.RAQM)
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
 ("Greek","ΓΥΝΑΙΚΕΙΑ ΑΝΑΤΟΜΙΑ","Νεπάλ · θεά","ARRQS 73"),
 ("Latin","ANATOMIA FEMININA","NEPAL · DEA","ARRQS 73"),
 ("Hebrew","אנטומיה נשית","נפאל אלה","ARRQS 73"),
 ("Arabic","تشريح الأنثى","نيبال إلهة","ARRQS 73"),
 ("Swahili","Anatomia ya Kike","Nepal mungu wa kike","ARRQS 73"),
 ("Punjabi","ਔਰਤ ਸਰੀਰ ਵਿਗਿਆਨ","ਨੇਪਾਲ ਦੇਵੀ","ARRQS 73"),
 ("French","Anatomie féminine","Népal déesse","ARRQS 73"),
 ("Spanish","Anatomía femenina","Nepal diosa","ARRQS 73"),
 ("Japanese","女性の解剖学","ネパール 女神","ARRQS 73"),
 ("Italian","Anatomia femminile","Nepal dea","ARRQS 73"),
 ("German","Weibliche Anatomie","Nepal Göttin","ARRQS 73"),
 ("Portuguese","Anatomia feminina","Nepal deusa","ARRQS 73"),
 ("Babalonian","BABALON · ARRQS 73","13th Mother-tongue · anchor","KUMARI 73 · GODDESS 73"),
]

def sphere(d, cx, cy, r, base, label):
    for i in range(r, 0, -2):
        t = i / r
        col = tuple(int(c*(0.25+0.75*(1-t))) for c in base)
        ox, oy = int(-r*0.35*(1-t)), int(-r*0.35*(1-t))
        d.ellipse([cx-i+ox, cy-i+oy, cx+i+ox, cy+i+oy], fill=col)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(255,240,200), width=2)
    center(d, cx, cy, label, BOLD, max(16, r//2), (12,8,24))

def davinci_notations(d, cx, cy):
    """Proportion circle+square, golden navel line, ticks, callouts a-e.
    Abstract scientific diagram: vesica + pear schematic, ridge 3D."""
    R = 250
    # proportion circle and square (Vitruvian seat, code-drawn)
    d.ellipse([cx-R, cy-R, cx+R, cy+R], outline=SEPIA, width=3)
    d.rectangle([cx-R, cy-R, cx+R, cy+R], outline=SEPIA, width=2)
    # cross axes + measurement ticks counted
    ticks = 0
    for i in range(-10, 11):
        x = cx + i*25
        d.line([(x, cy-R-14), (x, cy-R+ (14 if i % 5 == 0 else 7))],
               fill=SEPIA, width=2); ticks += 1
    assert ticks == 21
    d.line([(cx, cy-R), (cx, cy+R)], fill=(120,100,70), width=1)
    d.line([(cx-R, cy), (cx+R, cy)], fill=(120,100,70), width=1)
    # golden-section navel line: 100/phi from crown
    navel_y = cy - R + int(2*R/1.618)
    d.line([(cx-R, navel_y), (cx+R, navel_y)], fill=GOLD, width=2)
    center(d, cx-R+52, navel_y-24, "phi", SERIF, 26, GOLD)
    # Himalaya ridge 3D: light face / shadow face extruded
    peaks = [(-230,120),(-150,-40),(-90,60),(-20,-150),(50,30),
             (120,-90),(180,50),(230,120)]
    ridge = [(cx+px, cy+py+90) for px, py in peaks]
    shadow = [(x+26, y+18) for x, y in ridge]
    d.polygon(shadow + [(cx+256, cy+230), (cx-204, cy+230)],
              fill=(38,28,64))
    d.polygon(ridge + [(cx+230, cy+230), (cx-230, cy+230)],
              fill=(74,58,120), outline=CREAM)
    for (x, y) in ridge[1:-1:2]:  # snow caps
        d.polygon([(x-26,y+34),(x,y),(x+26,y+34),(x+8,y+24),(x,y+36),
                   (x-10,y+24)], fill=(245,248,255))
    # vesica piscis: two arcs, abstract anatomy sign at centre
    vr = 95
    d.arc([cx-vr, cy-vr-40, cx+vr, cy+vr-40], 300, 60, fill=PURPLE, width=4)
    d.arc([cx-vr, cy-vr+40, cx+vr, cy+vr+40], 120, 240, fill=GREEN, width=4)
    # uterus schematic: abstract pear + twin fallopian arcs + ovaries
    d.ellipse([cx-52, cy+58, cx+52, cy+168], outline=GOLD, width=4)
    d.arc([cx-150, cy+30, cx-10, cy+130], 180, 330, fill=GOLD, width=4)
    d.arc([cx+10, cy+30, cx+150, cy+130], 210, 0, fill=GOLD, width=4)
    sphere(d, cx-148, cy+52, 26, PURPLE, "")
    sphere(d, cx+148, cy+52, 26, GREEN, "")
    # leader-line callouts a-e (DaVinci notation letters)
    calls = [("a", cx-148, cy+52, cx-300, cy-60),
             ("b", cx, cy+112, cx-310, cy+170),
             ("c", cx-20, cy-60, cx+300, cy-170),
             ("d", cx, navel_y, cx+310, navel_y-10),
             ("e", cx+148, cy+52, cx+300, cy+150)]
    for letter, x1, y1, x2, y2 in calls:
        d.line([(x1, y1), (x2, y2)], fill=SEPIA, width=2)
        d.ellipse([x2-20, y2-20, x2+20, y2+20], outline=SEPIA, width=2)
        center(d, x2, y2, letter, SERIF, 28, SEPIA)
    assert len(calls) == 5
    return navel_y

def plate(idx, tongue, title, subtitle, body):
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        t = y / H
        d.line([(0,y),(W,y)], fill=(int(10+14*t), int(8+6*t), int(20+26*t)))
    for i, col in enumerate(OPAL):
        cx, cy = 420+i*560, 880-(i%2)*640
        for r in range(300, 0, -12):
            d.ellipse([cx-r, cy-r//2, cx+r, cy+r//2],
                      fill=col+(max(0, 26-r//14),))
    for o, col, wd in [(18,PURPLE,5),(30,GOLD,3),(40,GREEN,2)]:
        d.rectangle([o,o,W-o,H-o], outline=col, width=wd)
    if os.path.exists(LOGO):
        logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((150,150))
        img.paste(logo, ((W-logo.width)//2, 56), logo)
        d = ImageDraw.Draw(img, "RGBA")
    face, rtl = FACES[tongue]
    seat = SEATS[idx] if idx < 12 else "XIII"
    labels = []
    for i, n in enumerate(SEATS):
        x = 110 if i < 6 else W-110
        y = 170 + (i if i < 6 else 11-i)*150
        sphere(d, x, y, 52 if n == seat else 42, COLOVRS[i % 3], n)
        labels.append(n)
    sphere(d, W//2, 250, 56, GOLD, "XIII"); labels.append("XIII")
    assert labels == SEATS + ["XIII"] and len(labels) == 13
    lx = 620
    center(d, lx, 210, seat, BOLD, 92, GOLD)
    center(d, lx, 300, tongue.upper(), BOLD, 44, PURPLE)
    s = fit(d, title, face, 58, 940, rtl)
    center(d, lx, 400, title, face, s, CREAM, rtl)
    s = fit(d, subtitle, face, 40, 940, rtl)
    center(d, lx, 480, subtitle, face, s, GREEN, rtl)
    bface, brtl = (SERIF, False) if body.isascii() else (face, rtl)
    s = fit(d, body, bface, 38, 940, brtl)
    center(d, lx, 555, body, bface, s, GOLD, brtl)
    for j, line in enumerate(["ARRQS 73 = GODDESS = KUMARI",
            "ANATOMY 89 = SAGARMATHA",
            "KATHMANDU 93 · FEMALE 42 = NEER",
            "BREAST 65 = BEWBIES = SEVEN",
            "YONI 63 = JONES = QVEEN"]):
        center(d, lx, 650+j*56, line, SERIF, 29, COLOVRS[j % 3])
    center(d, lx, 955, "PURPLE 88 · GOLD 38 · GREEN 49 · TRIAD 175",
           SERIF, 28, CREAM)
    rx = 1860
    center(d, rx, 285, "DAVINCI NOTATIONS · 3D", BOLD, 34, SEPIA)
    davinci_notations(d, rx, 590)
    center(d, rx, 905, "a OVARY · b UTERUS · c SAGARMATHA",
           SERIF, 27, CREAM)
    center(d, rx, 950, "d NAVEL phi · e OVARY · NEPAL 48 = RING",
           SERIF, 27, PURPLE)
    center(d, W//2, 1032, "MAESTRO MAGVS · PROBE ALL · FEMALE ANATOMY ARRQS NEPAL · "
           "21:9 FIRST · LEX V4 CONCEPT · COLOVRS OBSIDIAN OPAL SHADOW",
           SERIF, 23, GOLD)
    return img

def main():
    out = os.path.join(HERE, "plates-3d-21x9"); os.makedirs(out, exist_ok=True)
    images, manifest = [], {"canvas":[W,H],"aspect":"21:9 exact",
        "counted":"12 orbs I-XII + XIII = 13; ticks 21; callouts a-e = 5",
        "davinci":"proportion circle+square, phi navel line, leader "
                  "callouts, sepia notation layer, code-drawn",
        "garble_court":"code-built scenery; no generator garble seat",
        "translations":"CONSTRUCTED; Babalonian recreation never recovery",
        "plates":[]}
    for i, (tongue, title, sub, body) in enumerate(T):
        seat = SEATS[i] if i < 12 else "XIII"
        img = plate(i, tongue, title, sub, body)
        name = f"PLATE-ARRQS-{seat}-{tongue.upper()}.png"
        path = os.path.join(out, name); img.save(path)
        images.append(img)
        manifest["plates"].append({"seat":seat,"tongue":tongue,"file":name,
            "sha256":hashlib.sha256(open(path,'rb').read()).hexdigest()})
        print(name, img.size)
    cw, chh = 824, 353
    sheet = Image.new("RGB", (cw*3+80, chh*5+230), OBSIDIAN)
    d = ImageDraw.Draw(sheet)
    d.rectangle([18,18,sheet.width-18,sheet.height-18], outline=PURPLE, width=5)
    center(d, sheet.width//2, 72,
           "PROBE ALL — FEMALE ANATOMY · ARRQS · NEPAL — TWELVE TONGUES + XIII",
           BOLD, 44, GOLD)
    center(d, sheet.width//2, 132, "21:9 FIRST · COUNTED 12 + XIII = 13 · "
           "ARRQS 73 = KUMARI · KATHMANDU 93", SERIF, 30, GREEN)
    for i, img in enumerate(images):
        x = 40+(i % 3)*cw if i < 12 else 40+cw
        y = 180+(i//3)*chh if i < 12 else 180+4*chh
        thumb = img.resize((cw-16, round((cw-16)*H/W)), Image.LANCZOS)
        assert abs(thumb.width/W - thumb.height/H) < 0.002
        sheet.paste(thumb, (x, y))
    cpath = os.path.join(out, "PLATE-ARRQS-TWELVE-TONGUES-CONTACT-SHEET.png")
    sheet.save(cpath)
    manifest["contact_sheet"] = os.path.basename(cpath)
    json.dump(manifest, open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),
              indent=2)
    print("contact", sheet.size, "plates", len(images))

if __name__ == "__main__":
    main()
