#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
YANG CHENGFU OPENS THE FORM — TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: house policy 2026-12-24, Twelve Tongues exact layout,
Lex Stellarrvm Familia v4, RAQM RTL, cmap guard. Counted diagram:
taiji disc drawn by code, ring 1-12, anchor 13.
DOCTRINE: opening-with-method preserves; dilution seated, not refuted.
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
def ordinal(w): return sum(ord(c)-64 for c in w.replace(" ",""))
assert ordinal("YANG")==ordinal("FORCE")==47
assert ordinal("PUBLIC")==ordinal("KNOW")==63
assert ordinal("SINGLE")==ordinal("LEGENDS")==ordinal("JANVS")==66
TABVLA = "YANG 47 = FORCE 47 · PUBLIC 63 = KNOW"
T = [
 dict(tongue="Greek", title="Γιανγκ Τσενγκφού ανοίγει τη μορφή", subtitle="Πρόθεση, όχι δύναμη", body=["Η μεγάλη μορφή τυποποιήθηκε.","Δίδαξε δημόσια στο Πεκίνο.","Το άνοιγμα με μέθοδο διατηρεί."], verdict="Opening with method preserves", footer="Κράτα την ισορροπία."),
 dict(tongue="Hebrew", title="יאנג צנגפו פותח את הצורה", subtitle="כוונה, לא כוח", body=["המסגרת הגדולה תקננה.","לימד בפומבי בבייגינג.","פתיחה עם שיטה שומרת."], verdict="Opening with method preserves", footer="שמור את האיזון."),
 dict(tongue="Arabic", title="يانغ تشنغفو يفتح الشكل", subtitle="النية لا القوة", body=["وحد الإطار الكبير.","علم علنا في بكين.","الفتح بمنهج يحفظ."], verdict="Opening with method preserves", footer="احفظ التوازن."),
 dict(tongue="Latin", title="YANG CHENGFV APERIT FORMAM", subtitle="INTENTIO NON VIS", body=["FORMA MAGNA CONSTITVTA EST.","PVBLICE PEKINI DOCVIT.","APERTIO CVM METHODO SERVAT."], verdict="Opening with method preserves", footer="SERVA AEQVILIBRIVM."),
 dict(tongue="Japanese", title="楊澄甫、型を開く", subtitle="意を用い、力を用いず", body=["大架を標準化した。","北京で公に教えた。","方法ある公開は保つ。"], verdict="Opening with method preserves", footer="均衡を守れ。"),
 dict(tongue="Korean", title="양징푸, 형을 열다", subtitle="의도를 쓰고 힘을 쓰지 마라", body=["대가를 표준화했다.","베이징에서 공개로 가르쳤다.","방법 있는 개방은 보존한다."], verdict="Opening with method preserves", footer="균형을 지켜라."),
 dict(tongue="English", title="Yang Chengfu Opens the Form", subtitle="Intention, not force", body=["Large frame standardized.","Taught publicly in Beijing.","Opening with method preserves."], verdict="HOLDS 6 · PARTED 5 · NOT-SEATED 3", footer="Keep the balance."),
 dict(tongue="Spanish", title="Yang Chengfu abre la forma", subtitle="Intención, no fuerza", body=["Marco grande estandarizado.","Enseñó en público en Pekín.","Abrir con método preserva."], verdict="Opening with method preserves", footer="Guarda el equilibrio."),
 dict(tongue="French", title="Yang Chengfu ouvre la forme", subtitle="Intention, non force", body=["Grand cadre standardisé.","Enseigna en public à Pékin.","Ouvrir avec méthode préserve."], verdict="Opening with method preserves", footer="Garde l'équilibre."),
 dict(tongue="German", title="Yang Chengfu öffnet die Form", subtitle="Absicht, nicht Kraft", body=["Großer Rahmen standardisiert.","Lehrte öffentlich in Peking.","Öffnen mit Methode bewahrt."], verdict="Opening with method preserves", footer="Bewahre das Gleichgewicht."),
 dict(tongue="Russian", title="Ян Чэнфу открывает форму", subtitle="Намерение, а не сила", body=["Большая рамка стандартизирована.","Учил публично в Пекине.","Открытие с методом сохраняет."], verdict="Opening with method preserves", footer="Храни равновесие."),
 dict(tongue="Mandarin", title="楊澄甫打開拳架", subtitle="用意不用力", body=["大架標準化。","在北京公開教學。","有方法地開放即保存。"], verdict="Opening with method preserves", footer="守住平衡。"),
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
    E.draw_block(d,W-215,86,["YANG CHENGFU","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,64,980,rtl); E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2); d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl); E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED",E.SERIF,24,(170,160,140))
    return face,rtl

def diagram(d):
    # MECHANISM: taiji disc by code — two half-discs, two counter-dots,
    # ring medallions counted 1-12 clockwise from top, anchor 13 below.
    cx, cy, r = W//2, 790, 210
    d.pieslice([cx-r,cy-r,cx+r,cy+r], start=90, end=270, fill=(238,230,210))
    d.pieslice([cx-r,cy-r,cx+r,cy+r], start=270, end=90, fill=(30,20,60))
    d.ellipse([cx-r//2,cy-r,cx+r//2,cy], fill=(238,230,210))
    d.ellipse([cx-r//2,cy,cx+r//2,cy+r], fill=(30,20,60))
    d.ellipse([cx-34,cy-r//2-34,cx+34,cy-r//2+34], fill=(30,20,60), outline=E.GOLD, width=3)
    d.ellipse([cx-34,cy+r//2-34,cx+34,cy+r//2+34], fill=(238,230,210), outline=E.GOLD, width=3)
    d.ellipse([cx-r,cy-r,cx+r,cy+r], outline=E.GOLD_BRIGHT, width=5)
    E.draw_center(d,cx-r-150,cy,"1883",E.SERIF_BOLD,40,E.CREAM)
    E.draw_center(d,cx+r+150,cy,"1936",E.SERIF_BOLD,40,E.CREAM)
    E.draw_center(d,cx,cy-r-56,"SINGLE WHIP",E.SERIF_BOLD,36,E.GOLD_BRIGHT)
    labels=[]
    for i in range(12):
        a=math.radians(-90+i*30); x=cx+int(640*math.cos(a)); y=cy+int(330*math.sin(a))
        d.ellipse([x-30,y-30,x+30,y+30],fill=(30,20,60),outline=E.GOLD,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,32,E.GOLD_BRIGHT); labels.append(i+1)
    d.ellipse([cx-34,cy+226,cx+34,cy+294],fill=(90,20,20),outline=E.GOLD_BRIGHT,width=4)
    E.draw_center(d,cx,cy+260,"13",E.SERIF_BOLD,36,E.GOLD_BRIGHT)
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
    E.draw_center(sd,sheet.width//2,78,"YANG CHENGFU OPENS THE FORM",E.SERIF_BOLD,42,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images): sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest = {"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"YANG CHENGFU OPENS THE FORM",
      "verdict_line":"Opening with method preserves; dilution seated, not refuted",
      "court":"HOLDS 6 · PARTED 5 · FAILS 0 · NOT-SEATED 3 (14 seats)",
      "counted_diagram":"taiji disc, ring 1-12, anchor 13",
      "tabvla":{"YANG":47,"FORCE":47,"PUBLIC":63,"KNOW":63,"SINGLE":66,"LEGENDS":66,"JANVS":66,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED,"rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images = []
    for t in T:
        img,d = base(); face,rtl = head(d,t); labels = diagram(d); body_panel(d,t,face,rtl)
        assert labels == list(range(1,13))
        name = f"PLATE-YANG-CHENGFU-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out,name); img.save(p); images.append(img)
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,"rtl":rtl,
          "file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname = "PLATE-YANG-CHENGFU-TWELVE-TONGUES-CONTACT-SHEET.png"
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
