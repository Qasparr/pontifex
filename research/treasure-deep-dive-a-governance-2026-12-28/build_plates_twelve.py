#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TREASURE DEEP DIVE A GOVERNANCE — TWELVE TONGUES PLATES
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 Twelve Tongues, Lex v4 RAQM RTL cmap guard. Counted diagram by code: six governance nodes 1-6 distinct around GOVERNOR anchor, three keyring arcs.
DOCTRINE: Cluster A four findings courted; translations CONSTRUCTED printed on plate; chamber/design only, SM-S166V excluded.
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
assert ordinal("MASTER")==ordinal("SPLIT")==76 and ordinal("HOUSE")==ordinal("ROOT")==68 and ordinal("CHAMBER")==ordinal("ACCESS")==50 and ordinal("GOVERNOR")==114 and ordinal("KERBEROS")==93 and ordinal("CAPABILITY")==ordinal("TRUST")==98
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "MASTER 76 = SPLIT 76 · HOUSE 68 = ROOT 68 · KERBEROS 93"
FORMULA = "24 cells 8/16 · 18/18 denied · 7/7 leaks caught"
PATHS = "CHAMBER 50 = ACCESS 50 · GOVERNOR 114 · 12/12 tests"

T = [
 dict(tongue="Greek", title="Διακυβέρνησις καὶ Πρόσβασις", subtitle="Τέσσαρες θησαυροὶ ἐκρίθησαν", body=["Τρεῖς δακτύλιοι κλειδῶν, ἄρνησις πρῶτον.","Ὁ ξένος θάλαμος κεχωρισμένος ἐστίν.","Ἡ ἀλυσὶς ἐλέγχου σφραγῖδα φέρει."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="Ἡ ἀλήθεια ὑπὲρ πάντα."),
 dict(tongue="Hebrew", title="ממשל וגישה", subtitle="ארבעה אוצרות נשפטו", body=["שלוש טבעות מפתחות, סירוב כברירת מחדל.","תא האורח מבודד ומוכח.","שרשרת הביקורת חתומה."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="האמת מעל הכול."),
 dict(tongue="Arabic", title="الحوكمة والوصول", subtitle="حُوكمت أربعة كنوز", body=["ثلاث حلقات مفاتيح، الرفض افتراضيًا.","غرفة الضيف معزولة ومُثبتة.","سلسلة التدقيق مختومة."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="الحقيقة فوق كل شيء."),
 dict(tongue="Latin", title="GVBERNATIO ET ADITVS", subtitle="QVATTVOR THESAVRI IVDICATI", body=["TRES ANVLI CLAVIVM, NEGATIO PRIMA.","CAMERA HOSPITIS SEPARATA PROBATVR.","CATENA RATIONIS SIGILLATA EST."], verdict="HOLDS · III FAILS PROOFED", footer="VERITAS SVPRA OMNIA."),
 dict(tongue="Japanese", title="統治とアクセス", subtitle="四つの宝を裁く", body=["三つの鍵輪、既定は拒否。","客室は隔離が証明された。","監査の鎖は封印された。"], verdict="HOLDS · 3 FAILS proofed+repaired", footer="真理はすべてに勝る。"),
 dict(tongue="Korean", title="거버넌스와 접근", subtitle="네 개의 보물을 심판하다", body=["세 개의 열쇠고리, 기본은 거부.","손님 방은 격리가 증명되었다.","감사 사슬은 봉인되었다."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="진리는 모든 것 위에 있다."),
 dict(tongue="English", title="Governance and Access", subtitle="Cluster A, four troves courted", body=["Three keyrings, deny-by-default, 18/18 denied.","Guest chamber isolated, 7/7 leaks caught.","Audit chain: truncation fails, checkpoint repairs."], verdict="12/12 TESTS · CHAMBER, NOT HANDSET", footer="Truth above all else."),
 dict(tongue="Spanish", title="Gobierno y Acceso", subtitle="Cuatro tesoros juzgados", body=["Tres llaveros, denegación por defecto.","La cámara del huésped está aislada.","La cadena de auditoría está sellada."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="La verdad sobre todo."),
 dict(tongue="French", title="Gouvernance et Accès", subtitle="Quatre trésors jugés", body=["Trois anneaux de clés, refus par défaut.","La chambre d'hôte est isolée, prouvée.","La chaîne d'audit est scellée."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="La vérité au-dessus de tout."),
 dict(tongue="German", title="Governance und Zugang", subtitle="Vier Schätze gerichtet", body=["Drei Schlüsselringe, Ablehnung als Standard.","Die Gastkammer ist isoliert, bewiesen.","Die Prüfungskette ist versiegelt."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="Wahrheit über allem."),
 dict(tongue="Russian", title="Управление и доступ", subtitle="Четыре сокровища судимы", body=["Три кольца ключей, отказ по умолчанию.","Гостевая камера изолирована, доказано.","Цепь аудита запечатана."], verdict="HOLDS · 3 FAILS proofed+repaired", footer="Истина превыше всего."),
 dict(tongue="Mandarin", title="治理与访问", subtitle="四宝受审", body=["三环钥匙，默认拒绝。","客房隔离已被证明。","审计链已封印。"], verdict="HOLDS · 3 FAILS proofed+repaired", footer="真理高于一切。"),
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
    E.draw_block(d,W-215,86,["DEEP DIVE A","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: six governance nodes 1-6 distinct, GOVERNOR anchor, three keyring arcs."""
    cx, cy, R = W//2, 820, 300
    for i in range(3):
        d.arc([cx-R-60+i*36,cy-R-60+i*36,cx+R+60-i*36,cy+R+60-i*36],200,340,fill=[E.PURPLE,E.GOLD_BRIGHT,E.GREEN][i],width=7)
    d.arc([cx-R-110,cy-R+40,cx+R+110,cy+R+150],15,165,fill=E.PURPLE,width=6)
    labels=[]
    for i in range(6):
        a=-math.pi/2+i*2*math.pi/6; x=int(cx+R*math.cos(a)); y=int(cy+R*math.sin(a))
        d.ellipse([x-42,y-42,x+42,y+42],fill=(30,24,40),outline=E.GOLD_BRIGHT,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,30,E.GOLD_BRIGHT); labels.append(i+1)
    d.ellipse([cx-78,cy-78,cx+78,cy+78],fill=(210,170,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-18,"114",E.SERIF_BOLD,44,(20,16,10))
    E.draw_center(d,cx,cy+34,"GOVERNOR",E.SERIF_BOLD,22,(20,16,10))
    assert labels==list(range(1,7)) and len(set(labels))==6
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,34,E.CREAM)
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
    E.draw_center(sd,sheet.width//2,78,"TREASURE DEEP DIVE A — GOVERNANCE",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates","twelve"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"TREASURE DEEP DIVE A — GOVERNANCE",
      "verdict_line":"Cluster A four findings, 12/12 tests",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"six governance nodes 1-6 distinct + GOVERNOR 114 anchor, three keyring arcs",
      "tabvla":{"MASTER":76,"SPLIT":76,"HOUSE":68,"ROOT":68,"CHAMBER":50,"ACCESS":50,"GOVERNOR":114,"KERBEROS":93,"CAPABILITY":98,"TRUST":98,"KEYRING":89,"VESTIGATOR":136,"TABVLA":58,"JANVS":66,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,7))
        name=f"PLATE-GOVERNANCE-A-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/twelve/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-GOVERNANCE-A-TWELVE-TONGUES-CONTACT-SHEET.png"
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
