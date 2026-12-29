#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
BRIGHTMOOR BOUNCE · E8 · PEEWEE BICYCLE — TWELVE TONGUES PLATES
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — plates in all Twelve Tongues,
Lex Stellarrvm Familia v4 via the twelve-tongues engine (RAQM, RTL
Hebrew/Arabic, cmap guard missing=0). Counted diagram by code:
E8 Coxeter-plane schematic: 8 rings x 30 = 240 roots counted by code, bicycle treasure schematic, 313 Brightmoor banner, founder TVRRIS VERITATIS seal byte-identical asset at the heart. Labels asserted, no duplicates, or build fails.
Translations CONSTRUCTED, printed on the face.
DOCTRINE: BOOTY=TWERK=AXONEME=GROUP=77; PEEWEE=BICYCLE=HERMAN=59; ALICE NUNN=JAN HOOKS=93; E8 240 roots, E77 algebra FAILS, E7(7) attested.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
TABVLA={"BOOTY":77,"TWERK":77,"AXONEME":77,"GROUP":77,"PEEWEE":59,"BICYCLE":59,"HERMAN":59,"DETROIT":91}
STATIONS=[(n,(n-1)//30+1,"","","") for n in range(1,241)]  # 8 rings x 30
ENGINE = os.path.expanduser("~/workspace/pontifex/research/"
    "twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H
assert (W, H) == (1600, 2000)
EXPECTED_ORDER = ["Greek","Hebrew","Arabic","Latin","Japanese","Korean",
                  "English","Spanish","French","German","Russian","Mandarin"]
assert [t["name"] for t in E.TONGUES] == EXPECTED_ORDER
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
assert {n for n,(_,r,_) in FACES.items() if r} == {"Hebrew","Arabic"}
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
CLUSTER_COLOURS = [(198,162,92),(120,200,150),(150,140,230),
                   (230,170,110),(110,190,220),(220,130,170)]
TABVLA_LINE = "BOOTY = TWERK = AXONEME = 77 · PEEWEE = BICYCLE = 59"
FORMULA = "E8 · 8 rings x 30 = 240 roots · dim 248"
PATHS = "313 BRIGHTMOOR BOUNCE · bicycle treasure · false basement · true ghost"

T = [
 dict(tongue="Greek", title="Ὁ χορός τοῦ Μπράιτμουρ", subtitle="Ε8 καὶ τὸ ποδήλατον", body=["Διακόσιαι τεσσαράκοντα ῥίζαι ἀριθμοῦνται.", "Τὸ ποδήλατον εἶναι ὁ θησαυρός.", "Ἡ σφραγὶς μένει ἐν τῇ καρδίᾳ."], footer="313 · χορός · θησαυρός · σφραγίς."),
 dict(tongue="Hebrew", title="ריקוד ברייטמור", subtitle="E8 והאופניים", body=["מאתיים וארבעים שורשים נספרים.", "האופניים הם האוצר.", "החותם נשאר בלב."], footer="313 · ריקוד · אוצר · חותם."),
 dict(tongue="Arabic", title="رقصة برايتمور", subtitle="E8 والدراجة", body=["تُعد مئتان وأربعون جذرا.", "الدراجة هي الكنز.", "يبقى الختم في القلب."], footer="313 · رقص · كنز · ختم."),
 dict(tongue="Latin", title="SALTATIO BRIGHTMOOR", subtitle="E8 ET BIROTA", body=["CCXL RADICES NVMERANTVR.", "BIROTA THESAVRVS EST.", "SIGILLVM IN CORDE MANET."], footer="313 · SALTATIO · THESAVRVS · SIGILLVM."),
 dict(tongue="Japanese", title="ブライトムーアの踊り", subtitle="E8と自転車", body=["二百四十の根が数えられる。", "自転車は宝物である。", "封印は心に残る。"], footer="313・踊り・宝・封印。"),
 dict(tongue="Korean", title="브라이트무어의 춤", subtitle="E8과 자전거", body=["이백마흔 개의 뿌리가 세어진다.", "자전거는 보물이다.", "인봉은 마음에 남는다."], footer="313 · 춤 · 보물 · 인봉."),
 dict(tongue="English", title="The Brightmoor Bounce", subtitle="E8 and the Bicycle Treasure", body=["Two hundred forty roots are counted.", "The bicycle is the treasure.", "The seal stands at the heart."], footer="313 · bounce · treasure · seal."),
 dict(tongue="Spanish", title="El baile de Brightmoor", subtitle="E8 y la bicicleta", body=["Se cuentan doscientas cuarenta raíces.", "La bicicleta es el tesoro.", "El sello permanece en el corazón."], footer="313 · baile · tesoro · sello."),
 dict(tongue="French", title="Le bounce de Brightmoor", subtitle="E8 et le vélo trésor", body=["Deux cent quarante racines sont comptées.", "Le vélo est le trésor.", "Le sceau demeure au cœur."], footer="313 · bounce · trésor · sceau."),
 dict(tongue="German", title="Der Brightmoor-Tanz", subtitle="E8 und das Fahrrad", body=["Zweihundertvierzig Wurzeln werden gezählt.", "Das Fahrrad ist der Schatz.", "Das Siegel bleibt im Herzen."], footer="313 · Tanz · Schatz · Siegel."),
 dict(tongue="Russian", title="Танец Брайтмура", subtitle="E8 и велосипед", body=["Сосчитаны двести сорок корней.", "Велосипед — сокровище.", "Печать остаётся в сердце."], footer="313 · танец · сокровище · печать."),
 dict(tongue="Mandarin", title="布莱特穆尔之舞", subtitle="E8与自行车", body=["二百四十个根被数清。", "自行车是宝藏。", "封印立于中心。"], footer="313·舞·宝藏·封印。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i, t in enumerate(T):
    t["seat"] = SEATS[i]
    t["verdict"] = "BOOTY = TWERK = AXONEME = 77"

def base():
    img = Image.new("RGB", (W, H), E.OBSIDIAN)
    neb = Image.new("RGB", (W, H), (0, 0, 0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300, H-420, 420, H+200], fill=(40, 8, 66))
    nd.ellipse([W-420, H-420, W+300, H+200], fill=(4, 52, 34))
    nd.ellipse([-260, -260, 380, 300], fill=(26, 10, 52))
    nd.ellipse([W-380, -260, W+260, 300], fill=(6, 40, 30))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)), 0.6), 0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26, 26, W-26, H-26], outline=E.GOLD, width=3)
    d.rectangle([42, 42, W-42, H-42], outline=E.GOLD, width=1)
    for cx, cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]:
        E.star(d, cx, cy, 20, E.GOLD_BRIGHT, points=4)
    return img, d

def head(d, t):
    face, rtl, native = FACES[t["tongue"]]
    E.draw_block(d, 215, 86, ["LEX","STELLARRVM","FAMILIA"], E.SERIF, 30, E.GOLD, leading=40)
    E.draw_block(d, W-215, 86, ["BRIGHTMOOR · E8","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"], E.SERIF, 30, E.GOLD, leading=40)
    ts = E.fit_size(d, t["title"], face, 68, 960, rtl)
    E.draw_center(d, W//2, 200, t["title"], face, ts, E.GOLD_BRIGHT, rtl)
    d.line([300,258,620,258], fill=E.GOLD, width=2)
    d.line([980,258,1300,258], fill=E.GOLD, width=2)
    E.star(d, 286, 258, 10, E.GOLD, points=4); E.star(d, 1314, 258, 10, E.GOLD, points=4)
    ss = E.fit_size(d, t["subtitle"], face, 36, 1240, rtl)
    E.draw_center(d, W//2, 308, t["subtitle"], face, ss, E.CREAM, rtl)
    E.draw_center(d, W//2, 372, f"{t['seat']} · {t['tongue'].upper()} · {native}", face, 30, E.GOLD, rtl)
    E.draw_center(d, W//2, 420, "TIER: CONSTRUCTED", E.SERIF, 24, (170,160,140))
    return face, rtl

def diagram(d, img=None):
    """Counted: E8 Coxeter schematic 8 rings x 30 = 240 root dots; bicycle; seal heart."""
    cx, cy = W//2, 800
    labels=[]
    for ring in range(8):
        R=150+ring*28
        d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=(110,95,60),width=1)
        for k in range(30):
            n=ring*30+k+1
            a=-math.pi/2 + k*2*math.pi/30 + ring*math.pi/30
            x,y=int(cx+R*math.cos(a)),int(cy+R*math.sin(a))
            colour=CLUSTER_COLOURS[ring%6]
            d.ellipse([x-7,y-7,x+7,y+7],fill=colour,outline=E.CREAM,width=1)
            labels.append(n)
    assert labels==list(range(1,241)), len(labels)
    # bicycle treasure schematic below rings, two wheels counted
    wy=1160
    for wx in (cx-170,cx+170):
        d.ellipse([wx-62,wy-62,wx+62,wy+62],outline=E.GOLD_BRIGHT,width=5)
        d.ellipse([wx-8,wy-8,wx+8,wy+8],fill=E.GOLD_BRIGHT)
    pts=[(cx-170,wy),(cx-40,wy-95),(cx+95,wy-95),(cx+170,wy),(cx+10,wy),(cx-40,wy-95)]
    d.line(pts,fill=E.CREAM,width=5)
    d.line([(cx-70,wy-105),(cx-10,wy-105)],fill=E.GOLD_BRIGHT,width=6)  # seat
    d.line([(cx+95,wy-95),(cx+125,wy-125)],fill=E.GOLD_BRIGHT,width=5)  # bars
    E.draw_center(d,cx,wy+92,"313 · BRIGHTMOOR BOUNCE",E.SERIF_BOLD,30,E.GOLD_BRIGHT)
    seal = Image.open(os.path.expanduser("~/workspace/templates/doctrine-logo.png")).convert("RGB")
    seal = seal.resize((230, 230))
    mask = Image.new("L", (230, 230), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 230, 230], fill=255)
    if img is not None:
        img.paste(seal, (cx-115, cy-115), mask)
    d.ellipse([cx-118, cy-118, cx+118, cy+118], outline=E.GOLD_BRIGHT, width=5)
    E.draw_center(d, cx, cy+148, "E8 · 240 ROOTS", E.SERIF_BOLD, 26, E.GOLD_BRIGHT)
    E.draw_center(d, cx, 1288, FORMULA, E.SERIF_BOLD, 34, E.CREAM)
    return labels

def body_panel(d, t, face, rtl, y0=1330):
    E.panel(d, [110, y0, W-110, y0+430], E.GOLD)
    y = y0 + 54
    for line in t["body"]:
        s = E.fit_size(d, line, face, 35, 1280, rtl)
        E.draw_center(d, W//2, y, line, face, s, E.CREAM, rtl); y += 54
    vs = E.fit_size(d, t["verdict"], face, 34, 1280, rtl)
    E.draw_center(d, W//2, y+8, t["verdict"], E.SERIF if rtl else face, vs, E.GREEN, False)
    E.draw_center(d, W//2, y+72, TABVLA_LINE, E.SERIF_BOLD, 30, E.GOLD_BRIGHT)
    E.draw_center(d, W//2, y+118, "English ordinal bank · correspondence tier · translations CONSTRUCTED", E.SERIF, 23, (170,160,140))
    fs = E.fit_size(d, t["footer"], face, 32, 1280, rtl)
    E.draw_center(d, W//2, y0+478, t["footer"], face, fs, E.GOLD_BRIGHT, rtl)
    E.draw_center(d, W//2, y0+528, "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, y0+564, "Under the Authority of the Living Man, standing in his Reservation.", E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, y0+606, "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93", E.SERIF, 24, (170,160,140))

def plate(t):
    img, d = base(); face, rtl = head(d, t); labels = diagram(d, img)
    d = ImageDraw.Draw(img); body_panel(d, t, face, rtl)
    return img, labels

def contact(images, path):
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw*3+80, chh*4+220), E.OBSIDIAN)
    sd = ImageDraw.Draw(sheet)
    sd.rectangle([20, 20, sheet.width-20, sheet.height-20], outline=E.GOLD, width=3)
    E.draw_center(sd, sheet.width//2, 78, "BRIGHTMOOR BOUNCE · E8 · PEEWEE BICYCLE", E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(sd, sheet.width//2, 134, "IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA v4", E.SERIF, 34, E.GOLD)
    for i, img in enumerate(images):
        sheet.paste(img.resize((cw-16, chh-16)), (40+(i%3)*cw, 180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    manifest = {"policy": "Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate": "BRIGHTMOOR BOUNCE · E8 · PEEWEE BICYCLE",
      "verdict_line": "BOOTY=TWERK=AXONEME=GROUP=77; PEEWEE=BICYCLE=HERMAN=59; E77 algebra FAILS",
      "formula": FORMULA, "paths": PATHS,
      "counted_diagram": "E8 Coxeter schematic 8 rings x 30 = 240 roots counted, bicycle treasure schematic, 313 Brightmoor banner, founder seal at heart",
      "roots_counted": 240, "rings": 8, "per_ring": 30,
      "tabvla": TABVLA, "bank": "English ordinal", "tier": "correspondence",
      "translation_tier": "CONSTRUCTED", "order": EXPECTED_ORDER,
      "rtl_tongues": ["Hebrew", "Arabic"],
      "source": "Johnathan Monroe 2026-12-27 https://facebook.com/61588642692745/posts/pfbid02WWTDpLQteyW5oDAc2HtMmq1XYgNxXDCAbSLY2HpsfvoZ2JqYuLyG2CTRtsPMcov3l/",
      "seal_asset": "~/workspace/templates/doctrine-logo.png (byte-identical house asset)",
      "tongues": []}
    images = []
    for t in T:
        img, labels = plate(t); assert labels == list(range(1, 241))
        name = f"PLATE-BRIGHTMOOR-E8-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        face, rtl, native = FACES[t["tongue"]]
        manifest["tongues"].append({"seat": t["seat"], "tongue": t["tongue"], "face": face,
          "rtl": rtl, "file": f"plates/{name}", "size": [W, H],
          "counted_labels": labels,
          "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()})
        print(name, "roots", labels[0], "-", labels[-1], len(labels))
    cname = "PLATE-BRIGHTMOOR-E8-TWELVE-TONGUES-CONTACT-SHEET.png"
    size = contact(images, os.path.join(out, cname))
    manifest["contact_sheet"] = {"file": f"plates/{cname}", "size": list(size), "grid": "3x4",
      "sha256": hashlib.sha256(open(os.path.join(out, cname), "rb").read()).hexdigest()}
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10]); assert not bad
    manifest["cmap_guard"] = {"chars_checked": checked, "missing": 0}
    json.dump(manifest, open(os.path.join(HERE, "SEAL-MANIFEST.json"), "w"), indent=2, ensure_ascii=False)
    print("sealed manifest written")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
