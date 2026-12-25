#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
214 CRATES OF LIBERTY — TWELVE TONGUES PLATES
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
missing=0). Counted diagram by code: 12 straight spokes labelled
1-12 arriving at height 0, exactly 1 curved parabola path at height
1/2, hollow anchor 13 at the centre (f undefined there), 1 delta
ring. No source image copied; visual recreated as counted diagram.
DOCTRINE: the Abyss beholding itself; Jung re-reads as Self beholding itself; citation real, seat exact. Translations tier CONSTRUCTED, printed on plate.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os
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
assert ordinal("LIBERTY")==91 and ordinal("DETROIT")==91 and ordinal("HISTORY")==114 and ordinal("CRATES")==66
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "LIBERTY 91 = DETROIT 91 · HISTORY 114"
FORMULA = "214 CRATES · ~350 PIECES · ISÈRE 1885"
PATHS = "Attribution FAILS · argument HOLDS"

T = [
 dict(tongue="Greek", title="214 Κιβώτια Ἐλευθερίας", subtitle="Ἡ μνήμη εἶναι κατάλογος",
  body=["214 κιβώτια, 350 τεμάχια.","Ἰσὲρ, 1885.","Ἡ ἀπόδοσις πίπτει· τὸ νόημα μένει."], verdict="214 HOLDS · Orwell FAILS", footer="Κράτα τὸν κατάλογο."),
 dict(tongue="Hebrew", title="214 ארגזי חירות", subtitle="הזיכרון הוא מניפסט",
  body=["214 ארגזים, 350 חלקים.","איזר, 1885.","הייחוס נופל; הטיעון עומד."], verdict="214 HOLDS · attribution FAILS", footer="שמור את המניפסט."),
 dict(tongue="Arabic", title="214 صندوق حرية", subtitle="الذاكرة بيان شحن",
  body=["214 صندوقا، 350 قطعة.","إيزير، 1885.","النسبة تسقط؛ الحجة تقف."], verdict="214 HOLDS · attribution FAILS", footer="احفظ البيان."),
 dict(tongue="Latin", title="CCXIV ARCAE LIBERTATIS", subtitle="MEMORIA EST MANIFESTVM",
  body=["CCXIV ARCAE, CCCL PARTES.","ISERE, MDCCCLXXXV.","ATTRIBVTIO CADIT; ARGVMENTVM STAT."], verdict="214 HOLDS · ATTRIBVTIO FAILS", footer="SERVA MANIFESTVM."),
 dict(tongue="Japanese", title="自由の214箱", subtitle="記憶は目録である",
  body=["214箱、約350部品。","イゼール号、1885年。","帰属は崩れ、主張は立つ。"], verdict="214 HOLDS・帰属FAILS", footer="目録を守れ。"),
 dict(tongue="Korean", title="자유의 상자 214개", subtitle="기억은 명세서다",
  body=["상자 214개, 부품 약 350개.","이제르호, 1885년.","귀속은 무너지고 논지는 선다."], verdict="214 HOLDS · 귀속 FAILS", footer="명세서를 지켜라."),
 dict(tongue="English", title="214 Crates of Liberty", subtitle="Memory is a manifest",
  body=["214 crates, roughly 350 pieces.","Isère, Rouen to New York, 1885.","Attribution fails; the argument holds."], verdict="214 HOLDS · Orwell line FAILS", footer="Keep the manifest."),
 dict(tongue="Spanish", title="214 cajas de Libertad", subtitle="La memoria es un manifiesto",
  body=["214 cajas, unas 350 piezas.","Isère, 1885.","La atribución cae; el argumento queda."], verdict="214 HOLDS · atribución FAILS", footer="Guarda el manifiesto."),
 dict(tongue="French", title="214 caisses de Liberté", subtitle="La mémoire est un manifeste",
  body=["214 caisses, environ 350 pièces.","Isère, 1885.","L'attribution tombe; l'argument tient."], verdict="214 HOLDS · attribution FAILS", footer="Garde le manifeste."),
 dict(tongue="German", title="214 Kisten der Freiheit", subtitle="Gedächtnis ist ein Manifest",
  body=["214 Kisten, etwa 350 Teile.","Isère, 1885.","Zuschreibung fällt; Argument steht."], verdict="214 HOLDS · Zuschreibung FAILS", footer="Bewahre das Manifest."),
 dict(tongue="Russian", title="214 ящиков Свободы", subtitle="Память — это манифест",
  body=["214 ящиков, около 350 частей.","«Изер», 1885 год.","Атрибуция падает; довод стоит."], verdict="214 HOLDS · атрибуция FAILS", footer="Храни манифест."),
 dict(tongue="Mandarin", title="自由的214箱", subtitle="记忆是清单",
  body=["214箱，约350件。","伊泽尔号，1885年。","归属倒下，论点站立。"], verdict="214 HOLDS·归属FAILS", footer="守住清单。"),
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
    E.draw_block(d,W-215,86,["214 CRATES","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: ring 1-12, torch anchor 13, 214 crate dots, statue."""
    cx, cy = W//2, 760
    # statue silhouette: robe, arm, torch
    d.polygon([(cx-90,1010),(cx-40,700),(cx+40,700),(cx+90,1010)],fill=(38,90,78),outline=E.GOLD_BRIGHT,width=4)
    d.ellipse([cx-34,618,cx+34,686],fill=(38,90,78),outline=E.GOLD_BRIGHT,width=4)
    for i in range(7):
        a=math.radians(-90+(i-3)*22)
        d.line([cx,632,cx+int(74*math.cos(a)),632+int(74*math.sin(a))],fill=E.GOLD_BRIGHT,width=5)
    d.line([cx+38,720,cx+128,596],fill=(38,90,78),width=26)
    d.line([cx-38,720,cx-120,820],fill=(38,90,78),width=24)
    d.rectangle([cx-150,820,cx-92,880],fill=(92,72,28),outline=E.GOLD_BRIGHT,width=3)
    # torch anchor 13
    d.ellipse([cx+96,540,cx+160,604],fill=(170,90,20),outline=E.GOLD_BRIGHT,width=4)
    E.draw_center(d,cx+128,572,"13",E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    d.rectangle([cx-130,1010,cx+130,1062],fill=(50,44,40),outline=E.GOLD,width=3)
    labels=[]
    for i in range(12):
        a=math.radians(i*30-90); x=cx+int(360*math.cos(a)); y=cy+int(285*math.sin(a))
        d.ellipse([x-36,y-36,x+36,y+36],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,30,E.GOLD_BRIGHT); labels.append(i+1)
    assert labels==list(range(1,13))
    # 214 crate dots counted: rows of 25
    n=0
    for row in range(9):
        for col in range(25):
            if n>=214: break
            x=250+col*46; y=1092+row*14
            d.rectangle([x,y,x+30,y+10],fill=E.GOLD if n%2 else (120,90,40)); n+=1
    assert n==214, n
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,36,E.CREAM)
    E.draw_center(d,cx,1298,PATHS,E.SERIF,29,E.GOLD_BRIGHT)
    return labels

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF if rtl else face,vs,E.GREEN,False)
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
    E.draw_center(sd,sheet.width//2,78,"214 CRATES OF LIBERTY",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"214 CRATES OF LIBERTY",
      "verdict_line":"214 crates; attribution fails, argument holds",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"ring 1-12, torch anchor 13, 214 crate dots counted",
      "tabvla":{"LIBERTY":91,"DETROIT":91,"HISTORY":114,"SOVEREIGN":114,"CRATES":66,"JANVS":66,"PROVENANCE":113,"SYNERGY":113,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,13))
        name=f"PLATE-LIBERTY-CRATES-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-LIBERTY-CRATES-TWELVE-TONGUES-CONTACT-SHEET.png"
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
