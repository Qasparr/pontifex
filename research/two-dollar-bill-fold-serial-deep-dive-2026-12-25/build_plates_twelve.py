#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE TWO-DOLLAR BILL, FOLDED EVERY WAY — TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: house policy 2026-12-24, Twelve Tongues exact layout,
Lex Stellarrvm Familia v4, RAQM RTL, cmap guard. Counted diagram:
bill rectangle with fold lines both axes, 42 figure dots, ring
1-12, anchor 13, serial digits. No currency facsimile copied.
DOCTRINE: the fold hides nothing; the words carry the numbers.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.expanduser("~/workspace/pontifex/research/twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H; assert (W, H) == (1600, 2000)
EXPECTED = ["Greek","Hebrew","Arabic","Latin","Japanese","Korean","English","Spanish","French","German","Russian","Mandarin"]
assert [t["name"] for t in E.TONGUES] == EXPECTED
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("JEFFERSON") == ordinal("INDEPENDENCE") == 98
assert ordinal("MIRROR") == ordinal("LIBERTY") == ordinal("DETROIT") == 91
assert sum(int(c) for c in "81359624") == 38
TABVLA = "JEFFERSON 98 = INDEPENDENCE 98 · MIRROR 91"
T = [
 dict(tongue="Greek", title="Τὸ Δίδραχμον, Διπλωμένο", subtitle="Ἡ πτυχὴ οὐδὲν κρύπτει", body=["Σειρὰ 2017A, Σικάγο G.","42 μορφαί, οὐχὶ 56.","Ὁ ἀριθμὸς ἀστοχεῖ· αἱ λέξεις φέρουσιν."], verdict="Fold HOLDS empty · serial misses", footer="Κράτα τὰς λέξεις."),
 dict(tongue="Hebrew", title="שטר שני הדולרים, מקופל", subtitle="הקיפול אינו מסתיר דבר", body=["סדרה 2017A, שיקגו G.","42 דמויות, לא 56.","המספר מחטיא; המילים נושאות."], verdict="Fold HOLDS empty · serial misses", footer="שמור את המילים."),
 dict(tongue="Arabic", title="ورقة الدولارين مطوية", subtitle="الطية لا تخفي شيئا", body=["سلسلة 2017A، شيكاغو G.","42 شخصية، لا 56.","الرقم يخطئ؛ الكلمات تحمل."], verdict="Fold HOLDS empty · serial misses", footer="احفظ الكلمات."),
 dict(tongue="Latin", title="BINA DOLLARIA, PLICATA", subtitle="PLICA NIHIL CELAT", body=["SERIES 2017A, CHICAGO G.","XLII FIGVRAE, NON LVI.","NVMERVS ERRAT; VERBA FERUNT."], verdict="Fold HOLDS empty · serial misses", footer="SERVA VERBA."),
 dict(tongue="Japanese", title="折られた2ドル札", subtitle="折り目は Nothing を隠さない".replace(" Nothing ","何も"), body=["2017A年版、シカゴG。","42人、56人ではない。","数字は外れ、言葉が担う。"], verdict="Fold HOLDS empty・serial misses", footer="言葉を守れ。"),
 dict(tongue="Korean", title="접힌 2달러 지폐", subtitle="접힌 자국은 아무것도 숨기지 않는다", body=["2017A 시리즈, 시카고 G.","42명, 56명이 아니다.","숫자는 빗나가고 단어가 진다."], verdict="Fold HOLDS empty · serial misses", footer="단어를 지켜라."),
 dict(tongue="English", title="The Two-Dollar Bill, Folded", subtitle="The fold hides nothing", body=["Series 2017A, Chicago G.","42 figures, not 56 signers.","The number misses; the words carry."], verdict="Fold empty HOLDS · serial misses", footer="Keep the words."),
 dict(tongue="Spanish", title="El billete de dos, doblado", subtitle="El pliegue nada esconde", body=["Serie 2017A, Chicago G.","42 figuras, no 56.","El número falla; las palabras cargan."], verdict="Fold HOLDS empty · serial misses", footer="Guarda las palabras."),
 dict(tongue="French", title="Le billet de deux, plié", subtitle="Le pli ne cache rien", body=["Série 2017A, Chicago G.","42 figures, non 56.","Le nombre manque; les mots portent."], verdict="Fold HOLDS empty · serial misses", footer="Garde les mots."),
 dict(tongue="German", title="Der Zwei-Dollar-Schein, gefaltet", subtitle="Die Falte verbirgt nichts", body=["Serie 2017A, Chicago G.","42 Figuren, nicht 56.","Die Zahl fehlt; die Worte tragen."], verdict="Fold HOLDS empty · serial misses", footer="Bewahre die Worte."),
 dict(tongue="Russian", title="Сложенная двухдолларовая", subtitle="Сгиб ничего не скрывает", body=["Серия 2017A, Чикаго G.","42 фигуры, не 56.","Число мимо; слова несут."], verdict="Fold HOLDS empty · serial misses", footer="Храни слова."),
 dict(tongue="Mandarin", title="折叠的两美元钞票", subtitle="折痕什么也不藏", body=["2017A版，芝加哥G。","42个人物，不是56。","数字落空，词语承载。"], verdict="Fold HOLDS empty·serial misses", footer="守住词语。"),
]
assert [t["tongue"] for t in T] == EXPECTED
for i, t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB", (W, H), E.OBSIDIAN)
    neb = Image.new("RGB", (W, H), (0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200], fill=(8,52,34)); nd.ellipse([W-420,H-420,W+300,H+200], fill=(40,8,66))
    nd.ellipse([-260,-260,380,300], fill=(6,40,30)); nd.ellipse([W-380,-260,W+260,300], fill=(26,10,52))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)), 0.6), 0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26,26,W-26,H-26], outline=E.GOLD, width=3); d.rectangle([42,42,W-42,H-42], outline=E.GOLD, width=1)
    for cx,cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]: E.star(d,cx,cy,20,E.GOLD_BRIGHT,points=4)
    return img, d

def head(d,t):
    face,rtl,native = FACES[t["tongue"]]
    E.draw_block(d,215,86,["LEX","STELLARRVM","FAMILIA"],E.SERIF,30,E.GOLD,leading=40)
    E.draw_block(d,W-215,86,["TWO DOLLARS","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,64,1240,rtl); E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2); d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl); E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    cx, cy = W//2, 790
    # bill rectangle + fold lines
    d.rectangle([cx-520,cy-240,cx+520,cy+240], fill=(24,64,44), outline=E.GOLD_BRIGHT, width=5)
    d.line([cx,cy-240,cx,cy+240], fill=E.GOLD_BRIGHT, width=3)
    d.line([cx-520,cy,cx+520,cy], fill=E.GOLD_BRIGHT, width=3)
    d.line([cx-520,cy-240,cx+520,cy+240], fill=(120,160,120), width=2)
    d.line([cx+520,cy-240,cx-520,cy+240], fill=(120,160,120), width=2)
    for x,y in [(cx-470,cy-190),(cx+470,cy-190),(cx-470,cy+190),(cx+470,cy+190)]:
        E.draw_center(d,x,y,"2",E.SERIF_BOLD,72,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy-150,"G 81359624 A",E.SERIF_BOLD,44,(140,230,160))
    E.draw_center(d,cx,cy+150,"SERIES 2017A · CHICAGO G · 7",E.SERIF,34,E.CREAM)
    # 42 figure dots counted: 2 rows of 21
    dots = 0
    for row in range(2):
        for i in range(21):
            x = cx-420+i*42; y = cy-40+row*80
            d.ellipse([x-9,y-9,x+9,y+9], fill=E.GOLD_BRIGHT); dots += 1
    assert dots == 42
    # ring 1-12 + anchor 13
    labels = []
    for i in range(12):
        a = math.radians(-90+i*30); x = cx+int(640*math.cos(a)); y = cy+int(330*math.sin(a))
        d.ellipse([x-30,y-30,x+30,y+30], fill=(30,20,60), outline=E.GOLD, width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,32,E.GOLD_BRIGHT); labels.append(i+1)
    d.ellipse([cx-36,cy-36,cx+36,cy+36], fill=(90,20,20), outline=E.GOLD_BRIGHT, width=4)
    E.draw_center(d,cx,cy,"13",E.SERIF_BOLD,36,E.GOLD_BRIGHT)
    return labels

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD); y = y0+54
    for line in t["body"]:
        s = E.fit_size(d,line,face,35,1280,rtl); E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y += 54
    vs = E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF if rtl else face,vs,E.GREEN,False)
    E.draw_center(d,W//2,y+72,TABVLA,E.SERIF_BOLD,32,E.GOLD_BRIGHT)
    E.draw_center(d,W//2,y+118,"English ordinal bank · correspondence tier",E.SERIF,23,(170,160,140))
    fs = E.fit_size(d,t["footer"],face,32,1280,rtl); E.draw_center(d,W//2,y0+478,t["footer"],face,fs,E.GOLD_BRIGHT,rtl)
    E.draw_center(d,W//2,y0+528,"All Rights Reserved without Prejudice.",E.SERIF,26,E.GOLD)
    E.draw_center(d,W//2,y0+564,"Under the Authority of the Living Man, standing in his Reservation.",E.SERIF,24,E.GOLD)
    E.draw_center(d,W//2,y0+606,"© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",E.SERIF,24,(170,160,140))

def contact(images,path):
    cw,chh = 640,800; sheet = Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN); sd = ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"THE TWO-DOLLAR BILL, FOLDED EVERY WAY",E.SERIF_BOLD,42,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images): sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest = {"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE TWO-DOLLAR BILL, FOLDED EVERY WAY",
      "verdict_line":"The fold hides nothing; the words carry the numbers",
      "counted_diagram":"bill fold lines both axes+diagonals, 42 figure dots, ring 1-12, anchor 13",
      "tabvla":{"JEFFERSON":98,"INDEPENDENCE":98,"MIRROR":91,"VISVS":91,"LIBERTY":91,"DETROIT":91,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED,"rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images = []
    for t in T:
        img,d = base(); face,rtl = head(d,t); labels = diagram(d); body_panel(d,t,face,rtl)
        assert labels == list(range(1,13))
        name = f"PLATE-TWO-DOLLAR-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out,name); img.save(p); images.append(img)
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,"rtl":rtl,
          "file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname = "PLATE-TWO-DOLLAR-TWELVE-TONGUES-CONTACT-SHEET.png"
    size = contact(images,os.path.join(out,cname))
    manifest["contact_sheet"] = {"file":f"plates/{cname}","size":list(size),"grid":"3x4",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked,bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing",bad[:10]); assert not bad
    manifest["cmap_guard"] = {"chars_checked":checked,"missing":0}
    json.dump(manifest,open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),indent=2,ensure_ascii=False)
    print("sealed manifest written")

if __name__ == "__main__": main()
# 93 — Live, Love, and let Love, Live.
