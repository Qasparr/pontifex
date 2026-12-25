#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SHORT SNORTER — TWELVE TONGUES PLATES
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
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
missing=0). Counted diagram by code: ring 1-12 + anchor 13, banknote
schematic inside with 7 counted signature scribbles, serial line
H43933725C, window line 1943-03-29..1943-11-02 (218 days, computed
in short_snorter.py, asserted here). No source photo copied.
DOCTRINE: a signed dollar was a membership ledger; the calendar
window fits Wilkins, the hand is NOT-SEATED. Translations tier
CONSTRUCTED, printed on plate.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os, random
from datetime import date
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
assert ordinal("SIGNATURE") == 114 == ordinal("HISTORY")
assert (date(1943,11,2)-date(1943,3,29)).days == 218
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "SIGNATURE 114 = HISTORY 114"
WINDOW = "1943-03-29 .. 1943-11-02 · 218"
SERIAL = "H43933725C · 1935A $1"

T = [
 dict(tongue="Greek", title="Τὸ ὑπογεγραμμένον δολλάριον",
  subtitle="Βιβλίον μελῶν ἐν χαρτονομίσματι",
  body=["Οἱ ἀεροπόροι ὑπέγραφον τὸ δολλάριον.",
        "Ὁ φέρων αὐτὸ μέλος ἦν τῆς ὁμάδος.",
        "Ἡ χεὶρ τοῦ Wilkins οὔπω ἐβεβαιώθη."],
  verdict="HOLDS τὸ ἔθος· ἡ ὑπογραφὴ NOT-SEATED",
  footer="Ἡ ὑπογραφὴ ἱστορία γίνεται."),
 dict(tongue="Hebrew", title="הדולר החתום",
  subtitle="ספר חברים על שטר כסף",
  body=["הטייסים חתמו על הדולר.",
        "הנושא אותו היה חבר בחבורה.",
        "ידו של Wilkins טרם אומתה."],
  verdict="HOLDS המנהג; החתימה NOT-SEATED",
  footer="החתימה נעשית היסטוריה."),
 dict(tongue="Arabic", title="الدولار الموقّع",
  subtitle="سجل عضوية على ورقة نقدية",
  body=["وقّع الطيارون على الدولار.",
        "حامله كان عضوًا في الجماعة.",
        "يد Wilkins لم تُثبت بعد."],
  verdict="HOLDS العادة؛ التوقيع NOT-SEATED",
  footer="التوقيع يصير تاريخًا."),
 dict(tongue="Latin", title="DOLLARIVM SVBSCRIPTVM",
  subtitle="LIBER SODALIVM IN CHARTA",
  body=["AVIATORES DOLLARIO SVBSCRIPSERVNT.",
        "QVI FEREBAT SODALIS ERAT.",
        "MANVS WILKINS NONDVM PROBATA EST."],
  verdict="HOLDS MOS; SVBSCRIPTIO NOT-SEATED",
  footer="SVBSCRIPTIO HISTORIA FIT."),
 dict(tongue="Japanese", title="署名されたドル札",
  subtitle="紙幣の上の会員名簿",
  body=["飛行士たちはドル札に署名した。",
        "持つ者は仲間の一員だった。",
        "Wilkinsの手はまだ証明されていない。"],
  verdict="HOLDS：習慣。署名はNOT-SEATED",
  footer="署名は歴史になる。"),
 dict(tongue="Korean", title="서명된 달러 지폐",
  subtitle="지폐 위의 회원 명부",
  body=["비행사들은 달러 지폐에 서명했다.",
        "지닌 자는 무리의 일원이었다.",
        "Wilkins의 손은 아직 증명되지 않았다."],
  verdict="HOLDS: 관습. 서명은 NOT-SEATED",
  footer="서명은 역사가 된다."),
 dict(tongue="English", title="The Short Snorter",
  subtitle="A membership ledger on a dollar bill",
  body=["Airmen signed the dollar and carried it.",
        "Produce it on challenge, or pay the drink.",
        "The Wilkins hand is not yet proven."],
  verdict="Custom HOLDS · Wilkins signature NOT-SEATED",
  footer="A signature becomes history."),
 dict(tongue="Spanish", title="El dólar firmado",
  subtitle="Un registro de miembros en un billete",
  body=["Los aviadores firmaban el dólar.",
        "Quien lo llevaba era del grupo.",
        "La mano de Wilkins aún no está probada."],
  verdict="HOLDS la costumbre · firma NOT-SEATED",
  footer="La firma se vuelve historia."),
 dict(tongue="French", title="Le dollar signé",
  subtitle="Un registre de membres sur un billet",
  body=["Les aviateurs signaient le dollar.",
        "Qui le portait était du groupe.",
        "La main de Wilkins n'est pas prouvée."],
  verdict="HOLDS la coutume · signature NOT-SEATED",
  footer="La signature devient histoire."),
 dict(tongue="German", title="Der signierte Dollar",
  subtitle="Ein Mitgliedsbuch auf einer Banknote",
  body=["Flieger unterschrieben den Dollar.",
        "Wer ihn trug, gehörte zur Gruppe.",
        "Wilkins' Hand ist noch nicht bewiesen."],
  verdict="HOLDS der Brauch · Unterschrift NOT-SEATED",
  footer="Die Unterschrift wird Geschichte."),
 dict(tongue="Russian", title="Подписанный доллар",
  subtitle="Книга членов на банкноте",
  body=["Лётчики подписывали доллар.",
        "Кто носил его, был своим.",
        "Рука Wilkins ещё не доказана."],
  verdict="HOLDS обычай · подпись NOT-SEATED",
  footer="Подпись становится историей."),
 dict(tongue="Mandarin", title="签名的美元钞",
  subtitle="钞票上的成员名册",
  body=["飞行员在美元钞上签名。",
        "携带者是团体的一员。",
        "Wilkins之手尚未证实。"],
  verdict="HOLDS：习俗。签名NOT-SEATED",
  footer="签名成为历史。"),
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
    E.draw_block(d,W-215,86,["SHORT SNORTER","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted ring 1-12 + anchor 13; banknote schematic, 7 scribbles."""
    cx,cy,R = W//2,880,360
    labels=[]
    for i in range(12):
        a=-math.pi/2+i*2*math.pi/12
        x,y=cx+R*math.cos(a),cy+R*math.sin(a)
        d.ellipse([x-38,y-38,x+38,y+38],fill=(28,24,40),outline=E.GOLD,width=3)
        E.draw_center(d,x,y,str(i+1),E.SERIF_BOLD,32,E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels==list(range(1,13))
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=(90,78,52),width=2)
    # banknote
    x0,y0,x1,y1 = cx-260,cy-170,cx+260,cy+90
    d.rectangle([x0,y0,x1,y1],fill=(210,205,180),outline=E.GOLD_BRIGHT,width=4)
    d.rectangle([x0+16,y0+16,x1-16,y1-16],outline=(90,110,90),width=2)
    d.ellipse([cx-62,cy-128,cx+62,cy+6],outline=(70,90,70),width=3)
    E.draw_center(d,cx,cy-84,"13",E.SERIF_BOLD,44,(60,80,60))
    E.draw_center(d,cx,cy-38,"ANCHOR",E.SERIF,18,(60,80,60))
    d.ellipse([x0+34,cy-96,x0+104,cy-26],outline=(50,80,160),width=4)
    E.draw_center(d,x1-92,cy-104,SERIAL.split(" ·")[0],E.SERIF_BOLD,24,(50,80,160))
    E.draw_center(d,cx,y0+34,"ONE DOLLAR · SILVER CERTIFICATE",E.SERIF,24,(60,80,60))
    rng=random.Random(93); scribbles=0
    spots=[(x0+40,cy-6),(x0+150,cy+34),(cx-40,cy+44),(cx+110,cy+30),
           (x1-230,cy-2),(x0+70,cy+58),(cx+170,cy+58)]
    for sx,sy in spots:
        pts=[(sx+k*9, sy+int(10*math.sin(k*1.7+rng.random()*2))) for k in range(16)]
        d.line(pts,fill=(40,40,90),width=3); scribbles+=1
    assert scribbles==7
    E.draw_center(d,cx,cy+150,SERIAL,E.SERIF_BOLD,34,E.CREAM)
    E.draw_center(d,cx,cy+198,WINDOW,E.SERIF,30,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+242,"7 SIGNATURE SEATS DRAWN · HANDS NOT-SEATED",E.SERIF,24,(170,160,140))
    # anchor 13 seated in note portrait circle above
    return labels+[13]

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],face,vs,E.GREEN,rtl)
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
    E.draw_center(sd,sheet.width//2,78,"THE SHORT SNORTER",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE SHORT SNORTER",
      "verdict_line":"Custom HOLDS; Wilkins signature NOT-SEATED; window 218 days",
      "window":WINDOW,"serial":SERIAL,
      "tabvla":{"SIGNATURE":114,"HISTORY":114,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,14))
        name=f"PLATE-SHORT-SNORTER-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-SHORT-SNORTER-TWELVE-TONGUES-CONTACT-SHEET.png"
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
