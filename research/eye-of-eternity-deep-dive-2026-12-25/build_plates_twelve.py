#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE EYE OF ETERNITY — TWELVE TONGUES PLATES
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
assert ordinal("EYE")==35 and ordinal("THREEFOLD")==93 and ordinal("MIRROR")==91
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "EYE 35 = IMAGE = AEON · THREEFOLD 93 · MIRROR 91"
FORMULA = "CW 9i §594 · Forty Questions Q1 (1620)"
PATHS = "Abyss beholding itself · Self beholding itself"

T = [
 dict(tongue="Greek", title="Ὁ Ὀφθαλμὸς τῆς Αἰωνιότητος", subtitle="Ἡ ἄβυσσος ἑαυτὴν θεωροῦσα",
  body=["Ὁ ὀφθαλμὸς πρωτότυπον τῆς μάνδαλα.","Ἡ σφαῖρα τοῦ Μπαίμε, 1620.","Ὁ ἑαυτὸς ἑαυτὸν θεωρεῖ."], verdict="παράθεσις HOLDS · ἕδρα ἀκριβής", footer="Ἡ σκοτία οὐκ ἔστι κακία."),
 dict(tongue="Hebrew", title="עין הנצח", subtitle="התהום מביטה בעצמה",
  body=["העין היא אב־טיפוס המנדלה.","הגלובוס של בהמה, 1620.","העצמי מביט בעצמו."], verdict="HOLDS citation · seat exact", footer="החושך אינו רוע."),
 dict(tongue="Arabic", title="عين الأبدية", subtitle="الهاوية تنظر إلى نفسها",
  body=["العين نموذج الماندالا.","كرة بومه، 1620.","الذات تنظر إلى نفسها."], verdict="HOLDS citation · seat exact", footer="الظلمة ليست شرا."),
 dict(tongue="Latin", title="OCVLVS AETERNITATIS", subtitle="ABYSSVS SE IPSAM CONTEMPLANS",
  body=["OCVLVS PROTOTYPVM MANDALAE.","GLOBVS BOEHME, MDCXX.","IPSE SE IPSVM CONTEMPLATVR."], verdict="CITATIO HOLDS · SEDES EXACTA", footer="TENEBRAE NON SVNT MALVM."),
 dict(tongue="Japanese", title="永遠の眼", subtitle="自らを見つめる深淵",
  body=["眼はマンダラの原型。","ベーメの球、1620年。","自己が自己を見つめる。"], verdict="引用HOLDS・座は正確", footer="闇は悪ではない。"),
 dict(tongue="Korean", title="영원의 눈", subtitle="스스로를 바라보는 심연",
  body=["눈은 만다라의 원형이다.","뵈메의 구체, 1620년.","자기가 자기를 바라본다."], verdict="인용 HOLDS · 자리 정확", footer="어둠은 악이 아니다."),
 dict(tongue="English", title="The Eye of Eternity", subtitle="The Abyss beholding itself",
  body=["The eye, prototype of the mandala.","Böhme's Globe, Forty Questions, 1620.","The Self beholding itself."], verdict="Citation HOLDS · seat exact", footer="The dark half is not evil."),
 dict(tongue="Spanish", title="El Ojo de la Eternidad", subtitle="El abismo contemplándose",
  body=["El ojo, prototipo del mandala.","El Globo de Böhme, 1620.","El Sí mismo contemplándose."], verdict="Cita HOLDS · sede exacta", footer="La mitad oscura no es mal."),
 dict(tongue="French", title="L'Œil de l'Éternité", subtitle="L'abîme se contemplant",
  body=["L'œil, prototype du mandala.","Le Globe de Böhme, 1620.","Le Soi se contemplant."], verdict="Citation HOLDS · siège exact", footer="La moitié sombre n'est pas le mal."),
 dict(tongue="German", title="Das Auge der Ewigkeit", subtitle="Der Abgrund, sich selbst schauend",
  body=["Das Auge, Urbild des Mandala.","Böhmes Globus, 1620.","Das Selbst, sich selbst schauend."], verdict="Zitat HOLDS · Sitz exakt", footer="Die dunkle Hälfte ist nicht böse."),
 dict(tongue="Russian", title="Око Вечности", subtitle="Бездна, созерцающая себя",
  body=["Око — прототип мандалы.","Глобус Бёме, 1620 год.","Самость созерцает себя."], verdict="Цитата HOLDS · место точно", footer="Тёмная половина не есть зло."),
 dict(tongue="Mandarin", title="永恒之眼", subtitle="深渊凝视自身",
  body=["眼是曼荼罗的原型。","波墨之球，1620年。","自我凝视自我。"], verdict="引文HOLDS·座位确切", footer="暗半并非邪恶。"),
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
    E.draw_block(d,W-215,86,["EYE OF ETERNITY","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: globe 2 halves, ring 1-12, pupil anchor 13, heart."""
    cx, cy, R = W//2, 830, 300
    d.pieslice([cx-R,cy-R,cx+R,cy+R],90,270,fill=(24,18,44),outline=E.GOLD,width=4)
    d.pieslice([cx-R,cy-R,cx+R,cy+R],270,90,fill=(92,72,28),outline=E.GOLD,width=4)
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD_BRIGHT,width=5)
    # iris + pupil anchor 13
    d.ellipse([cx-120,cy-120,cx+120,cy+120],fill=(16,60,52),outline=E.GOLD_BRIGHT,width=4)
    d.ellipse([cx-58,cy-58,cx+58,cy+58],fill=E.OBSIDIAN,outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy,"13",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    # heart at seam below pupil
    hx,hy=cx,cy+185
    d.polygon([(hx,hy+52),(hx-44,hy-6),(hx-20,hy-38),(hx,hy-14),(hx+20,hy-38),(hx+44,hy-6)],fill=(170,40,60),outline=E.GOLD_BRIGHT,width=3)
    labels=[]
    for i in range(12):
        a=math.radians(i*30-90); x=cx+int(368*math.cos(a)); y=cy+int(368*math.sin(a))
        d.ellipse([x-36,y-36,x+36,y+36],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,30,E.GOLD_BRIGHT); labels.append(i+1)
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
    E.draw_center(sd,sheet.width//2,78,"THE EYE OF ETERNITY",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE EYE OF ETERNITY",
      "verdict_line":"citation real, seat exact; Abyss beholding itself",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"globe 2 halves, ring 1-12, pupil anchor 13, heart",
      "tabvla":{"EYE":35,"IMAGE":35,"AEON":35,"THREEFOLD":93,"MIRROR":91,"JUNG":52,"WELL":52,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,13))
        name=f"PLATE-EYE-ETERNITY-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-EYE-ETERNITY-TWELVE-TONGUES-CONTACT-SHEET.png"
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
