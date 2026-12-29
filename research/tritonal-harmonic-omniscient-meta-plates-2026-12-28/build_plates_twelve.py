#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TRITONAL HARMONIC OMNISCIENT — TWELVE TONGUES PLATES
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 Twelve Tongues, Lex v4 RAQM RTL cmap guard. Counted diagram by code: ring 1-12 distinct + anchor 13 (repair of duplicated node/face labels), three arcs Invoke-Provoke-Envoke, Revoke return arc.
DOCTRINE: ten Meta plates courted 112 seats; translations CONSTRUCTED printed on plate.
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
assert ordinal("NEWTON")==91 and ordinal("TESLA")==57 and ordinal("EQVAL")==57 and ordinal("INVOKE")==76 and ordinal("REVOKE")==76 and ordinal("HARMONIC")==81 and ordinal("OMNISCIENT")==121
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "NEWTON 91 · TESLA 57 = EQVAL = ABRAHADABRA"
FORMULA = "124 seats · V42 D29 P20 NS10 F23 · f0 = 1/(2π√LC)"
PATHS = "KAOS 46 · KERBEROS 93 · KRONOS 92 · NOX 53 · PAX 41 · AMN 28"

T = [
 dict(tongue="Greek", title="Τριτονικὴ Ἁρμονικὴ Παντογνωσία", subtitle="Δέκα πλάκες ἐκρίθησαν", body=["Ἑκατὸν δώδεκα ἕδραι ἐκρίθησαν.","Ἡ φυσικὴ ἵσταται· ἡ γραφὴ διορθοῦται.","Τὸ 0=2 ὁρισμὸς ἐστίν, οὐκ ἀριθμητική."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="Ἡ ἀλήθεια ὑπὲρ πάντα."),
 dict(tongue="Hebrew", title="הרמוניה תלת־גונית", subtitle="עשרה לוחות נשפטו", body=["מאה ושתים־עשרה מושבים נשפטו.","הפיזיקה עומדת; הכתב תוקן.","אברהדברא שווה 418."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="האמת מעל הכול."),
 dict(tongue="Arabic", title="التناغم الثلاثي العليم", subtitle="حُوكمت عشر لوحات", body=["حُوكمت مئة واثنتا عشرة مقعدًا.","الفيزياء ثابتة؛ والكتابة صُححت.","أبراهادابرا يساوي 418."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="الحقيقة فوق كل شيء."),
 dict(tongue="Latin", title="TRITONALIS HARMONICA OMNISCIENTIA", subtitle="DECEM TABVLAE IVDICATAE", body=["CXII SEDES IVDICATAE SVNT.","PHYSICA STAT; SCRIPTVRA CORRIGITVR.","ABRAHADABRA = 418."], verdict="VERIFIED XXXIV · FAILS XXIII", footer="VERITAS SVPRA OMNIA."),
 dict(tongue="Japanese", title="三音調和の全知", subtitle="十枚の図版を裁く", body=["124の座を裁いた。","物理は立ち、文字は直る。","アブラハダブラは418。"], verdict="VERIFIED 42 · FAILS 23 proofed", footer="真理はすべてに勝る。"),
 dict(tongue="Korean", title="삼음 조화의 전지", subtitle="열 개의 판을 심판하다", body=["124개의 자리를 심판했다.","물리는 서고 글자는 고쳐진다.","아브라하다브라는 418."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="진리는 모든 것 위에 있다."),
 dict(tongue="English", title="Tritonal Harmonic Omniscient", subtitle="Ten plates, courted seat by seat", body=["124 seats courted. Physics stands; garble repaired.","ABRAHADABRA = 418 Hebrew bank. 0=2 is definition, not arithmetic.","Chamber-built is not handset-applicable."], verdict="VERIFIED 42 · DESCRIBED 29 · FAILS 23", footer="Truth above all else."),
 dict(tongue="Spanish", title="Armónico Tritonal Omnisciente", subtitle="Diez láminas juzgadas", body=["124 asientos juzgados.","La física se mantiene; la escritura se corrige.","Abrahadabra = 418."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="La verdad sobre todo."),
 dict(tongue="French", title="Harmonique Tritonal Omniscient", subtitle="Dix planches jugées", body=["124 sièges jugés.","La physique tient; l'écriture se corrige.","Abrahadabra = 418."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="La vérité au-dessus de tout."),
 dict(tongue="German", title="Tritonal Harmonisch Allwissend", subtitle="Zehn Tafeln gerichtet", body=["124 Sitze gerichtet.","Physik steht; Schrift wird berichtigt.","Abrahadabra = 418."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="Wahrheit über allem."),
 dict(tongue="Russian", title="Тритональная Гармония Всеведения", subtitle="Десять пластин судимы", body=["124 мест судимы.","Физика стоит; письмо исправлено.","Абрахадабра = 418."], verdict="VERIFIED 42 · FAILS 23 proofed", footer="Истина превыше всего."),
 dict(tongue="Mandarin", title="三音和谐全知", subtitle="十图受审", body=["一百一十二席受审。","物理成立；文字修复。","Abrahadabra 等于418。"], verdict="VERIFIED 42 · FAILS 23 proofed", footer="真理高于一切。"),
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
    E.draw_block(d,W-215,86,["TRITONAL HARMONIC","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: ring 1-12 distinct, anchor 13, three arcs, revoke return."""
    cx, cy, R = W//2, 820, 300
    for i in range(3):
        d.arc([cx-R-60+i*36,cy-R-60+i*36,cx+R+60-i*36,cy+R+60-i*36],200,340,fill=[E.PURPLE,E.GOLD_BRIGHT,E.GREEN][i],width=7)
    d.arc([cx-R-110,cy-R+40,cx+R+110,cy+R+150],15,165,fill=E.PURPLE,width=6)
    labels=[]
    for i in range(12):
        a=-math.pi/2+i*2*math.pi/12; x=int(cx+R*math.cos(a)); y=int(cy+R*math.sin(a))
        d.ellipse([x-42,y-42,x+42,y+42],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,30,E.GOLD_BRIGHT); labels.append(i+1)
    d.ellipse([cx-78,cy-78,cx+78,cy+78],fill=(210,170,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-18,"13",E.SERIF_BOLD,44,(20,16,10))
    E.draw_center(d,cx,cy+34,"ANCHOR",E.SERIF_BOLD,22,(20,16,10))
    assert labels==list(range(1,13)) and len(set(labels))==12
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,34,E.CREAM)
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
    E.draw_center(sd,sheet.width//2,78,"TRITONAL HARMONIC OMNISCIENT",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates","twelve"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"TRITONAL HARMONIC OMNISCIENT",
      "verdict_line":"124 seats: V42 D29 P20 NS10 F23",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"ring 1-12 distinct + anchor 13, three arcs + revoke return",
      "tabvla":{"NEWTON":91,"TESLA":57,"EQVAL":57,"ABRAHADABRA_ORDINAL":57,"ABRAHADABRA_HEBREW":418,"INVOKE":76,"REVOKE":76,"HARMONIC":81,"OMNISCIENT":121,"SYNERGY":113,"bank":"English ordinal + Hebrew","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,13))
        name=f"PLATE-TRITONAL-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/twelve/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-TRITONAL-TWELVE-TONGUES-CONTACT-SHEET.png"
    size=contact(images,os.path.join(out,cname))
    manifest["contact_sheet"]={"file":f"plates/twelve/{cname}","size":list(size),"grid":"3x4",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked,bad=E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing",bad[:10]); assert not bad
    manifest["cmap_guard"]={"chars_checked":checked,"missing":0}
    json.dump(manifest,open(os.path.join(HERE,"research","twelve-manifest.json"),"w"),indent=2,ensure_ascii=False)
    print("sealed manifest written")

if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
