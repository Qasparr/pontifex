#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE POCKET CODE 27 — TWELVE TONGUES PLATES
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
missing=0). Counted diagram by code: 12 straight spokes labelled
1-12 arriving at height 0, exactly 1 curved parabola path at height
1/2, hollow anchor 13 at the centre (f undefined there), 1 delta
ring. No source image copied; visual recreated as counted diagram.
DOCTRINE: every straight road agrees at 0 and is still wrong; the
curved road stays at 1/2; no single limit exists. Agreement of roads
is not arrival. Translations tier CONSTRUCTED, printed on plate.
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
assert ordinal("CODE")==27 and ordinal("POCKET")==70 and ordinal("KEYBOARD")==81
assert len("QASPARR") == 7 and "QASPARR".count("R") == 2
TABVLA = "CODE 27 · POCKET 70 = RIDDLER · KEYBOARD 81 = TOWER"
FORMULA = "22 + 5 = 27 shapes · 10 + 22 = 32 paths"
PATHS = "ASCII 32 · selection 27 · excluded 5 · ? at 27"

T = [
 dict(tongue="Greek", title="Ὁ Κώδιξ τῆς Θήκης",
  subtitle="Εἴκοσι ἑπτὰ σημεῖα ἐν τῇ χειρί",
  body=["22 γράμματα καὶ 5 τελικὰ σχήματα.","Ἡ ὁδὸς τριάκοντα δύο ἐστίν.","Ὁ κώδιξ ὁ πίναξ αὐτοῦ ἐστιν."],
  verdict="σχήματα HOLDS · γράμματα FAILS",
  footer="Τὰ πέντε ἀπόντα ὀνομασθήτω."),
 dict(tongue="Hebrew", title="קוד הכיס",
  subtitle="עשרים ושבעה סימנים בכף היד",
  body=["22 אותיות ו־5 צורות סופיות.","העץ שלושים ושניים נתיבות.","הקוד הוא הטבלה שלו."],
  verdict="HOLDS shapes · FAILS letters",
  footer="חמשת החסרים ייקראו בשם."),
 dict(tongue="Arabic", title="شفرة الجيب",
  subtitle="سبعة وعشرون علامة في اليد",
  body=["22 حرفا و5 صور أخيرة.","الشجرة اثنان وثلاثون طريقا.","الشفرة هي جدولها."],
  verdict="HOLDS shapes · FAILS letters",
  footer="سم الخمسة الغائبة."),
 dict(tongue="Latin", title="CODEX SINVS",
  subtitle="VIGINTI SEPTEM SIGNA IN MANV",
  body=["XXII LITTERAE ET V FORMAE FINALES.","ARBOR XXXII SEMITAE EST.","CODEX TABVLA SVA EST."],
  verdict="FORMAE HOLDS · LITTERAE FAILS",
  footer="QVINQVE ABSENTIA NOMINENTVR."),
 dict(tongue="Japanese", title="ポケット・コード27",
  subtitle="手の中の27の記号",
  body=["22文字と5つの最終形。","樹は32の道。","コードはその表である。"],
  verdict="形HOLDS・文字FAILS",
  footer="欠けた5つに名を与えよ。"),
 dict(tongue="Korean", title="포켓 코드 27",
  subtitle="손안의 스물일곱 기호",
  body=["22자모와 5개의 종결형.","나무는 서른두 길이다.","코드는 그 표이다."],
  verdict="형태 HOLDS · 문자 FAILS",
  footer="빠진 다섯에 이름을 붙여라."),
 dict(tongue="English", title="The Pocket Code 27",
  subtitle="Twenty-seven signs in the hand",
  body=["22 letters and 5 final shapes.","The Tree is 32 paths, not 27.","A code is its table."],
  verdict="Shapes HOLDS · letters FAILS",
  footer="Name the five excluded."),
 dict(tongue="Spanish", title="El Código de Bolsillo",
  subtitle="Veintisiete signos en la mano",
  body=["22 letras y 5 formas finales.","El Árbol es 32 senderos.","Un código es su tabla."],
  verdict="Formas HOLDS · letras FAILS",
  footer="Nombra los cinco excluidos."),
 dict(tongue="French", title="Le Code de Poche",
  subtitle="Vingt-sept signes dans la main",
  body=["22 lettres et 5 formes finales.","L'Arbre compte 32 sentiers.","Un code est sa table."],
  verdict="Formes HOLDS · lettres FAILS",
  footer="Nommez les cinq exclus."),
 dict(tongue="German", title="Der Taschenkodex",
  subtitle="Siebenundzwanzig Zeichen in der Hand",
  body=["22 Buchstaben und 5 Endformen.","Der Baum hat 32 Pfade.","Ein Kodex ist seine Tafel."],
  verdict="Formen HOLDS · Buchstaben FAILS",
  footer="Nenne die fünf Ausgeschlossenen."),
 dict(tongue="Russian", title="Карманный код 27",
  subtitle="Двадцать семь знаков в руке",
  body=["22 буквы и 5 конечных форм.","Древо — 32 пути, не 27.","Код есть его таблица."],
  verdict="Формы HOLDS · буквы FAILS",
  footer="Назови пять исключённых."),
 dict(tongue="Mandarin", title="口袋密码27",
  subtitle="手中二十七个符号",
  body=["22个字母与5个末形。","生命之树是32条路径。","密码即其表。"],
  verdict="形HOLDS·字母FAILS",
  footer="说出被排除的五个。"),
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
    E.draw_block(d,W-215,86,["POCKET CODE","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"],E.SERIF,30,E.GOLD,leading=40)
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
    """Counted: 3 veil seats, 27 sign seats 3x9 (seat 27 = ?),
    ring labels 1-12, anchor 13 centre of ring band."""
    cx = W//2
    # 3 veil seats
    veils = ["AIN", "AIN SOPH", "AIN SOPH AUR"]
    for i, v in enumerate(veils):
        x = cx + (i-1)*330
        d.ellipse([x-150, 462, x+150, 542], outline=(170,160,220), width=3)
        E.draw_center(d, x, 502, v, E.SERIF_BOLD, 26, (200,190,255))
    assert len(veils) == 3
    # 27 seats, three rows of nine; only attested seats glyph'd:
    # 1 = +, 12 = @, 27 = ? ; rest numbered, unmapped marked
    glyphs = {1: "+", 12: "@", 27: "?"}
    labels = []
    for i in range(27):
        r, c = divmod(i, 9)
        x = cx + (c-4)*138
        y = 640 + r*150
        hot = (i+1) in glyphs
        d.rounded_rectangle([x-58, y-58, x+58, y+58], radius=18,
            fill=(52,38,20) if hot else (30,24,40),
            outline=E.GOLD_BRIGHT if hot else E.GOLD, width=4 if hot else 2)
        E.draw_center(d, x, y-16, glyphs.get(i+1, "·"), E.SERIF_BOLD, 44,
                      E.GOLD_BRIGHT if hot else (150,140,120))
        E.draw_center(d, x, y+32, str(i+1), E.SERIF, 26, E.CREAM)
        labels.append(i+1)
    assert labels == list(range(1, 28))
    # ring 1-12 + anchor 13 beneath
    ry = 1130
    for i in range(12):
        x = cx + (i-5.5)*96
        d.ellipse([x-34, ry-34, x+34, ry+34], fill=(30,24,40),
                  outline=E.GOLD_BRIGHT, width=3)
        E.draw_center(d, x, ry, str(i+1), E.SERIF_BOLD, 28, E.GOLD_BRIGHT)
    d.ellipse([cx-36, ry+46, cx+36, ry+118], fill=E.OBSIDIAN,
              outline=E.GOLD_BRIGHT, width=5)
    E.draw_center(d, cx, ry+82, "13", E.SERIF_BOLD, 34, E.GOLD_BRIGHT)
    E.draw_center(d, cx, 1262, FORMULA, E.SERIF_BOLD, 38, E.CREAM)
    E.draw_center(d, cx, 1308, PATHS, E.SERIF, 30, E.GOLD_BRIGHT)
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
    E.draw_center(sd,sheet.width//2,78,"THE POCKET CODE 27",E.SERIF_BOLD,44,E.GOLD_BRIGHT)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",E.SERIF,34,E.GOLD)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=os.path.join(HERE,"plates"); os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"THE POCKET CODE 27",
      "verdict_line":"27 shapes hold, 27 letters fail; a code is its table",
      "formula":FORMULA,"paths":PATHS,
      "counted_diagram":"3 veil seats, 27 sign seats 3x9 seat27=?, ring 1-12, anchor 13",
      "tabvla":{"CODE":27,"POCKET":70,"RIDDLER":70,"KEYBOARD":81,"TOWER":81,"bank":"English ordinal","tier":"correspondence"},
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert labels==list(range(1,28))
        name=f"PLATE-POCKET-CODE-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-POCKET-CODE-TWELVE-TONGUES-CONTACT-SHEET.png"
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
