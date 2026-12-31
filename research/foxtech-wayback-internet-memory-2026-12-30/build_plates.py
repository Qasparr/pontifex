#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
FOXTECH WAYBACK — THE INTERNET HAS A MEMORY — Twelve Tongues + Babalonian XIII plates, 21:9 first
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: canvas 2520x1080 = 21:9 exact, accurate scaling (one
uniform factor, asserted for the contact sheet). Counted diagram by
code: 12 station orbs I-XII + XIII anchor = 13; sequence seats
467 / 468 / 469 with the gap marked; five missing-type cells;
four calendar-colour dots 2xx/3xx/4xx/5xx; challenge arithmetic
500-462=38=20+10+8 asserted. Lex Stellarrvm Familia v4 faces,
cmap-guarded, RTL Hebrew/Arabic. House COLOVRS on Obsidian with
Opal Shadow. Scenery is code-built obsidian/opal geometry,
text-free; no generator garble seat arises, printed honest.
Translations CONSTRUCTED; Babalonian recreation never recovery.
DOCTRINE: WAYBACK 66 = ARCHIVE 66 = JANVS 66; EXACTLY 90 =
MISSING 90 = LISTING 90; RECORD 63 = PUBLIC 63 = KNOW 63;
MEMORY 89 = SEQUENCE 89; HEADLINES 77 = OSINT 77.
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
CREAM = (245, 238, 220); OPAL = [(165,230,240),(240,180,210),
                                  (200,180,255),(170,240,205)]
COLOVRS = [PURPLE, GOLD, GREEN]
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
ANIMA = [2,1,1,1,2,2,3]; ANIMVS = [3,2,2,1,1,1,2]

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
for w, v in [("WAYBACK",66),("ARCHIVE",66),("JANVS",66),("EXACTLY",90),
             ("MISSING",90),("LISTING",90),("RECORD",63),("PUBLIC",63),
             ("KNOW",63),("MEMORY",89),("SEQUENCE",89),("HEADLINES",77),
             ("OSINT",77),("MACHINE",53),("REBIS",53),("PURPLE",88),
             ("GOLD",38),("GREEN",49)]:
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
 ("Greek","ἡ μνήμη τοῦ διαδικτύου","ποῦ τὸ ἀρχεῖον 468","φέρε ἀποδείξεις"),
 ("Latin","MEMORIA RETIS","QVO IVIT FASCICVLVS 468","AFFER PROBATIONES"),
 ("Hebrew","זיכרון האינטרנט","לאן נעלם קובץ תסח","הביאו ראיות"),
 ("Arabic","ذاكرة الإنترنت","أين ذهب الملف ٤٦٨","أحضروا الأدلة"),
 ("Swahili","Kumbukumbu ya mtandao","Faili 468 imeenda wapi","Leta ushahidi"),
 ("Punjabi","ਇੰਟਰਨੈੱਟ ਦੀ ਯਾਦ","ਫਾਈਲ 468 ਕਿੱਥੇ ਗਈ","ਸਬੂਤ ਲਿਆਓ"),
 ("French","La mémoire d'Internet","Où est passé le fichier 468","Apportez les preuves"),
 ("Spanish","La memoria de Internet","Dónde fue el archivo 468","Traed las pruebas"),
 ("Japanese","インターネットの記憶","ファイル468はどこへ","証拠を持ってこい"),
 ("Italian","La memoria di Internet","Dove è andato il file 468","Portate le prove"),
 ("German","Das Gedächtnis des Internets","Wohin ging Datei 468","Bringt die Beweise"),
 ("Portuguese","A memória da Internet","Para onde foi o arquivo 468","Tragam as provas"),
 ("Babalonian","BABALON · MEMORY 89","13th Mother-tongue · anchor seat","EXACTLY 90 = MISSING 90"),
]

def sphere(d, cx, cy, r, base, label):
    for i in range(r, 0, -2):
        t = i / r
        col = tuple(int(c*(0.25+0.75*(1-t))) for c in base)
        ox, oy = int(-r*0.35*(1-t)), int(-r*0.35*(1-t))
        d.ellipse([cx-i+ox, cy-i+oy, cx+i+ox, cy+i+oy], fill=col)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(255,240,200), width=2)
    center(d, cx, cy, label, BOLD, max(16, r//2), (12,8,24))

def plate(idx, tongue, title, subtitle, body):
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img, "RGBA")
    # obsidian gradient + opal shadow pools (code scenery, text-free)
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
    # counted orbs I-XII flanking + XIII anchor
    labels = []
    for i, n in enumerate(SEATS):
        x = 110 if i < 6 else W-110
        y = 170 + (i if i < 6 else 11-i)*150
        sphere(d, x, y, 52 if n == seat else 42, COLOVRS[i % 3], n)
        labels.append(n)
    sphere(d, W//2, 250, 56, GOLD, "XIII"); labels.append("XIII")
    assert labels == SEATS + ["XIII"] and len(labels) == 13
    # title block left, diagram right
    lx = 640
    center(d, lx, 210, seat, BOLD, 92, GOLD)
    center(d, lx, 300, tongue.upper(), BOLD, 44, PURPLE)
    s = fit(d, title, face, 62, 980, rtl)
    center(d, lx, 410, title, face, s, CREAM, rtl)
    s = fit(d, subtitle, face, 40, 980, rtl)
    center(d, lx, 490, subtitle, face, s, GREEN, rtl)
    s = fit(d, body, face, 38, 980, rtl)
    center(d, lx, 570, body, face, s, GOLD, rtl)
    for j, line in enumerate(["WAYBACK 66 = ARCHIVE 66 = JANVS",
            "EXACTLY 90 = MISSING 90 = LISTING",
            "RECORD 63 = PUBLIC 63 = KNOW",
            "MEMORY 89 = SEQUENCE 89"]):
        center(d, lx, 680+j*58, line, SERIF, 30, COLOVRS[j % 3])
    center(d, lx, 950, "PURPLE 88 · GOLD 38 · GREEN 49 · HEADLINES 77 = OSINT",
           SERIF, 28, CREAM)
    # counted diagram right: sequence gap, five missing-types,
    # four calendar colours, challenge arithmetic — all by code
    rx = 1880
    center(d, rx, 290, "13 ANCHOR · WHERE DID 468 GO", BOLD, 36, GOLD)
    center(d, rx, 355, "467 · 468 · 469 — NEIGHBOURS FRAME THE GAP",
           BOLD, 28, PURPLE)
    cells = 0
    for j, v in enumerate(["467", "468", "469"]):
        x = rx - 220 + j * 220; y = 450
        col = GOLD if v == "468" else COLOVRS[j % 3]
        d.rounded_rectangle([x-85, y-48, x+85, y+48], 14,
                            fill=(24,16,44), outline=col, width=4)
        center(d, x, y, v, BOLD, 44, GOLD if v == "468" else CREAM)
        cells += 1
    assert cells == 3 and 467 + 1 == 468 == 469 - 1
    center(d, rx, 545, "FIVE KINDS OF MISSING — NOT INTERCHANGEABLE",
           BOLD, 27, GREEN)
    kinds = ["SEARCH", "DELIST", "REMOVED", "REPLACED", "NO CAPTURE"]
    cells = 0
    for j, v in enumerate(kinds):
        x = rx - 380 + j * 190; y = 625
        col = COLOVRS[j % 3]
        d.rounded_rectangle([x-92, y-40, x+92, y+40], 12,
                            fill=(24,16,44), outline=col, width=3)
        s2 = fit(d, v, BOLD, 26, 170)
        center(d, x, y, v, BOLD, s2, CREAM)
        cells += 1
    assert cells == 5
    # four calendar colours = HTTP families, counted dots
    cal = [((70,140,255), "2xx"), ((46,204,113), "3xx"),
           ((255,140,0), "4xx"), ((230,60,60), "5xx")]
    cells = 0
    for j, (col, v) in enumerate(cal):
        x = rx - 330 + j * 220; y = 740
        d.ellipse([x-42, y-42, x+42, y+42], fill=col,
                  outline=(255,240,200), width=2)
        center(d, x, y, v, BOLD, 30, (12,8,24))
        cells += 1
    assert cells == 4
    assert 500 - 462 == 38 == 20 + 10 + 8
    center(d, rx, 845, "500 > 462 · DELTA 38 = 20 + 10 + 8",
           BOLD, 30, GOLD)
    center(d, rx, 905, "PROVEN DELETED BY DELTA ALONE: 0",
           BOLD, 28, GREEN)
    center(d, rx, 960, "BRING RECEIPTS · SHOW AND PROVE",
           SERIF, 26, PURPLE)
    center(d, W//2, 1032, "MAESTRO MAGVS · FOXTECH WAYBACK · 21:9 FIRST · "
           "LEX V4 CONCEPT · COLOVRS ON OBSIDIAN OPAL SHADOW",
           SERIF, 24, GOLD)
    return img

def main():
    out = os.path.join(HERE, "plates-3d-21x9"); os.makedirs(out, exist_ok=True)
    images, manifest = [], {"canvas":[W,H],"aspect":"21:9 exact",
        "counted":"12 orbs I-XII + XIII anchor = 13; sequence 467/468/469; "
                  "5 missing-types; 4 calendar colours; 38=20+10+8",
        "garble_court":"code-built text-free scenery; no generator "
                       "garble seat; empty seat honest",
        "translations":"CONSTRUCTED; Babalonian recreation never recovery",
        "plates":[]}
    for i, (tongue, title, sub, body) in enumerate(T):
        seat = SEATS[i] if i < 12 else "XIII"
        img = plate(i, tongue, title, sub, body)
        name = f"PLATE-FOXTECH-{seat}-{tongue.upper()}.png"
        path = os.path.join(out, name); img.save(path)
        images.append(img)
        manifest["plates"].append({"seat":seat,"tongue":tongue,"file":name,
            "sha256":hashlib.sha256(open(path,'rb').read()).hexdigest()})
        print(name, img.size)
    cw, chh = 824, 353  # uniform factor 824/2520 both axes (rounded)
    sheet = Image.new("RGB", (cw*3+80, chh*5+230), OBSIDIAN)
    d = ImageDraw.Draw(sheet)
    d.rectangle([18,18,sheet.width-18,sheet.height-18], outline=PURPLE, width=5)
    center(d, sheet.width//2, 72, "FOXTECH WAYBACK — THE INTERNET HAS A MEMORY — TWELVE TONGUES + XIII",
           BOLD, 46, GOLD)
    center(d, sheet.width//2, 132, "21:9 FIRST · COUNTED 12 + XIII = 13 · "
           "WAYBACK 66 = ARCHIVE · EXACTLY 90 = MISSING", SERIF, 30, GREEN)
    for i, img in enumerate(images):
        x = 40+(i % 3)*cw if i < 12 else 40+cw
        y = 180+(i//3)*chh if i < 12 else 180+4*chh
        thumb = img.resize((cw-16, round((cw-16)*H/W)), Image.LANCZOS)
        assert abs(thumb.width/W - thumb.height/H) < 0.002
        sheet.paste(thumb, (x, y))
    cpath = os.path.join(out, "PLATE-FOXTECH-TWELVE-TONGUES-CONTACT-SHEET.png")
    sheet.save(cpath)
    manifest["contact_sheet"] = os.path.basename(cpath)
    json.dump(manifest, open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),
              indent=2)
    print("contact", sheet.size, "plates", len(images))

if __name__ == "__main__":
    main()
