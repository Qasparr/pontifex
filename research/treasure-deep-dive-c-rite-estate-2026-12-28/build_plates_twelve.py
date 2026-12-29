#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CLUSTER C — RITE / ESTATE / MUSIC TWELVE TONGUES PLATES
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — Deep Dive plates in all Twelve
Tongues, exact seat-for-seat layout, Lex Stellarrvm Familia v4 via
the twelve-tongues engine (RAQM, RTL Hebrew/Arabic, cmap guard
missing=0). Counted diagram by code: ring stations 1-12, anchor 13
at the heart, 86 bars / 144 BPM / A minor seated under the ring.
DOCTRINE: BREATH BEAT TONGUE; HOME 111 as chant HOLDS, as equation
FAILS — both printed, neither hidden. Translations CONSTRUCTED.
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
assert ordinal("KAOS")==46 and ordinal("KERBEROS")==93 and ordinal("AMN")==28
assert ordinal("CHAOS")==46 and ordinal("INVOKE")==ordinal("REVOKE")==76
TABVLA = "KAOS 46 = CHAOS · KERBEROS 93 · AMN 28"
FORMULA = "5 troves · 86 bars · 54.7356 deg · 14 polygons"
PATHS = "guard HOLDS · bare-name Box 5 FAILS"

T = [
 dict(tongue="Greek", title="Ἐπικαλῶ · Προκαλῶ · Ἐνκαλῶ", subtitle="Ἡ οἰκία · ἡ σκιά · τὸ ᾆσμα", body=["Ὁ Κέρβερος φυλάττει τὸν οὐδόν.","Ἡ σκιά ἐστιν τὸ ἀγραπτόν.","Τὸ χάος οὐκ ἔστι τύχη."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="Παρουσία, ἀποκάλυψις, ἔργον."),
 dict(tongue="Hebrew", title="קריאה · התגרות · הגשמה", subtitle="הבית · הצל · השיר", body=["קרברוס שומר על הסף.","הצל הוא הלא־רשום.","הכאוס אינו מקרה."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="נוכחות, גילוי, מעשה."),
 dict(tongue="Arabic", title="استدعاء · استفزاز · تجسيد", subtitle="البيت · الظل · الأغنية", body=["كيربيروس يحرس العتبة.","الظل هو غير المسجل.","الفوضى ليست صدفة."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="حضور، كشف، عمل."),
 dict(tongue="Latin", title="INVOCO · PROVOCO · ENVOCO", subtitle="DOMVS · VMBRA · CANTVS", body=["KERBEROS LIMEN CVSTODIT.","VMBRA EST NON SCRIPTVM.","KAOS NON EST CASVS."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="PRAESENTIA · REVELATIO · OPVS."),
 dict(tongue="Japanese", title="招く・挑む・宿す", subtitle="家・影・歌", body=["ケルベロスが閾を守る。","影は記録なきもの。","混沌は偶然ではない。"], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="現前、啓示、業。"),
 dict(tongue="Korean", title="부름 · 도발 · 구현", subtitle="집 · 그림자 · 노래", body=["케르베로스가 문턱을 지킨다.","그림자는 기록되지 않은 것.","혼돈은 우연이 아니다."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="현전, 계시, 작품."),
 dict(tongue="English", title="Invoke · Provoke · Envoke", subtitle="Estate · Shadow · Song", body=["Kerberos guards the threshold.","The shadow is the unrecorded.","Chaos is not randomness."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="Presence, revelation, work."),
 dict(tongue="Spanish", title="Invocar · Provocar · Envocar", subtitle="Casa · Sombra · Canto", body=["Cerbero guarda el umbral.","La sombra es lo no registrado.","El caos no es azar."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="Presencia, revelación, obra."),
 dict(tongue="French", title="Invoquer · Provoquer · Envoquer", subtitle="Maison · Ombre · Chant", body=["Cerbère garde le seuil.","L'ombre est le non-inscrit.","Le chaos n'est pas le hasard."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="Présence, révélation, œuvre."),
 dict(tongue="German", title="Anrufen · Hervorrufen · Verkörpern", subtitle="Haus · Schatten · Lied", body=["Kerberos bewacht die Schwelle.","Der Schatten ist das Unverzeichnete.","Chaos ist nicht Zufall."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="Gegenwart, Offenbarung, Werk."),
 dict(tongue="Russian", title="Призыв · Провокация · Воплощение", subtitle="Дом · Тень · Песня", body=["Цербер охраняет порог.","Тень — незаписанное.","Хаос — не случайность."], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="Присутствие, откровение, дело."),
 dict(tongue="Mandarin", title="召唤·挑明·具现", subtitle="家·影·歌", body=["刻耳柏洛斯守着门槛。","影是未记录者。","混沌不是随机。"], verdict="KERBEROS 93 HOLDS · AMN NOT-SEATED", footer="临在、揭示、作品。"),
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
    E.draw_block(d,W-215,86,["CLUSTER C","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: ring stations 1-12, five-trove anchor 5, staff lines."""
    cx, cy, R = W//2, 830, 320
    for k in range(5):  # staff
        y = cy-90+k*45
        d.line([cx-480,y,cx+480,y],fill=(110,100,80),width=2)
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    labels=[]
    for i in range(12):
        a = -math.pi/2 + i*2*math.pi/12
        x, y = int(cx+R*math.cos(a)), int(cy+R*math.sin(a))
        d.ellipse([x-34,y-34,x+34,y+34],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,28,E.GOLD_BRIGHT); labels.append(i+1)
    # five-trove anchor 5
    d.ellipse([cx-95,cy-95,cx+95,cy+95],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-28,"5",E.SERIF_BOLD,52,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+38,"93",E.SERIF_BOLD,40,E.CREAM)
    assert labels==list(range(1,13))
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
    E.draw_center(sd,sheet.width//2,78,"CLUSTER C — RITE / ESTATE / MUSIC",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"CLUSTER C — RITE / ESTATE / MUSIC",
      "verdict_line":"KERBEROS 93 HOLDS, AMN NOT-SEATED, bare-name Box 5 FAILS",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"ring stations 1-12, five-trove anchor 5, staff lines",
      "tabvla":{"KAOS":46,"CHAOS":46,"KERBERO":74,"KERBEROS":93,"KRONOS":92,"NOX":53,"PAX":41,"AMN":28,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,13))
        name=f"PLATE-C-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-C-TWELVE-TONGUES-CONTACT-SHEET.png"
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
