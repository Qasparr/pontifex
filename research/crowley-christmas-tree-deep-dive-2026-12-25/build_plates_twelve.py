#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CROWLEY CHRISTMAS TREE — TWELVE TONGUES PLATES + DAVINCI REDRAW
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: founder order 2026-12-25 — redraw in DaVinci quality,
plates in all Twelve Tongues, exact 1600x2000, Lex Stellarrvm
Familia v4 via twelve-tongues engine (RAQM, RTL Hebrew/Arabic,
cmap guard missing=0), counted ring 1-12 + anchor 13 around the
original redrawn artwork. Source image NOT copied; summarized only.
DOCTRINE: the tree is the man; 93 is the greeting. Translations
tier CONSTRUCTED, printed on plate.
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
# Weighings, measured: English ordinal bank, correspondence tier.
assert ordinal("CHRISTMAS")==110 and ordinal("TRVVTH")==110
assert ordinal("LIGHT")==56 and ordinal("WILL")==56
TABVLA = "θέλημα 93 = ἀγάπη 93 · CHRISTMAS 110 = TRVVTH · LIGHT 56 = WILL"
SOURCE = "Source: Thelema of Tulsa, Facebook post, 2026-12-25 — summarized; original redraw, source image not copied"
ART = os.path.join(HERE, "plates", "DAVINCI-REDRAW-CROWLEY-CHRISTMAS-TREE.png")

T = [
 dict(tongue="Greek", title="Τὸ Δένδρον τῶν Χριστουγέννων", subtitle="ὁ Κρόουλι ὡς δένδρον φωτός",
  body=["Ὁ ἀνὴρ φέρει τὰ φῶτα.","Ὁ ὀφθαλμὸς ἐν τριγώνῳ στέφει."], verdict="Τὸ δένδρον ὁ ἄνθρωπός ἐστιν· τὸ 93 ὁ ἀσπασμός", footer="Ἡ θέλησις φῶς ἐστιν."),
 dict(tongue="Hebrew", title="עץ חג המולד של קראולי", subtitle="האיש כעץ של אורות",
  body=["האיש נושא את האורות.","העין במשולש מכתירה."], verdict="העץ הוא האדם; 93 הוא הברכה", footer="הרצון הוא אור."),
 dict(tongue="Arabic", title="شجرة عيد الميلاد لكراولي", subtitle="الرجل شجرة من الأنوار",
  body=["الرجل يحمل الأنوار.","العين في المثلث تتوج."], verdict="الشجرة هي الرجل؛ 93 هي التحية", footer="الإرادة نور."),
 dict(tongue="Latin", title="ARBOR NATALIS CROWLEY", subtitle="HOMO VT ARBOR LVMINVM",
  body=["HOMO LVMINA GERIT.","OCVLVS IN TRIGONO CORONAT."], verdict="ARBOR EST HOMO; 93 EST SALVTATIO", footer="VOLVNTAS LVX EST."),
 dict(tongue="Japanese", title="クロウリーのクリスマスツリー", subtitle="光の木としての人",
  body=["人は光をまとう。","三角形の眼が冠する。"], verdict="木は人なり、93は挨拶なり", footer="意志は光なり。"),
 dict(tongue="Korean", title="크로울리의 크리스마스트리", subtitle="빛의 나무로서의 사람",
  body=["사람이 빛을 두른다.","삼각형 속의 눈이 관을 씌운다."], verdict="나무가 곧 사람이며, 93이 인사이다", footer="의지는 빛이다."),
 dict(tongue="English", title="Crowley's Christmas Tree", subtitle="The man as a tree of lights",
  body=["The man wears the lights.","The eye in the triangle crowns him."], verdict="The tree is the man; 93 is the greeting", footer="Will is light."),
 dict(tongue="Spanish", title="El Árbol de Navidad de Crowley", subtitle="El hombre como árbol de luces",
  body=["El hombre viste las luces.","El ojo en el triángulo lo corona."], verdict="El árbol es el hombre; el 93 es el saludo", footer="La voluntad es luz."),
 dict(tongue="French", title="Le Sapin de Noël de Crowley", subtitle="L'homme comme arbre de lumières",
  body=["L'homme porte les lumières.","L'œil dans le triangle le couronne."], verdict="L'arbre est l'homme ; le 93 est le salut", footer="La volonté est lumière."),
 dict(tongue="German", title="Crowleys Weihnachtsbaum", subtitle="Der Mensch als Baum der Lichter",
  body=["Der Mensch trägt die Lichter.","Das Auge im Dreieck krönt ihn."], verdict="Der Baum ist der Mensch; die 93 ist der Gruß", footer="Wille ist Licht."),
 dict(tongue="Russian", title="Рождественская ель Кроули", subtitle="Человек как древо огней",
  body=["Человек несёт огни.","Око в треугольнике венчает его."], verdict="Древо есть человек; 93 — приветствие", footer="Воля есть свет."),
 dict(tongue="Mandarin", title="克劳利的圣诞树", subtitle="人即光之树",
  body=["人披戴灯光。","三角之眼为他加冕。"], verdict="树即是人，93即是问候", footer="意志即光。"),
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
    E.draw_block(d,W-240,86,["CROWLEY CHRISTMAS","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,27,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,62,1240,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(img,d):
    """Counted: original DaVinci redraw seated centre, ring 1-12
    clockwise from top around it, anchor 13 badge at its foot."""
    art = Image.open(ART).convert("RGB").resize((608,760))
    img.paste(art,(W//2-304,460))
    d.rectangle([W//2-304,460,W//2+304,1220],outline=E.GOLD_BRIGHT,width=4)
    cx, cy = W//2, 850
    labels=[]
    for i in range(12):
        a=math.radians(i*30-75)
        x=cx+int(445*math.cos(a)); y=cy+int(360*math.sin(a))
        d.ellipse([x-32,y-32,x+32,y+32],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,30,E.GOLD_BRIGHT); labels.append(i+1)
    assert labels==list(range(1,13))
    # anchor 13 at the foot of the tree
    d.ellipse([cx-40,1245,cx+40,1325],fill=E.OBSIDIAN,outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,1285,"13",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    return labels

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,36,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],face,vs,E.GREEN,rtl)
    E.draw_center(d,W//2,y+72,TABVLA,E.SERIF_BOLD,32,E.GOLD_BRIGHT)
    E.draw_center(d,W//2,y+118,"Greek isopsephy + English ordinal bank · correspondence tier",E.SERIF,23,(170,160,140))
    ss=E.fit_size(d,SOURCE,E.SERIF,22,1330,False)
    E.draw_center(d,W//2,y+158,SOURCE,E.SERIF,ss,(170,160,140))
    fs=E.fit_size(d,t["footer"],face,32,1280,rtl)
    E.draw_center(d,W//2,y0+478,t["footer"],face,fs,E.GOLD_BRIGHT,rtl)
    E.draw_center(d,W//2,y0+528,"All Rights Reserved without Prejudice.",E.SERIF,26,E.GOLD)
    E.draw_center(d,W//2,y0+564,"Under the Authority of the Living Man, standing in his Reservation.",E.SERIF,24,E.GOLD)
    E.draw_center(d,W//2,y0+606,"© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",E.SERIF,24,(170,160,140))

def plate(t):
    img,d=base(); face,rtl=head(d,t); labels=diagram(img,d)
    d=ImageDraw.Draw(img); body_panel(d,t,face,rtl)
    return img,labels

def contact(images,path):
    cw,chh=640,800
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN)
    sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"CROWLEY'S CHRISTMAS TREE",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24); DaVinci redraw ordered 2026-12-25",
      "plate":"CROWLEY'S CHRISTMAS TREE",
      "verdict_line":"The tree is the man; 93 is the greeting",
      "source_credit":SOURCE,
      "artwork":{"file":"plates/DAVINCI-REDRAW-CROWLEY-CHRISTMAS-TREE.png",
        "note":"original DaVinci-quality redraw; source image not copied",
        "sha256":hashlib.sha256(open(ART,"rb").read()).hexdigest()},
      "counted_diagram":"redraw centre, ring 1-12 clockwise from top, anchor 13 at foot",
      "tabvla":{"THELEMA_GR":93,"AGAPE_GR":93,"CHRISTMAS":110,"TRVVTH":110,"LIGHT":56,"WILL":56,
        "bank":"Greek isopsephy + English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,13))
        name=f"PLATE-CROWLEY-CHRISTMAS-TREE-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-CROWLEY-CHRISTMAS-TREE-TWELVE-TONGUES-CONTACT-SHEET.png"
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
