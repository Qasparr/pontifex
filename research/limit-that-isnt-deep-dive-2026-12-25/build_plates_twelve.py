#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE LIMIT THAT ISN'T — TWELVE TONGUES PLATES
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
DOCTRINE: every straight road agrees at 0 and is still wrong; the
curved road stays at 1/2; no single limit exists. Agreement of roads
is not arrival. Translations tier CONSTRUCTED, printed on plate.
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
assert ordinal("CENTRE")==65 and ordinal("EXIST")==77 and ordinal("PROVE")==76
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "CENTRE 65 · EXIST 77 = AXONEME · PROVE 76"
FORMULA = "z = x²y / (x⁴ + y²)"
PATHS = "y = kx → 0 · y = x² → ½ · y = mx² → m/(1+m²)"

T = [
 dict(tongue="Greek", title="Τὸ ὅριον τὸ μὴ ὄν",
  subtitle="Πᾶσα εὐθεῖα ὁδὸς εἰς μηδέν",
  body=["Πᾶσα εὐθεῖα ὁδὸς εἰς 0 φθάνει.","Ἡ καμπύλη ὁδὸς εἰς ½ μένει.","Οὐδὲν ἓν ὅριον ὑπάρχει."],
  verdict="HOLDS 0 · HOLDS ½ · ὅριον DNE",
  footer="Ἡ ὁμολογία τῶν ὁδῶν οὐκ ἄφιξίς ἐστιν."),
 dict(tongue="Hebrew", title="הגבול שאינו",
  subtitle="כל דרך ישרה אל אפס",
  body=["כל דרך ישרה מגיעה אל 0.","הדרך העקומה נשארת ב־½.","אין גבול אחד קיים."],
  verdict="HOLDS 0 · HOLDS ½ · DNE",
  footer="הסכמת הדרכים אינה הגעה."),
 dict(tongue="Arabic", title="النهاية التي لا توجد",
  subtitle="كل طريق مستقيم إلى الصفر",
  body=["كل طريق مستقيم يصل إلى 0.","الطريق المنحني يبقى عند ½.","لا توجد نهاية واحدة."],
  verdict="HOLDS 0 · HOLDS ½ · DNE",
  footer="اتفاق الطرق ليس وصولًا."),
 dict(tongue="Latin", title="LIMES QVI NON EST",
  subtitle="OMNIS VIA RECTA AD NIHILVM",
  body=["OMNIS VIA RECTA AD 0 PERVENIT.","VIA CVRVA AD ½ MANET.","NVLLVS VNVS LIMES EXISTIT."],
  verdict="HOLDS 0 · HOLDS ½ · LIMES DNE",
  footer="CONCORDIA VIARVM NON EST ADVENTVS."),
 dict(tongue="Japanese", title="存在しない極限",
  subtitle="すべての直線は0へ",
  body=["すべての直線の道は0に着く。","曲がった道は½にとどまる。","単一の極限は存在しない。"],
  verdict="HOLDS 0 · HOLDS ½ · 極限DNE",
  footer="道の一致は到着ではない。"),
 dict(tongue="Korean", title="존재하지 않는 극한",
  subtitle="모든 직선은 0으로",
  body=["모든 직선 길은 0에 도착한다.","굽은 길은 ½에 머문다.","단일한 극한은 존재하지 않는다."],
  verdict="HOLDS 0 · HOLDS ½ · 극한 DNE",
  footer="길들의 일치는 도착이 아니다."),
 dict(tongue="English", title="The Limit That Isn't",
  subtitle="Every straight road arrives at zero",
  body=["Every straight road arrives at 0.","The curved road stays at ½.","No single limit exists."],
  verdict="Straight HOLDS 0 · curved HOLDS ½ · DNE",
  footer="Agreement of roads is not arrival."),
 dict(tongue="Spanish", title="El límite que no existe",
  subtitle="Todo camino recto llega a cero",
  body=["Todo camino recto llega a 0.","El camino curvo permanece en ½.","No existe un único límite."],
  verdict="HOLDS 0 · HOLDS ½ · límite DNE",
  footer="El acuerdo de caminos no es llegada."),
 dict(tongue="French", title="La limite qui n'existe pas",
  subtitle="Toute route droite arrive à zéro",
  body=["Toute route droite arrive à 0.","La route courbe reste à ½.","Aucune limite unique n'existe."],
  verdict="HOLDS 0 · HOLDS ½ · limite DNE",
  footer="L'accord des routes n'est pas l'arrivée."),
 dict(tongue="German", title="Der Grenzwert, der nicht ist",
  subtitle="Jeder gerade Weg führt zur Null",
  body=["Jeder gerade Weg kommt bei 0 an.","Der gekrümmte Weg bleibt bei ½.","Kein einziger Grenzwert existiert."],
  verdict="HOLDS 0 · HOLDS ½ · Grenzwert DNE",
  footer="Einigkeit der Wege ist keine Ankunft."),
 dict(tongue="Russian", title="Предел, которого нет",
  subtitle="Всякая прямая дорога — к нулю",
  body=["Всякая прямая дорога приходит к 0.","Кривая дорога остаётся на ½.","Единого предела не существует."],
  verdict="HOLDS 0 · HOLDS ½ · предел DNE",
  footer="Согласие дорог — не прибытие."),
 dict(tongue="Mandarin", title="不存在的极限",
  subtitle="每条直路都到达零",
  body=["每条直路都到达0。","弯曲之路停留在½。","单一极限不存在。"],
  verdict="HOLDS 0 · HOLDS ½ · 极限DNE",
  footer="道路的一致不是到达。"),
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
    E.draw_block(d,W-215,86,["THE LIMIT","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: 12 straight spokes 1-12 -> height 0, exactly 1 curved
    parabola -> height 1/2, hollow anchor 13 centre, 1 delta ring."""
    cx, cy, R = W//2, 830, 330
    # delta ring
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=(120,200,255),width=3)
    E.draw_center(d,cx+R-10,cy-R-34,"δ",E.SERIF_BOLD,36,(120,200,255))
    # axes
    d.line([cx-R-70,cy,cx+R+70,cy],fill=(150,140,120),width=2)
    d.line([cx,cy-R-70,cx,cy+R+70],fill=(150,140,120),width=2)
    # 12 spokes counted
    labels=[]
    for i in range(12):
        a = math.radians(i*30+15)
        x2, y2 = cx+R*math.cos(a), cy+R*math.sin(a)
        d.line([cx,cy,x2,y2],fill=(220,80,80),width=4)
        lx, ly = cx+(R+52)*math.cos(a), cy+(R+52)*math.sin(a)
        d.ellipse([lx-27,ly-27,lx+27,ly+27],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,lx,ly,str(i+1),E.SERIF_BOLD,28,E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels==list(range(1,13))
    # exactly 1 parabola y=x^2 tangent to x-axis through centre
    pts=[]
    for k in range(161):
        t=-0.82+1.64*k/160
        pts.append((cx+t*R*0.92, cy-(t*t)*R*0.92))
    d.line(pts,fill=(255,220,80),width=7)
    E.draw_center(d,cx+R*0.62,cy-R*0.52,"y = x² → ½",E.SERIF_BOLD,36,(255,220,80))
    E.draw_center(d,cx-R*0.66,cy+R*0.34,"y = kx → 0",E.SERIF_BOLD,36,(255,140,140))
    # hollow anchor 13: f undefined at centre
    d.ellipse([cx-44,cy-44,cx+44,cy+44],fill=E.OBSIDIAN,outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy,"13",E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    E.draw_center(d,cx,1262,FORMULA,E.SERIF_BOLD,38,E.CREAM)
    E.draw_center(d,cx,1308,PATHS,E.SERIF,30,E.GOLD_BRIGHT)
    return labels+[13]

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
    E.draw_center(sd,sheet.width//2,78,"THE LIMIT THAT ISN'T",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE LIMIT THAT ISN'T",
      "verdict_line":"Every straight road 0, curved road 1/2, no single limit exists",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"12 spokes 1-12, 1 parabola, hollow anchor 13, 1 delta ring",
      "tabvla":{"CENTRE":65,"EXIST":77,"PROVE":76,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,14))
        name=f"PLATE-LIMIT-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-LIMIT-TWELVE-TONGUES-CONTACT-SHEET.png"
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
