#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
NAAM MERA SHEESHA — TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: founder order 2026-12-25 — post the shop link with his
screenshot first and Plates in all Twelve Tongues. Exact seat-for-seat
layout, Lex Stellarrvm Familia v4 via the twelve-tongues engine (RAQM,
RTL Hebrew/Arabic, cmap guard missing=0). Counted diagram by code:
12 ring seats labelled 1-12 around one mirror, anchor 13 at its heart.
DOCTRINE: my name is a mirror, my word is true; mirror don't lie.
Founder ear verdict 2026-12-25: "Naam meera sheesha is fire" (his
spelling in the screenshot preserved; track title seated NAAM MERA
SHEESHA). Translations tier CONSTRUCTED, printed on plate.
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
def ordinal(w): return sum(ord(c)-64 for c in w if c.isalpha())
assert ordinal("NAAM MERA SHEESHA")==131
assert ordinal("MIRROR")==91 and ordinal("DETROIT")==91 and ordinal("LIBERTY")==91
assert ordinal("FIRE")==38 and ordinal("QASPARR")==90
TABVLA = "NAAM MERA SHEESHA 131 · MIRROR 91 = DETROIT = LIBERTY"
LINE1 = "Jina langu ni kioo, neno langu ni kweli"
LINE2 = "English · Punjabi · Swaheli"

T = [
 dict(tongue="Greek", title="Τὸ ὄνομά μου κάτοπτρον",
  subtitle="Ὁ λόγος μου ἀληθής ἐστιν",
  body=["Τὸ ὄνομά μου κάτοπτρον ἐστίν.","Ὁ λόγος μου ἀληθής ἐστιν.","Τὸ κάτοπτρον οὐ ψεύδεται."],
  verdict="FIRE · founder ear verdict",
  footer="Τὸ κάτοπτρον οὐ ψεύδεται."),
 dict(tongue="Hebrew", title="שמי מראה",
  subtitle="דברי אמת",
  body=["שמי מראה.","דברי אמת.","המראה אינה משקרת."],
  verdict="FIRE · founder ear verdict",
  footer="המראה אינה משקרת."),
 dict(tongue="Arabic", title="اسمي مرآة",
  subtitle="كلمتي حق",
  body=["اسمي مرآة.","كلمتي حق.","المرآة لا تكذب."],
  verdict="FIRE · founder ear verdict",
  footer="المرآة لا تكذب."),
 dict(tongue="Latin", title="NOMEN MEVM SPECVLVM",
  subtitle="VERBVM MEVM VERVM EST",
  body=["NOMEN MEVM SPECVLVM EST.","VERBVM MEVM VERVM EST.","SPECVLVM NON MENTITVR."],
  verdict="FIRE · founder ear verdict",
  footer="SPECVLVM NON MENTITVR."),
 dict(tongue="Japanese", title="私の名前は鏡",
  subtitle="私の言葉は真実",
  body=["私の名前は鏡。","私の言葉は真実。","鏡は嘘をつかない。"],
  verdict="FIRE · founder ear verdict",
  footer="鏡は嘘をつかない。"),
 dict(tongue="Korean", title="내 이름은 거울",
  subtitle="내 말은 진실이다",
  body=["내 이름은 거울이다.","내 말은 진실이다.","거울은 거짓말하지 않는다."],
  verdict="FIRE · founder ear verdict",
  footer="거울은 거짓말하지 않는다."),
 dict(tongue="English", title="Naam Mera Sheesha",
  subtitle="My name is a mirror",
  body=["My name is a mirror.","My word is true.","Mirror don't lie."],
  verdict="FIRE · founder ear verdict",
  footer="Mirror don't lie."),
 dict(tongue="Spanish", title="Mi nombre es un espejo",
  subtitle="Mi palabra es verdad",
  body=["Mi nombre es un espejo.","Mi palabra es verdad.","El espejo no miente."],
  verdict="FIRE · founder ear verdict",
  footer="El espejo no miente."),
 dict(tongue="French", title="Mon nom est un miroir",
  subtitle="Ma parole est vraie",
  body=["Mon nom est un miroir.","Ma parole est vraie.","Le miroir ne ment pas."],
  verdict="FIRE · founder ear verdict",
  footer="Le miroir ne ment pas."),
 dict(tongue="German", title="Mein Name ist ein Spiegel",
  subtitle="Mein Wort ist wahr",
  body=["Mein Name ist ein Spiegel.","Mein Wort ist wahr.","Der Spiegel lügt nicht."],
  verdict="FIRE · founder ear verdict",
  footer="Der Spiegel lügt nicht."),
 dict(tongue="Russian", title="Моё имя — зеркало",
  subtitle="Моё слово — правда",
  body=["Моё имя — зеркало.","Моё слово — правда.","Зеркало не лжёт."],
  verdict="FIRE · founder ear verdict",
  footer="Зеркало не лжёт."),
 dict(tongue="Mandarin", title="我的名字是镜子",
  subtitle="我的话是真的",
  body=["我的名字是镜子。","我的话是真的。","镜子不说谎。"],
  verdict="FIRE · founder ear verdict",
  footer="镜子不说谎。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(52,10,66))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(66,26,4))
    nd.ellipse([-260,-260,380,300],fill=(26,10,52))
    nd.ellipse([W-380,-260,W+260,300],fill=(52,30,6))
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
    E.draw_block(d,W-215,86,["NAAM MERA","SHEESHA",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: 12 ring seats 1-12, one mirror, anchor 13 at its heart."""
    cx, cy, R = W//2, 830, 340
    # mirror: tall oval, glass gradient bands, gold frame
    d.ellipse([cx-190,cy-300,cx+190,cy+300],fill=(18,26,44),outline=E.GOLD_BRIGHT,width=8)
    d.ellipse([cx-168,cy-278,cx+168,cy+278],outline=E.GOLD,width=2)
    for k in range(7):
        x = cx-108+k*36
        d.line([x,cy-205+abs(k-3)*30,x-44,cy+205-abs(k-3)*30],
               fill=(70,110,160) if k%2 else (46,70,110),width=10)
    # flame beside seat 1 (founder verdict), drawn by code; clear of text
    for (fx,fy,fr,col) in [(cx+86,cy-356,34,(255,120,30)),(cx+86,cy-366,23,(255,180,60)),
                           (cx+86,cy-372,13,(255,230,150))]:
        d.ellipse([fx-fr,fy-fr,fx+fr,fy+fr],fill=col)
    # reflection rays to ring seats
    labels=[]
    for i in range(12):
        a = math.radians(i*30-90)
        x2, y2 = cx+R*math.cos(a), cy+R*math.sin(a)
        d.line([cx,cy,x2,y2],fill=(120,90,40),width=2)
        d.ellipse([x2-30,y2-30,x2+30,y2+30],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x2,y2,str(i+1),E.SERIF_BOLD,28,E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels==list(range(1,13))
    # anchor 13 at mirror heart
    d.ellipse([cx-46,cy-46,cx+46,cy+46],fill=E.OBSIDIAN,outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy,"13",E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    E.draw_center(d,cx,1262,LINE1,E.SERIF_BOLD,36,E.CREAM)
    E.draw_center(d,cx,1308,LINE2,E.SERIF,30,E.GOLD_BRIGHT)
    return labels+[13]

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF,vs,(255,150,60),False)
    E.draw_center(d,W//2,y+72,TABVLA,E.SERIF_BOLD,32,E.GOLD_BRIGHT)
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
    E.draw_center(sd,sheet.width//2,78,"NAAM MERA SHEESHA",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Plates in all Twelve Tongues (founder order 2026-12-24); screenshot first (founder order 2026-12-25)",
      "plate":"NAAM MERA SHEESHA",
      "verdict_line":"My name is a mirror, my word is true; mirror don't lie; founder ear verdict: fire",
      "counted_diagram":"12 ring seats 1-12, 1 mirror, anchor 13 at heart, 1 flame",
      "tabvla":{"NAAM MERA SHEESHA":131,"MIRROR":91,"DETROIT":91,"LIBERTY":91,
                "bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,14))
        name=f"PLATE-NAAM-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-NAAM-TWELVE-TONGUES-CONTACT-SHEET.png"
    size=contact(images,os.path.join(out,cname))
    manifest["contact_sheet"]={"file":f"plates/{cname}","size":list(size),"grid":"3x4",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked,bad=E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing",bad[:10]); assert not bad
    manifest["cmap_guard"]={"chars_checked":checked,"missing":0}
    json.dump(manifest,open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),indent=2,ensure_ascii=False)
    print("sealed manifest written")

if __name__=="__main__":
    main()
