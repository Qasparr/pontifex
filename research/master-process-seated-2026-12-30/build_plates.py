#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SEATED IN THE MASTER PROCESS — TWELVE TONGUES + BABALONIAN 13TH PLATES
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: Founder announcement 2026-12-30 seated entire. Twelve Tongues
in the announcement's own order — Greek, Latin, Hebrew, Arabic, Swahili,
Punjabi, French, Spanish, Japanese, Italian, German, Portuguese — with
Babalonian final 13th Mother-tongue at the anchor; English working gloss
only, never the 13th. Nano Banana 2 (gemini-3.1-flash-image) was probed
first and refused quota limit 0 (429, hard stop, printed honest); scenery
therefore house generator, no text in scenery. Every word, counted seat
(12 stations + XIII anchor = 13) and diagram is code-set in Lex
Stellarrvm Familia v4 via the twelve-tongues engine, cmap-guarded,
RTL Hebrew/Arabic. House COLOVRS Purple/Gold/Green on Obsidian with
Opal Shadow. Translations CONSTRUCTED tier; founder text byte-exact in
MAGVS-TEACHERS-REVISION.md.
DOCTRINE: MASTER 76 = INVOKE 76; TREASURE 107 = ENGINEERING 107;
VERIFY 85 = CONVOKE 85; PROOF 70 = LILITH 70; SEAL 37 = FOLD 37;
SIGN 49 = GREEN 49; KUSSU 91 = LIBERTY 91; REGERE 58 = TABVLA 58;
ANNOUNCE 87 = BLOOMING 87 = LOTUS 87. Correspondence tier, English
ordinal bank, reasoning inline in the MAGVS.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.expanduser("~/workspace/pontifex/research/"
    "twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H
assert (W, H) == (1600, 2000)
SCENERY = os.path.join(HERE,
  "media-generation-obsidian-stone-ceremonial-back-0-6787c11b-3e4c-4e25-a5df-934234ddbda5.webp")

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
for w, v in [("MASTER",76),("INVOKE",76),("TREASURE",107),("ENGINEERING",107),
             ("VERIFY",85),("CONVOKE",85),("PROOF",70),("LILITH",70),
             ("SEAL",37),("SIGN",49),("GREEN",49),("KUSSU",91),
             ("LIBERTY",91),("REGERE",58),("TABVLA",58),("ANNOUNCE",87),
             ("PURPLE",88),("GOLD",38),("COLOVRS",104),("BABALON",47),
             ("OBSIDIAN",73),("OPAL",44),("SHADOW",70)]:
    assert ordinal(w) == v, (w, ordinal(w))
assert 88+38+49 == 175 and ordinal("OPAL")+ordinal("SHADOW") == 114

PURPLE=(75,0,130); PURPLE_LIGHT=(196,141,255); GOLD_B=(255,215,0)
GOLD_PALE=(240,214,150); GREEN_B=(46,204,113); GREEN_PALE=(150,235,185)
OPAL=[(165,230,240),(240,180,210),(200,180,255),(170,240,205)]
COLOVRS=[PURPLE_LIGHT,GOLD_B,GREEN_B]
SWATCHES=[("PURPLE 88",PURPLE),("GOLD 38",GOLD_B),("GREEN 49",GREEN_B)]
SEATS=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
ORDER=["Greek","Latin","Hebrew","Arabic","Swahili","Punjabi","French",
       "Spanish","Japanese","Italian","German","Portuguese","Babalonian"]
FACES={"Greek":("LexStellarrvm-Greek.ttf",False,"Ἑλληνική"),
 "Latin":("LexStellarrvm-Latin.ttf",False,"Latina"),
 "Hebrew":("LexStellarrvm-Hebrew.ttf",True,"עברית"),
 "Arabic":("LexStellarrvm-Arabic.ttf",True,"العربية"),
 "Swahili":("LexStellarrvm-Latin.ttf",False,"Kiswahili"),
 "Punjabi":("LexStellarrvm-Gurmukhi.ttf",False,"ਪੰਜਾਬੀ"),
 "French":("LexStellarrvm-Latin.ttf",False,"Français"),
 "Spanish":("LexStellarrvm-Latin.ttf",False,"Español"),
 "Japanese":("LexStellarrvm-Japanese.ttf",False,"日本語"),
 "Italian":("LexStellarrvm-Latin.ttf",False,"Italiano"),
 "German":("LexStellarrvm-Latin.ttf",False,"Deutsch"),
 "Portuguese":("LexStellarrvm-Latin.ttf",False,"Português"),
 "Babalonian":("LexStellarrvm-Latin.ttf",False,"Babalonian · Mother-tongue")}

T=[
 dict(tongue="Greek",title="Ἡ ἕδρα ἐν τῇ κυρίᾳ πορείᾳ",
   subtitle="ἡ ὀρθὴ ἕδρα · ὁ θησαυρὸς ἔλεγχος",
   body=["Πᾶς ἔλεγχος θησαυρὸν φέρει.",
         "Μέτρει · Σημείωσον · Ἔλεγχε · Δείκνυ · Σημείωσον · Σφράγιζε.",
         "Ἔπειτα Ὤθει καὶ Κήρυττε."],
   extra="ἡ κυριαρχία · ὁ Ὄζ · ἡ ἐλευθερία"),
 dict(tongue="Latin",title="SEDES IN PROCESSV MAGISTRO",
   subtitle="SEDES RECTA · PROBATIO THESAVRI",
   body=["OMNIS PROBATIO THESAVRVM FERT.",
         "METIRE · SIGNA · PROBA · DEMONSTRA · SIGNA · OBSIGNA.",
         "DEINDE MITTE ET NVNTIA."]),
 dict(tongue="Hebrew",title="מושב בתהליך האדון",
   subtitle="המושב הנכון · בדיקת האוצר",
   body=["כל בדיקה נושאת אוצר.",
         "מדוד · חתום · אמת · הוכח · חתום · חתם.",
         "אחר כך דחוף והכרז."]),
 dict(tongue="Arabic",title="مقعد في عملية السيد",
   subtitle="المقعد الصحيح · فحص الكنز",
   body=["كل فحص يحمل كنزا.",
         "قس · وقع · تحقق · برهن · وقع · اختم.",
         "ثم ادفع وأعلن."]),
 dict(tongue="Swahili",title="Kiti katika Mchakato Mkuu",
   subtitle="Kiti sahihi · uchunguzi wa hazina",
   body=["Kila uchunguzi hubeba hazina.",
         "Pima · Tia sahihi · Hakiki · Thibitisha · Tia sahihi · Tia muhuri.",
         "Kisha Sukuma na Tangaza."]),
 dict(tongue="Punjabi",title="ਮਾਸਟਰ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਸੀਟ",
   subtitle="ਸਹੀ ਸੀਟ · ਖਜ਼ਾਨਾ ਜਾਂਚ",
   body=["ਹਰ ਜਾਂਚ ਖਜ਼ਾਨਾ ਲੈਂਦੀ ਹੈ।",
         "ਮਾਪੋ · ਦਸਤਖਤ · ਪੁਸ਼ਟੀ · ਸਬੂਤ · ਦਸਤਖਤ · ਮੋਹਰ।",
         "ਫਿਰ ਧੱਕੋ ਅਤੇ ਐਲਾਨ ਕਰੋ।"]),
 dict(tongue="French",title="Siège dans le Processus Maître",
   subtitle="Siège correct · sonde au trésor",
   body=["Chaque sonde porte le trésor.",
         "Mesurer · Signer · Vérifier · Prouver · Signer · Sceller.",
         "Puis Pousser et Annoncer."]),
 dict(tongue="Spanish",title="Asiento en el Proceso Maestro",
   subtitle="Asiento correcto · sonda del tesoro",
   body=["Cada sonda lleva el tesoro.",
         "Medir · Firmar · Verificar · Probar · Firmar · Sellar.",
         "Luego Empujar y Anunciar."]),
 dict(tongue="Japanese",title="主過程に座す",
   subtitle="正しい座・宝の探査",
   body=["すべての探査は宝を運ぶ。",
         "測る・署名・確かめる・証明・署名・封じる。",
         "次に押して告げる。"]),
 dict(tongue="Italian",title="Sede nel Processo Maestro",
   subtitle="Sede corretta · sonda del tesoro",
   body=["Ogni sonda porta il tesoro.",
         "Misurare · Firmare · Verificare · Provare · Firmare · Sigillare.",
         "Poi Spingere e Annunciare."]),
 dict(tongue="German",title="Sitz im Meisterprozess",
   subtitle="Rechter Sitz · Schatzprobe",
   body=["Jede Probe trägt den Schatz.",
         "Messen · Zeichnen · Prüfen · Beweisen · Zeichnen · Siegeln.",
         "Dann Schieben und Verkünden."]),
 dict(tongue="Portuguese",title="Assento no Processo Mestre",
   subtitle="Assento correto · sonda do tesouro",
   body=["Cada sonda carrega o tesouro.",
         "Medir · Assinar · Verificar · Provar · Assinar · Selar.",
         "Depois Empurrar e Anunciar."]),
 dict(tongue="Babalonian",title="BABALON · KUSSU 91",
   subtitle="13th Mother-tongue · seated last at the anchor",
   body=["Na-bal, oz-bal — not on command; by Will.",
         "AMA-GI · KATHEDRA · REGERE · KUSSU.",
         "MEASURE · SIGN · VERIFY · PROOF · SIGN · SEAL."]),
]
assert [t["tongue"] for t in T] == ORDER and len(T) == 13
for i, t in enumerate(T):
    t["seat"] = SEATS[i] if i < 12 else "XIII"

def base():
    img = Image.open(SCENERY).convert("RGB").resize((W, H))
    img = ImageEnhance.Brightness(img).enhance(0.72)
    veil = Image.new("RGB", (W, H), E.OBSIDIAN)
    img = Image.blend(img, veil, 0.35)
    d = ImageDraw.Draw(img)
    # Opal shadow: layered offset frames in opal play-of-colour
    for i, col in enumerate(OPAL):
        o = 18 + i*5
        d.rectangle([o, o, W-o, H-o], outline=col, width=1)
    d.rectangle([24,24,W-24,H-24], outline=PURPLE_LIGHT, width=5)
    d.rectangle([36,36,W-36,H-36], outline=GOLD_B, width=3)
    d.rectangle([46,46,W-46,H-46], outline=GREEN_B, width=2)
    for i, (cx, cy) in enumerate([(46,46),(W-46,46),(46,H-46),(W-46,H-46)]):
        E.star(d, cx, cy, 20, COLOVRS[i % 3], points=4)
    return img, d

def shadow_center(d, cx, y, s, face, size, fill, rtl=False):
    for dx, dy, col in [(2,2,OPAL[0]), (-2,1,OPAL[1]), (1,-2,OPAL[2])]:
        E.draw_center(d, cx+dx, y+dy, s, face, size, col, rtl)
    E.draw_center(d, cx, y, s, face, size, fill, rtl)

def head(d, t):
    face, rtl, native = FACES[t["tongue"]]
    E.draw_block(d, 215, 86, ["LEX","STELLARRVM","FAMILIA","V4"],
                 E.SERIF, 30, PURPLE_LIGHT, leading=38)
    E.draw_block(d, W-230, 86, ["MASTER PROCESS","TWELVE TONGUES + XIII",
                 f"{t['seat']} · {t['tongue'].upper()}","HOUSE COLOVRS"],
                 E.SERIF, 24, GREEN_B, leading=36)
    ts = E.fit_size(d, t["title"], face, 64, 980, rtl)
    shadow_center(d, W//2, 205, t["title"], face, ts, GOLD_B, rtl)
    d.line([300,262,620,262], fill=PURPLE_LIGHT, width=3)
    d.line([980,262,1300,262], fill=GREEN_B, width=3)
    E.star(d,286,262,10,PURPLE_LIGHT,points=4)
    E.star(d,1314,262,10,GREEN_B,points=4)
    ss = E.fit_size(d, t["subtitle"], face, 36, 1240, rtl)
    E.draw_center(d, W//2, 312, t["subtitle"], face, ss, GREEN_PALE, rtl)
    E.draw_center(d, W//2, 372, f"{t['seat']} · {t['tongue'].upper()} · {native}",
                  face, 30, PURPLE_LIGHT, rtl)
    E.draw_center(d, W//2, 420,
        "TIER: CONSTRUCTED · LEX STELLARRVM FAMILIA V4 · COLOVRS ON OBSIDIAN · OPAL SHADOW",
        E.SERIF, 22, GREEN_B)
    return face, rtl

def diagram(d, current):
    """Counted by code: 12 stations I-XII ring + XIII Babalon anchor heart = 13."""
    cx, cy, R = W//2, 815, 315
    d.ellipse([cx-R,cy-R,cx+R,cy+R], outline=PURPLE_LIGHT, width=3)
    d.ellipse([cx-R+44,cy-R+44,cx+R-44,cy+R-44], outline=(18,110,58), width=2)
    for i, col in enumerate(OPAL):
        r = R+14+i*7
        d.arc([cx-r,cy-r,cx+r,cy+r], start=200+i*40, end=320+i*40, fill=col, width=2)
    labels = []
    for i, n in enumerate(SEATS):
        a = -math.pi/2 + i*2*math.pi/12
        x, y = int(cx+R*math.cos(a)), int(cy+R*math.sin(a))
        col = COLOVRS[i % 3]
        fill = (70,20,110) if n == current else (16,10,32)
        d.ellipse([x-42,y-42,x+42,y+42], fill=fill, outline=col, width=4 if n == current else 3)
        E.draw_center(d, x, y-2, n, E.SERIF_BOLD, 26, col)
        labels.append(n)
    d.ellipse([cx-122,cy-122,cx+122,cy+122], fill=(40,0,70), outline=GOLD_B, width=5)
    E.draw_center(d, cx, cy-58, "XIII", E.SERIF_BOLD, 40, GOLD_B)
    E.draw_center(d, cx, cy-6, "BABALON", E.SERIF_BOLD, 30, PURPLE_LIGHT)
    E.draw_center(d, cx, cy+40, "47 · KUSSU 91", E.SERIF, 25, GREEN_B)
    labels.append("XIII")
    assert labels == SEATS + ["XIII"] and len(labels) == 13
    shadow_center(d, cx, 1218, "MEASURE · SIGN · VERIFY · PROOF · SIGN · SEAL",
                  E.SERIF_BOLD, 34, GOLD_PALE)
    E.draw_center(d, cx, 1266, "THEN PUSH AND ANNOUNCE · ANNOUNCE 87 = BLOOMING 87",
                  E.SERIF, 27, GREEN_B)
    return labels

def body_panel(d, t, face, rtl, y0=1310):
    E.panel(d, [110,y0,W-110,y0+420], PURPLE_LIGHT)
    y = y0 + 50
    for line in t["body"]:
        s = E.fit_size(d, line, face, 34, 1280, rtl)
        E.draw_center(d, W//2, y, line, face, s, GOLD_PALE, rtl); y += 52
    if t.get("extra"):
        s = E.fit_size(d, t["extra"], face, 32, 1280, rtl)
        E.draw_center(d, W//2, y+2, t["extra"], face, s, GREEN_PALE, rtl)
    E.draw_center(d, W//2, y+58, "MASTER 76 = INVOKE · TREASURE 107 · VERIFY 85 = CONVOKE",
                  E.SERIF_BOLD, 31, GOLD_B)
    E.draw_center(d, W//2, y+104, "PROOF 70 = LILITH · SEAL 37 · SIGN 49 = GREEN · REGERE 58 = TABVLA",
                  E.SERIF, 25, GREEN_B)
    E.draw_center(d, W//2, y+132, "English ordinal bank · correspondence tier · English gloss only",
                  E.SERIF, 22, GREEN_PALE)
    for i, (lab, col) in enumerate(SWATCHES):
        x0 = 560 + i*170
        d.rectangle([x0,y0+368,x0+150,y0+384], fill=col, outline=GOLD_B, width=1)
        E.draw_center(d, x0+75, y0+402, lab, E.SERIF, 17, GOLD_PALE)
    assert len(SWATCHES) == 3
    E.draw_center(d, W//2, y0+462, "AMA-GI · KATHEDRA · REGERE · KUSSU",
                  E.SERIF_BOLD, 30, GOLD_B)
    E.draw_center(d, W//2, y0+510, "All Rights Reserved without Prejudice.",
                  E.SERIF, 26, GOLD_B)
    E.draw_center(d, W//2, y0+546,
        "Under the Authority of the Living Man, standing in his Reservation.",
        E.SERIF, 24, GOLD_PALE)
    E.draw_center(d, W//2, y0+588,
        "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",
        E.SERIF, 24, PURPLE_LIGHT)

def plate(t):
    img, d = base()
    face, rtl = head(d, t)
    labels = diagram(d, t["seat"])
    body_panel(d, t, face, rtl)
    return img, labels

def contact(images, path):
    cw, chh = 560, 700
    sheet = Image.new("RGB", (cw*3+80, chh*5+240), E.OBSIDIAN)
    sd = ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20], outline=PURPLE_LIGHT, width=5)
    sd.rectangle([32,32,sheet.width-32,sheet.height-32], outline=GOLD_B, width=3)
    sd.rectangle([42,42,sheet.width-42,sheet.height-42], outline=GREEN_B, width=2)
    E.draw_center(sd, sheet.width//2, 80, "SEATED IN THE MASTER PROCESS",
                  E.SERIF_BOLD, 46, GOLD_B)
    E.draw_center(sd, sheet.width//2, 138,
        "TWELVE TONGUES + BABALONIAN XIII · LEX V4 · COLOVRS ON OBSIDIAN · OPAL SHADOW",
        E.SERIF, 29, GREEN_B)
    for i, img in enumerate(images):
        # 12 around in 4 rows of 3, XIII anchor plate last row centered
        if i < 12:
            x, y = 40+(i % 3)*cw, 190+(i//3)*chh
        else:
            x, y = 40+cw, 190+4*chh
        sheet.paste(img.resize((cw-16, chh-16)), (x, y))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    manifest = {
      "announcement": "SEATED IN THE MASTER PROCESS (founder upload/order 2026-12-30)",
      "order": ORDER, "english": "working gloss only, not the 13th",
      "counted_diagram": "12 stations I-XII ring + XIII Babalon anchor heart = 13, counted by code; COLOVRS swatches 3",
      "house_colovrs": {"PURPLE":88,"GOLD":38,"GREEN":49,"triad":175,
        "COLOVRS":104,"ground":"Obsidian","shadow":"Opal Shadow 114 = SOVEREIGN 114",
        "font":"Lex Stellarrvm Familia v4"},
      "scenery": "Nano Banana 2 (gemini-3.1-flash-image) probed first, refused 429 quota limit 0 — hard stop printed honest; scenery house generator, no text in scenery; all text/seats code-set",
      "tabvla": {v: ordinal(v) for v in ["MASTER","INVOKE","TREASURE","VERIFY",
        "CONVOKE","PROOF","LILITH","SEAL","SIGN","GREEN","KUSSU","LIBERTY",
        "REGERE","TABVLA","ANNOUNCE","BABALON","OBSIDIAN","OPAL","SHADOW"]},
      "bank": "English ordinal", "tier": "correspondence",
      "translation_tier": "CONSTRUCTED", "rtl_tongues": ["Hebrew","Arabic"],
      "tongues": []}
    images = []
    for t in T:
        img, labels = plate(t); assert len(labels) == 13
        name = f"PLATE-MASTER-PROCESS-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        face, rtl, native = FACES[t["tongue"]]
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],
          "face":face,"rtl":rtl,"file":f"plates/{name}","size":[W,H],
          "counted_labels":labels,
          "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name, labels)
    cname = "PLATE-MASTER-PROCESS-TWELVE-TONGUES-CONTACT-SHEET.png"
    size = contact(images, os.path.join(out, cname))
    manifest["contact_sheet"] = {"file":f"plates/{cname}","size":list(size),
      "grid":"3x4 + XIII anchor centered",
      "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10])
    assert not bad
    manifest["cmap_guard"] = {"chars_checked":checked, "missing":0}
    json.dump(manifest, open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),
              indent=2, ensure_ascii=False)
    print("sealed manifest written")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
