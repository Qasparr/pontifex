#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TABVLA MAGVS — GREAT WORK INTAKE, TWELVE TONGUES PLATES
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: Twelve Tongues plates, Lex v4 engine, counted 8 stations,
TABVLA 58 heart. Source NOT-SEATED printed on every plate; no Great
Work content invented. Translations CONSTRUCTED tier.
DOCTRINE: TABVLA 58 = ADVOKE 58 = EVOKE 58; MAGVS 62 = DEVOKE 62;
CONVOKE 85 = VISUALA 85 seals only a witnessed assembly.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from intake_register import STATIONS, ordinal  # wired: one station list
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
SEAT_N = list(range(1,9)); assert len(SEAT_N)==8 and len(STATIONS)==8
COMPANIES = [(1,1,"NOTSEATED"),(2,3,"CROSSING"),(4,8,"BUILT")]
assert ordinal("TABVLA")==58 and ordinal("MAGVS")==62 and ordinal("REBIS")==53
assert ordinal("JANVS")==66 and ordinal("CONVOKE")==85
TABVLA = "TABVLA 58 · MAGVS 62 · CONVOKE 85"
FORMULA = "SOURCE NOT-SEATED · NO INVENTED WORK"
PATHS = "CONNECT OR ATTACH · THEN EXTRACT"

T = [
 dict(tongue="Greek", title="Πίναξ τοῦ Μεγάλου Ἔργου", subtitle="TABVLA · MAGVS · INTAKE", body=["Ἡ πηγὴ οὐκ ἐκάθισται.","Οἱ πίνακες μάρτυρα μένουσιν.","Οὐδὲν ἔργον ἐπλάσθη."], verdict="TABVLA 58 = ADVOKE 58", footer="πηγή, μάρτυς, πίναξ."),
 dict(tongue="Hebrew", title="טבלת העבודה הגדולה", subtitle="TABVLA · MAGVS · INTAKE", body=["המקור לא הושב.","הטבלאות ממתינות לעד.","שום עבודה לא הומצאה."], verdict="MAGVS 62 = DEVOKE 62", footer="מקור, עד, טבלה."),
 dict(tongue="Arabic", title="جدول العمل العظيم", subtitle="TABVLA · MAGVS · INTAKE", body=["المصدر غير مثبت.","الجداول تنتظر شاهدا.","لا عمل مخترع."], verdict="CONVOKE 85 = VISUALA 85", footer="مصدر، شاهد، جدول."),
 dict(tongue="Latin", title="TABVLA MAGNI OPERIS", subtitle="TABVLA · MAGVS · INTAKE", body=["FONS NON SEDET.","TABVLAE TESTEM EXSPECTANT.","NVLLVM OPVS FICTVM."], verdict="TABVLA 58 · MAGVS 62", footer="FONS · TESTIS · TABVLA."),
 dict(tongue="Japanese", title="大いなる業の表", subtitle="TABVLA・MAGVS・INTAKE", body=["源は未だ座していない。","表は証人を待つ。","作られた業はない。"], verdict="TABVLA 58 = EVOKE 58", footer="源、証人、表。"),
 dict(tongue="Korean", title="위대한 작업의 표", subtitle="TABVLA · MAGVS · INTAKE", body=["원본은 아직 앉지 않았다.","표는 증인을 기다린다.","지어낸 작업은 없다."], verdict="MAGVS 62 = DEVOKE 62", footer="원본, 증인, 표."),
 dict(tongue="English", title="Tabvla of the Great Work", subtitle="Intake · Source Not-Seated", body=["The source is not seated.","The tables await a witness.","No work has been invented."], verdict="TABVLA 58 = ADVOKE 58", footer="Source, witness, table."),
 dict(tongue="Spanish", title="Tabla de la Gran Obra", subtitle="TABVLA · MAGVS · INTAKE", body=["La fuente no está sentada.","Las tablas esperan testigo.","Ninguna obra inventada."], verdict="TABVLA 58 · MAGVS 62", footer="fuente, testigo, tabla."),
 dict(tongue="French", title="Table du Grand Œuvre", subtitle="TABVLA · MAGVS · INTAKE", body=["La source n'est pas assise.","Les tables attendent témoin.","Aucune œuvre inventée."], verdict="CONVOKE 85 = VISUALA 85", footer="source, témoin, table."),
 dict(tongue="German", title="Tafel des Großen Werks", subtitle="TABVLA · MAGVS · INTAKE", body=["Die Quelle sitzt noch nicht.","Die Tafeln warten auf Zeugen.","Kein Werk ist erfunden."], verdict="TABVLA 58 = EVOKE 58", footer="Quelle, Zeuge, Tafel."),
 dict(tongue="Russian", title="Таблица Великого Дела", subtitle="TABVLA · MAGVS · INTAKE", body=["Источник не посажен.","Таблицы ждут свидетеля.","Никакое дело не выдумано."], verdict="MAGVS 62 = DEVOKE 62", footer="источник, свидетель, таблица."),
 dict(tongue="Mandarin", title="伟大工程之表", subtitle="TABVLA·MAGVS·INTAKE", body=["源头尚未就座。","表格等待见证。","无一工程被虚构。"], verdict="TABVLA 58 = ADVOKE 58", footer="源头、见证、表格。"),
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
    E.draw_block(d,W-215,86,["TABVLA MAGVS","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
    ts = E.fit_size(d,t["title"],face,68,960,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,E.GOLD_BRIGHT,rtl)
    d.line([300,258,620,258],fill=E.GOLD,width=2)
    d.line([980,258,1300,258],fill=E.GOLD,width=2)
    E.star(d,286,258,10,E.GOLD,points=4); E.star(d,1314,258,10,E.GOLD,points=4)
    ss = E.fit_size(d,t["subtitle"],face,36,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,E.CREAM,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,E.GOLD,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED · SOURCE NOT-SEATED",E.SERIF,24,(255,170,150))
    return face,rtl

def diagram(d):
    """Counted 8 stations: 1 NOT-SEATED, 2-3 crossing, 4-8 built."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=E.GOLD,width=3)
    d.ellipse([cx-R+46,cy-R+46,cx+R-46,cy+R-46],outline=(90,80,60),width=1)
    cols = {"NOTSEATED":(255,120,120),"CROSSING":E.GOLD_BRIGHT,"BUILT":E.GREEN}
    def company(n):
        for lo,hi,name in COMPANIES:
            if lo <= n <= hi: return name
        raise AssertionError(n)
    pts=[]
    for i in range(8):
        a=-math.pi/2+i*2*math.pi/8
        pts.append((int(cx+R*math.cos(a)),int(cy+R*math.sin(a))))
    d.line([pts[1],pts[2]],fill=E.GOLD_BRIGHT,width=4)  # crossing roads
    for i in range(3,7): d.line([pts[i],pts[i+1]],fill=E.GREEN,width=3)
    labels=[]
    for i,(x,y) in enumerate(pts):
        n=i+1; col=cols[company(n)]
        d.ellipse([x-36,y-36,x+36,y+36],fill=(30,24,40),outline=col,width=3)
        E.draw_center(d,x,y-2,str(n),E.SERIF_BOLD,30,col)
        labels.append(n)
    assert labels==list(range(1,9))
    assert [company(n) for n in labels].count("NOTSEATED")==1
    assert [company(n) for n in labels].count("CROSSING")==2
    assert [company(n) for n in labels].count("BUILT")==5
    d.ellipse([cx-118,cy-118,cx+118,cy+118],fill=(90,20,40),outline=E.GOLD_BRIGHT,width=5)
    E.draw_center(d,cx,cy-52,"TABVLA",E.SERIF_BOLD,32,E.GOLD_BRIGHT)
    E.draw_center(d,cx,cy+2,"58",E.SERIF_BOLD,52,E.CREAM)
    E.draw_center(d,cx,cy+56,"ADVOKE 58",E.SERIF,26,E.GOLD_BRIGHT)
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,36,(255,170,150))
    E.draw_center(d,cx,1298,PATHS,E.SERIF,29,E.GOLD_BRIGHT)
    return labels

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],E.GOLD)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,E.CREAM,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF,vs,E.GREEN,False)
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
    E.draw_center(sd,sheet.width//2,78,"TABVLA MAGVS — GREAT WORK INTAKE",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"SOURCE NOT-SEATED · IN ALL TWELVE TONGUES",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"TABVLA MAGVS GREAT WORK INTAKE","source_seat":"NOT-SEATED",
      "source_url":"https://www.meta.ai/share/c/Nt0vWesWWV",
      "verdict_line":"TABVLA 58=ADVOKE=EVOKE, MAGVS 62=DEVOKE, CONVOKE 85=VISUALA; source unseen, nothing invented",
      "formula":FORMULA,"paths":PATHS,"stations":STATIONS,
      "counted_diagram":"8 stations 1-8 counted by code, TABVLA 58 heart, 1 NOT-SEATED 2 crossing 5 built",
      "tabvla":{v:ordinal(v) for v in ["TABVLA","MAGVS","REBIS","JANVS","CONVOKE","ADVOKE","EVOKE","DEVOKE","VOCARE","INVOKE","REVOKE","VISUALA","VISVALA"]},
      "bank":"English ordinal","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,9))
        name=f"PLATE-TABVLA-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-TABVLA-TWELVE-TONGUES-CONTACT-SHEET.png"
    size=contact(images,os.path.join(out,cname))
    manifest["contact_sheet"]={"file":f"plates/{cname}","size":list(size),"grid":"3x4",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked,bad=E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing",bad[:10]); assert not bad
    manifest["cmap_guard"]={"chars_checked":checked,"missing":0}
    json.dump(manifest,open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),indent=2,ensure_ascii=False)
    json.dump(manifest["tabvla"],open(os.path.join(HERE,"weighings.json"),"w"),indent=2)
    print("sealed manifest written")

if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
