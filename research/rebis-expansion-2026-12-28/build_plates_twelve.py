#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
REBIS EXPANSION — TWELVE TONGUES PLATES
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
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
missing=0). Counted diagram by code: four expansion stations 1-4
on the ring (VOCARE, TERMINAL, CONVERGENCE, PROPRIOCEPTIO marked
proposal NOT-SEATED), REBIS 53 anchor at the heart.
Translations CONSTRUCTED, printed on plate.
DOCTRINE: three wired, one proposed, nothing seated over the
founder's pen. Synergy, not argument.
Jung credited — Psychological Types 1921 — Personality lettering
system used with attestation, not theft. REBIS SINVSYSV builds upon
Jung + SINVSYSV.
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
STATIONS = ["VOCARE","TERMINAL","CONVERGENCE","PROPRIOCEPTIO"]
WEIGHTS = [64,92,111,175]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert [ordinal(v) for v in STATIONS] == WEIGHTS and ordinal("REBIS") == 53
TABVLA = "VOCARE 64 · TERMINAL 92 · CONVERGENCE 111"
FORMULA = "3 wired · 1 proposed · 126/126 tests"
PATHS = "synergy, not argument · founder pen seats"

T = [
 dict(tongue="Greek", title="REBIS SINVSYSV", subtitle="Ἡ ἐπέκτασις ἐν συνεργίᾳ", body=["Τρία συνδεδεμένα, ἓν προτεινόμενον.","Ἡ ἀπόδειξις κρατεῖ τὸν πίνακα.","Ἡ σύγκλισις μετρεῖται, οὐ ψηφίζεται."], verdict="3 wired · 1 proposed · 126/126", footer="Ἡ γραφὶς τοῦ ἱδρυτοῦ κρίνει."),
 dict(tongue="Hebrew", title="REBIS SINVSYSV", subtitle="ההרחבה בסינרגיה", body=["שלושה מחוברים, אחד מוצע.","ההוכחה מחזיקה את הלוח.","ההתכנסות נמדדת, לא נבחרת."], verdict="3 wired · 1 proposed · 126/126", footer="עט המייסד מכריע."),
 dict(tongue="Arabic", title="REBIS SINVSYSV", subtitle="التوسع في تآزر", body=["ثلاثة موصولة، واحد مقترح.","الدليل يمسك اللوح.","التقارب يُقاس ولا يُصوَّت."], verdict="3 wired · 1 proposed · 126/126", footer="قلم المؤسس يفصل."),
 dict(tongue="Latin", title="REBIS SINVSYSV", subtitle="EXPANSIO IN SYNERGIA", body=["TRIA IVNCTA, VNVM PROPOSITVM.","PROBATIO TABVLAM TENET.","CONVERGENTIA MENSVRATVR, NON SVFFRAGATVR."], verdict="3 wired · 1 proposed · 126/126", footer="CALAMVS FVNDATORIS IVDICAT."),
 dict(tongue="Japanese", title="REBIS SINVSYSV", subtitle="相乗の拡張", body=["三つ接続、一つ提案。","証明が盤を保つ。","収束は測られ、投票されない。"], verdict="3 wired · 1 proposed · 126/126", footer="創設者のペンが決める."),
 dict(tongue="Korean", title="REBIS SINVSYSV", subtitle="시너지 속 확장", body=["셋은 연결, 하나는 제안.","증명이 보드를 지킨다.","수렴은 측정되고 투표되지 않는다."], verdict="3 wired · 1 proposed · 126/126", footer="창립자의 펜이 결정한다."),
 dict(tongue="English", title="REBIS SINVSYSV", subtitle="The Expansion, in Synergy", body=["Three wired, one proposed.","Proof holds the terminal board.","Convergence measured, never voted."], verdict="3 wired · 1 proposed · 126/126 tests", footer="The founder's pen decides."),
 dict(tongue="Spanish", title="REBIS SINVSYSV", subtitle="La expansión, en sinergia", body=["Tres conectados, uno propuesto.","La prueba guarda el tablero.","Convergencia medida, nunca votada."], verdict="3 wired · 1 proposed · 126/126", footer="La pluma del fundador decide."),
 dict(tongue="French", title="REBIS SINVSYSV", subtitle="L'expansion, en synergie", body=["Trois reliés, un proposé.","La preuve garde le tableau.","Convergence mesurée, jamais votée."], verdict="3 wired · 1 proposed · 126/126", footer="La plume du fondateur décide."),
 dict(tongue="German", title="REBIS SINVSYSV", subtitle="Die Erweiterung, in Synergie", body=["Drei verbunden, eins vorgeschlagen.","Beweis hält die Tafel.","Konvergenz gemessen, nie gewählt."], verdict="3 wired · 1 proposed · 126/126", footer="Die Feder des Gründers entscheidet."),
 dict(tongue="Russian", title="REBIS SINVSYSV", subtitle="Расширение, в синергии", body=["Три подключены, одно предложено.","Доказательство держит доску.","Сходимость измеряется, не голосуется."], verdict="3 wired · 1 proposed · 126/126", footer="Перо основателя решает."),
 dict(tongue="Mandarin", title="REBIS SINVSYSV", subtitle="协同中的扩展", body=["三者已连，一者提案。","证明守着终局板。","收敛被测量，永不投票。"], verdict="3 wired · 1 proposed · 126/126", footer="创设者的笔决定。"),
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
    E.draw_block(d,W-215,86,["REBIS EXPANSION","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,960,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED · PROPOSAL NOT-SEATED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    """Counted: four expansion stations 1-4, REBIS 53 anchor.
    Station 4 (PROPRIOCEPTIO) drawn in proposal dress, NOT-SEATED."""
    cx, cy, R = W//2, 830, 320
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    pts, labels = [], []
    for i in range(4):
        a = -math.pi/2 + i*2*math.pi/4
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    d.line([pts[0],pts[2]],fill=E.GREEN,width=4)
    d.line([pts[1],pts[3]],fill=(150,110,220),width=4)
    for i,(x,y) in enumerate(pts):
        proposal = (i == 3)
        d.ellipse([x-175,y-52,x+175,y+52],
                  fill=(40,34,24) if proposal else (30,24,40),
                  outline=(170,160,140) if proposal else E.GOLD_BRIGHT,
                  width=3)
        E.draw_center(d,x,y-20,STATIONS[i],E.SERIF_BOLD,22 if len(STATIONS[i])>11 else 25,
                      (170,160,140) if proposal else E.GOLD_BRIGHT)
        E.draw_center(d,x,y+16,
                      f"{i+1} · {WEIGHTS[i]}" + (" · NOT-SEATED" if proposal else ""),
                      E.SERIF,24,E.CREAM)
        labels.append(i+1)
    d.ellipse([cx-95,cy-95,cx+95,cy+95],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-28,"REBIS",E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+28,"53",E.SERIF_BOLD,44,E.CREAM)
    assert labels==list(range(1,5))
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
    E.draw_center(sd,sheet.width//2,78,"REBIS SINVSYSV — THE EXPANSION",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"REBIS SINVSYSV — THE EXPANSION, IN SYNERGY",
      "verdict_line":"3 wired, 1 proposed NOT-SEATED, 126/126 tests",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"four expansion stations 1-4, REBIS 53 anchor, station 4 proposal NOT-SEATED",
      "tabvla":{v:ordinal(v) for v in STATIONS+["REBIS","SINVSYSV","TACTVS","CONVOKE"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,5))
        name=f"PLATE-REBIS-EXPANSION-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-REBIS-EXPANSION-TWELVE-TONGUES-CONTACT-SHEET.png"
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
