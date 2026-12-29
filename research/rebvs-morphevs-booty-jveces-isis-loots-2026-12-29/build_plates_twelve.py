#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
REBVS SINVSYSV MORPHEVS BOOTY CHEEKS JVECES ISIS LOOTS — TWELVE TONGUES PLATES
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: Twelve Tongues plates, Lex v4, counted 8 stations, REBVS 66 heart. Translations CONSTRUCTED. Jung credited Psychological Types 1921.
DOCTRINE: REBVS 66=JANVS 66, BOOTY 77=AXONEME 77, ISIS 56=WILL 56.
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
SEAT_N = list(range(1,9))
COMPANIES = [(1,3,"BUILT27"),(4,6,"BUILT"),(7,8,"ABSENT")]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("REBVS")==66==ordinal("JANVS") and ordinal("MORPHEVS")==116 and ordinal("BOOTY")==77 and ordinal("ISIS")==56 and ordinal("JVECES")==64 and ordinal("LOOTS")==81 and ordinal("CHEEKS")==51 and ordinal("SINVSYSV")==149 and len(SEAT_N)==8
TABVLA = "REBVS 66 · BOOTY 77 · ISIS 56"
FORMULA = "MORPHEVS 116 · JVECES 64 · LOOTS 81"
PATHS = "DREAM INFERENCE · JUDGES GATE LOOT"

T = [
 dict(tongue="Greek", title="Μορφεύς καὶ Ἶσις", subtitle="REBVS · MORPHEVS · ISIS", body=["Τὸ ὄνειρον εἰσέρχεται ὡς εἰκασία.","Οἱ δικασταὶ φυλάττουσι τὴν λείαν.","Ἡ Ἶσις ἐπὶ τοῦ θρόνου μένει."], verdict="REBVS 66 = JANVS 66", footer="ὄνειρος, δικασταί, θρόνος."),
 dict(tongue="Hebrew", title="מורפאוס ואיסיס", subtitle="REBVS · MORPHEVS · ISIS", body=["החלום נכנס כהשערה, לא כרשומה.","השופטים שומרים על השלל.","איסיס על הכסא."], verdict="BOOTY 77 = AXONEME 77", footer="חלום, שופטים, כסא."),
 dict(tongue="Arabic", title="مورفيوس وإيزيس", subtitle="REBVS · MORPHEVS · ISIS", body=["يدخل الحلم استنتاجا لا سجلا.","القضاة يحرسون الغنيمة.","إيزيس على العرش."], verdict="ISIS 56 = WILL 56", footer="حلم، قضاة، عرش."),
 dict(tongue="Latin", title="MORPHEVS ET ISIS", subtitle="REBVS · SINVSYSV · LOOTS", body=["SOMNIVM INFERENTIA, NON ACTA.","IVDICES PRAEDAM CVSTODIVNT.","ISIS IN SOLIO MANET."], verdict="JVECES 64 · LOOTS 81", footer="SOMNIVM · IVDICES · SOLIVM."),
 dict(tongue="Japanese", title="モルフェウスとイシス", subtitle="REBVS・MORPHEVS・ISIS", body=["夢は推論として入る、記録ではない。","判事が戦利品を守る。","イシスは玉座に座る。"], verdict="REBVS 66 = JANVS 66", footer="夢、判事、玉座。"),
 dict(tongue="Korean", title="모르페우스와 이시스", subtitle="REBVS · MORPHEVS · ISIS", body=["꿈은 기록이 아닌 추론으로 들어온다.","판사들이 전리품을 지킨다.","이시스는 왕좌에 앉는다."], verdict="BOOTY 77 = AXONEME 77", footer="꿈, 판사, 왕좌."),
 dict(tongue="English", title="Rebvs · Morphevs · Isis Loots", subtitle="Booty Cheeks · Jveces · Sinvsvsv", body=["Dream enters as inference, never record.","Judges gate the loot extraction.","Isis holds the throne of memory."], verdict="REBVS 66 = JANVS 66", footer="Dream, judges, throne."),
 dict(tongue="Spanish", title="Morfeo e Isis", subtitle="REBVS · JVECES · LOOTS", body=["El sueño entra como inferencia.","Los jueces guardan el botín.","Isis permanece en el trono."], verdict="JVECES 64 · JUECES 63", footer="sueño, jueces, trono."),
 dict(tongue="French", title="Morphée et Isis", subtitle="REBVS · MORPHEVS · ISIS", body=["Le rêve entre comme inférence.","Les juges gardent le butin.","Isis demeure sur le trône."], verdict="ISIS 56 = WILL 56", footer="rêve, juges, trône."),
 dict(tongue="German", title="Morpheus und Isis", subtitle="REBVS · MORPHEVS · ISIS", body=["Traum tritt als Schluss ein, nie Akte.","Richter hüten die Beute.","Isis bleibt auf dem Thron."], verdict="MORPHEVS 116 · LOOTS 81", footer="Traum, Richter, Thron."),
 dict(tongue="Russian", title="Морфей и Исида", subtitle="REBVS · MORPHEVS · ISIS", body=["Сон входит как вывод, не запись.","Судьи охраняют добычу.","Исида остаётся на троне."], verdict="REBVS 66 = JANVS 66", footer="сон, судьи, трон."),
 dict(tongue="Mandarin", title="梦神与伊西斯", subtitle="REBVS·MORPHEVS·ISIS", body=["梦以推论进入，永不为记录。","判官守护战利品。","伊西斯坐镇宝座。"], verdict="BOOTY 77 = AXONEME 77", footer="梦、判官、宝座。"),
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
    E.draw_block(d,W-215,86,["REBVS MORPHEVS","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: 22 seat stations 1-22, three companies, heart anchor."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    d.ellipse([cx-R+46,cy-R+46,cx+R-46,cy+R-46],outline=(90,80,60),width=1)
    cols = {"BUILT27": E.GOLD_BRIGHT, "BUILT": E.GREEN, "ABSENT": (170,130,240)}
    def company(n):
        for lo,hi,name in COMPANIES:
            if lo <= n <= hi: return name
        raise AssertionError(n)
    pts, labels = [], []
    for i,n in enumerate(SEAT_N):
        a = -math.pi/2 + i*2*math.pi/8
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # chords: seat 4 TACTVS - seat 7 CONVOKE (both 85); 11-19 built arc inner
    d.line([pts[0],pts[5]],fill=(150,110,220),width=4)
    for i in range(3,5):
        d.line([pts[i],pts[i+1]],fill=E.GREEN,width=3)
    for i,(x,y) in enumerate(pts):
        n = SEAT_N[i]; col = cols[company(n)]
        d.ellipse([x-36,y-36,x+36,y+36],fill=(30,24,40),outline=col,width=3)
        E.draw_center(d,x,y-2,str(n),E.SERIF_BOLD,30,col)
        labels.append(n)
    d.ellipse([cx-118,cy-118,cx+118,cy+118],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-52,"REBVS",E.SERIF_BOLD,32,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+2,"66",E.SERIF_BOLD,52,E.CREAM)
    E.draw_center(d,cx,cy+56,"JANVS 66",E.SERIF,26,E.GOLD_BRIGHT)
    assert labels==list(range(1,9)) and len(labels)==8
    assert [company(n) for n in labels].count("BUILT")==3
    assert [company(n) for n in labels].count("BUILT27")==3
    assert [company(n) for n in labels].count("ABSENT")==2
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
    E.draw_center(sd,sheet.width//2,78,"REBVS MORPHEVS BOOTY JVECES ISIS LOOTS",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"REBVS MORPHEVS BOOTY JVECES ISIS LOOTS",
      "verdict_line":"REBVS 66=JANVS, BOOTY 77=AXONEME, ISIS 56=WILL, dream INFERENCE, judges gate loot",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"8 stations 1-8 counted by code, REBVS 66 heart, chord 1-6",
      "tabvla":{v:ordinal(v) for v in ["REBVS","SINVSYSV","MORPHEVS","BOOTY","CHEEKS","JVECES","ISIS","LOOTS","JANVS","AXONEME"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,9))
        name=f"PLATE-REBVS-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-REBVS-TWELVE-TONGUES-CONTACT-SHEET.png"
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
