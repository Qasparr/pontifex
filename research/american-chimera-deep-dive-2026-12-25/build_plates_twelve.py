#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
AMERICAN CHIMERA — TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: house policy 2026-12-24 plates in all Twelve Tongues,
exact layout, Lex Stellarrvm Familia v4 engine (RAQM, RTL, cmap
guard missing=0). Counted diagram by code: ring 1-12 + anchor 13,
three heads LION/GOAT/SERPENT, 64 codon seats ring-counted.
DOCTRINE: many peoples, one body; parts preserved, not dissolved;
synergy not argument. Translations tier CONSTRUCTED, on plate.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.expanduser("~/workspace/pontifex/research/twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H; assert (W, H) == (1600, 2000)
ORDER = ["Greek","Hebrew","Arabic","Latin","Japanese","Korean","English","Spanish","French","German","Russian","Mandarin"]
assert [t["name"] for t in E.TONGUES] == ORDER
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("AMERICAN")==64 and ordinal("CHIMERA")==57
assert ordinal("AMERICANCHIMERA")==121 and ordinal("CONSENT")==90
TABVLA = "AMERICAN 64 · CHIMERA 57 · TOGETHER 121 = 11x11"
LINE2 = "CONSENT 90 = QASPARR · DETROIT 91 = LIBERTY"
T = [
 dict(tongue="Greek", title="Ἡ Ἀμερικανικὴ Χίμαιρα", subtitle="Πολλοὶ λαοί, ἓν σῶμα",
  body=["Λέων ἔμπροσθεν, αἲξ μέση, ὄφις ὄπισθεν.","Τὰ μέρη μένει· οὐ διαλύεται.","Συνέργεια, οὐκ ἔρις."],
  verdict="HOLDS τὸ σύνθετον· αἱ κεφαλαὶ PARTED", footer="Ἐκ πολλῶν ἕν."),
 dict(tongue="Hebrew", title="הכימרה האמריקאית", subtitle="עמים רבים, גוף אחד",
  body=["אריה מלפנים, עז באמצע, נחש מאחור.","החלקים נשמרים, אינם נמסים.","סינרגיה, לא ויכוח."],
  verdict="HOLDS המורכב; הראשים PARTED", footer="מרבים אחד."),
 dict(tongue="Arabic", title="الخيميرا الأمريكية", subtitle="شعوب كثيرة، جسد واحد",
  body=["أسد في الأمام، ماعز في الوسط، ثعبان في الخلف.","الأجزاء محفوظة لا تذوب.","تآزر لا جدال."],
  verdict="HOLDS المركب؛ الرؤوس PARTED", footer="من الكثير واحد."),
 dict(tongue="Latin", title="CHIMAERA AMERICANA", subtitle="MVLTITVDO POPVLORVM, VNVM CORPVS",
  body=["LEO ANTE, CAPRA MEDIA, SERPENS RETRO.","PARTES SERVANTVR, NON SOLVVNTVR.","SYNERGIA, NON ARGVMENTVM."],
  verdict="HOLDS COMPOSITVM; CAPITA PARTED", footer="E PLVRIBVS VNVM."),
 dict(tongue="Japanese", title="アメリカン・キメラ", subtitle="多くの民、一つの体",
  body=["前は獅子、中は山羊、後は蛇。","部分は保たれ、溶けない。","相乗、議論ではない。"],
  verdict="HOLDS：複合。頭はPARTED", footer="多から一へ。"),
 dict(tongue="Korean", title="아메리칸 키메라", subtitle="많은 백성, 하나의 몸",
  body=["앞은 사자, 가운데는 염소, 뒤는 뱀.","부분은 보존되고 녹지 않는다.","시너지, 논쟁이 아니다."],
  verdict="HOLDS 복합; 머리는 PARTED", footer="여럿에서 하나로."),
 dict(tongue="English", title="The American Chimera", subtitle="Many peoples, one body",
  body=["Lion front, goat middle, serpent behind.","Parts preserved, never dissolved.","Synergy, not argument."],
  verdict="Composite HOLDS · heads PARTED", footer="Out of many, one."),
 dict(tongue="Spanish", title="La quimera americana", subtitle="Muchos pueblos, un cuerpo",
  body=["León delante, cabra en medio, serpiente detrás.","Las partes se guardan, no se disuelven.","Sinergia, no argumento."],
  verdict="HOLDS el compuesto · cabezas PARTED", footer="De muchos, uno."),
 dict(tongue="French", title="La chimère américaine", subtitle="Plusieurs peuples, un seul corps",
  body=["Lion devant, chèvre au milieu, serpent derrière.","Les parties gardées, jamais dissoutes.","Synergie, pas argument."],
  verdict="HOLDS le composite · têtes PARTED", footer="De plusieurs, un."),
 dict(tongue="German", title="Die amerikanische Chimära", subtitle="Viele Völker, ein Leib",
  body=["Löwe vorn, Ziege in der Mitte, Schlange hinten.","Teile bewahrt, nie aufgelöst.","Synergie, nicht Argument."],
  verdict="HOLDS das Komposit · Köpfe PARTED", footer="Aus vielen eins."),
 dict(tongue="Russian", title="Американская химера", subtitle="Многие народы, одно тело",
  body=["Лев спереди, коза в середине, змей позади.","Части сохранены, не растворены.","Синергия, не спор."],
  verdict="HOLDS составное · головы PARTED", footer="Из многих — одно."),
 dict(tongue="Mandarin", title="美国喀迈拉", subtitle="众民一体",
  body=["狮在前，羊在中，蛇在后。","部分保存，永不溶解。","协同，而非争论。"],
  verdict="HOLDS：复合。头PARTED", footer="合众为一。"),
]
assert [t["tongue"] for t in T] == ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(66,10,20))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(8,20,66))
    nd.ellipse([-260,-260,380,300],fill=(26,10,52))
    nd.ellipse([W-380,-260,W+260,300],fill=(50,40,6))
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
    E.draw_block(d,W-215,86,["AMERICAN CHIMERA","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,1240,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2); d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    """Counted: ring 1-12, anchor 13 star, 64 codon dots, 3 heads."""
    cx, cy = W//2, 855
    # 64 codon seats on outer ring
    codons = 0
    for i in range(64):
        a = 2*math.pi*i/64 - math.pi/2
        x, y = cx+430*math.cos(a), cy+300*math.sin(a)
        d.ellipse([x-7,y-7,x+7,y+7],fill=(120,200,255)); codons += 1
    assert codons == 64
    # body
    d.ellipse([cx-330,cy-90,cx+330,cy+190],fill=(52,30,70),outline=E.GOLD,width=4)
    # serpent tail curve right
    pts=[(cx+300+140*math.sin(k/9), cy+60+16*k) for k in range(19)]
    d.line(pts,fill=(90,220,140),width=16)
    # goat head middle (horns)
    d.ellipse([cx-80,cy-300,cx+80,cy-120],fill=(230,220,200),outline=E.GOLD_BRIGHT,width=4)
    for sgn in (-1,1):
        d.arc([cx+sgn*40-70,cy-400,cx+sgn*40+70,cy-260],start=200 if sgn<0 else -20,end=340 if sgn<0 else 160,fill=E.GOLD_BRIGHT,width=10)
    # lion head front left with mane
    for i in range(16):
        a=2*math.pi*i/16
        d.line([(cx-300+95*math.cos(a),cy-160+95*math.sin(a)),(cx-300+150*math.cos(a),cy-160+150*math.sin(a))],fill=(240,170,60),width=12)
    d.ellipse([cx-400,cy-260,cx-200,cy-60],fill=(240,190,90),outline=E.GOLD_BRIGHT,width=4)
    # serpent head right
    d.ellipse([cx+330,cy-230,cx+480,cy-110],fill=(90,220,140),outline=E.GOLD_BRIGHT,width=4)
    d.line([(cx+480,cy-170),(cx+540,cy-170)],fill=(255,90,90),width=6)
    d.line([(cx+540,cy-170),(cx+570,cy-195)],fill=(255,90,90),width=5)
    d.line([(cx+540,cy-170),(cx+570,cy-145)],fill=(255,90,90),width=5)
    # fire from goat mouth
    for i,dx in enumerate(range(-40,50,20)):
        d.polygon([(cx+dx,cy-120),(cx+dx+14,cy-40-i*6),(cx+dx+28,cy-120)],fill=(255,120,40))
    for (x,y,lab) in [(cx-300,cy-160,"LION 50"),(cx,cy-210,"GOAT 43"),(cx+360,cy-170,"SERPENT 97")]:
        E.draw_center(d,x,y+200 if lab!="GOAT 43" else y+185,lab,E.SERIF_BOLD,30,E.CREAM)
    # ring 1-12
    labels=[]
    for i in range(12):
        a = 2*math.pi*i/12 - math.pi/2
        x, y = cx+520*math.cos(a), cy+355*math.sin(a)
        d.ellipse([x-32,y-32,x+32,y+32],fill=(30,24,60),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,28,E.GOLD_BRIGHT); labels.append(i+1)
    E.star(d,cx,cy+40,54,E.GOLD_BRIGHT,points=5)
    E.draw_center(d,cx,cy+40,"13",E.SERIF_BOLD,26,(60,40,0))
    E.draw_center(d,cx,1262,TABVLA,E.SERIF_BOLD,32,E.CREAM)
    E.draw_center(d,cx,1306,LINE2,E.SERIF,28,E.GOLD_BRIGHT)
    return labels+[13]

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD); y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],face,vs,E.GREEN,rtl)
    E.draw_center(d,W//2,y+72,"64 CODONS · 12+1 · SYNERGY 113 / SOVEREIGN 114",E.SERIF_BOLD,30,E.GOLD_BRIGHT)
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
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN); sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"THE AMERICAN CHIMERA",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE AMERICAN CHIMERA","verdict_line":"Composite HOLDS; heads PARTED; parts preserved not dissolved",
      "tabvla":{"AMERICAN":64,"CHIMERA":57,"AMERICAN CHIMERA":121,"bank":"English ordinal","tier":"correspondence"},
      "counted":{"ring":list(range(1,13)),"anchor":13,"codon_dots":64,"heads":3},
      "translation_tier":"CONSTRUCTED","order":ORDER,"rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,14))
        name=f"PLATE-AMERICAN-CHIMERA-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,"rtl":rtl,
          "file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-AMERICAN-CHIMERA-TWELVE-TONGUES-CONTACT-SHEET.png"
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
