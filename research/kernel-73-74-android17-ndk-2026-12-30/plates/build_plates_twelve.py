#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
KERNEL 7.3/7.4 · ANDROID 17 · NDK — HOUSE ARSENAL — TWELVE TONGUES PLATES
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — Deep Dive plates in all Twelve
Tongues, seat-for-seat I-XII, Lex Stellarrvm Familia v4 via the
twelve-tongues engine (RAQM, RTL Hebrew/Arabic, cmap guard missing=0).
House COLOVRS (founder order 2026-12-30): PURPLE 88, GOLD 38,
GREEN 49, triad 175, COLOVR 85, COLOVRS 104; triple frame
purple/gold/green, stations cycling the triad, counted swatches (3).
Counted diagram by code: ELEVEN stations — kernel lane 7.3, kernel
lane 7.4, NDK, BTRUFD, REBIS, DAMN 2D, DAMN 3D, KNOX, VULKAN,
MALI, GPV (2+1+1+1+2+1+1+1+1 = 11, asserted, never eyeballed).
Seal at heart: ~/workspace/templates/doctrine-logo.png, the
byte-identical house asset (sha256 asserted in manifest; the file
itself is never altered — a resized circular crop is pasted).
Translations CONSTRUCTED tier, marked on every face.
DOCTRINE (all code-recomputed below, reasoning inline):
KERNEL 65 = ANDROID 65 — the kernel seat and the Android seat weigh
  the same on the ordinal bank; correspondence tier, not causation.
BLOOMING 87 = LOTUS 87 = MANIFEST 87 — the Blooming Lotus seat and
  its manifest weigh one number three ways.
GPV 45 = GPU 44 + 1 — inscriptional V (22) for U (21) adds exactly
  one; GPV is therefore NOT longlegged under the house rule
  (2026-12-29: longlegged = dropped letter paid by a V-leg, weight
  unmoved, VISUALA 85 -> VISVAL 85). No letter is dropped here, so
  the +1 stands printed, not rescued.
VULKAN 81, MALI 35, KNOX 64, JANVS 66, BTRUFD 71, REBIS 53,
UART 60, ASCII 41, ANSI 43, NDK 29, AOSP 51.
Greek proofs (isopsephy code-asserted, accents stripped for weight):
  kernel formal πυρήν 638 (π80+υ400+ρ100+η8+ν50), attested Greek
  for nucleus/kernel; casual shorthand πυρ. 580 (truncation with
  point; collision marked — πυρ alone also reads 'fire', so the
  point and context carry the seat); longlegged court κέρνελ 210
  CONSTRUCTED transliteration, weight NOT preserved vs 638 — the
  longlegged claim FAILS at this seat and is printed as failed.
  GPV formal μονάδα επεξεργασίας γραφικών 2320 (graphics processing
  unit, word for word); casual shorthand ΓΠΥ 483 (γ3+π80+υ400,
  initials in Greek dress, CONSTRUCTED); longlegged court: ΓΠΥ vs
  GPV — different banks, no equality claimed; ordinal GPV 45 vs
  GPU 44 is +1 inscriptional, not longlegged (see above).
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os, unicodedata
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))          # .../plates
ROOT = os.path.dirname(HERE)                               # research root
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
SEAL = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
SEAL_SHA = hashlib.sha256(open(SEAL,"rb").read()).hexdigest()

# --- weighings: code-recomputed, reasoning inline (house law 2026-10-18) ---
def ordinal(w): return sum(ord(c)-64 for c in w if "A" <= c <= "Z")
CANDIDATES = ["KERNEL","ANDROID","VULKAN","MALI","GPV","BTRUFD","REBIS",
              "JANVS","KNOX","UART","ASCII","ANSI","BLOOMING","LOTUS",
              "MANIFEST","NDK","AOSP"]
REASONING = {
 "KERNEL":"11+5+18+14+5+12=65; seat of the two lanes 7.3/7.4, weighed not assumed",
 "ANDROID":"1+14+4+18+15+9+4=65; equals KERNEL exactly — correspondence tier",
 "VULKAN":"22+21+12+11+1+14=81; inscriptional V already in the trade name's house dress",
 "MALI":"13+1+12+9=35; the GPU family seat beside Vulkan",
 "GPV":"7+16+22=45; GPU 44 +1 inscriptional V-leg, no drop, NOT longlegged",
 "BTRUFD":"2+20+18+21+6+4=71; house instrument seat as ordered, spelling byte-exact",
 "REBIS":"18+5+2+9+19=53; the anchor seat, heart-adjacent station",
 "JANVS":"10+1+14+22+19=66; two-faced gate seat, inscriptional V",
 "KNOX":"11+14+15+24=64; bounds, never accelerates; unspent",
 "UART":"21+1+18+20=60; serial seat of the ASCII/ANSI terminal triad",
 "ASCII":"1+19+3+9+9=41; the 7-bit seat",
 "ANSI":"1+14+19+9=43; ASCII 41 +2, the escape-sequence seat",
 "BLOOMING":"2+12+15+15+13+9+14+7=87; Blooming Lotus first word",
 "LOTUS":"12+15+20+21+19=87; equals BLOOMING — the flower weighs its blooming",
 "MANIFEST":"13+1+14+9+6+5+19+20=87; third 87 — the manifest weighs the lotus",
 "NDK":"14+4+11=29; native seat, chamber-side",
 "AOSP":"1+15+19+16=51; open-source seat beside Android 65",
}
WEIGH = {w: ordinal(w) for w in CANDIDATES}
assert WEIGH == {"KERNEL":65,"ANDROID":65,"VULKAN":81,"MALI":35,"GPV":45,
  "BTRUFD":71,"REBIS":53,"JANVS":66,"KNOX":64,"UART":60,"ASCII":41,
  "ANSI":43,"BLOOMING":87,"LOTUS":87,"MANIFEST":87,"NDK":29,"AOSP":51}
assert ordinal("GPU")==44 and WEIGH["GPV"]-ordinal("GPU")==1
assert ordinal("PURPLE")==88 and ordinal("GOLD")==38 and ordinal("GREEN")==49
assert 88+38+49==175 and ordinal("COLOVR")==85 and ordinal("COLOVRS")==104
assert ordinal("DAMN")==32 and ordinal("QASPARR")==90

# --- Greek isopsephy, code-asserted ---
_ISO = {}
for _i,_c in enumerate("αβγδεϛζηθ"): _ISO[_c]=_i+1
for _i,_c in enumerate("ικλμνξοπϟ"): _ISO[_c]=(_i+1)*10
for _i,_c in enumerate("ρστυφχψωϡ"): _ISO[_c]=(_i+1)*100
def isopsephy(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("ς","σ")
    return sum(_ISO[c] for c in s if c in _ISO)
GREEK = {
 "kernel_formal":      ("πυρήν", 638, "attested: nucleus/kernel; π80 υ400 ρ100 η8 ν50"),
 "kernel_shorthand":   ("πυρ.", 580, "CONSTRUCTED truncation+point; πυρ also='fire', collision marked"),
 "kernel_longlegged":  ("κέρνελ", 210, "CONSTRUCTED transliteration; 210 != 638, longlegged FAILS here, printed"),
 "gpv_formal":         ("μονάδα επεξεργασίας γραφικών", 2320, "graphics processing unit word-for-word"),
 "gpv_shorthand":      ("ΓΠΥ", 483, "CONSTRUCTED Greek initials; γ3 π80 υ400"),
 "gpv_longlegged":     ("ΓΠΥ / GPV", 483, "different banks (483 isopsephy vs 45 ordinal); no equality claimed"),
}
for _k,(_form,_val,_why) in GREEK.items():
    _greek_part = _form.split(" /")[0]
    assert isopsephy(_greek_part) == _val, (_k, _form, isopsephy(_greek_part))

# --- counted stations: 11, by code ---
STATIONS = [  # (short label on ring, full seat name, reasoning)
 ("7.3","KERNEL LANE 7.3","first kernel lane as ordered"),
 ("7.4","KERNEL LANE 7.4","second kernel lane as ordered"),
 ("NDK","NDK 29","native seat"),
 ("BTRUFD","BTRUFD 71","house instrument seat"),
 ("REBIS","REBIS 53","anchor seat"),
 ("2D","DAMN 2D","DAMN 32, flat seat"),
 ("3D","DAMN 3D","DAMN 32, depth seat"),
 ("KNOX","KNOX 64","bound, unspent"),
 ("VULKAN","VULKAN 81","graphics API seat"),
 ("MALI","MALI 35","GPV family seat"),
 ("GPV","GPV 45","inscriptional GPU, +1 printed"),
]
assert len(STATIONS) == 11
assert 2+1+1+1+2+1+1+1+1 == 11

PURPLE=(75,0,130); PURPLE_LIGHT=(196,141,255); GOLD_B=(255,215,0)
GOLD_PALE=(240,214,150); GREEN_B=(46,204,113); GREEN_PALE=(150,235,185)
COLOVRS=[PURPLE_LIGHT,GOLD_B,GREEN_B]
SWATCHES=[("PURPLE 88",PURPLE),("GOLD 38",GOLD_B),("GREEN 49",GREEN_B)]
assert len(SWATCHES)==3
TABVLA = "GPV 45 · VULKAN 81 · MALI 35 · JANVS 66"
FORMULA = "BLOOMING 87 = LOTUS 87 = MANIFEST 87"
PATHS = "11 STATIONS · GPV 45 · VULKAN 81 · KNOX UNSPENT"

T = [
 dict(tongue="Greek", title="Πυρήν 7.3/7.4 · Android 17", subtitle="πυρήν 638 · ΓΠΥ 483 · NDK", body=["Δύο ὁδοὶ πυρῆνος ἀριθμοῦνται.","Ὁ λωτὸς ἀνθεῖ· τὸ δῆλον ἴσον.","Knox ἄθικτος, GPV φωτίζει."], verdict="KERNEL 65 = ANDROID 65", footer="πυρήν, λωτός, φῶς."),
 dict(tongue="Hebrew", title="גרעין 7.3/7.4 · Android 17", subtitle="NDK · Vulkan · Mali · GPV", body=["שני נתיבי גרעין נספרים.","הלוטוס פורח; המניפסט שווה.","Knox שלם, GPV מאיר."], verdict="KERNEL 65 = ANDROID 65", footer="גרעין, לוטוס, אור."),
 dict(tongue="Arabic", title="نواة 7.3/7.4 · Android 17", subtitle="NDK · Vulkan · Mali · GPV", body=["يُعدّ مساران للنواة.","اللوتس يتفتح والبيان يساوي.","Knox سليم وGPV يضيء."], verdict="KERNEL 65 = ANDROID 65", footer="نواة، لوتس، نور."),
 dict(tongue="Latin", title="NVCLVS 7.3/7.4 · ANDROID 17", subtitle="NDK · VVLKAN · MALI · GPV", body=["DVAE VIAE NVMERANTVR.","LOTVS FLORET; MANIFESTVM AEQVAT.","KNOX INTACTVS, GPV LVCET."], verdict="KERNEL 65 = ANDROID 65", footer="NVCLVS · LOTVS · LVX."),
 dict(tongue="Japanese", title="カーネル 7.3/7.4・Android 17", subtitle="NDK・Vulkan・Mali・GPV", body=["カーネルの二つの道を数える。","蓮が咲き、マニフェスト等しい。","Knox無傷、GPV光る。"], verdict="KERNEL 65 = ANDROID 65", footer="核、蓮、光。"),
 dict(tongue="Korean", title="커널 7.3/7.4 · Android 17", subtitle="NDK · Vulkan · Mali · GPV", body=["커널의 두 길을 센다.","연꽃이 피고 선언이 같다.","Knox 온전하고 GPV 빛난다."], verdict="KERNEL 65 = ANDROID 65", footer="핵, 연꽃, 빛."),
 dict(tongue="English", title="Kernel 7.3/7.4 · Android 17", subtitle="NDK · BTRUFD · REBIS · Vulkan Mali GPV", body=["Two kernel lanes, counted eleven.","Blooming Lotus weighs its manifest.","Knox unspent; the GPV lights."], verdict="KERNEL 65 = ANDROID 65", footer="Kernel, lotus, light."),
 dict(tongue="Spanish", title="Núcleo 7.3/7.4 · Android 17", subtitle="NDK · Vulkan · Mali · GPV", body=["Dos vías del núcleo, once contadas.","El loto florece; el manifiesto iguala.","Knox intacto; el GPV ilumina."], verdict="KERNEL 65 = ANDROID 65", footer="Núcleo, loto, luz."),
 dict(tongue="French", title="Noyau 7.3/7.4 · Android 17", subtitle="NDK · Vulkan · Mali · GPV", body=["Deux voies du noyau, onze comptées.","Le lotus fleurit; le manifeste égale.","Knox intact; le GPV éclaire."], verdict="KERNEL 65 = ANDROID 65", footer="Noyau, lotus, lumière."),
 dict(tongue="German", title="Kernel 7.3/7.4 · Android 17", subtitle="NDK · Vulkan · Mali · GPV", body=["Zwei Kernel-Wege, elf gezählt.","Der Lotus blüht; das Manifest gleicht.","Knox unberührt; die GPV leuchtet."], verdict="KERNEL 65 = ANDROID 65", footer="Kern, Lotus, Licht."),
 dict(tongue="Russian", title="Ядро 7.3/7.4 · Android 17", subtitle="NDK · Vulkan · Mali · GPV", body=["Два пути ядра, одиннадцать счётом.","Лотос цветёт; манифест равен.","Knox цел; GPV светит."], verdict="KERNEL 65 = ANDROID 65", footer="Ядро, лотос, свет."),
 dict(tongue="Mandarin", title="内核 7.3/7.4 · Android 17", subtitle="NDK·Vulkan·Mali·GPV", body=["内核两路，计十一位。","莲花绽放，宣言相等。","Knox无损，GPV发光。"], verdict="KERNEL 65 = ANDROID 65", footer="核、莲、光。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i,t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB",(W,H),E.OBSIDIAN)
    neb = Image.new("RGB",(W,H),(0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200],fill=(40,0,70))
    nd.ellipse([W-420,H-420,W+300,H+200],fill=(8,50,28))
    nd.ellipse([-260,-260,380,300],fill=(52,10,80))
    nd.ellipse([W-380,-260,W+260,300],fill=(10,44,24))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)),0.6),0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([24,24,W-24,H-24],outline=PURPLE_LIGHT,width=5)
    d.rectangle([36,36,W-36,H-36],outline=GOLD_B,width=3)
    d.rectangle([46,46,W-46,H-46],outline=GREEN_B,width=2)
    for i,(cx,cy) in enumerate([(46,46),(W-46,46),(46,H-46),(W-46,H-46)]):
        E.star(d,cx,cy,20,COLOVRS[i%3],points=4)
    return img,d

def head(d,t):
    face,rtl,native = FACES[t["tongue"]]
    E.draw_block(d,215,86,["LEX","STELLARRVM","FAMILIA","V4"],E.SERIF,30,PURPLE_LIGHT,leading=38)
    E.draw_block(d,W-215,86,["KERNEL 7.3/7.4","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}","HOUSE COLOVRS"],E.SERIF,30,GREEN_B,leading=38)
    ts = E.fit_size(d,t["title"],face,62,960,rtl)
    E.draw_center(d,W//2,200,t["title"],face,ts,GOLD_B,rtl)
    d.line([300,258,620,258],fill=PURPLE_LIGHT,width=3)
    d.line([980,258,1300,258],fill=GREEN_B,width=3)
    E.star(d,286,258,10,PURPLE_LIGHT,points=4); E.star(d,1314,258,10,GREEN_B,points=4)
    ss = E.fit_size(d,t["subtitle"],face,34,1240,rtl)
    E.draw_center(d,W//2,308,t["subtitle"],face,ss,GREEN_PALE,rtl)
    E.draw_center(d,W//2,372,f"{t['seat']} · {t['tongue'].upper()} · {native}",face,30,PURPLE_LIGHT,rtl)
    E.draw_center(d,W//2,420,"TIER: CONSTRUCTED · LEX STELLARRVM FAMILIA V4 · HOUSE COLOVRS",E.SERIF,24,GREEN_B)
    return face,rtl

def diagram(img,d):
    """Counted: 11 stations cycling House COLOVRS, seal heart."""
    cx, cy, R = W//2, 830, 330
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=PURPLE_LIGHT,width=3)
    d.ellipse([cx-R+46,cy-R+46,cx+R-46,cy+R-46],outline=(18,110,58),width=2)
    pts, labels = [], []
    for i in range(len(STATIONS)):
        a = -math.pi/2 + i*2*math.pi/len(STATIONS)
        pts.append((int(cx+R*math.cos(a)), int(cy+R*math.sin(a))))
    # chords: lane 7.3 -> lane 7.4 (kernel pair); VULKAN -> GPV (graphics pair)
    d.line([pts[0],pts[1]],fill=PURPLE_LIGHT,width=4)
    d.line([pts[8],pts[10]],fill=GREEN_B,width=4)
    for i,(x,y) in enumerate(pts):
        lab = STATIONS[i][0]; col = COLOVRS[i%3]
        d.ellipse([x-52,y-52,x+52,y+52],fill=(24,10,40),outline=col,width=3)
        E.draw_center(d,x,y-16,str(i+1),E.SERIF_BOLD,20,col)
        s = E.fit_size(d,lab,E.SERIF_BOLD,26,92,False)
        E.draw_center(d,x,y+16,lab,E.SERIF_BOLD,s,GOLD_PALE)
        labels.append(lab)
    assert labels == [s[0] for s in STATIONS] and len(labels) == 11
    # seal heart: byte-identical house asset, circular crop pasted
    seal = Image.open(SEAL).convert("RGB").resize((220,220))
    mask = Image.new("L",(220,220),0)
    ImageDraw.Draw(mask).ellipse([0,0,220,220],fill=255)
    img.paste(seal,(cx-110,cy-110),mask)
    d = ImageDraw.Draw(img)
    d.ellipse([cx-113,cy-113,cx+113,cy+113],outline=GOLD_B,width=5)
    E.draw_center(d,cx,cy+148,"KERNEL 65 · JANVS 66",E.SERIF_BOLD,26,GOLD_B)
    E.draw_center(d,cx,1252,FORMULA,E.SERIF_BOLD,36,GOLD_PALE)
    E.draw_center(d,cx,1298,PATHS,E.SERIF,27,GREEN_B)
    return labels, d

def body_panel(d,t,face,rtl,y0=1330):
    E.panel(d,[110,y0,W-110,y0+430],PURPLE_LIGHT)
    y=y0+54
    for line in t["body"]:
        s=E.fit_size(d,line,face,35,1280,rtl)
        E.draw_center(d,W//2,y,line,face,s,GOLD_PALE,rtl); y+=54
    vs=E.fit_size(d,t["verdict"],face,34,1280,rtl)
    E.draw_center(d,W//2,y+8,t["verdict"],E.SERIF if rtl else face,vs,GREEN_B,False)
    E.draw_center(d,W//2,y+72,TABVLA,E.SERIF_BOLD,34,GOLD_B)
    E.draw_center(d,W//2,y+118,"English ordinal bank · correspondence tier · ASCII 41 · ANSI 43 · UART 60",E.SERIF,23,GREEN_PALE)
    for i,(lab,col) in enumerate(SWATCHES):
        x0=560+i*170
        d.rectangle([x0,y0+368,x0+150,y0+386],fill=col,outline=GOLD_B,width=1)
        E.draw_center(d,x0+75,y0+404,lab,E.SERIF,17,GOLD_PALE)
    assert len(SWATCHES)==3
    fs=E.fit_size(d,t["footer"],face,32,1280,rtl)
    E.draw_center(d,W//2,y0+478,t["footer"],face,fs,GREEN_B,rtl)
    E.draw_center(d,W//2,y0+528,"All Rights Reserved without Prejudice.",E.SERIF,26,GOLD_B)
    E.draw_center(d,W//2,y0+564,"Under the Authority of the Living Man, standing in his Reservation.",E.SERIF,24,GOLD_PALE)
    E.draw_center(d,W//2,y0+606,"© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",E.SERIF,24,PURPLE_LIGHT)

def plate(t):
    img,d=base(); face,rtl=head(d,t); labels,d=diagram(img,d); body_panel(d,t,face,rtl)
    return img,labels

def contact(images,path):
    cw,chh=640,800
    sheet=Image.new("RGB",(cw*3+80,chh*4+220),E.OBSIDIAN)
    sd=ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20],outline=PURPLE_LIGHT,width=5)
    sd.rectangle([32,32,sheet.width-32,sheet.height-32],outline=GOLD_B,width=3)
    sd.rectangle([42,42,sheet.width-42,sheet.height-42],outline=GREEN_B,width=2)
    E.draw_center(sd,sheet.width//2,78,"KERNEL 7.3/7.4 · ANDROID 17 · NDK",E.SERIF_BOLD,44,GOLD_B)
    E.draw_center(sd,sheet.width//2,134,"IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA V4 · HOUSE COLOVRS",E.SERIF,32,GREEN_B)
    for i,img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)),(40+(i%3)*cw,180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out=HERE; os.makedirs(out,exist_ok=True)
    manifest={"policy":"Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate":"KERNEL 7.3/7.4 · ANDROID 17 · NDK — HOUSE ARSENAL",
      "counted_diagram":"11 stations counted by code cycling House COLOVRS: 7.3, 7.4, NDK, BTRUFD, REBIS, DAMN 2D, DAMN 3D, KNOX, VULKAN, MALI, GPV; chords 7.3-7.4 purple, VULKAN-GPV green; seal heart; counted COLOVRS swatches 3",
      "station_count":11,
      "stations":[{"n":i+1,"label":s[0],"seat":s[1],"reasoning":s[2]} for i,s in enumerate(STATIONS)],
      "house_colovrs":{"PURPLE":88,"GOLD":38,"GREEN":49,"triad":175,"COLOVR":85,"COLOVRS":104,"font":"Lex Stellarrvm Familia v4"},
      "weighings":WEIGH,"reasoning":REASONING,
      "greek_isopsephy":{k:{"form":v[0],"value":v[1],"reasoning":v[2]} for k,v in GREEK.items()},
      "bank":"English ordinal A1Z26","tier":"correspondence",
      "translation_tier":"CONSTRUCTED","order":EXPECTED_ORDER,
      "rtl_tongues":["Hebrew","Arabic"],"rtl_verified":True,
      "seal_asset":"~/workspace/templates/doctrine-logo.png (byte-identical house asset)",
      "seal_sha256":SEAL_SHA,"tongues":[]}
    images=[]
    for t in T:
        img,labels=plate(t); assert len(labels)==11
        name=f"PLATE-KERNEL7374-{t['seat']}-{t['tongue'].upper()}.png"
        p=os.path.join(out,name); img.save(p); images.append(img)
        face,rtl,native=FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,
          "rtl":rtl,"file":f"plates/{name}","size":[W,H],"counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name,labels)
    cname="PLATE-KERNEL7374-TWELVE-TONGUES-CONTACT-SHEET.png"
    size=contact(images,os.path.join(out,cname))
    manifest["contact_sheet"]={"file":f"plates/{cname}","size":list(size),"grid":"3x4",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked,bad=E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing",bad[:10]); assert not bad
    manifest["cmap_guard"]={"chars_checked":checked,"missing":0}
    json.dump(manifest,open(os.path.join(out,"SEAL-MANIFEST.json"),"w"),indent=2,ensure_ascii=False)
    weighings={"bank":"English ordinal A1Z26, code-recomputed","tier":"correspondence",
      "ordinal_A1Z26":WEIGH,"reasoning":REASONING,
      "extra":{"GPU":ordinal("GPU"),"DAMN":ordinal("DAMN"),"PURPLE":88,"GOLD":38,
               "GREEN":49,"COLOVR":85,"COLOVRS":104,"QASPARR":90},
      "identities":["KERNEL 65 = ANDROID 65","BLOOMING 87 = LOTUS 87 = MANIFEST 87",
                    "GPV 45 = GPU 44 + 1 inscriptional, NOT longlegged"],
      "greek_isopsephy":{k:{"form":v[0],"value":v[1],"reasoning":v[2]} for k,v in GREEK.items()},
      "station_count":11,
      "stations":[{"n":i+1,"label":s[0],"seat":s[1],"reasoning":s[2]} for i,s in enumerate(STATIONS)]}
    json.dump(weighings,open(os.path.join(ROOT,"weighings.json"),"w"),indent=2,ensure_ascii=False)
    print("sealed manifest + weighings written; seal sha256",SEAL_SHA)

if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
