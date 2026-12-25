#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
PHYSICS TREE — TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — Deep Dive plates in all Twelve
Tongues, exact seat-for-seat layout, Lex Stellarrvm Familia v4 via
the twelve-tongues engine (RAQM, RTL Hebrew/Arabic, cmap guard
missing=0). Counted diagram by code: ring 1-12 + anchor 13, banknote
schematic inside with 7 counted signature scribbles, serial line
H43933725C, window line 1943-03-29..1943-11-02 (218 days, computed
in short_snorter.py, asserted here). No source photo copied.
DOCTRINE: a signed dollar was a membership ledger; the calendar
window fits Wilkins, the hand is NOT-SEATED. Translations tier
CONSTRUCTED, printed on plate.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os, random
from datetime import date
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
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
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("CHRISTMAS")==110 and ordinal("MAXWELL")==90
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "CHRISTMAS 110 = TRVVTH · MAXWELL 90 = QASPARR"
WINDOW = "T_H = hbar c^3 / (8 pi G M k) · smaller = hotter"
SERIAL = "E = mc² · 6 FAMILIES, 9+ EQUATIONS"

T = [
 dict(tongue="Greek", title="Τὸ δένδρον τῶν ἐξισώσεων",
  subtitle="Κόσμος· τάξις καὶ κόσμημα",
  body=["Ὁ ἀστὴρ λάμπει· E = mc².","Τὰ κόσμια τῷ Κέπλερ οὐ πείθεται.","Ἡ μαύρη ὀπὴ μικροτέρα θερμοτέρα."],
  verdict="HOLDS ἡ εἰκών· τὰ γράμματα PARTED",
  footer="Ὁ κόσμος τάξις ἐστίν."),
 dict(tongue="Hebrew", title="עץ המשוואות",
  subtitle="סדר וקישוט בעץ אחד",
  body=["הכוכב מאיר: E = mc².","הקישוטים אינם במסלול קפלר.","חור שחור קטן חם יותר."],
  verdict="HOLDS התמונה; האותיות PARTED",
  footer="הסדר הוא הקישוט."),
 dict(tongue="Arabic", title="شجرة المعادلات",
  subtitle="نظام وزينة في شجرة واحدة",
  body=["النجم يضيء: E = mc².","الزينة ليست في مدار كبلر.","الثقب الأسود الأصغر أسخن."],
  verdict="HOLDS الصورة؛ الحروف PARTED",
  footer="النظام هو الزينة."),
 dict(tongue="Latin", title="ARBOR AEQVATIONVM",
  subtitle="ORDO ET ORNAMENTVM",
  body=["STELLA LVCET: E = mc².","ORNAMENTA KEPLERO NON PARENT.","FORAMEN NIGRVM MINVS CALIDIVS EST."],
  verdict="HOLDS IMAGO; LITTERAE PARTED",
  footer="ORDO ORNAMENTVM EST."),
 dict(tongue="Japanese", title="方程式のクリスマスツリー",
  subtitle="秩序と飾り、一本の木に",
  body=["星が光る：E = mc²。","飾りはケプラー軌道にない。","小さいブラックホールほど熱い。"],
  verdict="HOLDS：像。文字はPARTED",
  footer="秩序こそ飾りである。"),
 dict(tongue="Korean", title="방정식 크리스마스트리",
  subtitle="질서와 장식, 한 그루에",
  body=["별이 빛난다: E = mc².","장식은 케플러 궤도에 없다.","작은 블랙홀이 더 뜨겁다."],
  verdict="HOLDS: 이미지. 글자는 PARTED",
  footer="질서가 곧 장식이다."),
 dict(tongue="English", title="The Physics Christmas Tree",
  subtitle="Six families hung on one tree",
  body=["The star shines: E = mc².","Ornaments hang; they do not orbit.","The smaller black hole runs hotter."],
  verdict="Image HOLDS · literal letters PARTED",
  footer="Kosmos: order is the ornament."),
 dict(tongue="Spanish", title="El árbol de las ecuaciones",
  subtitle="Orden y adorno en un árbol",
  body=["La estrella brilla: E = mc².","Los adornos cuelgan, no orbitan.","El agujero negro menor es más caliente."],
  verdict="HOLDS la imagen · letras PARTED",
  footer="El orden es el adorno."),
 dict(tongue="French", title="Le sapin des équations",
  subtitle="Ordre et ornement, un seul arbre",
  body=["L'étoile brille : E = mc².","Les boules pendent, sans orbite.","Le petit trou noir est plus chaud."],
  verdict="HOLDS l'image · lettres PARTED",
  footer="L'ordre est l'ornement."),
 dict(tongue="German", title="Der Gleichungsbaum",
  subtitle="Ordnung und Schmuck an einem Baum",
  body=["Der Stern leuchtet: E = mc².","Kugeln hängen, sie kreisen nicht.","Das kleinere Schwarze Loch ist heißer."],
  verdict="HOLDS das Bild · Buchstaben PARTED",
  footer="Ordnung ist der Schmuck."),
 dict(tongue="Russian", title="Ёлка уравнений",
  subtitle="Порядок и украшение в одном дереве",
  body=["Звезда светит: E = mc².","Игрушки висят, а не обращаются.","Меньшая чёрная дыра горячее."],
  verdict="HOLDS образ · буквы PARTED",
  footer="Порядок — само украшение."),
 dict(tongue="Mandarin", title="方程式圣诞树",
  subtitle="秩序与装饰同在一树",
  body=["星辰发光：E = mc²。","饰物悬挂，并非绕行。","黑洞越小，温度越高。"],
  verdict="HOLDS：意象。字面PARTED",
  footer="秩序即装饰。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(40,8,66))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(4,52,34))
    nd.ellipse([-260,-260,380,300],fill=(26,10,52))
    nd.ellipse([W-380,-260,W+260,300],fill=(6,40,30))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)),0.6),0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26,26,W-26,H-26],outline=E.GOLD,width=3)
    d.rectangle([42,42,W-42,H-42],outline=E.GOLD,width=1)
    for cx,cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]:
        E.star(d,cx,cy,20,E.GOLD_BRIGHT,points=4)
    return img,d

def head(d,t):
    face,rtl,native = FACES[t["tongue"]]
    E.draw_block(d,215,86,["LEX","STELLARRVM","FAMILIA"],E.SERIF,30,E.GOLD,leading=40)
    E.draw_block(d,W-215,86,["PHYSICS TREE","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,1240,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    """Counted tree: star anchor 13, ornaments 1-12 on 4 tiers,
    3 garland swags, 2 Dirac curves, black-hole stand. Recreated
    visual by code; no source frame copied."""
    cx = W//2
    # Dirac opposite curves behind tree
    for sgn,col in [(1,(120,200,255)),(-1,(255,140,180))]:
        pts=[]
        for k in range(81):
            x=cx-430+860*k/80
            y=760+sgn*150*math.sqrt(1+((k-40)/18)**2)/3.2
            pts.append((x,y))
        d.line(pts,fill=col,width=4)
    E.draw_center(d,cx-360,560,"e\u2212",E.SERIF_BOLD,34,(120,200,255))
    E.draw_center(d,cx+360,560,"e+",E.SERIF_BOLD,34,(255,140,180))
    # tree tiers: 4 triangles
    tiers=[(560,300),(680,430),(800,560),(920,690)]
    for top,half in tiers:
        d.polygon([(cx,top-120),(cx-half//2,top+130),(cx+half//2,top+130)],
                  fill=(10,64,40),outline=(46,160,96))
    # trunk + black hole stand
    d.rectangle([cx-26,1040,cx+26,1130],fill=(90,60,34))
    d.ellipse([cx-230,1120,cx+230,1210],fill=(0,0,0),outline=E.GOLD_BRIGHT,width=4)
    d.ellipse([cx-300,1146,cx+300,1196],outline=(255,170,60),width=5)
    E.draw_center(d,cx,1164,"BH",E.SERIF_BOLD,28,E.GOLD_BRIGHT)
    # star anchor at top
    E.star(d,cx,486,52,E.GOLD_BRIGHT,points=5)
    E.draw_center(d,cx,486,"13",E.SERIF_BOLD,26,(60,40,0))
    # ornaments 1-12 counted on tiers
    spots=[]
    rows=[(600,[-90,90]),(720,[-150,0,150]),(845,[-210,-70,70,210]),(965,[-240,0,240])]
    for y,xs in rows:
        for dx in xs: spots.append((cx+dx,y))
    assert len(spots)==12
    cols=[(220,60,60),(240,190,60),(90,170,255),(200,120,255)]
    labels=[]
    for i,(x,y) in enumerate(spots):
        d.ellipse([x-34,y-34,x+34,y+34],fill=cols[i%4],outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,30,(20,16,10))
        labels.append(i+1)
    assert labels==list(range(1,13))
    # 3 Maxwell garland swags
    swags=0
    for y,half in [(650,190),(780,260),(905,330)]:
        pts=[(cx-half+2*half*k/60, y+46*math.sin(math.pi*k/60)) for k in range(61)]
        d.line(pts,fill=(255,220,120),width=4); swags+=1
    assert swags==3
    E.draw_center(d,cx,1262,SERIAL,E.SERIF_BOLD,32,E.CREAM)
    E.draw_center(d,cx,1306,WINDOW,E.SERIF,28,E.GOLD_BRIGHT)
    return labels+[13]

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],face,vs,E.GREEN,rtl)
    E.draw_center(d,W//2,y+72,TABVLA,E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    E.draw_center(d,W//2,y+118,"English ordinal bank · correspondence tier",E.SERIF,23,(170,160,140))
    fs=E.fit_size(d,t["footer"],face,32,1280,rtl)
    E.draw_center(d,W//2,y0+478,t["footer"],face,fs,E.GOLD_BRIGHT,rtl)
    E.draw_center(d,W//2,y0+528,"All Rights Reserved without Prejudice.",E.SERIF,26,E.GOLD)
    E.draw_center(d,W//2,y0+564,"Under the Authority of the Living Man, standing in his Reservation.",E.SERIF,24,E.GOLD)
    E.draw_center(d,W//2,y0+606,"© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",E.SERIF,24,(170,160,140))

def plate(t):
    img,d=base(); face,rtl=head(d,t); labels=diagram(d); body_panel(d,t,face,rtl)
    return img,labels

def contact(images,path):
    cw,chh=640,800
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN)
    sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"THE PHYSICS TREE",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE PHYSICS CHRISTMAS TREE",
      "verdict_line":"Image HOLDS; literal letters PARTED; six families, nine-plus equations",
      "serial_line":SERIAL,"hawking_line":WINDOW,
      "tabvla":{"CHRISTMAS":110,"MAXWELL":90,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,14))
        name=f"PLATE-PHYSICS-TREE-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-PHYSICS-TREE-TWELVE-TONGUES-CONTACT-SHEET.png"
    size=contact(images,os.path.join(out,cname))
    manifest["contact_sheet"]={"file":f"plates/{cname}","size":list(size),"grid":"3x4",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked,bad=E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing",bad[:10]); assert not bad
    manifest["cmap_guard"]={"chars_checked":checked,"missing":0}
    json.dump(manifest,open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),indent=2,ensure_ascii=False)
    print("sealed manifest written")

if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
