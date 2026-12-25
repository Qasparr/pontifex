#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
REBIS SINVSYSV — THE SEATS NOW RUN, TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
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
missing=0). Counted diagram by code: 5 sense seats + 2 (Vestigator,
Janvs) around REBIS coordinator, ring 1-12, anchor 13.
DOCTRINE: the seats now run. Sim harness + CHORUS wiring; seam printed, founder pen.
Translations tier CONSTRUCTED, printed on plate.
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
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("REBIS")==53 and ordinal("SINVSYSV")==149
assert ordinal("VESTIGATOR")==136 and ordinal("JANVS")==66
assert ordinal("VISVS")==91 and ordinal("ODORATVS")==114
TABVLA = "REBIS 53 · SINVSYSV 149 · VISVS 91 · JANVS 66"
FORMULA = "7 seats + REBIS · 110/110 tests pass"
PATHS = "charter 2026-11-29 · engine v0.23.0 · sim + chorus wired"

T = [
 dict(tongue="Greek", title="REBIS SINVSYSV", subtitle="Αἱ ἕδραι νῦν τρέχουσιν",
  body=["Ἑπτὰ ἕδραι ἐν ἀποδείξει αἰσθάνονται.","Ὁ χορὸς συνέζευκται, ἡ ῥαφὴ φαίνεται.","Αἱ ἕδραι νῦν τρέχουσιν."],
  verdict="ἕδραι RUN · 110/110", footer="Ἡ γραφὶς τοῦ ἱδρυτοῦ κρίνει."),
 dict(tongue="Hebrew", title="REBIS SINVSYSV", subtitle="המושבים רצים עתה",
  body=["שבעה מושבים חשים בהוכחה.","המקהלה חוברה, התפר נראה.","המושבים רצים עתה."],
  verdict="RUN seats · 110/110", footer="עט המייסד מכריע."),
 dict(tongue="Arabic", title="REBIS SINVSYSV", subtitle="المقاعد تعمل الآن",
  body=["سبعة مقاعد تُدرك في البرهان.","وُصلت الجوقة، والدرز ظاهر.","المقاعد تعمل الآن."],
  verdict="RUN seats · 110/110", footer="قلم المؤسس يفصل."),
 dict(tongue="Latin", title="REBIS SINVSYSV", subtitle="SEDES NVNC CVRRVNT",
  body=["SEPTEM SEDES IN PROBATIONE SENTIVNT.","CHORVS IVNCTVS, SVTVRA PATET.","SEDES NVNC CVRRVNT."],
  verdict="SEDES RUN · 110/110", footer="CALAMVS FVNDATORIS IVDICAT."),
 dict(tongue="Japanese", title="REBIS SINVSYSV", subtitle="座は今走る",
  body=["七つの座が証明の中で感じる。","合唱は結ばれ、継ぎ目は見える。","座は今走る。"],
  verdict="座RUN・110/110", footer="創設者のペンが決める."),
 dict(tongue="Korean", title="REBIS SINVSYSV", subtitle="자리가 이제 달린다",
  body=["일곱 자리가 증거 속에서 느낀다.","합창이 연결되고 이음매가 보인다.","자리가 이제 달린다."],
  verdict="자리 RUN · 110/110", footer="창립자의 펜이 결정한다."),
 dict(tongue="English", title="REBIS SINVSYSV", subtitle="The Seats Now Run",
  body=["Seven seats perceive in proof.","Chorus wired, seam printed.","The seats now run."],
  verdict="Seats RUN · 110/110 tests", footer="The founder's pen decides."),
 dict(tongue="Spanish", title="REBIS SINVSYSV", subtitle="Los asientos ya corren",
  body=["Siete asientos perciben en prueba.","Coro conectado, costura visible.","Los asientos ya corren."],
  verdict="Asientos RUN · 110/110", footer="La pluma del fundador decide."),
 dict(tongue="French", title="REBIS SINVSYSV", subtitle="Les sièges courent maintenant",
  body=["Sept sièges perçoivent en preuve.","Chœur relié, couture visible.","Les sièges courent maintenant."],
  verdict="Sièges RUN · 110/110", footer="La plume du fondateur décide."),
 dict(tongue="German", title="REBIS SINVSYSV", subtitle="Die Sitze laufen jetzt",
  body=["Sieben Sitze fühlen im Beweis.","Chor verbunden, Naht sichtbar.","Die Sitze laufen jetzt."],
  verdict="Sitze RUN · 110/110", footer="Die Feder des Gründers entscheidet."),
 dict(tongue="Russian", title="REBIS SINVSYSV", subtitle="Места теперь работают",
  body=["Семь мест чувствуют в доказательстве.","Хор соединён, шов виден.","Места теперь работают."],
  verdict="Места RUN · 110/110", footer="Перо основателя решает."),
 dict(tongue="Mandarin", title="REBIS SINVSYSV", subtitle="席位现在运行",
  body=["七个席位在证明中感知。","合唱已连接，接缝可见。","席位现在运行。"],
  verdict="席位RUN·110/110", footer="创始人的笔来决定。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

ROSTER = [("AUDITVS","Hearing"),("VISVS","Seeing"),("ODORATVS","Smelling"),
          ("GVSTVS","Tasting"),("VOCALIS","Talking"),
          ("VESTIGATOR","Proof"),("JANVS","Twin Gate")]
assert len(ROSTER) == 7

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
    E.draw_block(d,W-215,86,["REBIS SIM","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,1240,rtl)
    E.draw_center(d,W//2,200,t["title"],E.SERIF_BOLD,ts,E.GOLD_BRIGHT,False)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    """Counted: 7 seats (5 senses + Vestigator + Janvs) around REBIS,
    ring 1-12, anchor 13."""
    cx, cy, R = W//2, 760, 250
    labels = []
    for i,(name,office) in enumerate(ROSTER):
        a = -math.pi/2 + i*2*math.pi/7
        x, y = cx + R*math.cos(a)*1.55, cy + R*math.sin(a)*0.92
        hot = name in ("VESTIGATOR","JANVS")
        d.line([cx,cy,x,y],fill=E.GOLD,width=2)
        d.ellipse([x-118,y-52,x+118,y+52],
                  fill=(52,38,20) if hot else (30,24,40),
                  outline=E.GOLD_BRIGHT if hot else E.GOLD, width=4 if hot else 2)
        E.draw_center(d,x,y-14,name,E.SERIF_BOLD,27,E.GOLD_BRIGHT)
        E.draw_center(d,x,y+22,office,E.SERIF,24,E.CREAM)
        labels.append(name)
    assert labels == [n for n,_ in ROSTER]
    d.ellipse([cx-120,cy-70,cx+120,cy+70],fill=(20,14,34),
              outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-18,"REBIS",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+30,"sim coordinator",E.SERIF,22,E.CREAM)
    ry = 1130
    for i in range(12):
        x = cx + (i-5.5)*96
        d.ellipse([x-34,ry-34,x+34,ry+34],fill=(30,24,40),
                  outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,ry,str(i+1),E.SERIF_BOLD,28,E.GOLD_BRIGHT)
    d.ellipse([cx-36,ry+46,cx+36,ry+118],fill=E.OBSIDIAN,
              outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,ry+76,"13",E.SERIF_BOLD,34,E.GOLD_BRIGHT)
    E.draw_center(d,cx,1274,FORMULA,E.SERIF_BOLD,38,E.CREAM)
    E.draw_center(d,cx,1308,PATHS,E.SERIF,30,E.GOLD_BRIGHT)
    return labels

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF if rtl else face,vs,E.GREEN,False)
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
    E.draw_center(sd,sheet.width//2,78,"REBIS SINVSYSV — THE SEATS NOW RUN",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"REBIS SINVSYSV — THE SEATS NOW RUN",
      "verdict_line":"The seats now run. Sim harness and CHORUS wiring built; touch seam printed for founder pen.",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"7 seats (5 senses + Vestigator + Janvs) around REBIS, ring 1-12, anchor 13",
      "tabvla":{"REBIS":53,"SINVSYSV":149,"VESTIGATOR":136,"JANVS":66,
                "VISVS":91,"ODORATVS":114,"GVSTVS":109,"AUDITVS":96,"VOCALIS":81,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert len(labels)==7
        name=f"PLATE-REBIS-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_seats":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-REBIS-TWELVE-TONGUES-CONTACT-SHEET.png"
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
