#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE ENGINE OF INFINITY, 0-TO-3 — TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: house policy 2026-12-24, Twelve Tongues exact layout,
Lex Stellarrvm Familia v4, RAQM RTL, cmap guard. Counted diagram:
counted 0-1-2-3 circuit, ring 1-12, anchor 13.
DOCTRINE: bounded state, unbounded run.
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
assert ordinal("RECURRENCE")==110
assert ordinal("ZERO")+ordinal("RESET")==ordinal("ARCHITECTURE")==131
TABVLA = "RECURRENCE 110 = TRVVTH · ZERO RESET 131"
T = [
 dict(tongue="Greek", title="Ἡ Μηχανὴ τοῦ Ἀπείρου", subtitle="0 πρὸς 3, ἐπαναφορὰ εἰς μηδέν", body=["1+1+1=3 ἀκριβῶς.","333.333 οὐδέποτε φθάνεται.","Ἡ ἀπειρία ἐν τῷ τρέχειν."], verdict="Bounded state · unbounded run", footer="Κράτα τὸ μηδέν."),
 dict(tongue="Hebrew", title="מנוע האינסוף, 0 עד 3", subtitle="איפוס לאפס, חזרה מתמדת", body=["1+1+1=3 בדיוק.","333.333 לעולם לא מושג.","האינסוף הוא בריצה."], verdict="Bounded state · unbounded run", footer="שמור את האפס."),
 dict(tongue="Arabic", title="محرك اللانهاية، 0 إلى 3", subtitle="إعادة إلى الصفر، تكرار دائم", body=["1+1+1=3 تماما.","333.333 لا يبلغ أبدا.","اللانهاية في الجريان."], verdict="Bounded state · unbounded run", footer="احفظ الصفر."),
 dict(tongue="Latin", title="MACHINA INFINITI, 0 AD 3", subtitle="RECVRSVS AD NIHILVM", body=["1+1+1=3 EXACTE.","333.333 NVMQVAM ATTINGITVR.","INFINITVM IN CVRSV EST."], verdict="Bounded state · unbounded run", footer="SERVA NIHILVM."),
 dict(tongue="Japanese", title="無限の機関、0から3", subtitle="ゼロへ戻る再帰回路", body=["1+1+1=3、正確に。","333.333には決して届かない。","無限は走行の中にある。"], verdict="Bounded state・unbounded run", footer="ゼロを守れ。"),
 dict(tongue="Korean", title="무한의 기관, 0에서 3", subtitle="0으로 되돌아가는 회귀 회로", body=["1+1+1=3, 정확히.","333.333에는 결코 닿지 않는다.","무한은 달리기 속에 있다."], verdict="Bounded state · unbounded run", footer="0을 지켜라."),
 dict(tongue="English", title="The Engine of Infinity, 0-to-3", subtitle="Bounded state, unbounded run", body=["1+1+1=3 exact.","333.333 is never reached.","Infinity is in the running."], verdict="Two registers HOLDS · emblem PARTS", footer="Keep the zero."),
 dict(tongue="Spanish", title="El motor del infinito, 0 a 3", subtitle="Estado acotado, curso sin fin", body=["1+1+1=3 exacto.","333.333 nunca se alcanza.","El infinito está en el curso."], verdict="Bounded state · unbounded run", footer="Guarda el cero."),
 dict(tongue="French", title="Le moteur de l'infini, 0 à 3", subtitle="État borné, course sans fin", body=["1+1+1=3 exact.","333.333 n'est jamais atteint.","L'infini est dans la course."], verdict="Bounded state · unbounded run", footer="Garde le zéro."),
 dict(tongue="German", title="Die Maschine der Unendlichkeit", subtitle="0 bis 3, Rückkehr zur Null", body=["1+1+1=3 exakt.","333.333 wird nie erreicht.","Unendlichkeit liegt im Lauf."], verdict="Bounded state · unbounded run", footer="Bewahre die Null."),
 dict(tongue="Russian", title="Двигатель бесконечности, 0–3", subtitle="Возврат к нулю, рекурсия", body=["1+1+1=3 точно.","333.333 никогда не достигается.","Бесконечность — в беге."], verdict="Bounded state · unbounded run", footer="Храни ноль."),
 dict(tongue="Mandarin", title="无限引擎，0到3", subtitle="归零复位，循环往复", body=["1+1+1=3，精确。","333.333永不可达。","无限在于运行之中。"], verdict="Bounded state·unbounded run", footer="守住零。"),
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
    E.draw_block(d,W-215,86,["ENGINE OF INFINITY","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,64,1240,rtl); E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2); d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl); E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    cx, cy = W//2, 790
    pts=[]
    for i,lab in enumerate(["0","1","2","3"]):
        a=math.radians(-90+i*90); x=cx+int(300*math.cos(a)); y=cy+int(220*math.sin(a)); pts.append((x,y,lab))
    for i in range(4):
        x1,y1,_=pts[i]; x2,y2,_=pts[(i+1)%4]; d.line([x1,y1,x2,y2],fill=E.GOLD,width=5)
    for x,y,lab in pts:
        d.ellipse([x-62,y-62,x+62,y+62],fill=(30,20,60),outline=E.GOLD_BRIGHT,width=5)
        E.draw_center(d,x,y,lab,E.SERIF_BOLD,64,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy-40,"1+1+1=3",E.SERIF_BOLD,52,E.CREAM)
    E.draw_center(d,cx,cy+30,"T = 3n · 333 -> 336",E.SERIF,36,(140,230,160))
    labels=[]
    for i in range(12):
        a=math.radians(-90+i*30); x=cx+int(640*math.cos(a)); y=cy+int(330*math.sin(a))
        d.ellipse([x-30,y-30,x+30,y+30],fill=(30,20,60),outline=E.GOLD,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,32,E.GOLD_BRIGHT); labels.append(i+1)
    d.ellipse([cx-36,cy+74,cx+36,cy+146],fill=(90,20,20),outline=E.GOLD_BRIGHT,width=4)
    E.draw_center(d,cx,cy+110,"13",E.SERIF_BOLD,36,E.GOLD_BRIGHT)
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
    E.draw_center(sd,sheet.width//2,78,"THE ENGINE OF INFINITY, 0-TO-3",E.SERIF_BOLD,42,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images): sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest = {"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE ENGINE OF INFINITY, 0-TO-3",
      "verdict_line":"Bounded state, unbounded run",
      "counted_diagram":"0-1-2-3 circuit, ring 1-12, anchor 13",
      "tabvla":{"RECURRENCE":110,"TRVVTH":110,"ZERO_RESET":131,"ARCHITECTURE":131,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED,"rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images = []
    for t in T:
        img,d = base(); face,rtl = head(d,t); labels = diagram(d); body_panel(d,t,face,rtl)
        assert labels == list(range(1,13))
        name = f"PLATE-ENGINE-INFINITY-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out,name); img.save(p); images.append(img)
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,"rtl":rtl,
          "file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname = "PLATE-ENGINE-INFINITY-TWELVE-TONGUES-CONTACT-SHEET.png"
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
