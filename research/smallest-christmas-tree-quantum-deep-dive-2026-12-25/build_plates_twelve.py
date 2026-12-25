#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CHRISTMASCENE — TWELVE TONGUES PLATES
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
missing=0). Counted diagram by code: ring 1-12 + anchor 13 seated
as the star; tree schematic of exactly 39 counted carbon seats
(rows 1+2+3+4+5+6+7+5+3+3), schematic tier — not the molecule's
exact geometry, printed so. No source image copied.
DOCTRINE: the lights are quantum states picked out by STM voltage,
coloured by assignment. Pattern HOLDS; emission FAILS literal;
world-record seat NOT-SEATED. Translations tier CONSTRUCTED.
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
assert ordinal("CHRISTMAS") == 110
assert ordinal("EVERGREEN") == 99 and ordinal("CARBON") == 53
ROWS = [1,2,3,4,5,6,7,5,3,3]
assert sum(ROWS) == 39
TABVLA = "CHRISTMAS 110 = TRVVTH"
SCALE = "39 C · 1.3 nm · 50,000 / HAIR"

T = [
 dict(tongue="Greek", title="Τὸ ἐλάχιστον δένδρον",
  subtitle="Μόριον ἓν, καταστάσεις κβαντικαί",
  body=["39 ἄνθρακες, μόριον ἕν, νανόμετρον ἕν.",
        "Ἡ τάσις ἐκλέγει τὴν κατάστασιν· τὸ χρῶμα δίδοται.",
        "Οὐδὲν φῶς ἐκπέμπεται· τὸ σχῆμα φῶς ἐστιν."],
  verdict="HOLDS τὸ σχῆμα· ἡ ἐκπομπὴ FAILS· τὸ ρεκόρ NOT-SEATED",
  footer="Τὸ ἐλάχιστον δένδρον τὸν ἀρχαιότατον ἀστέρα φέρει."),
 dict(tongue="Hebrew", title="העץ הקטן ביותר",
  subtitle="מולקולה אחת, מצבים קוונטיים",
  body=["39 פחמנים, מולקולה אחת, ננומטר אחד.",
        "המתח בוחר את המצב; הצבע מוקצה.",
        "אין פליטת אור — התבנית היא האור."],
  verdict="HOLDS התבנית; הפליטה FAILS; השיא SEATED-NOT",
  footer="העץ הקטן ביותר נושא את הכוכב העתיק ביותר."),
 dict(tongue="Arabic", title="أصغر شجرة",
  subtitle="جزيء واحد، حالات كمومية",
  body=["39 كربونًا، جزيء واحد، نانومتر واحد.",
        "الجهد يختار الحالة؛ واللون يُسند.",
        "لا ينبعث ضوء — النمط هو الضوء."],
  verdict="HOLDS النمط؛ الانبعاث FAILS؛ الرقم NOT-SEATED",
  footer="أصغر شجرة تحمل أقدم نجمة."),
 dict(tongue="Latin", title="ARBOR MINIMA",
  subtitle="MOLECVLA VNA, STATVS QVANTICI",
  body=["XXXIX CARBONES, MOLECVLA VNA, NANOMETRVM VNVM.",
        "TENSIO STATVM ELIGIT; COLOR DATVR.",
        "NVLLA LVX EMITTITVR; FORMA LVX EST."],
  verdict="HOLDS FORMA; EMISSIO FAILS; RECORDVM NOT-SEATED",
  footer="ARBOR MINIMA STELLAM ANTIQVISSIMAM FERT."),
 dict(tongue="Japanese", title="最小のクリスマスツリー",
  subtitle="一分子、量子状態の灯り",
  body=["炭素39個、一分子、約1ナノメートル。",
        "電圧が状態を選び、色は割り当てられる。",
        "光は放たれない——模様こそが灯り。"],
  verdict="HOLDS：模様。発光はFAILS。記録はNOT-SEATED",
  footer="最小の木が最古の星を戴く。"),
 dict(tongue="Korean", title="가장 작은 크리스마스트리",
  subtitle="분자 하나, 양자 상태의 불빛",
  body=["탄소 39개, 분자 하나, 약 1나노미터.",
        "전압이 상태를 고르고, 색은 지정된다.",
        "빛은 방출되지 않는다 — 무늬가 곧 빛이다."],
  verdict="HOLDS: 무늬. 발광은 FAILS. 기록은 NOT-SEATED",
  footer="가장 작은 나무가 가장 오래된 별을 인다."),
 dict(tongue="English", title="Christmascene",
  subtitle="The smallest tree, lit by quantum states",
  body=["39 carbons, one molecule, one nanometre.",
        "Voltage picks the state; colour is assigned.",
        "No light is emitted — the pattern is the light."],
  verdict="Pattern HOLDS · emission FAILS · record NOT-SEATED",
  footer="The smallest tree carries the oldest star."),
 dict(tongue="Spanish", title="El árbol más pequeño",
  subtitle="Una molécula, estados cuánticos",
  body=["39 carbonos, una molécula, un nanómetro.",
        "El voltaje elige el estado; el color se asigna.",
        "No se emite luz: el patrón es la luz."],
  verdict="HOLDS el patrón · emisión FAILS · récord NOT-SEATED",
  footer="El árbol más pequeño lleva la estrella más antigua."),
 dict(tongue="French", title="Le plus petit sapin",
  subtitle="Une molécule, des états quantiques",
  body=["39 carbones, une molécule, un nanomètre.",
        "La tension choisit l'état ; la couleur s'assigne.",
        "Aucune lumière émise — le motif est la lumière."],
  verdict="HOLDS le motif · émission FAILS · record NOT-SEATED",
  footer="Le plus petit arbre porte la plus vieille étoile."),
 dict(tongue="German", title="Der kleinste Baum",
  subtitle="Ein Molekül, Quantenzustände als Lichter",
  body=["39 Kohlenstoffe, ein Molekül, ein Nanometer.",
        "Spannung wählt den Zustand; Farbe wird zugewiesen.",
        "Kein Licht wird emittiert — das Muster ist das Licht."],
  verdict="HOLDS das Muster · Emission FAILS · Rekord NOT-SEATED",
  footer="Der kleinste Baum trägt den ältesten Stern."),
 dict(tongue="Russian", title="Самая маленькая ёлка",
  subtitle="Одна молекула, квантовые состояния",
  body=["39 углеродов, одна молекула, один нанометр.",
        "Напряжение выбирает состояние; цвет назначается.",
        "Свет не испускается — узор и есть свет."],
  verdict="HOLDS узор · излучение FAILS · рекорд NOT-SEATED",
  footer="Самая маленькая ёлка несёт древнейшую звезду."),
 dict(tongue="Mandarin", title="最小的圣诞树",
  subtitle="一个分子，量子态之光",
  body=["39个碳，一个分子，一纳米。",
        "电压选择状态；颜色由指定赋予。",
        "不发光——图样即是光。"],
  verdict="HOLDS：图样。发光FAILS。纪录NOT-SEATED",
  footer="最小的树承载最古老的星。"),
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
    E.draw_block(d,W-215,86,["CHRISTMASCENE","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted ring 1-12; anchor 13 as star; 39 carbon seats schematic."""
    cx,cy,R = W//2,845,360
    labels=[]
    for i in range(12):
        a=-math.pi/2+i*2*math.pi/12
        x,y=cx+R*math.cos(a),cy+R*math.sin(a)
        d.ellipse([x-38,y-38,x+38,y+38],fill=(28,24,40),outline=E.GOLD,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,32,E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels==list(range(1,13))
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=(90,78,52),width=2)
    # tree silhouette tiers (scenery, code-drawn)
    for (ty,tw,th) in [(cy-190,150,190),(cy-90,210,210),(cy+20,270,220)]:
        d.polygon([(cx,ty),(cx-tw,ty+th),(cx+tw,ty+th)],
                  fill=(10,44,30),outline=E.GREEN,width=3)
    d.rectangle([cx-26,cy+238,cx+26,cy+292],fill=(70,48,28),outline=E.GOLD,width=2)
    # 39 counted carbon seats, rows top to trunk
    lights=[(255,90,90),(255,200,80),(120,220,255),(200,140,255),(140,255,170)]
    nodes=[]; y=cy-168
    for r,count in enumerate(ROWS):
        spread=34*count
        for k in range(count):
            x=cx if count==1 else cx-spread/2+spread*k/(count-1)
            nodes.append((x,y))
        y+=46 if r<6 else 40
    assert len(nodes)==39, len(nodes)
    for i in range(len(nodes)-1):
        if abs(nodes[i][1]-nodes[i+1][1])<60:
            d.line([nodes[i],nodes[i+1]],fill=(120,200,160),width=2)
    for i,(x,y) in enumerate(nodes):
        c=lights[i%len(lights)]
        d.ellipse([x-13,y-13,x+13,y+13],fill=c,outline=E.GOLD_BRIGHT,width=2)
    # anchor 13 star above tree
    E.star(d,cx,cy-238,44,E.GOLD_BRIGHT,points=5)
    E.draw_center(d,cx,cy-238,"13",E.SERIF_BOLD,30,(40,30,10))
    E.draw_center(d,cx,cy+405,SCALE,E.SERIF_BOLD,34,E.CREAM)
    E.draw_center(d,cx,cy+445,"39 CARBON SEATS COUNTED · SCHEMATIC TIER",E.SERIF,24,(170,160,140))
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
    E.draw_center(sd,sheet.width//2,78,"CHRISTMASCENE",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"CHRISTMASCENE",
      "verdict_line":"Pattern HOLDS; emission FAILS; record NOT-SEATED",
      "scale":SCALE,"carbon_seats":39,"rows":ROWS,
      "tabvla":{"CHRISTMAS":110,"TRVVTH":110,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,14))
        name=f"PLATE-CHRISTMASCENE-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-CHRISTMASCENE-TWELVE-TONGUES-CONTACT-SHEET.png"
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
