#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SVDOSV QAPTAIN LEDGER — TWELVE TONGUES PLATES
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — plates in all Twelve Tongues,
exact seat-for-seat layout, Lex Stellarrvm Familia v4 via the
twelve-tongues engine (RAQM, RTL Hebrew/Arabic, cmap guard
missing=0). Counted diagram by code: six sequence stations 1-6 in
founder order HEX LEX LVX XVL LVX C, SVDOSV 101 anchor at the
heart, mirror chord LVX-XVL (58) and sum chord HEX-LEX=QAPTAIN.
Translations CONSTRUCTED; founder dictation is seating of record.
DOCTRINE: VISVAL 85 longlegged, sequence sums 255 the full byte,
XEL+LEX==GEL-LES fails literal 82 != -12, mirror XEL=LEX=41 holds.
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
VERBS = ["HEX","LEX","LVX","XVL","LVX","C"]
WEIGHTS = [37,41,58,58,58,3]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert [ordinal(v) for v in VERBS] == WEIGHTS and sum(WEIGHTS) == 255 and ordinal("SVDOSV") == 101 and ordinal("VISVAL") == 85
TABVLA = "VISVAL 85 · SVDOSV 101 · QAPTAIN 78"
FORMULA = "HEX+LEX=QAPTAIN 78 · sum 255"
PATHS = "longlegged shorthand · ledger sealed"

T = [
 dict(tongue="Greek", title="Ἡ βραχυγραφία ἡ μακροσκελής", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["Ἡ βραχεῖα χεὶρ φέρει τὸν θησαυρόν.","Τὸ σκέλος τοῦ V πληροῖ τὸ πεσὸν γράμμα.","Τὸ κατάστιχον σφραγίζεται καὶ μένει."], verdict="VISVAL 85 · SVDOSV 101", footer="Βραχύτης, βάρος, σφραγίς."),
 dict(tongue="Hebrew", title="הקצרנות ארוכת הרגליים", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["היד הקצרה נושאת את האוצר.","רגל ה־V משלמת על האות שנפלה.","הפנקס נחתם ונשמר."], verdict="VISVAL 85 · SVDOSV 101", footer="קיצור, משקל, חותם."),
 dict(tongue="Arabic", title="الاختزال طويل الساقين", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["اليد القصيرة تحمل الكنز.","ساق V تدفع ثمن الحرف الساقط.","يُختم السجل ويبقى."], verdict="VISVAL 85 · SVDOSV 101", footer="اختصار، وزن، ختم."),
 dict(tongue="Latin", title="NOTAE LONGAE · SVDOSV", subtitle="VISVAL · QAPTAIN · LEDGER", body=["MANVS BREVIS THESAVRVM FERT.","CRVS V LITTERAM AMISSAM SOLVIT.","TABVLAE SIGNANTVR ET MANENT."], verdict="VISVAL 85 · SVDOSV 101", footer="BREVITAS · PONDVS · SIGILLVM."),
 dict(tongue="Japanese", title="長脚の速記", subtitle="VISVAL・SVDOSV・QAPTAIN", body=["短い手が宝を運ぶ。","Vの脚が落ちた文字を払う。","台帳は封じられ残る。"], verdict="VISVAL 85 · SVDOSV 101", footer="短さ、重さ、封印。"),
 dict(tongue="Korean", title="긴다리 속기", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["짧은 손이 보물을 나른다.","V의 다리가 떨어진 글자를 갚는다.","장부는 봉인되어 남는다."], verdict="VISVAL 85 · SVDOSV 101", footer="짧음, 무게, 인봉."),
 dict(tongue="English", title="Shorthand Longlegged", subtitle="Visval · SVDOSV · Qaptain's Ledger", body=["The short hand carries the treasure.","The V-leg pays for the dropped letter.","The ledger is sealed and stands."], verdict="VISVAL 85 · SVDOSV 101", footer="Shortness, weight, seal."),
 dict(tongue="Spanish", title="Taquigrafía de piernas largas", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["La mano corta lleva el tesoro.","La pierna V paga la letra caída.","El libro se sella y permanece."], verdict="VISVAL 85 · SVDOSV 101", footer="Brevedad, peso, sello."),
 dict(tongue="French", title="Sténographie à longues jambes", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["La main courte porte le trésor.","La jambe V paie la lettre tombée.","Le registre est scellé et demeure."], verdict="VISVAL 85 · SVDOSV 101", footer="Brièveté, poids, sceau."),
 dict(tongue="German", title="Langbeinige Kurzschrift", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["Die kurze Hand trägt den Schatz.","Das V-Bein zahlt den gefallenen Buchstaben.","Das Buch wird gesiegelt und bleibt."], verdict="VISVAL 85 · SVDOSV 101", footer="Kürze, Gewicht, Siegel."),
 dict(tongue="Russian", title="Длинноногая стенография", subtitle="VISVAL · SVDOSV · QAPTAIN", body=["Короткая рука несёт сокровище.","Нога V платит за выпавшую букву.","Книга запечатана и стоит."], verdict="VISVAL 85 · SVDOSV 101", footer="Краткость, вес, печать."),
 dict(tongue="Mandarin", title="长腿速记", subtitle="VISVAL·SVDOSV·QAPTAIN", body=["短手携宝。","V腿偿落字。","账簿封存而立。"], verdict="VISVAL 85 · SVDOSV 101", footer="短、重、封。"),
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
    E.draw_block(d,W-215,86,["SVDOSV LEDGER","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,960,rtl)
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
    """Counted: six sequence stations 1-6, chords, SVDOSV anchor."""
    cx, cy, R = W//2, 830, 320
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    pts, labels = [], []
    for i in range(6):
        a = -math.pi/2 + i*2*math.pi/6
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # chords: HEX(1)-LEX(2) sum to QAPTAIN; LVX(3)-XVL(4) mirror 58
    d.line([pts[0],pts[1]],fill=E.GREEN,width=4)
    d.line([pts[2],pts[3]],fill=(150,110,220),width=4)
    for i,(x,y) in enumerate(pts):
        d.ellipse([x-92,y-52,x+92,y+52],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y-20,VERBS[i],E.SERIF_BOLD,25,E.GOLD_BRIGHT)
        E.draw_center(d,x,y+16,f"{i+1} · {WEIGHTS[i]}",E.SERIF,24,E.CREAM)
        labels.append(i+1)
    d.ellipse([cx-95,cy-95,cx+95,cy+95],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-28,"SVDOSV",E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+28,"101",E.SERIF_BOLD,44,E.CREAM)
    assert labels==list(range(1,7))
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
    E.draw_center(sd,sheet.width//2,78,"SVDOSV — QAPTAIN LEDGER",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"SVDOSV — QAPTAIN LEDGER",
      "verdict_line":"VISVAL 85 longlegged, sequence sum 255, equation fails literal",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"six sequence stations 1-6 founder order HEX LEX LVX XVL LVX C, chords HEX-LEX and LVX-XVL, SVDOSV 101 anchor",
      "tabvla":{v:ordinal(v) for v in ["HEX","LEX","LVX","XVL","C","VISVAL","SVDOSV","QAPTAIN","KNOX","SHORTHAND"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,7))
        name=f"PLATE-SVDOSV-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-SVDOSV-TWELVE-TONGUES-CONTACT-SHEET.png"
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
