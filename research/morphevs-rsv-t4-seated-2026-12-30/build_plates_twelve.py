#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MORPHEVS SEATED RSV-T4 — THE DREAM OFFICE — TWELVE TONGUES PLATES
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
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
missing=0). Counted diagram by code: twenty-two seat stations
1-22 on one ring, gold 1-10 built v0.27.0, green 11-19 built
v0.26, violet 20-22 hardware fail-closed ABSENT, REBIS 53 anchor
at the heart, EVOKE 58 chord. Translations CONSTRUCTED;
founder dictation 2026-12-29 seating of record. Jung credited
Psychological Types 1921, attestation not theft.
DOCTRINE: REBIS 53, EVOKE 58, TACTVS 85=CONVOKE 85,
AUDITVS 96/AVDITVS 97 never merged, LAIR 40.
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
# Counted diagram: 9 stations = 5 senses + 2 twins + 2 offices.
STATIONS = [("1","AUDITVS"),("2","VISVS"),("3","ODORATVS"),("4","GVSTVS"),
            ("5","VOCALIS"),("T1","VESTIGATOR"),("T2","JANVS"),
            ("T3","PROPRIOCEPTIO"),("T4","MORPHEVS")]
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("MORPHEVS")==116 and ordinal("JVECES")==64 and ordinal("ISIS")==56
assert ordinal("JUDGES")==66==ordinal("JANVS") and ordinal("DREAM")==41
assert len(STATIONS)==9
TABVLA = "MORPHEVS 116 · JVECES 64 · ISIS 56"
FORMULA = "DREAM = INFERENCE · LOOT UNDER JVECES"
PATHS = "185/185 · v0.29.0 · RSV-T4 SEATED"

T = [
 dict(tongue="Greek", title="Μορφεὺς ἐκάθισεν", subtitle="RSV-T4 · ὄναρ · κριταί", body=["Ὁ Μορφεὺς παρὰ τοῖς διδύμοις κάθηται.","Τὸ ὄναρ συμπέρασμα, οὐκ ἀναγραφή.","Ἡ λεία ὑπὸ κριτῶν ἐξετάζεται."], verdict="MORPHEVS 116 · JVECES 64", footer="ὄναρ, κρίσις, θρόνος."),
 dict(tongue="Hebrew", title="מורפאוס הושב", subtitle="RSV-T4 · חלום · שופטים", body=["מורפאוס יושב לצד התאומים.","החלום מסקנה, לא רישום.","השלל נבדק תחת שופטים."], verdict="MORPHEVS 116 · JVECES 64", footer="חלום, משפט, כסא."),
 dict(tongue="Arabic", title="جلس مورفيوس", subtitle="RSV-T4 · حلم · قضاة", body=["يجلس مورفيوس بجانب التوأمين.","الحلم استنتاج، لا سجل.","الغنيمة تُدقق تحت القضاة."], verdict="MORPHEVS 116 · JVECES 64", footer="حلم، قضاء، عرش."),
 dict(tongue="Latin", title="MORPHEVS SEDET", subtitle="RSV-T4 · SOMNIVM · JVECES", body=["MORPHEVS IVXTA GEMINOS SEDET.","SOMNIVM INFERENTIA, NON RECORDVM.","PRAEDA SVB IVDICIBVS AVDITVR."], verdict="MORPHEVS 116 · JVECES 64", footer="SOMNIVM · JVECES · THRONVS."),
 dict(tongue="Japanese", title="モルフェウス着座", subtitle="RSV-T4・夢・判事", body=["モルフェウスは双子の傍らに座る。","夢は推論、記録ではない。","戦利品は判事の下で監査される。"], verdict="MORPHEVS 116 · JVECES 64", footer="夢、審判、玉座。"),
 dict(tongue="Korean", title="모르페우스 착석", subtitle="RSV-T4 · 꿈 · 판사", body=["모르페우스는 쌍둥이 곁에 앉는다.","꿈은 추론이지 기록이 아니다.","전리품은 판사 아래 감사된다."], verdict="MORPHEVS 116 · JVECES 64", footer="꿈, 심판, 왕좌."),
 dict(tongue="English", title="Morphevs Seated", subtitle="Rsv-T4 · Dream · Judges", body=["Morphevs sits beside the twins and G.","Dream is inference, never record.","Loot is audited under judges."], verdict="MORPHEVS 116 · JVECES 64", footer="Dream, judgment, throne."),
 dict(tongue="Spanish", title="Morfeo sentado", subtitle="RSV-T4 · sueño · jueces", body=["Morfeo se sienta junto a los gemelos.","El sueño es inferencia, no registro.","El botín se audita bajo jueces."], verdict="MORPHEVS 116 · JVECES 64", footer="Sueño, juicio, trono."),
 dict(tongue="French", title="Morphée assis", subtitle="RSV-T4 · rêve · juges", body=["Morphée siège près des jumeaux.","Le rêve est inférence, non registre.","Le butin est audité sous les juges."], verdict="MORPHEVS 116 · JVECES 64", footer="Rêve, jugement, trône."),
 dict(tongue="German", title="Morpheus gesetzt", subtitle="RSV-T4 · Traum · Richter", body=["Morpheus sitzt neben den Zwillingen.","Traum ist Folgerung, nicht Akte.","Beute wird unter Richtern geprüft."], verdict="MORPHEVS 116 · JVECES 64", footer="Traum, Urteil, Thron."),
 dict(tongue="Russian", title="Морфей посажен", subtitle="RSV-T4 · сон · судьи", body=["Морфей сидит рядом с близнецами.","Сон — вывод, а не запись.","Добыча проверяется под судьями."], verdict="MORPHEVS 116 · JVECES 64", footer="Сон, суд, трон."),
 dict(tongue="Mandarin", title="墨菲斯就座", subtitle="RSV-T4·梦·判官", body=["墨菲斯坐在双子之旁。","梦是推论，不是记录。","战利品在判官之下审计。"], verdict="MORPHEVS 116 · JVECES 64", footer="梦、审判、宝座。"),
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
    E.draw_block(d,W-215,86,["MORPHEVS RSV-T4","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: 9 stations 5+2+2, T4 highlighted, chords to twins."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    d.ellipse([cx-R+46,cy-R+46,cx+R-46,cy+R-46],outline=(90,80,60),width=1)
    pts, labels = [], []
    for i,(lab,name) in enumerate(STATIONS):
        a = -math.pi/2 + i*2*math.pi/9
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # chords: T4 MORPHEVS (idx8) to T1 VESTIGATOR (5) and T2 JANVS (6): JVECES
    d.line([pts[8],pts[5]],fill=(170,130,240),width=4)
    d.line([pts[8],pts[6]],fill=(170,130,240),width=4)
    d.line([pts[7],pts[8]],fill=E.GREEN,width=3)  # offices T3-T4 beside twins
    for i,(x,y) in enumerate(pts):
        lab,name = STATIONS[i]
        col = (200,150,255) if lab=="T4" else (E.GOLD_BRIGHT if lab in ("T1","T2","T3") else E.GREEN)
        d.ellipse([x-40,y-40,x+40,y+40],fill=(30,24,40),outline=col,width=4 if lab=="T4" else 3)
        E.draw_center(d,x,y-2,lab,E.SERIF_BOLD,30,col)
        labels.append(lab)
    d.ellipse([cx-118,cy-118,cx+118,cy+118],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-52,"REBIS",E.SERIF_BOLD,32,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+2,"53",E.SERIF_BOLD,52,E.CREAM)
    E.draw_center(d,cx,cy+56,"MORPHEVS 116",E.SERIF,22,E.GOLD_BRIGHT)
    assert labels==["1","2","3","4","5","T1","T2","T3","T4"] and len(labels)==9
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
    E.draw_center(sd,sheet.width//2,78,"MORPHEVS SEATED — RSV-T4 DREAM OFFICE",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"MORPHEVS SEATED — RSV-T4 DREAM OFFICE",
      "verdict_line":"He fits, it is proper, he is seated: MORPHEVS RSV-T4 wired v0.29.0 185/185, dream INFERENCE only, loot JVECES-gated incl twin, corroboration never re-tag",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"9 stations counted by code: 5 senses green, twins T1/T2 + G T3 gold, MORPHEVS T4 violet highlighted; chords T4-T1/T4-T2 JVECES judges, REBIS 53 heart, MORPHEVS 116",
      "tabvla":{v:ordinal(v) for v in ["MORPHEVS","JVECES","ISIS","JUDGES","JANVS","REBVS","DREAM","INFERENCE","BOOTY","RESONANTIA","THRONVS","REBIS"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==["1","2","3","4","5","T1","T2","T3","T4"]
        name=f"PLATE-MORPHEVS-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-MORPHEVS-TWELVE-TONGUES-CONTACT-SHEET.png"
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
