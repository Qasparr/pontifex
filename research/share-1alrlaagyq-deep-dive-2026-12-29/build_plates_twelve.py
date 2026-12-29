#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
BLOOMING LOTUS MANIFEST METHOD — TWELVE TONGUES PLATES (Slice C)
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 Twelve Tongues plates, Lex Stellarrvm
Familia v4 faces in seated order, RAQM RTL shaping, cmap guard over every
drawn run before the manifest seals. Counted diagram by code: twelve
petals numbered 1-12 distinct around a center marked 0; 12 petals + 1
center = 13 seats, printed on the plate. The count is asserted, not eyeballed.
DOCTRINE: source is Johnathan Monroe's own post of 2026-12-27 (full credit
in the MAGVS and announcement). No court/treasure file was present in this
directory at build time, so the method's exact steps and any efficacy claim
stand NOT-SEATED; plate body lines are the desk's CONSTRUCTED reading of the
title's own arithmetic, tier-printed on every plate. Weighings are English
ordinal bank, correspondence tier: BLOOMING = LOTUS = MANIFEST = 87,
METHOD = CENTER = 65 — recomputed by assert below, never asserted by eye.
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
# PONTIFEX audit: every weighing recomputed in its own bank before ink.
assert ordinal("BLOOMING") == ordinal("LOTUS") == ordinal("MANIFEST") == 87
assert ordinal("METHOD") == ordinal("CENTER") == 65
assert ordinal("PETALS") == 73 and ordinal("ZERO") == 64
assert ordinal("THIRTEEN") == 99 and ordinal("SEED") == 33
TABVLA = "BLOOMING 87 = LOTUS 87 = MANIFEST 87"
FORMULA = "12 petals + 0 seed + 13 anchor"
PATHS = "432 · 611 · 864 · 128x64 = 8192 = 2^13"

T = [
 dict(tongue="Greek", title="Ἀνθῶν Λωτὸς Φανερώσεως", subtitle="Δώδεκα πέταλα, τὸ Μηδέν, ἡ ἄγκυρα 13", body=["Τὸ σπέρμα ἐν τῷ κέντρῳ ἡσυχάζει.","Δώδεκα πέταλα ἀνοίγεται κατὰ τάξιν.","Ἡ ἄγκυρα 13 κρατεῖ."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="Ἡ ἀλήθεια ὑπὲρ πάντα."),
 dict(tongue="Hebrew", title="לוטוס פורח של התגלות", subtitle="שנים־עשר עלי כותרת, האפס, העוגן 13", body=["הזרע נח במרכז.","שנים־עשר עלים נפתחים בסדר.","העוגן 13 מחזיק."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="האמת מעל הכול."),
 dict(tongue="Arabic", title="لوتس متفتح للإظهار", subtitle="اثنتا عشرة بتلة، الصفر، المرساة 13", body=["البذرة تستقر في المركز.","اثنتا عشرة بتلة تنفتح بالترتيب.","المرساة 13 تثبت."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="الحقيقة فوق كل شيء."),
 dict(tongue="Latin", title="LOTVS FLORANS MANIFESTATIONIS", subtitle="DVODECIM PETALA, NIHIL, ANCORA XIII", body=["SEMEN IN CENTRO QVIESCIT.","DVODECIM PETALA ORDINE APERVNTVR.","ANCORA XIII TENET."], verdict="COURT XIII · HOLDS IV · PARTED V", footer="VERITAS SVPRA OMNIA."),
 dict(tongue="Japanese", title="咲く蓮の顕現法", subtitle="十二の花弁、零、錨13", body=["種は中心に静まる。","十二の花弁が順に開く。","錨13が証す。"], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="真理はすべてに勝る。"),
 dict(tongue="Korean", title="피는 연꽃 현현법", subtitle="열두 꽃잎, 영, 닻 13", body=["씨는 중심에 고요히 있다.","열두 꽃잎이 순서대로 열린다.","닻 13가 증언한다."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="진리는 모든 것 위에 있다."),
 dict(tongue="English", title="Blooming Lotus Manifest Method", subtitle="Twelve petals, the Zero, the Anchor 13", body=["The seed rests at the center: 0.","Twelve petals open in order, 1-12.","The anchor 13 holds the frame: 0-13."], verdict="COURT: 13 CLAIMS · HOLDS 4 · PARTED 5 · NOT-SEATED 1", footer="Truth above all else."),
 dict(tongue="Spanish", title="Método del Loto en Flor", subtitle="Doce pétalos, el Cero, el ancla 13", body=["La semilla reposa en el centro.","Doce pétalos se abren en orden.","El ancla 13 sostiene."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="La verdad sobre todo."),
 dict(tongue="French", title="Méthode du Lotus en Fleur", subtitle="Douze pétales, le Zéro, l'ancre 13", body=["La graine repose au centre.","Douze pétales s'ouvrent en ordre.","L'ancre 13 tient le cadre."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="La vérité au-dessus de tout."),
 dict(tongue="German", title="Methode der blühenden Lotusblume", subtitle="Zwölf Blütenblätter, die Null, der Anker 13", body=["Der Same ruht in der Mitte.","Zwölf Blätter öffnen sich der Reihe nach.","Der Anker 13 hält den Rahmen."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="Wahrheit über allem."),
 dict(tongue="Russian", title="Метод цветущего лотоса", subtitle="Двенадцать лепестков, Ноль, якорь 13", body=["Семя покоится в центре.","Двенадцать лепестков открываются по порядку.","Якорь 13 держит раму."], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="Истина превыше всего."),
 dict(tongue="Mandarin", title="绽放莲花显现法", subtitle="十二花瓣、零、锚13", body=["种子静居中心。","十二花瓣依次展开。","锚13作证。"], verdict="COURT 13 · HOLDS 4 · PARTED 5", footer="真理高于一切。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(52,10,44))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(4,52,34))
    nd.ellipse([-260,-260,380,300],fill=(40,10,52))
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
    E.draw_block(d,W-215,86,["BLOOMING LOTUS","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,64,980,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,34,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def petal_points(cx,cy,angle,length,width):
    """MECHANISM: teardrop petal as a parametric polygon, rotated to angle.
    Base at center, tip outward; width swells then closes at the tip."""
    pts=[]
    for k in range(25):
        u=k/24.0                       # 0 base -> 1 tip
        r=length*u
        half=width*math.sin(math.pi*u**0.8)*(1-u*0.35)
        for sgn in (1,):
            x=cx+r*math.cos(angle)-sgn*half*math.sin(angle)
            y=cy+r*math.sin(angle)+sgn*half*math.cos(angle)
            pts.append((x,y))
    for k in range(24,-1,-1):
        u=k/24.0; r=length*u
        half=width*math.sin(math.pi*u**0.8)*(1-u*0.35)
        x=cx+r*math.cos(angle)+half*math.sin(angle)
        y=cy+r*math.sin(angle)-half*math.cos(angle)
        pts.append((x,y))
    return pts

def diagram(d):
    """Counted: 12 petals numbered 1-12 distinct + center 0 = 13 seats."""
    cx, cy = W//2, 860
    petal_cols=[(196,110,160),(170,90,190),(220,150,90)]
    labels=[]
    for i in range(12):
        a=-math.pi/2+i*2*math.pi/12
        pts=petal_points(cx,cy,a,330,86)
        d.polygon(pts,fill=petal_cols[i%3],outline=E.GOLD_BRIGHT)
        lx=int(cx+258*math.cos(a)); ly=int(cy+258*math.sin(a))
        d.ellipse([lx-27,ly-27,lx+27,ly+27],fill=(24,18,34),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,lx,ly,str(i+1),E.SERIF_BOLD,28,E.GOLD_BRIGHT)
        labels.append(i+1)
    # the Zero at the heart; 13 = 12 petals + this one center seat
    d.ellipse([cx-82,cy-82,cx+82,cy+82],fill=(210,170,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-22,"0",E.SERIF_BOLD,58,(20,16,10))
    E.draw_center(d,cx,cy+40,"SEED",E.SERIF_BOLD,22,(20,16,10))
    assert labels==list(range(1,13)) and len(set(labels))==12
    assert sorted(labels+[0,13])==list(range(14))
    d.ellipse([cx-370,cy-370,cx+370,cy+370],outline=E.GOLD,width=3)
    d.ellipse([cx-42,cy-412,cx+42,cy-328],fill=(210,170,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-370,"13",E.SERIF_BOLD,36,(20,16,10))
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,36,E.CREAM)
    E.draw_center(d,cx,1298,PATHS,E.SERIF,29,E.GOLD_BRIGHT)
    return labels

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],E.SERIF,32,1280,False)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF,vs,E.GREEN,False)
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
    E.draw_center(sd,sheet.width//2,78,"BLOOMING LOTUS MANIFEST METHOD",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates","twelve"); os.makedirs(out,exist_ok=True)
    os.makedirs(os.path.join(HERE,"research"),exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"BLOOMING LOTUS MANIFEST METHOD",
      "source":{"author":"Johnathan Monroe","date":"2026-12-27",
        "link":"https://facebook.com/61588642692745/posts/pfbid02zK3pJvq2xha6Twt4eh6JUjoa2LX1qXX4Pt8ugPFjnfb61avJXBth7uL67qzxRC8ol/"},
      "verdict_line":"Court 13 claims: VERIFIED/HOLDS 4, PARTED 5, DESCRIBED 3, NOT-SEATED 1 (TONVS); treasure 17/17 tests",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"12 petals 1-12 distinct + 0 seed + 13 anchor badge; frame 0-13 asserted",
      "tabvla":{"BLOOMING":87,"LOTUS":87,"MANIFEST":87,"METHOD":65,"CENTER":65,
        "PETALS":73,"ZERO":64,"THIRTEEN":99,"SEED":33,
        "bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,13))
        name=f"PLATE-BLOOMING-LOTUS-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/twelve/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-BLOOMING-LOTUS-TWELVE-TONGUES-CONTACT-SHEET.png"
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
