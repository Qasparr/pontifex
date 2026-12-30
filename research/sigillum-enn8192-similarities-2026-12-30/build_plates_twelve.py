#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SIGILLVM x ENN 8192 — TWELVE TONGUES PLATES, HOUSE COLOVRS, LEX V4
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: Twelve Tongues engine, counted nine similarity stations,
House COLOVRS PURPLE 88 GOLD 38 GREEN 49 triad 175, cmap guard 0.
DOCTRINE: convergence at grammar, derivation NOT-SEATED.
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
STATIONS = ["CIRCLE","CENTER","XIII","QUARTERS","SUN","MOON","RING","CROSS","ANCHOR"]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("CHRISTI")==86==ordinal("COMPASS")
assert ordinal("ENCLAVE")==62==ordinal("MAGVS")
assert ordinal("CENTER")==65==ordinal("METHOD")
assert ordinal("THIRTEEN")==99 and ordinal("COINCIDENCE")==84
assert len(STATIONS)==9
assert ordinal("PURPLE")==88 and ordinal("GOLD")==38 and ordinal("GREEN")==49
assert 88+38+49==175 and ordinal("COLOVR")==85 and ordinal("COLOVRS")==104
# House COLOVRS canon; purple lightened for legibility on obsidian, canon exact in swatch
PURPLE=(75,0,130); PURPLE_LIGHT=(196,141,255); GOLD_B=(255,215,0)
GOLD_PALE=(240,214,150); GREEN_B=(46,204,113); GREEN_PALE=(150,235,185)
COLOVRS=[PURPLE_LIGHT,GOLD_B,GREEN_B]
SWATCHES=[("PURPLE 88",PURPLE),("GOLD 38",GOLD_B),("GREEN 49",GREEN_B)]
assert len(SWATCHES)==3
TABVLA = "CHRISTI 86 = COMPASS 86 · ENCLAVE 62 = MAGVS"
FORMULA = "XIII IN QUADRANT · 13 AT CENTRE"
PATHS = "HOLDS 4 · PARTED 5 · FAILS 2 · NOT-SEATED 1"

T = [
 dict(tongue="Greek", title="Σφραγὶς × Ἔνν 8192", subtitle="σύγκλισις γραμματικῆς · οὐ παραγωγή", body=["Ὁ κύκλος καὶ τὸ κέντρον μένει.","Τὸ δεκατρία ἐν ἀμφοτέροις.","Ἡ παραγωγὴ οὐκ ἕδραιται."], verdict="σφραγίς 1004 · Χριστός 1410", footer="κύκλος, κέντρον, ἥλιος, σελήνη."),
 dict(tongue="Hebrew", title="חותם × 8192", subtitle="התכנסות דקדוק · לא נגזרת", body=["המעגל והמרכז עומדים.","שלוש עשרה בשניהם.","הנגזרת אינה מיושבת."], verdict="CHRISTI 86 = COMPASS 86", footer="מעגל, מרכז, שמש, ירח."),
 dict(tongue="Arabic", title="ختم × 8192", subtitle="تقارب قواعد · لا اشتقاق", body=["الدائرة والمركز ثابتان.","ثلاثة عشر في كليهما.","الاشتقاق غير مثبت."], verdict="CHRISTI 86 = COMPASS 86", footer="دائرة، مركز، شمس، قمر."),
 dict(tongue="Latin", title="SIGILLVM × ENN 8192", subtitle="CONVERGENTIA · NON DERIVATIO", body=["CIRCVLVS ET CENTRVM MANENT.","XIII IN VTROQVE STAT.","DERIVATIO NON SEDET."], verdict="SIGILLVM 103 · SACRVM 76", footer="CIRCVLVS · CENTRVM · SOL · LVNA."),
 dict(tongue="Japanese", title="印章 × 8192", subtitle="文法の収束 · 由来ではない", body=["円と中心は立つ。","十三は両方にある。","由来は未確定。"], verdict="CHRISTI 86 = COMPASS 86", footer="円、中心、太陽、月。"),
 dict(tongue="Korean", title="인장 × 8192", subtitle="문법의 수렴 · 유래 아님", body=["원과 중심은 선다.","열셋은 둘 다에 있다.","유래는 미확정."], verdict="CHRISTI 86 = COMPASS 86", footer="원, 중심, 해, 달."),
 dict(tongue="English", title="Sigillum × Enn 8192", subtitle="Convergence of grammar · not derivation", body=["Circle and centre hold in both.","Thirteen stands in both seals.","Derivation is not seated."], verdict="THIRTEEN 99 · COINCIDENCE 84", footer="Circle, centre, sun, moon."),
 dict(tongue="Spanish", title="Sigilo × Enn 8192", subtitle="Convergencia · no derivación", body=["Círculo y centro se sostienen.","El trece está en ambos.","La derivación no se asienta."], verdict="CHRISTI 86 = COMPASS 86", footer="Círculo, centro, sol, luna."),
 dict(tongue="French", title="Sigillum × Enn 8192", subtitle="Convergence · non dérivation", body=["Cercle et centre tiennent.","Treize est dans les deux.","La dérivation n'est pas assise."], verdict="CHRISTI 86 = COMPASS 86", footer="Cercle, centre, soleil, lune."),
 dict(tongue="German", title="Siegel × Enn 8192", subtitle="Konvergenz · keine Ableitung", body=["Kreis und Zentrum halten.","Dreizehn steht in beiden.","Ableitung ist nicht gesetzt."], verdict="CHRISTI 86 = COMPASS 86", footer="Kreis, Zentrum, Sonne, Mond."),
 dict(tongue="Russian", title="Печать × Enn 8192", subtitle="Схождение · не происхождение", body=["Круг и центр держатся.","Тринадцать в обеих.","Происхождение не установлено."], verdict="CHRISTI 86 = COMPASS 86", footer="Круг, центр, солнце, луна."),
 dict(tongue="Mandarin", title="印章 × 8192", subtitle="语法汇聚 · 非源流", body=["圆与中心皆立。","十三在两者之中。","源流未定。"], verdict="CHRISTI 86 = COMPASS 86", footer="圆、中心、日、月。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(40,0,70))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(8,50,28))
    nd.ellipse([-260,-260,380,300],fill=(52,10,80))
    nd.ellipse([W-380,-260,W+260,300],fill=(10,44,24))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)),0.6),0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([24,24,W-24,H-24],outline=PURPLE_LIGHT,width=5)
    d.rectangle([36,36,W-36,H-36],outline=GOLD_B,width=3)
    d.rectangle([46,46,W-46,H-46],outline=GREEN_B,width=2)
    for i,(cx,cy) in enumerate([(46,46),(W-46,46),(46,H-46),(W-46,H-46)]):
        E.star(d,cx,cy,20,COLOVRS[i%3],points=4)
    return img,d

def head(d,t):
    face,rtl,native = FACES[t["tongue"]]
    E.draw_block(d,215,86,["LEX","STELLARRVM","FAMILIA","V4"],E.SERIF,30,PURPLE_LIGHT,leading=38)
    E.draw_block(d,W-215,86,["SIGILLVM x ENN","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}","HOUSE COLOVRS"],E.SERIF,30,GREEN_B,leading=38)
    ts = E.fit_size(d,t["title"],face,68,960,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,GOLD_B,rtl)
    d.line([300,258,620,258],fill=PURPLE_LIGHT,width=3)
    d.line([980,258,1300,258],fill=GREEN_B,width=3)
    E.star(d,286,258,10,PURPLE_LIGHT,points=4); E.star(d,1314,258,10,GREEN_B,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,GREEN_PALE,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,PURPLE_LIGHT,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED · LEX STELLARRVM FAMILIA V4 · HOUSE COLOVRS",E.SERIF,24,GREEN_B)
    return face,rtl

def diagram(d):
    """Counted: 9 stations preamble/Gates I-VI/Arch/Sealing, red moon, heart."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=PURPLE_LIGHT,width=3)
    d.ellipse([cx-R+46,cy-R+46,cx+R-46,cy+R-46],outline=(18,110,58),width=2)
    # purple moon crescent above heart
    d.ellipse([cx-70,cy-300,cx+70,cy-160],fill=PURPLE,outline=GOLD_B,width=3)
    d.ellipse([cx-30,cy-315,cx+110,cy-175],fill=E.OBSIDIAN)
    pts, labels = [], []
    for i,n in enumerate(STATIONS):
        a = -math.pi/2 + i*2*math.pi/9
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # arch chord: preamble 0 -> ARCH; veto VI -> arch
    d.line([pts[0],pts[7]],fill=PURPLE_LIGHT,width=4)
    d.line([pts[6],pts[7]],fill=GREEN_B,width=4)
    for i,(x,y) in enumerate(pts):
        col = COLOVRS[i%3]  # stations cycle House COLOVRS triad; II lands green
        d.ellipse([x-44,y-44,x+44,y+44],fill=(24,10,40),outline=col,width=3)
        E.draw_center(d,x,y-2,STATIONS[i],E.SERIF_BOLD,17 if len(STATIONS[i])>4 else 21,col)
        labels.append(STATIONS[i])
    d.ellipse([cx-118,cy-118,cx+118,cy+118],fill=(40,0,70),outline=GOLD_B,width=5)
    E.draw_center(d,cx,cy-52,"XIII / 13",E.SERIF_BOLD,32,PURPLE_LIGHT)
    E.draw_center(d,cx,cy+2,"13",E.SERIF_BOLD,52,GOLD_B)
    E.draw_center(d,cx,cy+56,"ANCHOR 59",E.SERIF,26,GREEN_B)
    assert labels==STATIONS and len(labels)==9
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,36,GOLD_PALE)
    E.draw_center(d,cx,1298,PATHS,E.SERIF,29,GREEN_B)
    return labels

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],PURPLE_LIGHT)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,GOLD_PALE,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF if rtl else face,vs,GREEN_B,False)
    E.draw_center(d,W//2,y+72,TABVLA,E.SERIF_BOLD,34,GOLD_B)
    E.draw_center(d,W//2,y+118,"English ordinal bank · correspondence tier",E.SERIF,23,GREEN_PALE)
    # Counted House COLOVRS swatches (3) with weighings, inside panel
    for i,(lab,col) in enumerate(SWATCHES):
        x0=560+i*170
        d.rectangle([x0,y0+368,x0+150,y0+386],fill=col,outline=GOLD_B,width=1)
        E.draw_center(d,x0+75,y0+404,lab,E.SERIF,17,GOLD_PALE)
    assert len(SWATCHES)==3
    fs=E.fit_size(d,t["footer"],face,32,1280,rtl)
    E.draw_center(d,W//2,y0+478,t["footer"],face,fs,GREEN_B,rtl)
    E.draw_center(d,W//2,y0+528,"All Rights Reserved without Prejudice.",E.SERIF,26,GOLD_B)
    E.draw_center(d,W//2,y0+564,"Under the Authority of the Living Man, standing in his Reservation.",E.SERIF,24,GOLD_PALE)
    E.draw_center(d,W//2,y0+606,"© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",E.SERIF,24,PURPLE_LIGHT)

def plate(t):
    img,d=base(); face,rtl=head(d,t); labels=diagram(d); body_panel(d,t,face,rtl)
    return img,labels

def contact(images,path):
    cw,chh=640,800
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN)
    sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=PURPLE_LIGHT,width=5)
    sd.rectangle([32,32,sheet.width-32,sheet.height-32],outline=GOLD_B,width=3)
    sd.rectangle([42,42,sheet.width-42,sheet.height-42],outline=GREEN_B,width=2)
    E.draw_center(sd,sheet.width//2,78,"SIGILLVM x ENN 8192 — CONVERGENCE, NOT DERIVATION",E.SERIF_BOLD,44,GOLD_B)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA V4 · HOUSE COLOVRS",E.SERIF,32,GREEN_B)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"SIGILLVM x ENN 8192 — CONVERGENCE, NOT DERIVATION",
      "counted_diagram":"9 similarity stations counted by code cycling House COLOVRS; XIII/13 heart; counted COLOVRS swatches 3",
      "house_colovrs":{"PURPLE":88,"GOLD":38,"GREEN":49,"triad":175,"COLOVR":85,"COLOVRS":104,"font":"Lex Stellarrvm Familia v4","prior_plates":"plates-prior-2026-12-30/ preserved marked, never vanished"},
      "tabvla":{v:ordinal(v) for v in ["SIGILLVM","SACRVM","CHRISTI","COMPASS","ENCLAVE","MAGVS","CENTER","METHOD","ANCHOR","SEAL","THIRTEEN","COINCIDENCE"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==STATIONS
        name=f"PLATE-SIGILLVM-ENN-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-SIGILLVM-ENN-TWELVE-TONGUES-CONTACT-SHEET.png"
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
