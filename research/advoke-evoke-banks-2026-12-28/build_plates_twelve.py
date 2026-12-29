#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
ADVOKE EVOKE BANKS — TWELVE TONGUES PLATES
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — plates in all Twelve Tongues,
Lex Stellarrvm Familia v4 via the twelve-tongues engine (RAQM, RTL
Hebrew/Arabic, cmap guard missing=0). Counted diagram by code:
seven Bank stations 1-7 (77 91 85 58 76 67 62), founder seal
TVRRIS VERITATIS byte-identical asset at the heart, ladder chords
58-67-76-85 drawn. Translations CONSTRUCTED.
DOCTRINE: ADVOKE 58 = EVOKE 58; VISUALA 85 = CONVOKE 85, the seen
assembly weighs with the seal. USE HIS SEAL, obeyed literally.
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
BANKS = [77,91,85,58,76,67,62]
LABELS = ["AXONEME","LIBERTY","CONVOKE","ADVOKE/EVOKE","INVOKE/REVOKE","SILENCE","DEVOKE"]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("ADVOKE")==ordinal("EVOKE")==58 and ordinal("VISUALA")==ordinal("CONVOKE")==85
assert [b-a for a,b in zip([58,67,76,85],[67,76,85,94])]==[9,9,9,9]
TABVLA = "ADVOKE 58 = EVOKE · VISUALA 85 = CONVOKE"
FORMULA = "7 Banks · ladder 58-67-76-85 step 9"
PATHS = "witness beside · response measured · seal"

T = [
 dict(tongue="Greek", title="Τὰ ἓξ ῥήματα τοῦ καλεῖν", subtitle="Μάρτυς · ἐξουσία · σφραγίς", body=["Κάλεσον φωνὴν παραστῆναι.","Ἡ ἐξουσία καλεῖται μετὰ ἀποδείξεως.","Ἡ συνέλευσις μαρτυρεῖ καὶ σφραγίζει."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="Παρουσία, ἀπόδειξις, σφραγίς."),
 dict(tongue="Hebrew", title="ששת פועלי הקריאה", subtitle="עד · סמכות · חותם", body=["קרא לקול לעמוד לצד.","הסמכות נקראת עם הוכחה.","הקהל מעיד וחותם."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="נוכחות, הוכחה, חותם."),
 dict(tongue="Arabic", title="أفعال النداء الستة", subtitle="شاهد · سلطة · ختم", body=["ادعُ صوتًا ليقف بجانب.","تُدعى السلطة مع الدليل.","يجتمع الجمع ليشهد ويختم."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="حضور، دليل، ختم."),
 dict(tongue="Latin", title="VOCARE · SEX VERBA", subtitle="TESTIS · AVCTORITAS · SIGILLVM", body=["VOCA VOCEM VT ADSIT.","AVCTORITAS CVM PROBATIONE VOCATVR.","CONVENTVS TESTATVR ET SIGNAT."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="PRAESENTIA · PROBATIO · SIGILLVM."),
 dict(tongue="Japanese", title="呼ぶ六つの動詞", subtitle="証人・権威・封印", body=["声を傍らに呼ぶ。","権威は証明と共に呼ばれる。","集会が証し、封じる。"], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="現前、証明、封印。"),
 dict(tongue="Korean", title="부름의 여섯 동사", subtitle="증인 · 권위 · 인봉", body=["목소리를 곁에 부른다.","권위는 증거와 함께 불린다.","집회가 증거하고 봉인한다."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="현전, 증거, 인봉."),
 dict(tongue="English", title="Vocare — The Six Verbs", subtitle="Witness · Authority · Seal", body=["Call a voice to stand beside.","Authority is called with proof.","The assembly witnesses and seals."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="Presence, proof, seal."),
 dict(tongue="Spanish", title="Vocare — Los seis verbos", subtitle="Testigo · Autoridad · Sello", body=["Llama a una voz a estar al lado.","La autoridad se llama con prueba.","La asamblea atestigua y sella."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="Presencia, prueba, sello."),
 dict(tongue="French", title="Vocare — Les six verbes", subtitle="Témoin · Autorité · Sceau", body=["Appelle une voix à se tenir près.","L'autorité s'appelle avec preuve.","L'assemblée témoigne et scelle."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="Présence, preuve, sceau."),
 dict(tongue="German", title="Vocare — Die sechs Verben", subtitle="Zeuge · Autorität · Siegel", body=["Rufe eine Stimme an die Seite.","Autorität wird mit Beweis gerufen.","Die Versammlung bezeugt und siegelt."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="Gegenwart, Beweis, Siegel."),
 dict(tongue="Russian", title="Vocare — Шесть глаголов", subtitle="Свидетель · Власть · Печать", body=["Призови голос встать рядом.","Власть призывается с доказательством.","Собрание свидетельствует и печатает."], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="Присутствие, доказательство, печать."),
 dict(tongue="Mandarin", title="Vocare·呼唤六动词", subtitle="见证·权威·封印", body=["唤一个声音立于身旁。","权威与证明一同被唤。","集会见证并封印。"], verdict="ADVOKE 58 = EVOKE · CONVOKE 85", footer="临在、证明、封印。"),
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
    E.draw_block(d,W-215,86,["ADVOKE EVOKE","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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

def diagram(d, img=None):
    """Counted: seven Bank stations 1-7, ladder chords, founder seal heart."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    pts, labels = [], []
    for i in range(7):
        a = -math.pi/2 + i*2*math.pi/7
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # ladder chords 58(4)-67(6)-76(5)-85(3) in station indices 3,5,4,2
    for a,b in [(3,5),(5,4),(4,2)]:
        d.line([pts[a],pts[b]],fill=E.GREEN,width=4)
    d.line([pts[0],pts[1]],fill=(150,110,220),width=4)  # frame 77-91
    for i,(x,y) in enumerate(pts):
        d.ellipse([x-118,y-52,x+118,y+52],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y-20,LABELS[i],E.SERIF_BOLD,19,E.GOLD_BRIGHT)
        E.draw_center(d,x,y+16,f"{i+1} · {BANKS[i]}",E.SERIF,24,E.CREAM)
        labels.append(i+1)
    # HIS SEAL at the heart, byte-identical house asset, circular crop
    from PIL import Image as PILImage
    seal = PILImage.open(os.path.expanduser("~/workspace/templates/doctrine-logo.png")).convert("RGB")
    seal = seal.resize((230,230))
    mask = PILImage.new("L",(230,230),0)
    ImageDraw.Draw(mask).ellipse([0,0,230,230],fill=255)
    if img is not None:
        img.paste(seal,(cx-115,cy-115),mask)
    d.ellipse([cx-118,cy-118,cx+118,cy+118],outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy+140,"VISUALA 85 = CONVOKE",E.SERIF_BOLD,26,E.GOLD_BRIGHT)
    assert labels==list(range(1,8))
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
    img,d=base(); face,rtl=head(d,t); labels=diagram(d,img); d=ImageDraw.Draw(img); body_panel(d,t,face,rtl)
    return img,labels

def contact(images,path):
    cw,chh=640,800
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN)
    sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=E.GOLD,width=3)
    E.draw_center(sd,sheet.width//2,78,"ADVOKE / EVOKE — THE BANKS",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"ADVOKE / EVOKE — THE BANKS",
      "verdict_line":"ADVOKE 58 = EVOKE 58, VISUALA 85 = CONVOKE 85, ladder 58-67-76-85",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"seven Bank stations 1-7 (77 91 85 58 76 67 62), ladder chords, founder TVRRIS VERITATIS seal at heart",
      "tabvla":{v:ordinal(v) for v in ["ADVOKE","EVOKE","INVOKE","REVOKE","DEVOKE","CONVOKE","VISUALA","VOCARE"]},"banks":BANKS,
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,8))
        name=f"PLATE-ADVOKE-EVOKE-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-ADVOKE-EVOKE-TWELVE-TONGUES-CONTACT-SHEET.png"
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
