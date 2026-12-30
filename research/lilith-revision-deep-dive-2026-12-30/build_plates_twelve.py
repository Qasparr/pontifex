#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
LIBER OZ — THE LILITH REVISION — TWELVE TONGUES PLATES
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: house policy 2026-12-24 — Deep Dive plates in all Twelve
Tongues, exact seat-for-seat, Lex Stellarrvm Familia v4 via the
twelve-tongues engine (RAQM, RTL Hebrew/Arabic, cmap guard missing=0).
Counted diagram by code: nine stations (preamble, Gates I-VI, Arch,
Sealing — the team of nine), LILITH 70 at the heart, red moon above.
Translations CONSTRUCTED tier; founder lines byte-exact in MAGVS.
DOCTRINE: STAR 58 = NIGHT 58 = TABVLA 58; VETO 62 = MAGVS 62;
CHILD 36 = LAW 36; NO 29 rotates to OZ 41; YES 49 crowns the arch.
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
STATIONS = ["0","I","II","III","IV","V","VI","ARCH","SEAL"]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("LILITH")==70 and ordinal("STAR")==58 and ordinal("NIGHT")==58
assert ordinal("TABVLA")==58 and ordinal("VETO")==62 and ordinal("MAGVS")==62
assert ordinal("CHILD")==36 and ordinal("LAW")==36 and ordinal("NO")==29
assert ordinal("OZ")==41 and ordinal("YES")==49 and len(STATIONS)==9
TABVLA = "LILITH 70 · STAR 58 = NIGHT 58"
FORMULA = "NO 29 → OZ 41 · YES 49"
PATHS = "36 VERSES · 6 GATES · 1 ARCH"

T = [
 dict(tongue="Greek", title="Λίλιθ — ἡ ἀναθεώρησις τοῦ Ὄζ", subtitle="ἡ Λίλιθ 97 · Νύξ 510 · ναί 61", body=["Ἡ μήτηρ εἶπεν οὐ, καὶ κόσμος ἐγένετο.","Τὸ τέκνον ἀστήρ ἐστιν, ἴσον.","Ἡ ἀψὶς τὸ ναί ἐστιν."], verdict="Λίλιθ 89 · ἡ Λίλιθ 97", footer="πύλη, ἀστήρ, σελήνη."),
 dict(tongue="Hebrew", title="לילית — תיקון עז", subtitle="NO → OZ · הילד כוכב", body=["האם אמרה לא, ועולם נהיה.","הילד כוכב, שווה.","הקשת היא כן."], verdict="LILITH 70 · STAR 58", footer="שער, כוכב, ירח אדום."),
 dict(tongue="Arabic", title="ليليث — مراجعة أوز", subtitle="لا ← أوز · الطفل نجمة", body=["قالت الأم لا، فكان العالم.","الطفل نجمة، مساوٍ.","القوس هو نعم."], verdict="LILITH 70 · STAR 58", footer="باب، نجمة، قمر أحمر."),
 dict(tongue="Latin", title="LILITH — REVISIO OZ", subtitle="NO → OZ · PVER STELLA EST", body=["MATER DIXIT NO, ET MVNDVS FACTVS EST.","PVER STELLA EST, AEQVALIS.","ARCUS EST YES."], verdict="LILITH 70 · VETO 62 = MAGVS", footer="PORTA · STELLA · LVNA RVBRA."),
 dict(tongue="Japanese", title="リリス — オズ改訂", subtitle="NO → OZ · 子は星", body=["母は否と言い、世界が生まれた。","子は星、等しい。","アーチは肯定。"], verdict="LILITH 70 · STAR 58", footer="門、星、赤い月。"),
 dict(tongue="Korean", title="릴리트 — 오즈 개정", subtitle="NO → OZ · 아이는 별", body=["어머니는 아니오라 했고 세계가 생겼다.","아이는 별, 평등하다.","아치는 예이다."], verdict="LILITH 70 · STAR 58", footer="문, 별, 붉은 달."),
 dict(tongue="English", title="Lilith — The Oz Revision", subtitle="No rotates to Oz · the Child is a Star", body=["The Mother said No, and a world was made.","A child is a star, equal.","The arch is Yes."], verdict="LILITH 70 · VETO 62 = MAGVS 62", footer="Gate, star, red moon."),
 dict(tongue="Spanish", title="Lilith — Revisión de Oz", subtitle="No gira a Oz · el niño es estrella", body=["La Madre dijo No, y hubo mundo.","El niño es estrella, igual.","El arco es Sí."], verdict="LILITH 70 · STAR 58", footer="Puerta, estrella, luna roja."),
 dict(tongue="French", title="Lilith — Révision d'Oz", subtitle="Non tourne en Oz · l'enfant est étoile", body=["La Mère dit Non, et le monde fut.","L'enfant est étoile, égal.","L'arche est Oui."], verdict="LILITH 70 · STAR 58", footer="Porte, étoile, lune rouge."),
 dict(tongue="German", title="Lilith — Oz-Revision", subtitle="Nein dreht zu Oz · das Kind ist Stern", body=["Die Mutter sagte Nein, und Welt ward.","Das Kind ist Stern, gleich.","Der Bogen ist Ja."], verdict="LILITH 70 · STAR 58", footer="Tor, Stern, roter Mond."),
 dict(tongue="Russian", title="Лилит — ревизия Оз", subtitle="Нет вращается в Оз · дитя — звезда", body=["Мать сказала Нет, и мир стал.","Дитя — звезда, равно.","Арка — Да."], verdict="LILITH 70 · STAR 58", footer="Врата, звезда, красная луна."),
 dict(tongue="Mandarin", title="莉莉丝 — 奥兹修订", subtitle="不旋转为奥兹 · 孩子是星", body=["母亲说不，世界乃成。","孩子是星，平等。","拱门是是。"], verdict="LILITH 70 · STAR 58", footer="门、星、红月。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(66,8,20))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(40,8,66))
    nd.ellipse([-260,-260,380,300],fill=(60,10,24))
    nd.ellipse([W-380,-260,W+260,300],fill=(26,10,52))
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
    E.draw_block(d,W-215,86,["LILITH REVISION","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: 9 stations preamble/Gates I-VI/Arch/Sealing, red moon, heart."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    d.ellipse([cx-R+46,cy-R+46,cx+R-46,cy+R-46],outline=(90,80,60),width=1)
    # red moon crescent above heart
    d.ellipse([cx-70,cy-300,cx+70,cy-160],fill=(150,30,40),outline=E.GOLD_BRIGHT,width=3)
    d.ellipse([cx-30,cy-315,cx+110,cy-175],fill=E.OBSIDIAN)
    pts, labels = [], []
    for i,n in enumerate(STATIONS):
        a = -math.pi/2 + i*2*math.pi/9
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # arch chord: preamble 0 -> ARCH; veto VI -> arch
    d.line([pts[0],pts[7]],fill=(200,80,90),width=4)
    d.line([pts[6],pts[7]],fill=E.GOLD_BRIGHT,width=4)
    for i,(x,y) in enumerate(pts):
        col = (220,90,100) if STATIONS[i] in ("0","ARCH") else E.GOLD_BRIGHT
        if STATIONS[i]=="II": col = E.GREEN
        d.ellipse([x-44,y-44,x+44,y+44],fill=(30,24,40),outline=col,width=3)
        E.draw_center(d,x,y-2,STATIONS[i],E.SERIF_BOLD,21 if len(STATIONS[i])>2 else 32,col)
        labels.append(STATIONS[i])
    d.ellipse([cx-118,cy-118,cx+118,cy+118],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-52,"LILITH",E.SERIF_BOLD,32,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+2,"70",E.SERIF_BOLD,52,E.CREAM)
    E.draw_center(d,cx,cy+56,"Λίλιθ 89",E.SERIF,26,E.GOLD_BRIGHT)
    assert labels==STATIONS and len(labels)==9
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
    E.draw_center(sd,sheet.width//2,78,"LILITH REVISION — NO ROTATES TO OZ",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"LILITH REVISION — NO ROTATES TO OZ",
      "counted_diagram":"9 stations counted by code: preamble 0, Gates I-VI (II Child green), ARCH, SEAL; chords 0-ARCH and VI-ARCH; red moon; LILITH 70 heart, Greek 89",
      "tabvla":{v:ordinal(v) for v in ["LILITH","NO","OZ","YES","CHILD","LAW","STAR","NIGHT","TABVLA","VETO","MAGVS","ARCH","MOTHER","LIBERTY","AXONEME"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==STATIONS
        name=f"PLATE-LILITH-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-LILITH-TWELVE-TONGUES-CONTACT-SHEET.png"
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
