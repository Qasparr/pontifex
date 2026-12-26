#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE SPIKE, WEIGHED — TWELVE TONGUES PLATES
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
assert ordinal("VOLLEY")==91 and ordinal("WEIGHTS")==91 and ordinal("HANGTIME")==77 and ordinal("PROVENANCE")==113
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "VOLLEY 91 = WEIGHTS = VISVS · HANGTIME 77 = COURT"
FORMULA = "t = 2√(2h/g) · net 2.24 m · ball 260–280 g"
PATHS = "apex dwell · two directions · provenance NOT-SEATED"

T = [
 dict(tongue="Greek", title="Τὸ Κτύπημα, Ζυγίζεται", subtitle="Δὲν πετᾷ· πίπτει ὡραίως", body=["Χρόνος αἰωρήσεως: t = 2√(2h/g).","Δίχτυον 2,24 μ.· σφαῖρα 260–280 γρ.","Ἡ προέλευσις οὐκ ἑδράζεται."], verdict="flight FAILS literal · HOLDS figurative", footer="Ἡ κορυφὴ ἀργεῖ, ἡ βαρύτης οὔ."),
 dict(tongue="Hebrew", title="המכה נשקלת", subtitle="היא לא עפה; היא נופלת יפה", body=["זמן התלייה נמדד בנוסחה.","הרשת והכדור נמדדים.","המקור לא התבסס."], verdict="flight FAILS literal · HOLDS figurative", footer="השיא מתמהמה, הכבידה לא."),
 dict(tongue="Arabic", title="الضربة توزن", subtitle="لا تطير؛ تسقط بجمال", body=["زمن التعليق يقاس بالمعادلة.","الشبكة والكرة تقاسان.","المصدر غير مثبت."], verdict="flight FAILS literal · HOLDS figurative", footer="القمة تتمهل، والجاذبية لا."),
 dict(tongue="Latin", title="ICTVS PONDERATVR", subtitle="NON VOLAT; PVLCHRE CADIT", body=["TEMPUS PENDENDI: t = 2√(2h/g).","RETE 2,24 M · PILA 260–280 G.","ORIGO NON SEDET."], verdict="VOLATVS FAILS · FIGVRA HOLDS", footer="APEX MORATVR, GRAVITAS NON."),
 dict(tongue="Japanese", title="スパイク、秤にかけられて", subtitle="飛ばない。美しく落ちる", body=["滞空時間 t = 2√(2h/g)。","ネット2.24m・ボール260–280g。","出所は未確定。"], verdict="flight FAILS literal · HOLDS figurative", footer="頂点は滞り、重力は滞らない。"),
 dict(tongue="Korean", title="스파이크, 무게를 달다", subtitle="날지 않는다; 아름답게 떨어진다", body=["체공 시간 t = 2√(2h/g).","네트 2.24m · 공 260–280g.","출처는 미확정."], verdict="flight FAILS literal · HOLDS figurative", footer="정점은 머물고 중력은 머물지 않는다."),
 dict(tongue="English", title="The Spike, Weighed", subtitle="She does not fly; she falls beautifully", body=["Hang time t = 2√(2h/g).","Net 2.24 m · ball 260–280 g.","Provenance NOT-SEATED."], verdict="Flight FAILS literal · HOLDS figurative", footer="The apex lingers; gravity does not."),
 dict(tongue="Spanish", title="El Remate, Pesado", subtitle="No vuela; cae hermosamente", body=["Tiempo en el aire t = 2√(2h/g).","Red 2,24 m · balón 260–280 g.","Procedencia no asentada."], verdict="Vuelo FAILS literal · HOLDS figurado", footer="El ápice se demora; la gravedad no."),
 dict(tongue="French", title="L'Attaque, Pesée", subtitle="Elle ne vole pas; elle tombe bellement", body=["Temps en l'air t = 2√(2h/g).","Filet 2,24 m · ballon 260–280 g.","Provenance non assise."], verdict="Vol FAILS littéral · HOLDS figuré", footer="Le sommet s'attarde; la gravité non."),
 dict(tongue="German", title="Der Schlag, Gewogen", subtitle="Sie fliegt nicht; sie fällt schön", body=["Hangzeit t = 2√(2h/g).","Netz 2,24 m · Ball 260–280 g.","Herkunft nicht gesetzt."], verdict="Flug FAILS wörtlich · HOLDS bildlich", footer="Der Gipfel verweilt; die Schwerkraft nicht."),
 dict(tongue="Russian", title="Удар, Взвешенный", subtitle="Она не летит; она красиво падает", body=["Время в воздухе t = 2√(2h/g).","Сетка 2,24 м · мяч 260–280 г.","Происхождение не установлено."], verdict="Полёт FAILS буквально · HOLDS образно", footer="Вершина медлит; гравитация нет."),
 dict(tongue="Mandarin", title="扣球称重", subtitle="她不飞；她美地落下", body=["滞空时间 t = 2√(2h/g)。","网高2.24米·球260–280克。","来源未定。"], verdict="flight FAILS literal · HOLDS figurative", footer="顶点徘徊，重力不徘徊。"),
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
    E.draw_block(d,W-215,86,["THE SPIKE, WEIGHED","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: parabola 12 stations, ring 1-12, ball anchor 13, net."""
    cx, cy, R = W//2, 800, 300
    # court + net
    d.line([cx-430,cy+330,cx+430,cy+330],fill=E.GOLD,width=4)
    d.line([cx,cy-40,cx,cy+330],fill=E.GOLD_BRIGHT,width=5)
    for yy in range(cy-20,cy+330,44):
        d.line([cx-70,yy,cx+70,yy],fill=(90,80,60),width=2)
    d.line([cx-70,cy-40,cx+70,cy-40],fill=E.CREAM,width=7)
    # parabola stations 1..12 left approach to apex near ball
    labels=[]
    for i in range(12):
        u=i/11; x=int(cx-420+u*360); y=int(cy+300-560*(1-(2*u-1)**2)*0.92-40*u)
        d.ellipse([x-30,y-30,x+30,y+30],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,26,E.GOLD_BRIGHT); labels.append(i+1)
    # ball anchor 13 above net
    bx,by=cx+70,cy-190
    d.ellipse([bx-78,by-78,bx+78,by+78],fill=(210,170,40),outline=E.GOLD_BRIGHT,width=5)
    d.arc([bx-78,by-78,bx+78,by+78],20,160,fill=(40,60,140),width=10)
    d.arc([bx-78,by-78,bx+78,by+78],200,340,fill=(40,60,140),width=10)
    E.draw_center(d,bx,by,"13",E.SERIF_BOLD,42,(20,16,10))
    # two direction arrows from ball
    d.line([bx+60,by+40,bx+330,by+300],fill=E.GREEN,width=6)
    d.polygon([(bx+330,by+300),(bx+286,by+292),(bx+312,by+258)],fill=E.GREEN)
    d.line([bx+30,by+70,bx+150,by+360],fill=E.GOLD_BRIGHT,width=6)
    d.polygon([(bx+150,by+360),(bx+116,by+326),(bx+164,by+318)],fill=E.GOLD_BRIGHT)
    assert labels==list(range(1,13))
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
    E.draw_center(sd,sheet.width//2,78,"THE SPIKE, WEIGHED",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE SPIKE, WEIGHED",
      "verdict_line":"she does not fly; she falls beautifully",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"parabola stations 1-12, ball anchor 13, net, two direction arrows",
      "tabvla":{"VOLLEY":91,"WEIGHTS":91,"VISVS":91,"HANGTIME":77,"COURT":77,"POWER":77,"PROVENANCE":113,"SPIKE":60,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,13))
        name=f"PLATE-SPIKE-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-SPIKE-TWELVE-TONGUES-CONTACT-SHEET.png"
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
